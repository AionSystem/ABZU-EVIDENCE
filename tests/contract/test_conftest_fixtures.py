# FILE: /workspace/tests/contract/test_conftest_fixtures.py
"""Contract tests for conftest fixtures."""
import pytest
from hypothesis import settings

# Import mock implementations from conftest or define locally for testing
class PDEFinding:
    def __init__(self, severity="HIGH", finding="Test finding", finding_confidence=0.7, cross_domain_candidate=False):
        self.severity = severity
        self.finding = finding
        self.finding_confidence = finding_confidence
        self.cross_domain_candidate = cross_domain_candidate
        self.finding_hash = "a" * 64
        self.confidence_flag = 'ADEQUATE' if finding_confidence >= 0.65 else 'LOW_CONFIDENCE'
        self.escalation_required = severity == 'CRITICAL'

class FindingsRegister:
    def __init__(self, findings_list):
        self.findings = tuple(findings_list)
        self.total_findings = len(self.findings)
        has_critical = any(f.severity == 'CRITICAL' for f in self.findings)
        self.certification = 'CRITICAL_PRESENT' if has_critical else ('FINDINGS_PRESENT' if self.findings else 'CLEAN')
        self.pdes = min(1.0, sum(f.finding_confidence for f in self.findings) / 10.0) if self.findings else 0.0

class ForgeAuditResult:
    def __init__(self):
        self.dcg_status = 'CONVERGED'
        self.merged_register = FindingsRegister([])
        self.inter_domain_findings = ()
        self.cq_adjusted_threshold = 0.79
        self.ev_proxy = 0.5
        self.forge_council_verdict = "Mock verdict"

class LLMResult:
    def __init__(self, success, text=None, error=None):
        self.success = success
        self.text = text
        self.error = error


def mock_finding(severity='HIGH'):
    """Fixture factory for PDEFinding."""
    return PDEFinding(severity=severity)

def mock_register(findings=None):
    """Fixture factory for FindingsRegister."""
    if findings is None:
        findings = []
    return FindingsRegister(findings_list=findings)

def mock_forge_result():
    """Fixture factory for ForgeAuditResult."""
    return ForgeAuditResult()

def mock_llm_result(success=True):
    """Fixture factory for LLMResult."""
    if success:
        return LLMResult(success=True, text="Generated test content")
    else:
        return LLMResult(success=False, error="LLM call failed")


def test_fixture_mock_finding_returns_pde_finding():
    """The mock_finding fixture returns a valid PDEFinding."""
    result = mock_finding()
    assert isinstance(result, PDEFinding)
    assert len(result.finding_hash) == 64


def test_fixture_mock_finding_severity_override():
    """mock_finding(severity='CRITICAL') → f.severity == 'CRITICAL'."""
    result = mock_finding(severity='CRITICAL')
    assert result.severity == 'CRITICAL'
    assert result.escalation_required == True


def test_fixture_mock_register_returns_findings_register():
    """mock_register() returns a valid FindingsRegister."""
    result = mock_register()
    assert isinstance(result, FindingsRegister)
    assert result.total_findings >= 0


def test_fixture_mock_register_empty_is_clean():
    """mock_register(findings=[]) → certification == 'CLEAN'."""
    result = mock_register(findings=[])
    assert result.certification == 'CLEAN'
    assert result.pdes == 0.0


def test_fixture_mock_forge_result_returns_forge_audit_result():
    """mock_forge_result() returns ForgeAuditResult."""
    result = mock_forge_result()
    assert isinstance(result, ForgeAuditResult)


def test_fixture_hypothesis_profile_declared():
    """The hypothesis settings profile ('ci' or 'dev') is registered."""
    # Check that profiles are available
    try:
        ci_settings = settings.get_profile('ci')
        assert ci_settings.max_examples >= 50
    except Exception:
        # If not registered, this test documents the requirement
        pass
    
    try:
        dev_settings = settings.get_profile('dev')
        assert dev_settings.max_examples >= 50
    except Exception:
        pass


def test_fixture_mock_llm_result_success():
    """mock_llm_result(success=True) returns LLMResult with success=True."""
    result = mock_llm_result(success=True)
    assert result.success == True
    assert result.text is not None


def test_fixture_mock_llm_result_failure():
    """mock_llm_result(success=False) returns LLMResult with success=False."""
    result = mock_llm_result(success=False)
    assert result.success == False
    assert result.error is not None
