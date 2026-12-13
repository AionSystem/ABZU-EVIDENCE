"""Snapshot (regression) tests of the real FSVE EV rationale / disclaimer / status text."""
from syrupy.assertion import SnapshotAssertion

from aionsystem_test.fsve_score import build_score_tensor


def tensor(cov=0.8, pr=0.9, prev=None):
    return build_score_tensor(cov, pr, 0, 1, prev)


def test_ev_rationale_text(snapshot: SnapshotAssertion):
    assert tensor().ev_weight_rationale == snapshot


def test_disclaimer_text(snapshot: SnapshotAssertion):
    assert tensor().disclaimer == snapshot


def test_rationale_is_independent_of_inputs():
    assert tensor(0.1, 0.2).ev_weight_rationale == tensor(0.9, 0.9, prev=0.1).ev_weight_rationale


def test_rationale_declares_equal_weighting_and_reasoned_tag(snapshot: SnapshotAssertion):
    r = tensor().ev_weight_rationale
    assert "equal" in r.lower() and "[R]" in r
    assert r == snapshot(name="again")


def test_status_snapshot_when_volatility_cap_fires(snapshot: SnapshotAssertion):
    t = tensor(1.0, 1.0, prev=0.5)
    assert {"fmia_status": t.fmia_status, "capped": t.volatility_cap_applied, "ev": t.ev,
            "t_m": t.t_m, "validity": t.validity_status} == snapshot


def test_status_snapshot_standard_run(snapshot: SnapshotAssertion):
    t = tensor()
    assert {"fmia_status": t.fmia_status, "ev": t.ev, "t_m": t.t_m, "validity": t.validity_status,
            "f_x": t.f_x, "r_s": t.r_s} == snapshot


def test_rationale_length_reasonable():
    assert 20 <= len(tensor().ev_weight_rationale) <= 600
