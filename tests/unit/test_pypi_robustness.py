"""PyPI checker: distinct error causes, bounded cache, per-package locking."""
import threading
import time

import pytest
import requests
import responses

from aionsystem_test import pypi_checker
from aionsystem_test.pypi_checker import get_freshness

URL = "https://pypi.org/pypi/{}/json"
OK = {"info": {"version": "1"}, "releases": {"1": [{"upload_time": "2025-01-01T00:00:00"}]}}


@pytest.fixture(autouse=True)
def clear():
    with pypi_checker._cache_lock:
        pypi_checker._cache.clear()
        pypi_checker._key_locks.clear()


@responses.activate
@pytest.mark.parametrize("kind,needle", [
    ("timeout", "timeout"), ("conn", "network error"), ("404", "not found"), ("500", "http 500"),
    ("badjson", "malformed"), ("nokeys", "malformed"),
])
def test_failure_reasons_are_distinguishable(kind, needle):
    if kind == "timeout":
        responses.add(responses.GET, URL.format("p"), body=requests.exceptions.Timeout())
    elif kind == "conn":
        responses.add(responses.GET, URL.format("p"), body=requests.exceptions.ConnectionError())
    elif kind in ("404", "500"):
        responses.add(responses.GET, URL.format("p"), status=int(kind))
    elif kind == "badjson":
        responses.add(responses.GET, URL.format("p"), body="not json")
    else:
        responses.add(responses.GET, URL.format("p"), json={"info": {}})
    r = get_freshness("p")
    assert r.fragile and needle in r.error.lower()


@responses.activate
def test_cache_is_bounded(monkeypatch):
    monkeypatch.setattr(pypi_checker, "MAX_CACHE_ENTRIES", 5)
    for i in range(12):
        responses.add(responses.GET, URL.format(f"p{i}"), json=OK)
        get_freshness(f"p{i}")
    assert len(pypi_checker._cache) == 5
    assert set(pypi_checker._cache) == {f"p{i}" for i in range(7, 12)}  # newest survive
    assert set(pypi_checker._key_locks) >= set(pypi_checker._cache)


def test_slow_lookup_does_not_block_other_packages(monkeypatch):
    """A hung fetch for one package must not stall lookups of another."""
    gate = threading.Event()

    def fake(name, timeout=5):
        if name == "slow":
            gate.wait(5)
        return __import__("datetime").datetime(2025, 1, 1), None

    monkeypatch.setattr(pypi_checker, "_fetch_release", fake)
    t = threading.Thread(target=lambda: get_freshness("slow"))
    t.start()
    time.sleep(0.1)
    start = time.perf_counter()
    r = get_freshness("fast")
    elapsed = time.perf_counter() - start
    gate.set()
    t.join()
    assert not r.fragile and elapsed < 1.0


def test_same_package_concurrent_callers_share_one_fetch(monkeypatch):
    calls = []
    start = threading.Barrier(6)

    def fake(name, timeout=5):
        calls.append(name)
        time.sleep(0.1)
        return __import__("datetime").datetime(2025, 1, 1), None

    monkeypatch.setattr(pypi_checker, "_fetch_release", fake)

    def work():
        start.wait()
        get_freshness("same")

    ts = [threading.Thread(target=work) for _ in range(6)]
    [t.start() for t in ts]; [t.join() for t in ts]
    assert calls == ["same"]
