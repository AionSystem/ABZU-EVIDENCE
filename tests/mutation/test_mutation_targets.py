"""Mutation-killing tests: pin the exact constants / boundaries / formulas of the real code.

Each assertion is chosen so that a plausible mutant (off-by-one threshold, changed constant,
swapped operator) makes it fail. They run as ordinary tests; `mutmut` uses them as its oracle.
"""
import math

import pytest

from abzu_evidence.config import Config
from abzu_evidence.forge_audit import merge_gate_registers
from abzu_evidence.fsve_score import build_score_tensor
from abzu_evidence.pde_types import CONFIDENCE_FLOOR, compute_pdes
from helpers import build_finding, build_register


# ── PDE confidence floor (0.65) ─────────────────────────────────────────────
def test_confidence_floor_constant():
    assert CONFIDENCE_FLOOR == 0.65


@pytest.mark.parametrize("conf,flag", [(0.64, "LOW_CONFIDENCE"), (0.65, "ADEQUATE"), (0.66, "ADEQUATE"),
                                       (0.0, "LOW_CONFIDENCE"), (1.0, "ADEQUATE")])
def test_confidence_flag_boundary(conf, flag):
    assert build_finding(finding_confidence=conf).confidence_flag == flag


@pytest.mark.parametrize("bad", [-0.0001, 1.0001])
def test_confidence_range_is_inclusive_0_1(bad):
    with pytest.raises(ValueError):
        build_finding(finding_confidence=bad)
    build_finding(finding_confidence=0.0)
    build_finding(finding_confidence=1.0)


# ── PDES formula: tanh(sum(weight*conf) / domains) ──────────────────────────
@pytest.mark.parametrize("sev,w", [("CRITICAL", 1.0), ("HIGH", 0.6), ("MEDIUM", 0.3), ("LOW", 0.1)])
def test_pdes_severity_weights_exact(sev, w):
    f = build_finding(severity=sev, finding_confidence=0.5)
    pdes, _, _ = compute_pdes([f], 6)
    assert pdes == round(math.tanh(w * 0.5 / 6), 4)


def test_pdes_empty_is_zero_and_domain_none():
    assert compute_pdes([], 6) == (0.0, "NONE", round((12 - 6) / 12, 4))


def test_pdes_divisor_is_active_domains():
    f = build_finding(severity="CRITICAL", finding_confidence=1.0)
    assert compute_pdes([f], 3)[0] == round(math.tanh(1 / 3), 4)
    assert compute_pdes([f], 12)[0] == round(math.tanh(1 / 12), 4)


def test_pdes_max_domain_is_most_pressured():
    a = build_finding(domain="FLAWS", severity="LOW", finding_confidence=0.5)
    b = build_finding(domain="GAPS", severity="CRITICAL", finding_confidence=0.5)
    assert compute_pdes([a, b], 6)[1] == "GAPS"


def test_coverage_gap_formula():
    assert compute_pdes([], 3)[2] == 0.75 and compute_pdes([], 12)[2] == 0.0


# ── Register certification ladder ───────────────────────────────────────────
@pytest.mark.parametrize("sev,cert", [("CRITICAL", "CRITICAL_PRESENT"), ("HIGH", "FINDINGS_PRESENT"),
                                      ("MEDIUM", "CONDITIONAL"), ("LOW", "FINDINGS_PRESENT")])
def test_certification_by_worst_severity(sev, cert):
    assert build_register([build_finding(severity=sev)]).certification == cert


def test_certification_uses_worst_not_first_or_last():
    fs = [build_finding(severity="LOW"), build_finding(severity="CRITICAL"), build_finding(severity="LOW")]
    assert build_register(fs).certification == "CRITICAL_PRESENT"


def test_register_profile_active_domains_3_6_12():
    f = build_finding(severity="CRITICAL", finding_confidence=1.0)
    gaps = {p: build_register([f], scan_profile=p).coverage_gap for p in ("QUICK", "FULL", "DEEP")}
    assert gaps == {"QUICK": 0.75, "FULL": 0.5, "DEEP": 0.0}


