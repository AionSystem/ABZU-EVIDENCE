"""Chaos tests for PyPI freshness + magnify — real modules."""
import json

import pytest
import requests
import responses
from freezegun import freeze_time

from aionsystem_test import magnify as magnify_mod
from aionsystem_test import pypi_checker
from aionsystem_test.config import Config
from aionsystem_test.magnify import magnify
from aionsystem_test.pypi_checker import get_freshness

PYPI = "https://pypi.org/pypi/{}/json"
LLM = "http://llm.test/v1/chat/completions"


@pytest.fixture(autouse=True)
def fresh_cache(monkeypatch):
    with pypi_checker._cache_lock:
        pypi_checker._cache.clear()
    monkeypatch.setattr(magnify_mod.subprocess, "check_call", lambda *a, **k: None)
    monkeypatch.setattr("builtins.input", lambda *_: "y")
    yield


def ok_body(upload="2025-01-01T00:00:00"):
    return {"info": {"version": "1.0"}, "releases": {"1.0": [{"upload_time": upload}]}}


def run_magnify(tmp_path, mode):
    d = tmp_path / "tests"
    d.mkdir()
    (d / "test_a.py").write_text("import pytest\n")
    responses.add(responses.POST, LLM, json={"choices": [{"message": {"content": '["ghostpkg"]'}}]})
    return magnify(str(d), config=Config(llm_url=LLM, pypi_fragility_mode=mode, manifest_dir=str(tmp_path / "m")))


@responses.activate
def test_pypi_down_conditional_mode_proceeds_with_fragile(tmp_path):
    responses.add(responses.GET, PYPI.format("ghostpkg"), body=requests.exceptions.ConnectionError("down"))
    r = run_magnify(tmp_path, "CONDITIONAL")
    assert [f.package_name for f in r.fragile] == ["ghostpkg"] and r.installed == ["ghostpkg"]


@responses.activate
def test_pypi_down_strict_mode_blocks(tmp_path):
    responses.add(responses.GET, PYPI.format("ghostpkg"), body=requests.exceptions.ConnectionError("down"))
    r = run_magnify(tmp_path, "STRICT")
    assert r.skipped_fragile == ["ghostpkg"] and r.installed == []


@responses.activate
@freeze_time("2025-02-01")
def test_transient_failure_does_not_poison_cache():
    """First call fails (fragile); the very next call retries the network and succeeds."""
    responses.add(responses.GET, PYPI.format("pytest"), body=requests.exceptions.ConnectionError("blip"))
    responses.add(responses.GET, PYPI.format("pytest"), json=ok_body())
    first = get_freshness("pytest")
    second = get_freshness("pytest")
    assert first.fragile is True and first.error
    assert second.fragile is False and second.fresh is True
    assert len(responses.calls) == 2


@responses.activate
@freeze_time("2025-02-01")
def test_success_is_still_cached():
    responses.add(responses.GET, PYPI.format("pytest"), json=ok_body())
    get_freshness("pytest"); get_freshness("pytest")
    assert len(responses.calls) == 1


@responses.activate
def test_timeout_is_fragile_with_error():
    responses.add(responses.GET, PYPI.format("pytest"), body=requests.exceptions.Timeout("slow"))
    r = get_freshness("pytest")
    assert r.fragile is True and r.fresh is False and r.error


@responses.activate
@pytest.mark.parametrize("body", ["", "{", "[]", "null", '{"info": null}', '{"info": {"version": "9"}, "releases": {}}'])
def test_garbage_pypi_bodies_are_fragile_not_crashes(body):
    responses.add(responses.GET, PYPI.format("p"), body=body)
    assert get_freshness("p").fragile is True
