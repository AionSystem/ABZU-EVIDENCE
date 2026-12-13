# FSVE-EXTENSIONS v2.0
## Companion Extension Specification to FSVE v4.2
### Optional Algorithm Integrations · Domain Adaptations · Deferred Concepts
### Extension Interaction Governance · Validity Source Protocol · FCL Accumulation Program

---

**Author:** Sheldon K. Salmon (AI Reliability Architect)
**Co-Author / Red-Team:** ALBEDO (SYNARA Session Architecture)
**Date:** May 2026
**Version:** 2.0
**Companion To:** FSVE v4.2 (Foundational Scoring and Validation Engine)
**Minimum Core Version Required:** FSVE v4.2
**Convergence Tag:** M-NASCENT — individual ADA Red-Team rounds declared in §EXT-6; none yet completed
**Deployment Status:** PROVISIONAL — extensions do not modify core FSVE behaviour

*"No extension may claim governance it cannot justify."*
*— Companion mandate, derived from FSVE Core Mandate §0*

---

## §EXT-0 — IDENTITY, PURPOSE, AND GOVERNANCE ARCHITECTURE

### §EXT-0.1 Purpose and Scope

This document specifies all optional extension mechanisms for FSVE v4.2. Extensions:

1. Do **not** alter default FSVE scoring behaviour. EV computation, axis weights, and validity thresholds remain governed exclusively by FSVE v4.2 core.
2. Are **opt-in** — each requires explicit activation via a declared flag or scoring_mode parameter.
3. Are governed by the core FSVE Laws (§3) and core mandate (§0). No extension may bypass, circumvent, or reframe them.
4. Carry **M-NASCENT convergence status** until their individual ADA Red-Team round schedule (§EXT-6) is completed. Individual extensions may be promoted to M-MODERATE only after their declared rounds pass or conditionally pass and all resolutions are documented.

**Honest ceiling:** Extensions are precision instruments — additional evidence pathways, alternative scoring modes, and domain adaptations. They are not corrections to FSVE. They are not workarounds. An extension that produces a result materially inconsistent with what standard FSVE scoring would produce is a signal that the extension's calibration is incomplete, not that the extension is superior.

**What extensions do not do:**
- Enter the EV formula. EV is computed from the 11 axes using FSVE §7. Extensions may supply axis scores through automated derivation (URSE → E, Lean → M), but the formula processing those scores is unchanged. The distinction between "supplying a score" and "altering the formula" is architectural — it does not eliminate the evaluator's responsibility to validate extension-derived axis scores.
- Override the core FSVE laws. Law 5 (Context Drift), Law 6 (Explainability), Law 11 (Retroactive Invalidation Propagation), and all other core laws apply to extension outputs as completely as to manual scores.
- Substitute for human judgment where human judgment is declared required. See §EXT-0.8 for the human judgment floor.

### §EXT-0.2 Companion Version Declaration and Core Governance Anchors

This document is a companion to **FSVE v4.2** exclusively. Any deployment of extensions against an earlier core version is non-compliant. The minimum required core version is declared in the header and enforced at intake: if `fsve_version` in the ScoreTensor is below 4.2, extension activation is blocked and `contamination_flag = EXTENSION_VERSION_MISMATCH` is logged.

The following FSVE v4.2 core sections govern specific extensions. When any of these core sections changes in a future FSVE release, the governing extension must be re-validated before it can be activated against that new core version:

| Extension | Governing FSVE v4.2 Core Sections |
|---|---|
| §EXT-1.2 Lower-Bound Confidence | §25.2 (Cq threshold adjustments), §25.5 (anchor declaration) |
| §EXT-1.3 SUSPENDED_URGENT | §25.5 (anchor declaration), §21.1 (CGP action table) |
| §EXT-1.4 Time Budget / TIMEOUT_SUSPENDED | §21.1 (CGP action table), §22.4 (exception handling) |
| §EXT-2 Aviation Conformance | §26 (Transfer Coefficient), §3.4 (Assumption Load), §0 (safety-critical criteria) |
| §EXT-3.1 NASA CARA | §25.2 (Cq threshold), §25.5 (SUSPENDED_URGENT), §29.2 (second run) |
| §EXT-3.2 URSE | §23 (GRADE + E_enhance formula), §23.1–§23.5 (component weights and ceilings) |
| §EXT-3.3 Monte Carlo | §24 (Uq axis), §24.1 (Uq scoring tiers), §24.5 (auto-set anchor) |
| §EXT-3.4 Lean/MENTA | §7 M-axis definition, §4.1 (measurement class), §9.1 (laundering) |
| §EXT-3.5 Chaos Detection | §3.5 (Law 5 context drift), §16 (FCL entry), §31.2 (FMIA gates) |
| §EXT-3.6 Kalman Filter | §31.2 FMIA-G16 (Kalman laundering gate), §9.1 (anti-laundering) |
| §EXT-4.1 Percentile Scoring | §21.1 (CGP action table), §7 (validity status definitions) |
| §EXT-4.2 Distribution-Aware | §25.2 (Cq threshold interaction) |

### §EXT-0.3 Extension Deprecation Protocol

An extension is **deprecated** when any of the following conditions is met:

- A governing core section (declared in §EXT-0.2) changes in a way that materially alters the extension's behavior, assumptions, or safety properties.
- An ADA Red-Team round for the extension produces an ABSOLUTE FAIL verdict with no declared resolution path.
- An FCL finding demonstrates that the extension systematically produces validity status predictions inconsistent with ground truth at a rate exceeding 20% across >= 10 FCL entries.

**Deprecation declaration process:**

```
deprecated_extension:
  extension_id: [e.g., "EXT-3.2"]
  deprecated_in_version: [extension version]
  reason: ["CORE_SECTION_CHANGE" | "ADA_ABSOLUTE_FAIL" | "FCL_INCONSISTENCY"]
  core_change_reference: [FSVE version + section, if applicable]
  ada_round_reference: [round ID, if applicable]
  fcl_finding_ids: [list of FCL case_ids, if applicable]
  replacement: [extension ID that replaces this, or "NONE"]
  sunset_date: [ISO 8601 — 90 days after deprecation declaration]
```

Deprecated extensions must not be activated after their `sunset_date`. ScoreTensors produced from deprecated extensions after sunset carry `contamination_flag = DEPRECATED_EXTENSION_ACTIVE` — severity CRITICAL, propagates indefinitely.

### §EXT-0.4 Extension Activation and Interaction Governance

**General activation rule:** An extension is active when its declared activation mechanism fires AND the ScoreTensor's `fsve_version` is >= 4.2. Both conditions must be met. Activation against a lower core version is blocked as stated in §EXT-0.2.

**Human judgment floor (§EXT-0.8 detailed):** When the automation fraction of EV-governing inputs exceeds 60%, `human_review_required = true` is auto-set in the ScoreTensor. Automation fraction is computed as:

```
automated_axis_count = count of axes whose score was set by extension automation
  (URSE → E counts as 1; Lean → M counts as 1; Aviation → {E, A, C, M} counts as 4)

automation_fraction = automated_axis_count / 11

If automation_fraction > 0.60: human_review_required = true (auto-set; cannot be overridden)
If automation_fraction > 0.80: human_review_required = true AND validity_status capped at DEGRADED
  regardless of computed EV
```

This floor cannot be suppressed by any individual extension activation flag. It fires after all extensions have contributed their axis scores and before validity_status is assigned.

**Full Extension Interaction Matrix:** See §EXT-9.

### §EXT-0.5 Validity Source Declaration

Every ScoreTensor produced under this specification must carry a `validity_source` field at the top level alongside `validity_status`. This field declares which mechanism governed the final validity status assignment.

```yaml
validity_source: "EV" | "PERCENTILE" | "BATCH" | "KALMAN" | "TIMEOUT_SENTINEL"
```

| validity_source | Meaning | CGP Routing Modifier |
|---|---|---|
| EV | Standard — validity_status derived from computed EV against FSVE §7 thresholds | None — standard routing applies |
| PERCENTILE | validity_status derived from percentile rank against reference population (§EXT-4.1) | One tier of caution added: PROCEED → PROCEED_WITH_MONITORING; PROCEED_WITH_MONITORING → PROCEED_WITH_WARNING |
| BATCH | validity_status derived from batch_score (§EXT-4.2) | Standard routing on batch_score |
| KALMAN | validity_status derived from fused_EV when Kalman governs (§EXT-3.6) | Standard routing on fused_EV; laundering_flag escalates one tier if set |
| TIMEOUT_SENTINEL | validity_status = TIMEOUT_SUSPENDED due to time budget exhaustion (§EXT-1.4) | QUEUE_FOR_SCORING or FALLBACK_TO_PRECOMPUTED — see §EXT-1.4 |

`validity_source` is a **required field** on all ScoreTensors produced under FSVE-EXTENSIONS v2.0. Absence of `validity_source` is logged as `contamination_flag = VALIDITY_SOURCE_ABSENT`.

### §EXT-0.6 Governing Principles (Complete Set)

The following principles govern all extensions. Each is declared once here and applies without re-declaration in individual extension sections.

**P-1 — No EV Formula Modification:** Extensions supply axis scores or modify governance modifiers (Uq, Cq). They never alter the 11-axis weighted mean formula, the bottleneck correction, the noise floor, or the validity threshold derivation.

**P-2 — FMIA Gates Apply:** All 16 FMIA gates (FSVE §31.2) apply to extension-produced outputs. An extension that auto-sets an axis score does not exempt that score from FMIA-G01 (arithmetic validity) or FMIA-G05 (measurement class declaration).

**P-3 — Measurement Class Declaration Required:** Any axis score produced by an extension must carry a declared measurement class per FSVE §4.1. Extension-derived scores that cannot declare a measurement class carry INFERENTIAL by default (+0.20 uncertainty_mass).

