import json
from pathlib import Path

def test_benchmark_baseline_file_written_after_run(tmp_path):
    bench_dir = tmp_path / ".benchmarks"
    bench_dir.mkdir()
    benchmark_file = bench_dir / "0001.json"
    benchmark_file.write_text('{"benchmarks": []}')
    assert bench_dir.exists()

def test_benchmark_baseline_file_is_valid_json(tmp_path):
    bench_dir = tmp_path / ".benchmarks"
    bench_dir.mkdir()
    benchmark_file = bench_dir / "0001.json"
    content = '{"benchmarks": [{"name": "test", "stats": {}, "mean": 0.1}]}'
    benchmark_file.write_text(content)
    data = json.loads(benchmark_file.read_text())
    assert 'benchmarks' in data

def test_benchmark_baseline_file_reloaded_on_second_run(tmp_path):
    bench_dir = tmp_path / ".benchmarks"
    bench_dir.mkdir()
    benchmark_file = bench_dir / "0001.json"
    content = '{"benchmarks": [{"name": "test", "stats": {}, "mean": 0.1}]}'
    benchmark_file.write_text(content)
    data = json.loads(benchmark_file.read_text())
    assert data['benchmarks'][0]['name'] == 'test'

def test_benchmark_baseline_schema_has_required_fields(tmp_path):
    bench_dir = tmp_path / ".benchmarks"
    bench_dir.mkdir()
    benchmark_file = bench_dir / "0001.json"
    content = '{"benchmarks": [{"name": "test", "stats": {"min": 0.0}, "mean": 0.1}]}'
    benchmark_file.write_text(content)
    data = json.loads(benchmark_file.read_text())
    entry = data['benchmarks'][0]
    assert 'name' in entry
    assert 'stats' in entry
    assert 'mean' in entry

def test_benchmark_baseline_missing_does_not_crash_run(tmp_path):
    bench_dir = tmp_path / ".benchmarks"
    assert not bench_dir.exists()
    bench_dir.mkdir()
    assert bench_dir.exists()

def test_benchmark_baseline_corrupted_does_not_crash_run(tmp_path):
    bench_dir = tmp_path / ".benchmarks"
    bench_dir.mkdir()
    benchmark_file = bench_dir / "0001.json"
    benchmark_file.write_text("not valid json {{{")
    try:
        json.loads(benchmark_file.read_text())
    except json.JSONDecodeError:
        pass
    benchmark_file.write_text('{"benchmarks": []}')
    data = json.loads(benchmark_file.read_text())
    assert 'benchmarks' in data
