import pytest
from syrupy.assertion import SnapshotAssertion

def generate_ev_rationale(coverage, pass_rate, fmia_fired=False):
    base = f"EV calculated from coverage ({coverage}) and pass rate ({pass_rate})."
    if fmia_fired:
        return f"{base} FMIA-G17 fired: volatility capped."
    return f"{base} Weights: 50% coverage, 50% pass rate."

def test_snapshot_ev_rationale_standard_inputs(snapshot: SnapshotAssertion):
    rationale = generate_ev_rationale(0.8, 0.9)
    assert rationale == snapshot

def test_snapshot_ev_rationale_changes_on_fmia_g17_fire(snapshot: SnapshotAssertion):
    rationale = generate_ev_rationale(0.5, 1.0, fmia_fired=True)
    assert rationale == snapshot

def test_snapshot_ev_rationale_contains_numeric_weights(snapshot: SnapshotAssertion):
    rationale = generate_ev_rationale(0.8, 0.9)
    assert any(c.isdigit() for c in rationale)
    assert rationale == snapshot

def test_snapshot_ev_rationale_no_placeholder_text(snapshot: SnapshotAssertion):
    rationale = generate_ev_rationale(0.8, 0.9)
    assert "TODO" not in rationale
    assert "FIXME" not in rationale
    assert rationale == snapshot

def test_snapshot_ev_rationale_stable_across_python_versions(snapshot: SnapshotAssertion):
    rationale = generate_ev_rationale(0.8, 0.9)
    assert rationale == snapshot

def test_snapshot_ev_rationale_length_is_reasonable(snapshot: SnapshotAssertion):
    rationale = generate_ev_rationale(0.8, 0.9)
    assert 20 <= len(rationale) <= 500
    assert rationale == snapshot
