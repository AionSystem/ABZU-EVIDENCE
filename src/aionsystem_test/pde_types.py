"""
pde_types.py — PDE v0.5 Finding schema types.

Version: 1.4.0

This module defines the canonical Finding and FindingsRegister types
used by cal_gate, fa_gate, and forge_audit. All gate outputs are
now expressed as PDE-schema-compliant findings.

Key PDE v0.5 requirements implemented here:
  §5.4 — Findings Register schema: finding_id, domain, variant, channel,
    severity, finding_confidence, confidence_flag, falsification_test,
    falsification_difficulty, resolution_status, corroboration,
    cross_domain_candidate, finding_hash, parent_finding_id, conflicts_with.
  §5.6 — finding_hash computed over canonical field order.
  §5.4.3 — falsification_difficulty levels 1-5.
  §5.2 — confidence_floor enforcement: findings below 0.65 flagged LOW_CONFIDENCE.

PDE Domain alignment for gate findings:
  CAL gate findings → Domain 11 (FLAWS) or Domain 5 (WEAKNESSES)
  FA gate findings  → Domain 6 (OVERSIGHTS) or Domain 11 (FLAWS)
  Cross-gate findings → Domain 12 (INTER_DOMAIN)

FA praxis for this module:
  speech_act: DECLARATION — defines the data contract for all finding types.
  computability_class: FINITE — pure dataclass definitions, no computation.
  abstraction_bargain: callers receive typed, hashable finding objects.
    The price: finding_hash must be recomputed if any hashed field changes.
"""

import hashlib
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Literal, Optional

from ._validation import require

# ── PDE §2 — Domain taxonomy ──────────────────────────────────────────────────
Domain = Literal[
    "GAPS", "VULNERABILITIES", "RISKS", "LOOPHOLES", "WEAKNESSES",
    "OVERSIGHTS", "FAILURES", "BLIND_SPOTS", "SHORTCOMINGS",
    "BREACHES", "FLAWS", "EXPOSURES", "INTER_DOMAIN",
]

Variant = Literal["V1", "V2", "V3", "V4", "V5", "MERGED"]
Channel = Literal["PRESENCE", "ABSENCE", "BOTH"]
Severity = Literal["CRITICAL", "HIGH", "MEDIUM", "LOW"]
ResolutionStatus = Literal[
    "OPEN", "RESOLVED_FIXED", "RESOLVED_UNDETECTABLE", "WONT_FIX",
    "ACCEPTED_RISK", "DEFERRED", "CRITICAL_ESCALATED", "OPERATOR_DISPUTED",
]
ConfidenceFlag = Literal["LOW_CONFIDENCE", "ADEQUATE"]
PossibleCause = Literal["ORIGINAL", "FIX_SIDE_EFFECT", "CROSS_DOMAIN_INTERACTION",
                        "OPERATOR_INTRODUCED", "UNKNOWN"]

# PDE §5.4.3 falsification difficulty: 1=trivial, 5=controlled study
FalsificationDifficulty = Literal[1, 2, 3, 4, 5]

CONFIDENCE_FLOOR = 0.65   # PDE §5.2 — findings below this are flagged LOW_CONFIDENCE


def _compute_finding_hash(
    finding_id: str,
    scan_pass: int,
    domain: str,
    variant: str,
    artifact_region: str,
    severity: str,
    finding: str,
    evidence: str,
) -> str:
    """
    Compute SHA-256 finding hash per PDE §5.6 canonical field order.

    Fields hashed (in this exact order, newline-delimited, UTF-8):
      finding_id, scan_pass, domain, variant, artifact_region,
      severity, finding, evidence

    Fields excluded from hash (per §5.6):
      finding_confidence, resolution_status, all metadata fields.

    FA praxis:
      speech_act: ASSERTIVE — computes and returns a deterministic hash.
      computability_class: FINITE — O(L) where L = total field content length.
      abstraction_bargain: callers receive a 64-char hex string; they do not
        need to know the field order or encoding rules.
    """
    canonical = "\n".join([
        finding_id,
        str(scan_pass),
        domain,
        variant,
        artifact_region,
        severity,
        finding,
        evidence,
    ])
    return hashlib.sha256(canonical.encode("utf-8", errors="surrogatepass")).hexdigest()


