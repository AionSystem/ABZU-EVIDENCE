"""Unit tests for pypi_checker — exercises the real module."""
import threading

import pytest
import responses
from freezegun import freeze_time

from aionsystem_test import pypi_checker
from aionsystem_test.pypi_checker import FreshnessResult, get_freshness, is_recent

URL = "https://pypi.org/pypi/{}/json"


@pytest.fixture(autouse=True)
def clear_cache():
    with pypi_checker._cache_lock:
        pypi_checker._cache.clear()
    yield
    with pypi_checker._cache_lock:
        pypi_checker._cache.clear()


def pypi_body(upload="2024-01-05T00:00:00", version="1.0.0"):
    return {"info": {"version": version}, "releases": {version: [{"upload_time": upload}]}}


def add(pkg, **kw):
    kw.setdefault("status", 200)
    responses.add(responses.GET, URL.format(pkg), **kw)


@responses.activate
def test_returns_freshness_result():
    add("pytest", json=pypi_body())
    assert isinstance(get_freshness("pytest"), FreshnessResult)


@responses.activate
@freeze_time("2024-01-15")
def test_fresh_package():
    add("pytest", json=pypi_body("2024-01-05T00:00:00"))
    r = get_freshness("pytest")
    assert r.fresh is True and r.fragile is False
    assert r.age_days == 10
    assert r.freshness_score > 0.9


@responses.activate
@freeze_time("2025-02-01")
def test_stale_package():
    add("oldpkg", json=pypi_body("2024-01-01T00:00:00"))
    r = get_freshness("oldpkg")
    assert r.fresh is False and r.freshness_score == 0.0 and r.fragile is False


@responses.activate
@freeze_time("2024-07-02")
def test_decay_score_roughly_linear():
    add("midpkg", json=pypi_body("2024-01-02T00:00:00"))  # 182 days old
    r = get_freshness("midpkg", max_package_age_days=364)
    assert r.freshness_score == pytest.approx(0.5, abs=0.01)


@responses.activate
def test_unreachable_is_fragile():
    import requests
    add("pytest", body=requests.exceptions.ConnectionError("down"))
    r = get_freshness("pytest")
    assert r.fragile is True and r.fresh is False and r.error


@responses.activate
def test_http_404_fragile():
    add("nonexistent", status=404)
    r = get_freshness("nonexistent")
    assert r.fragile is True and r.fresh is False


@responses.activate
def test_http_500_fragile():
    add("errorpkg", status=500)
    r = get_freshness("errorpkg")
    assert r.fragile is True and r.fresh is False


@responses.activate
@freeze_time("2024-01-01T12:00:00")
def test_cache_hit_makes_one_request():
    add("pytest", json=pypi_body())
    r1 = get_freshness("pytest")
    r2 = get_freshness("pytest")
    assert len(responses.calls) == 1
    assert r1.age_days == r2.age_days


@responses.activate
def test_cache_expired_refetches():
    add("pytest", json=pypi_body())
    with freeze_time("2024-01-01T12:00:00"):
        get_freshness("pytest", cache_ttl=300)
    with freeze_time("2024-01-01T12:10:00"):
        get_freshness("pytest", cache_ttl=300)
    assert len(responses.calls) == 2


@responses.activate
def test_thread_safety_concurrent_calls():
    add("pytest", json=pypi_body())
    results, errors = [], []

    def work():
        try:
            results.append(get_freshness("pytest"))
        except Exception as e:  # pragma: no cover
            errors.append(e)

    threads = [threading.Thread(target=work) for _ in range(10)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    assert not errors and len(results) == 10
    assert all(isinstance(r, FreshnessResult) for r in results)


def test_empty_package_name_raises():
    with pytest.raises(AssertionError):
        get_freshness("")


def test_nonpositive_max_age_raises():
    with pytest.raises(AssertionError):
        get_freshness("pytest", max_package_age_days=0)


@responses.activate
@freeze_time("2024-01-15")
def test_is_recent_true_for_fresh():
    add("pytest", json=pypi_body("2024-01-05T00:00:00"))
    assert is_recent("pytest") is True


@responses.activate
def test_is_recent_false_on_fragile():
    add("unreachable", status=500)
    assert is_recent("unreachable") is False


@responses.activate
def test_malformed_json_fragile():
    add("badpkg", body="not-json")
    r = get_freshness("badpkg")
    assert r.fragile is True


@responses.activate
def test_missing_info_key_fragile():
    add("emptypkg", json={})
    r = get_freshness("emptypkg")
    assert r.fragile is True and r.fresh is False


@responses.activate
def test_missing_upload_time_fragile():
    add("notimepkg", json={"info": {"version": "1.0.0"}, "releases": {"1.0.0": [{}]}})
    r = get_freshness("notimepkg")
    assert r.fragile is True and r.freshness_score == 0.0


def test_freshness_result_is_frozen():
    import dataclasses
    r = FreshnessResult("p", None, None, 0.0, False, True)
    with pytest.raises(dataclasses.FrozenInstanceError):
        r.fresh = True
