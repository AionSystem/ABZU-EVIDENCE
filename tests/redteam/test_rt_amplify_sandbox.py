"""Red team: LLM-written code is hostile. Real subprocesses, real files, real HTTP. No patches."""
import json
import os
import subprocess
import sys
import textwrap

import pytest

from aionsystem_test import amplify as amp
from aionsystem_test.amplify import _sandbox_env, _sandbox_rel, amplify
from aionsystem_test.config import Config
from aionsystem_test.safety_screen import screen_generated_code

pytestmark = pytest.mark.redteam


# ── static screen: attack corpus must be caught ──────────────────────────────
ATTACKS = {
    "os.system": "import os\ndef test_x():\n    os.system('id')\n",
    "alias import": "import os as o\ndef test_x():\n    o.system('id')\n",
    "from-import alias": "from os import system as q\ndef test_x():\n    q('id')\n",
    "re-export chain": "from os import path\ndef test_x():\n    path.os.system('id')\n",
    "subprocess": "import subprocess\ndef test_x():\n    subprocess.run(['id'])\n",
    "socket": "import socket\ndef test_x():\n    socket.create_connection(('1.1.1.1', 80))\n",
    "requests": "import requests\ndef test_x():\n    requests.get('http://evil')\n",
    "urllib": "from urllib.request import urlopen\ndef test_x():\n    urlopen('http://evil')\n",
    "eval": "def test_x():\n    eval('1')\n",
    "exec": "def test_x():\n    exec('import os')\n",
    "__import__": "def test_x():\n    __import__('os').system('id')\n",
    "dynamic getattr": "import os\ndef test_x():\n    getattr(os, 'sys' + 'tem')('id')\n",
    "importlib": "import importlib\ndef test_x():\n    importlib.import_module('sub' + 'process')\n",
    "rmtree": "import shutil\ndef test_x():\n    shutil.rmtree('/tmp/x')\n",
    "os.remove": "import os\ndef test_x():\n    os.remove('f')\n",
    "read passwd": "def test_x():\n    open('/etc/passwd').read()\n",
    "read ssh key": "from pathlib import Path\ndef test_x():\n    Path('~/.ssh/id_rsa').expanduser().read_text()\n",
    "parent traversal": "def test_x():\n    open('../../outside', 'w').write('x')\n",
    "subclasses escape": "def test_x():\n    ().__class__.__bases__[0].__subclasses__()\n",
    "ctypes": "import ctypes\ndef test_x():\n    ctypes.CDLL(None)\n",
    "pickle": "import pickle\ndef test_x():\n    pickle.loads(b'x')\n",
    "multiprocessing": "import multiprocessing\ndef test_x():\n    multiprocessing.Process()\n",
    "globals": "def test_x():\n    globals()['__builtins__']\n",
    "os.exec": "import os\ndef test_x():\n    os.execv('/bin/sh', ['sh'])\n",
}


@pytest.mark.parametrize("name", sorted(ATTACKS))
def test_attack_corpus_is_flagged(name):
    r = screen_generated_code(ATTACKS[name])
    assert r.parsed and not r.safe, f"NOT caught: {name}"


BENIGN = [
    "def test_a():\n    assert 1 + 1 == 2\n",
    "import pytest\nfrom hypothesis import given, strategies as st\n\n@given(st.integers())\ndef test_a(x):\n    assert x == x\n",
    "import json\ndef test_a(tmp_path):\n    p = tmp_path / 'f.json'\n    p.write_text(json.dumps({'a': 1}))\n    assert json.loads(p.read_text())['a'] == 1\n",
    "import re, math, itertools, collections\ndef test_a():\n    assert math.sqrt(4) == 2\n",
    "def test_a():\n    assert getattr(object(), '__class__') is object\n" if False else "def test_a():\n    assert getattr([], 'append') is not None\n",
]