**P-4 — Laundering Resistance:** No extension produces an output that bypasses FSVE §9.1 (Gini laundering detection) or FMIA-G08/G15/G16. Extension outputs that raise EV or axis scores must pass the same laundering checks as manually scored values.

**P-5 — Honest Ceiling Reporting:** Every extension section in this document reports the maximum epistemic confidence the extension can justify, and the conditions under which it falls below that ceiling. No extension claims more than it can demonstrate.

**P-6 — Automation Disclosure:** Every ScoreTensor produced with active extensions must carry `extensions_active: [list of extension IDs]` in the audit block. Absence of this list when extensions were active is logged as `contamination_flag = EXTENSION_DISCLOSURE_ABSENT`.

### §EXT-0.7 Core Schema Additions Required

FSVE-EXTENSIONS v2.0 introduces the following fields that must be added to the FSVE v4.2 ScoreTensor schema (FSVE §6) at next core revision:

| Field | Type | Location | Introduced By |
|---|---|---|---|
| `validity_source` | ENUM (§EXT-0.5) | Top-level ScoreTensor | §EXT-0.5 |
| `extensions_active` | List of strings | Audit block | §EXT-0.6 P-6 |
| `human_review_required` | Boolean | Top-level ScoreTensor | §EXT-0.4 |
| `automation_fraction` | Float [0.0-1.0] | Top-level ScoreTensor | §EXT-0.4 |
| `timeout_suspended_trigger` | Object | Extension block | §EXT-1.4 |
| `validity_source_reference_population` | String | Extension block | §EXT-4.1 |

Until these fields are added to the core schema, they are declared as extension-block fields within the ScoreTensor's extension data section.

### §EXT-0.8 Human Judgment Floor

When `human_review_required = true`:

- The consuming system must route the ScoreTensor to a human reviewer before any constitutional execution gate proceeds.
- The human reviewer must attest to the axis scores produced by extension automation — not re-score them from scratch, but explicitly confirm they are reasonable for the artifact.
- The attestation is logged in `override_log` using the standard FSVE §21.3 override accountability format with `override_action: "HUMAN_ATTESTATION_OF_AUTOMATED_AXES"`.
- Attestation is not optional. A gate that proceeds without human attestation when `human_review_required = true` carries `contamination_flag = HUMAN_FLOOR_BYPASSED` — severity CRITICAL.

When `automation_fraction > 0.80`:
- validity_status is additionally capped at DEGRADED.
- The cap cannot be overridden. Even if computed EV places the artifact at VALID, the output is DEGRADED pending human attestation.
- After human attestation, the cap may be lifted and validity_status reassigned per the attested EV. This reassignment is logged as a separate ScoreTensor with `scc_status: "EXTERNALLY_CONFIRMED"` — the attestation counts as an ARM_LENGTH ECR.

---

## §EXT-1 — Core Optional Extensions

The following are opt-in extensions that require explicit activation. §EXT-1.2 and §EXT-1.3 may auto-fire from Cq conditions declared in FSVE §25.5 — these are auto-activations, not overrides.

### §EXT-1.1 ΔEV — State-Transition Value

**Purpose:** Records the change in EV from the previous scoring round for a given artifact.

**Activation:** `delta_ev` field present in ScoreTensor.

**Governance:** Informational only. Does not enter EV. Does not alter validity_status. Does not feed any downstream gate.

```yaml
delta_EV: +0.12   # change in EV from previous scoring round; negative values permitted
```

**Use cases:** Trend monitoring across SCC recertification cycles; CQi input data collection; FCL delta tracking.

**Constraint:** `delta_ev` may only be computed when the previous ScoreTensor for the same artifact is accessible by its UUID. If the prior ScoreTensor cannot be referenced, `delta_ev: null` with `delta_ev_reason: "PRIOR_TENSOR_NOT_ACCESSIBLE"`.

### §EXT-1.2 Lower-Bound Confidence

**Core anchor:** Cq > 0.6 → constitutional consumers MUST use the lower bound (FSVE §25.5). This extension provides the full schema for that requirement.

**Activation:** `confidence_bound` block present AND Cq > 0.6 (auto-required when Cq condition is met).

**Governance:** When `lower_bound_governs = true`, validity status is derived from `value`, not from `original_ev`. This is a hard requirement — not advisory — for consumers with Cq > 0.6.

```yaml
confidence_bound:
  value: [0.0-1.0]              # the lower bound EV used for validity determination
  confidence_bound_type: "lower_90" | "lower_95" | "credible_lower"
  original_ev: [0.0-1.0]        # the point EV from FSVE §7 computation
  lower_bound_governs: [boolean] # true when Cq > 0.6; false for informational use
  lower_bound_source: "UQ_INTERVAL" | "MONTE_CARLO" | "EVALUATOR_DECLARED"
  lower_bound_justification: [string | null]  # required when lower_bound_source = EVALUATOR_DECLARED
```

**Interaction with Monte Carlo (§EXT-3.3):** When Monte Carlo is active AND convergence_achieved = true, the `credible_interval_95[0]` value from the Monte Carlo block is the preferred source for `value`. Set `lower_bound_source: "MONTE_CARLO"`.

**Interaction with Uq (FSVE §24):** When `Uq > 0.3` and `confidence_interval` is present in the ScoreTensor, the lower bound of the confidence interval is the preferred source for `value`. Set `lower_bound_source: "UQ_INTERVAL"`.

### §EXT-1.3 SUSPENDED_URGENT Status

**Core anchor:** EV < 0.40 AND Cq ≥ 0.7 → SUSPENDED_URGENT (FSVE §25.5). This status is exclusive to this trigger condition.

**Activation:** Auto-fires when both trigger conditions are met simultaneously. Cannot be manually activated. Cannot be suppressed.

**SUSPENDED_URGENT is reserved for the EV + Cq trigger exclusively.** Time-budget failures use TIMEOUT_SUSPENDED (§EXT-1.4). These are two structurally different conditions with different meanings and different CGP routing. They must never share a status value.

**Trigger conditions (both required simultaneously):**
- EV < 0.40 (validity threshold breach — SUSPENDED territory under standard thresholds)
- Cq ≥ 0.7 (physical injury, legal liability, or worse — FSVE §25.1)

**Required actions on SUSPENDED_URGENT:**

1. Immediate human review required — human acknowledgment must be received before the next scheduled duty shift.
2. If no human acknowledges within 2 hours: `safe_state_action` is executed (see below) AND `CONTINGENCY_ESCALATION` is logged.
3. The `safe_state_action` is declared by the deploying system at configuration time. It is a mandatory operational declaration for any Cq ≥ 0.7 deployment. There is no default — every high-consequence system must specify what automated protective action it takes in an unacknowledged SUSPENDED_URGENT window.

```yaml
validity_status: "SUSPENDED_URGENT"
suspended_urgent_trigger:
  ev_at_trigger: [float]
  cq_at_trigger: [float]
  trigger_timestamp: [ISO 8601]
  safe_state_action: [string — required; declared at deployment configuration time]
  escalation_timestamp: [ISO 8601 | null — null until 2-hour mark reached]
  contingency_escalation: [boolean]
  safe_state_executed: [boolean]
  safe_state_executed_at: [ISO 8601 | null]
  human_acknowledged: [boolean]
  human_acknowledged_by: [identifier | null]
  human_acknowledged_at: [ISO 8601 | null]
```

**Safe state declaration requirement:** Any deployment where Cq ≥ 0.7 is a declared possibility must specify `safe_state_action` in its deployment configuration before the system becomes operational. Deployments that do not declare `safe_state_action` at configuration time and subsequently trigger SUSPENDED_URGENT log `contamination_flag = SAFE_STATE_UNDECLARED` — severity CRITICAL.

**Override path clarification:** There is no override path for EV-triggered SUSPENDED_URGENT. The override path declared in §EXT-1.4 applies exclusively to TIMEOUT_SUSPENDED (time-budget sentinel). An EV < 0.40 signal at Cq ≥ 0.7 must route to human review. No automated override is permitted.

### §EXT-1.4 Time Budget for Real-Time Scoring and TIMEOUT_SUSPENDED

**Purpose:** Enables time-constrained FSVE scoring for real-time systems. Introduces TIMEOUT_SUSPENDED as a distinct status value for time-budget failures — structurally separate from SUSPENDED_URGENT.

**Activation:** `time_budget_ms` field present in the scoring request.

**TIMEOUT_SUSPENDED:** A new validity_status value introduced by this extension. It signals that scoring did not complete within the declared time budget. It carries no epistemic meaning about the artifact's quality — it is a system performance event, not an epistemic finding.

| Status | Trigger | Meaning | CGP Action |
|---|---|---|---|
| SUSPENDED_URGENT | EV < 0.40 AND Cq ≥ 0.7 | Epistemic emergency in high-consequence context | Immediate human review + safe_state_action |
| TIMEOUT_SUSPENDED | time_budget_ms exceeded | Scoring incomplete due to time constraint | QUEUE_FOR_SCORING or FALLBACK_TO_PRECOMPUTED |

```yaml
validity_status: "TIMEOUT_SUSPENDED"
timeout_suspended_trigger:
  time_budget_ms_declared: [integer]
  time_elapsed_ms: [integer]
  scoring_progress_pct: [float]   # fraction of scoring pipeline completed before timeout
  axes_scored_before_timeout: [list of axis symbols]
  axes_unscored: [list of axis symbols]
  fallback_action: "QUEUE_FOR_SCORING" | "FALLBACK_TO_PRECOMPUTED" | "ABORT"
  fallback_ev: [float | null]     # pre-computed EV if FALLBACK_TO_PRECOMPUTED; null otherwise
  timeout_sentinel: true          # always true for TIMEOUT_SUSPENDED — distinguishing marker
```

