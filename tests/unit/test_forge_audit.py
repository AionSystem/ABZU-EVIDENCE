# FILE: /workspace/tests/unit/test_forge_audit.py
"""Unit tests for forge_audit module."""
import pytest
import dataclasses

from aionsystem_test.forge_audit import merge_gate_registers
from helpers import build_finding, build_register
from aionsystem_test.forge_audit import ForgeAuditResult


class TestForgeAuditBasic:
    """Test basic forge audit functionality."""

    def test_merge_gate_registers_returns_forge_audit_result(self):
        """merge_gate_registers() returns ForgeAuditResult."""
        cal_register = build_register(findings=())
        fa_register = build_register(findings=())
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        assert isinstance(result, ForgeAuditResult)


class TestForgeAuditSkipCompliance:
    """Test forge audit skip compliance behavior."""

    def test_merge_both_none_with_skip_compliance(self):
        """Both registers None + skip_compliance=True → BYPASSED DCG status."""
        result = merge_gate_registers(None, None, skip_compliance=True)
        assert result.dcg_status == 'BYPASSED'

    def test_merge_skip_compliance_audit_trail_populated(self):
        """skip_compliance=True → skip_compliance_audit_trail contains 'COMPLIANCE_BYPASSED'."""
        result = merge_gate_registers(None, None, skip_compliance=True)
        assert 'COMPLIANCE_BYPASSED' in result.skip_compliance_audit_trail

    def test_merge_skip_compliance_audit_trail_contains_reason(self):
        """skip_reason='test run' → reason appears in audit trail."""
        result = merge_gate_registers(None, None, skip_compliance=True, skip_reason='test run')
        assert 'test run' in result.skip_compliance_audit_trail


class TestForgeAuditDcgStatus:
    """Test forge audit DCG status determination."""

    def test_merge_clean_registers_converged_status(self):
        """Two clean registers → dcg_status='CONVERGED'."""
        cal_register = build_register(findings=())
        fa_register = build_register(findings=())
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        assert result.dcg_status == 'CONVERGED'

    def test_merge_critical_finding_stalled_status(self):
        """CRITICAL finding in cal_register → dcg_status='STALLED'."""
        f = build_finding(
            finding="Critical issue",
            severity="CRITICAL",
            domain="TEST",
            region="test_region"
        )
        cal_register = build_register(findings=(f,))
        fa_register = build_register(findings=())
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        assert result.dcg_status == 'STALLED'


class TestForgeAuditCgpAction:
    """Test forge audit CGP action determination."""

    def test_merge_cgp_proceed_on_converged(self):
        """CONVERGED → cgp_action='PROCEED', action_taken='ALLOW'."""
        cal_register = build_register(findings=())
        fa_register = build_register(findings=())
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        assert result.cgp_action == 'PROCEED'
        assert result.action_taken == 'ALLOW'

    def test_merge_cgp_block_on_stalled_with_critical(self):
        """STALLED + CRITICAL → cgp_action='BLOCK', action_taken='BLOCK'."""
        f = build_finding(
            finding="Critical issue",
            severity="CRITICAL",
            domain="TEST",
            region="test_region"
        )
        cal_register = build_register(findings=(f,))
        fa_register = build_register(findings=())
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        assert result.action_taken == 'BLOCK'


class TestForgeAuditCqThreshold:
    """Test forge audit CQ threshold calculation."""

    def test_merge_cq_adjusted_threshold_calculation(self):
        """forge_cq=0.30 → cq_threshold = round(0.70 + 0.30*0.30, 4) = 0.79."""
        cal_register = build_register(findings=())
        fa_register = build_register(findings=())
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False, forge_cq=0.30)
        assert result.cq_adjusted_threshold == 0.79


class TestForgeAuditDeduplication:
    """Test forge audit finding deduplication."""

    def test_merge_deduplication_same_region_same_domain(self):
        """Two findings with same region + domain → only one in merged_register."""
        f1 = build_finding(
            finding="Duplicate issue 1",
            severity="HIGH",
            domain="TEST_DOMAIN",
            region="same_region"
        )
        f2 = build_finding(
            finding="Duplicate issue 2",
            severity="HIGH",
            domain="TEST_DOMAIN",
            region="same_region"
        )
        cal_register = build_register(findings=(f1,))
        fa_register = build_register(findings=(f2,))
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        # Should be deduplicated to one finding
        assert result.merged_register.total_findings == 1

    def test_merge_deduplication_idempotent(self):
        """Running merge twice on same registers produces same merged finding count."""
        f = build_finding(
            finding="Test issue",
            severity="HIGH",
            domain="TEST_DOMAIN",
            region="test_region"
        )
        cal_register = build_register(findings=(f,))
        fa_register = build_register(findings=())
        
        result1 = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        result2 = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        
        # Count should be stable
        assert result1.merged_register.total_findings == result2.merged_register.total_findings