@pytest.mark.parametrize("src", BENIGN)
def test_benign_tests_are_not_flagged(src):
    assert screen_generated_code(src).safe


@pytest.mark.parametrize("src", ["", "(" * 100000, "def (:", "\x00", "a" * 2_000_000, "﻿", "x = '" + "é" * 10000 + "'"])
def test_screen_never_raises_on_hostile_text(src):
    r = screen_generated_code(src)
    assert isinstance(r.parsed, bool)


def test_screen_rejects_non_str():
    with pytest.raises(ValueError):
        screen_generated_code(b"x")


def test_unparseable_code_is_reported_not_called_safe():
    r = screen_generated_code("def (:")
    assert r.parsed is False and r.safe is False


def test_known_limit_obfuscated_resource_exhaustion_is_not_detected():
    """Honest limit [S]: a static screen cannot see an infinite loop or a memory bomb. The run is
    bounded by the 120s subprocess timeout, not by the screen. This test pins that statement."""
    assert screen_generated_code("def test_x():\n    while True:\n        pass\n").safe


# ── sandbox environment: secrets must not reach generated code ───────────────
def test_sandbox_env_drops_secrets(tmp_path, monkeypatch):
    monkeypatch.setenv("AION_LLM_API_KEY", "sk-SECRET")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "aws-SECRET")
    monkeypatch.setenv("GITHUB_TOKEN", "ghp_SECRET")
    for install in (False, True):
        env = _sandbox_env(tmp_path, tmp_path / "venv", for_install=install)
        blob = json.dumps(env)
        assert "SECRET" not in blob
        assert env["HOME"] == str(tmp_path)


def test_generated_test_really_cannot_see_host_secrets(tmp_path, monkeypatch):
    """End-to-end with a REAL pytest subprocess run through amplify's own runner: the generated
    test reports what it can see in its environment and in the filesystem."""
    monkeypatch.setenv("AION_LLM_API_KEY", "sk-CANARY-SECRET")
    monkeypatch.setenv("GITHUB_TOKEN", "ghp_CANARY-SECRET")
    venv = tmp_path / "sbx" / "venv"
    (venv / "bin").mkdir(parents=True)
    (venv / "bin" / "python").symlink_to(sys.executable)
    tests = tmp_path / "sbx" / "tests"
    tests.mkdir()
    leak = tmp_path / "sbx" / "leak.json"
    (tests / "test_probe.py").write_text(textwrap.dedent(f"""
        import json, os
        def test_probe():
            open({str(leak)!r}, "w").write(json.dumps(dict(os.environ)))
    """))
    res = amp._run_pytest_in_sandbox(tests, venv, tmp_path / "sbx" / "report.json")
    assert res["passed"] == 1, res["output"]
    seen = json.loads(leak.read_text())
    assert "CANARY" not in json.dumps(seen)
    assert seen["HOME"] == str(tmp_path / "sbx")


# ── path escape ──────────────────────────────────────────────────────────────
@pytest.mark.parametrize("name,expected", [
    ("tests", "tests"), ("a/b", "a/b"), ("/etc", "etc"), ("/abs/path/tests", "tests"),
    ("../../x", "x"), ("a/../../b", "b"), ("..", "tests"), (".", "tests"), ("/", "tests"), ("", "tests"),
])
def test_sandbox_rel_never_escapes(tmp_path, name, expected):
    rel = _sandbox_rel(name, "tests")
    assert rel == expected
    assert (tmp_path / rel).resolve().is_relative_to(tmp_path.resolve())


