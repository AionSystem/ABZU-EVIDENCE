# FILE: /workspace/tests/property/test_fsve_properties.py
"""Property tests for FSVE score module."""
from hypothesis import given, assume, settings, strategies as st
import pytest
import hashlib

from aionsystem_test import fsve_score as _fsve


def build_score_tensor(coverage_fraction=0.5, pass_rate=0.5, fragile_packages=0, total_packages=1, previous_ev=None):
    return _fsve.build_score_tensor(coverage_fraction, pass_rate, fragile_packages, total_packages, previous_ev)


@given(coverage_fraction=st.floats(min_value=0.0, max_value=1.0), pass_rate=st.floats(min_value=0.0, max_value=1.0))
def test_prop_ev_always_bounded(coverage_fraction, pass_rate):
    """EV is always in [0.0, 1.0]."""
    tensor = build_score_tensor(coverage_fraction=coverage_fraction, pass_rate=pass_rate)
    assert 0.0 <= tensor.ev <= 1.0


@given(fragile=st.integers(min_value=0, max_value=100), total=st.integers(min_value=1, max_value=100))
def test_prop_rs_complement_of_fx(fragile, total):
    """r_s == round(1.0 - f_x, 4)."""
    assume(fragile <= total)
    tensor = build_score_tensor(fragile_packages=fragile, total_packages=total)
    assert tensor.r_s == round(1.0 - tensor.f_x, 4)


@given(
    pair_a=st.tuples(st.floats(min_value=0.0, max_value=1.0), st.floats(min_value=0.0, max_value=1.0)),
    pair_b=st.tuples(st.floats(min_value=0.0, max_value=1.0), st.floats(min_value=0.0, max_value=1.0))
)
def test_prop_seal_changes_on_different_inputs(pair_a, pair_b):
    """Two distinct (coverage_fraction, pass_rate) pairs produce different seals."""
    # v1.6 logic fix: assume pairs are different
    assume(pair_a != pair_b)
    
    tensor1 = build_score_tensor(coverage_fraction=pair_a[0], pass_rate=pair_a[1])
    tensor2 = build_score_tensor(coverage_fraction=pair_b[0], pass_rate=pair_b[1])
    assert tensor1.seal_sha256 != tensor2.seal_sha256


@given(previous_ev=st.floats(min_value=0.0, max_value=1.0), pass_rate=st.floats(min_value=0.0, max_value=1.0))
def test_prop_fmia_g17_caps_ev_within_volatility_cap(previous_ev, pass_rate):
    """After FMIA-G17 fires, ev change is within volatility cap."""
    volatility_cap = 0.20
    tensor = build_score_tensor(coverage_fraction=previous_ev, pass_rate=pass_rate, previous_ev=previous_ev)
    assert abs(tensor.ev - previous_ev) <= volatility_cap + 1e-3


@given(ev=st.floats(min_value=0.0, max_value=1.0))
def test_prop_validity_status_consistent_with_ev(ev):
    """validity_status is consistent with ev thresholds."""
    # Construct tensor with specific ev by manipulating inputs
    # For simplicity, we check the logic directly
    if ev >= 0.70:
        expected = 'VALID'
    elif ev >= 0.40:
        expected = 'DEGRADED'
    else:
        expected = 'SUSPENDED'
    
    # Create a tensor that will have approximately this ev
    tensor = build_score_tensor(coverage_fraction=ev, pass_rate=ev)
    # Due to weighting, actual ev may differ slightly, but status logic should hold
    if tensor.ev >= 0.70:
        assert tensor.validity_status == 'VALID'
    elif tensor.ev >= 0.40:
        assert tensor.validity_status == 'DEGRADED'
    else:
        assert tensor.validity_status == 'SUSPENDED'


@given(coverage_fraction=st.floats(min_value=0.0, max_value=1.0), pass_rate=st.floats(min_value=0.0, max_value=1.0))
def test_prop_tm_zero_when_no_previous(coverage_fraction, pass_rate):
    """previous_ev=None → tensor.t_m == 0.0."""
    tensor = build_score_tensor(coverage_fraction=coverage_fraction, pass_rate=pass_rate, previous_ev=None)
    assert tensor.t_m == 0.0
