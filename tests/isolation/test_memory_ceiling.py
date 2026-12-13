"""Isolation: repeated real calls do not grow memory (tracemalloc, absolute tolerance)."""
import gc
import logging
import tracemalloc

import pytest
import responses

from aionsystem_test import pypi_checker
from aionsystem_test.cal_gate import run_cal_gate
from aionsystem_test.config import Config
from aionsystem_test.llm import call_llm
from aionsystem_test.manifest import write_manifest
from aionsystem_test.pypi_checker import get_freshness
from aionsystem_test.scanner import scan_test_dir
from helpers import build_finding, build_register

TOLERANCE = 256 * 1024  # bytes; absorbs allocator noise, still catches per-call leaks at these loop sizes


@pytest.fixture(autouse=True)
def quiet_logging():
    """pytest's log capture retains every LogRecord; that would masquerade as a leak."""
    logging.disable(logging.CRITICAL)
    yield
    logging.disable(logging.NOTSET)


def growth(fn, warmup=5, iterations=100):
    """Bytes retained after `iterations` calls beyond the post-warmup baseline."""
    for _ in range(warmup):
        fn()
    gc.collect()
    tracemalloc.start()
    try:
        base = tracemalloc.get_traced_memory()[0]
        for _ in range(iterations):
            fn()
        gc.collect()
        return tracemalloc.get_traced_memory()[0] - base
    finally:
        tracemalloc.stop()


SRC = "def f(x):\n    try:\n        return x\n    except:\n        pass\n" * 20


def test_repeated_cal_gate_calls_no_memory_growth():
    assert growth(lambda: run_cal_gate(SRC)) < TOLERANCE


def test_repeated_build_register_no_memory_growth():
    fs = [build_finding() for _ in range(50)]
    assert growth(lambda: build_register(fs)) < TOLERANCE


def test_repeated_build_finding_no_object_retention():
    assert growth(build_finding, iterations=500) < TOLERANCE


@responses.activate
def test_pypi_cache_does_not_grow_for_a_repeated_package():
    responses.add(responses.GET, "https://pypi.org/pypi/pytest/json",
                  json={"info": {"version": "1"}, "releases": {"1": [{"upload_time": "2025-01-01T00:00:00"}]}})
    with pypi_checker._cache_lock:
        pypi_checker._cache.clear()
    get_freshness("pytest")
    size = len(pypi_checker._cache)
    for _ in range(200):
        get_freshness("pytest")
    assert len(pypi_checker._cache) == size == 1


@responses.activate
def test_pypi_failures_are_not_retained_in_cache():
    responses.add(responses.GET, "https://pypi.org/pypi/ghost/json", status=500)
    with pypi_checker._cache_lock:
        pypi_checker._cache.clear()
    for _ in range(20):
        get_freshness("ghost")
    assert "ghost" not in pypi_checker._cache


def test_scan_test_dir_no_ast_object_leak(tmp_path):
    for i in range(5):
        (tmp_path / f"test_{i}.py").write_text("import pytest\n\ndef test_x():\n    assert 1\n")
    scan_test_dir(str(tmp_path))
    gc.collect()
    before = sum(1 for o in gc.get_objects() if type(o).__module__ == "ast")
    for _ in range(20):
        scan_test_dir(str(tmp_path))
    gc.collect()
    after = sum(1 for o in gc.get_objects() if type(o).__module__ == "ast")
    assert after <= before + 10


def test_large_llm_response_not_retained_after_call():
    """Uses a real local HTTP server (the `responses` mock keeps its own copies of bodies)."""
    import json
    import threading
    from http.server import BaseHTTPRequestHandler, HTTPServer

    big = "x" * (2 * 1024 * 1024)
    payload = json.dumps({"choices": [{"message": {"content": big}}]}).encode()

    class H(BaseHTTPRequestHandler):
        def do_POST(self):
            self.rfile.read(int(self.headers.get("Content-Length", 0)))
            self.send_response(200)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def log_message(self, *a):
            pass

    srv = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        cfg = Config(llm_url=f"http://127.0.0.1:{srv.server_port}/v1")

        def one_call():
            assert len(call_llm("s", "u", cfg).text) == len(big)

        assert growth(one_call, warmup=2, iterations=5) < 512 * 1024
    finally:
        srv.shutdown()


def test_repeated_manifest_writes_no_memory_growth(tmp_path):
    assert growth(lambda: write_manifest(role="r", input_task_hash="h", manifest_dir=str(tmp_path)),
                  iterations=50) < TOLERANCE
