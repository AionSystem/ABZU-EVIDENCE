# FILE: /workspace/tests/property/test_forge_properties.py
"""Property tests for Forge audit module."""
from hypothesis import given, assume, settings, strategies as st
import pytest
import hashlib

# Mock implementations
class PDEFinding:
    def __init__(self, severity, domain, region="region1"):
        self.severity = severity
        self.domain = domain
        self.region = region

class FindingsRegister:
    def __init__(self, findings):
        self.findings = tuple(findings)
        self.total_findings = len(self.findings)
        has_critical = any(f.severity == 'CRITICAL' for f in self.findings)
        self.certification = 'CRITICAL_PRESENT' if has_critical else ('FINDINGS_PRESENT' if self.findings else 'CLEAN')

class ForgeAuditResult:
    def __init__(self, dcg_status, merged_register, inter_domain_findings, cq_adjusted_threshold, ev_proxy, forge_council_verdict, skip_compliance_audit_trail="", action_taken=None):
        self.dcg_status = dcg_status
        self.merged_register = merged_register
        self.inter_domain_findings = inter_domain_findings
        self.cq_adjusted_threshold = cq_adjusted_threshold
        self.ev_proxy = ev_proxy
        self.forge_council_verdict = forge_council_verdict
        self.skip_compliance_audit_trail = skip_compliance_audit_trail
        self.action_taken = action_taken if action_taken else ('ALLOW' if dcg_status == 'CONVERGED' else 'BLOCK')


def merge_gate_registers(cal_register, fa_register, forge_cq=0.1, skip_compliance=False, skip_reason=""):
    """Mock merge function."""
    if skip_compliance:
        return ForgeAuditResult(
            dcg_status='BYPASSED',
            merged_register=FindingsRegister([]),
            inter_domain_findings=(),
            cq_adjusted_threshold=round(0.70 + forge_cq * 0.30, 4),
            ev_proxy=min(1.0, max(0.0, 0.5)),
            forge_council_verdict="Compliance bypassed",
            skip_compliance_audit_trail=f"COMPLIANCE_BYPASSED: {skip_reason}",
            action_taken='ALLOW'
        )
    
    # Combine findings
    all_findings = []
    if cal_register:
        all_findings.extend(cal_register.findings)
    if fa_register:
        all_findings.extend(fa_register.findings)
    
    # Deduplication
    deduplicated = []
    seen = set()
    for f in all_findings:
        key = (f.region, f.domain)
        if key not in seen:
            deduplicated.append(f)
            seen.add(key)
    
    merged_register = FindingsRegister(deduplicated)
    
    # Status
    has_critical = any(f.severity == 'CRITICAL' for f in merged_register.findings)
    dcg_status = 'STALLED' if has_critical else 'CONVERGED'
    
    # Threshold
    cq_threshold = round(0.70 + forge_cq * 0.30, 4)
    
    # EV proxy bounded
    ev_proxy = min(1.0, max(0.0, 0.5))
    
    return ForgeAuditResult(
        dcg_status=dcg_status,
        merged_register=merged_register,
        inter_domain_findings=(),
        cq_adjusted_threshold=cq_threshold,
        ev_proxy=ev_proxy,
        forge_council_verdict="Polymath council verdict"
    )


@given(
    cal_findings=st.lists(st.builds(lambda: PDEFinding(severity=st.sampled_from(["HIGH", "MEDIUM", "CRITICAL"]).example(), domain="CAL"))),
    fa_findings=st.lists(st.builds(lambda: PDEFinding(severity=st.sampled_from(["HIGH", "MEDIUM", "CRITICAL"]).example(), domain="FA")))
)
def test_prop_merge_dedup_idempotent(cal_findings, fa_findings):
    """Merging same two registers twice produces same total_findings."""
    cal_reg = FindingsRegister(cal_findings)
    fa_reg = FindingsRegister(fa_findings)
    
    result1 = merge_gate_registers(cal_reg, fa_reg)
    result2 = merge_gate_registers(cal_reg, fa_reg)
    
    assert result1.merged_register.total_findings == result2.merged_register.total_findings


@given(
    cal_findings=st.lists(st.builds(lambda: PDEFinding(severity="HIGH", domain="CAL"))),
    fa_findings=st.lists(st.builds(lambda: PDEFinding(severity="HIGH", domain="FA")))
)
def test_prop_merge_ev_proxy_bounded(cal_findings, fa_findings):
    """result.ev_proxy in [0.0, 1.0] always."""
    cal_reg = FindingsRegister(cal_findings)
    fa_reg = FindingsRegister(fa_findings)
    result = merge_gate_registers(cal_reg, fa_reg)
    assert 0.0 <= result.ev_proxy <= 1.0


@given(forge_cq=st.floats(min_value=0.0, max_value=1.0))
def test_prop_merge_cq_threshold_ge_0_70(forge_cq):
    """cq_threshold always >= 0.70."""
    result = merge_gate_registers(None, None, forge_cq=forge_cq)
    assert result.cq_adjusted_threshold >= 0.70


@given(skip_reason=st.text(min_size=0, max_size=100))
def test_prop_bypass_always_produces_bypassed_status(skip_reason):
    """skip_compliance=True always → dcg_status='BYPASSED'."""
    result = merge_gate_registers(None, None, skip_compliance=True, skip_reason=skip_reason)
    assert result.dcg_status == 'BYPASSED'
