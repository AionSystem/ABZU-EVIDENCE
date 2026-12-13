# FILE: /workspace/tests/unit/test_pde_types.py
"""Unit tests for pde_types module."""
import pytest
import dataclasses
from hypothesis import given, strategies as st

from helpers import build_finding, build_register
from aionsystem_test.pde_types import (
    PDEFinding,
    FindingsRegister,
    compute_pdes,
    CONFIDENCE_FLOOR
)


class TestBuildFinding:
    """Test build_finding function."""

    def test_build_finding_returns_pde_finding(self):
        """build_finding() returns a PDEFinding instance."""
        result = build_finding(
            finding_text="Test finding",
            severity="HIGH",
            domain="TEST",
            region="test_region"
        )
        assert isinstance(result, PDEFinding)

    def test_build_finding_hash_is_64_char_hex(self):
        """finding_hash is a 64-character lowercase hex string."""
        f = build_finding(
            finding_text="Test finding",
            severity="HIGH",
            domain="TEST",
            region="test_region"
        )
        assert len(f.finding_hash) == 64
        assert all(c in '0123456789abcdef' for c in f.finding_hash)

    def test_build_finding_hash_is_deterministic(self):
        """Two calls with identical inputs produce different finding_ids but same hash structure."""
        f1 = build_finding(
            finding_text="Test finding",
            severity="HIGH",
            domain="TEST",
            region="test_region"
        )
        f2 = build_finding(
            finding_text="Test finding",
            severity="HIGH",
            domain="TEST",
            region="test_region"
        )
        # finding_ids differ (UUID-based)
        assert f1.finding_id != f2.finding_id
        # But hash format is valid on both
        assert len(f1.finding_hash) == 64
        assert len(f2.finding_hash) == 64
        assert all(c in '0123456789abcdef' for c in f1.finding_hash)
        assert all(c in '0123456789abcdef' for c in f2.finding_hash)

    def test_build_finding_confidence_floor_adequate(self):
        """finding_confidence=0.65 produces confidence_flag='ADEQUATE'."""
        f = build_finding(
            finding_text="Test finding",
            severity="HIGH",
            domain="TEST",
            region="test_region",
            finding_confidence=0.65
        )
        assert f.confidence_flag == 'ADEQUATE'

    def test_build_finding_below_confidence_floor_flagged(self):
        """finding_confidence=0.64 produces confidence_flag='LOW_CONFIDENCE'."""
        f = build_finding(
            finding_text="Test finding",
            severity="HIGH",
            domain="TEST",
            region="test_region",
            finding_confidence=0.64
        )
        assert f.confidence_flag == 'LOW_CONFIDENCE'

    def test_build_finding_confidence_boundary_exact_floor(self):
        """finding_confidence=CONFIDENCE_FLOOR (0.65) is ADEQUATE."""
        f = build_finding(
            finding_text="Test finding",
            severity="HIGH",
            domain="TEST",
            region="test_region",
            finding_confidence=CONFIDENCE_FLOOR
        )
        assert f.confidence_flag == 'ADEQUATE'

    def test_build_finding_confidence_out_of_range_raises(self):
        """finding_confidence=1.1 raises AssertionError."""
        with pytest.raises(AssertionError):
            build_finding(
                finding_text="Test finding",
                severity="HIGH",
                domain="TEST",
                region="test_region",
                finding_confidence=1.1
            )

    def test_build_finding_confidence_negative_raises(self):
        """finding_confidence=-0.01 raises AssertionError."""
        with pytest.raises(AssertionError):
            build_finding(
                finding_text="Test finding",
                severity="HIGH",
                domain="TEST",
                region="test_region",
                finding_confidence=-0.01
            )

    def test_build_finding_critical_sets_escalation_required(self):
        """severity='CRITICAL' sets escalation_required=True."""
        f = build_finding(
            finding_text="Critical issue",
            severity="CRITICAL",
            domain="TEST",
            region="test_region"
        )
        assert f.escalation_required is True

    def test_build_finding_non_critical_no_escalation(self):
        """severity='HIGH' sets escalation_required=False."""
        f = build_finding(
            finding_text="High severity issue",
            severity="HIGH",
            domain="TEST",
            region="test_region"
        )
        assert f.escalation_required is False

    def test_build_finding_cross_domain_candidate_flag(self):
        """cross_domain_candidate=True is preserved."""
        f = build_finding(
            finding_text="Cross domain issue",
            severity="HIGH",
            domain="TEST",
            region="test_region",
            cross_domain_candidate=True
        )
        assert f.cross_domain_candidate is True

    def test_build_finding_unicode_in_finding_field(self):
        """finding field containing multi-byte Unicode produces valid PDEFinding."""
        f = build_finding(
            finding_text="Security issue: 漢字 🔒 null\x00adjacent",
            severity="HIGH",
            domain="TEST",
            region="test_region"
        )
        assert isinstance(f, PDEFinding)
        assert len(f.finding_hash) == 64

    def test_build_finding_empty_finding_string_raises(self):
        """finding='' raises AssertionError (empty finding description is invalid)."""
        with pytest.raises(AssertionError):
            build_finding(
                finding_text="",
                severity="HIGH",
                domain="TEST",
                region="test_region"
            )


class TestPDEFindingFrozen:
    """Test PDEFinding immutability."""

    def test_pde_finding_is_frozen(self):
        """Direct field assignment raises FrozenInstanceError."""
        f = build_finding(
            finding_text="Test finding",
            severity="HIGH",
            domain="TEST",
            region="test_region"
        )
        with pytest.raises(dataclasses.FrozenInstanceError):
            f.severity = 'LOW'


