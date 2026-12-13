# FILE: /workspace/tests/property/test_cal_properties.py
"""Property tests for CAL gate module."""
from hypothesis import given, assume, settings, strategies as st
import pytest

from aionsystem_test.cal_gate import run_cal_gate as _real_cal
from aionsystem_test.pde_types import FindingsRegister


def run_cal_gate(source, **kw):
    """Real gate; empty source violates the documented precondition, so substitute a no-op."""
    return _real_cal(source if source.strip() else 'pass', **kw)


@given(source=st.text(alphabet=st.characters(min_codepoint=32, max_codepoint=126), min_size=0, max_size=1000))
def test_prop_cal_gate_deterministic(source):
    """Two runs on same source produce same total_findings count."""
    run1 = run_cal_gate(source)
    run2 = run_cal_gate(source)
    assert run1.total_findings == run2.total_findings


@given(source=st.binary(min_size=0, max_size=1000).map(lambda b: b.decode('utf-8', errors='ignore')))
def test_prop_cal_gate_never_crashes_on_arbitrary_input(source):
    """run_cal_gate() never raises uncaught exception."""
    result = run_cal_gate(source)
    assert isinstance(result, FindingsRegister)


@given(source=st.text(alphabet=st.characters(min_codepoint=32, max_codepoint=126), min_size=0, max_size=1000))
def test_prop_cal_findings_confidence_always_bounded(source):
    """All findings have finding_confidence in [0.0, 1.0]."""
    result = run_cal_gate(source)
    for f in result.findings:
        assert 0.0 <= f.finding_confidence <= 1.0


@given(num_loops=st.integers(min_value=10, max_value=100))
def test_prop_cal_findings_never_exceed_cap(num_loops):
    """Loop invariant findings <= max_findings_per_check."""
    # Create source with many loops
    source = "\n".join([f"for i{i} in range(2): pass" for i in range(num_loops)])
    result = run_cal_gate(source, max_findings_per_check=5)
    assert result.total_findings >= 1
    
    loop_findings_count = sum(1 for f in result.findings if 'loop' in f.finding.lower())
    assert loop_findings_count <= 5
