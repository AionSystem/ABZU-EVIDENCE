"""Contract tests for the shared conftest fixtures (real types, factory style)."""
from hypothesis import settings

from aionsystem_test.forge_audit import ForgeAuditResult
from aionsystem_test.llm import LLMResult
from aionsystem_test.pde_types import FindingsRegister, PDEFinding


def test_mock_finding_returns_pde_finding(mock_finding):
    f = mock_finding()
    assert isinstance(f, PDEFinding)
    assert len(f.finding_hash) == 64


def test_mock_finding_severity_override(mock_finding):
    f = mock_finding(severity="CRITICAL")
    assert f.severity == "CRITICAL" and f.escalation_required is True


def test_mock_finding_default_not_escalated(mock_finding):
    assert mock_finding().escalation_required is False


def test_mock_register_returns_findings_register(mock_register):
    assert isinstance(mock_register(), FindingsRegister)


def test_mock_register_empty_is_clean(mock_register):
    r = mock_register(findings=[])
    assert r.certification == "CLEAN" and r.pdes == 0.0


def test_mock_register_counts_findings(mock_register, mock_finding):
    r = mock_register(findings=[mock_finding(), mock_finding("LOW")])
    assert r.total_findings == 2


def test_mock_forge_result_returns_forge_audit_result(mock_forge_result):
    assert isinstance(mock_forge_result(), ForgeAuditResult)


def test_mock_forge_result_skip_compliance_has_audit_trail(mock_forge_result):
    assert mock_forge_result(skip_compliance=True).skip_compliance_audit_trail


def test_hypothesis_profiles_registered():
    assert settings.get_profile("ci").max_examples >= 50
    assert settings.get_profile("dev").max_examples >= 50


def test_mock_llm_result_success(mock_llm_result):
    r = mock_llm_result(success=True)
    assert isinstance(r, LLMResult) and r.success is True and r.text


def test_mock_llm_result_failure(mock_llm_result):
    r = mock_llm_result(success=False)
    assert r.success is False and r.error