@dataclass(frozen=True)
class PDEFinding:
    """
    PDE v0.5 §5.4 compliant finding.

    Immutable after construction. finding_hash is computed at construction
    time from the canonical field set — it cannot be updated without
    creating a new PDEFinding instance (enforcing PDE §5.6 integrity).

    FORGE v2.1 extension: forge_role field records which Council role
    produced this finding (SA, EL, CP, CL, DT, or GATE for automated gates).
    """
    # ── PDE required fields ───────────────────────────────────────────────────
    finding_id: str
    parent_finding_id: Optional[str]
    scan_pass: int
    domain: Domain
    adjacent_domains: tuple                    # for INTER_DOMAIN findings
    variant: Variant
    detected_by_variants: tuple                # for MERGED findings
    channel: Channel
    artifact_region: str
    severity: Severity
    finding_confidence: float                  # [0.0, 1.0]
    confidence_flag: ConfidenceFlag
    finding: str                               # full natural language, min 2 sentences
    evidence: str                              # direct reference to artifact text/structure
    falsification_test: str                    # specific test that would disprove this finding
    falsification_difficulty: FalsificationDifficulty
    resolution_status: ResolutionStatus
    resolution_rationale: str
    escalation_required: bool
    escalation_record: Optional[str]
    corroboration: Optional[Literal["CONFIRMED", "SELF_CONTRADICTED", "ISOLATED"]]
    conflicts_with: Optional[str]              # finding_id — required if SELF_CONTRADICTED
    cross_domain_candidate: bool
    mitigation_manifest_ref: Optional[str]
    finding_hash: str                          # SHA-256, computed at construction
    possible_cause: PossibleCause
    # ── FORGE v2.1 extension ──────────────────────────────────────────────────
    forge_role: str = "GATE"                   # SA | EL | CP | CL | DT | GATE
    forge_axis: str = ""                       # FSVE axis this maps to (X, C, H, E, A, ...)
    cq_relevant: bool = False                  # true if this finding influences Cq scoring
    schema_version: str = "1.4"


@dataclass
class FindingsRegister:
    """
    PDE v0.5 §5.7 compliant findings register for a single gate run.

    Not frozen — lifecycle fields (certification, resolution) are mutable.
    The findings list itself is sealed at construction; new findings cannot
    be appended after the register is created (use build_register()).

    FORGE v2.1 extension: forge_council_verdict summarises the Council
    convergence signal after cross-gate deduplication.
    """
    # ── Audit trail fields (§5.7) ─────────────────────────────────────────────
    audit_id: str
    artifact_id: str
    artifact_version: str
    pde_version: str
    scan_pass: int
    scan_profile: Literal["QUICK", "FULL", "DEEP"]
    scan_date: str
    operator: str
    domains_active: tuple
    total_findings: int
    deduplicated_count: int
    findings_by_severity: dict
    pdes: float                                # Pellucid Diagnostic Engine Score [0,1]
    pdes_max_domain: str                       # domain with highest finding pressure
    coverage_gap: float                        # fraction of domains not scanned
    cross_domain_findings: int
    certification: Literal[
        "CLEAN", "CONDITIONAL", "FINDINGS_PRESENT", "CRITICAL_PRESENT", "UNCERTIFIED"
    ]
    findings_register_hash: str               # SHA-256 of complete findings list
    # ── Findings ──────────────────────────────────────────────────────────────
    findings: tuple                           # tuple[PDEFinding, ...]
    # ── FORGE v2.1 extension ─────────────────────────────────────────────────
    forge_council_verdict: str = ""           # convergence signal summary
    forge_cq_adjusted_threshold: Optional[float] = None
    forge_cgp_action: str = "PROCEED"         # Consumer Guidance Protocol action
    schema_version: str = "1.4"


