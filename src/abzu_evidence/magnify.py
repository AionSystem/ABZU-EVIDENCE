"""
magnify.py — v1.4

FORGE v2.1 / PDE v0.5 findings resolved:
  DT axis (D, U): freshness_score (continuous decay signal) was computed
    but never surfaced. magnify now prints freshness scores alongside
    the binary fresh/stale classification.
  SA (manifest): write_manifest now receives ForgeAuditResult.
  Config is frozen; no mutation post-construction.
"""

import hashlib
import json
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

from ._text import strip_code_fence
from ._validation import require
from .config import Config
from .forge_audit import merge_gate_registers
from .llm import call_llm
from .manifest import gate_status_for, write_manifest
from .pkg_provenance import assess
from .pypi_checker import FreshnessResult, get_freshness, get_provenance_info, is_valid_package_name
from .run_provenance import build_run_context
from .scanner import ScanResult, scan_test_dir


SYSTEM_PROMPT = """You are an expert Python testing tool advisor.
Given a summary of the current test suite, recommend PyPI packages to fill testing gaps.
Prioritise packages from these high-impact stages (in order): FlagShip, Integrity, Security, Survivability, Cleanliness.
If all stages are covered and diamond hunt is enabled, suggest up to 3 additional well-maintained packages.
Output ONLY a JSON array of exact PyPI package names, no commentary."""


@dataclass
class MagnifyResult:
    recommended: list
    fresh: list
    fragile: list
    stale: list
    installed: list
    install_failures: list
    skipped_fragile: list
    llm_error: Optional[str]
    parse_error: Optional[str]
    dry_run: bool
    manifest: Optional[dict] = None
    rejected: list = field(default_factory=list)   # candidate names refused as not plain PEP 508 names
    provenance: dict = field(default_factory=dict)          # name -> provenance signals (risk, flags, first release ...)
    blocked_provenance: list = field(default_factory=list)  # names withheld because their provenance looked HIGH risk
    declared_bypasses: list = field(default_factory=list)   # every control that was relaxed for this run
    timing: dict = field(default_factory=dict)              # volatile facts (PyPI fetch times); excluded from determinism checks


