"""
forge_audit.py — FORGE v2.1 cross-gate synthesis and deduplication.

Version: 0.1.1

This module implements the FORGE v2.1 Dual Convergence Gate (§7) and
cross-gate finding deduplication per PDE v0.5 §5.2-5.3.

Problem resolved (FORGE EL axis — PDE Domain 1 GAPS):
  In v1.3, cal_gate and fa_gate produced independent FindingsRegister
  outputs. A finding that appeared in both gates (e.g., a function with
  no contract AND no speech act for the same code region) was reported
  twice with no deduplication. PDE RT-05-042 named this as a compounding
  inflation defect.

Resolution:
  merge_gate_registers() takes two registers (CAL + FA), deduplicates
  findings by (artifact_region, domain) overlap using a bucket heuristic,
  produces a unified ForgeAuditResult with:
    - deduplicated finding list
    - FORGE v2.1 Dual Convergence Gate verdict
    - Cq-adjusted validity status
    - Consumer Guidance Protocol (CGP) action

FORGE v2.1 §7 DCG criteria implemented:
  Condition 1: EV proxy (1 - PDES) meets Cq-adjusted threshold.
  Condition 2: Zero unresolved CRITICAL findings across all active roles.

PDE v0.5 §19 (Cross-Domain Synthesis):
  Findings from different gates that share an artifact_region are flagged
  as cross_domain_candidates and synthesized into INTER_DOMAIN findings.

FA praxis for this module:
  merge_gate_registers is DIRECTIVE + ASSERTIVE.
  computability_class: FINITE — O(F₁ + F₂) where F₁, F₂ = finding counts.
  abstraction_bargain: callers receive ForgeAuditResult; they do not need
    to understand deduplication logic or gate internals.
"""

import uuid
import hashlib
from dataclasses import dataclass
from typing import Optional, Literal

from .pde_types import (
    PDEFinding, FindingsRegister, build_finding, build_register,
    compute_pdes, CONFIDENCE_FLOOR,
)


@dataclass(frozen=True)
class ForgeAuditResult:
    """
    Unified FORGE v2.1 audit result after cross-gate synthesis.

    Contains:
      - merged_register: deduplicated FindingsRegister across all gates
      - dcg_status: Dual Convergence Gate status
      - cq_adjusted_threshold: Cq-raised EV threshold
      - cgp_action: Consumer Guidance Protocol recommendation
      - inter_domain_findings: synthesized cross-gate findings
      - skip_compliance_audit_trail: populated if --skip-compliance was used
      - action_taken: ALLOW | WARN | BLOCK
    """
    merged_register: FindingsRegister
    cal_register: Optional[FindingsRegister]
    fa_register: Optional[FindingsRegister]
    dcg_status: Literal["CONVERGED", "CONVERGING", "STALLED", "BYPASSED", "NOT_ASSESSED", "NOT_APPLICABLE"]
    cq_adjusted_threshold: float
    ev_proxy: float
    cgp_action: str
    inter_domain_findings: tuple           # synthesized cross-domain findings
    skip_compliance_audit_trail: Optional[str]
    action_taken: Literal["ALLOW", "WARN", "BLOCK"]
    # FORGE v2.1 §10 forge_block fields
    forge_version: str = "2.1"
    pde_version: str = "0.5"
    uq_score: Optional[float] = None
    cq_score: float = 0.10
    schema_version: str = "1.4"


def _region_bucket(region: str) -> str:
    """
    Normalise artifact_region to a deduplication bucket key.
    'function X line 42' and 'line 42' both map to the same function/line
    bucket to catch cross-gate same-location findings.
    """
    import re
    # Extract line number if present
    m = re.search(r"line\s+(\d+)", region.lower())
    if m:
        return f"line_{m.group(1)}"
    # Extract function name if present
    m2 = re.search(r"function\s+'?(\w+)'?", region.lower())
    if m2:
        return f"fn_{m2.group(1)}"
    return region.lower()[:40]


