"""
amplify.py — Generate, calibrate, and commit new tests (sandboxed).

Version: 1.3.0
Frameworks applied: CAL v0.3 · FA v4.0 · FSVE v4.3 · POLY-ENGINEER v2.2

CAL changes from v1.2:
  FTT-ECI-01: venv creation and package installation failures are caught
    individually and reported — no silent fallthrough.
  FTT-CAL-05: run_pytest_in_sandbox uses --json-report for structured
    result parsing, replacing the brittle stdout line-scan of v1.2.
  FTT-CAL-07: no module-level mutable state introduced.

FA changes:
  FTT-12 (Commitment): amplify() commits to returning an AmplifyResult.
    If the calibration loop does not reach threshold, AmplifyResult
    records the best pass_rate reached — it does not silently fail.
  FTT-13: FINITE for non-calibration paths; calibration loop bounded by
    config.max_retries. Each retry is IO-BOUND (LLM + pytest). The loop
    terminates in at most max_retries iterations. Minsky certification:
    CERTIFIED FINITE (bounded loop with decreasing retry counter).

FSVE v4.3:
  ScoreTensor computed after calibration loop. Temporal Momentum (T_m)
  computed from previous run's EV (read from last manifest, if present).
  Manifest sealed and written to compliance_manifest.json.

POLY-ENGINEER v2.2:
  --cal-compliance: CAL gate fires on generated test code before committing.
  --fa-compliance: FA gate fires on generated test code before committing.
  If either gate returns BLOCK (non-dry-run), the generated file is not
  committed to the real test directory.
"""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from .cal_gate import CalAuditResult, run_cal_gate
from .config import Config
from .fa_gate import FaAuditResult, run_fa_gate
from .fsve_score import ScoreTensor, compute_score_tensor
from .llm import call_llm
from .manifest import write_manifest
from .pypi_checker import get_freshness
from .scanner import ScanResult, scan_test_dir


GENERATE_PROMPT = """You are an expert Python test writer.
Given source code and available testing tools, write {num_tests} comprehensive test functions.
Use property-based testing, contracts, fuzzing, and edge cases appropriately.
Each test function MUST include a docstring with these fields:
  speech_act: ASSERTIVE (or DIRECTIVE/COMMISSIVE as applicable)
  computability_class: FINITE
  abstraction_bargain: <one sentence describing what the test hides and what it reveals>
Output ONLY raw Python code (no markdown fences). Single file, all functions self-contained."""

FIX_PROMPT = """Fix the failing tests below. Keep tests meaningful.
Each test function MUST include a docstring with:
  speech_act: ASSERTIVE
  computability_class: FINITE
  abstraction_bargain: <one sentence>
Return ONLY corrected Python code (no markdown fences). Entire file."""


@dataclass
class AmplifyResult:
    """
    Typed result from an amplify run.

    FA praxis:
      abstraction_bargain: callers receive a structured summary; they do
        not need to parse pytest output or inspect the sandbox filesystem.
        The price: they cannot observe intermediate calibration states.
    """
    attempts: int
    best_pass_rate: float
    threshold_reached: bool
    committed: bool
    commit_blocked_by: Optional[str]   # "CAL", "FA", or None
    cal_audit: Optional[CalAuditResult]
    fa_audit: Optional[FaAuditResult]
    fsve_tensor: Optional[ScoreTensor]
    llm_errors: list[str]
    smoke_issues: list[str]
    dry_run: bool
    manifest: Optional[dict] = None


def _parse_pytest_json(report_path: Path) -> dict:
    """
    Parse pytest-json-report output into a summary dict.

    CAL FTT-2 (Machine's Eye): handles missing file, JSON error, and missing keys.
    Returns {'passed': 0, 'failed': 0, 'pass_rate': 0.0, 'output': ''} on any failure.
    """
    fallback = {"passed": 0, "failed": 0, "pass_rate": 0.0, "output": ""}
    if not report_path.exists():
        return {**fallback, "output": f"Report file not found: {report_path}"}
    try:
        data = json.loads(report_path.read_text(encoding="utf-8"))
        summary = data.get("summary", {})
        passed = summary.get("passed", 0)
        failed = summary.get("failed", 0)
        error = summary.get("error", 0)
        total_fail = failed + error
        total = passed + total_fail
        pass_rate = passed / total if total > 0 else 0.0
        return {"passed": passed, "failed": total_fail, "pass_rate": pass_rate, "output": ""}
    except (json.JSONDecodeError, KeyError) as e:
        return {**fallback, "output": f"Failed to parse report: {e}"}