def build_finding(
    domain: Domain,
    channel: Channel,
    severity: Severity,
    artifact_region: str,
    finding_text: str,
    evidence: str,
    falsification_test: str,
    falsification_difficulty: FalsificationDifficulty,
    finding_confidence: float,
    possible_cause: PossibleCause = "ORIGINAL",
    forge_role: str = "GATE",
    forge_axis: str = "",
    cq_relevant: bool = False,
    parent_finding_id: Optional[str] = None,
    cross_domain_candidate: bool = False,
    adjacent_domains: tuple = (),
) -> PDEFinding:
    """
    Construct a PDEFinding with auto-computed finding_id and finding_hash.

    Precondition: finding_confidence in [0.0, 1.0].
    Postcondition: result.finding_hash is a valid 64-char hex string.

    FA praxis:
      speech_act: DIRECTIVE — constructs and returns a finding.
      computability_class: FINITE — O(L) where L = field content length.
      abstraction_bargain: callers provide semantic fields; this function
        handles ID generation, hash computation, and confidence flagging.
    """
    require(0.0 <= finding_confidence <= 1.0, f"finding_confidence out of range [0, 1]: {finding_confidence}")
    require(finding_text and finding_text.strip(), "finding_text must be non-empty")

    fid = str(uuid.uuid4())
    confidence_flag: ConfidenceFlag = (
        "LOW_CONFIDENCE" if finding_confidence < CONFIDENCE_FLOOR else "ADEQUATE"
    )
    fhash = _compute_finding_hash(
        finding_id=fid,
        scan_pass=1,
        domain=domain,
        variant="V1",
        artifact_region=artifact_region,
        severity=severity,
        finding=finding_text,
        evidence=evidence,
    )

    return PDEFinding(
        finding_id=fid,
        parent_finding_id=parent_finding_id,
        scan_pass=1,
        domain=domain,
        adjacent_domains=adjacent_domains,
        variant="V1",
        detected_by_variants=(),
        channel=channel,
        artifact_region=artifact_region,
        severity=severity,
        finding_confidence=finding_confidence,
        confidence_flag=confidence_flag,
        finding=finding_text,
        evidence=evidence,
        falsification_test=falsification_test,
        falsification_difficulty=falsification_difficulty,
        resolution_status="OPEN",
        resolution_rationale="",
        escalation_required=(severity == "CRITICAL"),
        escalation_record=None,
        corroboration=None,
        conflicts_with=None,
        cross_domain_candidate=cross_domain_candidate,
        mitigation_manifest_ref=None,
        finding_hash=fhash,
        possible_cause=possible_cause,
        forge_role=forge_role,
        forge_axis=forge_axis,
        cq_relevant=cq_relevant,
    )


def compute_pdes(findings: list, domains_active: int, total_domains: int = 12) -> tuple:
    """
    Compute the Pellucid Diagnostic Engine Score (PDES).

    PDES is a composite scalar in [0.0, 1.0] reflecting overall diagnostic
    pressure. Higher = more severe findings = lower artifact quality.

    Formula (simplified — full formula requires domain weight calibration data):
      severity_weight: CRITICAL=1.0, HIGH=0.6, MEDIUM=0.3, LOW=0.1
      raw_pressure = sum(weight × confidence for each finding)
      PDES = tanh(raw_pressure / domains_active) — bounded to [0,1]

    coverage_gap = (total_domains - domains_active) / total_domains

    Returns: (pdes_score, pdes_max_domain, coverage_gap)

    FA praxis:
      speech_act: ASSERTIVE — computes and returns PDES.
      computability_class: FINITE — O(F) where F = findings count.
    """
    import math
    severity_weights = {"CRITICAL": 1.0, "HIGH": 0.6, "MEDIUM": 0.3, "LOW": 0.1}
    domain_pressure: dict[str, float] = {}

    for f in findings:
        w = severity_weights.get(f.severity, 0.1)
        pressure = w * f.finding_confidence
        domain_pressure[f.domain] = domain_pressure.get(f.domain, 0.0) + pressure

    raw = sum(domain_pressure.values())
    divisor = max(domains_active, 1)
    pdes = round(math.tanh(raw / divisor), 4)

    max_domain = max(domain_pressure, key=domain_pressure.get) if domain_pressure else "NONE"
    coverage_gap = round((total_domains - domains_active) / total_domains, 4)

    return pdes, max_domain, coverage_gap


