"""Performance: real run_cal_gate. Thresholds are deliberately generous to avoid CI flakiness."""
import time

import pytest

from aionsystem_test.cal_gate import run_cal_gate


def clean_source(n):
    return "\n".join(f"x{i} = {i}" for i in range(n))


def noisy_source(n_funcs):
    return "".join(f"def f{i}(x):\n    for j in range(x):\n        print(j)\n    try:\n        pass\n    except:\n        pass\n"
                   for i in range(n_funcs))


@pytest.mark.benchmark
def test_benchmark_small_source(benchmark):
    src = clean_source(100)
    reg = benchmark(run_cal_gate, src)
    assert reg.total_findings == 0
    assert benchmark.stats["mean"] < 0.05


@pytest.mark.benchmark
def test_benchmark_large_source(benchmark):
    src = clean_source(1000)
    reg = benchmark(run_cal_gate, src)
    assert reg.total_findings == 0
    assert benchmark.stats["mean"] < 0.5


@pytest.mark.benchmark
def test_benchmark_noisy_source_with_findings_cap(benchmark):
    reg = benchmark(run_cal_gate, noisy_source(100), max_findings_per_check=5)
    assert reg.total_findings > 0
    assert benchmark.stats["mean"] < 0.5


def test_findings_cap_bounds_output():
    src = noisy_source(100)
    capped = run_cal_gate(src, max_findings_per_check=5)
    uncapped = run_cal_gate(src, max_findings_per_check=500)
    assert capped.total_findings < uncapped.total_findings


def _best(fn, repeat=5):
    best = float("inf")
    for _ in range(repeat):
        t = time.perf_counter(); fn(); best = min(best, time.perf_counter() - t)
    return best


def test_does_not_degrade_quadratically():
    small, big = noisy_source(100), noisy_source(400)  # 4x input
    t_small = _best(lambda: run_cal_gate(small, max_findings_per_check=10_000))
    t_big = _best(lambda: run_cal_gate(big, max_findings_per_check=10_000))
    # linear ≈ 4x; quadratic ≈ 16x. Allow generous headroom for noise.
    assert t_big < t_small * 10, f"4x input took {t_big / t_small:.1f}x"
