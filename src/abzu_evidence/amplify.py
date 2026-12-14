"""
amplify.py — v1.4

FORGE v2.1 / PDE v0.5 findings resolved:
  SA (systems): _load_previous_ev() guessed cwd for manifest path.
    Now uses load_previous_ev(Path(config.manifest_dir) / "compliance_manifest.json").

  EL (flaws): _clean_code() split on first ``` only, truncating files
    with inner code fences (e.g., docstring examples). Fixed.

  CL (audit trail): --skip-compliance left no trace in manifest.
    forge_audit.merge_gate_registers() now produces a bypass audit trail.

  Integration: returns ForgeAuditResult from forge_audit; write_manifest
    receives it directly.

  CalAuditResult / FaAuditResult return types replaced with FindingsRegister.
"""

import hashlib
import json
import shutil
import subprocess
import sys
import os
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import dataclasses

from ._text import strip_code_fence
from ._validation import require
from . import container
from .cal_gate import run_cal_gate
from .config import Config
from .fa_gate import run_fa_gate
from .forge_audit import ForgeAuditResult, merge_gate_registers
from .fsve_score import build_score_tensor, load_previous_ev
from .llm import call_llm
from .manifest import gate_status_for, write_manifest
from .pde_types import FindingsRegister
from .safety_screen import screen_generated_code
from .run_provenance import build_run_context
from .scanner import ScanResult, scan_test_dir


GENERATE_PROMPT = """You are an expert Python test writer.
Write {num_tests} comprehensive test functions for the source code provided.
Use property-based testing, contracts, fuzzing, and edge cases appropriately.
Each test function MUST include a docstring with exactly these fields:
  speech_act: ASSERTIVE
  computability_class: FINITE
  abstraction_bargain: <one sentence describing what the test hides and what it reveals>
Output ONLY raw Python code — no markdown fences, no commentary outside code."""

FIX_PROMPT = """Fix the failing tests below. Keep tests meaningful.
Each test function MUST include a docstring with:
  speech_act: ASSERTIVE
  computability_class: FINITE
  abstraction_bargain: <one sentence>
Return ONLY corrected Python code — no markdown fences."""


@dataclass
class AmplifyResult:
    attempts: int
    best_pass_rate: float
    threshold_reached: bool
    committed: bool
    forge_result: Optional[ForgeAuditResult]
    fsve_tensor: Optional[object]
    llm_errors: list
    smoke_issues: list
    dry_run: bool
    manifest: Optional[dict] = None


_PASSTHROUGH_ENV = ("HTTP_PROXY", "HTTPS_PROXY", "NO_PROXY", "http_proxy", "https_proxy", "no_proxy",
                    "SSL_CERT_FILE", "REQUESTS_CA_BUNDLE", "PIP_INDEX_URL", "PIP_EXTRA_INDEX_URL",
                    "PIP_CERT", "PIP_PROXY")


def _sandbox_env(sandbox: Path, venv: Path, for_install: bool = False) -> dict:
    """
    Minimal environment for sandbox subprocesses (red-team R-A2).

    The host environment routinely holds secrets (LLM API keys, cloud tokens, ``AION_*``
    settings). Generated tests run with none of them: only PATH to the venv, a throw-away HOME,
    and (for ``pip install`` only) the proxy / CA / index variables needed to reach a package index.
    """
    env = {
        "PATH": f"{venv / 'bin'}:/usr/bin:/bin",
        "HOME": str(sandbox),
        "TMPDIR": str(sandbox),
        "VIRTUAL_ENV": str(venv),
        "PYTHONNOUSERSITE": "1",
        "PYTHONDONTWRITEBYTECODE": "1",
        "LANG": "C.UTF-8",
    }
    if for_install:
        env.update({k: os.environ[k] for k in _PASSTHROUGH_ENV if k in os.environ})
    return env


def _sandbox_rel(name: str, fallback: str) -> str:
    """
    A directory name that is safe to join under the sandbox (red-team R-A3).

    ``sandbox / "/abs/path"`` evaluates to ``/abs/path`` and ``sandbox / "../x"`` escapes, so an
    absolute or parent-relative ``target_dir`` / ``test_dir`` would make amplify write OUTSIDE the
    sandbox. Such names collapse to their final component (or *fallback*).
    """
    p = Path(name)
    if p.is_absolute() or ".." in p.parts:
        return p.name if p.name not in ("", "..", ".") else fallback
    return str(p) if str(p) not in ("", ".") else fallback


