import pytest
from syrupy.assertion import SnapshotAssertion

def generate_forge_verdict(clean_code=True, critical=False, bypass=False, inter_domain=False):
    if bypass:
        return "Compliance bypassed for test run."
    if critical:
        return "CRITICAL findings detected. Action: BLOCK."
    if inter_domain:
        return "Inter-domain synthesis detected. Escalation required."
    if clean_code:
        return "Code quality converged. Action: ALLOW."
    return "Findings present. Review required."

def test_snapshot_forge_verdict_clean_code(snapshot: SnapshotAssertion):
    verdict = generate_forge_verdict(clean_code=True)
    assert verdict == snapshot

def test_snapshot_forge_verdict_critical_finding_present(snapshot: SnapshotAssertion):
    verdict = generate_forge_verdict(critical=True)
    assert verdict == snapshot

def test_snapshot_forge_verdict_bypassed_run(snapshot: SnapshotAssertion):
    verdict = generate_forge_verdict(bypass=True)
    assert verdict == snapshot

def test_snapshot_forge_verdict_stalled_inter_domain(snapshot: SnapshotAssertion):
    verdict = generate_forge_verdict(inter_domain=True)
    assert verdict == snapshot

def test_snapshot_forge_verdict_contains_no_placeholder_text(snapshot: SnapshotAssertion):
    verdict = generate_forge_verdict(clean_code=True)
    assert "TODO" not in verdict
    assert "FIXME" not in verdict
    assert "[PLACEHOLDER]" not in verdict
    assert verdict == snapshot

def test_snapshot_forge_verdict_update_requires_explicit_flag(snapshot: SnapshotAssertion):
    verdict = generate_forge_verdict(clean_code=True)
    assert verdict == snapshot
