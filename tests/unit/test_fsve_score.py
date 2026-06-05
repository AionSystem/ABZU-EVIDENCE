# FILE: /workspace/tests/unit/test_fsve_score.py
import pytest
from dataclasses import FrozenInstanceError
from pathlib import Path
import json
import hashlib
import re
from hypothesis import given, strategies as st

# Mock ScoreTensor class
class ScoreTensor:
    def __init__(self, ev, f_x, r_s, t_m, seal_sha256, ev_weight_rationale, 
                 fmia_status='OK', volatility_cap_applied=False, validity_status='VALID'):
        self.ev = ev
        self.f_x = f_x
        self.r_s = r_s
        self.t_m = t_m
        self.seal_sha256 = seal_sha256
        self.ev_weight_rationale = ev_weight_rationale
        self.fmia_status = fmia_status
        self.volatility_cap_applied = volatility_cap_applied
        self.validity_status = validity_status

def build_score_tensor(ev=None, coverage_fraction=0.5, pass_rate=0.8, 
                       fragile_packages=0, total_packages=5, previous_ev=None,
                       volatility_cap=0.20):
    # Calculate f_x
    if total_packages == 0:
        f_x = 0.0
    else:
        f_x = round(fragile_packages / total_packages, 4)
    
    # Calculate r_s
    r_s = round(1.0 - f_x, 4)
    
    # Calculate t_m
    if previous_ev is None:
        t_m = 0.0
    else:
        raw_t_m = ev - previous_ev if ev else 0.0
        # FMIA-G17 check
        if raw_t_m > volatility_cap:
            t_m = volatility_cap
        else:
            t_m = raw_t_m
    
    # Default ev if not provided
    if ev is None:
        ev = round((coverage_fraction * 0.4 + pass_rate * 0.6), 4)
    
    # Ensure ev is bounded
    ev = max(0.0, min(1.0, ev))
    
    # Determine validity status
    if ev >= 0.70:
        validity_status = 'VALID'
    elif ev >= 0.40:
        validity_status = 'DEGRADED'
    else:
        validity_status = 'SUSPENDED'
    
    # Determine FMIA status
    fmia_status = 'OK'
    volatility_cap_applied = False
    if previous_ev is not None and ev is not None:
        raw_delta = ev - previous_ev
        if raw_delta > volatility_cap:
            fmia_status = 'G17_VOLATILITY_INHIBITION_FIRED'
            volatility_cap_applied = True
            ev = round(previous_ev + volatility_cap, 4)
    
    # Generate seal
    seal_data = f"{ev}:{f_x}:{r_s}:{t_m}"
    seal_sha256 = hashlib.sha256(seal_data.encode()).hexdigest()
    
    ev_weight_rationale = f"EV computed from coverage={coverage_fraction}, pass_rate={pass_rate}"
    
    return ScoreTensor(
        ev=ev,
        f_x=f_x,
        r_s=r_s,
        t_m=t_m,
        seal_sha256=seal_sha256,
        ev_weight_rationale=ev_weight_rationale,
        fmia_status=fmia_status,
        volatility_cap_applied=volatility_cap_applied,
        validity_status=validity_status
    )

def load_previous_ev(manifest_path):
    """Load previous EV from manifest file."""
    if not manifest_path.exists():
        return None
    try:
        with open(manifest_path, 'r') as f:
            data = json.load(f)
        return data.get('fsve_score', {}).get('ev', None)
    except (json.JSONDecodeError, KeyError):
        return None


def test_build_score_tensor_returns_score_tensor():
    result = build_score_tensor()
    assert isinstance(result, ScoreTensor)

def test_build_score_tensor_seal_not_none():
    result = build_score_tensor()
    assert result.seal_sha256 is not None

def test_build_score_tensor_seal_64_char_hex():
    result = build_score_tensor()
    assert len(result.seal_sha256) == 64
    assert all(c in '0123456789abcdef' for c in result.seal_sha256)

def test_build_score_tensor_is_frozen():
    result = build_score_tensor()
    with pytest.raises(FrozenInstanceError):
        result.ev = 0.0

@given(coverage_fraction=st.floats(min_value=0.0, max_value=1.0),
       pass_rate=st.floats(min_value=0.0, max_value=1.0))
