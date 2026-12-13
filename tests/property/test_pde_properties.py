"""Property tests for pde_types — real module."""
from hypothesis import given, assume, strategies as st

from aionsystem_test.pde_types import CONFIDENCE_FLOOR, _compute_finding_hash, compute_pdes
from helpers import build_finding, build_register

SEV = st.sampled_from(["LOW", "MEDIUM", "HIGH", "CRITICAL"])
CONF = st.floats(min_value=0.0, max_value=1.0)
findings_st = st.lists(st.builds(build_finding, severity=SEV, finding_confidence=CONF), max_size=30)
text_st = st.text(min_size=1, max_size=50).filter(lambda s: s.strip())


@given(fid=text_st, sev=SEV, finding=text_st, region=text_st, evidence=text_st)
def test_prop_finding_hash_deterministic(fid, sev, finding, region, evidence):
    """Same canonical fields → same hash (the hash function itself is pure)."""
    a = _compute_finding_hash(fid, 1, "FLAWS", "V1", region, sev, finding, evidence)
    b = _compute_finding_hash(fid, 1, "FLAWS", "V1", region, sev, finding, evidence)
    assert a == b and len(a) == 64


@given(finding=text_st, other=text_st)
def test_prop_finding_hash_sensitive_to_content(finding, other):
    assume(finding != other)
    a = _compute_finding_hash("id", 1, "FLAWS", "V1", "r", "HIGH", finding, "e")
    b = _compute_finding_hash("id", 1, "FLAWS", "V1", "r", "HIGH", other, "e")
    assert a != b


@given(f1=st.builds(build_finding), f2=st.builds(build_finding))
def test_prop_each_built_finding_has_unique_id_and_hash(f1, f2):
    assert f1.finding_id != f2.finding_id and f1.finding_hash != f2.finding_hash


@given(findings=findings_st, active=st.integers(min_value=1, max_value=12))
def test_prop_pdes_always_bounded(findings, active):
    pdes, _, gap = compute_pdes(findings, active)
    assert 0.0 <= pdes <= 1.0 and 0.0 <= gap <= 1.0


@given(findings=findings_st)
def test_prop_pdes_monotone_in_findings(findings):
    """Adding a finding never lowers PDES."""
    base, _, _ = compute_pdes(findings, 6)
    more, _, _ = compute_pdes(findings + [build_finding(severity="HIGH", finding_confidence=0.9)], 6)
    assert more >= base


@given(findings=findings_st)
def test_prop_build_register_total_matches_len(findings):
    r = build_register(findings)
    assert r.total_findings == len(r.findings) == len(findings)


def test_prop_empty_register_always_clean():
    r = build_register([])
    assert r.certification == "CLEAN" and r.pdes == 0.0


@given(text=text_st, conf=CONF)
def test_prop_critical_finding_always_escalates(text, conf):
    assert build_finding(severity="CRITICAL", finding=text, finding_confidence=conf).escalation_required is True


@given(sev=st.sampled_from(["LOW", "MEDIUM", "HIGH"]), conf=CONF)
def test_prop_non_critical_never_escalates(sev, conf):
    assert build_finding(severity=sev, finding_confidence=conf).escalation_required is False


@given(conf=CONF)
def test_prop_confidence_flag_consistent_with_score(conf):
    f = build_finding(finding_confidence=conf)
    assert f.confidence_flag == ("ADEQUATE" if conf >= CONFIDENCE_FLOOR else "LOW_CONFIDENCE")
