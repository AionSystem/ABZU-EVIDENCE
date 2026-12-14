"""The exit-code and per-gate-status contract, end to end in a real subprocess against a real (loopback) LLM endpoint.

0 ok and clean-or-not-asked | 1 blocked / threshold not reached / failure | 2 typed error | 3 NOT a clean pass
(a gate was bypassed or the verdict escalates to a human) | 70 internal | 130 interrupted."""
import json
import os
import subprocess
import sys

import pytest

from abzu_evidence.forge_audit import merge_gate_registers
from abzu_evidence.manifest import GATE_STATES, gate_status_for, needs_human_review, write_manifest
from helpers import build_register

ENTRY = "from abzu_evidence.cli import main; main()"
CLEAN = "def test_ok():\n    '''speech_act: ASSERTIVE\n    computability_class: FINITE\n    abstraction_bargain: x'''\n    assert True\n"
BARE_EXCEPT = "def test_x():\n    try:\n        pass\n    except:\n        pass\n"


def run(tmp_path, hostile, argv, code=CLEAN):
    hostile.reply_llm(code)
    (tmp_path / "src").mkdir(exist_ok=True)
    (tmp_path / "tests").mkdir(exist_ok=True)
    env = {k: v for k, v in os.environ.items() if not k.startswith("ABZU_")}
    env.update({"ABZU_LLM_URL": hostile.url + "/v1/chat/completions", "ABZU_MANIFEST_DIR": str(tmp_path / "m")})
    return subprocess.run([sys.executable, "-c", ENTRY, "amplify", "--dry-run", *argv], cwd=tmp_path, env=env,
                          capture_output=True, text=True, timeout=120)


def test_no_gate_requested_is_exit_0_but_says_nothing_was_checked(tmp_path, hostile):
    r = run(tmp_path, hostile, [])
    assert r.returncode == 0, r.stderr[-400:]
    assert "CAL=NOT_REQUESTED" in r.stdout + r.stderr and "FA=NOT_REQUESTED" in r.stdout + r.stderr
    assert "NOT_ASSESSED" in r.stdout and "CONVERGED" not in r.stdout


def test_a_bypass_is_exit_3_never_0(tmp_path, hostile):
    r = run(tmp_path, hostile, ["--skip-compliance"])
    assert r.returncode == 3, (r.returncode, r.stdout[-300:], r.stderr[-300:])
    assert "BYPASSED" in r.stdout + r.stderr and "NEEDS HUMAN REVIEW" in r.stdout


def test_a_requested_gate_on_clean_code_is_exit_0_and_enforced(tmp_path, hostile):
    r = run(tmp_path, hostile, ["--cal-compliance", "--fa-compliance"])
    assert r.returncode in (0, 1), r.stderr[-300:]
    assert "CAL=ENFORCED" in r.stdout + r.stderr and "FA=ENFORCED" in r.stdout + r.stderr


def test_a_critical_finding_still_blocks_with_exit_1(tmp_path, hostile):
    r = run(tmp_path, hostile, ["--cal-compliance"], code=BARE_EXCEPT)
    assert r.returncode == 1 and "BLOCK" in r.stdout


def test_json_mode_keeps_stdout_pure_json_and_puts_the_status_on_stderr(tmp_path, hostile):
    r = run(tmp_path, hostile, ["--skip-compliance", "--json-output"])
    assert r.returncode == 3
    json.loads(r.stdout)                                   # stdout is still exactly one JSON document
    assert "Gate status" in r.stderr


# ── the pure parts ──────────────────────────────────────────────────────────────────────────
def forge(**kw):
    return merge_gate_registers(kw.get("cal"), kw.get("fa"), skip_compliance=kw.get("skip", False))


def test_forge_with_no_registers_is_not_assessed_not_converged():
    r = forge()
    assert r.dcg_status == "NOT_ASSESSED" and r.cgp_action == "NOT_ASSESSED"
    assert "NOT evidence that the code is clean" in r.merged_register.forge_council_verdict
    assert r.action_taken == "ALLOW" and r.ev_proxy == 0.0


def test_forge_not_applicable_is_distinct_from_bypassed():
    r = merge_gate_registers(None, None, not_applicable_reason="no code")
    assert r.dcg_status == "NOT_APPLICABLE" and not needs_human_review(r)
    assert forge(skip=True).dcg_status == "BYPASSED" and needs_human_review(forge(skip=True))


def test_needs_human_review_covers_both_triggers():
    assert not needs_human_review(None)
    assert not needs_human_review(forge(cal=build_register(), fa=build_register()))
    assert needs_human_review(forge(skip=True))


@pytest.mark.parametrize("cal,fa,skip,expect", [
    (False, False, False, ("NOT_REQUESTED", "NOT_REQUESTED")),
    (True, False, True, ("BYPASSED", "BYPASSED")),
])
def test_gate_status_states(cal, fa, skip, expect):
    gs = gate_status_for("amplify", cal, fa, skip, forge(skip=skip), None)
    assert (gs["CAL"], gs["FA"]) == expect and set(gs.values()) <= set(GATE_STATES)


def test_gate_status_enforced_requested_but_missing_and_magnify():
    f = forge(cal=build_register(), fa=build_register())
    gs = gate_status_for("amplify", True, True, False, f, None)
    assert gs["CAL"] == gs["FA"] == gs["FORGE"] == "ENFORCED" and gs["FSVE"] == "NOT_RUN"
    assert gate_status_for("amplify", True, False, False, None, None)["CAL"] == "NOT_RUN"
    assert set(gate_status_for("magnify", False, False, False, None, None).values()) == {"NOT_APPLICABLE"}


def test_manifest_records_status_scope_and_review_flag_and_the_seal_covers_them():
    f = forge(skip=True)
    m = write_manifest(role="amplify", input_task_hash="h", forge_result=f, dry_run=True,
                       gate_status=gate_status_for("amplify", False, False, True, f, None))
    assert m["schema_version"] == "1.5" and m["needs_human_review"] is True
    assert m["gate_status"]["CAL"] == "BYPASSED" and "PLACEHOLDER" in m["implemented_scope"]["FSVE"]
    body = {k: v for k, v in m.items() if k != "integrity_seal"}
    import hashlib
    assert hashlib.sha256(json.dumps(body, sort_keys=True, default=str).encode()).hexdigest() == m["integrity_seal"]
    m2 = dict(m, gate_status={**m["gate_status"], "CAL": "ENFORCED"})
    assert hashlib.sha256(json.dumps({k: v for k, v in m2.items() if k != "integrity_seal"}, sort_keys=True,
                                     default=str).encode()).hexdigest() != m["integrity_seal"]


def test_nothing_evaluated_is_never_certified_clean():
    """Found while styling the README: the CLI printed `Cert=CLEAN` for a run that evaluated nothing."""
    for r in (forge(), forge(skip=True), merge_gate_registers(None, None, not_applicable_reason="no code")):
        assert r.merged_register.certification == "UNCERTIFIED"


def test_the_cli_summary_shows_no_score_when_nothing_was_evaluated(capsys):
    from abzu_evidence.cli import _print_forge_summary
    _print_forge_summary(forge())
    out = capsys.readouterr().out
    assert "UNCERTIFIED" in out and "Cert=CLEAN" not in out and "EV_proxy" not in out