def _run_pytest_in_sandbox(
    test_dir: Path,
    sandbox_venv: Path,
    report_path: Path,
) -> dict:
    """
    Run pytest in a sandboxed venv using --json-report for structured output.

    CAL FTT-CAL-05 assertion contract:
      Precondition: test_dir exists, sandbox_venv/bin/python exists.
      Postcondition: returned dict has keys: passed, failed, pass_rate, output.

    CAL FTT-ECI-05 (graceful degradation):
      If pytest itself cannot be called (e.g., not installed in venv),
      returns pass_rate=0.0 and records the error in output.

    FA praxis:
      speech_act: ASSERTIVE — reports test results as facts.
      computability_class: IO-BOUND — terminates when pytest process terminates.
        Bounded by pytest's own timeout (if configured) and the test suite size.
      abstraction_bargain: callers receive {passed, failed, pass_rate, output};
        they don't need to parse pytest stdout.
    """
    python = sandbox_venv / "bin" / "python"
    if not python.exists():
        return {"passed": 0, "failed": 0, "pass_rate": 0.0,
                "output": f"Python not found at {python}"}

    try:
        result = subprocess.run(
            [
                str(python), "-m", "pytest", str(test_dir),
                "--tb=short", "-q", "--no-header",
                "--json-report", f"--json-report-file={report_path}",
            ],
            capture_output=True,
            text=True,
            timeout=120,
        )
        parsed = _parse_pytest_json(report_path)
        # Supplement with stdout for error messages not in JSON
        parsed["output"] = result.stdout[-4000:] + result.stderr[-1000:]
        return parsed
    except subprocess.TimeoutExpired:
        return {"passed": 0, "failed": 0, "pass_rate": 0.0,
                "output": "pytest timed out after 120s"}
    except FileNotFoundError as e:
        return {"passed": 0, "failed": 0, "pass_rate": 0.0,
                "output": f"pytest not found: {e}"}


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

    Precondition (CAL FTT-CAL-05):
      target_dir and test_dir are non-empty strings.
      num_tests >= 1.
      threshold in (0, 1] if provided.

    Loop invariant — CALIBRATION_LOOP_INVARIANT:
      At the start of iteration i (0-indexed), `attempt` == i,
      `best_pass_rate` is the maximum pass_rate achieved across attempts 0..i-1,
      and `raw_tests` is the most recently generated test code.
      Invariant holds at entry (attempt=0, best_pass_rate=0.0)
      and at exit (attempt <= config.max_retries).
      The loop is bounded: terminates in at most config.max_retries iterations.
      Minsky certification: CERTIFIED FINITE.

    FA praxis:
      speech_act: COMMISSIVE — commits to returning AmplifyResult.
      computability_class: FINITE — bounded by config.max_retries.
      abstraction_bargain: callers receive AmplifyResult, not sandbox internals.
        The price: intermediate calibration states are not observable.
    """
    assert target_dir, "target_dir must be non-empty"
    assert test_dir, "test_dir must be non-empty"
    assert num_tests >= 1, "num_tests must be >= 1"

    if config is None:
        config = Config.from_env()
    if threshold is None:
        threshold = config.pass_threshold
    assert 0.0 < threshold <= 1.0, "threshold must be in (0, 1]"

    # ── Gather source code ────────────────────────────────────────────────────
    src_files = sorted(Path(target_dir).rglob("*.py"))[:20]
    src_text = "\n".join(
        f.read_text(encoding="utf-8", errors="replace") for f in src_files if f.exists()
    )[:8000]

    # ── Gather installed tools ────────────────────────────────────────────────
    try:
        pip_list = subprocess.check_output(
            [sys.executable, "-m", "pip", "list", "--format=freeze"],
            timeout=30
        ).decode()
        test_tools = [
            line.split("==")[0] for line in pip_list.splitlines()
            if any(p in line.lower() for p in
                   ["pytest", "hypothesis", "mutmut", "deal", "atheris",
                    "bandit", "chaostoolkit", "tox", "safety"])
        ]
    except Exception:
        test_tools = ["pytest"]

    scan: ScanResult = scan_test_dir(test_dir)
    covered_stages = [n for n, c in scan.coverage_report.by_stage.items() if c.covered]

    # ── Generate initial tests ─────────────────────────────────────────────────
    print("🚀 Generating tests...")
    generate_prompt = GENERATE_PROMPT.format(num_tests=num_tests)
    user_input = (
        f"Source code:\n{src_text}\n\n"
        f"Available test tools: {test_tools}\n"
        f"Already covered stages: {covered_stages}"
    )
    llm_result = call_llm(generate_prompt, user_input, config)
    llm_errors: list[str] = []
    if not llm_result.success:
        llm_errors.append(f"Initial generation failed: {llm_result.error}")
        return AmplifyResult(
            attempts=0, best_pass_rate=0.0, threshold_reached=False,
            committed=False, commit_blocked_by=None,
            cal_audit=None, fa_audit=None, fsve_tensor=None,
            llm_errors=llm_errors, smoke_issues=[], dry_run=dry_run,
        )

    raw_tests = _clean_code(llm_result.text or "")

    if dry_run:
        print("🔍 DRY RUN — showing first 500 chars of generated tests:")
        print(raw_tests[:500] + ("..." if len(raw_tests) > 500 else ""))
        # Still run compliance gates in dry-run mode (non-blocking)
        cal_audit = _run_cal_if_enabled(raw_tests, config, dry_run=True)
        fa_audit = _run_fa_if_enabled(raw_tests, config, dry_run=True)
        return AmplifyResult(
            attempts=0, best_pass_rate=0.0, threshold_reached=False,
            committed=False, commit_blocked_by=None,
            cal_audit=cal_audit, fa_audit=fa_audit, fsve_tensor=None,
            llm_errors=[], smoke_issues=[], dry_run=True,
        )

    # ── Calibration loop in sandbox ──────────────────────────────────────────
    best_pass_rate = 0.0
    threshold_reached = False
    final_raw_tests = raw_tests
    smoke_issues: list[str] = []

    with tempfile.TemporaryDirectory() as tmpdir:
        sandbox = Path(tmpdir)
        venv = sandbox / "venv"
        report_path = sandbox / "pytest_report.json"

        # Build sandbox venv
        try:
            subprocess.run(
                [sys.executable, "-m", "venv", str(venv)],
                check=True, capture_output=True, timeout=60,
            )
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
            smoke_issues.append(f"venv creation failed: {e}")
            return AmplifyResult(
                attempts=0, best_pass_rate=0.0, threshold_reached=False,
                committed=False, commit_blocked_by=None,
                cal_audit=None, fa_audit=None, fsve_tensor=None,
                llm_errors=[], smoke_issues=smoke_issues, dry_run=False,
            )

        pip = venv / "bin" / "pip"
        # Install test tools; per-package failures are non-fatal
        for tool in test_tools:
            try:
                subprocess.run(
                    [str(pip), "install", tool, "--quiet"],
                    check=True, capture_output=True, timeout=60,
                )
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
                smoke_issues.append(f"sandbox install failed for {tool}: {e}")

        # Copy source code into sandbox
        shutil.copytree(Path(target_dir), sandbox / target_dir, dirs_exist_ok=True)

        sandbox_test_dir = sandbox / test_dir
        sandbox_test_dir.mkdir(parents=True, exist_ok=True)
        sandbox_test_file = sandbox_test_dir / "test_amplified.py"
        sandbox_test_file.write_text(raw_tests, encoding="utf-8")

        attempt = 0
        # CALIBRATION_LOOP_INVARIANT holds: attempt=0, best_pass_rate=0.0
        while attempt < config.max_retries:
            print(f"\n🧪 Sandbox pytest run (attempt {attempt + 1}/{config.max_retries})...")
            result = _run_pytest_in_sandbox(sandbox_test_dir, venv, report_path)
            pass_rate = result["pass_rate"]
            if pass_rate > best_pass_rate:
                best_pass_rate = pass_rate
                final_raw_tests = sandbox_test_file.read_text(encoding="utf-8")
            print(f"   Passed: {result['passed']}, Failed: {result['failed']} ({pass_rate:.1%})")

            if pass_rate >= threshold:
                threshold_reached = True
                break

            # Fix loop — request LLM repair
            print("🔧 Requesting LLM fix...")
            fix_input = f"Test output:\n{result['output'][-4000:]}"
            fix_result = call_llm(FIX_PROMPT, fix_input, config)
            if not fix_result.success:
                llm_errors.append(f"Fix attempt {attempt + 1} failed: {fix_result.error}")
                break
            raw_tests = _clean_code(fix_result.text or "")
            sandbox_test_file.write_text(raw_tests, encoding="utf-8")
            attempt += 1
            # CALIBRATION_LOOP_INVARIANT holds: attempt incremented, best_pass_rate updated

        # CALIBRATION_LOOP_INVARIANT holds at exit: attempt <= max_retries

    # ── Compliance gates ──────────────────────────────────────────────────────
    cal_audit = _run_cal_if_enabled(final_raw_tests, config, dry_run=False)
    fa_audit = _run_fa_if_enabled(final_raw_tests, config, dry_run=False)
    commit_blocked_by: Optional[str] = None

    if cal_audit and cal_audit.action_taken == "BLOCK":
        commit_blocked_by = "CAL"
        print(f"🚫 CAL gate BLOCKED commit: {len(cal_audit.findings)} finding(s)")
    elif fa_audit and fa_audit.action_taken == "BLOCK":
        commit_blocked_by = "FA"
        print(f"🚫 FA gate BLOCKED commit: {len(fa_audit.findings)} finding(s)")

    # ── FSVE ScoreTensor ──────────────────────────────────────────────────────
    # Temporal Momentum: load previous EV from last manifest if present
    previous_ev = _load_previous_ev()
    fragile_count = 0  # magnify tracks fragility; amplify gets it from manifest
    fsve_tensor = compute_score_tensor(
        coverage_fraction=scan.coverage_report.composite_testable_fraction,
        pass_rate=best_pass_rate,
        fragile_packages=fragile_count,
        total_packages=0,
        previous_ev=previous_ev,
        volatility_cap=config.fsve_tm_volatility_cap,
    )

    if fsve_tensor.fmia_status != "OK":
        print(f"⚠️  FSVE FMIA-G17 Volatility Inhibition fired — EV capped at {fsve_tensor.ev}")

    # ── Commit ────────────────────────────────────────────────────────────────
    committed = False
    if threshold_reached and not commit_blocked_by:
        dest = Path(test_dir) / "test_amplified.py"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(final_raw_tests, encoding="utf-8")
        committed = True
        print(f"✅ Committed to {dest}")
    elif not threshold_reached:
        fallback = Path("last_amplified_attempt.py")
        fallback.write_text(final_raw_tests, encoding="utf-8")
        print(f"⚠️  Threshold not reached. Best: {best_pass_rate:.1%}. Saved to {fallback}")
    else:
        print(f"🚫 Commit blocked by {commit_blocked_by} gate.")

    # ── Write manifest ────────────────────────────────────────────────────────
    input_hash = hashlib.sha256(user_input.encode()).hexdigest()[:16]
    manifest = write_manifest(
        role="amplify",
        input_task_hash=input_hash,
        cal_audit=cal_audit,
        fa_audit=fa_audit,
        fsve_tensor=fsve_tensor,
        smoke_test_issues=smoke_issues + llm_errors,
        dry_run=False,
    )

    return AmplifyResult(
        attempts=attempt + 1,
        best_pass_rate=best_pass_rate,
        threshold_reached=threshold_reached,
        committed=committed,
        commit_blocked_by=commit_blocked_by,
        cal_audit=cal_audit,
        fa_audit=fa_audit,
        fsve_tensor=fsve_tensor,
        llm_errors=llm_errors,
        smoke_issues=smoke_issues,
        dry_run=False,
        manifest=manifest,
    )


# ── Helpers ───────────────────────────────────────────────────────────────────

def _clean_code(raw: str) -> str:
    """Strip markdown code fences from LLM output."""
    if "```" in raw:
        parts = raw.split("```")
        # Take the content after the first fence marker
        if len(parts) > 1:
            code = parts[1]
            if code.startswith("python\n"):
                code = code[len("python\n"):]
            return code.strip()
    return raw.strip()


def _run_cal_if_enabled(
    source_code: str,
    config: Config,
    dry_run: bool,
) -> Optional[CalAuditResult]:
    """Run CAL gate if config.cal_compliance is True (or skip_compliance overrides)."""
    if config.skip_compliance:
        print("⚠️  --skip-compliance active: CAL gate bypassed")
        return None
    if not config.cal_compliance:
        return None
    print(f"🔬 Running CAL gate (tier={config.cal_tier}, dry_run={dry_run})...")
    result = run_cal_gate(source_code, tier=config.cal_tier, dry_run=dry_run)
    status_icon = "✅" if result.overall_status == "PASS" else ("⚠️" if result.overall_status == "WARN" else "❌")
    print(f"   {status_icon} CAL: {result.checks_passed} passed, {result.checks_failed} failed → {result.action_taken}")
    return result


def _run_fa_if_enabled(
    source_code: str,
    config: Config,
    dry_run: bool,
) -> Optional[FaAuditResult]:
    """Run FA gate if config.fa_compliance is True (or skip_compliance overrides)."""
    if config.skip_compliance:
        return None
    if not config.fa_compliance:
        return None
    print(f"🔬 Running FA gate (tier={config.fa_tier}, dry_run={dry_run})...")
    result = run_fa_gate(source_code, tier=config.fa_tier, dry_run=dry_run)
    status_icon = "✅" if result.overall_status == "PASS" else ("⚠️" if result.overall_status == "WARN" else "❌")
    print(f"   {status_icon} FA: FQI={result.fqi_score} ({result.fqi_rating}), {result.praxis_checks_failed} failed → {result.action_taken}")
    return result


def _load_previous_ev() -> Optional[float]:
    """
    Load the previous run's EV from compliance_manifest.json, if present.
    Returns None if manifest is absent or malformed.
    """
    manifest_path = Path("compliance_manifest.json")
    if not manifest_path.exists():
        return None
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        fsve = data.get("fsve_score")
        if fsve and isinstance(fsve, dict):
            ev = fsve.get("ev")
            if isinstance(ev, (int, float)):
                return float(ev)
    except Exception:
        pass
    return None
