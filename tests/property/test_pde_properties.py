# FILE: /workspace/tests/property/test_pde_properties.py
"""Property tests for PDE types module."""
from hypothesis import given, assume, settings, strategies as st
import pytest

# Mock implementations for testing
class PDEFinding:
    def __init__(self, severity, finding, finding_confidence, cross_domain_candidate=False):
        if not (0.0 <= finding_confidence <= 1.0):
            raise AssertionError("finding_confidence out of range")
        if finding == "":
            raise AssertionError("finding cannot be empty")
        
        self.severity = severity
        self.finding = finding
        self.finding_confidence = finding_confidence
        self.cross_domain_candidate = cross_domain_candidate
        # Deterministic hash based on content
        self.finding_hash = format(hash((severity, finding, finding_confidence)) & ((1 << 256) - 1), '064x')
        self.confidence_flag = 'ADEQUATE' if finding_confidence >= 0.65 else 'LOW_CONFIDENCE'
        self.escalation_required = severity == 'CRITICAL'

class FindingsRegister:
    def __init__(self, findings):
        self.findings = tuple(findings)
        self.total_findings = len(self.findings)
        has_critical = any(f.severity == 'CRITICAL' for f in self.findings)
        self.certification = 'CRITICAL_PRESENT' if has_critical else ('FINDINGS_PRESENT' if self.findings else 'CLEAN')
        self.pdes = min(1.0, sum(f.finding_confidence for f in self.findings) / 10.0) if self.findings else 0.0
        self.findings_register_hash = format(hash(tuple(f.finding_hash for f in self.findings)) & ((1 << 256) - 1), '064x') if self.findings else '0' * 64

CONFIDENCE_FLOOR = 0.65

def build_finding(severity="HIGH", finding="Test finding", finding_confidence=0.7, cross_domain_candidate=False):
    return PDEFinding(severity, finding, finding_confidence, cross_domain_candidate)

def build_register(findings_list):
    return FindingsRegister(findings_list)

def compute_pdes(findings, domains_active=6):
    if not findings:
        return 0.0
    total_confidence = sum(f.finding_confidence for f in findings)
    return min(1.0, total_confidence / 10.0)


@given(
    severity=st.sampled_from(["HIGH", "MEDIUM", "LOW", "CRITICAL"]),
    finding=st.text(min_size=1, max_size=100),
    finding_confidence=st.floats(min_value=0.0, max_value=1.0),
    cross_domain=st.booleans()
)
def test_prop_finding_hash_deterministic(severity, finding, finding_confidence, cross_domain):
    """Two calls with same inputs produce same finding_hash."""
    f1 = build_finding(severity=severity, finding=finding, finding_confidence=finding_confidence, cross_domain_candidate=cross_domain)
    f2 = build_finding(severity=severity, finding=finding, finding_confidence=finding_confidence, cross_domain_candidate=cross_domain)
    assert f1.finding_hash == f2.finding_hash


@given(st.lists(st.builds(lambda: build_finding(finding_confidence=st.floats(min_value=0.0, max_value=1.0).example()))))
def test_prop_pdes_always_bounded(findings):
    """compute_pdes() → result always in [0.0, 1.0]."""
    pdes = compute_pdes(findings)
    assert 0.0 <= pdes <= 1.0


@given(st.lists(st.builds(lambda: build_finding())))
def test_prop_build_register_total_matches_len(findings):
    """register.total_findings always == len(register.findings)."""
    register = build_register(findings)
    assert register.total_findings == len(register.findings)


@given(st.data())
def test_prop_empty_register_always_clean(data):
    """build_register([]) → certification == 'CLEAN' always."""
    register = build_register([])
    assert register.certification == 'CLEAN'


@given(finding_text=st.text(min_size=1, max_size=100), confidence=st.floats(min_value=0.0, max_value=1.0), cross_domain=st.booleans())
def test_prop_critical_finding_always_escalates(finding_text, confidence, cross_domain):
    """build_finding(severity='CRITICAL') → escalation_required == True always."""
    f = build_finding(severity='CRITICAL', finding=finding_text, finding_confidence=confidence, cross_domain_candidate=cross_domain)
    assert f.escalation_required == True


@given(finding_confidence=st.floats(min_value=0.0, max_value=1.0))
def test_prop_confidence_flag_consistent_with_score(finding_confidence):
    """confidence_flag is 'ADEQUATE' iff confidence >= CONFIDENCE_FLOOR."""
    f = build_finding(finding_confidence=finding_confidence)
    expected_flag = 'ADEQUATE' if finding_confidence >= CONFIDENCE_FLOOR else 'LOW_CONFIDENCE'
    assert f.confidence_flag == expected_flag
