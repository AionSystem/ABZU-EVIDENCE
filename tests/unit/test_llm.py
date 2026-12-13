"""Unit tests for llm.call_llm — exercises the real module (Machine's Eye paths A-F)."""
import dataclasses

import pytest
import requests
import responses

from aionsystem_test.config import Config
from aionsystem_test.llm import LLMResult, call_llm

URL = "http://localhost:11434/v1/chat/completions"


@pytest.fixture
def cfg():
    return Config(llm_url=URL, llm_model="test-model", llm_api_key=None)


def _ok_body(text="hello"):
    return {"choices": [{"message": {"content": text}}]}


@responses.activate
def test_returns_llm_result(cfg):
    responses.add(responses.POST, URL, json=_ok_body())
    assert isinstance(call_llm("sys", "usr", cfg), LLMResult)


@responses.activate
def test_path_a_success(cfg):
    responses.add(responses.POST, URL, json=_ok_body("generated text"))
    r = call_llm("sys", "usr", cfg)
    assert r.success is True and r.text == "generated text" and r.error is None


@responses.activate
def test_path_b_http_error_sets_status_code(cfg):
    responses.add(responses.POST, URL, status=500, body="boom")
    r = call_llm("sys", "usr", cfg)
    assert r.success is False and r.status_code == 500
    assert "HTTP 500" in r.error


@responses.activate
def test_path_c_connection_error(cfg):
    responses.add(responses.POST, URL, body=requests.exceptions.ConnectionError("refused"))
    r = call_llm("sys", "usr", cfg)
    assert r.success is False and "ConnectionError" in r.error


@responses.activate
def test_path_c_timeout(cfg):
    responses.add(responses.POST, URL, body=requests.exceptions.Timeout("slow"))
    r = call_llm("sys", "usr", cfg, timeout=5)
    assert r.success is False and "Timeout" in r.error


@responses.activate
def test_path_d_json_decode_error(cfg):
    responses.add(responses.POST, URL, body="not json", status=200)
    r = call_llm("sys", "usr", cfg)
    assert r.success is False and r.text is None and r.error


@responses.activate
def test_path_e_missing_keys(cfg):
    responses.add(responses.POST, URL, json={"unexpected": 1})
    r = call_llm("sys", "usr", cfg)
    assert r.success is False and "KeyError" in r.error


@responses.activate
def test_empty_content_is_failure(cfg):
    responses.add(responses.POST, URL, json=_ok_body(""))
    r = call_llm("sys", "usr", cfg)
    assert r.success is False and "empty" in r.error.lower()


def test_empty_system_prompt_raises(cfg):
    with pytest.raises(AssertionError, match="system_prompt"):
        call_llm("", "usr", cfg)


def test_empty_user_prompt_raises(cfg):
    with pytest.raises(AssertionError, match="user_prompt"):
        call_llm("sys", "", cfg)


@responses.activate
def test_api_key_sent_as_bearer_header():
    cfg = Config(llm_url=URL, llm_model="m", llm_api_key="secret")
    responses.add(responses.POST, URL, json=_ok_body())
    call_llm("sys", "usr", cfg)
    assert responses.calls[0].request.headers["Authorization"] == "Bearer secret"


@responses.activate
def test_no_auth_header_without_key(cfg):
    responses.add(responses.POST, URL, json=_ok_body())
    call_llm("sys", "usr", cfg)
    assert "Authorization" not in responses.calls[0].request.headers


@responses.activate
def test_payload_contains_model_and_messages(cfg):
    import json
    responses.add(responses.POST, URL, json=_ok_body())
    call_llm("SYS", "USR", cfg)
    body = json.loads(responses.calls[0].request.body)
    assert body["model"] == "test-model"
    assert [m["role"] for m in body["messages"]] == ["system", "user"]


@responses.activate
def test_does_not_retry_on_failure(cfg):
    """call_llm makes exactly one HTTP call; retry policy belongs to callers (amplify)."""
    responses.add(responses.POST, URL, status=503, body="down")
    call_llm("sys", "usr", cfg)
    assert len(responses.calls) == 1


def test_llm_result_is_frozen():
    r = LLMResult(success=True, text="x")
    with pytest.raises(dataclasses.FrozenInstanceError):
        r.success = False
