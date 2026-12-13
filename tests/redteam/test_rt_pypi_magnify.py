"""Red team: hostile package names and a hostile PyPI / LLM, over real loopback HTTP."""
import json
from datetime import datetime, timedelta, timezone

import pytest

from aionsystem_test import pypi_checker
from aionsystem_test.config import Config
from aionsystem_test.magnify import magnify
from aionsystem_test.pypi_checker import get_freshness, is_valid_package_name

pytestmark = pytest.mark.redteam

HOSTILE_NAMES = [
    "--index-url=http://evil.example/simple", "-r", "-e .", "--target=/etc", "git+https://evil/x.git",
    "https://evil.example/x.whl", "./local", "../../etc/passwd", "a/b", "a b", "a;rm -rf /", "a&&b",
    "a\nb", "a\x00b", "a?x=1", "a#frag", "name==1.0", "name>=1", "name[extra]", "$(id)", "`id`",
    "requеsts",            # Cyrillic 'е': homoglyph of requests
    "a" * 101, "", " ", ".", "-", "_x", "x_", "%2e%2e", "ａｂｃ",
]


@pytest.fixture(autouse=True)
def _fresh_cache():
    pypi_checker._cache.clear()
    yield
    pypi_checker._cache.clear()


@pytest.fixture
def pypi(hostile, monkeypatch):
    monkeypatch.setenv("AION_PYPI_JSON_URL", hostile.url + "/pypi/{}/json")
    return hostile


def release(days_ago, naive=False):
    t = datetime.now(timezone.utc) - timedelta(days=days_ago)
    ts = t.strftime("%Y-%m-%dT%H:%M:%S") + ("" if naive else "Z")
    return {"info": {"version": "1.0"}, "releases": {"1.0": [{"upload_time": ts}]}}


@pytest.mark.parametrize("name", HOSTILE_NAMES)
def test_hostile_names_are_rejected_and_never_hit_the_network(pypi, name):
    assert is_valid_package_name(name) is False
    with pytest.raises(ValueError):
        get_freshness(name)
    assert pypi.requests == []


@pytest.mark.parametrize("name", ["requests", "pytest-cov", "zope.interface", "a", "A1", "x_y-z.9", "a" * 100])
def test_legitimate_names_are_accepted(name):
    assert is_valid_package_name(name)


@pytest.mark.parametrize("value", [None, 5, b"requests", ["requests"], object()])
def test_non_string_names_are_not_valid(value):
    assert is_valid_package_name(value) is False


def test_fresh_release_scores_high(pypi):
    pypi.reply_json(release(10))
    r = get_freshness("good")
    assert r.fresh and not r.fragile and r.freshness_score > 0.9


def test_future_dated_release_cannot_exceed_score_one(pypi):
    """A hostile index can claim an upload time in the future; the score is still clamped."""
    pypi.reply_json(release(-3650))
    r = get_freshness("future")
    assert 0.0 <= r.freshness_score <= 1.0


def test_naive_timestamp_does_not_crash(pypi):
    pypi.reply_json(release(5, naive=True))
    assert get_freshness("naive").fragile is False


@pytest.mark.parametrize("payload", [
    {}, {"info": {}}, {"info": {"version": "9"}, "releases": {}},
    {"info": {"version": "1"}, "releases": {"1": []}},
    {"info": {"version": "1"}, "releases": {"1": [{}]}},
    {"info": {"version": "1"}, "releases": {"1": [{"upload_time": "yesterday"}]}},
    {"info": {"version": "1"}, "releases": {"1": [{"upload_time": 12345}]}},
    [], "x", None,
])
def test_malformed_index_data_marks_fragile_never_fresh(pypi, payload):
    pypi.reply_json(payload)
    r = get_freshness("pkg")
    assert r.fragile is True and r.fresh is False and r.error


@pytest.mark.parametrize("status", [404, 500, 503, 429])
def test_error_statuses_are_fragile(pypi, status):
    pypi.reply_raw(b"x", status=status)
    r = get_freshness("pkg")
    assert r.fragile and not r.fresh