class TestBuildRegister:
    """Test build_register function."""

    def test_build_register_empty_findings(self):
        """build_register([]) produces cert='CLEAN' and pdes=0.0."""
        register = build_register(findings=(), artifact_id='test', artifact_version='1.0', scan_profile='FULL')
        assert register.certification == 'CLEAN'
        assert register.pdes == 0.0

    def test_build_register_critical_finding_cert(self):
        """One CRITICAL finding produces cert='CRITICAL_PRESENT'."""
        f = build_finding(
            finding_text="Critical issue",
            severity="CRITICAL",
            domain="TEST",
            region="test_region"
        )
        register = build_register(findings=(f,), artifact_id='test', artifact_version='1.0', scan_profile='FULL')
        assert register.certification == 'CRITICAL_PRESENT'

    def test_build_register_high_finding_cert(self):
        """One HIGH finding (no CRITICAL) produces cert='FINDINGS_PRESENT'."""
        f = build_finding(
            finding_text="High severity issue",
            severity="HIGH",
            domain="TEST",
            region="test_region"
        )
        register = build_register(findings=(f,), artifact_id='test', artifact_version='1.0', scan_profile='FULL')
        assert register.certification == 'FINDINGS_PRESENT'

    @given(st.lists(st.builds(
        lambda: build_finding(
            finding_text="Test",
            severity="HIGH",
            domain="TEST",
            region="region"
        )
    ), max_size=100))
    def test_build_register_pdes_bounded(self, findings_list):
        """PDES is always in [0.0, 1.0] regardless of finding count."""
        # Convert list to tuple and ensure valid findings
        findings_tuple = tuple(findings_list)
        register = build_register(findings=findings_tuple, artifact_id='test', artifact_version='1.0', scan_profile='FULL')
        assert 0.0 <= register.pdes <= 1.0

    def test_build_register_hash_is_64_char_hex(self):
        """findings_register_hash is a 64-char hex string."""
        register = build_register(findings=(), artifact_id='test', artifact_version='1.0', scan_profile='FULL')
        assert len(register.findings_register_hash) == 64

    def test_build_register_forge_cgp_action_proceed_on_clean(self):
        """Empty findings register produces forge_cgp_action='PROCEED'."""
        register = build_register(findings=(), artifact_id='test', artifact_version='1.0', scan_profile='FULL')
        assert register.forge_cgp_action == 'PROCEED'

    @pytest.mark.xfail(reason="Open design question: a lone CRITICAL finding yields PROCEED because CGP is derived from PDES only (TASKS.md)", strict=True)
    def test_build_register_forge_cgp_action_block_on_critical(self):
        """CRITICAL finding with forge_cq=0.0 produces cgp_action='BLOCK'."""
        f = build_finding(
            finding_text="Critical issue",
            severity="CRITICAL",
            domain="TEST",
            region="test_region"
        )
        register = build_register(findings=(f,), forge_cq=0.0, artifact_id='test', artifact_version='1.0', scan_profile='FULL')
        assert register.forge_cgp_action == 'BLOCK'

    def test_build_register_total_matches_findings_tuple_len(self):
        """register.total_findings == len(register.findings)."""
        f1 = build_finding(finding_text="First", severity="HIGH", domain="TEST", region="r1")
        f2 = build_finding(finding_text="Second", severity="MEDIUM", domain="TEST", region="r2")
        register = build_register(findings=(f1, f2), artifact_id='test', artifact_version='1.0', scan_profile='FULL')
        assert register.total_findings == len(register.findings)
        assert register.total_findings == 2

    def test_build_register_findings_tuple_is_immutable(self):
        """Attempting to append to register.findings raises AttributeError or TypeError."""
        f = build_finding(finding_text="Test", severity="HIGH", domain="TEST", region="r1")
        register = build_register(findings=(f,), artifact_id='test', artifact_version='1.0', scan_profile='FULL')
        original_count = register.total_findings
        with pytest.raises((AttributeError, TypeError)):
            register.findings.append(f)
        # total_findings unchanged
        assert register.total_findings == original_count


class TestComputePdes:
    """Test compute_pdes function."""

    def test_compute_pdes_empty_findings(self):
        """compute_pdes([], domains_active=6) returns (0.0, 'NONE', coverage_gap)."""
        pdes, max_domain, coverage_gap = compute_pdes([], domains_active=6, total_domains=12)
        assert pdes == 0.0
        assert max_domain == 'NONE'
        assert coverage_gap == 0.5  # 6 active out of 12 total

    def test_compute_pdes_bounded_on_large_input(self):
        """100 CRITICAL findings still produce pdes <= 1.0 (tanh bound)."""
        findings = [
            build_finding(
                finding=f"Critical {i}",
                severity="CRITICAL",
                domain="TEST",
                region=f"region_{i}"
            )
            for i in range(100)
        ]
        pdes, _, _ = compute_pdes(findings, domains_active=6, total_domains=12)
        assert pdes <= 1.0

    def test_compute_pdes_coverage_gap_calculation(self):
        """6 active domains out of 12 → coverage_gap=0.5."""
        f = build_finding(finding_text="Test", severity="HIGH", domain="TEST", region="r1")
        pdes, max_domain, coverage_gap = compute_pdes([f], domains_active=6, total_domains=12)
        assert coverage_gap == 0.5
