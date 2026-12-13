"""Snapshot (regression) tests of the real FORGE council-verdict text.

Update intentionally with:  pytest tests/regression --snapshot-update
"""
from syrupy.assertion import SnapshotAssertion

from aionsystem_test.cal_gate import run_cal_gate
from aionsystem_test.fa_gate import run_fa_gate
from aionsystem_test.forge_audit import merge_gate_registers
from helpers import build_finding, build_register

CLEAN = 'def f():\n    """speech_act: ASSERTIVE\n    computability_class: FINITE\n    abstraction_bargain: x"""\n    return 1\n'
BARE = "def f():\n    try:\n        pass\n    except:\n        pass\n"


def verdict(cal, fa, **kw):
    return merge_gate_registers(cal, fa, **kw).merged_register.forge_council_verdict


def test_verdict_clean_code(snapshot: SnapshotAssertion):
    assert verdict(run_cal_gate(CLEAN), run_fa_gate(CLEAN)) == snapshot


def test_verdict_critical_finding(snapshot: SnapshotAssertion):
    assert verdict(run_cal_gate(BARE), run_fa_gate(CLEAN)) == snapshot


def test_verdict_bypassed_run(snapshot: SnapshotAssertion):
    r = merge_gate_registers(None, None, skip_compliance=True, skip_reason="snapshot")
    assert r.merged_register.forge_council_verdict == snapshot
    assert r.skip_compliance_audit_trail == snapshot(name="audit_trail")


def test_verdict_inter_domain_synthesis(snapshot: SnapshotAssertion):
    cal = build_register([build_finding(severity="HIGH", region="line 3", forge_role="SA")])
    fa = build_register([build_finding(severity="HIGH", region="function 'g' line 3", forge_role="EL")])
    assert verdict(cal, fa) == snapshot


def test_verdict_has_no_placeholder_text():
    for text in (verdict(run_cal_gate(CLEAN), run_fa_gate(CLEAN)), verdict(run_cal_gate(BARE), None)):
        assert text and not any(p in text for p in ("TODO", "FIXME", "[PLACEHOLDER]", "None"))