def test_failures_are_not_cached_so_a_recovered_index_is_picked_up(pypi):
    pypi.reply_raw(b"x", status=500)
    assert get_freshness("pkg").fragile
    pypi.reply_json(release(1))
    assert get_freshness("pkg").fragile is False


def test_poisoned_success_is_cached_within_ttl_documenting_the_trust_window(pypi):
    """Characterisation [S]: a hostile index that answers once is believed for cache_ttl seconds."""
    pypi.reply_json(release(1))
    assert get_freshness("pkg").fresh
    pypi.reply_raw(b"x", status=500)
    assert get_freshness("pkg").fresh        # still served from cache
    assert len(pypi.requests) == 1


# ── magnify: the LLM is hostile too ──────────────────────────────────────────
def route(srv, llm_content, pypi_payload):
    """One real server playing both roles: /v1/... is the LLM, /pypi/... is the index."""
    def handler(req):
        if req["path"].startswith("/pypi/"):
            return 200, {}, json.dumps(pypi_payload).encode()
        return 200, {}, json.dumps({"choices": [{"message": {"content": llm_content}}]}).encode()
    srv.handler = handler


def _magnify(pypi, llm, tmp_path, candidates, **kw):
    route(pypi, json.dumps(candidates), release(3))
    td = tmp_path / "tests"
    td.mkdir(exist_ok=True)
    (td / "test_a.py").write_text("import pytest\n")
    cfg = Config(llm_url=llm.url + "/v1/chat/completions", manifest_dir=str(tmp_path / "m"), **kw)
    return magnify(str(td), dry_run=True, config=cfg)


def test_magnify_drops_hostile_llm_candidates_before_any_lookup(pypi, tmp_path):
    names = ["--index-url=http://evil/simple", "good-pkg", "../../x", "git+https://evil/x", "good-pkg", "also.good"]
    res = _magnify(pypi, pypi, tmp_path, names)
    assert res.recommended == ["good-pkg", "also.good"]          # de-duplicated, order kept
    assert set(res.rejected) == {"--index-url=http://evil/simple", "../../x", "git+https://evil/x"}
    paths = {r["path"] for r in pypi.requests if r["path"].startswith("/pypi/")}
    assert paths == {"/pypi/good-pkg/json", "/pypi/also.good/json"}
    assert [r.package_name for r in res.fresh] == ["good-pkg", "also.good"]


def test_magnify_all_hostile_means_nothing_is_looked_up(pypi, tmp_path):
    res = _magnify(pypi, pypi, tmp_path, ["-r", "--pre", "a b"])
    assert res.recommended == [] and len(res.rejected) == 3
    assert [r for r in pypi.requests if r["path"].startswith("/pypi/")] == []


def test_magnify_prose_response_fallback_cannot_smuggle_options(pypi, tmp_path):
    route(pypi, "Sure! Install these:\n- --index-url http://evil/simple\n- pytest\n* -r reqs.txt", release(3))
    td = tmp_path / "tests"
    td.mkdir()
    cfg = Config(llm_url=pypi.url + "/v1/chat/completions", manifest_dir=str(tmp_path / "m"))
    pypi.requests.clear()
    res = magnify(str(td), dry_run=True, config=cfg)
    assert all(is_valid_package_name(p) for p in res.recommended)
    assert "pytest" in res.recommended
    assert not any(p.startswith("-") for p in res.recommended)


def test_magnify_caps_candidate_count(pypi, tmp_path):
    res = _magnify(pypi, pypi, tmp_path, [f"pkg{i}" for i in range(500)])
    assert len(res.recommended) <= 20


def test_magnify_non_string_entries_are_ignored(pypi, tmp_path):
    res = _magnify(pypi, pypi, tmp_path, [1, None, {"a": 1}, ["x"], "ok-pkg"])
    assert res.recommended == ["ok-pkg"]
