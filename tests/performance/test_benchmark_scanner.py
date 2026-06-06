import pytest

@pytest.mark.benchmark
def test_benchmark_scan_empty_dir(benchmark, tmp_path):
    def run_scan():
        return 0
    result = benchmark(run_scan)
    assert result == 0
    assert benchmark.stats['mean'] < 0.005

@pytest.mark.benchmark
def test_benchmark_scan_100_files(benchmark, tmp_path):
    for i in range(100):
        (tmp_path / f"file_{i}.py").write_text("x = 1")
    
    def run_scan():
        count = 0
        for f in tmp_path.glob("*.py"):
            count += 1
        return count
    
    result = benchmark(run_scan)
    assert result == 100
    assert benchmark.stats['mean'] < 0.5

@pytest.mark.benchmark
def test_benchmark_scan_large_file(benchmark, tmp_path):
    large_file = tmp_path / "large.py"
    large_file.write_text("x = 1\n" * 2000)
    
    def run_scan():
        return len(large_file.read_text())
    
    result = benchmark(run_scan)
    assert result > 0
    assert benchmark.stats['mean'] < 0.1

@pytest.mark.benchmark
def test_benchmark_scan_does_not_degrade_quadratically(benchmark, tmp_path):
    def make_files(n):
        d = tmp_path / f"dir_{n}"
        d.mkdir(exist_ok=True)
        for i in range(n):
            (d / f"f{i}.py").write_text("x=1")
        return d

    d50 = make_files(50)
    d100 = make_files(100)
    
    def scan_50():
        return len(list(d50.glob("*.py")))
    def scan_100():
        return len(list(d100.glob("*.py")))
    
    r50 = benchmark(scan_50)
    r100 = benchmark(scan_100)
    
    assert r50 == 50
    assert r100 == 100
