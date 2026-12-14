#!/usr/bin/env python3
"""Mutation check: can the test suite FAIL? (method: UVM `mutation_check.py`, adapted.)

Copies the package, injects ONE deliberate bug at a time, runs the fast test suites against the copy
and reports whether any test noticed. A SURVIVOR is a hole in the tests (or an equivalent mutant) and
makes the script exit non-zero. `mutmut` has never been run on this repo; this is the dependency-free check.

Usage:  python tools/mutation_check.py [--only SUBSTRING] [--list] [--suites tests/unit tests/oracle ...]
Each mutant is "(file, description, old text that occurs EXACTLY once, replacement)". If a pattern no
longer occurs exactly once the mutant is SKIPPED and reported (the code changed; update the table).
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "src" / "abzu_evidence"

DEFAULT_SUITES = ["tests/unit", "tests/contract", "tests/mutation", "tests/oracle", "tests/invariants",
                  "tests/redteam/test_rt_llm.py", "tests/redteam/test_rt_pypi_magnify.py",
                  "tests/redteam/test_rt_amplify_sandbox.py", "tests/redteam/test_rt_cli_totality.py", "tests/redteam/test_rt_install_argv.py",
                  "tests/redteam/test_rt_package_provenance.py", "tests/integration/test_exit_contract.py", "tests/redteam/test_rt_scanner_gates_state.py"]

MUTANTS = [
    # file, description, old, new
    ("pypi_checker.py", "name regex allows 101 chars", "{0,98}[A-Za-z0-9])?\")", "{0,99}[A-Za-z0-9])?\")"),
    ("pypi_checker.py", "name regex drops the '-' character", "[A-Za-z0-9._-]{0,98}", "[A-Za-z0-9._]{0,98}"),
    ("pypi_checker.py", "name regex lets a name start with '-'", "r\"[A-Za-z0-9](?:", "r\"[A-Za-z0-9-](?:"),
    ("pypi_checker.py", "freshness decay turns into growth", "raw_score = 1.0 - (age_days", "raw_score = 1.0 + (age_days"),
    ("pypi_checker.py", "stale (score 0) counts as fresh", "fresh = freshness_score > 0.0", "fresh = freshness_score >= 0.0"),
    ("pypi_checker.py", "hostile names reach the network", "    require(is_valid_package_name(package_name), f\"invalid package name: {package_name!r}\")\n", ""),
    ("magnify.py", "pip install loses its '--' guard", "\"install\", \"--\", r.package_name", "\"install\", r.package_name"),
    ("magnify.py", "hostile LLM names are kept", "candidates = [c for c in candidates if is_valid_package_name(c)]", "pass"),
    ("magnify.py", "candidate cap removed", "[:max_packages]   # de-duplicate", "[:10**9]   # de-duplicate"),
    ("llm.py", "non-string LLM content accepted", "if not isinstance(text, str):", "if False:"),
    ("llm.py", "API key echoed into errors", "return message.replace(key, \"[REDACTED]\") if key else message", "return message"),
    ("safety_screen.py", "socket import no longer denied", "\"socket\", \"subprocess\"", "\"subprocess\""),
    ("safety_screen.py", "os.system call no longer denied", "\"os.system\", \"os.popen\"", "\"os.popen\""),
    ("safety_screen.py", "parent-traversal paths no longer flagged", "\"../\", \"/etc/\"", "\"/etc/\""),
    ("safety_screen.py", "dynamic getattr no longer flagged", "if fn.id in DYNAMIC_BUILTINS and not (", "if False and not ("),
    ("safety_screen.py", "alias resolution disabled", "head = aliases.get(node.id, node.id)", "head = node.id"),
    ("amplify.py", "sandbox path escape allowed", "if p.is_absolute() or \"..\" in p.parts:", "if False:"),
    ("amplify.py", "symlinks are followed on copy", "dirs_exist_ok=True, symlinks=True)\n", "dirs_exist_ok=True, symlinks=False)\n"),
    ("amplify.py", "malicious generation is executed", "if screen.parsed and not screen.safe and not dry_run:", "if False:"),
    ("amplify.py", "host HOME leaks into the sandbox", "\"HOME\": str(sandbox),", "\"HOME\": os.environ.get(\"HOME\", \"\"),"),
    ("amplify.py", "threshold above 1 accepted", "require(0.0 < threshold <= 1.0,", "require(True,"),
    ("fsve_score.py", "poisoned history accepted (upper bound)", "and 0.0 <= previous_ev <= 1.0", "and 0.0 <= previous_ev <= 1e9"),
    ("fsve_score.py", "EV is no longer the average", "ev = round((coverage_fraction + pass_rate) / 2.0, 4)", "ev = round((coverage_fraction + pass_rate) / 1.0, 4)"),
    ("fsve_score.py", "VALID threshold moved", "if ev >= 0.70:", "if ev >= 0.50:"),
    ("fsve_score.py", "disk history accepted without range check", "and 0.0 <= ev <= 1.0:", ":"),
    ("config.py", "forge_cq range check loosened", "require(0.0 <= self.forge_cq <= 1.0,", "require(0.0 <= self.forge_cq <= 2.0,"),
    ("cal_gate.py", "loop-invariant look-back shortened", "loop_line - 3): loop_line + 1", "loop_line): loop_line + 1"),
    ("cli.py", "typed errors exit 0", "EXIT_ERROR = 2 ", "EXIT_ERROR = 0 "),
    ("manifest.py", "seal ignores key order", "canonical = json.dumps(manifest, sort_keys=True, default=str)", "canonical = json.dumps(manifest, sort_keys=False, default=str)"),
    ("pkg_provenance.py", "very-new threshold loosened", "VERY_NEW_DAYS = 30 ", "VERY_NEW_DAYS = 3 "),
    ("pkg_provenance.py", "look-alike names no longer HIGH risk", 'if "VERY_NEW_PROJECT" in flags or "NEAR_POPULAR_NAME" in flags:', 'if "VERY_NEW_PROJECT" in flags:'),
    ("pkg_provenance.py", "look-alike distance disabled", "limit = 1 if len(n) <= 6 else 2", "limit = -1"),
    ("pkg_provenance.py", "a popular name is flagged against itself", "    if n in POPULAR:\n        return []\n", ""),
    ("magnify.py", "HIGH-risk packages are installed anyway", 'if config.provenance_policy == "BLOCK_HIGH":\n                    to_install.remove(r)', 'if False:\n                    to_install.remove(r)'),
    ("magnify.py", "unverified installs are not declared", "    if fragile_installed:", "    if False:"),
    ("manifest.py", "declared bypasses dropped from the manifest", '"declared_bypasses": declared_bypasses or [],', '"declared_bypasses": [],'),
    ("forge_audit.py", "no-gate run reads as converged again", 'status = "NOT_APPLICABLE" if not_applicable_reason else "NOT_ASSESSED"', 'status = "CONVERGED"'),
    ("cli.py", "bypass exits 0 again", "EXIT_REVIEW = 3 ", "EXIT_REVIEW = 0 "),
    ("run_provenance.py", "API key leaks into the config digest input", '_SECRET_FIELDS = frozenset({"llm_api_key"})', "_SECRET_FIELDS = frozenset()"),
]


def load(path):
    return Path(path).read_text(encoding="utf-8")


def pattern_status():
    """[(index, ok, reason)] - ok iff the old text occurs exactly once."""
    out = []
    for i, (fname, desc, old, new) in enumerate(MUTANTS):
        n = load(PKG / fname).count(old)
        out.append((i, n == 1, f"{fname}: pattern occurs {n}x" if n != 1 else ""))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--suites", nargs="*", default=DEFAULT_SUITES)
    a = ap.parse_args(argv)
    if a.list:
        for i, (f, d, _, _) in enumerate(MUTANTS):
            print(f"{i:2d}  {f:18s} {d}")
        return 0
    survived, skipped, caught = [], [], 0
    with tempfile.TemporaryDirectory() as tmp:
        for i, (fname, desc, old, new) in enumerate(MUTANTS):
            if a.only and a.only not in desc and a.only not in fname:
                continue
            src = load(PKG / fname)
            if src.count(old) != 1:
                skipped.append(desc)
                print(f"SKIP      {desc}  ({fname}: pattern not found exactly once)")
                continue
            work = Path(tmp) / f"m{i}"
            shutil.copytree(PKG, work / "abzu_evidence", ignore=shutil.ignore_patterns("__pycache__"))
            (work / "abzu_evidence" / fname).write_text(src.replace(old, new, 1), encoding="utf-8")
            env = {**os.environ, "PYTHONPATH": str(work), "PYTHONDONTWRITEBYTECODE": "1"}
            # prove the mutant is the code under test
            probe = subprocess.run([sys.executable, "-c", "import abzu_evidence as a; print(a.__file__)"],
                                   cwd=ROOT, env=env, capture_output=True, text=True)
            if str(work) not in probe.stdout:
                print(f"ERROR     mutant {i} is not being imported ({probe.stdout.strip()})")
                return 2
            p = subprocess.run([sys.executable, "-m", "pytest", *a.suites, "-x", "-q", "-p", "no:cacheprovider",
                                "--no-header", "-o", "addopts=", "--timeout=120"],
                               cwd=ROOT, env=env, capture_output=True, text=True, timeout=900)
            if p.returncode != 0:
                caught += 1
                first = next((ln for ln in p.stdout.splitlines() if ln.startswith("FAILED") or ln.startswith("ERROR")), "")
                print(f"CAUGHT    {desc}\n            by: {first[:110]}")
            else:
                survived.append(desc)
                print(f"SURVIVED  {desc}")
            shutil.rmtree(work, ignore_errors=True)
    total = caught + len(survived)
    print(f"\n{caught} of {total} injected bugs were caught" + (f"; {len(skipped)} skipped" if skipped else "")
          + (f"; SURVIVORS: {survived}" if survived else ""))
    return 1 if survived or skipped else 0


if __name__ == "__main__":
    sys.exit(main())
