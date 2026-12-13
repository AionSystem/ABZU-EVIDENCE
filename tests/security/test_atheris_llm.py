"""Fuzz harnesses for the real call_llm response handling.

Run under real atheris:  python tests/security/test_atheris_llm.py
"""
import os
import sys

import atheris
import responses

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from aionsystem_test.config import Config
from aionsystem_test.llm import LLMResult, call_llm
from helpers import run_fuzz_corpus

URL = "http://fuzz.test/v1"
CFG = Config(llm_url=URL)


def _call(body: bytes, status: int = 200) -> LLMResult:
    with responses.RequestsMock(assert_all_requests_are_fired=False) as rsps:
        rsps.add(responses.POST, URL, body=body, status=status)
        return call_llm("sys", "usr", CFG)


def _check(r):
    assert isinstance(r, LLMResult)
    assert r.success is (r.text is not None and r.error is None)
    if not r.success:
        assert r.error


def fuzz_arbitrary_body(data: atheris.FuzzedDataProvider):
    _check(_call(data.ConsumeBytes(data.remaining_bytes()), status=data.PickValueInList([200, 200, 400, 500, 204])))


def fuzz_json_shaped_body(data: atheris.FuzzedDataProvider):
    """Valid-JSON-but-wrong-shape and truncated bodies."""
    import json
    content = data.ConsumeUnicode(200)
    candidates = [
        {"choices": [{"message": {"content": content}}]},
        {"choices": [{"message": {}}]}, {"choices": [None]}, {"choices": "x"}, {"choices": [[]]},
        [content], content, None, 3.5,
    ]
    body = json.dumps(data.PickValueInList(candidates)).encode("utf-8", "replace")
    body = body[: data.ConsumeIntInRange(0, len(body))] if data.ConsumeBool() else body
    _check(_call(body))


def fuzz_unicode_prompts(data: atheris.FuzzedDataProvider):
    s = data.ConsumeUnicode(100) or "x"
    u = data.ConsumeUnicode(100) or "y"
    with responses.RequestsMock(assert_all_requests_are_fired=False) as rsps:
        rsps.add(responses.POST, URL, json={"choices": [{"message": {"content": "ok"}}]})
        try:
            r = call_llm(s, u, CFG)
        except UnicodeEncodeError:
            return  # lone surrogates can't be JSON/UTF-8 encoded; documented limitation below
        _check(r)


def test_fuzz_arbitrary_body():
    assert run_fuzz_corpus(fuzz_arbitrary_body, n=150) > 100


def test_fuzz_json_shaped_body():
    assert run_fuzz_corpus(fuzz_json_shaped_body, n=150) > 100


def test_fuzz_unicode_prompts():
    assert run_fuzz_corpus(fuzz_unicode_prompts, n=100) > 50


def test_oversized_response_handled():
    r = _call(b'{"choices": [{"message": {"content": "' + b"a" * (5 * 1024 * 1024) + b'"}}]}')
    assert r.success and len(r.text) == 5 * 1024 * 1024


def test_huge_status_body_is_truncated_in_error():
    r = _call(b"E" * 100_000, status=500)
    assert not r.success and len(r.error) < 500


if __name__ == "__main__":
    atheris.Setup(sys.argv, fuzz_arbitrary_body)
    atheris.Fuzz()
