"""Thread-safety / concurrency tests on the real modules."""
import threading
from concurrent.futures import ThreadPoolExecutor

import pytest
import responses

from aionsystem_test import pypi_checker
from aionsystem_test.cal_gate import run_cal_gate
from aionsystem_test.pde_types import FindingsRegister
from aionsystem_test.pypi_checker import FreshnessResult, get_freshness
from helpers import build_finding, build_register

PYPI = "https://pypi.org/pypi/{}/json"
BODY = {"info": {"version": "1"}, "releases": {"1": [{"upload_time": "2025-01-01T00:00:00"}]}}


@pytest.fixture(autouse=True)
def clear():
    with pypi_checker._cache_lock:
        pypi_checker._cache.clear()


@responses.activate
def test_concurrent_get_freshness_same_package_single_fetch():
    """10 threads, same package: results all valid, and the cache lock yields exactly one network call."""
    responses.add(responses.GET, PYPI.format("pytest"), json=BODY)
    with ThreadPoolExecutor(10) as ex:
        results = list(ex.map(lambda _: get_freshness("pytest"), range(10)))
    assert all(isinstance(r, FreshnessResult) and r.package_name == "pytest" for r in results)
    assert len({r.age_days for r in results}) == 1
    assert len(responses.calls) == 1


@responses.activate
def test_concurrent_get_freshness_different_packages_no_cross_contamination():
    names = [f"pkg{i}" for i in range(10)]
    for n in names:
        responses.add(responses.GET, PYPI.format(n), json=BODY)
    with ThreadPoolExecutor(10) as ex:
        results = list(ex.map(get_freshness, names))
    assert [r.package_name for r in results] == names


def test_concurrent_run_cal_gate_no_shared_state():
    """Each thread's source has a distinct number of bare excepts; findings must match its own source."""
    def src(n):
        return "".join(f"def f{i}():\n    try:\n        pass\n    except:\n        pass\n" for i in range(n))

    def work(n):
        reg = run_cal_gate(src(n), max_findings_per_check=50)
        return n, sum(1 for f in reg.findings if "Bare" in f.finding)

    with ThreadPoolExecutor(10) as ex:
        results = list(ex.map(work, range(1, 11)))
    assert all(n == count for n, count in results)


def test_concurrent_build_register_no_corruption():
    lists = [[build_finding() for _ in range(j)] for j in range(10)]
    with ThreadPoolExecutor(10) as ex:
        regs = list(ex.map(build_register, lists))
    assert [r.total_findings for r in regs] == list(range(10))
    assert all(isinstance(r, FindingsRegister) for r in regs)


def test_cache_lock_serialises_writer_and_reader():
    """A reader that takes the lock never observes a half-written cache entry."""
    started, seen = threading.Event(), []

    def writer():
        with pypi_checker._cache_lock:
            started.set()
            pypi_checker._cache["k"] = {"state": "partial"}
            threading.Event().wait(0.05)
            pypi_checker._cache["k"] = {"state": "complete"}

    def reader():
        started.wait(1)
        with pypi_checker._cache_lock:
            seen.append(pypi_checker._cache["k"]["state"])

    ts = [threading.Thread(target=writer), threading.Thread(target=reader)]
    [t.start() for t in ts]; [t.join() for t in ts]
    assert seen == ["complete"]


@responses.activate
def test_cache_expiry_race_both_threads_get_valid_results():
    """Entry expires; two threads race to refresh. Both must return valid results."""
    responses.add(responses.GET, PYPI.format("pytest"), json=BODY)
    get_freshness("pytest", cache_ttl=1)
    with pypi_checker._cache_lock:
        pypi_checker._cache["pytest"]["ts"] -= 10  # force expiry
    barrier = threading.Barrier(2)

    def work():
        barrier.wait()
        return get_freshness("pytest", cache_ttl=1)

    with ThreadPoolExecutor(2) as ex:
        a, b = list(ex.map(lambda _: work(), range(2)))
    assert not a.fragile and not b.fragile
    assert 2 <= len(responses.calls) <= 3  # initial fetch + one refresh (lock makes the second a cache hit)
