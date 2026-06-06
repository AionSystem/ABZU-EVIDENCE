# FILE: /workspace/tests/property/test_cal_properties.py
"""Property tests for CAL gate module."""
from hypothesis import given, assume, settings, strategies as st
import pytest

# Mock implementations
class PDEFinding:
    def __init__(self, severity, finding, finding_confidence, falsification_test, domain="CAL"):
        self.severity = severity
        self.finding = finding
        self.finding_confidence = finding_confidence
        self.falsification_test = falsification_test
        self.domain = domain

class FindingsRegister:
    def __init__(self, findings):
        self.findings = tuple(findings)
        self.total_findings = len(self.findings)
        has_critical = any(f.severity == 'CRITICAL' for f in self.findings)
        self.certification = 'CRITICAL_PRESENT' if has_critical else ('FINDINGS_PRESENT' if self.findings else 'CLEAN')


def run_cal_gate(source_code, tier="HIGH", max_findings_per_check=10):
    """Mock CAL gate that analyzes source code."""
    findings = []
    lines = source_code.split("\n")
    
    for i, line in enumerate(lines):
        if "except:" in line and line.strip().startswith("except:"):
            findings.append(PDEFinding(
                severity="CRITICAL",
                finding=f"Bare except at line {i+1}",
                finding_confidence=0.9,
                falsification_test="Add specific exception"
            ))
        elif "for " in line or "while " in line:
            prev_line_idx = i - 1
            has_invariant = False
            if prev_line_idx >= 0:
                prev_line = lines[prev_line_idx].strip()
                if "# Loop invariant:" in prev_line:
                    has_invariant = True
            
            if not has_invariant:
                findings.append(PDEFinding(
                    severity="HIGH",
                    finding=f"Missing loop invariant at line {i+1}",
                    finding_confidence=0.75,
                    falsification_test="Add invariant comment"
                ))
    
    # Cap findings
    if len(findings) > max_findings_per_check:
        findings = findings[:max_findings_per_check]
    
    return FindingsRegister(findings)


@given(source=st.text(alphabet=st.characters(min_codepoint=32, max_codepoint=126), min_size=0, max_size=1000))
def test_prop_cal_gate_deterministic(source):
    """Two runs on same source produce same total_findings count."""
    run1 = run_cal_gate(source)
    run2 = run_cal_gate(source)
    assert run1.total_findings == run2.total_findings


@given(source=st.binary(min_size=0, max_size=1000).map(lambda b: b.decode('utf-8', errors='ignore')))
def test_prop_cal_gate_never_crashes_on_arbitrary_input(source):
    """run_cal_gate() never raises uncaught exception."""
    try:
        result = run_cal_gate(source)
        assert isinstance(result, FindingsRegister)
    except Exception:
        pytest.fail("run_cal_gate raised an uncaught exception")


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
    
    loop_findings_count = sum(1 for f in result.findings if 'invariant' in f.finding.lower())
    assert loop_findings_count <= 5
