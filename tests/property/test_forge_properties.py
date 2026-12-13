# FILE: /workspace/tests/property/test_forge_properties.py
"""Property tests for Forge audit module."""
from hypothesis import given, assume, settings, strategies as st
import pytest
import hashlib

from aionsystem_test.forge_audit import merge_gate_registers
from helpers import build_finding, build_register

SEV = st.sampled_from(["LOW", "MEDIUM", "HIGH", "CRITICAL"])
findings_st = st.lists(
    st.builds(build_finding, severity=SEV, region=st.text(min_size=1, max_size=20), forge_role=st.sampled_from(["SA", "EL"])),
    max_size=8,
)


@given(cal_findings=findings_st, fa_findings=findings_st)
def test_prop_merge_dedup_idempotent(cal_findings, fa_findings):
    """Merging same two registers twice produces same total_findings."""
    cal_reg = build_register(cal_findings)
    fa_reg = build_register(fa_findings)
    
    result1 = merge_gate_registers(cal_reg, fa_reg)
    result2 = merge_gate_registers(cal_reg, fa_reg)
    
    assert result1.merged_register.total_findings == result2.merged_register.total_findings


@given(cal_findings=findings_st, fa_findings=findings_st)
def test_prop_merge_ev_proxy_bounded(cal_findings, fa_findings):
    """result.ev_proxy in [0.0, 1.0] always."""
    cal_reg = build_register(cal_findings)
    fa_reg = build_register(fa_findings)
    result = merge_gate_registers(cal_reg, fa_reg)
    assert 0.0 <= result.ev_proxy <= 1.0


@given(forge_cq=st.floats(min_value=0.0, max_value=1.0))
def test_prop_merge_cq_threshold_ge_0_70(forge_cq):
    """cq_threshold always >= 0.70."""
    result = merge_gate_registers(build_register(), build_register(), forge_cq=forge_cq)
    assert result.cq_adjusted_threshold >= 0.70


@given(skip_reason=st.text(min_size=0, max_size=100))
def test_prop_bypass_always_produces_bypassed_status(skip_reason):
    """skip_compliance=True always → dcg_status='BYPASSED'."""
    result = merge_gate_registers(None, None, skip_compliance=True, skip_reason=skip_reason)
    assert result.dcg_status == 'BYPASSED'
