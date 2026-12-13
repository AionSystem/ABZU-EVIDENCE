"""Dependency vulnerability scan via pip-audit (the `safety` CLI now needs an account + API).

Skipped automatically when the vulnerability service is unreachable (offline CI).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


def declared_runtime_deps():
    text = (ROOT / "pyproject.toml").read_text()
    block = re.search(r"^dependencies\s*=\s*\[(.*?)\]", text, re.S | re.M).group(1)
    return {re.split(r"[<>=!~ ]", m)[0].lower() for m in re.findall(r'"([^"]+)"', block)}


@pytest.fixture(scope="module")
def audit():
    proc = subprocess.run([sys.executable, "-m", "pip_audit", "-f", "json", "--progress-spinner", "off"],
                          capture_output=True, text=True, timeout=300)
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError:
        pytest.skip(f"pip-audit unavailable/offline: {proc.stderr[-200:]}")


def test_declared_runtime_deps_are_parsed():
    assert {"requests", "pytest-json-report"} <= declared_runtime_deps()


def test_audit_report_shape(audit):
    assert "dependencies" in audit and isinstance(audit["dependencies"], list)


def test_no_known_vulns_in_declared_runtime_dependencies(audit):
    wanted = declared_runtime_deps()
    bad = [(d["name"], d["version"], [v["id"] for v in d["vulns"]])
           for d in audit["dependencies"] if d["name"].lower() in wanted and d.get("vulns")]
    assert bad == [], f"Vulnerable runtime dependencies: {bad}"


def test_audit_actually_detects_a_known_vulnerable_pin(tmp_path):
    """Adversarial control: an old requests pin must be flagged, proving the scan can fail."""
    req = tmp_path / "req.txt"
    req.write_text("requests==2.19.0\n")
    proc = subprocess.run([sys.executable, "-m", "pip_audit", "-r", str(req), "--no-deps", "--disable-pip",
                           "-f", "json", "--progress-spinner", "off"], capture_output=True, text=True, timeout=300)
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        pytest.skip("pip-audit unavailable/offline")
    assert any(d.get("vulns") for d in data["dependencies"])
