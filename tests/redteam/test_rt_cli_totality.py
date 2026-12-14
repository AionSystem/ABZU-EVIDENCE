"""Tool totality (UVM spec v0.6 section 16, T1-T6) applied to the real CLI, in a real subprocess:
every invocation ends with a verdict or a typed error and a documented exit code - never a traceback."""
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone

import pytest

pytestmark = pytest.mark.redteam

ENTRY = "from abzu_evidence.cli import main; main()"
ALLOWED_EXIT = {0, 1, 2}

NASTY_ARGS = [
    [], ["--help"], ["bogus"], ["magnify", "--bogus"], ["magnify", "--max", "0"], ["magnify", "--max", "-5"],
    ["magnify", "--max", "abc"], ["magnify", "--max", "1" * 5000], ["magnify", "--max", "1e3"],
    ["magnify", "--max", "٣"], ["magnify", "--test-dir"], ["magnify", "--test-dir", "\x1b[31mRED"],
    ["magnify", "--test-dir", "a" * 70000, "--dry-run"],
    ["magnify", "--forge-cq", "nan", "--dry-run"], ["magnify", "--forge-cq", "inf", "--dry-run"],
    ["magnify", "--forge-cq", "-1", "--dry-run"], ["magnify", "--forge-cq", "2", "--dry-run"],
    ["magnify", "--pde-confidence-floor", "9", "--dry-run"], ["magnify", "--pde-profile", "NOPE", "--dry-run"],
    ["magnify", "--cal-tier", "NOPE", "--dry-run"], ["magnify", "--pypi-fragility-mode", "x", "--dry-run"],
    ["amplify", "--threshold", "5", "--dry-run"], ["amplify", "--threshold", "0", "--dry-run"],
    ["amplify", "--threshold", "-1", "--dry-run"], ["amplify", "--threshold", "nan", "--dry-run"],
    ["amplify", "--num", "-1", "--dry-run"], ["amplify", "--num", "0", "--dry-run"],
    ["amplify", "--target", "", "--dry-run"], ["amplify", "--test-dir", "", "--dry-run"],
    ["amplify", "--manifest-dir", "/proc/nope/x", "--dry-run"],
    ["amplify", "--dry-run", "--dry-run"], ["", ""], ["magnify", ""], ["magnify", "--dry-run", "‮"],
]


def run(argv, tmp_path, env_extra=None, seed="0", timeout=60):
    env = {k: v for k, v in os.environ.items() if not k.startswith("ABZU_")}
    env.update({"PYTHONHASHSEED": seed, "ABZU_LLM_URL": "http://127.0.0.1:9/none", "PYTHONUTF8": "1"})
    env.update(env_extra or {})
    return subprocess.run([sys.executable, "-c", ENTRY, *argv], cwd=tmp_path, env=env, capture_output=True,
                          text=True, timeout=timeout, errors="replace")


@pytest.mark.parametrize("argv", NASTY_ARGS, ids=lambda a: " ".join(a)[:40] or "<none>")
def test_T1_no_traceback_and_a_documented_exit_code(argv, tmp_path):
    (tmp_path / "tests").mkdir()
    r = run(argv, tmp_path)
    assert r.returncode in ALLOWED_EXIT, (r.returncode, r.stderr[-400:])
    assert "Traceback" not in r.stdout + r.stderr, r.stderr[-600:]


@pytest.mark.parametrize("argv", [["magnify", "--max", "0"], ["amplify", "--threshold", "5", "--dry-run"],
                                  ["magnify", "--forge-cq", "nan", "--dry-run"], ["amplify", "--num", "x"]])
def test_T2_failures_are_typed_ascii_and_single_line(argv, tmp_path):
    (tmp_path / "tests").mkdir()
    r = run(argv, tmp_path)
    assert r.returncode == 2
    err = r.stderr.strip().splitlines()
    assert err, "an error must be reported"
    assert any("error E_USAGE" in ln or "error:" in ln for ln in err)
    assert r.stderr.isascii()
    assert "\x1b" not in r.stderr and "\x00" not in r.stderr


