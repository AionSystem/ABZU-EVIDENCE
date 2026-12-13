"""Static security analysis of the real package with bandit (via `python -m bandit`)."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
# Ratchet: B101 (assert) is used for precondition validation. It must not grow unnoticed.
# NOTE: asserts are stripped under `python -O`; converting them to exceptions is tracked in TASKS.md.
B101_BASELINE = 30


def run_bandit(*args):
    return subprocess.run([sys.executable, "-m", "bandit", *args], capture_output=True, text=True, cwd=ROOT)


@pytest.fixture(scope="module")
def report():
    proc = run_bandit("-r", str(SRC), "-f", "json", "-q")
    return json.loads(proc.stdout)


def by_id(report, test_id):
    return [r for r in report["results"] if r["test_id"] == test_id]


def test_src_exists_and_was_scanned(report):
    assert SRC.exists() and report["metrics"]["_totals"]["loc"] > 500


def test_no_high_severity_issues(report):
    assert [r["test_id"] for r in report["results"] if r["issue_severity"] == "HIGH"] == []


def test_no_medium_severity_issues(report):
    assert [(r["test_id"], r["filename"], r["line_number"]) for r in report["results"]
            if r["issue_severity"] == "MEDIUM"] == []


def test_no_shell_true(report):
    assert by_id(report, "B602") == [] and by_id(report, "B604") == []
    assert "shell=True" not in "".join(p.read_text() for p in SRC.rglob("*.py"))


def test_no_hardcoded_secrets(report):
    # B105 fires on `"0.0"`-style strings assigned to variables named like `pass_rate`; allow only those false positives.
    for r in by_id(report, "B105") + by_id(report, "B106") + by_id(report, "B107"):
        assert r["code"].count("pass_rate") or "0.0" in r["issue_text"], r


def test_no_weak_random_or_pickle_or_eval(report):
    for bid in ("B311", "B301", "B302", "B307", "B102", "B506"):
        assert by_id(report, bid) == [], bid


def test_subprocess_calls_use_argument_lists(report):
    """B603 (subprocess without shell) is expected; B602/B604/B605/B606/B607 would be real problems."""
    for bid in ("B602", "B604", "B605", "B606"):
        assert by_id(report, bid) == []


def test_assert_usage_does_not_grow(report):
    assert len(by_id(report, "B101")) <= B101_BASELINE


def test_json_report_is_parseable_and_has_results_key(report):
    assert "results" in report and "metrics" in report


def test_bandit_detects_known_bad_pattern(tmp_path):
    """Adversarial control: the scanner must flag shell=True so the clean result above means something."""
    bad = tmp_path / "bad.py"
    bad.write_text("import subprocess\nsubprocess.run('ls', shell=True)\n")
    r = run_bandit(str(bad), "-f", "json", "-q")
    ids = {x["test_id"] for x in json.loads(r.stdout)["results"]}
    assert "B602" in ids and r.returncode != 0
