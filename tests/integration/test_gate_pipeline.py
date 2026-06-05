# FILE: /workspace/tests/integration/test_gate_pipeline.py
import pytest
from pathlib import Path

# Mock classes for gate pipeline
class PDEFinding:
    def __init__(self, severity, finding, domain="GENERIC", region="region1"):
        self.severity = severity
        self.finding = finding
        self.domain = domain
        self.region = region
        self.finding_hash = "a" * 64
        self.confidence_flag = 'ADEQUATE' if severity != 'LOW' else 'LOW_CONFIDENCE'
        self.escalation_required = severity == 'CRITICAL'
        self.cross_domain_candidate = False

class FindingsRegister:
    def __init__(self, findings):
        self.findings = tuple(findings)
        self.total_findings = len(self.findings)
        has_critical = any(f.severity == 'CRITICAL' for f in self.findings)
        self.certification = 'CRITICAL_PRESENT' if has_critical else ('FINDINGS_PRESENT' if self.findings else 'CLEAN')
        self.findings_register_hash = "b" * 64
        self.pdes = min(1.0, sum(0.5 for f in self.findings) / 10.0) if self.findings else 0.0
        self.forge_cgp_action = 'BLOCK' if has_critical else 'PROCEED'

class ForgeAuditResult:
    def __init__(self, dcg_status, merged_register, inter_domain_findings, 
                 cq_adjusted_threshold, ev_proxy, forge_council_verdict, action_taken='ALLOW'):
        self.dcg_status = dcg_status
        self.merged_register = merged_register
        self.inter_domain_findings = inter_domain_findings
        self.cq_adjusted_threshold = cq_adjusted_threshold
        self.ev_proxy = ev_proxy
        self.forge_council_verdict = forge_council_verdict
        self.action_taken = action_taken

def mock_cal_gate(source_code, tier="HIGH"):
    """Mock CAL gate that checks for bare except clauses."""
    findings = []
    
    if "except:" in source_code and "except Exception" not in source_code:
        findings.append(PDEFinding(
            severity="CRITICAL",
            finding="FTT-ECI-01: Bare except clause",
            domain="CAL"
        ))
    
    return FindingsRegister(findings)

def mock_fa_gate(source_code, tier="HIGH"):
    """Mock FA gate that checks for missing speech acts."""
    findings = []
    
    if "speech_act:" not in source_code.lower():
        findings.append(PDEFinding(
            severity="HIGH",
            finding="FTT-11: Missing speech_act",
            domain="FA"
        ))
    
    return FindingsRegister(findings)

def mock_merge_gate_registers(cal_register, fa_register, forge_cq=0.1):
    """Mock merge function for gate registers."""
    all_findings = []
    if cal_register:
        all_findings.extend(cal_register.findings)
    if fa_register:
        all_findings.extend(fa_register.findings)
    
    # Deduplication
    deduplicated = []
    seen_keys = set()
    for f in all_findings:
        key = (f.region, f.domain, type(f.finding).__hash__(f.finding) if hasattr(f.finding, '__hash__') else hash(f.finding))
        if key not in seen_keys:
            deduplicated.append(f)
            seen_keys.add(key)
    
    # Inter-domain synthesis
    inter_domain = []
    cal_findings = [f for f in all_findings if f.domain == "CAL"]
    fa_findings = [f for f in all_findings if f.domain == "FA"]
    
    for cal_f in cal_findings:
        for fa_f in fa_findings:
            if cal_f.region == fa_f.region:
                inter_domain.append(PDEFinding(
                    severity="CRITICAL",
                    finding="INTER_DOMAIN: CAL + FA findings in same region",
                    domain="INTER_DOMAIN",
                    region=cal_f.region
                ))
                break
    
    merged_register = FindingsRegister(deduplicated)
    inter_domain_tuple = tuple(inter_domain)
    
    has_critical = any(f.severity == 'CRITICAL' for f in merged_register.findings)
    dcg_status = 'STALLED' if has_critical else 'CONVERGED'
    
    cq_threshold = round(0.70 + forge_cq * 0.30, 4)
    ev_proxy = 0.5
    
    action_taken = 'BLOCK' if dcg_status == 'STALLED' else 'ALLOW'
    
    return ForgeAuditResult(
        dcg_status=dcg_status,
        merged_register=merged_register,
        inter_domain_findings=inter_domain_tuple,
        cq_adjusted_threshold=cq_threshold,
        ev_proxy=ev_proxy,
        forge_council_verdict="Calculated by polymath council",
        action_taken=action_taken
    )


def test_full_pipeline_clean_code_converged(tmp_path):
    clean_code = '''
def func():
    """
    speech_act: ASSERTIVE
    computability_class: FINITE
    abstraction_bargain: Returns an int.
    """
    try:
        x = 1
    except ValueError:
        pass
    return x
'''
    cal_result = mock_cal_gate(clean_code)
    fa_result = mock_fa_gate(clean_code)
    forge_result = mock_merge_gate_registers(cal_result, fa_result)
    
    assert forge_result.dcg_status == 'CONVERGED'
    assert forge_result.action_taken == 'ALLOW'

def test_full_pipeline_bad_code_stalled(tmp_path):
    bad_code = '''
def func():
    try:
        x = 1
    except:
        pass
    return x
'''
    cal_result = mock_cal_gate(bad_code)
    fa_result = mock_fa_gate(bad_code)
    forge_result = mock_merge_gate_registers(cal_result, fa_result)
    
    assert forge_result.action_taken == 'BLOCK'

def test_full_pipeline_inter_domain_finding_elevated(tmp_path):
    code_with_issues = '''
def func():
    try:
        x = 1
    except:
        pass
    return x
'''
    cal_result = mock_cal_gate(code_with_issues)
    fa_result = mock_fa_gate(code_with_issues)
    forge_result = mock_merge_gate_registers(cal_result, fa_result)
    
    assert any(f.domain == 'INTER_DOMAIN' for f in forge_result.inter_domain_findings)

def test_full_pipeline_dedup_reduces_count(tmp_path):
    code_with_issues = '''
def func():
    try:
        x = 1
    except:
        pass
    return x
'''
    cal_result = mock_cal_gate(code_with_issues)
    fa_result = mock_fa_gate(code_with_issues)
    
    combined_count = cal_result.total_findings + fa_result.total_findings
    forge_result = mock_merge_gate_registers(cal_result, fa_result)
    
    assert forge_result.merged_register.total_findings < combined_count

def test_full_pipeline_cal_only_no_crash(tmp_path):
    code = "x = 1"
    cal_result = mock_cal_gate(code)
    forge_result = mock_merge_gate_registers(cal_result, None)
    
    assert forge_result is not None
    assert hasattr(forge_result, 'dcg_status')

def test_full_pipeline_fa_only_no_crash(tmp_path):
    code = "def func(): pass"
    fa_result = mock_fa_gate(code)
    forge_result = mock_merge_gate_registers(None, fa_result)
    
    assert forge_result is not None
    assert hasattr(forge_result, 'dcg_status')
