"""magnify's real install path, end to end in a real subprocess: a stand-in `pip` module is placed on
PYTHONPATH (a real file, really executed, nothing patched) and records the argv it receives."""
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone

import pytest

pytestmark = pytest.mark.redteam

STUB = '''import json, os, sys
with open(os.environ["PIP_ARGV_LOG"], "a") as f:
    f.write(json.dumps(sys.argv[1:]) + "\\n")
'''


def test_pip_receives_names_only_after_a_double_dash_guard(hostile, tmp_path):
    stubdir = tmp_path / "stub"
    (stubdir / "pip").mkdir(parents=True)
    (stubdir / "pip" / "__init__.py").write_text("")
    (stubdir / "pip" / "__main__.py").write_text(STUB)
    log = tmp_path / "argv.log"
    t = (datetime.now(timezone.utc) - timedelta(days=5)).strftime("%Y-%m-%dT%H:%M:%SZ")
    rel = {"info": {"version": "1"}, "releases": {"1": [{"upload_time": t}]}}

    def handler(req):
        if req["path"].startswith("/pypi/"):
            return 200, {}, json.dumps(rel).encode()
        names = ["good-pkg", "--index-url=http://evil/simple", "-r evil.txt", "git+https://evil/x"]
        return 200, {}, json.dumps({"choices": [{"message": {"content": json.dumps(names)}}]}).encode()

    hostile.handler = handler
    (tmp_path / "tests").mkdir()
    env = {k: v for k, v in os.environ.items() if not k.startswith("AIONSYSTEM_")}
    env.update({"AIONSYSTEM_LLM_URL": hostile.url + "/v1/chat/completions", "AION_PYPI_JSON_URL": hostile.url + "/pypi/{}/json",
                "PYTHONPATH": os.pathsep.join(filter(None, [str(stubdir), os.environ.get("PYTHONPATH", "")])), "PIP_ARGV_LOG": str(log), "AIONSYSTEM_MANIFEST_DIR": str(tmp_path / "m")})
    r = subprocess.run([sys.executable, "-c", "from aionsystem_test.cli import main; main()", "magnify"],
                       cwd=tmp_path, env=env, input="y\n", capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr[-500:]
    calls = [json.loads(ln) for ln in log.read_text().splitlines()]
    assert calls == [["install", "--", "good-pkg"]]
