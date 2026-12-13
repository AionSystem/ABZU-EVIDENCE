"""Negative-space property tests — impossible state combinations, checked on the real package."""
from hypothesis import given, assume, strategies as st

from aionsystem_test.forge_audit import merge_gate_registers
from aionsystem_test.fsve_score import build_score_tensor
from helpers import build_finding, build_register

SEV = st.sampled_from(["LOW", "MEDIUM", "HIGH", "CRITICAL"])
findings_st = st.lists(
    st.builds(build_finding, severity=SEV, region=st.text(min_size=1, max_size=15),
              forge_role=st.sampled_from(["SA", "EL"])),
    max_size=8,
)


@given(findings=findings_st)
def test_prop_critical_finding_never_certified_clean(findings):
    """A CRITICAL finding present → certification is CRITICAL_PRESENT, never CLEAN/CONDITIONAL."""
    assume(any(f.severity == "CRITICAL" for f in findings))
    assert build_register(findings).certification == "CRITICAL_PRESENT"


@given(cal=findings_st, fa=findings_st)
def test_prop_converged_never_coexists_with_block(cal, fa):
    """dcg_status == 'CONVERGED' → action_taken != 'BLOCK'."""
    r = merge_gate_registers(build_register(cal), build_register(fa), skip_compliance=False)
    if r.dcg_status == "CONVERGED":
        assert r.action_taken != "BLOCK"


@given(findings=findings_st)
def test_prop_clean_cert_iff_no_findings(findings):
    """certification == 'CLEAN' ⇒ no findings and pdes == 0.0; any finding ⇒ not CLEAN."""
    r = build_register(findings)
    if r.certification == "CLEAN":
        assert r.total_findings == 0 and r.pdes == 0.0
    if findings:
        assert r.certification != "CLEAN"


@given(skip_reason=st.text(max_size=50), cal=findings_st, fa=findings_st)
def test_prop_bypass_never_smuggles_findings(skip_reason, cal, fa):
    """skip_compliance=True → BYPASSED with an empty merged register and an audit trail."""
    r = merge_gate_registers(build_register(cal), build_register(fa),
                             skip_compliance=True, skip_reason=skip_reason)
    assert r.dcg_status == "BYPASSED"
    assert r.merged_register.total_findings == 0
    assert r.skip_compliance_audit_trail


@given(ev=st.floats(min_value=0.0, max_value=0.39))
def test_prop_low_ev_is_suspended_only(ev):
    """ev < 0.40 → SUSPENDED exclusively (first-run tensor, no volatility cap)."""
    t = build_score_tensor(ev, ev, 0, 1, None)
    assert t.ev < 0.40 and t.validity_status == "SUSPENDED"


@given(a=findings_st, b=findings_st)
def test_prop_distinct_finding_sets_distinct_hash(a, b):
    """Registers over different finding sets never share a findings_register_hash."""
    assume({f.finding_id for f in a} != {f.finding_id for f in b})
    assert build_register(a).findings_register_hash != build_register(b).findings_register_hash
