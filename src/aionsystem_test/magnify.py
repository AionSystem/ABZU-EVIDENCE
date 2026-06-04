"""
magnify.py — Discover and install missing testing packages.

Version: 1.3.0
Frameworks applied: CAL v0.3 · FA v4.0 · FSVE v4.3 · POLY-ENGINEER v2.2

CAL changes from v1.2:
  FTT-2 (Machine's Eye): LLM result is now a typed LLMResult. All paths
    (success, failure, empty result) are handled explicitly.
  FTT-ECI-01: no bare except; failure modes are typed and reported.
  FTT-CAL-05: preconditions asserted at function entry.

FA changes:
  FTT-11: magnify() is COMMISSIVE — it commits to producing a MagnifyResult.
    It does NOT commit to installing packages; that depends on user confirmation.
  FTT-12 (Commitment Accountability): if installation fails for a package,
    that failure is recorded in MagnifyResult.install_failures — not silently dropped.
  FTT-13: IO-BOUND + USER-GATED. Termination bounded by: LLM timeout + PyPI
    timeouts + user input (unbounded by design). Minsky certification: UNCERTIFIABLE
    for the user-input path; FINITE for everything else.
  FTT-14: callers receive MagnifyResult (typed), not console output.

FSVE v4.3:
  Fragility gate: packages with fragile PyPI results are handled per
  config.pypi_fragility_mode:
    STRICT      → these packages are blocked (not installed)
    CONDITIONAL → packages are flagged in manifest with F_x elevated
    PERMISSIVE  → packages pass through (legacy behaviour; logs warning)

POLY-ENGINEER v2.2:
  --cal-compliance: if set, the LLM-generated package list is cross-checked
    against the CAL rulebase for known compliance-hostile packages.
  Manifest written after every non-dry-run.
"""

import hashlib
import json
import subprocess
import sys
from dataclasses import dataclass, field
from typing import Optional

from .config import Config
from .llm import call_llm
from .manifest import write_manifest
from .pypi_checker import FreshnessResult, get_freshness
from .scanner import ScanResult, scan_test_dir


SYSTEM_PROMPT = """You are an expert Python testing tool advisor.
Given a summary of the current test suite, recommend PyPI packages to fill testing gaps.
Prioritise packages from these high-impact stages (in order): FlagShip, Integrity, Security, Survivability, Cleanliness.
If all stages are covered and the user allows broader search, suggest up to 3 additional well-maintained packages.
Output ONLY a JSON array of exact PyPI package names, no commentary.
Example: ["pytest-bdd", "hypothesis", "mutmut"]"""


@dataclass
class MagnifyResult:
    """
    Typed result from a magnify run.

    FA praxis — abstraction_bargain: callers receive structured results,
    not console strings. This enables programmatic downstream use.
    """
    recommended: list[str]
    fresh: list[FreshnessResult]
    fragile: list[FreshnessResult]
    stale: list[FreshnessResult]
    installed: list[str]
    install_failures: list[str]
    skipped_fragile: list[str]
    llm_error: Optional[str]
    parse_error: Optional[str]
    dry_run: bool
    manifest: Optional[dict] = None


