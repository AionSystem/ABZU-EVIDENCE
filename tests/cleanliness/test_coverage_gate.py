"""Coverage gate on the real package.

One slow test runs the rest of the suite under `coverage` (branch mode) in a subprocess and checks
per-module and overall thresholds. every package module must have a floor (test_every_source_module_is_accounted_for); the overall
floor is the project's `fail_under` in pyproject.toml.
"""
import json
import os
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
PKG = "abzu_evidence"

# the inner coverage run executes the whole suite, subprocess-heavy red-team tests included
pytestmark = pytest.mark.timeout(900)

# Branch-coverage floors (fraction) for modules that are expected to be well covered.
MODULE_FLOORS = {
    "pde_types": 0.90, "fsve_score": 0.90, "cal_gate": 0.80, "fa_gate": 0.90, "forge_audit": 0.85,
    "manifest": 0.90, "pypi_checker": 0.90, "stages": 0.90, "scanner": 0.85, "config": 0.85,
    "llm": 0.85, "magnify": 0.85, "amplify": 0.75, "cli": 0.90, "_text": 0.90, "_validation": 0.90, "safety_screen": 0.90, "container": 0.60, "pkg_provenance": 0.90, "run_provenance": 0.85,
    # sandbox subpackage (stems; __main__ is exercised through subprocesses, which coverage does not follow)
    "sandbox/audit": 0.85, "sandbox/canonical": 0.90, "sandbox/profile": 0.85, "sandbox/registry": 0.85, "sandbox/backends": 0.60, "sandbox/concurrency": 0.85,
    "sandbox/sandbox": 0.75, "sandbox/errors": 0.90, "sandbox/version": 0.90, "sandbox/adapter_amplify": 0.0, "sandbox/__main__": 0.0,
}


def settings():
    return tomllib.loads((ROOT / "pyproject.toml").read_text())["tool"]["coverage"]


def test_coverage_config_declares_branch_mode_and_package_source():
    run = settings()["run"]
    assert run["branch"] is True and run["source"] == [PKG]


def test_coverage_floor_is_meaningful():
    assert 0.5 <= settings()["report"]["fail_under"] / 100 <= 1.0


@pytest.fixture(scope="module")
def cov_data(tmp_path_factory):
    d = tmp_path_factory.mktemp("cov")
    env = {**os.environ, "COVERAGE_FILE": str(d / ".coverage")}
    run = subprocess.run(
        [sys.executable, "-m", "coverage", "run", "-m", "pytest", "tests", "-q", "-p", "no:cacheprovider",
         "--ignore=tests/cleanliness", "--ignore=tests/performance", "--ignore=tests/security/test_bandit_static.py"],
        cwd=ROOT, env=env, capture_output=True, text=True, timeout=600)
    assert run.returncode == 0, run.stdout[-1500:]
    out = d / "cov.json"
    subprocess.run([sys.executable, "-m", "coverage", "json", "-o", str(out)], cwd=ROOT, env=env, check=True,
                   capture_output=True)
    return json.loads(out.read_text())


def branch_cov(entry):
    s = entry["summary"]
    covered = s.get("covered_branches", 0) + s.get("covered_lines", 0)
    total = s.get("num_branches", 0) + s.get("num_statements", 0)
    return 1.0 if total == 0 else covered / total


def module(data, name):
    for fname, entry in data["files"].items():
        if fname.endswith(f"/{PKG}/{name}.py"):
            return entry
    raise AssertionError(f"{name}.py missing from coverage report")


@pytest.mark.slow
@pytest.mark.parametrize("name,floor", sorted(MODULE_FLOORS.items()))
def test_module_branch_coverage_floor(cov_data, name, floor):
    cov = branch_cov(module(cov_data, name))
    assert cov >= floor, f"{name}: {cov:.2%} < {floor:.0%}"


@pytest.mark.slow
def test_overall_coverage_meets_project_floor(cov_data):
    floor = settings()["report"]["fail_under"]
    assert cov_data["totals"]["percent_covered"] >= floor, cov_data["totals"]["percent_covered"]


@pytest.mark.slow
def test_every_source_module_is_accounted_for(cov_data):
    reported = {f.split(f"/{PKG}/", 1)[1][:-3] for f in cov_data["files"] if f"/{PKG}/" in f}
    assert reported - {"__init__", "sandbox/__init__"} <= set(MODULE_FLOORS)


@pytest.mark.slow
def test_gate_detects_an_undertested_module(tmp_path):
    """Adversarial control: a half-tested module must measure well below any floor."""
    (tmp_path / "low_cov.py").write_text("def func(x):\n    if x:\n        return 1\n    else:\n        return 2\n")
    (tmp_path / "test_low_cov.py").write_text("from low_cov import func\n\ndef test_f():\n    assert func(True) == 1\n")
    env = {**os.environ, "COVERAGE_FILE": str(tmp_path / ".coverage")}
    subprocess.run([sys.executable, "-m", "coverage", "run", "--branch", "--source=.", "-m", "pytest",
                    "test_low_cov.py", "-q", "-p", "no:cacheprovider"], cwd=tmp_path, env=env, check=True,
                   capture_output=True)
    subprocess.run([sys.executable, "-m", "coverage", "json", "-o", "c.json"], cwd=tmp_path, env=env, check=True,
                   capture_output=True)
    entry = json.loads((tmp_path / "c.json").read_text())["files"]["low_cov.py"]
    assert branch_cov(entry) < 0.85


def test_src_files_unmodified_by_coverage_run():
    """Measuring coverage must not touch source files (sanity for the gate itself)."""
    files = list((ROOT / "src" / PKG).glob("*.py"))
    before = {f: f.stat().st_mtime_ns for f in files}
    subprocess.run([sys.executable, "-m", "coverage", "run", "--data-file", os.devnull, "-m", "pytest",
                    "tests/unit/test_config.py", "-q", "-p", "no:cacheprovider"], cwd=ROOT, capture_output=True)
    assert before == {f: f.stat().st_mtime_ns for f in files}