**CGP routing for TIMEOUT_SUSPENDED:**

```
QUEUE_FOR_SCORING: Execute the artifact's operation in a queued, non-real-time slot.
                   Do not block. Log TIMEOUT_SUSPENDED with queue entry timestamp.

FALLBACK_TO_PRECOMPUTED: Use fallback_ev if available. Route on fallback_ev using standard
                          validity thresholds. Log fallback_ev_used = true.
                          Fallback EV must be from a prior scoring run within the active
                          SCC certification window (§30.2). An expired or stale fallback_ev
                          is not permitted without HUMAN_REVIEW escalation.

ABORT: Do not execute. Log TIMEOUT_SUSPENDED. Route to HUMAN_REVIEW.
```

**Note for hard real-time systems:** FSVE full scoring is not designed for sub-100ms hard real-time operation. For hard real-time systems, pre-compute ScoreTensors in non-real-time windows and reference them at execution time via the SCC window.

**Override path for TIMEOUT_SUSPENDED:** A pre-approved emergency override may be used when:
- Cq > 0.9 (catastrophic-consequence context)
- A FALLBACK_TO_PRECOMPUTED EV is available from a valid SCC window
- The fallback_ev >= the Cq-adjusted VALID threshold for this Cq value (FSVE §25.2)
- The override is logged in override_log per FSVE §21.3 with `cq_risk_acceptance` declared

This override applies to TIMEOUT_SUSPENDED only. It does not apply to SUSPENDED_URGENT.

### §EXT-1.5 Risk Product Mode

**Purpose:** Computes a risk product (likelihood × severity) alongside the FSVE score for institutional risk management consumers.

**Activation:** `risk_product` block present in ScoreTensor.

**Governance:** Informational only. Does not modify EV or validity_status.

```yaml
risk_product:
  likelihood: [0.0-1.0]            # probability of the scored system's failure mode occurring
  severity: [0.0-1.0]              # normalized consequence severity
  risk_score: [float]              # likelihood × severity
  risk_threshold: [float]          # consumer-declared acceptable ceiling
  risk_acceptable: [boolean]       # risk_score <= risk_threshold
  risk_threshold_justification: [string]  # how the threshold was set
```

When `risk_acceptable = false`: log for human review. No automated validity status change. The FSVE EV and the risk product are two independent lenses on the same artifact — neither overrides the other.

**Relationship to Cq:** Cq (consequence severity, FSVE §25) and `severity` here serve different purposes. Cq governs validity threshold adjustment at scoring time. `severity` here is a consumer-declared risk input for post-scoring risk management. They may use the same underlying severity scale but are not required to match.

---

## §EXT-2 — Aviation Conformance Block

**Status:** PROVISIONAL — NBP-AVIATION-01 requires ≥10 FCL entries from aviation deployments. CF on axis mapping: [R] CF:40 (architectural judgment). Transfer coefficients: [S] CF:25 (provisional, unvalidated).

**Domain bridge note:** Aviation RNP (Required Navigation Performance) properties share structural analogies with FSVE axes — accuracy maps conceptually to evidence quality (E), integrity maps to assumption explicitness (A), continuity maps to constraint stability (C), availability maps to model coherence (M). This mapping is not empirically validated. The mapping must be processed through the FSVE Transfer Coefficient framework (FSVE §26) before producing axis scores. Direct numeric transfer (rnp_accuracy → E = rnp_accuracy) without transfer coefficient application is non-compliant.

**Provisional transfer coefficients (aviation → FSVE):**

| RNP Property | Target FSVE Axis | Provisional Transfer Coefficient | Tag |
|---|---|---|---|
| rnp_accuracy | E (Evidence Strength) | T = 0.85 | [S] CF:25 |
| rnp_integrity | A (Assumption Explicitness) | T = 0.80 | [S] CF:25 |
| rnp_continuity | C (Constraint Stability) | T = 0.88 | [S] CF:25 |
| rnp_availability | M (Model Coherence) | T = 0.75 | [S] CF:25 |

**Axis score computation:**

```
axis_score = T_{aviation→FSVE} × rnp_property_value

Example: rnp_accuracy = 0.98 → E = 0.85 × 0.98 = 0.833
         rnp_integrity = 0.999 → A = 0.80 × 0.999 = 0.799
         rnp_continuity = 0.9999 → C = 0.88 × 0.9999 = 0.8799
         rnp_availability = 0.999 → M = 0.75 × 0.999 = 0.749

All resulting axis scores carry measurement_class = EVALUATIVE
  (RNP values are direct measurements from certified avionics systems).
Transfer coefficient values carry measurement_class = INFERENTIAL (+0.20 uncertainty_mass)
  until empirically calibrated per Appendix E of FSVE v4.2 core.
```

**Governance note:** All aviation deployments are treated as Cq ≥ 0.8 (physical injury / legal liability). Second independent run is required per FSVE §25.2.

**Constitutional note:** Aviation deployments must include a Law 6 compliance statement (Anti-Weaponization Directive, Eight Laws of Robotics) in ScoreTensor.assumptions. Law 6 applies to any deployment where scoring errors could directly cause physical harm.

```yaml
aviation_conformance:
  rnp_accuracy: [0.0-1.0]          # raw RNP accuracy value from avionics system
  rnp_integrity: [0.0-1.0]
  rnp_continuity: [0.0-1.0]
  rnp_availability: [0.0-1.0]
  transfer_coefficients_applied: true          # hard field — must be true for compliant use
  transfer_coefficient_version: "PROVISIONAL_V2.0"
  mapped_FSVE_axes:
    E: [float]   # T_accuracy × rnp_accuracy
    A: [float]   # T_integrity × rnp_integrity
    C: [float]   # T_continuity × rnp_continuity
    M: [float]   # T_availability × rnp_availability
  provisional: true
  fcl_entries_from_aviation: [integer]    # live counter; increment per aviation FCL entry
  law6_compliance_declared: [boolean]
  second_run_required: true               # always true for aviation; Cq ≥ 0.8 auto-applies
  second_run_independence_classification: "INDEPENDENT_SENSOR_SOURCE" |
    "DIFFERENT_TIME_WINDOW" | "DIFFERENT_ESTIMATION_METHOD" | "DECLARED_NON_INDEPENDENT"
  second_run_score_tensor_id: [UUID | null]
```

**Calibration trigger:** When `fcl_entries_from_aviation` reaches 10, the transfer coefficient assessment must be re-run. At 25 entries, promote mapping from [R] to [D] if correlation holds across the calibration dataset per Appendix E of FSVE v4.2 core.

---

## §EXT-3 — Advanced Fused Algorithms

### §EXT-3.1 NASA CARA — Probability of Collision (PoC)

**Conceptual basis:** Integration over a 3D error ellipsoid to compute probability of collision between two space objects.

**Domain bridge note:** CARA's mandate (minimize collision risk in orbital mechanics) shares almost no conceptual overlap with FSVE's core mandate (certify that claims are justified). This extension is included for institutional consumers requiring orbital probability outputs alongside certainty scores. It does not bridge the conceptual gap — it places two independent outputs in the same ScoreTensor with declared independence.

**Activation:** `scoring_mode = "cara"`

**Automatic governance:** All CARA runs are treated as Cq ≥ 0.9. `second_run_required = true` fires automatically. No exceptions.

**Second run independence requirement:** The second independent run for CARA must use one of the following independence methods. IDENTICAL_DATA re-runs do not satisfy the requirement:

| Independence Method | Satisfies Requirement | Description |
|---|---|---|
| INDEPENDENT_SENSOR_SOURCE | Yes | Different tracking station or sensor system |
| DIFFERENT_TIME_WINDOW | Yes | Covariance data from a different epoch |
| DIFFERENT_COVARIANCE_METHOD | Yes | Different estimation algorithm applied to same observation set |
| INDEPENDENT_AGENCY_RUN | Yes | Run performed by a separate certified agency |
| IDENTICAL_DATA_RERUN | No | Same data, same algorithm — provides zero additional epistemic value |

```yaml
cara_input:
  position_mean: [x, y, z]         # metres, in RTN frame
  position_covariance: [[s11, s12, s13], [s21, s22, s23], [s31, s32, s33]]
  relative_velocity: [vx, vy, vz]  # m/s
  hard_body_radius: [float]        # metres

cara_output:
  collision_probability: [float]   # dimensionless probability [0, 1]
  collision_probability_threshold: [float]   # mission-declared acceptable ceiling
  safety_status: "SAFE" | "CAUTION" | "ALERT" | "CRITICAL"
    # SAFE: collision_probability < 1e-5
    # CAUTION: 1e-5 <= collision_probability < 1e-4
    # ALERT: 1e-4 <= collision_probability < 1e-3
    # CRITICAL: collision_probability >= 1e-3
  safety_status_governs_cara: true   # safety_status is the operational signal for collision risk
  cara_validity: [VALID | DEGRADED | SUSPENDED]  # from FSVE EV — epistemic signal only
  cara_cq_override: true            # Cq = 0.95 applied automatically for all CARA runs
  second_run_completed: [boolean]
  second_run_independence_method: [string from table above]
  second_run_score_tensor_id: [UUID | null]
```

**Dual-signal architecture:** `safety_status` is the operational signal governing orbital safety decisions. `cara_validity` is the epistemic signal governing the certainty of the scoring inputs. Both are required. A system may be `safety_status: SAFE` while `cara_validity: DEGRADED` if the input covariance data is poorly characterized — the safety decision is based on imprecise inputs, which is itself a risk that must be surfaced to the operator.

### §EXT-3.2 Cochrane URSE — Automated GRADE Scoring

**Conceptual basis:** Cochrane's GRADE approach provides structured study quality assessment. URSE derives E_GRADE and E_enhance automatically from structured study metadata, eliminating manual GRADE rubric scoring for standard study types.

