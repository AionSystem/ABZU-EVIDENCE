"""Observability: the package emits structured stdlib log records at the right levels."""
import logging

import pytest
import requests
import responses

from aionsystem_test import pypi_checker
from aionsystem_test.cal_gate import run_cal_gate
from aionsystem_test.config import Config
from aionsystem_test.llm import call_llm
from aionsystem_test.manifest import write_manifest
from aionsystem_test.pypi_checker import get_freshness

BARE = "def f():\n    try:\n        pass\n    except:\n        pass\n"


def records(caplog, name):
    return [r for r in caplog.records if r.name == name]


def test_cal_gate_warns_on_critical_finding(caplog):
    caplog.set_level(logging.WARNING)
    run_cal_gate(BARE)
    recs = records(caplog, "aionsystem_test.cal_gate")
    assert recs and all(r.levelno == logging.WARNING for r in recs)


def test_cal_gate_silent_on_clean_code(caplog):
    caplog.set_level(logging.DEBUG)
    run_cal_gate("x = 1\n")
    assert records(caplog, "aionsystem_test.cal_gate") == []


def test_cal_gate_one_warning_per_critical_finding(caplog):
    caplog.set_level(logging.WARNING)
    run_cal_gate(BARE + BARE.replace("def f", "def g"))
    assert len(records(caplog, "aionsystem_test.cal_gate")) == 2


def test_cal_gate_logs_syntax_error(caplog):
    caplog.set_level(logging.WARNING)
    run_cal_gate("def broken(:\n")
    assert any("SyntaxError" in r.getMessage() for r in records(caplog, "aionsystem_test.cal_gate"))


def test_manifest_write_logs_info_with_path(caplog, tmp_path):
    caplog.set_level(logging.INFO)
    write_manifest(role="r", input_task_hash="h", manifest_dir=str(tmp_path))
    recs = records(caplog, "aionsystem_test.manifest")
    assert recs and recs[0].levelno == logging.INFO and str(tmp_path) in recs[0].getMessage()


def test_manifest_dry_run_logs_but_writes_nothing(caplog, tmp_path):
    caplog.set_level(logging.INFO)
    write_manifest(role="r", input_task_hash="h", manifest_dir=str(tmp_path), dry_run=True)
    assert any("dry run" in r.getMessage().lower() for r in records(caplog, "aionsystem_test.manifest"))
    assert not (tmp_path / "compliance_manifest.json").exists()


@responses.activate
def test_llm_failure_logs_error_without_traceback(caplog):
    caplog.set_level(logging.ERROR)
    url = "http://x.test/v1"
    responses.add(responses.POST, url, body=requests.exceptions.ConnectionError("refused"))
    call_llm("s", "u", Config(llm_url=url))
    recs = records(caplog, "aionsystem_test.llm")
    assert recs and recs[0].levelno == logging.ERROR
    assert all("Traceback" not in r.getMessage() and r.exc_info is None for r in recs)


@responses.activate
def test_llm_success_logs_nothing(caplog):
    caplog.set_level(logging.DEBUG)
    url = "http://x.test/v1"
    responses.add(responses.POST, url, json={"choices": [{"message": {"content": "hi"}}]})
    call_llm("s", "u", Config(llm_url=url))
    assert records(caplog, "aionsystem_test.llm") == []


@responses.activate
def test_pypi_fragile_logs_warning_with_package_name(caplog):
    caplog.set_level(logging.WARNING)
    with pypi_checker._cache_lock:
        pypi_checker._cache.clear()
    responses.add(responses.GET, "https://pypi.org/pypi/zzz/json", status=500)
    get_freshness("zzz")
    recs = records(caplog, "aionsystem_test.pypi_checker")
    assert recs and "zzz" in recs[0].getMessage()


def test_records_carry_module_and_monotonic_timestamps(caplog, tmp_path):
    caplog.set_level(logging.INFO)
    for _ in range(2):
        write_manifest(role="r", input_task_hash="h", manifest_dir=str(tmp_path))
    recs = records(caplog, "aionsystem_test.manifest")
    assert all(r.module == "manifest" for r in recs) and recs[1].created >= recs[0].created


def test_package_only_attaches_a_null_handler():
    """Library etiquette: the package must not print unless the host app configures logging."""
    handlers = logging.getLogger("aionsystem_test").handlers
    assert handlers and all(isinstance(h, logging.NullHandler) for h in handlers)