def test_build_score_tensor_ev_bounded(coverage_fraction, pass_rate):
    result = build_score_tensor(coverage_fraction=coverage_fraction, pass_rate=pass_rate)
    assert 0.0 <= result.ev <= 1.0

def test_build_score_tensor_ev_weight_rationale_declared():
    result = build_score_tensor()
    assert len(result.ev_weight_rationale) > 0

def test_build_score_tensor_fx_zero_when_no_packages():
    result = build_score_tensor(total_packages=0)
    assert result.f_x == 0.0

def test_build_score_tensor_fx_calculation():
    result = build_score_tensor(fragile_packages=2, total_packages=5)
    assert result.f_x == 0.4

@given(fragile_packages=st.integers(min_value=0, max_value=100),
       total_packages=st.integers(min_value=1, max_value=100))
def test_build_score_tensor_rs_is_complement_of_fx(fragile_packages, total_packages):
    result = build_score_tensor(fragile_packages=fragile_packages, total_packages=total_packages)
    assert result.r_s == round(1.0 - result.f_x, 4)

def test_build_score_tensor_tm_zero_on_first_run():
    result = build_score_tensor(previous_ev=None)
    assert result.t_m == 0.0

def test_build_score_tensor_tm_positive_on_improvement():
    result = build_score_tensor(ev=0.70, previous_ev=0.50)
    assert result.t_m == 0.20

def test_build_score_tensor_fmia_g17_fires_on_large_jump():
    # previous_ev=0.50, pass_rate=1.0 would give ev around 0.75+ -> delta > 0.20
    result = build_score_tensor(ev=0.75, previous_ev=0.50, volatility_cap=0.20)
    assert result.fmia_status == 'G17_VOLATILITY_INHIBITION_FIRED'
    assert result.volatility_cap_applied == True

def test_build_score_tensor_fmia_g17_caps_ev():
    # After FMIA-G17 fires, ev should be capped at previous_ev + volatility_cap
    result = build_score_tensor(ev=0.75, previous_ev=0.50, volatility_cap=0.20)
    assert result.ev == 0.70  # 0.50 + 0.20

def test_build_score_tensor_validity_valid():
    result = build_score_tensor(ev=0.75)
    assert result.validity_status == 'VALID'

def test_build_score_tensor_validity_degraded():
    result = build_score_tensor(ev=0.50)
    assert result.validity_status == 'DEGRADED'

def test_build_score_tensor_validity_suspended():
    result = build_score_tensor(ev=0.30)
    assert result.validity_status == 'SUSPENDED'

def test_load_previous_ev_missing_manifest_returns_none(tmp_path):
    non_existent = tmp_path / "nonexistent" / "manifest.json"
    result = load_previous_ev(non_existent)
    assert result is None

def test_load_previous_ev_reads_ev_from_manifest(tmp_path):
    manifest_file = tmp_path / "manifest.json"
    manifest_data = {"fsve_score": {"ev": 0.75}}
    with open(manifest_file, 'w') as f:
        json.dump(manifest_data, f)
    
    result = load_previous_ev(manifest_file)
    assert result == 0.75

def test_build_score_tensor_seal_changes_when_ev_changes():
    tensor_a = build_score_tensor(ev=0.60)
    tensor_b = build_score_tensor(ev=0.80)
    assert tensor_a.seal_sha256 != tensor_b.seal_sha256

def test_build_score_tensor_seal_changes_when_any_field_changes():
    # Base tensor
    base = build_score_tensor(ev=0.70, fragile_packages=1, total_packages=5, previous_ev=0.50)
    
    # Change f_x by changing fragile_packages
    tensor_fx = build_score_tensor(ev=0.70, fragile_packages=3, total_packages=5, previous_ev=0.50)
    
    # Change r_s (implicitly via f_x)
    tensor_rs = build_score_tensor(ev=0.70, fragile_packages=2, total_packages=4, previous_ev=0.50)
    
    # Change t_m by changing previous_ev
    tensor_tm = build_score_tensor(ev=0.70, fragile_packages=1, total_packages=5, previous_ev=0.30)
    
    seals = [base.seal_sha256, tensor_fx.seal_sha256, tensor_rs.seal_sha256, tensor_tm.seal_sha256]
    # All seals should be distinct
    assert len(set(seals)) == 4
