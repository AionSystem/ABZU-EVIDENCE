"""Task T4 / threat model N5: freshness is not authenticity. Real loopback servers play PyPI and the LLM; nothing is patched."""
import json
import random
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from abzu_evidence import pypi_checker
from abzu_evidence.config import Config
from abzu_evidence.llm import call_llm
from abzu_evidence.magnify import magnify
from abzu_evidence.pkg_provenance import POPULAR, assess, edit_distance, near_popular, normalize
from abzu_evidence.run_provenance import build_run_context, config_digest, endpoint_label, load_spec_pins

pytestmark = pytest.mark.redteam
ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(autouse=True)
def _clean():
    pypi_checker._cache.clear()
    pypi_checker._info_cache.clear()
    yield
    pypi_checker._cache.clear()
    pypi_checker._info_cache.clear()


def ts(days_ago):
    return (datetime.now(timezone.utc) - timedelta(days=days_ago)).strftime("%Y-%m-%dT%H:%M:%SZ")


def project(first_days, releases=1, last_days=5):
    """PyPI JSON for a project first uploaded `first_days` ago with `releases` versions, the last `last_days` ago."""
    rel = {}
    for i in range(releases):
        d = first_days if i == 0 else (last_days if i == releases - 1 else (first_days + last_days) // 2)
        rel[f"{i + 1}.0"] = [{"upload_time": ts(d)}]
    return {"info": {"version": f"{releases}.0"}, "releases": rel}


def serve(srv, names, table, default=None):
    def handler(req):
        if req["path"].startswith("/pypi/"):
            name = req["path"].split("/")[2]
            body = table.get(name, default)
            if body is None:
                return 404, {}, b"{}"
            return 200, {}, json.dumps(body).encode()
        return 200, {}, json.dumps({"model": "tiny-test-model-7b", "choices": [{"message": {"content": json.dumps(names)}}]}).encode()
    srv.handler = handler


def run(hostile, tmp_path, names, table, **cfg):
    serve(hostile, names, table)
    import os
    os.environ["ABZU_PYPI_JSON_URL"] = hostile.url + "/pypi/{}/json"
    try:
        (tmp_path / "tests").mkdir(exist_ok=True)
        config = Config(llm_url=hostile.url + "/v1/chat/completions", manifest_dir=str(tmp_path / "m"), **cfg)
        return magnify(str(tmp_path / "tests"), dry_run=True, config=config)
    finally:
        del os.environ["ABZU_PYPI_JSON_URL"]


OLD = project(900, releases=12, last_days=40)
BRAND_NEW = project(3, releases=1, last_days=3)


# ── the signals ─────────────────────────────────────────────────────────────────────────────
@pytest.mark.parametrize("name", ["reqeusts", "requestz", "numpyy", "pytestt", "hypothes1s", "pandsa", "django-"])
def test_look_alikes_of_popular_names_are_flagged(name):
    assert near_popular(name) and "NEAR_POPULAR_NAME" in assess(name, None).flags


@pytest.mark.parametrize("name", sorted(POPULAR)[:40] + ["Requests", "pytest_cov", "PyTest-Cov"])
def test_popular_names_are_not_flagged_as_look_alikes_of_themselves(name):
    assert near_popular(name) == []


def test_edit_distance_properties():
    rng = random.Random(5)
    alpha = "abcde-"
    for _ in range(400):
        a = "".join(rng.choice(alpha) for _ in range(rng.randrange(0, 8)))
        b = "".join(rng.choice(alpha) for _ in range(rng.randrange(0, 8)))
        assert edit_distance(a, b) == edit_distance(b, a)
        assert (edit_distance(a, b) == 0) == (a == b)
        assert edit_distance(a, b) <= max(len(a), len(b))


def test_normalisation_is_pep503():
    assert normalize("Foo_Bar.baz--qux") == "foo-bar-baz-qux"


def test_risk_levels_from_age_release_count_and_unknown():
    now = datetime.now(timezone.utc)
    mk = lambda days, n: {"first_release": now - timedelta(days=days), "release_count": n, "fetched_at": "t"}
    assert assess("brand-new-tool", mk(3, 1), now).risk == "HIGH"
    assert assess("recent-tool", mk(60, 5), now).risk == "ELEVATED"
    assert assess("single-release-tool", mk(400, 1), now).risk == "ELEVATED"
    assert assess("mature-tool", mk(900, 12), now).risk == "LOW"
    assert assess("anything", None, now).risk == "ELEVATED" and "UNKNOWN_PROVENANCE" in assess("anything", None).flags
    assert assess("reqeusts", mk(900, 12), now).risk == "HIGH"              # age cannot launder a look-alike name


# ── magnify end to end ──────────────────────────────────────────────────────────────────────
def test_a_brand_new_project_is_withheld_by_default_and_a_mature_one_is_kept(hostile, tmp_path):
    res = run(hostile, tmp_path, ["fresh-squat", "mature-tool"], {"fresh-squat": BRAND_NEW, "mature-tool": OLD})
    assert res.blocked_provenance == ["fresh-squat"]
    assert res.provenance["mature-tool"]["risk"] == "LOW" and res.provenance["fresh-squat"]["risk"] == "HIGH"
    assert "VERY_NEW_PROJECT" in res.provenance["fresh-squat"]["flags"]
    assert res.fresh and [r.package_name for r in res.fresh if r.package_name == "mature-tool"]


def test_a_look_alike_is_withheld_even_when_old_and_busy(hostile, tmp_path):
    res = run(hostile, tmp_path, ["reqeusts"], {"reqeusts": OLD})
    assert res.blocked_provenance == ["reqeusts"] and "NEAR_POPULAR_NAME" in res.provenance["reqeusts"]["flags"]


def test_warn_policy_installs_but_declares_the_override(hostile, tmp_path):
    res = run(hostile, tmp_path, ["fresh-squat"], {"fresh-squat": BRAND_NEW}, provenance_policy="WARN")
    assert res.blocked_provenance == []
    kinds = [b["kind"] for b in res.declared_bypasses]
    assert "PROVENANCE_GATE_OVERRIDDEN" in kinds
    assert res.declared_bypasses[kinds.index("PROVENANCE_GATE_OVERRIDDEN")]["packages"] == ["fresh-squat"]


def test_off_policy_is_a_declared_bypass_and_computes_nothing(hostile, tmp_path):
    res = run(hostile, tmp_path, ["fresh-squat"], {"fresh-squat": BRAND_NEW}, provenance_policy="OFF")
    assert res.provenance == {} and res.blocked_provenance == []
    assert "PROVENANCE_CHECK_DISABLED" in [b["kind"] for b in res.declared_bypasses]


@pytest.mark.parametrize("mode", ["CONDITIONAL", "PERMISSIVE"])
def test_installing_a_package_whose_lookup_failed_is_a_declared_bypass(hostile, tmp_path, mode):
    res = run(hostile, tmp_path, ["unreachable-pkg"], {}, pypi_fragility_mode=mode)           # 404 -> fragile
    b = [x for x in res.declared_bypasses if x["kind"] == "UNVERIFIED_PYPI_LOOKUP_INSTALLED"]
    assert b and b[0]["packages"] == ["unreachable-pkg"] and b[0]["mode"] == mode


def test_strict_mode_installs_nothing_unverified_and_declares_nothing(hostile, tmp_path):
    res = run(hostile, tmp_path, ["unreachable-pkg"], {}, pypi_fragility_mode="STRICT")
    assert res.skipped_fragile == ["unreachable-pkg"]
    assert "UNVERIFIED_PYPI_LOOKUP_INSTALLED" not in [x["kind"] for x in res.declared_bypasses]


def test_diamond_hunt_is_off_by_default_and_declared_when_on(hostile, tmp_path):
    assert Config().enable_diamond_hunt is False
    on = run(hostile, tmp_path, ["mature-tool"], {"mature-tool": OLD}, enable_diamond_hunt=True)
    off = run(hostile, tmp_path, ["mature-tool"], {"mature-tool": OLD})
    assert "DIAMOND_HUNT_ENABLED" in [b["kind"] for b in on.declared_bypasses]
    assert "DIAMOND_HUNT_ENABLED" not in [b["kind"] for b in off.declared_bypasses]


def test_the_deterministic_result_carries_no_fetch_timestamps(hostile, tmp_path):
    res = run(hostile, tmp_path, ["mature-tool"], {"mature-tool": OLD})
    assert all("fetched_at" not in v for v in res.provenance.values())
    assert "mature-tool" in res.timing["pypi_fetched_at"]


def test_malformed_pypi_data_yields_unknown_provenance_not_a_crash(hostile, tmp_path):
    odd = {"info": {"version": "1.0"}, "releases": {"1.0": [{"upload_time": ts(100)}], "bad": "x", "2.0": [{"upload_time": "never"}]}}
    res = run(hostile, tmp_path, ["odd-pkg"], {"odd-pkg": odd})
    assert res.provenance["odd-pkg"]["risk"] in ("LOW", "ELEVATED", "HIGH")


# ── run provenance (T3) ─────────────────────────────────────────────────────────────────────
def test_llm_reported_model_is_captured_from_the_endpoint(hostile):
    hostile.handler = lambda req: (200, {}, json.dumps({"model": "tiny-test-model-7b", "choices": [{"message": {"content": "x"}}]}).encode())
    assert call_llm("s", "u", Config(llm_url=hostile.url + "/x")).model_reported == "tiny-test-model-7b"
    hostile.handler = lambda req: (200, {}, json.dumps({"model": 5, "choices": [{"message": {"content": "x"}}]}).encode())
    assert call_llm("s", "u", Config(llm_url=hostile.url + "/x")).model_reported is None
    hostile.handler = lambda req: (200, {}, json.dumps({"model": "m" * 500, "choices": [{"message": {"content": "x"}}]}).encode())
    assert call_llm("s", "u", Config(llm_url=hostile.url + "/x")).model_reported is None


def test_the_endpoint_label_drops_credentials_paths_and_queries():
    assert endpoint_label("https://user:pw@api.example.com:8443/v1/chat?key=SECRET#f") == "https://api.example.com:8443"
    assert endpoint_label("not a url") == "unparseable"
    assert endpoint_label("http://[::1") == "unparseable"


def test_no_secret_reaches_the_run_context():
    cfg = Config(llm_url="https://u:p@host.example/v1?k=TOKEN", llm_api_key="sk-SECRET-123")
    blob = json.dumps(build_run_context(cfg, ["m1", None, "m1"]))
    assert "sk-SECRET-123" not in blob and "TOKEN" not in blob and "u:p" not in blob
    assert json.loads(blob)["llm"]["models_reported"] == ["m1"]


def test_config_digest_changes_with_settings_and_ignores_the_api_key():
    a, b = Config(), Config(llm_model="other-model")
    assert config_digest(a) != config_digest(b)
    assert config_digest(Config(llm_api_key="one")) == config_digest(Config(llm_api_key="two"))


def test_spec_pins_match_the_filed_specifications():
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "pin_specs.py"), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, "run `python tools/pin_specs.py` to regenerate src/abzu_evidence/data/spec_pins.json"


def test_spec_pins_say_honestly_which_specs_are_not_the_cited_version():
    pins = load_spec_pins()["pins"]
    assert pins["CAL"]["relation"] == "EXACT" and len(pins["CAL"]["sha256"]) == 64
    assert pins["FORGE"]["relation"] == "NOT_SUPPLIED" and pins["FORGE"]["sha256"] is None
    assert pins["PDE"]["relation"] == "DIFFERENT_VERSION" and pins["FSVE"]["relation"] == "DIFFERENT_VERSION"