def _synthesize_inter_domain(
    cal_findings: list[PDEFinding],
    fa_findings: list[PDEFinding],
) -> list[PDEFinding]:
    """
    PDE v0.5 §19 Cross-Domain Synthesis.

    When the same artifact_region appears in both CAL and FA findings,
    that region has both structural AND epistemic defects simultaneously.
    The composite severity is elevated: two HIGH findings in the same
    region produce one INTER_DOMAIN finding at CRITICAL severity.

    Loop invariant — SYNTHESIS_ACCUMULATION_INVARIANT:
      At the start of each iteration over `region_map` entries, `inter`
      contains correct synthesized findings for all previously processed
      shared regions. Invariant holds at entry (empty) and exit.
    """
    region_map: dict[str, list[PDEFinding]] = {}
    for f in cal_findings + fa_findings:
        bucket = _region_bucket(f.artifact_region)
        region_map.setdefault(bucket, []).append(f)

    inter: list[PDEFinding] = []
    # SYNTHESIS_ACCUMULATION_INVARIANT holds: inter = []
    for bucket, findings_in_region in region_map.items():
        if len(findings_in_region) < 2:
            continue
        # Only synthesize when findings come from different gates (different forge_role)
        roles = {f.forge_role for f in findings_in_region}
        if len(roles) < 2:
            continue

        max_sev_weight = {"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1}
        highest = max(findings_in_region, key=lambda f: max_sev_weight.get(f.severity, 0))
        second = [f for f in findings_in_region if f.finding_id != highest.finding_id][0]

        # Elevate severity: two HIGHs → CRITICAL; two MEDIUMs → HIGH
        sev_map = {("HIGH", "HIGH"): "CRITICAL", ("MEDIUM", "MEDIUM"): "HIGH"}
        elevated = sev_map.get((highest.severity, second.severity), highest.severity)

        inter_finding = build_finding(
            domain="INTER_DOMAIN",
            channel="BOTH",
            severity=elevated,
            artifact_region=highest.artifact_region,
            finding_text=(
                f"Cross-domain synthesis: region '{highest.artifact_region}' carries "
                f"concurrent findings from {', '.join(roles)}. "
                f"CAL finding: {highest.finding[:120]}... "
                f"FA finding: {second.finding[:120]}... "
                f"Composite severity elevated to {elevated}: co-occurring structural "
                "and epistemic defects in the same region compound each other."
            ),
            evidence=f"Finding IDs {highest.finding_id[:8]} (CAL) and {second.finding_id[:8]} (FA) share region bucket '{bucket}'.",
            falsification_test="Resolve both source findings independently. If both resolve, inter-domain finding resolves.",
            falsification_difficulty=3,
            finding_confidence=min(highest.finding_confidence, second.finding_confidence),
            forge_role="EL",
            forge_axis="M",
            cross_domain_candidate=True,
            adjacent_domains=(highest.domain, second.domain),
            parent_finding_id=highest.finding_id,
        )
        inter.append(inter_finding)
        # SYNTHESIS_ACCUMULATION_INVARIANT holds: inter updated for this region

    # SYNTHESIS_ACCUMULATION_INVARIANT holds at exit
    return inter


def merge_gate_registers(
    cal_register: Optional[FindingsRegister],
    fa_register: Optional[FindingsRegister],
    artifact_id: str = "generated_code",
    forge_cq: float = 0.10,
    forge_uq: Optional[float] = None,
    pde_scan_profile: str = "FULL",
    skip_compliance: bool = False,
    skip_reason: Optional[str] = None,
    block_on_critical: bool = True,
    not_applicable_reason: Optional[str] = None,
) -> ForgeAuditResult:
    """
    Merge CAL and FA registers into a unified ForgeAuditResult.

    Implements FORGE v2.1 §7 Dual Convergence Gate and PDE v0.5 §19.

    If neither register is given the result is NOT_ASSESSED (or NOT_APPLICABLE when
      not_applicable_reason is set) and never a convergence; skip_compliance gives BYPASSED.

    Postcondition:
      result.merged_register is a valid FindingsRegister.
      result.action_taken in ("ALLOW", "WARN", "BLOCK").

    Loop invariant — DEDUP_ACCUMULATION_INVARIANT:
      At the start of each iteration over all_findings, `deduplicated`
      contains all findings processed so far with cross-gate duplicates
      merged. Invariant holds at entry (empty) and exit.

    FA praxis:
      speech_act: DIRECTIVE + ASSERTIVE
      computability_class: FINITE — O(F₁ + F₂) where F₁, F₂ = finding counts
      abstraction_bargain: callers receive ForgeAuditResult; deduplication
        logic is hidden. The price: they cannot observe the raw merge state.
    """
    # ── Skip compliance audit trail (CL finding fix) ──────────────────────────
    skip_audit_trail: Optional[str] = None
    if skip_compliance:
        skip_audit_trail = (
            f"COMPLIANCE_BYPASSED: --skip-compliance was active for this run. "
            f"Reason: {skip_reason or 'not declared'}. "
            "All gate findings are absent not because the code is clean, "
            "but because checks were deliberately bypassed. "
            "This record satisfies PDE §5.4 audit requirement."
        )
        empty_register = build_register([], artifact_id, "generated", pde_scan_profile, forge_cq=forge_cq)
        empty_register.forge_council_verdict = (
            "FORGE v2.1 DCG: BYPASSED. Compliance gates were skipped; no findings were evaluated, "
            "so this result is NOT evidence that the code is clean. CGP action: HUMAN_REVIEW."
        )
        empty_register.forge_cgp_action = "HUMAN_REVIEW"
        empty_register.certification = "UNCERTIFIED"     # nothing was evaluated: never "CLEAN"
        return ForgeAuditResult(
            merged_register=empty_register,
            cal_register=None,
            fa_register=None,
            dcg_status="BYPASSED",
            cq_adjusted_threshold=round(0.70 + 0.30 * forge_cq, 4),
            ev_proxy=0.0,
            cgp_action="HUMAN_REVIEW",
            inter_domain_findings=(),
            skip_compliance_audit_trail=skip_audit_trail,
            action_taken="WARN",
            uq_score=forge_uq,
            cq_score=forge_cq,
        )

    # ── Nothing was run ────────────────────────────────────────────────────────
    # Tool-totality / threat-model finding K2: with no gate requested this used to return
    # "CONVERGED, EV_proxy 1.0, CGP PROCEED, ALLOW": a clean-looking verdict from zero checks.
    # An absence of checks is reported as such, never as convergence.
    if cal_register is None and fa_register is None:
        status = "NOT_APPLICABLE" if not_applicable_reason else "NOT_ASSESSED"
        text = (f"FORGE v2.1 DCG: {status}. "
                + (f"No code gate applies to this run: {not_applicable_reason}. " if not_applicable_reason else
                   "No compliance gate was requested (CAL and FA are off), so no findings were evaluated. ")
                + "This is NOT evidence that the code is clean. CGP action: " + status + ".")
        reg = build_register([], artifact_id, "generated", pde_scan_profile, forge_cq=forge_cq)
        reg.forge_council_verdict = text
        reg.forge_cgp_action = status
        reg.certification = "UNCERTIFIED"                 # nothing was evaluated: never "CLEAN"
        return ForgeAuditResult(
            merged_register=reg, cal_register=None, fa_register=None, dcg_status=status,
            cq_adjusted_threshold=round(0.70 + 0.30 * forge_cq, 4), ev_proxy=0.0, cgp_action=status,
            inter_domain_findings=(), skip_compliance_audit_trail=None, action_taken="ALLOW",
            uq_score=forge_uq, cq_score=forge_cq,
        )

    # ── Collect all findings ───────────────────────────────────────────────────
    cal_findings = list(cal_register.findings) if cal_register else []
    fa_findings = list(fa_register.findings) if fa_register else []

    # ── Cross-domain synthesis (PDE §19) ──────────────────────────────────────
    inter_domain = _synthesize_inter_domain(cal_findings, fa_findings)

    # ── Deduplication: same (region_bucket, domain) = merge into MERGED variant ──
    # DEDUP_ACCUMULATION_INVARIANT holds: deduplicated = {}
    dedup_map: dict[str, PDEFinding] = {}
    for f in cal_findings + fa_findings:
        key = f"{_region_bucket(f.artifact_region)}:{f.domain}:{f.severity}"
        if key not in dedup_map:
            dedup_map[key] = f
        else:
            # Already seen — drop the duplicate (keep first; they share root cause)
            pass
    # DEDUP_ACCUMULATION_INVARIANT holds at exit

    merged_findings = list(dedup_map.values()) + inter_domain

    merged_register = build_register(
        merged_findings, artifact_id, "generated", pde_scan_profile, forge_cq=forge_cq,
        block_on_critical=block_on_critical,
    )

    # ── FORGE v2.1 §7 Dual Convergence Gate ───────────────────────────────────
    cq_threshold = round(0.70 + 0.30 * forge_cq, 4)
    ev_proxy = round(1.0 - merged_register.pdes, 4)

    critical_count = merged_register.findings_by_severity.get("CRITICAL", 0)
    condition_1 = ev_proxy >= cq_threshold       # Cq-adjusted validity
    condition_2 = critical_count == 0            # zero unresolved criticals

    if condition_1 and condition_2:
        dcg_status = "CONVERGED"
    elif not condition_2:
        dcg_status = "STALLED"
    else:
        dcg_status = "CONVERGING"

    # ── Consumer Guidance Protocol (CGP) — FORGE v2.1 §8 ────────────────────
    if dcg_status == "CONVERGED":
        cgp_action = "PROCEED"
        action_taken = "ALLOW"
    elif dcg_status == "CONVERGING" and ev_proxy >= 0.50:
        cgp_action = "PROCEED_WITH_WARNING"
        action_taken = "WARN"
    elif dcg_status == "STALLED" and not block_on_critical and ev_proxy >= 0.30:
        # Policy relaxed by the caller: criticals escalate to a human instead of blocking.
        cgp_action = "HUMAN_REVIEW"
        action_taken = "WARN"
    elif dcg_status == "STALLED" or ev_proxy < 0.30:
        cgp_action = "BLOCK"
        action_taken = "BLOCK"
    else:
        cgp_action = "HUMAN_REVIEW"
        action_taken = "WARN"

    # Update merged register with FORGE verdict
    merged_register.forge_council_verdict = (
        f"FORGE v2.1 DCG: {dcg_status}. "
        f"EV_proxy={ev_proxy} vs Cq-threshold={cq_threshold}. "
        f"Critical findings: {critical_count}. "
        f"CGP action: {cgp_action}. "
        f"Deduplication: {len(cal_findings) + len(fa_findings)} raw → "
        f"{len(merged_findings) - len(inter_domain)} unique + {len(inter_domain)} inter-domain. "
        "Council weighting: gate findings are attributed to roles SA (CAL) and EL (FA) and counted "
        "equally; no polymath/council weighting is applied (automated gates, not a human council)."
    )
    merged_register.forge_cq_adjusted_threshold = cq_threshold
    merged_register.forge_cgp_action = cgp_action

    return ForgeAuditResult(
        merged_register=merged_register,
        cal_register=cal_register,
        fa_register=fa_register,
        dcg_status=dcg_status,
        cq_adjusted_threshold=cq_threshold,
        ev_proxy=ev_proxy,
        cgp_action=cgp_action,
        inter_domain_findings=tuple(inter_domain),
        skip_compliance_audit_trail=None,
        action_taken=action_taken,
        uq_score=forge_uq,
        cq_score=forge_cq,
    )