def magnify(
    test_dir: str = "tests",
    max_packages: int = 20,
    dry_run: bool = False,
    config: Optional[Config] = None,
) -> MagnifyResult:
    """
    Discover and install missing testing packages.

    v1.4: freshness_score surfaced in output; manifest receives ForgeAuditResult.

    Precondition: test_dir non-empty, max_packages >= 1.

    Loop invariant — PACKAGE_PROCESSING_INVARIANT:
      At start of each candidate iteration, fresh_results + fragile_results
      + stale_results covers all candidates processed so far.
      Holds at entry (all empty) and exit.

    FA praxis:
      speech_act: COMMISSIVE — commits to returning MagnifyResult.
      computability_class: IO-BOUND + USER-GATED.
      abstraction_bargain: callers receive MagnifyResult; subprocess and
        network calls are hidden. The price: raw pip output not forwarded.
    """
    require(test_dir, "test_dir must be non-empty")
    require(max_packages >= 1, f"max_packages must be >= 1, got {max_packages}")

    if config is None:
        config = Config.from_env()
    prov: dict = {}
    blocked_prov: list = []
    bypasses: list = []
    fetch_times: dict = {}

    print(f"🔍 Scanning: {test_dir}")
    scan: ScanResult = scan_test_dir(test_dir)
    print(f"   {scan.file_count} files | imports: {sorted(scan.recognized_imports)}")
    if scan.parse_errors > 0:
        print(f"   ⚠️  {scan.parse_errors} parse error(s)")

    report = scan.coverage_report
    missing_stages = [n for n, c in report.by_stage.items() if not c.covered]
    covered_stages = [n for n, c in report.by_stage.items() if c.covered]

    user_prompt = (
        f"Covered stages: {covered_stages or 'None'}\n"
        f"Missing stages: {missing_stages or 'None'}\n"
        f"Recommend up to {max_packages} packages.\n"
        f"Diamond hunt: {config.enable_diamond_hunt}\nOutput ONLY a JSON array."
    )

    print("🤖 Querying LLM...")
    llm_result = call_llm(SYSTEM_PROMPT, user_prompt, config)
    if not llm_result.success:
        return MagnifyResult(
            recommended=[], fresh=[], fragile=[], stale=[],
            installed=[], install_failures=[], skipped_fragile=[],
            llm_error=llm_result.error, parse_error=None, dry_run=dry_run,
        )

    raw = llm_result.text or ""
    parse_error: Optional[str] = None
    candidates: list = []
    try:
        cleaned = strip_code_fence(raw)
        parsed = json.loads(cleaned)
        candidates = [p for p in (parsed if isinstance(parsed, list) else []) if isinstance(p, str) and p and len(p) < 100]
    except json.JSONDecodeError as e:
        parse_error = f"JSONDecodeError: {e}"
        candidates = [ln.strip("-* '\"").strip() for ln in raw.splitlines() if ln.strip()]

    # Red-team R-M1: never let an LLM-supplied string reach a URL or a pip argv unless it is a plain name.
    rejected = [c for c in candidates if not is_valid_package_name(c)]
    candidates = [c for c in candidates if is_valid_package_name(c)]
    candidates = list(dict.fromkeys(candidates))[:max_packages]   # de-duplicate, keep order
    if not candidates:
        return MagnifyResult(
            recommended=[], fresh=[], fragile=[], stale=[],
            installed=[], install_failures=[], skipped_fragile=[],
            llm_error=None, parse_error=parse_error or "No candidates", dry_run=dry_run,
            rejected=rejected, provenance=prov, blocked_provenance=blocked_prov, declared_bypasses=bypasses, timing={"pypi_fetched_at": fetch_times},
        )

    # PACKAGE_PROCESSING_INVARIANT holds: fresh=[], fragile=[], stale=[]
    fresh_results: list = []
    fragile_results: list = []
    stale_results: list = []

    for pkg in candidates:
        result = get_freshness(pkg, max_package_age_days=config.max_package_age_days,
                               cache_ttl=config.pypi_cache_ttl)
        if result.fragile:
            fragile_results.append(result)
        elif result.fresh:
            fresh_results.append(result)
        else:
            stale_results.append(result)
    # PACKAGE_PROCESSING_INVARIANT holds at exit

    # DT finding fix: surface freshness_score (continuous), not just binary
    if fresh_results:
        print(f"✅ Fresh packages (with decay scores):")
        for r in fresh_results:
            print(f"   {r.package_name}: score={r.freshness_score:.2f}, age={r.age_days}d")
    if stale_results:
        print(f"⏰ Stale (>{config.max_package_age_days}d): {[r.package_name for r in stale_results]}")

    skipped_fragile: list = []
    to_install: list = list(fresh_results)

    if fragile_results:
        fragile_names = [r.package_name for r in fragile_results]
        if config.pypi_fragility_mode == "STRICT":
            print(f"🔒 STRICT: blocking fragile packages {fragile_names}")
            skipped_fragile = fragile_names
        elif config.pypi_fragility_mode == "CONDITIONAL":
            print(f"⚠️  CONDITIONAL: {fragile_names} — F_x elevated in manifest")
            to_install.extend(fragile_results)
        else:
            print(f"⚠️  PERMISSIVE: {fragile_names} allowed through")
            to_install.extend(fragile_results)

    # ── Provenance (threat model N5 / task T4): freshness is not authenticity ───────────────────
    if config.enable_diamond_hunt:
        bypasses.append({"kind": "DIAMOND_HUNT_ENABLED", "detail": "the LLM was asked for less-known packages, "
                         "where look-alike packages are most likely to hide"})
    fragile_installed = [r.package_name for r in fragile_results if r in to_install]
    if fragile_installed:
        bypasses.append({"kind": "UNVERIFIED_PYPI_LOOKUP_INSTALLED", "mode": config.pypi_fragility_mode,
                         "packages": fragile_installed,
                         "detail": "release age could not be confirmed (PyPI unreachable or malformed answer)"})
    if config.provenance_policy == "OFF":
        bypasses.append({"kind": "PROVENANCE_CHECK_DISABLED", "packages": [r.package_name for r in to_install]})
    else:
        for r in list(to_install):
            pv = assess(r.package_name, get_provenance_info(r.package_name))
            pv_dict = pv.to_dict()
            fetch_times[r.package_name] = pv_dict.pop("fetched_at")   # volatile: kept out of the deterministic result
            prov[r.package_name] = pv_dict
            if pv.risk == "HIGH":
                if config.provenance_policy == "BLOCK_HIGH":
                    to_install.remove(r)
                    blocked_prov.append(r.package_name)
                else:
                    bypasses.append({"kind": "PROVENANCE_GATE_OVERRIDDEN", "policy": config.provenance_policy,
                                     "packages": [r.package_name], "flags": list(pv.flags)})
        if prov:
            print("🧬 Provenance (heuristic, not proof): "
                  + ", ".join(f"{n}={v['risk']}" + (f"[{','.join(v['flags'])}]" if v["flags"] else "") for n, v in prov.items()))
        if blocked_prov:
            print(f"🛑 Withheld as HIGH risk (very new project or look-alike of a popular name): {blocked_prov}. "
                  "Set --provenance-policy WARN to override; the override is recorded in the manifest.")

    if not to_install:
        return MagnifyResult(
            recommended=candidates, fresh=fresh_results, fragile=fragile_results,
            stale=stale_results, installed=[], install_failures=[],
            skipped_fragile=skipped_fragile, llm_error=None,
            parse_error=parse_error, dry_run=dry_run,
            rejected=rejected, provenance=prov, blocked_provenance=blocked_prov, declared_bypasses=bypasses, timing={"pypi_fetched_at": fetch_times},
        )

    if dry_run:
        print(f"🔍 DRY RUN — would install: {[r.package_name for r in to_install]}")
        return MagnifyResult(
            recommended=candidates, fresh=fresh_results, fragile=fragile_results,
            stale=stale_results, installed=[], install_failures=[],
            skipped_fragile=skipped_fragile, llm_error=None,
            parse_error=parse_error, dry_run=True,
            rejected=rejected, provenance=prov, blocked_provenance=blocked_prov, declared_bypasses=bypasses, timing={"pypi_fetched_at": fetch_times},
        )

    labelled = [r.package_name + (f" ({prov[r.package_name]['risk']} risk)" if prov.get(r.package_name, {}).get("risk", "LOW") != "LOW" else "")
                for r in to_install]
    answer = input(f"Install {labelled}? [y/N]: ").strip().lower()
    if answer != "y":
        print("Cancelled.")
        return MagnifyResult(
            recommended=candidates, fresh=fresh_results, fragile=fragile_results,
            stale=stale_results, installed=[], install_failures=[],
            skipped_fragile=skipped_fragile, llm_error=None,
            parse_error=parse_error, dry_run=False,
            rejected=rejected, provenance=prov, blocked_provenance=blocked_prov, declared_bypasses=bypasses, timing={"pypi_fetched_at": fetch_times},
        )

    installed: list = []
    install_failures: list = []
    for r in to_install:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "--", r.package_name], timeout=120)
            installed.append(r.package_name)
        except Exception as e:
            install_failures.append(f"{r.package_name}: {e}")
            print(f"❌ {r.package_name}: {e}")

    fragile_count = len(fragile_results)
    input_hash = hashlib.sha256(user_prompt.encode()).hexdigest()[:16]
    forge_result = merge_gate_registers(
        None, None,
        forge_cq=config.forge_cq, forge_uq=config.forge_uq,
        not_applicable_reason="magnify installs packages and generates no code to gate",
        pde_scan_profile=config.pde_scan_profile,
    )
    manifest = write_manifest(
        role="magnify",
        input_task_hash=input_hash,
        forge_result=forge_result,
        smoke_test_issues=install_failures,
        manifest_dir=config.manifest_dir,
        dry_run=False,
        gate_status=gate_status_for("magnify", False, False, False, forge_result, None),
        provenance={n: {**d, "fetched_at": fetch_times.get(n)} for n, d in prov.items()}, declared_bypasses=bypasses,
        run_context=build_run_context(config, [llm_result.model_reported] if llm_result.model_reported else []),
    )

    return MagnifyResult(
        recommended=candidates, fresh=fresh_results, fragile=fragile_results,
        stale=stale_results, installed=installed, install_failures=install_failures,
        skipped_fragile=skipped_fragile, llm_error=None,
        parse_error=parse_error, dry_run=False, manifest=manifest, rejected=rejected,
        provenance=prov, blocked_provenance=blocked_prov, declared_bypasses=bypasses, timing={"pypi_fetched_at": fetch_times},
    )