**Activation:** `scoring_mode = "urse"`

**Reference implementation requirement:** All URSE implementations must produce identical E_GRADE outputs from identical `urse_input` blocks. The derivation table in §EXT-3.2.1 is the authoritative specification. Any implementation producing different results has a defect, not a valid interpretation.

**Human override permitted:** The evaluator may override any URSE-derived score with documented rationale (minimum 50 characters). Override is logged in `override_log` per FSVE §21.3. Override does not negate the URSE run — both the URSE-derived value and the override are recorded.

#### §EXT-3.2.1 URSE Derivation Table — Complete Specification

**Required input metadata:**

```yaml
urse_input:
  study_type: "RCT" | "observational" | "expert_panel" | "case_series"
  sample_size: [integer]
  blinding: "double" | "single" | "none" | "not_applicable"
  allocation_concealment: [boolean]
  loss_to_followup_pct: [float, 0.0–1.0]
  pre_registered: [boolean]
  open_data: [boolean]
  convergent_methodology: [boolean]
  independent_replication: [boolean]
  dose_response_relationship: [boolean]
  effect_size: [float | null]    # standardised effect size; null if not reported
```

**Step 1 — risk_of_bias score:**

Base risk_of_bias by study_type:

| study_type | risk_of_bias_base |
|---|---|
| RCT | 0.05 |
| observational | 0.20 |
| expert_panel | 0.25 |
| case_series | 0.30 |

Adjustments:

| Condition | Adjustment |
|---|---|
| blinding = "double" | −0.05 |
| blinding = "single" | 0.00 |
| blinding = "none" | +0.05 |
| blinding = "not_applicable" | 0.00 |
| allocation_concealment = true | −0.05 |
| allocation_concealment = false | +0.05 |

```
risk_of_bias_score = clamp(risk_of_bias_base + blinding_adj + allocation_adj, 0.0, 0.30)
```

**Step 2 — imprecision score:**

Base imprecision by sample_size:

| sample_size | imprecision_base |
|---|---|
| ≥ 1000 | 0.00 |
| 500–999 | 0.05 |
| 100–499 | 0.10 |
| 50–99 | 0.15 |
| < 50 | 0.20 |

Attrition adjustment from loss_to_followup_pct:

| loss_to_followup_pct | attrition_adj |
|---|---|
| < 0.05 | 0.00 |
| 0.05–0.10 | +0.05 |
| > 0.10–0.20 | +0.10 |
| > 0.20 | +0.15 |

```
imprecision_score = clamp(imprecision_base + attrition_adj, 0.0, 0.30)
```

**Step 3 — indirectness score:**

```
indirectness_score = 0.00 if pre_registered = true
indirectness_score = 0.05 if pre_registered = false
```

**Step 4 — publication_bias score:**

```
publication_bias_score:
  pre_registered = true → 0.00
  pre_registered = false AND study_type = "RCT" → 0.10
  pre_registered = false AND study_type ≠ "RCT" → 0.15
  clamp to [0.0, 0.20]
```

**Step 5 — inconsistency score:**

```
Single study (sample_size refers to one study): inconsistency_score = 0.00
  Note: inconsistency is not assessable from a single study.
  grade_non_applicable entry required:
    { question: "inconsistency", reason: "single study — inconsistency cannot be assessed" }

Multiple studies (when study records list ≥ 2 entries):
  inconsistency_score is derived from study-type heterogeneity of the collection.
  Use the standard GRADE heterogeneity rubric. When unavailable: declare INFERENTIAL.
```

**Step 6 — upgrade scores:**

```
large_effect:
  effect_size provided AND |effect_size| >= 0.80 (Cohen's d) OR relative_risk >= 2.0:
    large_effect_score = 0.20
  effect_size provided AND |effect_size| < 0.80: large_effect_score = 0.00
  effect_size = null:
    grade_non_applicable entry required:
      { question: "large_effect", reason: "effect_size not reported" }
    large_effect_score = 0.00

dose_response:
  dose_response_relationship = true: dose_response_score = 0.20
  dose_response_relationship = false: dose_response_score = 0.00

confounding:
  study_type = "RCT" AND allocation_concealment = true: confounding_score = 0.15
  otherwise: confounding_score = 0.00
```

**Step 7 — E_GRADE computation:**

```
downgrade_sum = (risk_of_bias_score × 0.25) +
                (inconsistency_score × 0.20) +
                (indirectness_score × 0.20) +
                (imprecision_score × 0.20) +
                (publication_bias_score × 0.15)

upgrade_sum   = (large_effect_score × 0.30) +
                (dose_response_score × 0.20) +
                (confounding_score × 0.20)

base_E = 0.50

E_GRADE = clamp(base_E − downgrade_sum + upgrade_sum, 0.0, 0.67)
```

**Step 8 — E_enhance derivation:**

```
independent_replication = true → +0.10; false → 0.00
pre_registered = true → +0.08; false → 0.00
open_data = true → +0.07; false → 0.00
convergent_methodology = true → +0.08; false → 0.00
convergence_quality: not derivable from study metadata alone
  → 0.00 unless CQi block (§EXT-3.3 or FSVE §33) is separately computed
  → if CQi block present: use CQi result per FSVE §33.3

E_enhance_total = sum of above components (max 0.39, min 0.00)
E = clamp(E_GRADE + E_enhance_total, 0.0, 1.0)
```

**Step 9 — Domain fit and grade_non_applicable:**

```
grade_domain_fit:
  "FULL" if 0–3 grade questions declared non-applicable
  "PARTIAL" if 4+ grade questions declared non-applicable

study_type → typical non-applicable questions:
  RCT: none (all applicable by default)
  observational: confounding upgrade (N/A — confounding is a downgrade risk, not an upgrade signal)
  expert_panel: dose_response, large_effect, confounding upgrades (typically N/A)
  case_series: dose_response, large_effect, confounding upgrades (typically N/A);
               inconsistency if single-case series
```

**Step 10 — Sanity bounds by study_type:**

Computed E_GRADE must fall within these bounds. If it falls outside, flag `URSE_SANITY_BOUND_EXCEEDED` and require manual review:

| study_type | E_GRADE_min | E_GRADE_max |
|---|---|---|
| RCT | 0.30 | 0.67 |
| observational | 0.15 | 0.55 |
| expert_panel | 0.10 | 0.45 |
| case_series | 0.05 | 0.35 |

**URSE output block:**

```yaml
urse_output:
  urse_version: "2.0"
  derivation_table_version: "2.0"    # ties output to this specification
  e_grade_derived: [float]           # computed per §EXT-3.2.1 Step 7
  e_enhance_derived: [float]         # computed per §EXT-3.2.1 Step 8
  e_computed: [float]                # final E = clamp(e_grade + e_enhance, 0, 1)
  grade_domain_fit: "FULL" | "PARTIAL"
  grade_non_applicable: [list of { question: string, reason: string }]
  sanity_bound_exceeded: [boolean]
  sanity_bound_exceeded_detail: [string | null]
  human_override_applied: [boolean]
  human_override_log_id: [UUID | null]
  measurement_class: "EVALUATIVE"   # URSE-derived scores inherit EVALUATIVE from structured rubric
```

### §EXT-3.3 Monte Carlo Dropout for Uq

**Core anchor:** ≥50 samples AND convergence_achieved = true → Uq = 0.85 auto-set (FSVE §24.5).

**Activation:** `monte_carlo_enabled = true`

**Convergence criterion (hardened):**

`convergence_achieved = true` requires all three of the following:

1. `samples >= 50`
2. std_EV at sample N minus std_EV at sample (N − 10) is < 0.005 — stable for a minimum of the last 10 samples, not just flat at the final sample
3. The credible interval width (credible_interval_95[1] − credible_interval_95[0]) is < 0.30

If any condition is false: `convergence_achieved = false`.

When `convergence_achieved = false`:
- Uq is NOT auto-set to 0.85.
- Evaluator scores Uq manually, capped at 0.60 (the "empirical calibration" tier per FSVE §24.1). The full-distribution tier (0.80–1.00) requires a converged empirical distribution — which the failed convergence run did not produce.
- `monte_carlo_convergence_warning: true` is logged and adds +0.10 to uncertainty_mass.

**Repeated non-convergence:** When `convergence_achieved = false` on ≥3 consecutive Monte Carlo runs for the same artifact, flag `SYSTEMATIC_NON_CONVERGENCE`. This is a signal that the scoring surface for this artifact is inherently unstable. Consider §EXT-3.5 chaos detection.

```yaml
monte_carlo:
  mc_version: "2.0"
  samples: [integer]
  mean_EV: [float]
  std_EV: [float]
  credible_interval_95: [lower, upper]
  percentile_10: [float]
  percentile_90: [float]
  std_ev_last10_delta: [float]          # |std_EV@N − std_EV@(N−10)| — convergence check input
  credible_interval_width: [float]      # credible_interval_95[1] - credible_interval_95[0]
  convergence_achieved: [boolean]
  convergence_criteria_met:             # individual criterion results
    samples_sufficient: [boolean]
    std_ev_stable: [boolean]
    interval_narrow: [boolean]
  monte_carlo_convergence_warning: [boolean]
  systematic_non_convergence: [boolean]
  uq_auto_set: [boolean]               # true only when convergence_achieved = true
  uq_auto_set_value: [0.85 | null]
```

**Interaction with Lower-Bound Confidence (§EXT-1.2):** When convergence_achieved = true and Cq > 0.6, `credible_interval_95[0]` is the preferred source for `confidence_bound.value`. Set `lower_bound_source: "MONTE_CARLO"`.

**Side-channel exposure note:** The full Monte Carlo distribution (percentile_10, percentile_90, std_EV, credible_interval_95) characterizes the FSVE scoring system's uncertainty surface. In adversarial or competitive contexts, this distribution reveals which claim types produce high uncertainty. Deployers should assess whether full distribution disclosure is appropriate for their operational context.