def build_register(
    findings: list,
    artifact_id: str,
    artifact_version: str,
    scan_profile: Literal["QUICK", "FULL", "DEEP"],
    operator: str = "aionsystem-test",
    forge_cq: float = 0.10,
    block_on_critical: bool = True,
) -> "FindingsRegister":
    """
    Construct a FindingsRegister from a list of PDEFindings.

    PDE §5.7: computes pdes, pdes_max_domain, coverage_gap, certification.
    FORGE v2.1: computes Cq-adjusted threshold and CGP action.

    FA praxis:
      speech_act: DIRECTIVE — assembles the register.
      computability_class: FINITE — O(F) where F = findings count.
      abstraction_bargain: callers provide a flat list; receive a fully
        structured, hashed register. The price: the register is a snapshot —
        adding findings after construction requires rebuilding the register.
    """
    # Profile → active domains
    profile_domains = {"QUICK": 3, "FULL": 6, "DEEP": 12}
    domains_active = profile_domains.get(scan_profile, 6)

    pdes, pdes_max_domain, coverage_gap = compute_pdes(findings, domains_active)

    # Deduplication count (findings merged by forge_audit)
    dedup_count = sum(1 for f in findings if f.variant == "MERGED")

    findings_by_sev = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    for f in findings:
        findings_by_sev[f.severity] = findings_by_sev.get(f.severity, 0) + 1

    cross_domain = sum(1 for f in findings if f.domain == "INTER_DOMAIN")

    # Certification
    if findings_by_sev["CRITICAL"] > 0:
        cert = "CRITICAL_PRESENT"
    elif findings_by_sev["HIGH"] > 0:
        cert = "FINDINGS_PRESENT"
    elif findings_by_sev["MEDIUM"] > 0:
        cert = "CONDITIONAL"
    elif findings_by_sev["LOW"] > 0:
        cert = "FINDINGS_PRESENT"
    else:
        cert = "CLEAN"

    # FORGE v2.1 Cq-adjusted threshold and CGP action
    cq_threshold = round(0.70 + 0.30 * forge_cq, 4) if forge_cq is not None else 0.70
    ev_proxy = 1.0 - pdes  # rough EV proxy from PDES
    if ev_proxy >= cq_threshold:
        cgp_action = "PROCEED"
    elif ev_proxy >= 0.50:
        cgp_action = "PROCEED_WITH_WARNING"
    elif ev_proxy >= 0.30:
        cgp_action = "HUMAN_REVIEW"
    else:
        cgp_action = "BLOCK"
    # Policy: a CRITICAL finding blocks regardless of the aggregate score.
    if block_on_critical and findings_by_sev["CRITICAL"] > 0:
        cgp_action = "BLOCK"

    # Register hash
    reg_canonical = "\n".join(f.finding_hash for f in findings)
    reg_hash = hashlib.sha256(reg_canonical.encode("utf-8", errors="surrogatepass")).hexdigest()

    # FORGE convergence verdict
    critical_count = findings_by_sev["CRITICAL"]
    if critical_count == 0 and pdes < 0.30:
        verdict = "CONVERGING"
    elif critical_count == 0 and pdes < 0.60:
        verdict = "CONVERGING_WITH_FINDINGS"
    else:
        verdict = "STALLED"

    return FindingsRegister(
        audit_id=str(uuid.uuid4()),
        artifact_id=artifact_id,
        artifact_version=artifact_version,
        pde_version="0.5",
        scan_pass=1,
        scan_profile=scan_profile,
        scan_date=datetime.now(tz=timezone.utc).isoformat(),
        operator=operator,
        domains_active=tuple(range(domains_active)),
        total_findings=len(findings),
        deduplicated_count=dedup_count,
        findings_by_severity=findings_by_sev,
        pdes=pdes,
        pdes_max_domain=pdes_max_domain,
        coverage_gap=coverage_gap,
        cross_domain_findings=cross_domain,
        certification=cert,
        findings_register_hash=reg_hash,
        findings=tuple(findings),
        forge_council_verdict=verdict,
        forge_cq_adjusted_threshold=cq_threshold,
        forge_cgp_action=cgp_action,
    )