def _copy_source(src: Path, dest: Path) -> None:
    """
    Copy the code under test into the sandbox (red-team R-A3).

    ``symlinks=True`` copies links AS links; the default follows them and would copy whatever they
    point at (a link to ~/.ssh, say) into the sandbox, where generated code can read it.
    """
    shutil.copytree(src, dest, dirs_exist_ok=True, symlinks=True)


def _clean_code(raw: str) -> str:
    """
    Strip outermost markdown code fence only.

    v1.4 fix: v1.3 split on first ``` and took parts[1], which truncated
    any file containing an inner ``` (e.g., a docstring with a code example).
    Now strips only the outermost fence pair, preserving inner fences.

    FA praxis:
      speech_act: ASSERTIVE — returns cleaned code string.
      computability_class: FINITE — O(L) where L = source length.
      abstraction_bargain: callers receive clean Python source;
        markdown fence artefacts are removed. Inner fences preserved.
    """
    s = strip_code_fence(raw)
    return s + "\n" if s else s  # POSIX: files end with a newline


def _parse_pytest_json(report_path: Path) -> dict:
    fallback = {"passed": 0, "failed": 0, "pass_rate": 0.0, "output": ""}
    if not report_path.exists():
        return {**fallback, "output": f"Report not found: {report_path}"}
    try:
        data = json.loads(report_path.read_text(encoding="utf-8"))
        summary = data.get("summary", {})
        passed = summary.get("passed", 0)
        failed = summary.get("failed", 0) + summary.get("error", 0)
        total = passed + failed
        return {"passed": passed, "failed": failed,
                "pass_rate": passed / total if total > 0 else 0.0, "output": ""}
    except Exception as e:
        return {**fallback, "output": f"Parse error: {e}"}


def _run_pytest_in_sandbox(test_dir: Path, venv: Path, report_path: Path) -> dict:
    sandbox = venv.parent
    python = venv / "bin" / "python"
    if not python.exists():
        return {"passed": 0, "failed": 0, "pass_rate": 0.0,
                "output": f"Python not found at {python}"}
    try:
        result = subprocess.run(
            [str(python), "-m", "pytest", str(test_dir),
             "--tb=short", "-q", "--no-header",
             "--json-report", f"--json-report-file={report_path}"],
            capture_output=True, text=True, timeout=120,
            env=_sandbox_env(sandbox, venv), cwd=str(sandbox),
        )
        parsed = _parse_pytest_json(report_path)
        parsed["output"] = result.stdout[-4000:] + result.stderr[-1000:]
        return parsed
    except subprocess.TimeoutExpired:
        return {"passed": 0, "failed": 0, "pass_rate": 0.0, "output": "pytest timed out"}
    except FileNotFoundError as e:
        return {"passed": 0, "failed": 0, "pass_rate": 0.0, "output": f"pytest not found: {e}"}


def _run_gates(
    source_code: str, config: Config, dry_run: bool
) -> tuple:
    """Run CAL and FA gates, return (cal_register, fa_register) or (None, None)."""
    if config.skip_compliance:
        return None, None
    cal_reg = None
    fa_reg = None
    if config.cal_compliance:
        cal_reg = run_cal_gate(
            source_code, tier=config.cal_tier, dry_run=dry_run,
            forge_cq=config.forge_cq,
            max_findings_per_check=config.pde_max_findings_per_check,
            pde_scan_profile=config.pde_scan_profile,
        )
    if config.fa_compliance:
        fa_reg = run_fa_gate(
            source_code, tier=config.fa_tier, dry_run=dry_run,
            forge_cq=config.forge_cq,
            pde_scan_profile=config.pde_scan_profile,
        )
    return cal_reg, fa_reg


