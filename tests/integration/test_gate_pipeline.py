"""Integration: real CAL gate + real FA gate + real FORGE merge."""
from aionsystem_test.cal_gate import run_cal_gate
from aionsystem_test.fa_gate import run_fa_gate
from aionsystem_test.forge_audit import merge_gate_registers
from helpers import build_finding, build_register

CLEAN = '''
def func():
    """
    speech_act: ASSERTIVE
    computability_class: FINITE
    abstraction_bargain: Returns an int.
    """
    try:
        x = 1
    except ValueError:
        raise
    return x
'''

BAD = '''
def func():
    try:
        x = 1
    except:
        pass
    return x
'''


def pipeline(code, **kw):
    cal, fa = run_cal_gate(code), run_fa_gate(code)
    return cal, fa, merge_gate_registers(cal, fa, **kw)


def test_clean_code_converges_and_is_allowed():
    cal, fa, forge = pipeline(CLEAN)
    assert cal.total_findings == 0 and fa.total_findings == 0
    assert forge.dcg_status == "CONVERGED" and forge.action_taken == "ALLOW"


def test_bare_except_stalls_and_blocks():
    cal, _, forge = pipeline(BAD)
    assert any(f.severity == "CRITICAL" for f in cal.findings)
    assert forge.dcg_status == "STALLED" and forge.action_taken == "BLOCK"
    assert forge.merged_register.certification == "CRITICAL_PRESENT"


def test_inter_domain_finding_elevated_when_gates_share_a_region():
    """A CAL finding and an FA finding on the same line bucket → CRITICAL INTER_DOMAIN finding."""
    cal = build_register([build_finding(severity="HIGH", region="line 3", forge_role="SA")])
    fa = build_register([build_finding(severity="HIGH", region="function 'g' line 3", forge_role="EL")])
    forge = merge_gate_registers(cal, fa)
    assert any(f.domain == "INTER_DOMAIN" and f.severity == "CRITICAL" for f in forge.inter_domain_findings)
    assert forge.merged_register.certification == "CRITICAL_PRESENT"


def test_dedup_reduces_finding_count():
    """Findings sharing (region bucket, domain, severity) across gates collapse to one."""
    cal = build_register([build_finding(severity="HIGH", region="line 7", forge_role="SA")])
    fa = build_register([build_finding(severity="HIGH", region="function 'f' line 7", forge_role="EL")])
    forge = merge_gate_registers(cal, fa)
    raw = cal.total_findings + fa.total_findings
    non_inter = [f for f in forge.merged_register.findings if f.domain != "INTER_DOMAIN"]
    assert len(non_inter) < raw


def test_real_gates_merge_never_inflates_findings():
    cal, fa, forge = pipeline("def func():\n    return 1\n")
    non_inter = [f for f in forge.merged_register.findings if f.domain != "INTER_DOMAIN"]
    assert len(non_inter) <= cal.total_findings + fa.total_findings


def test_cal_only_no_crash():
    forge = merge_gate_registers(run_cal_gate("x = 1"), None)
    assert forge.dcg_status == "CONVERGED"


def test_fa_only_no_crash():
    forge = merge_gate_registers(None, run_fa_gate("def func(): pass"))
    assert forge.merged_register.total_findings >= 1


def test_skip_compliance_bypasses_even_bad_code():
    _, _, forge = pipeline(BAD, skip_compliance=True, skip_reason="test")
    assert forge.dcg_status == "BYPASSED" and forge.merged_register.total_findings == 0
    assert "test" in forge.skip_compliance_audit_trail


def test_syntax_error_source_does_not_crash_pipeline():
    _, _, forge = pipeline("def broken(:\n")
    assert forge.dcg_status in {"CONVERGED", "CONVERGING", "STALLED"}
