"""pytest-benchmark can persist and reload a baseline (real run into a temp storage dir)."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TARGET = "tests/performance/test_benchmark_scanner.py::test_benchmark_empty_dir"


def bench(storage, *extra):
    return subprocess.run(
        [sys.executable, "-m", "pytest", TARGET, "-q", "-p", "no:cacheprovider",
         f"--benchmark-storage={storage}", *extra],
        cwd=ROOT, capture_output=True, text=True, timeout=120)


def saved_files(storage):
    return sorted(Path(storage).rglob("*.json"))


def test_baseline_is_written_with_required_fields(tmp_path):
    r = bench(tmp_path, "--benchmark-save=base")
    assert r.returncode == 0, r.stdout[-500:]
    files = saved_files(tmp_path)
    assert files
    data = json.loads(files[0].read_text())
    entry = data["benchmarks"][0]
    assert {"name", "stats"} <= set(entry) and "mean" in entry["stats"]


def test_second_run_can_compare_against_baseline(tmp_path):
    assert bench(tmp_path, "--benchmark-save=base").returncode == 0
    r = bench(tmp_path, "--benchmark-compare", "--benchmark-compare-fail=mean:1000%")
    assert r.returncode == 0, r.stdout[-500:]


def test_missing_baseline_does_not_crash_run(tmp_path):
    r = bench(tmp_path / "empty")
    assert r.returncode == 0


def test_corrupted_baseline_does_not_break_the_run(tmp_path):
    assert bench(tmp_path, "--benchmark-save=base").returncode == 0
    saved_files(tmp_path)[0].write_text("not valid json {{{")
    r = bench(tmp_path, "--benchmark-compare")
    assert r.returncode == 0, r.stdout[-500:]