def amplify(
    target_dir: str = "src",
    test_dir: str = "tests",
    num_tests: int = 200,
    threshold: Optional[float] = None,
    dry_run: bool = False,
    config: Optional[Config] = None,
) -> AmplifyResult:
    """
    Generate and calibrate new tests (sandboxed); commit on success.

    v1.4 changes:
      - forge_audit.merge_gate_registers() produces unified ForgeAuditResult.
      - load_previous_ev() uses explicit manifest_dir path.
      - _clean_code() preserves inner code fences.
      - write_manifest() receives ForgeAuditResult directly.
      - Config is frozen; CLI uses dataclasses.replace().

    Precondition: target_dir and test_dir are non-empty strings.
    Postcondition: returns AmplifyResult with forge_result and fsve_tensor.

    Loop invariant — CALIBRATION_LOOP_INVARIANT:
      At iteration i: `attempt` == i, `best_pass_rate` == max pass_rate
      across attempts 0..i-1, `raw_tests` == most recent generated code.
      Bounded by config.max_retries. Minsky certification: CERTIFIED FINITE.

    FA praxis:
      speech_act: COMMISSIVE — commits to returning AmplifyResult.
      computability_class: FINITE — bounded by max_retries.
      abstraction_bargain: callers receive AmplifyResult; sandbox internals hidden.
    """
    require(target_dir and test_dir, "target_dir and test_dir must be non-empty")

    if config is None:
        config = Config.from_env()
    if threshold is None:
        threshold = config.pass_threshold
    # Tool-totality findings T-2/T-3: these used to be accepted silently (threshold 5 can never be
    # reached; num_tests <= 0 asks the LLM for nothing) and surface later as a confusing failure.
    require(0.0 < threshold <= 1.0, f"threshold must be in (0.0, 1.0], got {threshold}")
    require(num_tests >= 1, f"num_tests must be >= 1, got {num_tests}")

    src_files = sorted(Path(target_dir).rglob("*.py"))[:20]
    src_text = "\n".join(
        f.read_text(encoding="utf-8", errors="replace")
        for f in src_files if f.exists()
    )[:8000]

    try:
        pip_list = subprocess.check_output(
            [sys.executable, "-m", "pip", "list", "--format=freeze"], timeout=30
        ).decode()
        test_tools = [
            ln.split("==")[0] for ln in pip_list.splitlines()
            if any(p in ln.lower() for p in
                   ["pytest", "hypothesis", "mutmut", "deal", "atheris",
                    "bandit", "chaostoolkit", "tox", "safety"])
        ]
    except Exception:
        test_tools = ["pytest"]

    scan: ScanResult = scan_test_dir(test_dir)
    covered_stages = [n for n, c in scan.coverage_report.by_stage.items() if c.covered]

    gen_prompt = GENERATE_PROMPT.format(num_tests=num_tests)
    user_input = (
        f"Source code:\n{src_text}\n\n"
        f"Available test tools: {test_tools}\n"
        f"Already covered stages: {covered_stages}"
    )
    llm_result = call_llm(gen_prompt, user_input, config)
    models_reported: list = [llm_result.model_reported] if llm_result.model_reported else []
    llm_errors: list = []
    if not llm_result.success:
        llm_errors.append(f"Initial generation failed: {llm_result.error}")
        return AmplifyResult(
            attempts=0, best_pass_rate=0.0, threshold_reached=False,
            committed=False, forge_result=None, fsve_tensor=None,
            llm_errors=llm_errors, smoke_issues=[], dry_run=dry_run,
        )

    raw_tests = _clean_code(llm_result.text or "")

    # R-A1: generated code is screened BEFORE it can be executed. Refusal is not a pass.
    screen = screen_generated_code(raw_tests)
    if screen.parsed and not screen.safe and not dry_run:
        issues = [f"generated tests refused (not executed): {f.rule} line {f.line}: {f.detail}"
                  for f in screen.findings]
        return AmplifyResult(
            attempts=0, best_pass_rate=0.0, threshold_reached=False,
            committed=False, forge_result=None, fsve_tensor=None,
            llm_errors=[], smoke_issues=issues, dry_run=False,
        )

    if dry_run:
        print("🔍 DRY RUN — first 500 chars of generated tests:")
        print(raw_tests[:500] + ("..." if len(raw_tests) > 500 else ""))
        cal_reg, fa_reg = _run_gates(raw_tests, config, dry_run=True)
        forge_result = merge_gate_registers(
            cal_reg, fa_reg,
            forge_cq=config.forge_cq, forge_uq=config.forge_uq,
            skip_compliance=config.skip_compliance,
            pde_scan_profile=config.pde_scan_profile,
            block_on_critical=config.block_on_critical,
        )
        return AmplifyResult(
            attempts=0, best_pass_rate=0.0, threshold_reached=False,
            committed=False, forge_result=forge_result, fsve_tensor=None,
            llm_errors=[], smoke_issues=[], dry_run=True,
        )

    best_pass_rate = 0.0
    sandbox_install_failures = 0  # feeds the FSVE fragility axis (F_x)
    threshold_reached = False
    final_raw_tests = raw_tests
    smoke_issues: list = []

    with tempfile.TemporaryDirectory() as tmpdir:
        sandbox = Path(tmpdir)
        venv = sandbox / "venv"
        report_path = sandbox / "pytest_report.json"

        runtime = None
        if config.sandbox_mode == "container":
            # Fail CLOSED (AION_SANDBOX design, Part 2 section 2.9): a requested container is never silently
            # replaced by the weaker venv. The runtime also records the run in a tamper-evident audit chain.
            from .sandbox import adapter_amplify
            from .sandbox.errors import SandboxError
            try:
                runtime = adapter_amplify.open_runtime(config.manifest_dir)
                if not runtime.availability.get("container") or not runtime.availability["container"].available:
                    raise SandboxError("no usable container runtime (docker or podman with a running daemon)")
            except SandboxError as e:
                if runtime is not None:
                    runtime.close()
                smoke_issues.append(f"container sandbox requested but unavailable ({e}); generated code was NOT "
                                    "executed (fail closed, no fallback to venv)")
                return AmplifyResult(
                    attempts=0, best_pass_rate=0.0, threshold_reached=False,
                    committed=False, forge_result=None, fsve_tensor=None,
                    llm_errors=[], smoke_issues=smoke_issues, dry_run=False,
                )
            test_tools = []     # tools come from the image, not from pip in the sandbox
        else:
            try:
                subprocess.run([sys.executable, "-m", "venv", str(venv)],
                               check=True, capture_output=True, timeout=60)
            except Exception as e:
                smoke_issues.append(f"venv creation failed: {e}")
                return AmplifyResult(
                    attempts=0, best_pass_rate=0.0, threshold_reached=False,
                    committed=False, forge_result=None, fsve_tensor=None,
                    llm_errors=[], smoke_issues=smoke_issues, dry_run=False,
                )

            pip = venv / "bin" / "pip"
            for tool in test_tools:
                try:
                    subprocess.run([str(pip), "install", "--quiet", "--", tool],
                                   check=True, capture_output=True, timeout=60,
                                   env=_sandbox_env(sandbox, venv, for_install=True))
                except Exception as e:
                    smoke_issues.append(f"sandbox install {tool}: {e}")
                    sandbox_install_failures += 1

        _copy_source(Path(target_dir), sandbox / _sandbox_rel(target_dir, "src"))
        sandbox_test_dir = sandbox / _sandbox_rel(test_dir, "tests")
        sandbox_test_dir.mkdir(parents=True, exist_ok=True)
        sandbox_test_file = sandbox_test_dir / "test_amplified.py"
        sandbox_test_file.write_text(raw_tests, encoding="utf-8")

        attempt = 0
        # CALIBRATION_LOOP_INVARIANT holds: attempt=0, best_pass_rate=0.0
        while attempt < config.max_retries:
            print(f"\n🧪 Sandbox pytest run ({attempt + 1}/{config.max_retries})...")
            if runtime is not None:
                report_dir = sandbox / "report"
                report_dir.mkdir(exist_ok=True)
                report_dir.chmod(0o777)       # the container runs as an unprivileged uid
                try:
                    result = adapter_amplify.run_generated_tests(runtime, sandbox_test_dir, report_dir)
                except SandboxError as e:
                    smoke_issues.append(f"sandbox refused the run: {e}")
                    result = {"passed": 0, "failed": 0, "pass_rate": 0.0, "output": str(e)}
            else:
                result = _run_pytest_in_sandbox(sandbox_test_dir, venv, report_path)
            pass_rate = result["pass_rate"]
            if pass_rate > best_pass_rate:
                best_pass_rate = pass_rate
                final_raw_tests = sandbox_test_file.read_text(encoding="utf-8")
            print(f"   Passed: {result['passed']}, Failed: {result['failed']} ({pass_rate:.1%})")
            if pass_rate >= threshold:
                threshold_reached = True
                break
            fix_result = call_llm(FIX_PROMPT, result["output"][-4000:], config)
            if fix_result.model_reported:
                models_reported.append(fix_result.model_reported)
            if not fix_result.success:
                llm_errors.append(f"Fix attempt {attempt+1}: {fix_result.error}")
                break
            raw_tests = _clean_code(fix_result.text or "")
            fix_screen = screen_generated_code(raw_tests)
            if fix_screen.parsed and not fix_screen.safe:
                smoke_issues.extend(
                    f"fix attempt {attempt+1} refused (not executed): {f.rule} line {f.line}: {f.detail}"
                    for f in fix_screen.findings)
                break
            sandbox_test_file.write_text(raw_tests, encoding="utf-8")
            attempt += 1
        # CALIBRATION_LOOP_INVARIANT holds at exit
        if runtime is not None:
            runtime.close()

    # ── Gates ─────────────────────────────────────────────────────────────────
    cal_reg, fa_reg = _run_gates(final_raw_tests, config, dry_run=False)
    forge_result = merge_gate_registers(
        cal_reg, fa_reg,
        forge_cq=config.forge_cq, forge_uq=config.forge_uq,
        skip_compliance=config.skip_compliance,
        skip_reason="--skip-compliance flag active" if config.skip_compliance else None,
        pde_scan_profile=config.pde_scan_profile,
        block_on_critical=config.block_on_critical,
    )

    if forge_result.action_taken == "BLOCK":
        print(f"🚫 FORGE DCG BLOCK — {forge_result.dcg_status}. CGP: {forge_result.cgp_action}")

    # ── FSVE ScoreTensor ──────────────────────────────────────────────────────
    previous_ev = load_previous_ev(
        Path(config.manifest_dir) / "compliance_manifest.json"
    )
    fsve_tensor = build_score_tensor(
        coverage_fraction=scan.coverage_report.composite_testable_fraction,
        pass_rate=best_pass_rate,
        fragile_packages=sandbox_install_failures,
        total_packages=len(test_tools),
        previous_ev=previous_ev,
        volatility_cap=config.fsve_tm_volatility_cap,
    )

    if fsve_tensor.fmia_status != "OK":
        print(f"⚠️  FSVE FMIA-G17 fired — EV capped at {fsve_tensor.ev}")

    # ── Commit ────────────────────────────────────────────────────────────────
    committed = False
    if threshold_reached and forge_result.action_taken != "BLOCK":
        dest = Path(test_dir) / "test_amplified.py"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(final_raw_tests, encoding="utf-8")
        committed = True
        print(f"✅ Committed to {dest}")
    elif not threshold_reached:
        fallback = Path(config.manifest_dir) / "last_amplified_attempt.py"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(final_raw_tests, encoding="utf-8")
        print(f"⚠️  Best pass rate: {best_pass_rate:.1%}. Saved to {fallback}")
    else:
        print(f"🚫 Commit blocked. FORGE DCG: {forge_result.dcg_status}")

    # ── Manifest ──────────────────────────────────────────────────────────────
    input_hash = hashlib.sha256(user_input.encode()).hexdigest()[:16]
    manifest = write_manifest(
        role="amplify",
        input_task_hash=input_hash,
        forge_result=forge_result,
        fsve_tensor=fsve_tensor,
        smoke_test_issues=smoke_issues + llm_errors,
        manifest_dir=config.manifest_dir,
        dry_run=False,
        gate_status=gate_status_for("amplify", config.cal_compliance, config.fa_compliance,
                                    config.skip_compliance, forge_result, fsve_tensor),
        declared_bypasses=([{"kind": "COMPLIANCE_SKIPPED", "detail": "--skip-compliance"}] if config.skip_compliance else [])
        + ([{"kind": "SANDBOX_WEAKER_THAN_CONTAINER", "mode": config.sandbox_mode}] if config.sandbox_mode != "container" else []),
        run_context=build_run_context(config, models_reported),
    )

    return AmplifyResult(
        attempts=attempt + 1,
        best_pass_rate=best_pass_rate,
        threshold_reached=threshold_reached,
        committed=committed,
        forge_result=forge_result,
        fsve_tensor=fsve_tensor,
        llm_errors=llm_errors,
        smoke_issues=smoke_issues,
        dry_run=False,
        manifest=manifest,
    )
