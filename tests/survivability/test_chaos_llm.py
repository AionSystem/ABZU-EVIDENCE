"""Chaos tests for the LLM layer — real call_llm and real amplify under failure."""
import pytest
import requests
import responses

from aionsystem_test import amplify as amp
from aionsystem_test.config import Config
from aionsystem_test.llm import LLMResult, call_llm

URL = "http://localhost:11434/v1/chat/completions"
CFG = Config(llm_url=URL)


@responses.activate
def test_endpoint_down_gives_typed_failure():
    responses.add(responses.POST, URL, body=requests.exceptions.ConnectionError("refused"))
    r = call_llm("s", "u", CFG)
    assert r.success is False and "ConnectionError" in r.error


@responses.activate
def test_timeout_gives_typed_failure():
    responses.add(responses.POST, URL, body=requests.exceptions.Timeout("slow"))
    r = call_llm("s", "u", CFG, timeout=1)
    assert r.success is False and "Timeout" in r.error


@responses.activate
@pytest.mark.parametrize("body", ["", "{", "[]", '{"choices": []}', '{"choices": [{}]}', "null"])
def test_garbage_response_bodies_never_raise(body):
    responses.add(responses.POST, URL, body=body, status=200)
    r = call_llm("s", "u", CFG)
    assert isinstance(r, LLMResult) and r.success is False and r.error


@responses.activate
@pytest.mark.parametrize("status", [400, 401, 429, 500, 502, 503])
def test_http_error_statuses_are_reported_with_code(status):
    responses.add(responses.POST, URL, status=status, body="err")
    r = call_llm("s", "u", CFG)
    assert r.success is False and r.status_code == status


def test_amplify_survives_total_llm_outage(amplify_env):
    amplify_env.llm_ok = False
    r = amp.amplify("src", "tests", config=amplify_env.cfg())
    assert r.attempts == 0 and r.llm_errors and not r.committed


def test_amplify_keeps_best_pass_rate_when_fix_calls_fail(amplify_env, monkeypatch):
    amplify_env.pass_rates = [0.4]
    first = {"done": False}
    orig = amp.call_llm

    def flaky(*a, **k):
        if not first["done"]:
            first["done"] = True
            return orig(*a, **k)
        return LLMResult(success=False, text=None, error="down")

    monkeypatch.setattr(amp, "call_llm", flaky)
    r = amp.amplify("src", "tests", config=amplify_env.cfg())
    assert r.best_pass_rate == 0.4 and not r.threshold_reached
    assert len(r.llm_errors) == 1 and r.manifest is not None
