"""Integration: real magnify() with LLM + PyPI mocked at the HTTP layer, pip + input patched."""
import json

import pytest
import responses
from freezegun import freeze_time

from aionsystem_test import magnify as magnify_mod
from aionsystem_test import pypi_checker
from aionsystem_test.config import Config
from aionsystem_test.magnify import magnify

LLM_URL = "http://llm.test/v1/chat/completions"
PYPI = "https://pypi.org/pypi/{}/json"


@pytest.fixture(autouse=True)
def _isolate(monkeypatch, tmp_path):
    with pypi_checker._cache_lock:
        pypi_checker._cache.clear()
    pip_calls = []
    monkeypatch.setattr(magnify_mod.subprocess, "check_call", lambda cmd, **kw: pip_calls.append(cmd))
    monkeypatch.setattr("builtins.input", lambda *_: "y")
    monkeypatch.pip_calls = pip_calls
    yield


@pytest.fixture
def tests_dir(tmp_path):
    d = tmp_path / "tests"
    d.mkdir()
    (d / "test_a.py").write_text("import pytest\n")
    return str(d)


def cfg(tmp_path, **kw):
    kw.setdefault("llm_url", LLM_URL)
    return Config(manifest_dir=str(tmp_path / "out"), **kw)


def llm(packages):
    responses.add(responses.POST, LLM_URL, json={"choices": [{"message": {"content": json.dumps(packages)}}]})


def pypi(pkg, upload="2025-01-01T00:00:00", status=200):
    if status != 200:
        responses.add(responses.GET, PYPI.format(pkg), status=status)
    else:
        responses.add(responses.GET, PYPI.format(pkg),
                      json={"info": {"version": "1.0"}, "releases": {"1.0": [{"upload_time": upload}]}})


@responses.activate
@freeze_time("2025-02-01")
def test_full_run_installs_fresh_packages_and_writes_manifest(tests_dir, tmp_path, monkeypatch):
    llm(["hypothesis", "bandit"])
    pypi("hypothesis"); pypi("bandit")
    r = magnify(tests_dir, config=cfg(tmp_path))
    assert r.recommended == ["hypothesis", "bandit"] and r.installed == ["hypothesis", "bandit"]
    assert r.llm_error is None and r.manifest["role"] == "magnify"
    assert (tmp_path / "out" / "compliance_manifest.json").exists()
    assert len(monkeypatch.pip_calls) == 2


@responses.activate
def test_llm_failure_returns_early_without_installing(tests_dir, tmp_path, monkeypatch):
    responses.add(responses.POST, LLM_URL, status=500, body="x")
    r = magnify(tests_dir, config=cfg(tmp_path))
    assert r.llm_error and r.recommended == [] and monkeypatch.pip_calls == []


@responses.activate
@freeze_time("2025-02-01")
def test_dry_run_installs_nothing_and_writes_no_manifest(tests_dir, tmp_path, monkeypatch):
    llm(["hypothesis"]); pypi("hypothesis")
    r = magnify(tests_dir, dry_run=True, config=cfg(tmp_path))
    assert r.dry_run and r.installed == [] and monkeypatch.pip_calls == []
    assert not (tmp_path / "out").exists()


@responses.activate
@freeze_time("2025-02-01")
def test_stale_package_is_not_installed(tests_dir, tmp_path, monkeypatch):
    llm(["oldpkg"]); pypi("oldpkg", upload="2020-01-01T00:00:00")
    r = magnify(tests_dir, config=cfg(tmp_path))
    assert [s.package_name for s in r.stale] == ["oldpkg"] and r.installed == []


@responses.activate
def test_strict_mode_skips_fragile_packages(tests_dir, tmp_path, monkeypatch):
    llm(["ghost"]); pypi("ghost", status=500)
    r = magnify(tests_dir, config=cfg(tmp_path, pypi_fragility_mode="STRICT"))
    assert r.skipped_fragile == ["ghost"] and r.installed == []


@responses.activate
def test_conditional_mode_installs_fragile_packages(tests_dir, tmp_path, monkeypatch):
    llm(["ghost"]); pypi("ghost", status=500)
    r = magnify(tests_dir, config=cfg(tmp_path, pypi_fragility_mode="CONDITIONAL"))
    assert [f.package_name for f in r.fragile] == ["ghost"] and r.installed == ["ghost"]


@responses.activate
@freeze_time("2025-02-01")
def test_user_decline_installs_nothing(tests_dir, tmp_path, monkeypatch):
    monkeypatch.setattr("builtins.input", lambda *_: "n")
    llm(["hypothesis"]); pypi("hypothesis")
    r = magnify(tests_dir, config=cfg(tmp_path))
    assert r.installed == [] and monkeypatch.pip_calls == []


@responses.activate
@freeze_time("2025-02-01")
def test_pip_failure_is_recorded_not_raised(tests_dir, tmp_path, monkeypatch):
    def boom(cmd, **kw):
        raise RuntimeError("pip exploded")
    monkeypatch.setattr(magnify_mod.subprocess, "check_call", boom)
    llm(["hypothesis"]); pypi("hypothesis")
    r = magnify(tests_dir, config=cfg(tmp_path))
    assert r.installed == [] and "hypothesis" in r.install_failures[0]


@responses.activate
def test_unparseable_llm_output_falls_back_to_line_parsing(tests_dir, tmp_path):
    responses.add(responses.POST, LLM_URL, json={"choices": [{"message": {"content": "- foo\n- bar"}}]})
    r = magnify(tests_dir, dry_run=True, config=cfg(tmp_path))
    assert r.parse_error and r.recommended == ["foo", "bar"]


@responses.activate
def test_empty_llm_answer_reports_no_candidates(tests_dir, tmp_path):
    llm([])
    r = magnify(tests_dir, config=cfg(tmp_path))
    assert r.recommended == [] and r.parse_error == "No candidates"
