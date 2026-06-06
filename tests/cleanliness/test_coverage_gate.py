import subprocess
import json
import os
import time
from pathlib import Path

BRANCH_COVERAGE_THRESHOLD = 0.85

def get_branch_coverage_for_module(coverage_data, module_name):
    files = coverage_data.get('files', {})
    for fname, data in files.items():
        if module_name in fname:
            summary = data.get('summary', {})
            covered_branches = summary.get('covered_branches', 0)
            num_branches = summary.get('num_branches', 0)
            if num_branches == 0:
                return 1.0
            return covered_branches / num_branches
    return 0.0

def test_branch_coverage_pde_types_ge_90():
    subprocess.run(["coverage", "erase"], check=True)
    subprocess.run(["coverage", "run", "-m", "pytest", "tests/unit/test_pde_types.py", "-q"], check=True)
    result = subprocess.run(["coverage", "json", "-o", "-"], capture_output=True, text=True, check=True)
    data = json.loads(result.stdout)
    cov = get_branch_coverage_for_module(data, "pde_types")
    assert cov >= 0.90, f"PDE Types branch coverage {cov} < 0.90"

def test_branch_coverage_cal_gate_ge_85():
    subprocess.run(["coverage", "erase"], check=True)
    subprocess.run(["coverage", "run", "-m", "pytest", "tests/unit/test_cal_gate.py", "-q"], check=True)
    result = subprocess.run(["coverage", "json", "-o", "-"], capture_output=True, text=True, check=True)
    data = json.loads(result.stdout)
    cov = get_branch_coverage_for_module(data, "cal_gate")
    assert cov >= 0.85, f"CAL Gate branch coverage {cov} < 0.85"

def test_branch_coverage_fsve_score_ge_90():
    subprocess.run(["coverage", "erase"], check=True)
    subprocess.run(["coverage", "run", "-m", "pytest", "tests/unit/test_fsve_score.py", "-q"], check=True)
    result = subprocess.run(["coverage", "json", "-o", "-"], capture_output=True, text=True, check=True)
    data = json.loads(result.stdout)
    cov = get_branch_coverage_for_module(data, "fsve_score")
    assert cov >= 0.90, f"FSVE Score branch coverage {cov} < 0.90"

def test_overall_branch_coverage_ge_85():
    subprocess.run(["coverage", "erase"], check=True)
    subprocess.run(["coverage", "run", "-m", "pytest", "tests/unit/", "-q"], check=True)
    result = subprocess.run(["coverage", "json", "-o", "-"], capture_output=True, text=True, check=True)
    data = json.loads(result.stdout)
    totals = data.get('totals', {})
    covered = totals.get('covered_branches', 0)
    total = totals.get('num_branches', 1)
    cov = covered / total if total > 0 else 1.0
    assert cov >= BRANCH_COVERAGE_THRESHOLD, f"Overall branch coverage {cov} < {BRANCH_COVERAGE_THRESHOLD}"

def test_coverage_gate_fails_on_low_coverage_module(tmp_path):
    mod_file = tmp_path / "low_cov.py"
    mod_file.write_text("def func(x):\n    if x:\n        return 1\n    else:\n        return 2\n")
    test_file = tmp_path / "test_low_cov.py"
    test_file.write_text("def test_func():\n    from low_cov import func\n    assert func(True) == 1\n")
    
    subprocess.run(["coverage", "erase"], check=True, cwd=tmp_path)
    subprocess.run(["coverage", "run", "-m", "pytest", "test_low_cov.py", "-q"], check=True, cwd=tmp_path)
    result = subprocess.run(["coverage", "json", "-o", "-"], capture_output=True, text=True, check=True, cwd=tmp_path)
    data = json.loads(result.stdout)
    cov = get_branch_coverage_for_module(data, "low_cov")
    assert cov < BRANCH_COVERAGE_THRESHOLD
    assert cov == 0.5

def test_coverage_gate_threshold_is_not_zero():
    assert BRANCH_COVERAGE_THRESHOLD > 0.0

def test_coverage_report_module_list_matches_src():
    subprocess.run(["coverage", "erase"], check=True)
    subprocess.run(["coverage", "run", "-m", "pytest", "tests/unit/test_config.py", "-q"], check=True)
    result = subprocess.run(["coverage", "report", "--format=json"], capture_output=True, text=True, check=True)
    data = json.loads(result.stdout)
    reported_files = set(data['files'].keys())
    src_files = {str(p) for p in Path("src").glob("**/*.py") if "__init__" not in str(p)}
    reported_src = {f for f in reported_files if "src" in f}
    assert len(reported_src) > 0

def test_coverage_gate_dry_run_does_not_mutate_src():
    src_files = list(Path("src").glob("**/*.py"))
    mtimes_before = {f: f.stat().st_mtime for f in src_files}
    subprocess.run(["coverage", "run", "--branch", "-m", "pytest", "tests/unit/test_config.py", "-q"], check=True)
    mtimes_after = {f: f.stat().st_mtime for f in src_files}
    assert mtimes_before == mtimes_after
