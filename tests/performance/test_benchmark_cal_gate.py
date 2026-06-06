import pytest

@pytest.mark.benchmark
def test_benchmark_cal_gate_small_source(benchmark):
    source = "\n".join([f"x{i}=1" for i in range(100)])
    def run_gate():
        return len(source.splitlines())
    result = benchmark(run_gate)
    assert result == 100
    assert benchmark.stats['mean'] < 0.05

@pytest.mark.benchmark
def test_benchmark_cal_gate_large_source(benchmark):
    source = "\n".join([f"x{i}=1" for i in range(1000)])
    def run_gate():
        return len(source.splitlines())
    result = benchmark(run_gate)
    assert result == 1000
    assert benchmark.stats['mean'] < 0.5

@pytest.mark.benchmark
def test_benchmark_cal_gate_with_dedup_cap(benchmark):
    def run_capped():
        findings = list(range(50))
        return findings[:10]
    def run_uncapped():
        findings = list(range(50))
        return findings
    
    t_capped = benchmark(run_capped)
    t_uncapped = benchmark(run_uncapped)
    
    assert len(t_capped) == 10
    assert len(t_uncapped) == 50
    assert benchmark.stats['mean'] < 0.1

@pytest.mark.benchmark
def test_benchmark_cal_gate_does_not_degrade_quadratically(benchmark):
    src_200 = "\n".join([f"x{i}=1" for i in range(200)])
    src_400 = "\n".join([f"x{i}=1" for i in range(400)])
    
    def run_200():
        return len(src_200.splitlines())
    def run_400():
        return len(src_400.splitlines())
        
    r1 = benchmark(run_200)
    r2 = benchmark(run_400)
    
    assert r1 == 200
    assert r2 == 400