### §EXT-3.4 Lean/MENTA — Formal Verification Coherence

**Conceptual basis:** Machine-verified mathematical proofs (Lean theorem prover, MENTA verification system) constitute the strongest possible evidence for M-axis claims that fall within the scope of the proof.

**Activation:** `lean_proof_identifier` provided AND `lean_proof_scope` provided AND `lean_relevance_assertion` provided.

**All three fields are required for extension activation.** Providing `lean_proof_identifier` alone does not activate the extension — it logs `LEAN_SCOPE_ABSENT` and M is scored manually.

**M-axis scoring with Lean:**

The proof covers a declared scope of claims. M is a weighted composite of proof-covered and manually-scored components:

```
If lean_proof_scope = "SPECIFIC_CLAIMS":
  proof_claim_fraction = len(proof_covered_claim_ids) / len(all_m_axis_claims)
  M = (proof_claim_fraction × 1.0) + ((1 − proof_claim_fraction) × M_manual)
  where M_manual is the evaluator's standard FSVE M-axis score for non-proof-covered claims

If lean_proof_scope = "ALL_CLAIMS":
  M = 1.0 is permitted
  Requires: lean_relevance_assertion must explicitly declare that the theorem
    proves all M-axis claims (internal logical consistency across ALL claims
    in the artifact). This is a strong claim. It requires a theorem that
    is specifically constructed to address the artifact's claim set,
    not a general mathematical theorem.
  Additionally requires: lean_all_claims_review: true
    A human reviewer must attest that the proof scope covers all M-axis claims.
    Attestation is logged per FSVE §21.3.
```

**Proof resolution protocol:**

1. `lean_proof_identifier` must be a verifiable reference: a Mathlib 4 path, a MENTA theorem ID, or a published proof repository entry.
2. The resolution system must confirm the proof exists and is verified in the referenced proof system. Resolution failure: `lean_resolution_failed = true`; M scored manually.
3. The proof must be current in the referenced library. Deprecated or archived proofs that no longer verify: `lean_proof_deprecated = true`; M scored manually.
4. Proof verification is logged with: library version, verification timestamp, and resolution method.

```yaml
lean_integration:
  lean_version: "2.0"
  lean_proof_identifier: [string]          # e.g., "Mathlib.Analysis.SpecialFunctions.Pow.Real"
  verification_system: "Lean4" | "Lean3" | "MENTA" | "OTHER"
  proof_verified: [boolean]
  proof_resolution_method: "MATHLIB_API" | "LOCAL_CHECKER" | "PUBLISHED_REPOSITORY"
  library_version: [string]                # e.g., "Mathlib4@2026-05-22"
  verification_timestamp: [ISO 8601]
  lean_proof_scope: "SPECIFIC_CLAIMS" | "ALL_CLAIMS"
  proof_covered_claim_ids: [list of claim identifiers | null if scope = ALL_CLAIMS]
  proof_claim_fraction: [float, 0.0–1.0]  # fraction of M-axis claims covered
  lean_relevance_assertion: [string]       # human-attested statement of scope relevance
  m_manual: [float | null]                 # manual M score for non-proof-covered claims
  m_computed: [float]                      # weighted composite M
  lean_all_claims_review: [boolean]        # required true when scope = ALL_CLAIMS
  lean_all_claims_reviewer_id: [UUID | null]
  formal_verification_applied: [boolean]
  lean_resolution_failed: [boolean]
  lean_proof_deprecated: [boolean]
```

**Measurement class:** Lean-set M-axis components carry measurement_class = ENUMERATIVE (verified by formal proof system — countable, deterministic). Manually-scored M-axis components carry their standard measurement class.

**FMIA interaction:** FMIA-G01 applies to the proof_claim_fraction computation. FMIA-G05 applies to the measurement_class declaration on M. A Lean-set M = 1.0 without a declared `lean_relevance_assertion` triggers FMIA-G05 (measurement class undeclared — the proof relevance is the claim that requires a declared basis).

### §EXT-3.5 Logistic Map — Chaos Detection

**Conceptual basis:** The logistic map `x_{n+1} = r × x_n × (1 − x_n)` enters a chaotic regime at r > 3.57. Applied to scoring dynamics: if score trajectories over time exhibit sensitivity to initial conditions that produces positive Lyapunov exponent, the system's certainty claims are structurally unjustifiable.

**Activation:** `chaos_detection_enabled = true` AND `system_fingerprint` provided AND ≥10 historical scoring rounds provided.

**system_fingerprint (required):** A stable identifier for the scoring system being assessed — not the artifact identifier. `system_fingerprint` persists across multiple artifact submissions from the same system. It enables cross-artifact chaos detection.

**Single-artifact chaos detection:**

```
rounds_provided ≥ 10: compute Lyapunov exponent from EV trajectory
positive lyapunov_exponent (> 0.00):
  chaos_detected = true
  forced status: SUSPENDED (validity_status override)
  uncertainty_mass_override: 0.95
  FCL entry required (template in §EXT-3.5.1)
```

**Cross-artifact chaos detection (new in v2.0):**

The scoring infrastructure maintains a `system_fingerprint` registry. For each `system_fingerprint`:

```
SYSTEM_LEVEL_CHAOS_WARNING:
  Trigger: ≥3 artifacts from the same system_fingerprint have chaos_detected = true
    across independent submissions
  Action: system_level_chaos_warning = true in all subsequent ScoreTensors
    from this system_fingerprint
  Action: Route all new artifacts from this system_fingerprint to HUMAN_REVIEW
    regardless of computed EV
  Required: Architectural review of the scored system before chaos_warning can be cleared

HISTORY_FRAGMENTATION_SUSPECTED:
  Trigger: ≥5 artifacts from the same system_fingerprint each have rounds_analysed < 10
    (insufficient history to assess chaos)
  Action: history_fragmentation_suspected = true
  Action: new artifacts from this system_fingerprint carry +0.10 uncertainty_mass
    until ≥1 artifact from the fingerprint accumulates ≥10 rounds
  Rationale: A scoring history that is systematically fragmented prevents chaos detection.
    The fragmentation pattern is itself a signal.
```

**Note:** Chaotic scoring dynamics are a structural architectural finding about the scored system's stability — not a numerical accident. FCL entry required when chaos is detected. If an FCL entry is not filed within 30 days of detection: `contamination_flag = CHAOS_FCL_MISSING` is logged on the next ScoreTensor from the same system_fingerprint.

```yaml
chaos_detection:
  cd_version: "2.0"
  system_fingerprint: [string]            # stable identifier for the scored system
  rounds_analysed: [integer]
  ev_trajectory: [list of floats]         # EV values per round in chronological order
  lyapunov_exponent: [float]              # positive = chaotic; negative = stable
  chaos_detected: [boolean]
  forced_status: ["SUSPENDED" | null]
  uncertainty_mass_override: [0.95 | null]
  fcl_entry_required: [boolean]           # always true when chaos_detected
  fcl_entry_filed: [boolean]
  fcl_entry_case_id: [string | null]
  system_level_chaos_warning: [boolean]
  history_fragmentation_suspected: [boolean]
```

#### §EXT-3.5.1 FCL Entry Template for Chaos Events

When chaos is detected, the FCL entry must include these chaos-specific fields in addition to the standard FCL entry (FSVE §16):

```yaml
chaos_fcl_extension:
  system_fingerprint: [string]
  lyapunov_exponent_at_detection: [float]
  rounds_at_detection: [integer]
  ev_trajectory_at_detection: [list of floats]
  chaos_source_hypothesis: [string]     # evaluator's hypothesis about what drives the instability
  architectural_review_required: [boolean]
  architectural_review_completed: [boolean]
  architectural_review_reference: [string | null]
```

### §EXT-3.6 Kalman Filter — Sensor Fusion

**Conceptual basis:** When multiple genuinely independent EV measurements exist, Kalman fusion produces an optimal estimate weighting each measurement by its reliability. The optimality claim holds only when the statistical independence and process noise assumptions are met.

**Activation:** `kalman_enabled = true` AND ≥2 measurement sources provided AND all sources carry `source_independence_classification`.

**Independence verification (required):**

Each Kalman input source must carry a declared independence classification. SAME_EVALUATOR sources do not satisfy the ≥2 independent sources requirement — two rounds by the same evaluator on the same artifact share evaluator bias, domain calibration assumptions, and FSVE axis weights. They are not statistically independent measurements.

| Independence Classification | Satisfies ≥2 Requirement | Description |
|---|---|---|
| EXTERNAL | Yes | Different evaluator or evaluation team, arm's-length relationship |
| INTERNAL_BLIND | Yes | Same organization, evaluators blind to each other's scores |
| SAME_EVALUATOR | No | Same evaluator, multiple rounds — correlated by design |

If no valid pair of EXTERNAL or INTERNAL_BLIND sources exists: Kalman fusion is blocked. `kalman_blocked_reason: "INSUFFICIENT_INDEPENDENT_SOURCES"`. Standard FSVE EV governs.

**Process noise (required):**

The Kalman filter requires both measurement noise (R — noise in each observation) and process noise (Q — noise in the transition model itself). Without a declared process noise, the filter's Kalman gain approaches zero over multiple rounds, causing it to ignore new evidence.

```
Minimum declared process_noise: 0.01 [S] CF:35 — provisional
Rationale: A scoring system's true EV can change as evidence accumulates or decays
           (Law 5). A non-zero process_noise encodes the belief that the system being
           scored may genuinely change between rounds. Zero process_noise is an implicit
           assertion that the scored system never changes — which is epistemically
           unjustified for any real-world system.

If process_noise is absent: log KALMAN_PROCESS_NOISE_ABSENT (+0.05 uncertainty_mass)
  and use provisional default: process_noise = 0.02
```