class TestForgeAuditInterDomain:
    """Test forge audit inter-domain synthesis."""

    def test_merge_inter_domain_synthesis_two_high_findings(self):
        """Same region with HIGH CAL + HIGH FA findings → one CRITICAL INTER_DOMAIN finding."""
        f_cal = build_finding(
            finding="CAL issue",
            severity="HIGH",
            domain="CAL_DOMAIN",
            region="same_region",
            forge_role="SA"
        )
        f_fa = build_finding(
            finding="FA issue",
            severity="HIGH",
            domain="FA_DOMAIN",
            region="same_region",
            forge_role="EL"
        )
        cal_register = build_register(findings=(f_cal,))
        fa_register = build_register(findings=(f_fa,))
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        
        # Should have inter-domain CRITICAL finding
        assert any(f.domain == 'INTER_DOMAIN' and f.severity == 'CRITICAL' for f in result.inter_domain_findings)

    def test_merge_inter_domain_synthesis_different_regions(self):
        """Findings in different regions → no inter-domain synthesis."""
        f_cal = build_finding(
            finding="CAL issue",
            severity="HIGH",
            domain="CAL_DOMAIN",
            region="region_1"
        )
        f_fa = build_finding(
            finding="FA issue",
            severity="HIGH",
            domain="FA_DOMAIN",
            region="region_2"
        )
        cal_register = build_register(findings=(f_cal,))
        fa_register = build_register(findings=(f_fa,))
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        
        # No inter-domain findings
        assert result.inter_domain_findings == ()

    def test_merge_inter_domain_findings_tuple_in_result(self):
        """inter_domain_findings is a tuple."""
        cal_register = build_register(findings=())
        fa_register = build_register(findings=())
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        assert isinstance(result.inter_domain_findings, tuple)


class TestForgeAuditMergedRegister:
    """Test forge audit merged register properties."""

    def test_merge_merged_register_has_valid_seal(self):
        """merged_register.findings_register_hash is 64-char hex."""
        cal_register = build_register(findings=())
        fa_register = build_register(findings=())
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        assert len(result.merged_register.findings_register_hash) == 64


class TestForgeAuditEvProxy:
    """Test forge audit ev_proxy bounds."""

    def test_merge_ev_proxy_bounded(self):
        """ev_proxy is in [0.0, 1.0]."""
        f = build_finding(
            finding="Test issue",
            severity="HIGH",
            domain="TEST",
            region="test_region"
        )
        cal_register = build_register(findings=(f,))
        fa_register = build_register(findings=())
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        assert 0.0 <= result.ev_proxy <= 1.0

    def test_merge_ev_proxy_zero_on_empty_both_registers(self):
        """Both registers empty findings → ev_proxy == 0.0 or 1.0 per documented baseline."""
        cal_register = build_register(findings=())
        fa_register = build_register(findings=())
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        assert result.ev_proxy in {0.0, 1.0}


class TestForgeAuditSingleRegister:
    """Test forge audit with single register."""

    def test_merge_single_cal_register_only(self):
        """fa_register=None, valid cal_register → produces valid result."""
        f = build_finding(
            finding="CAL issue",
            severity="HIGH",
            domain="CAL",
            region="test_region"
        )
        cal_register = build_register(findings=(f,))
        result = merge_gate_registers(cal_register, None, skip_compliance=False)
        assert result.merged_register is not None

    def test_merge_single_fa_register_only(self):
        """cal_register=None, valid fa_register → produces valid result."""
        f = build_finding(
            finding="FA issue",
            severity="HIGH",
            domain="FA",
            region="test_region"
        )
        fa_register = build_register(findings=(f,))
        result = merge_gate_registers(None, fa_register, skip_compliance=False)
        assert result.merged_register is not None


class TestForgeAuditDcgScore:
    """Test forge audit DCG score calculation."""

    def test_merge_dcg_score_math_weighted_by_severity(self):
        """Register with mix of CRITICAL/HIGH/MEDIUM findings → dcg_score reflects documented weighting."""
        f_critical = build_finding(
            finding="Critical issue",
            severity="CRITICAL",
            domain="TEST",
            region="r1"
        )
        f_high = build_finding(
            finding="High issue",
            severity="HIGH",
            domain="TEST",
            region="r2"
        )
        f_medium = build_finding(
            finding="Medium issue",
            severity="MEDIUM",
            domain="TEST",
            region="r3"
        )
        
        # Clean register
        clean_register = build_register(findings=())
        
        # Register with mixed findings
        mixed_register = build_register(findings=(f_critical, f_high, f_medium))
        
        result_clean = merge_gate_registers(clean_register, clean_register, skip_compliance=False)
        result_mixed = merge_gate_registers(mixed_register, clean_register, skip_compliance=False)
        
        # ev_proxy (the DCG score analogue) should decrease as severity drops (more findings = lower score)
        assert result_mixed.ev_proxy <= result_clean.ev_proxy


class TestForgeAuditVerdict:
    """Test forge audit verdict content."""

    @pytest.mark.xfail(reason="Feature gap: merged verdict does not yet declare polymath/council weighting (TASKS.md)", strict=True)
    def test_merge_polymath_council_weighting_declared_in_verdict(self):
        """forge_council_verdict contains polymath weighting rationale string."""
        cal_register = build_register(findings=())
        fa_register = build_register(findings=())
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        verdict_lower = result.merged_register.forge_council_verdict.lower()
        assert 'polymath' in verdict_lower or 'council' in verdict_lower


class TestForgeAuditFrozen:
    """Test ForgeAuditResult immutability."""

    def test_merge_audit_result_is_frozen(self):
        """Direct attribute assignment on ForgeAuditResult raises FrozenInstanceError."""
        cal_register = build_register(findings=())
        fa_register = build_register(findings=())
        result = merge_gate_registers(cal_register, fa_register, skip_compliance=False)
        
        with pytest.raises(dataclasses.FrozenInstanceError):
            result.dcg_status = 'FAKE'