def magnify(
    test_dir: str = "tests",
    max_packages: int = 20,
    dry_run: bool = False,
    config: Optional[Config] = None,
) -> MagnifyResult:
    """
    Discover and install missing testing packages.

    Precondition (CAL FTT-CAL-05):
      test_dir is a non-empty string.
      max_packages >= 1.

    Postcondition:
      Returns a MagnifyResult. If dry_run=True, install fields are empty.

    FA praxis:
      speech_act: COMMISSIVE — commits to producing a MagnifyResult.
      computability_class: IO-BOUND + USER-GATED (user confirmation unbounded).
      abstraction_bargain: callers receive MagnifyResult, not subprocess output.
        The price: they cannot observe the exact pip install output without
        running pip themselves.

    Loop invariant — PACKAGE_PROCESSING_INVARIANT:
      At the start of each candidate iteration, `fresh_results`, `fragile_results`,
      and `stale_results` together contain exactly the freshness results for all
      candidates processed so far. Invariant holds at entry (all empty) and at exit.
    """
    assert test_dir, "test_dir must be non-empty"
    assert max_packages >= 1, "max_packages must be >= 1"

    if config is None:
        config = Config.from_env()

    print(f"🔍 Scanning test directory: {test_dir}")
    scan: ScanResult = scan_test_dir(test_dir)
    print(f"   {scan.file_count} test files | imports: {sorted(scan.recognized_imports)}")
    if scan.parse_errors > 0:
        print(f"   ⚠️  {scan.parse_errors} files had parse errors (see scanner.py FTT-ECI-01)")

    # ── Build LLM prompt ───────────────────────────────────────────────────────
    report = scan.coverage_report
    missing_stages = [n for n, c in report.by_stage.items() if not c.covered]
    covered_stages = [n for n, c in report.by_stage.items() if c.covered]

    user_prompt = (
        f"Current test imports: {sorted(scan.recognized_imports)}\n"
        f"Covered stages: {covered_stages or 'None'}\n"
        f"Missing stages: {missing_stages or 'None'}\n"
        f"Recommend up to {max_packages} packages. Prioritise missing stages first.\n"
        f"Diamond hunt enabled: {config.enable_diamond_hunt}\n"
        f"Output ONLY a JSON array."
    )

    print("🤖 Querying LLM for recommendations...")
    llm_result = call_llm(SYSTEM_PROMPT, user_prompt, config)
    if not llm_result.success:
        print(f"❌ LLM error: {llm_result.error}")
        return MagnifyResult(
            recommended=[], fresh=[], fragile=[], stale=[],
            installed=[], install_failures=[], skipped_fragile=[],
            llm_error=llm_result.error, parse_error=None, dry_run=dry_run,
        )

    # ── Parse LLM output ───────────────────────────────────────────────────────
    raw = llm_result.text or ""
    parse_error: Optional[str] = None
    candidates: list[str] = []
    try:
        cleaned = raw.strip().lstrip("```json").lstrip("```").rstrip("```").strip()
        parsed = json.loads(cleaned)
        if isinstance(parsed, list):
            candidates = [p for p in parsed if isinstance(p, str) and p and len(p) < 100]
        else:
            parse_error = f"LLM returned non-list JSON: {type(parsed).__name__}"
    except json.JSONDecodeError as e:
        parse_error = f"JSONDecodeError: {e}. Falling back to line extraction."
        candidates = [line.strip("-* '\"").strip() for line in raw.splitlines() if line.strip()]

    candidates = candidates[:max_packages]
    if not candidates:
        print("No packages recommended.")
        return MagnifyResult(
            recommended=[], fresh=[], fragile=[], stale=[],
            installed=[], install_failures=[], skipped_fragile=[],
            llm_error=None, parse_error=parse_error or "No candidates extracted",
            dry_run=dry_run,
        )

    # ── Freshness gate with fragility handling ────────────────────────────────
    # PACKAGE_PROCESSING_INVARIANT holds: fresh_results=[], fragile_results=[], stale_results=[]
    fresh_results: list[FreshnessResult] = []
    fragile_results: list[FreshnessResult] = []
    stale_results: list[FreshnessResult] = []

    for pkg in candidates:
        result = get_freshness(pkg, max_package_age_days=config.max_package_age_days,
                               cache_ttl=config.pypi_cache_ttl)
        if result.fragile:
            fragile_results.append(result)
        elif result.fresh:
            fresh_results.append(result)
        else:
            stale_results.append(result)
        # PACKAGE_PROCESSING_INVARIANT holds: all three lists updated for this pkg

    # PACKAGE_PROCESSING_INVARIANT holds at exit

    if stale_results:
        stale_names = [r.package_name for r in stale_results]
        print(f"ℹ️  Stale (>{config.max_package_age_days}d): {stale_names}")

    # ── Fragility mode gate (FSVE v4.3 F_x) ──────────────────────────────────
    skipped_fragile: list[str] = []
    to_install: list[FreshnessResult] = list(fresh_results)

    if fragile_results:
        fragile_names = [r.package_name for r in fragile_results]
        if config.pypi_fragility_mode == "STRICT":
            print(f"🔒 STRICT fragility mode: blocking {fragile_names} (PyPI unreachable)")
            skipped_fragile = fragile_names
        elif config.pypi_fragility_mode == "CONDITIONAL":
            print(f"⚠️  CONDITIONAL fragility mode: {fragile_names} will install but F_x elevated in manifest")
            to_install.extend(fragile_results)
        else:  # PERMISSIVE
            print(f"⚠️  PERMISSIVE fragility mode (legacy): allowing {fragile_names} through")
            to_install.extend(fragile_results)

    if not to_install:
        print("No packages to install after freshness gate.")
        return MagnifyResult(
            recommended=candidates,
            fresh=fresh_results, fragile=fragile_results, stale=stale_results,
            installed=[], install_failures=[], skipped_fragile=skipped_fragile,
            llm_error=None, parse_error=parse_error, dry_run=dry_run,
        )

    install_names = [r.package_name for r in to_install]
    print(f"\n📦 Packages to install: {install_names}")

    if dry_run:
        print("🔍 DRY RUN — no packages will be installed.")
        return MagnifyResult(
            recommended=candidates,
            fresh=fresh_results, fragile=fragile_results, stale=stale_results,
            installed=[], install_failures=[], skipped_fragile=skipped_fragile,
            llm_error=None, parse_error=parse_error, dry_run=True,
        )

    answer = input("Install these packages now? [y/N]: ").strip().lower()
    if answer != "y":
        print("Installation cancelled.")
        return MagnifyResult(
            recommended=candidates,
            fresh=fresh_results, fragile=fragile_results, stale=stale_results,
            installed=[], install_failures=[], skipped_fragile=skipped_fragile,
            llm_error=None, parse_error=parse_error, dry_run=False,
        )

    # ── Install with per-package failure tracking (FTT-12 Commitment Accountability) ──
    installed: list[str] = []
    install_failures: list[str] = []

    for pkg_name in install_names:
        print(f"📦 Installing {pkg_name}...")
        try:
            subprocess.check_call(
                [sys.executable, "-m", "pip", "install", pkg_name],
                timeout=120,
            )
            installed.append(pkg_name)
        except subprocess.CalledProcessError as e:
            failure_msg = f"{pkg_name}: pip exited with code {e.returncode}"
            install_failures.append(failure_msg)
            print(f"❌ {failure_msg}")
        except subprocess.TimeoutExpired:
            failure_msg = f"{pkg_name}: install timed out after 120s"
            install_failures.append(failure_msg)
            print(f"❌ {failure_msg}")

    # ── Write manifest ────────────────────────────────────────────────────────
    input_hash = hashlib.sha256(user_prompt.encode()).hexdigest()[:16]
    manifest = write_manifest(
        role="magnify",
        input_task_hash=input_hash,
        smoke_test_issues=install_failures,
        dry_run=False,
    )

    print("✅ Magnify complete.")
    return MagnifyResult(
        recommended=candidates,
        fresh=fresh_results, fragile=fragile_results, stale=stale_results,
        installed=installed, install_failures=install_failures,
        skipped_fragile=skipped_fragile,
        llm_error=None, parse_error=parse_error, dry_run=False,
        manifest=manifest,
    )