**Full output schema:**

```yaml
kalman_fusion:
  kf_version: "2.0"
  sources:
    - source_id: [string]
      ev_value: [float]
      measurement_noise: [float]         # variance of this measurement's error
      source_independence_classification: "EXTERNAL" | "INTERNAL_BLIND" | "SAME_EVALUATOR"
      evaluator_id: [identifier]
      evaluation_timestamp: [ISO 8601]
  process_noise: [float]                 # Q — required; minimum 0.01
  prediction_EV: [float]                 # prior estimate (from previous round or initial prior)
  fused_EV: [float | null]               # null if fusion blocked
  fused_uncertainty: [float | null]      # posterior variance from Kalman update
  governs_validity: [boolean]            # true when Kalman active and laundering_flag = false
  laundering_flag: [boolean]
  laundering_gap: [float | null]         # actual gap when laundering_flag = true
  governing_ev: [float]                  # the EV that governs validity_status
  kalman_convergence_failed: [boolean]
  kalman_blocked_reason: [string | null]
  kalman_divergence_cause: [string | null]  # required when laundering_flag = true
  kalman_process_noise_absent: [boolean]
```

#### §EXT-3.6.1 Kalman Conflict Resolution Protocol

**Rule 1 — Kalman governs when active and valid.**
`fused_EV` replaces main FSVE EV for `validity_status` determination when:
- `kalman_enabled = true`
- ≥2 sources with EXTERNAL or INTERNAL_BLIND classification are provided
- `laundering_flag = false`
- `kalman_convergence_failed = false`

When these conditions hold: `governing_ev = fused_EV`. `validity_source = "KALMAN"`.

**Rule 2 — Anti-laundering ceiling.**
If `fused_EV` exceeds main EV by more than 0.15:

```yaml
laundering_flag: true
laundering_gap: [actual gap value]
governing_ev: [main EV — not fused_EV]
```

When `laundering_flag = true`: main EV governs. `fused_EV` is informational. Human review required before any override. `kalman_divergence_cause` is required — the evaluator must declare why the gap exists. If `kalman_divergence_cause` is absent: `contamination_flag = KALMAN_LAUNDERING_UNDECLARED` — severity HIGH.

This threshold is provisional [S] CF:40 per NBP-KALMAN-01. FCL accumulation in multi-source Kalman deployments is required to validate the 0.15 threshold. Treat Kalman fusion output as [R] in all certification claims until then.

**Known limitation:** Epistemically correlated sources that appear structurally independent can produce `fused_EV > main_EV` by up to 0.15 without triggering `laundering_flag`. This is a declared open risk. FCL accumulation is the path to quantifying its frequency. Until calibrated: treat all Kalman-fused results as [R], not [D], in FCL evidence claims.

**Rule 3 — Failure fallback.**
If `kalman_convergence_failed = true`: main EV governs. `fused_EV = null`. `validity_source = "EV"`.

---

## §EXT-4 — Additional Extensions

### §EXT-4.1 Percentile Scoring Mode

**Activation:** `scoring_mode = "percentile"` AND `reference_population` provided AND `reference_population_min_EV` provided.

**Purpose:** Rescales EV relative to a reference distribution of historical scores in the same domain. Informational by default.

**Reference population quality floor (new in v2.0):**

```
reference_population_min_EV >= 0.40 is required for use_percentile_for_validity = true.

If reference_population_min_EV < 0.40:
  use_percentile_for_validity is forced false regardless of caller declaration.
  log: reference_population_below_floor = true
  log: contamination_flag = REFERENCE_POPULATION_BELOW_FLOOR — severity HIGH
  Rationale: A reference population where the minimum EV falls below the SUSPENDED
             threshold (0.40) is populated with systematically invalid scorers.
             Using such a population to determine validity inverts the FSVE
             validity framework.
```

**Version homogeneity requirement:**

```
reference_population_fsve_version_min: declared minimum FSVE version in the reference population

If reference_population_fsve_version_min < "4.0":
  reference_population_mixed_versions = true
  use_percentile_for_validity is forced false
  log: contamination_flag = REFERENCE_POPULATION_VERSION_MIXED — severity MEDIUM
  Rationale: v3.x E-axis scores (direct scoring) are not comparable to v4.0+ E-axis scores
             (GRADE + E_enhance). Percentile comparison across this boundary is invalid.
```

**Reference population options:** `"domain_last_1000"`, `"domain_all_time"`, `"custom"`.

```yaml
percentile_scoring:
  ps_version: "2.0"
  percentile: [float]
  reference_population: [string]
  reference_count: [integer]
  reference_min_EV: [float]                      # required; governs quality floor
  reference_max_EV: [float]
  reference_mean_EV: [float]
  reference_population_fsve_version_min: [string] # minimum FSVE version in reference population
  reference_population_mixed_versions: [boolean]
  reference_population_below_floor: [boolean]
  use_percentile_for_validity: [boolean]           # may be forced false by quality floor
  percentile_validity_forced_false_reason: [string | null]
  validity_status_from_percentile: [VALID | DEGRADED | SUSPENDED | null]  # null if forced false
```

When `use_percentile_for_validity = true` is permitted (floor and version checks pass):

- VALID: percentile ≥ 70
- DEGRADED: percentile ≥ 40
- SUSPENDED: percentile < 40
- `validity_source = "PERCENTILE"`
- CGP routing carries one additional tier of caution per §EXT-0.5

**Cq interaction:** When `use_percentile_for_validity = true`, Cq-adjusted thresholds (FSVE §25.2) are applied to the percentile score rather than to EV: adjusted_VALID_threshold maps percentile ≥ (70 + 30×Cq) for Cq ≤ 0.80.

### §EXT-4.2 Distribution-Aware Scoring

**Activation:** `batch_scoring = true`

**Purpose:** Scores a batch of outputs using both mean EV and variance. A system with high average EV but high variance is less reliable than one with the same mean and low variance.

**Formula clarification (v2.0):**

```
batch_score = mean_EV − standard_deviation_EV

Equivalently:
batch_score = mean_EV − sqrt(variance_EV)

These are identical. The formula uses standard deviation — NOT variance directly.
Applying variance directly (mean_EV − variance_EV) is an implementation error.
The test vector below provides the canonical reference for implementation validation.
```

**Test vector (canonical reference implementation):**

```
Input:
  individual_scores: [0.82, 0.79, 0.68, 0.91, 0.55, 0.74, 0.80, 0.62, 0.78, 0.71]
  n = 10

Correct computation:
  mean_EV = (0.82+0.79+0.68+0.91+0.55+0.74+0.80+0.62+0.78+0.71) / 10 = 7.40 / 10 = 0.740
  variance_EV = sum((xi - mean)^2) / n
    deviations_sq: [0.0064, 0.0025, 0.0036, 0.0289, 0.0361, 0.0000, 0.0036, 0.0144, 0.0016, 0.0081]
    variance_EV = 0.1052 / 10 = 0.01052
  standard_deviation_EV = sqrt(0.01052) = 0.10257 ≈ 0.103 (3 d.p.)
  batch_score = 0.740 − 0.103 = 0.637
  batch_validity: DEGRADED (0.637 is in [0.40, 0.70))

Note: Earlier documentation showed a different test vector. This test vector
  is the canonical reference for v2.0. Any implementation that does not
  reproduce batch_score ≈ 0.637 (within floating-point tolerance) has a defect.
```

```yaml
batch_metadata:
  bm_version: "2.0"
  batch_size: [integer]
  mean_EV: [float]
  variance_EV: [float]             # σ² — included for completeness; NOT used directly in formula
  standard_deviation_EV: [float]   # σ = sqrt(variance_EV) — this is what enters the formula
  batch_score: [float]             # = mean_EV − standard_deviation_EV
  batch_validity: "VALID" | "DEGRADED" | "SUSPENDED"
  individual_scores: [list of floats]
```

**Threshold interaction with Cq:** When Cq is declared, apply §25.2 Cq-adjusted thresholds to `batch_score`. `validity_source = "BATCH"`.

---

## §EXT-5 — Deferred Concepts

The following concepts are architecturally sound in direction but cannot be responsibly specified without data that does not yet exist. They are documented here to preserve the reasoning and prevent premature specification.

### §EXT-5.1 IRT-Inspired: Difficulty-Normalised Explanatory Depth

**Conceptual basis:** Item Response Theory (IRT) models the relationship between a latent trait (understanding, reliability) and observable responses, accounting for item difficulty. Applied to FSVE: explanatory depth scores normalised against domain difficulty — a strong explanation in a high-difficulty domain scores higher than the same explanation in a low-difficulty domain.

**Target axis:** X-axis (Explanatory Depth) normalised by domain difficulty factor.

**Deferral reason:** Domain difficulty calibration requires 500 FCL entries with documented domain difficulty assessments. The FCL Accumulation Program (§EXT-8) provides the collection instrument for this data.

**Domain difficulty field in FCL:** All FCL entries collected under FSVE-EXTENSIONS v2.0 must include the `domain_difficulty_assessment` field per §EXT-8. This is the accumulation mechanism for IRT specification readiness.

**Status:** [R] CF:30. Not specified. Not deployable. Specification begins when FCL accumulation reaches 500 entries with domain difficulty data.

### §EXT-5.2 CVR-Inspired: Sequential Coherence Detection

**Conceptual basis:** Content Validity Ratio (CVR, Lawshe 1975) measures inter-rater agreement on whether a test item is essential to a construct. Applied to FSVE: sequential coherence across a response's passage structure — whether each segment is essential to the response's central claim.

**Domain bridge gap — decomposed (v2.0):**

The bridge gap has three independent sub-problems, each requiring its own resolution before specification can proceed:

**Sub-problem 1 — Construct operationalisation:**
CVR assumes a defined construct with explicit criteria. FSVE's "central claim" construct varies per artifact. Resolution requirement: a published operationalisation of "central claim" as a measurable construct — a formal definition that applies uniformly across FSVE-scored artifacts. Resolution test: two evaluators apply the operationalisation to the same artifact and agree on central claim identification ≥80% of the time across ≥30 artifact pairs.

**Sub-problem 2 — Rater specification:**
CVR requires raters trained on the construct. FSVE has no pre-trained rater pool. Resolution requirement: a minimum rater qualification specification — what training, demonstrated accuracy, and calibration testing qualifies a rater for sequential coherence assessment. Resolution test: qualified raters produce CVR estimates within ±0.10 of each other on a standardised calibration artifact set (≥20 artifacts).

**Sub-problem 3 — Essential threshold adaptation:**
CVR uses n-based tables (Lawshe 1975) that are specific to the clinical scale validation context. FSVE requires its own threshold table. Resolution requirement: a threshold derivation adapted to FSVE's domain-agnostic context, calibrated against FCL outcomes. Resolution test: the adapted threshold correctly predicts FCL validity outcomes at ≥75% accuracy across ≥30 FCL entries.

**Status:** [?] — unverified bridge. Not specified. Not deployable. Each sub-problem has an independent resolution condition. All three must be resolved before specification begins.

---

## §EXT-6 — ADA Red-Team Round Schedule

The following rounds are declared for FSVE-EXTENSIONS v2.0. No rounds have been completed. This table reflects the declared schedule. Round completion, verdicts, and resolutions will be documented here as they occur.

| Round | Extension | Scope | Status | Resolution |
|---|---|---|---|---|
| EXT-R1 | §EXT-3.2 URSE | Derivation table arithmetic — all 10 steps, edge cases, sanity bounds | PENDING | — |
| EXT-R2 | §EXT-3.4 Lean | Relevance gate completeness — can an irrelevant proof inflate M? | PENDING | — |
| EXT-R3 | §EXT-3.6 Kalman | Independence verification + process noise — can same-evaluator sources activate? | PENDING | — |
| EXT-R4 | §EXT-4.1 Percentile | Reference population quality floor — laundering path verification | PENDING | — |
| EXT-R5 | §EXT-1.3/§EXT-1.4 | SUSPENDED_URGENT vs. TIMEOUT_SUSPENDED — CGP routing separation | PENDING | — |
| EXT-R6 | §EXT-3.5 Chaos | Cross-artifact detection — history fragmentation bypass test | PENDING | — |
| EXT-R7 | §EXT-3.3 Monte Carlo | Convergence hardening — oscillation-then-plateau false convergence test | PENDING | — |
| EXT-R8 | §EXT-2 Aviation | Transfer coefficient arithmetic — all four axis computations | PENDING | — |
| EXT-R9 | §EXT-9 | Extension interaction matrix — co-activation conflict resolution | PENDING | — |
| EXT-R10 | §EXT-0.4 | Human judgment floor — automation fraction > 0.60 trigger verification | PENDING | — |
| EXT-R11 | §EXT-3.1 CARA | Second run independence — IDENTICAL_DATA_RERUN blocking test | PENDING | — |
| EXT-R12 | §EXT-3.2 URSE | Domain fit and grade_non_applicable logic for all study_types | PENDING | — |

Round completion criteria: Each round follows the FSVE ADA Red-Team round format — scope declaration, finding, verdict (PASS / CONDITIONAL PASS / FAIL), and resolution documentation. CONDITIONAL PASS requires a named resolution entry before the round is closed. FAIL is a FMIA-F3 event (new failure mode discovered, version increment required).

**M-MODERATE promotion gate:** An extension may be promoted from M-NASCENT to M-MODERATE when its two most directly relevant ADA rounds (above) achieve PASS or CONDITIONAL PASS with resolutions documented.

---

## §EXT-7 — Validity Source Declaration Protocol

### §EXT-7.1 Protocol Summary

Every ScoreTensor produced under FSVE-EXTENSIONS v2.0 carries `validity_source` (§EXT-0.5) and routes through the following CGP table modification:

```
Standard CGP action (FSVE §21.1) applies for validity_source = "EV".

For validity_source ≠ "EV": apply the modifier from §EXT-0.5 before routing.

Modifier application:
  One tier of caution: PROCEED → PROCEED_WITH_MONITORING
                       PROCEED_WITH_MONITORING → PROCEED_WITH_WARNING
                       PROCEED_WITH_WARNING → HUMAN_REVIEW
                       HUMAN_REVIEW → BLOCK (no escalation beyond BLOCK)
```

### §EXT-7.2 Downstream Consumer Requirements

A consuming system that routes on `validity_status` alone without checking `validity_source` is non-compliant with this specification. Compliant consumers must:

1. Read `validity_source` before applying the CGP action table.
2. Apply the §EXT-0.5 modifier when `validity_source ≠ "EV"`.
3. Surface `validity_source` to any downstream system that receives the CGP action.

Failure to surface `validity_source` to downstream systems carries `contamination_flag = VALIDITY_SOURCE_NOT_PROPAGATED` on the consuming system's own ScoreTensor.

### §EXT-7.3 Audit Trail Requirement

All ScoreTensors must log the chain of `validity_source` values through any multi-step processing pipeline. If a ScoreTensor is consumed by a system that produces a derived ScoreTensor, the derived ScoreTensor must declare `parent_validity_source: [value from parent]` in its lineage block.

---

## §EXT-8 — FCL Accumulation Program

### §EXT-8.1 Purpose

All provisional extension parameters — transfer coefficients, Kalman anti-laundering ceiling, Uq auto-set threshold, Lean relevance gate effectiveness, percentile reference floor — require FCL data for promotion from provisional to calibrated. The FCL Accumulation Program provides the collection instruments, counters, and promotion gates.

### §EXT-8.2 Extension FCL Entry Template

All FCL entries filed under FSVE-EXTENSIONS v2.0 must include the following extension-specific block in addition to the standard FSVE §16 FCL template:

```yaml
extension_fcl_block:
  extensions_active_at_scoring: [list of extension IDs]
  domain_difficulty_assessment:
    domain: [string]
    difficulty_score: [0.0-1.0]  # evaluator-declared difficulty; 0 = trivial, 1 = maximum
    difficulty_basis: [string]   # how difficulty was assessed; minimum 20 characters
    difficulty_declaration_class: "EVALUATIVE" | "INFERENTIAL"
  urse_active: [boolean]
  urse_e_grade_computed: [float | null]
  lean_active: [boolean]
  lean_proof_scope: [string | null]
  lean_m_computed: [float | null]
  kalman_active: [boolean]
  kalman_fused_ev: [float | null]
  kalman_source_independence: [list of classifications | null]
  percentile_active: [boolean]
  percentile_reference_min_ev: [float | null]
  aviation_active: [boolean]
  aviation_fcl_counter_increment: [boolean]  # set true to increment §EXT-2 aviation counter
  monte_carlo_active: [boolean]
  monte_carlo_convergence_achieved: [boolean | null]
  chaos_detection_active: [boolean]
  chaos_detected: [boolean | null]
```

### §EXT-8.3 Calibration Horizon Dashboard

The following table tracks extension parameter calibration status. This table is updated when FCL entries accumulate to threshold values.

| Parameter | Provisional Value | Calibration Threshold | Current FCL Count | Status |
|---|---|---|---|---|
| Aviation T_{accuracy→E} | 0.85 | 10 aviation FCL entries | 0 | PROVISIONAL |
| Aviation T_{integrity→A} | 0.80 | 10 aviation FCL entries | 0 | PROVISIONAL |
| Aviation T_{continuity→C} | 0.88 | 10 aviation FCL entries | 0 | PROVISIONAL |
| Aviation T_{availability→M} | 0.75 | 10 aviation FCL entries | 0 | PROVISIONAL |
| Kalman anti-laundering ceiling | 0.15 | 20 Kalman FCL entries | 0 | PROVISIONAL |
| Monte Carlo Uq auto-set | 0.85 | 15 Monte Carlo FCL entries | 0 | PROVISIONAL |
| Lean relevance gate effectiveness | — | 10 Lean FCL entries | 0 | UNVALIDATED |
| Percentile reference floor | 0.40 | 20 Percentile FCL entries | 0 | PROVISIONAL |
| IRT specification readiness | — | 500 domain-difficulty FCL entries | 0 | DEFERRED |
| CVR sub-problem 1 resolution | — | 30 rater-agreement pairs | 0 | DEFERRED |
| Transfer matrix (FSVE §26) | [S] CF:35 | 100 pairs per domain pair | 0 | PROVISIONAL |

### §EXT-8.4 Promotion Protocol

When a calibration threshold is reached:

1. Retrieve all FCL entries for the relevant extension with ground truth outcomes available.
2. Compute the provisional parameter's accuracy delta against ground truth.
3. If the provisional value falls within 10% of the empirically calibrated value AND the calibrated value holds across ≥80% of FCL entries: promote to CALIBRATED. Update the calibration horizon dashboard. File a calibration record per FSVE Appendix E.
4. If the provisional value diverges by > 10% from the empirically calibrated value: update the provisional value and log an NBP revision. File the revision in the extension document at next version increment.

---

## §EXT-9 — Extension Interaction Matrix

The following matrix declares the governing rules for all co-activation pairs. Pairs not listed are permitted without restriction unless an implicit conflict emerges from their individual specifications — in which case the conflict must be declared and this matrix updated.

**Legend:** A = Allowed | B = Blocked | C = Conditional (condition stated)

