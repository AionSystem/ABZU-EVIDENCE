"""Performance: real scan_test_dir."""
import time

import pytest

from aionsystem_test.scanner import scan_test_dir


def make(tmp_path, n, body="import pytest\n\ndef test_x():\n    assert 1\n"):
    for i in range(n):
        (tmp_path / f"test_{i}.py").write_text(body)
    return str(tmp_path)


@pytest.mark.benchmark
def test_benchmark_empty_dir(benchmark, tmp_path):
    r = benchmark(scan_test_dir, str(tmp_path))
    assert r.file_count == 0
    assert benchmark.stats["mean"] < 0.05


@pytest.mark.benchmark
def test_benchmark_100_files(benchmark, tmp_path):
    d = make(tmp_path, 100)
    r = benchmark(scan_test_dir, d)
    assert r.file_count == 100 and "pytest" in r.recognized_imports
    assert benchmark.stats["mean"] < 1.0


@pytest.mark.benchmark
def test_benchmark_large_file(benchmark, tmp_path):
    (tmp_path / "test_big.py").write_text("import pytest\n" + "x = 1\n" * 20000)
    r = benchmark(scan_test_dir, str(tmp_path))
    assert r.file_count == 1 and r.parse_errors == 0
    assert benchmark.stats["mean"] < 1.0


def test_does_not_degrade_quadratically(tmp_path):
    a, b = tmp_path / "a", tmp_path / "b"
    a.mkdir(); b.mkdir()
    make(a, 50); make(b, 200)  # 4x files

    def best(d):
        t_best = float("inf")
        for _ in range(5):
            t = time.perf_counter(); scan_test_dir(str(d)); t_best = min(t_best, time.perf_counter() - t)
        return t_best

    assert best(b) < best(a) * 10