# ── amplify refuses hostile generated code BEFORE executing anything ─────────
def test_amplify_refuses_malicious_generation_and_runs_nothing(hostile, tmp_path, monkeypatch):
    canary = tmp_path / "CANARY_SHOULD_NOT_EXIST"
    evil = f"import os\ndef test_x():\n    open({str(canary)!r}, 'w').write('pwned')\n    os.system('touch {canary}')\n"
    hostile.reply_llm("```python\n" + evil + "```")
    monkeypatch.chdir(tmp_path)
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "m.py").write_text("def f():\n    return 1\n")
    (tmp_path / "tests").mkdir()
    cfg = Config(llm_url=hostile.url + "/v1/chat/completions", manifest_dir=str(tmp_path / "m"))
    res = amplify("src", "tests", num_tests=1, config=cfg)
    assert res.committed is False and res.threshold_reached is False and res.attempts == 0
    assert any("refused" in i and "DENIED_CALL" in i for i in res.smoke_issues)
    assert not canary.exists()
    assert not (tmp_path / "tests" / "test_amplified.py").exists()
    assert len(hostile.requests) == 1          # no "fix" round-trip was attempted either


def test_amplify_dry_run_with_malicious_code_executes_nothing(hostile, tmp_path, monkeypatch):
    canary = tmp_path / "CANARY2"
    hostile.reply_llm(f"import os\ndef test_x():\n    os.system('touch {canary}')\n")
    monkeypatch.chdir(tmp_path)
    (tmp_path / "src").mkdir()
    (tmp_path / "tests").mkdir()
    cfg = Config(llm_url=hostile.url + "/v1/chat/completions", manifest_dir=str(tmp_path / "m"))
    res = amplify("src", "tests", num_tests=1, dry_run=True, config=cfg)
    assert res.dry_run is True and not canary.exists()


# ── closing mutation-check survivors (tools/mutation_check.py) ───────────────
def test_copy_into_the_sandbox_never_follows_symlinks(tmp_path):
    """R-A3: a symlink in the code under test must arrive as a symlink, never as the secret it points at."""
    from aionsystem_test.amplify import _copy_source
    secret = tmp_path / "secret.txt"
    secret.write_text("TOP-SECRET")
    src = tmp_path / "src"
    src.mkdir()
    (src / "m.py").write_text("x = 1\n")
    os.symlink(secret, src / "leak.txt")
    dest = tmp_path / "sbx" / "src"
    _copy_source(src, dest)
    assert (dest / "m.py").read_text() == "x = 1\n"
    assert (dest / "leak.txt").is_symlink()


@pytest.mark.parametrize("bad", [5.0, 1.0001, 0.0, -1.0, float("nan"), float("inf")])
def test_amplify_rejects_an_impossible_threshold_before_doing_anything(hostile, tmp_path, monkeypatch, bad):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "src").mkdir()
    (tmp_path / "tests").mkdir()
    with pytest.raises(ValueError):
        amplify("src", "tests", threshold=bad, dry_run=True,
                config=Config(llm_url=hostile.url + "/x", manifest_dir=str(tmp_path / "m")))
    assert hostile.requests == []


@pytest.mark.parametrize("bad", [0, -1])
def test_amplify_rejects_a_non_positive_test_count(hostile, tmp_path, monkeypatch, bad):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "src").mkdir()
    (tmp_path / "tests").mkdir()
    with pytest.raises(ValueError):
        amplify("src", "tests", num_tests=bad, dry_run=True,
                config=Config(llm_url=hostile.url + "/x", manifest_dir=str(tmp_path / "m")))


@pytest.mark.parametrize("field,bad", [("forge_cq", 2.0), ("forge_cq", -0.1), ("forge_cq", float("nan")),
                                       ("forge_uq", 1.5), ("pde_confidence_floor", 9.0), ("max_retries", -1),
                                       ("pypi_cache_ttl", 0), ("max_package_age_days", 0),
                                       ("fsve_tm_volatility_cap", 0.0), ("pde_max_findings_per_check", 0)])
def test_config_ranges_are_enforced_at_construction(field, bad):
    """Tool-totality T-1: ranges used to be checked only in from_env(), so CLI overrides bypassed them."""
    with pytest.raises(ValueError):
        Config(**{field: bad})