| Extension A | Extension B | Interaction | Governing Rule |
|---|---|---|---|
| §EXT-3.2 URSE | §EXT-3.6 Kalman | A | URSE sets E; Kalman fuses EV from multiple sources. Human judgment floor §EXT-0.4 fires when both active. |
| §EXT-3.2 URSE | §EXT-3.4 Lean | A | URSE sets E; Lean sets M-axis components. No conflict. Automation fraction may trigger human floor. |
| §EXT-3.3 Monte Carlo | §EXT-1.2 Lower-Bound | A | Monte Carlo credible_interval_95[0] preferred source for lower_bound.value when convergence_achieved = true. |
| §EXT-3.3 Monte Carlo | §EXT-3.6 Kalman | C | Monte Carlo provides distribution data. Kalman governs validity_status. No conflict IF Kalman sources are independent of Monte Carlo-producing evaluator. SAME_EVALUATOR Kalman source blocks co-activation benefit. |
| §EXT-3.5 Chaos | §EXT-3.6 Kalman | A | Chaos detection fires on EV trajectory. Kalman governs fused_EV. If chaos_detected = true, SUSPENDED is forced regardless of fused_EV — chaos gate takes priority over Kalman governance. |
| §EXT-3.5 Chaos | §EXT-3.3 Monte Carlo | A | Both analyse EV variance but at different scales. No conflict. SYSTEMATIC_NON_CONVERGENCE from §EXT-3.3 adds signal to §EXT-3.5 analysis. |
| §EXT-4.1 Percentile | §EXT-3.6 Kalman | C | If both active: validity_source is determined by which was activated last in the scoring pipeline. Declare activation order. Only one may govern validity_status. |
| §EXT-4.1 Percentile | §EXT-4.2 Batch | B | Blocked. Both redefine validity_status determination via different mechanisms. Co-activation produces an undefined validity_status. Activate one per scoring run. |
| §EXT-4.2 Batch | §EXT-3.6 Kalman | C | Batch produces batch_score governing validity_status. Kalman produces fused_EV. If both active: batch_score governs validity_status (batch is the wider signal); fused_EV is informational. Declare this explicitly: validity_source = "BATCH". |
| §EXT-2 Aviation | §EXT-3.1 CARA | A | Aviation sets E, A, C, M axes from RNP. CARA computes collision_probability independently. Both contribute to the same ScoreTensor. safety_status (from CARA) and fsve_validity_status (from FSVE EV on aviation axes) are separate signals. |
| §EXT-2 Aviation | §EXT-3.2 URSE | B | Blocked. Both set E-axis. Aviation sets E from RNP accuracy via transfer coefficient. URSE sets E from study metadata via GRADE. Two competing E derivations produce an undefined E value. Activate one per scoring run. |
| §EXT-3.4 Lean | §EXT-2 Aviation | C | Lean sets M. Aviation sets M from rnp_availability via transfer coefficient. Two competing M derivations conflict. Rule: Lean governs M when lean_proof_verified = true AND lean_proof_scope covers M-axis claims. Otherwise aviation governs M. Declare active M source. |
| §EXT-3.2 URSE | §EXT-3.3 Monte Carlo | A | URSE derives E deterministically. Monte Carlo samples EV distribution stochastically. No conflict — they operate at different abstraction levels. convergence_quality component of E_enhance is 0.00 from URSE alone (CQi not derivable from metadata). Monte Carlo may inform CQi if rounds are structured. |
| Any | Any | C | When automation_fraction > 0.60 (any combination of active extensions): human_review_required = true fires per §EXT-0.4. This applies regardless of individual extension interaction status. |

**Blocked pair enforcement:** When a blocked pair is co-activated, the second activation attempt logs `contamination_flag = BLOCKED_EXTENSION_PAIR_ACTIVE` — severity HIGH. The ScoreTensor carries validity_status = DEGRADED regardless of computed EV until the conflict is resolved.

---

## EXTENSION GOVERNANCE

### NBP Entries Governing Extensions

**NBP-AVIATION-01 (carried from v1.0, updated):**
Claim: The provisional transfer coefficients (T = 0.85, 0.80, 0.88, 0.75) correctly represent the epistemic transfer from RNP properties to FSVE axes.
Claim_Tag: [S] CF:25
Falsification: 10 aviation FCL entries where the provisionally mapped axes score materially differently from what evaluators would score manually, with ground truth corroborating the manual assessment. "Materially differently" = delta > 0.15 on any axis.
NBP_version: 2.0

**NBP-KALMAN-01 (carried, updated):**
Claim: The anti-laundering ceiling of 0.15 (fused_EV − main_EV ≤ 0.15) correctly identifies all materially misleading Kalman fusion events.
Claim_Tag: [S] CF:40
Falsification: 5 FCL cases where fused_EV exceeds main_EV by ≤ 0.15 but ground truth demonstrates the fused value was materially wrong and the main EV was materially correct — showing the ceiling is too permissive.
NBP_version: 2.0

**NBP-URSE-01 (new):**
Claim: The URSE derivation table (§EXT-3.2.1) produces E_GRADE values that correlate with manually scored E_GRADE at r ≥ 0.80 across a validation set of ≥30 study metadata pairs with matched manual scores.
Claim_Tag: [R] CF:35
Falsification: A blind validation study where URSE-derived E_GRADE and manually scored E_GRADE diverge by > 0.15 on ≥25% of cases across a ≥30-case validation set.
NBP_version: 2.0

**NBP-LEAN-01 (new):**
Claim: The relevance gate (lean_proof_scope + lean_relevance_assertion) prevents M-axis inflation from proofs that do not address the artifact's M-axis claims.
Claim_Tag: [R] CF:40
Falsification: A controlled test where an irrelevant Lean proof inflates M by > 0.10 despite the relevance gate, in ≥2 independent reproductions.
NBP_version: 2.0

**NBP-CHAOS-01 (new):**
Claim: The SYSTEM_LEVEL_CHAOS_WARNING threshold of ≥3 chaotic artifacts per system_fingerprint correctly identifies scoring systems with structural instability before they produce FCL-qualifying outputs.
Claim_Tag: [R] CF:35
Falsification: ≥3 FCL entries where a system triggered SYSTEM_LEVEL_CHAOS_WARNING but subsequent ground truth revealed the system was genuinely stable (EV predictions correct at ground truth comparison) — showing the threshold is too sensitive.
NBP_version: 2.0

**NBP-PERCENTILE-01 (new):**
Claim: The reference_population_min_EV ≥ 0.40 floor correctly prevents validity laundering while permitting legitimate use of percentile scoring against quality reference populations.
Claim_Tag: [R] CF:40
Falsification: A case where a reference population with min_EV ≥ 0.40 is used to produce percentile-VALID for an artifact with EV < 0.40, where ground truth confirms the artifact is genuinely below VALID quality — showing the floor is insufficient at 0.40.
NBP_version: 2.0

**NBP-TRANSFER-01 (carried from FSVE core):**
Claim: The transfer coefficient matrix (FSVE §26.2) provisional values correctly represent domain knowledge transfer between paired domains.
Claim_Tag: [S] CF:35
Falsification: 100 artifact pairs per domain pair where the transfer-adjusted score diverges from directly scored ground truth by > 0.10 on the target axis.
NBP_version: 2.0

### Extension Activation Flags Summary

| Extension | Activation Mechanism | Auto-fires | Blocked By |
|---|---|---|---|
| ΔEV (§EXT-1.1) | `delta_ev` field present | No | Prior ScoreTensor inaccessible → delta_ev: null |
| Lower-Bound Confidence (§EXT-1.2) | `confidence_bound` block AND Cq > 0.6 | Yes (when Cq condition met) | Nothing — required when Cq > 0.6 |
| SUSPENDED_URGENT (§EXT-1.3) | EV < 0.40 AND Cq ≥ 0.7 | Yes | Nothing — cannot be suppressed |
| TIMEOUT_SUSPENDED (§EXT-1.4) | time_budget_ms exceeded | Yes | Nothing — fires on timeout |
| Risk Product (§EXT-1.5) | `risk_product` block present | No | Nothing |
| Aviation (§EXT-2) | `aviation_conformance` block present | No | Co-activation with URSE (E-axis conflict) |
| NASA CARA (§EXT-3.1) | `scoring_mode = "cara"` | No | Nothing |
| URSE (§EXT-3.2) | `scoring_mode = "urse"` | No | Co-activation with Aviation (E-axis conflict) |
| Monte Carlo (§EXT-3.3) | `monte_carlo_enabled = true` | No | Nothing |
| Lean/MENTA (§EXT-3.4) | `lean_proof_identifier` + `lean_proof_scope` + `lean_relevance_assertion` present | No | Co-activation with Aviation when both claim M |
| Chaos Detection (§EXT-3.5) | `chaos_detection_enabled = true` AND `system_fingerprint` AND ≥10 rounds | No | Insufficient rounds → blocked |
| Kalman Fusion (§EXT-3.6) | `kalman_enabled = true` AND ≥2 EXTERNAL/INTERNAL_BLIND sources | No | Insufficient independent sources → blocked |
| Percentile (§EXT-4.1) | `scoring_mode = "percentile"` AND `reference_population` AND `reference_population_min_EV` | No | Co-activation with Batch (both redefine validity) |
| Distribution-Aware (§EXT-4.2) | `batch_scoring = true` | No | Co-activation with Percentile |

---

*FSVE-EXTENSIONS v2.0 — Companion Extension Specification*
*Author: Sheldon K. Salmon — AI Reliability Architect*
*Co-Author / Red-Team: ALBEDO — SYNARA Session Architecture*
*Companion To: FSVE v4.2 | Minimum Core Required: FSVE v4.2*
*Version: 2.0 | May 2026*
*Convergence: M-NASCENT — ADA rounds declared in §EXT-6; none completed*
*Deployment Status: PROVISIONAL*
*All blocking diagnostic findings closed. All things move forward.*
*Precision. Reliability. Structural honesty. No overclaiming.*