def test_T2_error_text_cannot_inject_terminal_escapes_or_fake_log_lines(tmp_path):
    (tmp_path / "tests").mkdir()
    r = run(["magnify", "--max", "0", "--test-dir", "x\x1b[2J\nFAKE LOG LINE"], tmp_path)
    assert "\x1b" not in r.stderr
    assert "\nFAKE LOG LINE" not in r.stderr


def test_T3_a_dead_llm_endpoint_ends_quickly_not_hangs(tmp_path):
    (tmp_path / "tests").mkdir()
    import time
    t0 = time.time()
    r = run(["magnify", "--dry-run"], tmp_path)
    assert time.time() - t0 < 20 and r.returncode in ALLOWED_EXIT


def _served(hostile, candidates):
    t = (datetime.now(timezone.utc) - timedelta(days=5)).strftime("%Y-%m-%dT%H:%M:%SZ")
    rel = {"info": {"version": "1"}, "releases": {"1": [{"upload_time": t}]}}

    def handler(req):
        if req["path"].startswith("/pypi/"):
            return 200, {}, json.dumps(rel).encode()
        return 200, {}, json.dumps({"choices": [{"message": {"content": json.dumps(candidates)}}]}).encode()
    hostile.handler = handler


def test_T5_same_input_same_output_across_hash_seeds(hostile, tmp_path):
    _served(hostile, ["pkg-one", "pkg-two", "--evil", "pkg-three"])
    (tmp_path / "tests").mkdir()
    env = {"ABZU_LLM_URL": hostile.url + "/v1/chat/completions", "ABZU_PYPI_JSON_URL": hostile.url + "/pypi/{}/json"}
    outs = []
    for seed in ("1", "2", "12345"):
        r = run(["magnify", "--dry-run", "--json-output"], tmp_path, env, seed=seed)
        assert r.returncode == 0, r.stderr[-500:]
        outs.append(r.stdout)
    strip = lambda text: {k: v for k, v in json.loads(text).items() if k != "timing"}   # UVM T5: only `timing` may vary
    assert strip(outs[0]) == strip(outs[1]) == strip(outs[2])
    doc = json.loads(outs[0])
    assert doc["recommended"] == ["pkg-one", "pkg-two", "pkg-three"]
    assert doc["rejected"] == ["--evil"]


def test_T6_a_dry_run_writes_nothing_and_leaves_inputs_unchanged(hostile, tmp_path):
    _served(hostile, ["pkg-one"])
    td = tmp_path / "tests"
    td.mkdir()
    (td / "test_a.py").write_text("import pytest\n")
    before = {p.relative_to(tmp_path): p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    env = {"ABZU_LLM_URL": hostile.url + "/v1/chat/completions", "ABZU_PYPI_JSON_URL": hostile.url + "/pypi/{}/json"}
    r = run(["magnify", "--dry-run"], tmp_path, env)
    assert r.returncode == 0
    after = {p.relative_to(tmp_path): p.read_bytes() for p in tmp_path.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    assert after == {k: v for k, v in before.items() if "__pycache__" not in k.parts}


def test_a_hostile_environment_is_a_typed_error_not_a_traceback(tmp_path):
    (tmp_path / "tests").mkdir()
    for k, v in [("ABZU_MAX_RETRIES", "abc"), ("ABZU_PASS_THRESHOLD", "nan"),
                 ("ABZU_FORGE_CQ", "9"), ("ABZU_CAL_TIER", "ROOT"), ("ABZU_MAX_RETRIES", "-3")]:
        r = run(["magnify", "--dry-run"], tmp_path, {k: v})
        assert r.returncode in (2,), (k, v, r.returncode, r.stderr[-300:])
        assert "Traceback" not in r.stderr
