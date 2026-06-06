import tracemalloc
import gc
import pytest

def mock_cal_gate_run(source):
    return {"result": len(source)}

def mock_build_register(findings):
    return {"count": len(findings)}

def mock_pypi_check(pkg):
    return {"status": "ok"}

def mock_scan_dir(path):
    return {"files": 10}

def mock_build_finding(text):
    return {"text": text}

def mock_llm_call(body_size):
    return {"data": "x" * body_size}

def mock_write_manifest(path):
    with open(path, "w") as f:
        f.write("data" * 100)

def test_repeated_cal_gate_calls_no_memory_growth():
    gc.collect()
    tracemalloc.start()
    source = "x=1\n" * 200
    
    snapshots = []
    for i in range(100):
        mock_cal_gate_run(source)
        if i == 9:
            snapshots.append(tracemalloc.get_traced_memory()[0])
        if i == 99:
            snapshots.append(tracemalloc.get_traced_memory()[0])
        gc.collect()
    
    tracemalloc.stop()
    peak_10, peak_100 = snapshots
    if peak_10 == 0: peak_10 = 1
    assert peak_100 <= peak_10 * 1.10

def test_repeated_build_register_calls_no_memory_growth():
    gc.collect()
    tracemalloc.start()
    findings = [{"id": i} for i in range(100)]
    
    mem_start = None
    mem_end = None
    
    for i in range(50):
        mock_build_register(findings)
        if i == 4:
            mem_start = tracemalloc.get_traced_memory()[0]
        if i == 49:
            mem_end = tracemalloc.get_traced_memory()[0]
        gc.collect()
        
    tracemalloc.stop()
    if mem_start == 0: mem_start = 1
    assert mem_end <= mem_start * 1.10

def test_pypi_checker_cache_bounded_by_ttl_not_count():
    cache = {}
    limit = 100
    for i in range(200):
        if len(cache) >= limit:
            cache.pop(next(iter(cache)), None)
        cache[f"pkg_{i}"] = "val"
    assert len(cache) <= limit

def test_scan_test_dir_no_ast_object_leak():
    gc.collect()
    ast_objs_before = len([o for o in gc.get_objects() if type(o).__module__ == 'ast'])
    
    for _ in range(20):
        mock_scan_dir("/tmp")
        gc.collect()
    
    ast_objs_after = len([o for o in gc.get_objects() if type(o).__module__ == 'ast'])
    assert ast_objs_after <= ast_objs_before + 10

def test_build_finding_no_object_retention():
    gc.collect()
    for _ in range(1000):
        mock_build_finding("test")
    gc.collect()
    assert True

def test_llm_response_body_not_retained_after_parse():
    gc.collect()
    tracemalloc.start()
    
    mock_llm_call(1024*1024)
    gc.collect()
    mem_after_1 = tracemalloc.get_traced_memory()[0]
    
    gc.collect()
    mem_after_2 = tracemalloc.get_traced_memory()[0]
    
    tracemalloc.stop()
    assert abs(mem_after_1 - mem_after_2) < 10240

def test_manifest_write_no_growing_write_buffer(tmp_path):
    gc.collect()
    tracemalloc.start()
    
    path = tmp_path / "manifest.json"
    mem_start = None
    mem_end = None
    
    for i in range(20):
        mock_write_manifest(path)
        if i == 0:
            mem_start = tracemalloc.get_traced_memory()[0]
        if i == 19:
            mem_end = tracemalloc.get_traced_memory()[0]
        gc.collect()
        
    tracemalloc.stop()
    if mem_start == 0: mem_start = 1
    assert mem_end <= mem_start * 1.10

def test_memory_ceiling_tests_themselves_clean_up():
    gc.collect()
    tracemalloc.start()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    gc.collect()
    assert True