# ── Cq-adjusted threshold: 0.70 + 0.30 * cq ─────────────────────────────────
@pytest.mark.parametrize("cq,expected", [(0.0, 0.70), (0.5, 0.85), (1.0, 1.0), (0.1, 0.73)])
def test_cq_threshold_formula(cq, expected):
    r = merge_gate_registers(build_register(), build_register(), forge_cq=cq)
    assert r.cq_adjusted_threshold == expected


def test_cgp_action_ladder_thresholds():
    """ev_proxy bands: >=thr PROCEED, >=0.50 WARN, >=0.30 HUMAN_REVIEW, else BLOCK."""
    def action(pdes_target_findings):
        return build_register(pdes_target_findings).forge_cgp_action
    assert action([]) == "PROCEED"
    heavy = [build_finding(severity="CRITICAL", finding_confidence=1.0, domain=f"D{i}") for i in range(40)]
    assert action(heavy) == "BLOCK"


# ── FSVE tensor ─────────────────────────────────────────────────────────────
def t(cov, pr, **kw):
    return build_score_tensor(cov, pr, kw.get("frag", 0), kw.get("total", 4), kw.get("prev"), **({"volatility_cap": kw["cap"]} if "cap" in kw else {}))


def test_ev_is_equal_weight_average():
    assert t(0.8, 0.6).ev == 0.7 and t(0.0, 1.0).ev == 0.5 and t(1.0, 1.0).ev == 1.0


@pytest.mark.parametrize("ev,status", [(0.70, "VALID"), (0.6999, "DEGRADED"), (0.40, "DEGRADED"),
                                       (0.3999, "SUSPENDED"), (0.0, "SUSPENDED"), (1.0, "VALID")])
def test_validity_status_boundaries(ev, status):
    assert t(ev, ev).validity_status == status


def test_fx_and_rs_formulas():
    x = t(0.5, 0.5, frag=1, total=4)
    assert x.f_x == 0.25 and x.r_s == 0.75
    assert t(0.5, 0.5, frag=0, total=0).f_x == 0.0


def test_tm_is_ev_minus_previous_signed():
    assert t(0.6, 0.6, prev=0.5).t_m == 0.1
    assert t(0.4, 0.4, prev=0.5).t_m == -0.1


def test_volatility_cap_boundary_exactly_at_cap_does_not_fire():
    x = t(0.7, 0.7, prev=0.5, cap=0.2)
    assert x.fmia_status == "OK" and x.ev == 0.7


def test_volatility_cap_fires_just_above_and_clamps_up():
    x = t(0.71, 0.71, prev=0.5, cap=0.2)
    assert x.fmia_status == "G17_VOLATILITY_INHIBITION_FIRED" and x.volatility_cap_applied and x.ev == 0.7


def test_volatility_cap_clamps_downward_drops():
    x = t(0.2, 0.2, prev=0.7, cap=0.2)
    assert x.volatility_cap_applied and x.ev == 0.5


def test_volatility_cap_default_is_0_20():
    assert t(0.71, 0.71, prev=0.5).volatility_cap_applied  # default cap 0.20
    assert not t(0.69, 0.69, prev=0.5).volatility_cap_applied


# ── Config defaults that behaviour depends on ───────────────────────────────
def test_config_defaults_pinned():
    c = Config()
    assert (c.max_retries, c.pass_threshold, c.max_package_age_days, c.pypi_cache_ttl) == (3, 0.95, 365, 86400)
    assert (c.forge_cq, c.fsve_tm_volatility_cap, c.pde_confidence_floor) == (0.10, 0.20, 0.65)
    assert c.pypi_fragility_mode == "CONDITIONAL" and c.enable_diamond_hunt is False   # off by default (threat model N5)
    assert c.provenance_policy == "BLOCK_HIGH"
