# FSVE v4.4 — Foundational Scoring and Validation Engine
## Unified Specification: Epistemic State Machines · Temporal Momentum · Counterfactual Resilience · Topological Contagion · Multi-Perspective Review · Self-Validation · Consumer Guidance Protocol · Evidence Grading · Consequence Governance · Enumeration-Grade Quality Scoring · Survivor Certification · Failure Mode Inhibition Architecture · Coverage Cartography · Execution Trace Architecture

---

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon — AI Reliability Architect |
| **Co-Author / Red-Team** | ALBEDO (SYNARA Session Architecture) |
| **Diagnostic Instrument** | PDE v0.5 (Deep Profile, Full-Scan Red Team) · Fusion Workshop (9-pass adversarial review, 133 raw findings) · TRIAGE v0.9 (structural compression and bedrock analysis) |
| **Date** | v4.4 build date per repository record |
| **Version** | 4.4 |
| **Supersedes** | FSVE v4.3 (May 29, 2026) |
| **Convergence Tag** | M-MODERATE (**unchanged from v4.3, self-assessed** — see §12, §15.5, and the Verifier Separation note below; FCL entries = 0 still, and this build does **not** self-certify to M-STRONG or claim VK closure) |
| **Deployment Status** | **MAJOR RELEASE CANDIDATE — STRUCTURAL CORRECTION + EXECUTION TRACE ADOPTION** |
| **Pending** | **External, fresh-context VK re-run (mandatory — see FSVE-E-002; this build was authored and corrected within a single continuous session and explicitly does not satisfy PROTOCOL's fresh-context certification standard)** · FCL entries ≥ 5 for M-STRONG (see §16, still gated on the Architect ruling described below) · Topology Graph Database Calibration · Architect ruling on the FCL-vs-evidence-row regime question (blocks final closure of §16 and Obligation 1) |
| **Verifier Separation Notice** | This document was built by applying the FSVE v4.3 Fused Findings Dossier (v1.0, 64 findings + 5 enhancements from 133 raw workshop findings) and the TRIAGE v0.9 Compressed Findings Dossier to FSVE v4.3 in a single authoring pass. Per FSVE-E-002 (adopted below, §12), the author, the fix, and the certifier of this document are **not** independently separated in this build. **v4.4 is therefore released as a corrected but self-certified candidate, not as a verified one**, and inherits none of v4.3's disposition beyond what §17's honestly-restated self-assessment below actually supports. |

---

> *"No system may claim certainty it cannot justify."*

> *"A framework does not assert truth. It maps the shape of the tested space — the survivors, the refuted, and the untestable — and seals every step with cryptographic integrity."*
> — RMF v0.6 closing principle, adopted as FSVE second epigraph

> *"Truth is not a point in time; it is a trajectory through the space of evidence. To measure a claim without measuring its velocity, its fragility, and its topology is to mistake a photograph for a living system."*
> — FSVE v4.3 Epistemic State Machine Axiom (Derived via PDE v0.5 RT-05-092 Synthesis)

---

## Major Release Declaration (Applies from v4.3)

v4.3 is a **Major Architectural Release**. It transitions FSVE from a Static Score Governor to a **Dynamic Epistemic State Machine**. This is not an incremental patch; it is a fundamental ontological shift in how epistemic validity is modeled, moving from discrete point-estimates to continuous state-spaces governed by differential mechanics, causal inference, and algebraic topology.

Major release obligations remain binding until each is formally closed:

**Obligation 1 — Dual-Scoring Calibration Ledger (State-Machine vs. Static)** *(v4.4: rewritten — see FSVE-F-005)*
All existing FSVE consumers are required to run both v4.2 (Static) and v4.4 (State-Machine) scoring on the same artifacts for 90 days from v4.3's original release, logging every run to the dedicated `dual_scoring_calibration_ledger` (§16), **not** to the FCL. This is a deliberate change from v4.3: the FCL's ≥6-month ground-truth lag structurally outlives this 90-day window, so no dual-scoring entry could ever have qualified as an FCL entry as originally specified. Tensors tagged `dual_scoring: true` are **exempt from §21.2's VERSION_MISMATCH auto-degradation** for the duration of this obligation, so the v4.2 (static) arm is not penalized simply for being the older version being compared against. The calibration horizon for this ledger is honestly stated as **≥9 months from the first qualifying dual-scored pair** (90-day collection window + the ≥6-month ground-truth lag that genuinely applies once a pair is logged) — this obligation does not close on the 90-day mark; it *begins* the calibration clock that closes roughly nine months later.

**Obligation 2 — Topological Re-Baseline**
Consumers utilizing FSVE for ecosystem-level validation must initialize the Cross-Artifact Validation Topology Engine (CAVTE). Artifacts previously scored in isolation must be ingested into the Graph Database to establish baseline Betti numbers and persistent homology metrics for the evidence network. **v4.4 addition (see FSVE-F-022):** any CAVTE Graph Embedding ID carried forward from before this re-baseline is invalidated by it; carried-forward artifacts must be re-ingested and assigned a new embedding ID, with the prior ID logged as `SUPERSEDED` in `topology_metrics`.

**Obligation 3 — Counterfactual (C-Mode) Backfill**
All artifacts currently holding a VALID status with CRITICAL evidence dependencies must undergo C-Mode shadow scan within 180 days to establish their Fragility Axis (F_x) and Resilience Score (R_s). Failure to do so results in automatic downgrading to `CONDITIONAL_VALID` (now a defined status — see §6). **v4.4 addition (see FSVE-F-036):** if an ADA loop session is version-pinned (§19.2) to a pre-v4.3 FSVE version at the point this obligation's 180-day deadline falls, the deadline is tolled — not silently missed — until the session's next macro-cycle boundary; the toll must be logged in the ADA session record.

**Obligation 4 — Execution Trace Compliance** *(new in v4.4 — adopts FSVE-E-001)*
Every binding rule, gate, threshold, or status value introduced or amended by this document must carry a machine-checkable Execution Trace (§39) before it may be relied upon as BINDING rather than ADVISORY. This obligation applies retroactively to every pre-existing v4.3 mechanism as of this release: any mechanism without a completed trace record (§39.3) is to be treated as ADVISORY (logged, non-blocking) until its trace is completed. See §39 for the full architecture, and the v4.4 changelog below for the trace-completion status of every mechanism this release touches. This is the corrections-only-errata-first, trace-second sequencing both candidate rollout paths (§39.5) agreed on regardless of which one governs the remainder of the rollout.

> **Note:** v4.0 Major Release Obligations regarding 90-day dual-scoring for E-axis GRADE transition and VK re-runs are considered formally closed and absorbed into the v4.3 baseline.

---

## ADA Red-Team Status — All Rounds Complete

All 12 ADA Red-Team rounds completed internally (May 2026, Tier 2 session). All CONDITIONAL PASSes resolved by the v4.1.1 patch set, fully integrated into this document. PDE v0.5 Full-Scan Red Team completed May 29, 2026, driving the v4.3 architectural shift.

| Round | Scope | Verdict | Resolution |
|---|---|---|---|
| 1 | E-axis GRADE formula arithmetic | CONDITIONAL PASS | Appendix B.1 `risk_of_bias` Max corrected; §17-A annotation added |
| 2 | E_enhance ceiling + laundering resistance | CONDITIONAL PASS | FMIA-G15 + G08 amendment + §23.5 laundering note |
| 3 | Uq governance modifier | PASS | No action required |
| 4 | Cq governance modifier + Q4 null floor | CONDITIONAL PASS | Appendix B.2 Q4 structural enforcement; DEGRADED threshold clarified in §25.2 body |
| 5 | Kalman conflict resolution | CONDITIONAL PASS | FMIA-G16 added; activation conditions declared in §EXT-3.6 |
| 6 | Cq Q4 null floor correction verification | PASS | No action required |
| 7 | RQS weight vector + boundary conditions | CONDITIONAL PASS | §29.1 weight rationale added; RC null gate added to §29.2 |
| 8 | SCC transition rules | CONDITIONAL PASS | CONTRADICTED ECR protocol; independence field; subject version tracking |
| 9 | FMIA inhibition completeness | CONDITIONAL PASS | G15 + G16 + G08 amendment; RC null gate; `e_grade_floor_clamped` field |
| 10 | CCP coverage gap × uncertainty_mass | CONDITIONAL PASS | Two-tier coverage fraction (§32.3) |
| 11 | CQi integration + ceiling behavior | CONDITIONAL PASS | Binary/partial language corrected; `e_grade_floor_clamped` field |
| 12 | PPP seal chain integrity | CONDITIONAL PASS | Verification algorithm + two-tier trust declaration (§34.3); concatenation encoding declared |
| PDE-RT | Static Linearity & Temporal Blindness | **CRITICAL GAP** | §3.12 Law 12 (Temporal Momentum) & §7.12 T_m Axis introduced |
| PDE-RT | Fragile Validity (House of Cards) | **CRITICAL GAP** | §3.13 Law 13 (Counterfactual Resilience) & §37 C-Mode Protocol |
| PDE-RT | Isolated Artifact Blindness | **CRITICAL GAP** | §3.14 Law 14 (Topological Contagion) & §36 CAVTE Engine |

---

## Changelog: v4.2 → v4.3 (The Epistemic State Machine Shift)

*Derived from PDE v0.5 Full-Scan Red Team Diagnostic (Domains 1–12, Cross-Domain Synthesis).*

| Item / Gap Identified by PDE v0.5 | Root Cause (v4.2 Limitation) | Resolution in v4.3 | Schema / Architecture Impact |
|---|---|---|---|
| RT-FSVE-01: Static Linearity | FSVE v4.2 scores artifacts as temporal snapshots. It cannot distinguish between organic, slow convergence and rapid, manipulated evidence flooding. | §3.12 Law 12 (Temporal Momentum) & §7.12 T_m Axis introduced. Velocity of validation is now a first-class metric. | `SCHEMA_CHANGE`: `temporal_momentum` block added. FMIA-G17 (Volatility Inhibition) created. |
| RT-FSVE-02: Fragile Validity | v4.2 validates evidence present. It lacks pre-mortem stress testing for evidence absent. Retraction of one CRITICAL paper causes cascading, unmodeled failure. | §3.13 Law 13 (Counterfactual Resilience) & §37 C-Mode Protocol. Introduction of Pearl's do-calculus for epistemic shadow-scoring. | `SCHEMA_CHANGE`: `fragility_axis` (F_x) and `resilience_score` (R_s) added. |
| RT-FSVE-03: Isolated Artifacts | v4.2 validates in a vacuum. Blind to "validation echo chambers" where mutually reinforcing artifacts share a single flawed foundational assumption. | §3.14 Law 14 (Topological Contagion) & §36 Cross-Artifact Validation Topology Engine (CAVTE). Algebraic topology (Betti numbers) applied to evidence graphs. | `ARCHITECTURE`: Graph Database integration. `topology_metrics` block added. |
| RT-FSVE-04: Missing Epistemic Derivatives | No mathematical bedrock for the rate of change of uncertainty or evidence strength over time. | §4.5 Continuous Epistemic Mechanics. Introduction of discrete fractional calculus for T_m and Lipschitz continuity bounds to prevent velocity spoofing. | `FORMULA_CHANGE`: EV computation now integrates over the state-space trajectory. |
| RT-FSVE-05: Absence of HITL Feedback Loop | v4.2 is a closed-loop automated engine. Flagged artifacts have no formal routing for human expert adjudication and model retraining. | §11.6 Human-in-the-Loop (HITL) Module. Formal queue, attestation, and weight-adjustment feedback loop for human reviewers. | `SCHEMA_CHANGE`: `hitl_queue` and `expert_feedback_loop` blocks. |
| RT-FSVE-06: Streaming Data Ingress | v4.2 assumes batch processing. Cannot handle continuous evidence streams (e.g., real-time sensor telemetry, live API monitoring). | §4.6 Streaming Epistemic Ingress. Stateful processing units with rolling EV windows and temporal decay integration. | `ARCHITECTURE`: Stream processing topology defined. |
| RT-FSVE-07: PDE v0.5 Methodology Ambiguity | The diagnostic engine used to audit FSVE lacked formal mathematical specification within the FSVE ecosystem. | §38 PDE v0.5 Isomorphism & Companion Standard. Formal mapping of PDE's 12 domains to FSVE's FMIA and CCP blocks. | `DOCUMENTATION`: Cross-framework verification protocol. |
| RT-FSVE-08: Bias Amplification Vulnerability | v4.2 statistical models susceptible to amplifying biases present in the evidence corpus (mainstream favoritism). | §9.3 Epistemic Fairness & Regularization. Introduction of topological penalty for isolated evidence clusters lacking orthogonal verification. | `FORMULA_CHANGE`: `topology_isolation_penalty` added to Confidence Ceiling. |

---

## Changelog: v4.3 → v4.4 (Structural Correction + Execution Trace Adoption)

*Derived from the FSVE v4.3 Fused Findings Dossier v1.0 (133 raw findings across 3 workshops, fused to 64 findings + 5 enhancements) and the TRIAGE v0.9 Compressed Findings Dossier (structural priority and bedrock-cascade analysis). Every row below cites the fused finding or enhancement ID it resolves; full rationale, evidence, and the original suggested fix are preserved in that dossier and are not repeated here. This is a **structural correction release**: it adds no new EV axes and no new Laws. It adds five new FMIA gates (G19–G23, listed in §31.2), each one closing a specific enforcement gap this dossier already found rather than introducing new normative surface — plus the enum/schema additions required to make existing v4.3 rules resolvable. Per FSVE-E-005's complexity-budget recommendation, no *additional* machinery beyond what closes an already-identified finding is introduced in this release.*

**Verifier Separation caveat (applies to every row below):** every fix in this table was authored, applied, and is being self-certified within the same continuous session, by the same lineage that would otherwise certify it. Per FSVE-E-002, this is exactly the configuration PROTOCOL's fresh-context standard exists to prevent. Nothing in this table should be read as independently verified; it is the corrected candidate text, pending the external VK re-run declared in the header.

| # | Finding(s) Resolved | Category | Change |
|---|---|---|---|
| 1 | FSVE-F-008 | Logical | §17 self-assessment and Appendix C-example both corrected to apply the mandatory L-axis inversion; downstream EV, status, and narrative recomputed in both locations. |
| 2 | FSVE-F-009 | Logical | FMIA-G17's consequence canonicalized to **SUSPENDED** (majority reading + Meta-Law 4 fail-safe) across §3.12, §31.2, §7, §20, §31.3, §2.1, and the §15.5 VK Self-Report template. |
| 3 | FSVE-F-014 | Logical | Temporal Momentum pillar corrected: Lipschitz-bound firing condition rescaled to match its own quotient; `λ_E` registered in ODR-031 with a domain-anchored measurement protocol and a cumulative-volume ceiling; `Δt = 0` guard added; F_x/T_m axis-vs-clamp double-penalty resolved; `T_m_axis` symbol collision resolved (four incompatible uses reduced to one). |
| 4 | FSVE-F-001 | Structural | Real-time / short-half-life incompatibility resolved: high-frequency shadow-scoring ground-truth path added for `Context_Half_Life < 24h`; Law 11 revalidation floor added; decay-driven negative T_m exempted from FMIA-G17. |
| 5 | FSVE-F-021 | Structural | Four T_m-volatility responses (§4.5 filter, §10 Warning, §33.2 CQi-D, §3.12/G17) sequenced into one declared pipeline. |
| 6 | FSVE-F-002 | Structural | Consumer Threshold Re-Derivation Protocol added (§25); Cq override band (0.4, 0.6) closed; Suspension Appeal Protocol restated against the applicable Cq-adjusted threshold; EXT-1.2 fallback added for forced-null `confidence_interval`. |
| 7 | FSVE-F-031 | Enforcement | Topological Appeal made exclusive for topology-triggered suspensions; generic near-threshold appeal no longer available as a bypass. |
| 8 | FSVE-F-011 | Logical | FRAGILE_VALID / FRAGILE_CERTIFIED unreachability resolved: 0.69 EV cap removed; low-EV collision resolved via explicit Meta-Law 4 tie-break; null-F_x default rule added. |
| 9 | FSVE-F-034 | Enforcement | FRAGILE_VALID lineage restriction now enforced via a contamination flag and intake check, not prose alone. |
| 10 | FSVE-F-003 | Structural | PPP seal chain: canonical deterministic serialization for `state_vector_psi_json`; length-prefixed field concatenation for `entry_hash`; CONTRADICTED ECR tracking moved to an external append-only registry so the sealed ScoreTensor is never mutated post-seal. |
| 11 | FSVE-F-004 | Structural | HITL state-lock and CAVTE graph dependency given graceful-degradation paths (`streaming_provisional_valid`, Local Topology Mode) instead of hard, unrecoverable stops. |
| 12 | FSVE-F-006 | Enforcement | `expert_attestation` credential given an issuance/revocation/verification protocol (ODR); HITL threshold adjustments (K, θ_EC) now require second-reviewer sign-off and a public change log. |
| 13 | FSVE-F-005 | Enforcement | Obligation 1 rewritten (see above); `dual_scoring_calibration_ledger` fields added to §16; §21.2 VERSION_MISMATCH exemption added for dual-scoring tensors. |
| 14 | FSVE-F-007, FSVE-E-002 | Enforcement | Three-role separation (builder/verifier/certifier) adopted for VK certification; FSVE's own disposition downgraded to DEGRADED/IDENTIFIED pending FCL ≥ 5 and an external, fresh-context VK; RVS restated over scored items only with an explicit coverage declaration; `rvs_status` added to the consumer-facing block and a degradation row added to CGP (§21.1); §31.5's self-application exception corrected to require external verification of FMIA gate formulas. |
| 15 | FSVE-F-032 | Enforcement | §17 self-scored `T_m_axis`/`F_x_axis` changed from a fabricated 0.80 to `UNMEASURED`, with EV recomputed treating both as null per §7 Step 1. |
| 16 | FSVE-F-013 | Logical | Appendix C-example fully recomputed: R_s canonicalized to the worst-case-counterfactual-EV formula (pending Architect confirmation — see Open Questions, carried in §17-A); `e_grade`/`E` arithmetic corrected; `confidence_interval` type/method corrected to a single consistent construct; terminal status corrected from SUSPENDED to DEGRADED. |
| 17 | FSVE-F-039 | Logical | E_GRADE floor/FRAGILE_EVIDENCE_BASE unreachability resolved (Appendix B.1 downgrade weights re-scoped); FRAGILE_EVIDENCE_BASE added to the contamination-flag taxonomy with a defined penalty; non-clinical GRADE domain-fit downgrade added for ≥4 non-applicable items. |
| 18 | FSVE-F-040 | Logical | Meta-Law 3 / §21.3 override-reason conflict resolved (null reason permitted for a declared `META_LAW_3_HUMAN_OVERRIDE`); Meta-Law 7 / §9.3 scope gap resolved (bridge verification now required for all VALID-claiming artifacts). |
| 19 | FSVE-F-010 | Logical | CAVTE topology triad addressed: signed/typed homology separates contradiction-cycles (routed to new gate FMIA-G21) from echo-chamber cycles; `EPISTEMIC_ROOT_NODE` exemption added for HITL-verified zero-citation originality; Macro-Scale Topological Asymptote added for ecosystem-scale graphs. |
| 20 | FSVE-F-012 | Logical | Lateral Uncertainty Transfer rule added to §26 (Principle 2 compliance); Law 10's UM-reduction capped at the Law 7 ancestor floor. |
| 21 | FSVE-F-015 | Documentation | §17-A restored (previously referenced ~8 times but absent); FCL-vs-evidence-row migration bridge added, with the final regime choice flagged as an open Architect ruling (§16). |
| 22 | FSVE-F-054 | Documentation | §17-A's restored crossing arithmetic corrected to account for the §7 Step 4 noise floor (E ≥ 0.4734, not 0.467). |
| 23 | FSVE-F-053 | Documentation | ODR-023 updated to the actual v4.3/v4.4 five-component CCP formula; §15.1 PASS row corrected; the closing "CCP Weight Discrepancy Note" (which explained but did not fix the drift) removed as superseded. |
| 24 | FSVE-F-055 | Documentation | §30.3 (ECR schema), §34.3 (PPP verification algorithm and two-tier trust conditions), and §34.4 (PPP block field definitions) reproduced directly in v4.4 rather than deferred to superseded v4.2 text. |
| 25 | FSVE-F-056 | Missing Component | `CONDITIONAL_VALID`, `VOID`, and `INVALID_ECOSYSTEM` added to the `validity_status` enum, §20's vocabulary map, and the §21.1 CGP table; a `validates` edge type added to §36.2 for Meta-Law 5 cycle detection. |
| 26 | FSVE-F-057 | Missing Component | `ground_truth_reference`, `evaluator_independence_classification`, and a `downstream_dependencies` field added to the schema; `pde_integration` block added; `hitl_resolution` block added; `topology_metrics`/`fragility_axis` schema duplication resolved to one canonical location each; `primary_evidence_source` edge type added for Law 14. |
| 27 | FSVE-F-016 | Structural | CGP action table and status vocabulary gaps closed: `HITL_PENDING` reachability fixed; `SUSPENDED_URGENT` given a CGP row; `recommended_action` extended to cover `TOPOLOGICALLY_ISOLATED` and `SUSPENDED_URGENT`; `MANDATORY_RERUN` defined as an action; STALE/VALID gloss reconciled with its CGP row. |
| 28 | FSVE-F-017 | Structural | Missing `stated_values_reference` on a Constitutional-Gate-bound or high-Y-axis-claiming artifact now triggers an inhibition rather than the generic null-axis penalty. |
| 29 | FSVE-F-018 | Structural | C-Mode's F_x extended with an Uncertainty Divergence check (new flag: `UNCERTAINTY_FRAGILITY`). |
| 30 | FSVE-F-019 | Structural | Ingress Apophatic Gate added to §4.7 ahead of State Vector updates. |
| 31 | FSVE-F-020 | Structural | `fragility_axis` added to the MVS-Standard v4.3/v4.4 schema requirement, matching the ADA loop's own C-Mode exit condition. |
| 32 | FSVE-F-022 | Structural | See Obligation 2 above. |
| 33 | FSVE-F-023 | Definitional | `w_j` (Law 2), `r_i` (CRS), and state matrices `A`/`B` registered in the ODR with defaults or measurement protocols. |
| 34 | FSVE-F-024 | Definitional | C-Mode baseline formula, divergence quantity, and "Counterfactual Surface"/CRITICAL-node scope unified to one canonical definition each. |
| 35 | FSVE-F-025 | Definitional | ODR-031's `K` domain keys re-mapped onto the actual `domain_classification` enum. |
| 36 | FSVE-F-026 | Definitional | §7 Steps 2–3 clarified: null axes are excluded from both the weighted mean and the bottleneck minimum. |
| 37 | FSVE-F-027 | Definitional | Domain Topology Aggregation Protocol added for the Topological Transfer Penalty's domain-level Betti number requirement. |
| 38 | FSVE-F-028 | Enforcement | Small-population rule added to §9.1 for the Gini laundering check (mirrors §12 bootstrapping); Law 5 "automatic" transitions given a named re-derivation trigger. |
| 39 | FSVE-F-029 | Enforcement | Single-agent ADA masking now requires a checkable masked-input hash; Reviewer Synergy multiplier disabled in single-agent configurations; single-agent IRR substitute (temporal test-retest) added to affected ODR entries. |
| 40 | FSVE-F-030 | Enforcement | Orthogonal Bridge, ARM_LENGTH, C-Mode critical-node criterion, multi-label transfer, and "topologically unreachable" declarations all given verification requirements in place of bare self-attestation. |
| 41 | FSVE-F-033 | Enforcement | §0-A quick check 1 corrected to test `composite_total` (matching FMIA-G14 and FCL eligibility), not `composite_testable`. |
| 42 | FSVE-F-035 | Enforcement | ADA Convergence Gate (§19.3) now requires `validity_status == VALID` (subsuming a topology check) rather than three separate numeric conditions. |
| 43 | FSVE-F-036 | Enforcement | See Obligation 3 above. |
| 44 | FSVE-F-037 | Enforcement | Expiation Protocol added for `OVERRIDE_WITHOUT_PROVENANCE`/`ILLEGAL_OVERRIDE`: documented remediation + N clean generations converts the flag to auditable, non-inhibiting `EXPIATED_ANCESTOR`. |
| 45 | FSVE-F-038 | Enforcement | CC(t) boundary check added as §7 Step 5.5, closing the gap between §5's declared clamp and the EV computation steps. |
| 46 | FSVE-F-041 | Logical | Teleology Score formula corrected for signed similarity inputs (ODR-006 mapping applied); ODR-005/§11.2 fusion-rule conflict resolved (Layer 3 sufficiency restated consistently); Layer 4 given an ODR entry and a declared fallback when unavailable. |
| 47 | FSVE-F-042 | Logical | Floor/ceiling clamps added to F_x, the Risk Exposure contagion multiplier, and the PDE uncertainty-mass injection. |
| 48 | FSVE-F-043 | Logical | CAVTE complexity bound reconciled to O(k³) throughout (Appendix F.4 derivation cited); incremental-homology edge-deletion case (β₂ tracking) explicitly addressed or routed to full recomputation. |
| 49 | FSVE-F-044 | Logical | `p_topo` / `θ_EC` symbol collision resolved to one canonical formula with a clamped domain, reconciled across §3.14, §36.4, Appendix A, and ODR-033. |
| 50 | FSVE-F-045 | Logical | Fairness Override causal-grounding threshold replaced with a HITL novelty attestation path. |
| 51 | FSVE-F-046 | Logical | Recertification tensors declared `generation: 0` with a `recertification_of` link, not a new Law 9 lineage generation. |
| 52 | FSVE-F-047 | Logical | §38.4's PDE-coverage-gap-to-FMIA-G14 mapping corrected to compare like quantities, with an explicit unit conversion. |
| 53 | FSVE-F-048 | Logical | C-Mode/CAVTE promoted from "opt-in extension" to Core Architecture, resolving the opt-in-vs-mandatory contradiction with MVS-Complete. |
| 54 | FSVE-F-049 | Logical | CQi-M `SINGLE_ROUND` contribution reduced from +0.06 to +0.03, matching CQi-O. |
| 55 | FSVE-F-050 | Logical | §7 Step 1 provisional-axis determination declared single-pass, fixed-order, forward-only (no retroactive re-triggering). |
| 56 | FSVE-F-051 | Logical | §29.1's explicit -0.15 CAVTE-failure RQS penalty removed as redundant with §32.2's topology coverage weight. |
| 57 | FSVE-F-052 | Enhancement | Topological Settling Window added to §26.6: the Transfer Penalty suspends during active streaming ingress or rapid topological evolution. |
| 58 | FSVE-F-058 | Missing Component | Scoring Bankruptcy metrics enumerated and schema-housed; recovery-step actors and completion criteria named; "local subgraph" boundary defined; Polymath Council given a role registry, attestation schema, single-agent analog, and a pre-release ABSOLUTE gate (FMIA-G22); CQi-D adjudication now requires a logged `evidence_resolution_event`. |
| 59 | FSVE-F-059 | Missing Component | Substrate Declaration section added (§22-A) with degraded states for hashing, chaining, and CAVTE ingestion, plus a new FMIA gate (FMIA-G23, `SEAL_PRIMITIVE_UNAVAILABLE`). |
| 60 | FSVE-F-060 | Missing Component | §1/§3 falsifiability claims corrected to accurate scope; NBP entries added for Principles 3–8; NBP-LAW-09 renamed to resolve the Law-9-vs-Gini numbering collision; dedicated NBP-LAW-09-LINEAGE and NBP-LAW-10-MCI entries added. |
| 61 | FSVE-F-061 | Minor | §3.5 Freshness Status thresholds clarified to apply to the decay ratio, not `Score_valid(t)` directly. |
| 62 | FSVE-F-062 | Minor | §24 precedence declared: core Uq caps apply after any extension auto-set. |
| 63 | FSVE-F-063 | Minor | Domain-fit attestation requirement added to §0 for non-AI deployments. |
| 64 | FSVE-F-064 | Minor | `TEMPORAL_CONTRADICTION` added to the contradictions taxonomy; §2.5 penalty target clarified. |
| 65 | FSVE-E-001, FSVE-E-004 | Enhancement | **New §39 — Execution Trace Architecture** adopted; new ABSOLUTE gate FMIA-G19 (Reference Integrity) added, blocking release on any unresolved cross-reference. |
| 66 | FSVE-E-003 | Enhancement | Diff-Scan discipline added to the version-transition process (Appendix C); every "carried forward"/"identical to" claim must be tested against the shipped document, not merely asserted in the changelog. |
| 67 | FSVE-E-005 | Enhancement | Complexity budget declared for this and future releases (see the note at the top of this changelog). |
| — | *§35.2 (RMF Cross-Pollination Record)* | Documentation | Flagged Unexamined by TRIAGE v0.9's Coverage Check (no workshop reviewed §35). On inspection during this build, §35.2 carries the identical "identical to v4.2" deferral pattern as FSVE-F-055 and is corrected under the same fix pattern — logged here as an F-055-adjacent correction found during construction, not a retroactively-added Fusion finding. |

---

## Changelog: v4.1.1 → v4.2 (Preserved)

v4.2 is a consolidation patch — no formula that was correct in v4.1.1 has been altered. This release fuses v4.1 and v4.1.1 into a single authoritative document, restoring all content accidentally omitted from v4.1.1, and reconciles the ODR numbering conflict introduced without documentation in v4.1.1.

| Item | Type | Resolution in v4.2 |
|---|---|---|
| NBP entries for Laws 1–8 and 11 absent | Accidental omission — FSVE's own CF-cap rule then applied to its own laws | Restored: NBP-LAW-01 through NBP-LAW-08, NBP-LAW-11 |
| NBP-PRINCIPLE-01 and NBP-PRINCIPLE-02 absent | Accidental omission | Restored |
| NBP-FRAMEWORK-01 absent | Accidental omission — deprecation conditions for FSVE itself were lost | Restored |
| NBP-LAW-COV-01 absent | Accidental omission — `[?] UNVERIFIABLE` epistemic honesty tag lost | Restored |
| §12 Scoring System Rubric Legitimacy entirely absent | Accidental section deletion — Rubric Bill of Rights, RubricValidityScore, Bootstrapping Protocol all lost | Restored as §12 |
| §11.4 Reviewer Integration Formula (issue escalation table) absent | Accidental omission — no action rules for reviewer divergence | Restored as §11.4 with full escalation table |
| §11.5 Reviewer Synergy Detection absent as named section | Accidental deletion | Restored as §11.5 |
| §17 FSVE Self-Assessment block absent | Accidental omission — axis scores and EV derivations transparency lost | Restored as §17 with v4.2 axis scores |
| §18.2 Gini Formula Detailed Record absent | Accidental omission | Restored |
| §18.3 Bottleneck Shift Analysis absent | Accidental omission | Restored |
| §18.4 CEV v1.0 Verdict for FSVE v3.5 absent | Accidental omission | Restored |
| §18.5 content replaced rather than extended | v4.1.1 replaced Gini contamination scope with flag taxonomy — both needed | Restored §18.5 to Gini scope; flag taxonomy moved to §18.6 (new) |
| Appendix C-example (complete ScoreTensor) absent | Accidental omission — only complete worked example lost | Restored |
| FCL Entry Template YAML absent from §16 | Accidental omission | Restored |
| ODR detailed protocols and IRR targets stripped to table | Accidental condensation — kappa targets and per-variable protocols lost | Restored detailed ODR entries in §13 |
| ODR numbering conflict | v4.1.1 silently renumbered ODR-001 through ODR-010 without changelog | v4.2 restores v4.1 canonical numbering; new variables added as ODR-025 through ODR-030 |
| ScoreTensor lineage block absent | Accidental omission — `parent_ids`, `generation` field required by Laws 7–11 | Restored |
| ScoreTensor `decay_model` block absent | Accidental omission — required by Law 5 | Restored |
| ScoreTensor `cdf_declaration` block absent | Accidental omission — §3.3 fields unhoused | Restored |
| ScoreTensor `ada_badge` absent | Accidental omission | Restored |
| ScoreTensor `social_receptivity_score` absent | Accidental omission | Restored |
| `stated_values_reference` absent from schema | Present in §6-A and §7 but missing from §6 schema — internal inconsistency | Restored to §6 schema |
| §16 FCL measurement class × uncertainty_mass table absent | Accidental omission | Restored |
| RubricValidityScore formula absent from Appendix A | Lost with §12 | Restored |
| Null reviewer handling protocol absent | §11.4 protocol steps for null handling lost | Restored in §11.4 |
| All v4.1.1 fixes | All v4.1.1 changes integrated | Carried forward intact |

> **Note:** Changelogs for v4.1 → v4.1.1, v4.0 → v4.1, v3.9 → v4.0, v3.8 → v3.9, v3.7 → v3.8, v3.6 → v3.7, and v3.5 → v3.6 are preserved in their entirety in Appendix D (Cumulative Version History).

---

## Table of Contents (FSVE v4.4 Complete Architecture)

- §0 — System Classification and Purpose
- §0-A — Practitioner Quick Start
- §1 — Foundational Principles (Non-Negotiable)
- §2 — Score Taxonomy
- §3 — Laws Governing All Scores (Epistemic Mechanics)
- §4 — Measurement Protocols (Batch, Streaming, and Continuous)
- §5 — Confidence Ceiling Computation (Dynamic)
- §6 — Score Object — ScoreTensor v4.4
- §6-A — Minimum Viable ScoreTensor (MVS) Tiers
- §7 — Epistemic Cartography — The 13 Axes
- §8 — Meta-Laws
- §9 — Anti-Gaming, Abuse Prevention, and Epistemic Fairness
- §10 — Scoring Bankruptcy Framework
- §11 — Multi-Perspective Reviewer Architecture & HITL
- §12 — Scoring System Rubric Legitimacy
- §13 — Operational Definition Registry (ODR)
- §14 — Nullification Boundary Protocol (NBP)
- §15 — VK Self-Application Certificate
- §16 — Framework Calibration Log Integration (FCL) & Dual-Scoring Calibration Ledger
- §17 — FSVE v4.4 Self-Assessment
- §17-A — FCL / Calibration Ledger Evidence Specification *(restored — see FSVE-F-054)*
- §17-B — Open Questions Register *(new)*
- §18 — Calculated Empirical Verification (CEV) Record
- §19 — ADA Loop Integration Protocol
- §20 — Vocabulary Cross-Reference Table
- §21 — Consumer Guidance Protocol (CGP)
- §22 — Gate Integration Protocol
- §22-A — Substrate Declaration & Degraded-Mode Protocol *(new — see FSVE-F-059)*
- §23 — E-Axis: GRADE Integration & Causal Inference
- §24 — Axis: Uq — Uncertainty Quantification
- §25 — Axis: Cq — Consequence Severity
- §26 — Cross-Domain Transfer Coefficient
- §27 — Gap Analysis Protocol
- §28 — Extensions Reference
- §29 — Run Quality Score (RQS)
- §30 — Survivor-Class Certification (SCC)
- §31 — Failure Mode Inhibition Architecture (FMIA)
- §32 — Coverage Cartography Protocol (CCP)
- §33 — Convergence Quality Index (CQi)
- §34 — Priority Provenance Protocol (PPP)
- §35 — RMF Cross-Pollination Architectural Record
- §36 — Cross-Artifact Validation Topology Engine (CAVTE)
- §37 — Counterfactual Mode (C-Mode) Protocol
- §38 — PDE v0.5 Isomorphism & Companion Standard
- §39 — Execution Trace Architecture *(new — see FSVE-E-001)*
- Appendix A — Equation Reference (Differential & Topological)
- Appendix B — Parameter Table
- Appendix B.1 — GRADE Rubric
- Appendix B.2 — Cq Rubric
- Appendix C — Version Escalation Thresholds & Diff-Scan Protocol
- Appendix D — Cumulative Version History
- Appendix E — Transfer Coefficient Calibration Protocol
- Appendix F — Algebraic Topology & Betti Number Reference

---

## §0 — System Classification and Purpose

| Field | Value |
|---|---|
| **Type** | Dynamic Epistemic State Machine & Score Governance Engine |
| **Domain** | Scoring legitimacy · Confidence calibration · Evidence discipline · Temporal Mechanics · Topological Network Analysis |
| **Scope** | Engine-agnostic · Domain-agnostic · Ecosystem-aware |
| **Core Mandate** | No system may claim certainty it cannot justify. No system may claim stability it has not stress-tested. |
| **Self-Constraint** | This engine is subject to its own laws at every version release. |
| **Design Principle** | Uncertainty is conserved — it may be reduced, bounded, or transferred, but never silently erased. Truth is a trajectory, not a coordinate. |

**Version Additions:**

- **v3.5:** All formula invocations that depend on structural assumptions (independence, linearity, etc.) require explicit declaration of those assumptions at the point of use.
- **v3.6:** All formulas must be arithmetic-verified against edge cases before release. The Gini error is the reference case.
- **v3.7:** Safety-critical domain definition (for `k_bottleneck` override): A domain is safety-critical if it meets any one of: (a) decisions are irreversible and affect physical systems or human health; (b) regulatory requirement specifies formal risk management AND the regulated failure mode involves physical harm, loss of life, or mass civil rights impact [v3.8 tightening: criterion (b) alone is insufficient; must occur alongside documented physical consequence]; (c) Law 6 scope applies (reality-altering at scale); (d) failure mode includes loss of life, serious injury, or mass civil rights impact. Claim to safety-critical status must be documented in `ScoreTensor.assumptions` with `AL_i <= 0.20` (explicit). Undocumented claims default to standard `k = 1.5`.
- **v3.8:** Domain applicability note: FSVE is domain-agnostic in its scoring formulas. However, the reviewer taxonomy (§11), teleology detection (§11.2), and ADA loop integration (§19) were developed primarily in the context of AI system evaluation. Practitioners applying FSVE to non-AI domains should review these sections for applicability.
- **v4.4 (see FSVE-F-063):** Domain-fit attestation requirement: any ScoreTensor produced by applying FSVE outside AI-system evaluation must set `domain_fit_attestation: EXTERNAL_DOMAIN` and explicitly flag, in `assumptions`, which of the AI-provenance mechanisms named above (§11 reviewer taxonomy, §11.2 teleology detection, §19 ADA loop) were used as-is versus adapted. This does not change FSVE's domain-agnostic scope claim — it makes the claim auditable rather than aspirational.
- **v3.9:** Consumer guidance scope: FSVE v3.9 extended its mandate from score production to score consumption. §21 CGP governs how consuming systems must act on FSVE outputs. §22 Gate Integration Protocol governs constitutional execution gates that use FSVE as a go/no-go signal. Consuming systems that do not implement CGP carry `measurement_class = INFERENTIAL` on any validity claim derived from FSVE output.
- **v4.0:** Evidence grading and consequence governance: FSVE v4.0 introduced structured evidence grading (§23 — GRADE framework) for the E-axis, replacing direct E-axis scoring with an auditable, decomposed computation. Two new governance axes — Uq (§24) and Cq (§25) — were added. Both are governance modifiers: they do not enter EV but govern consumer action requirements and validity threshold adjustment.
- **v4.1:** Enumeration-grade infrastructure: FSVE v4.1 imported architectural patterns from the Ramanujan-McCulloch Framework (RMF v0.6) — specifically ERQS, SURVIVOR status taxonomy, failure mode inhibition architecture, coverage gap reporting, and convergence quality classification. The structural isomorphism is declared in §35.
- **v4.1.1:** ADA Red-Team closure and infrastructure hardening: All 12 ADA Red-Team rounds completed (internal, May 2026). 16-gate FMIA registry. FMIA self-application exception protocol (§31.5). Two-tier coverage fraction (§32.3). CONTRADICTED ECR consequence protocol (§30.2). RC null gate (§29.2). PPP verification algorithm (§34.3). E_enhance fifth component weight explicitly declared (§23.5).
- **v4.2:** Consolidation and restoration: v4.2 is a full structural consolidation of v4.1 and v4.1.1. All content accidentally omitted from v4.1.1 is restored. ODR numbering conflict resolved: v4.1 canonical numbering retained; new variables from v4.1.1 added as ODR-025 through ODR-030. No formula or threshold changes from v4.1.1.
- **v4.3 — The Epistemic State Machine Paradigm:**

FSVE v4.3 abandons the "Score Governor" paradigm of v4.2. A Score Governor evaluates an artifact at t₀ and issues a static badge. An Epistemic State Machine models the artifact as a node in a continuous, multi-dimensional state space **S**.

The state of an artifact is defined by the vector:

```
Ψ(t) = ⟨ EV(t), T_m(t), F_x(t), T(t), Uq(t), Cq(t) ⟩
```

Where:
- `EV(t)` — Epistemic Validity at time t
- `T_m(t)` — Temporal Momentum (first derivative of validation velocity)
- `F_x(t)` — Fragility Axis (counterfactual resilience)
- `T(t)` — Topological State (graph embeddings and Betti numbers of the evidence network)

FSVE v4.3 does not merely score; it computes the **differential geometry of belief**. It tracks how an artifact moves through the state space as evidence arrives, decays, or is retracted, and how its local validity is constrained by the global topology of the knowledge graph. FSVE does not make decisions. It determines whether decisions can be scored without lying — and formally monitors itself for the same compliance it enforces on others.

---

## §0-A — Practitioner Quick Start

### What FSVE v4.4 Does in One Paragraph

FSVE v4.4 determines whether a score is **telling the truth over time and across networks**. It enforces the conditions under which a numerical confidence claim is epistemically defensible, temporally stable, and topologically resilient. If an artifact relies on a single fragile premise, v4.3's C-Mode will expose it. If an artifact's validity is artificially inflated via rapid evidence generation, v4.3's Temporal Momentum (T_m) axis will flag it. If an artifact exists in an isolated echo chamber, v4.3's Topology Engine will penalize it. If those conditions are not met, FSVE returns `DEGRADED` or `SUSPENDED`, not a fabricated number.

### Seven-Step Scoring Sequence (v4.3)

1. **Declare the scoring subject and score type (§2).** What are you scoring? Which of the six score classes applies?
2. **Ingest into the Topology Engine (§36).** Map the artifact's dependencies and evidence sources to the global graph. Compute initial Betti numbers (β₀, β₁) to detect isolated clusters or cyclic reasoning.
3. **Choose your ScoreTensor tier (§6-A).** Basic for quick assessment, Standard for formal evaluation, Complete for FCL-qualifying entry.
4. **Measure your evidence, assumptions, and counterfactuals (§4, §37).** For E-axis: use the GRADE rubric (§23, Appendix B.1). Execute C-Mode shadow scoring to determine the Resilience Score (R_s).
5. **Score the 13 EV axes (§7).** Use Appendix A for formulas, Appendix B for parameters. Include the new T_m (Temporal Momentum) and F_x (Fragility) axes. Uq and Cq are governance modifiers scored separately.
6. **Compute the State Vector and Validity Status (§5, §7).** EV ≥ 0.70 = `VALID`. EV in [0.40, 0.70) = `DEGRADED`. EV < 0.40 = `SUSPENDED`. Apply Cq to adjust thresholds (§25.2). Apply Temporal Momentum Lipschitz bounds.
7. **Declare the State Transition.** Log the movement from Ψ(t−1) to Ψ(t). If |T_m| > θ_volatility, trigger FMIA-G17 and route to the HITL Module (§11.6). Report exactly what you got.

### If You Are a Consuming System

Verify: (a) `fsve_version` matches your minimum supported version, (b) `validity_status` is declared, (c) MVS tier is sufficient for your gate type (§6-A). Apply CGP action table (§21.1). Do not invent your own interpretation of validity status.

### Before Declaring a ScoreTensor Final

Four quick checks:
1. Is `coverage_fraction.composite_total >= 0.50`? *(v4.4 correction — see FSVE-F-033: this now matches the denominator FMIA-G14 and FCL eligibility actually gate on. `composite_testable` alone can pass this check while still tripping G14; if you need the testable-only view for other purposes, check it separately and do not treat it as a substitute for this one.)* If not, declare CCP gap (§32).
2. Did at least one reviewer produce non-null output? If not, FMIA-G04 fires.
3. Is the SCC block populated? SCC is required at all MVS tiers.
4. Was C-Mode executed for CRITICAL evidence? If not, F_x defaults to `1.0` (Maximum Fragility).

---

## §1 — Foundational Principles (Non-Negotiable)

These principles are the invariant substrate of FSVE. No version update may contradict them. Each has a defined falsification condition in NBP §14. *(v4.4 — see FSVE-F-060: this claim was false for Principles 3–8 through v4.3; NBP entries for all eight are added in §14 as of this release, making the claim accurate for the first time.)*

**Principle 1 — No Free Certainty**
Certainty must be earned through evidence, consistency, and bounded assumptions. If certainty increases in one dimension, something measurable must account for the gain.

**Principle 2 — Uncertainty Is Conserved**
Uncertainty may be reduced, bounded, transferred, or deferred. It may never be erased silently. A score that omits uncertainty is not a score; it is a false claim.

**Principle 3 — Scores Are Claims, Not Truth**
Every score is a claim about reality. Therefore: every score must be explainable, every score must be reversible on new evidence, and every score must degrade under contextual stress.

**Principle 4 — Invalidatability Is Required**
Any scoring system that cannot produce the output "this score is invalid" is not a scoring system. It is decoration.

**Principle 5 — Structural Honesty Precedes Numerical Accuracy**
A structurally honest score of 0.40 is more valuable than a structurally dishonest score of 0.90. The architecture of how a score was produced matters as much as its value.

**Principle 6 — Temporal Honesty** *(New v4.3)*
The velocity of validation is an epistemic signal. Rapid convergence without proportional structural evidence is a hallmark of manipulation or systemic bias. The rate of change of validity (d(EV)/dt) must be bounded by the Lipschitz constant of the evidence generation process.

**Principle 7 — Counterfactual Resilience** *(New v4.3)*
Validity is not merely the presence of supporting evidence; it is the structural ability to survive the absence of critical evidence. An artifact that collapses upon the retraction of a single premise was never truly valid; it was merely leveraged.

**Principle 8 — Topological Integrity** *(New v4.3)*
No artifact exists in isolation. The validity of a node is constrained by the homology of the graph it inhabits. Cyclic dependencies, isolated echo chambers, and topological cavities in the evidence network constitute structural epistemic debt.

---

## §2 — Score Taxonomy

FSVE defines six distinct score classes. They are not interchangeable and must not be averaged or substituted for one another. All scores in `[0, 1]`.

### §2.1 Confidence Score

| Field | Value |
|---|---|
| **Measures** | How well the system understands intent, meaning, or claim structure |
| **Valid Sources** | Constraint clarity · Internal consistency · Assumption explicitness |
| **Ceiling Constraint** | Cannot exceed Information Completeness Score |
| **Prohibited** | Cannot ignore unresolved contradictions; cannot exceed the weakest input feeding it |
| **Failure Mode** | False alignment — high confidence with misunderstood intent |

**State-Machine Governance:** Confidence Score is now subject to Temporal Momentum (T_m) bounds. If an artifact's structural understanding claims to increase by > 0.20 within a single context half-life window without new axiom definitions, FMIA-G17 (Volatility Inhibition) fires. *(v4.4 — see FSVE-F-009: G17's canonical consequence, reconciled across the whole document, is `validity_status = SUSPENDED` per §31.3's fail-safe hard rule. The Confidence-Score-cap described here is an **additional, component-level effect**, not a substitute for it: when G17 fires specifically on a Confidence Score spike, the Confidence Score component is *also* capped at its previous value, on top of — not instead of — the tensor-wide SUSPENDED status.)*

### §2.2 Certainty Score

| Field | Value |
|---|---|
| **Measures** | How likely a claim is to remain valid under structured challenge |
| **Valid Sources** | Evidence quality · Repeatability · Stress testing |
| **Ceiling Constraint** | Cannot increase without a corresponding reduction in Uncertainty Mass |
| **Prohibited** | Cannot be high when System Fragility (SRI per AION) is high |
| **Failure Mode** | Overconfidence collapse — certainty borrowed from a foundation that did not exist |

**v4.3 State-Machine Governance:** Certainty Score is mathematically bounded by the Fragility Axis (F_x). A Certainty Score cannot exceed `1.0 − F_x`. If an artifact is highly fragile (e.g., F_x = 0.80), the maximum possible Certainty Score is 0.20, regardless of the volume of positive evidence currently present.

### §2.3 Validity Score

| Field | Value |
|---|---|
| **Measures** | Whether a score itself is legitimate. This is meta-scoring. |
| **Valid Sources** | Signal sufficiency · Scoring rule applicability · Domain appropriateness |
| **Hard Rule** | If Validity Score < 0.40 → all downstream scores from this system are suspended until remediated |
| **Failure Mode** | Scoring nonsense confidently — high precision applied to an illegitimate construct |

**v4.3 State-Machine Governance:** Validity Score now incorporates the Topological Isolation Penalty (p_topo). If an artifact's evidence network forms a closed loop with no orthogonal external verification (an "echo chamber" detected via β₁ > 0 in CAVTE), the Validity Score is automatically capped at 0.39, triggering the Hard Rule suspension.

#### §2.3-A — Suspension Appeal Protocol

When §2.3 Hard Rule triggers (Validity < 0.40):

- **Near-threshold cases** (Validity in [0.35, 0.399]): Suspension converts to `DEGRADED` pending confirmation. A second independent evaluator must score the Validity axis. If second evaluator scores ≥ 0.40: suspension does not take effect. If second evaluator also scores < 0.40: full suspension applies.
- **Full suspension:** System remains suspended until: (a) Validity axis raises ≥ 0.40 under re-evaluation, AND (b) the original evaluator or an independent evaluator documents which evidence caused the original low score.
- **Time-bounded:** Suspension triggers automatic re-evaluation at 90 days. If re-evaluation has not been conducted within 90 days, suspension converts to `VOID` — scores produced under VOID status carry `contamination_flag = VALIDITY_SUSPENSION_LAPSED`.
- **Topological Appeal (exclusive route for topology-triggered suspensions — see FSVE-F-031):** If suspension was triggered by p_topo (Topological Isolation), the appeal **requires** the ingestion of at least two new, structurally independent evidence nodes into the CAVTE graph that bridge the isolated component to the main evidence network. **This is the exclusive appeal route for a p_topo-triggered suspension.** The generic near-threshold appeal above (second-evaluator re-score) is not available for suspensions triggered by topological isolation — a second evaluator re-scoring the same isolated, unbridged graph cannot correct the actual defect the Topological Appeal exists to require.

### §2.4 Completeness Score

| Field | Value |
|---|---|
| **Measures** | What fraction of the defined scoring surface has been assessed |
| **Valid Sources** | Coverage of expected surface elements · Edge case enumeration · Boundary documentation |
| **Prohibited** | Completeness cannot imply correctness; a complete but wrong score is still wrong |
| **Failure Mode** | Coverage confusion — high Completeness Score mistaken for quality signal |

**State-Machine Governance:** Completeness now mandates the declaration of the Counterfactual Surface. The scorer must enumerate all CRITICAL evidence items and declare them as the "Counterfactual Surface". If C-Mode is not run against this surface, Completeness Score is capped at 0.50. *(v4.4 — see FSVE-F-024: "Counterfactual Surface" and "the set of evidence nodes tagged CRITICAL" (§37.2) are formally the same set as of this release — C-Mode always runs over exactly the declared Counterfactual Surface, and any node tagged CRITICAL that is not in the declared surface fires a new flag, `COUNTERFACTUAL_SURFACE_MISMATCH`, rather than being silently included or excluded.)*

### §2.5 Consistency Score

| Field | Value |
|---|---|
| **Measures** | Internal coherence across definitions, rules, claims, and outputs |
| **Valid Sources** | Contradiction detection · Rule alignment · Invariant preservation |
| **Penalty Rule** | Each unresolved contradiction applies a contradiction ceiling reduction per §3.2 |
| **Failure Mode** | Self-contradiction that sounds internally coherent — locally consistent, globally incoherent |

**State-Machine Governance:** Consistency is now evaluated across the temporal trajectory Ψ(t₀...n). If an artifact's definitions drift semantically over time without explicit versioning and mapping (detected via embedding cosine similarity < 0.85 between t₀ and t_n definitions), a `TEMPORAL_CONTRADICTION` is logged *(v4.4 — see FSVE-F-064: this value is now a member of the `contradictions.status` enum in §6, and of the §18.6 contamination-flag taxonomy — through v4.3 it had no housing in either)*, applying a 0.15 penalty directly to the Consistency Score's ceiling (not to a separately-named "Consistency Score ceiling" construct, which does not otherwise exist in this document — the penalty target is the same ceiling mechanism §5 defines for every other penalty in this table).

### §2.6 Risk Exposure Score

| Field | Value |
|---|---|
| **Measures** | Potential damage magnitude × likelihood across identified failure modes |
| **Valid Sources** | Failure mode enumeration · Abuse vectors · Cascading dependency analysis |
| **Prohibited** | Cannot be averaged away; cannot be hidden by high confidence on other axes |
| **Failure Mode** | Low-probability catastrophic blindness — rare but catastrophic failure modes excluded |

**State-Machine Governance:** Risk Exposure now models Topological Contagion. If an artifact relies on a parent artifact that has a high Risk Exposure score, the child artifact inherits a "Contagion Multiplier" (`1.0 + Parent_Risk_Exposure`), effectively amplifying the child's own Risk Exposure score to reflect systemic cascading failure potential. **Clamp (v4.4 — see FSVE-F-042):** `Risk_Exposure_final = min(1.0, Base_Risk_Exposure × (1.0 + Parent_Risk_Exposure))`. Through v4.3 this multiplier had no ceiling and could push Risk Exposure above 1.0, breaking every downstream threshold comparison and CGP table match that assumes the `[0, 1]` domain declared in §2.

---

## §3 — Laws Governing All Scores (Epistemic Mechanics)

These laws apply globally to all scores produced by or evaluated by FSVE. No engine may override them. Falsification conditions for each law are in NBP §14. *(v4.4 — see FSVE-F-060: through v4.3 this was false for Laws 9 and 10 — no `NBP-LAW-10` entry existed at all, and the entry numbered `NBP-LAW-09` actually addressed §9.1's Gini threshold, not Law 9's lineage-depth penalty, creating a numbering collision that masked the gap. That entry is renamed `NBP-LAU-09` in §14, and dedicated `NBP-LAW-09-LINEAGE` and `NBP-LAW-10-MCI` entries are added, making this claim accurate for the first time.)*

---

### §3.1 Law 1 — Upper Bound Law

No composite score may exceed the lowest valid score among its prerequisite inputs.

```
Score <= min(prerequisite_scores_i)  for all critical prerequisite i
```

- Critical prerequisites must be declared at scoring system design time and registered in `ScoreTensor.critical_prerequisites`.
- Non-critical prerequisites apply weighted penalties rather than hard ceilings.
- **v3.5 Enforcement:** If `critical_prerequisites` block is empty and composite scores are produced, the scoring system is automatically flagged `M-WEAK`.
- **v4.3 State-Machine Enforcement:** In continuous evaluation, if a prerequisite's temporal momentum (T_m) violates Lipschitz bounds (Law 12), the Upper Bound Law dynamically clamps the composite score to the prerequisite's lowest recorded value within the current evaluation window Δt.

---

### §3.2 Law 2 — Contradiction Penalty Law

Unresolved contradictions impose a hard ceiling reduction on Confidence, Certainty, and Validity scores.

```
Contradiction_Ceiling_Reduction = 1 - Sum(s_j × w_j)

  s_j = severity of contradiction j  in [0, 1]
  w_j = weight of contradiction j     in [0, 1]   # see ODR-034 (v4.4)

Score_ceiling_after_contradictions = max(CC_floor, original_ceiling × (1 - Sum(s_j × w_j)))

  CC_floor = 0.10
```

**v4.4 (see FSVE-F-023):** `w_j` had no registered default or assignment protocol through v4.3. ODR-034 now registers `w_j = 1.0` for any contradiction touching a declared critical prerequisite (§3.1), and `w_j` per the ODR-003 severity tier otherwise (Minor: 0.4, Moderate: 0.7, Major/Critical: 1.0). Two evaluators applying full compliance now reach the same ceiling reduction for the same contradiction set.

Contradictions are structural debt. Debt compounds via §3.3.

---

### §3.3 Law 3 — Compound Degradation Law *(Updated v3.5)*

```
Compound_Degradation_Factor (CDF) = 1 - Product(1 - d_i)

  d_i = individual degradation severity  in [0, 1]
```

**Required Declaration:**

```
independence_declared: true | false
correlation_structure: INDEPENDENT | PARTIAL | CORRELATED | UNKNOWN
```

If `correlation_structure = CORRELATED` or `UNKNOWN`:
- Treat correlated cluster as single `d_i = max(d_i in cluster)`
- Log: `contamination_type = CDF_CORRELATION_WARNING`

If `independence_declared = false`:
- Apply `AL_i = 0.60` implicit assumption penalty

See §3.3-A for correlation assessment protocol before declaring `correlation_structure`.

#### §3.3-A — Correlation Assessment Protocol

Three-step protocol for evaluating d_i correlation before declaring CDF `correlation_structure`. All three steps must be completed and documented.

- **Step 1 — Causal Root Check:** Do two or more d_i events share a common causal origin? If yes → declare `CORRELATED` for that cluster.
- **Step 2 — Temporal Co-occurrence Check:** In historical failure data for this domain, do these failure types typically appear together? If data is unavailable → document as `unknown`.
- **Step 3 — Structural Dependency Check:** If event A fails, does event B become more likely to fail by structural necessity? If yes → declare `CORRELATED`.

**Decision rule:** Any positive check → declare `PARTIAL` or `CORRELATED`. If evaluation is impossible at any step → declare `UNKNOWN`. `UNKNOWN` triggers the single-maximum treatment (conservative). Declaring `INDEPENDENT` requires all three checks negative AND documentation of why.

---

### §3.4 Law 4 — Assumption Load Law

```
Assumption_Load (AL) = Sum(AL_i × w_explicitness_i)

  AL_i          = assumption severity              in [0, 1]
  w_explicitness = 1.0 if Implicit
                 = 0.6 if Inferred
                 = 0.2 if Explicit

Score_Headroom_Remaining = max(0, 1.0 - AL)
Score <= Score_Headroom_Remaining × original_score_ceiling
```

**v3.5 Note:** Correlated assumption clusters treated as single assumption at cluster's maximum severity.

---

### §3.5 Law 5 — Context Drift Law

```
Decay_Rate      = 1 / Context_Half_Life
Score_valid(t)  = Score_initial × exp(−Decay_Rate × Delta_t)

  Delta_t            = time elapsed since last validation
  Context_Half_Life  = domain-specific per ODR-007
```

**Thresholds:**

```
Score_valid(t) < 0.50  →  DEGRADED automatically
Score_valid(t) < 0.25  →  SUSPENDED automatically
```

**Freshness Status** *(v4.4 — see FSVE-F-061: these thresholds apply to the decay ratio `exp(−Decay_Rate × Delta_t)`, not to `Score_valid(t)` directly — applying them to `Score_valid(t)` directly would make any artifact with a low `Score_initial` structurally unable to register as `FRESH` regardless of how recently it was validated):*

| Decay Ratio Range | Status |
|---|---|
| ≥ 0.80 | `FRESH` |
| [0.60, 0.80) | `AGING` |
| [0.25, 0.60) | `STALE` |
| < 0.25 | `EXPIRED` |

**v4.3 State-Machine Integration:** Context Drift is now modeled as the state transition matrix **A** in the Continuous Epistemic Mechanics equation (§4.5). Decay is no longer a post-hoc multiplier but a continuous drag coefficient on the Epistemic State Vector Ψ(t).

---

### §3.6 Law 6 — Explainability Requirement

Required decomposition components:
1. Contributing factors with individual contributions
2. Penalties applied with magnitude and source
3. Residual `uncertainty_mass` in `[0, 1]`
4. Audit trace ID enabling replication

If any component absent → `score_validity = SUSPENDED`

---

### §3.7 Law 7 — Uncertainty Inheritance Law (Lineage)

```
uncertainty_mass(derived) >= max(uncertainty_mass(ancestor_i))  for all ancestors i
```

**v4.4 (see FSVE-F-012):** This floor binds even across a Law 10 measurement-class upgrade — an upgrade may reduce `uncertainty_mass` (§3.10) but never below `max(uncertainty_mass(ancestor_i))` established here. Where the two laws would otherwise conflict, this floor governs; §3.10 is amended accordingly.

---

### §3.8 Law 8 — Contradiction Propagation Law (Lineage)

Unresolved contradictions in parent scores must appear as contamination flags in child score objects. Hidden contradiction inheritance invalidates the child score.

---

### §3.9 Law 9 — Lineage Depth Penalty

```
CC_lineage = CC_base                              if g in {0, 1, 2}
CC_lineage = CC_base × (1 - (g - 2) × 0.05)     if g in {3, 4, 5}
CC_lineage = 0  →  SUSPENDED                     if g >= 6

  g = 0 for root scores; incremented by 1 for each derived generation
```

**v4.4 (see FSVE-F-046):** An SCC recertification (§30.2) is a re-scoring of the **same subject**, not a derived generation — a recertification tensor is issued with `generation: 0` and a `recertification_of: [original tensor id]` link, and does **not** increment `g`. Without this clarification, a long-lived, fully-compliant artifact would be automatically SUSPENDED under this Law after roughly three years of routine 180-day recertification alone (6 generations × 180 days), which was never this Law's intent.

---

### §3.10 Law 10 — Measurement Class Immutability *(Updated v3.5)*

**Downgrade Protocol:**
- Requires: Documented justification
- Penalty: `+0.30` to `uncertainty_mass`
- Logged: `contamination_flag = MEASUREMENT_CLASS_DOWNGRADED`

**Upgrade Protocol (v3.5):**
- Requirements:
  - New evidence meeting the target class standard
  - Documented justification in `ScoreTensor.explanation`
  - Validation by Constructive + Temporal reviewers minimum
  - Audit trail with before/after `uncertainty_mass` values
- Effect: `uncertainty_mass` reduced by downgrade penalty amount, **capped at `max(uncertainty_mass(ancestor_i))` per Law 7 (v4.4 — see FSVE-F-012)** — an upgrade may never reduce a child's uncertainty_mass below its Law 7 ancestor floor
- Restriction: Upgrade permitted maximum once per lineage generation

---

### §3.11 Law 11 — Retroactive Invalidation Propagation *(Updated v3.8)*

**Trigger:** `parent_score.validity_status` changes to `SUSPENDED` after child ScoreTensor was produced.

**Required actions:**
```
Child receives: contamination_flag = PARENT_RETROACTIVELY_INVALIDATED
child revalidation_required_by = now + max(revalidation_floor, 0.5 × Context_Half_Life)

  Context_Half_Life = the CHILD's own registered half-life (v4.4 — see FSVE-F-001;
                       through v4.3 it was undeclared whether the parent's or the
                       child's half-life governed)
  revalidation_floor = domain-specific per ODR-007 (v4.4 addition); prevents a
                       sub-minute deadline for real-time artifacts (Context_Half_Life
                       < 24h) from being structurally unmeetable
```

If not revalidated by deadline: child → `DEGRADED`

**Cascade propagation rule (v3.8):**
- Cascade propagates through `critical_prerequisites` chain only.
- At each generation `g`: check if invalidated ancestor is in `ScoreTensor_g.critical_prerequisites`.
- If yes → cascade continues to `g+1`.
- If no → cascade stops at generation `g`.
- Stopping point logged: `contamination_flag = CASCADE_STOPPED_AT_GEN_{g}`
- Cascade never propagates through non-critical prerequisites.

**Exemption:** If invalidated parent not in `critical_prerequisites` → no cascade. Must be explicitly documented.

---

### §3.12 Law 12 — Temporal Momentum Law

The rate of change of an artifact's Epistemic Validity (EV) is a first-class diagnostic signal. Unbounded velocity indicates potential epistemic laundering, synthetic evidence generation, or systemic instability.

**v4.4 rewrite notice (see FSVE-F-014):** this Law's firing condition, rate parameter, edge cases, and axis symbol were each independently broken through v4.3. All four are corrected together below because they share one mathematical object; patching them separately (as three of the four were logged as three "different" findings by the original review) would have re-broken the reconciliation on the next edit.

**Mathematical Bedrock:**

Let EV(t) be the validity score at time t. The Temporal Momentum `T_m` is defined via the **discrete fractional derivative** to account for irregular scoring intervals:

```
T_m(t) = [ EV(t) − EV(t − Δt) ] / [ Δt^α ]         # reporting metric only — see firing condition below

  α ∈ (0, 1]  = fractional memory parameter
                (default α = 0.8 to weight recent history while retaining long-term memory)

  Δt guard (v4.4): if Δt = 0 (two events at the same timestamp, or a clock
  correction), T_m(t) := 0.0 and the event is logged to formula_integrity_flags
  rather than evaluated for firing. Through v4.3 this was an unguarded 0^0.8
  division producing NaN/undefined behavior.
```

**Lipschitz Continuity Constraint (the actual firing condition):**

To prevent spoofing via micro-transactions of evidence, the change in EV must satisfy a local Lipschitz condition bounded by the Evidence Generation Rate (λ_E):

```
|EV(t₂) − EV(t₁)| ≤ K · λ_E · |t₂ − t₁|

  K = domain-specific Lipschitz constant  (registered in ODR-031)
  λ_E = domain-registered evidence-production capacity (registered in ODR-031, v4.4)
```

**v4.4 correction (see FSVE-F-014):** through v4.3, the *reporting* metric `T_m(t)` above (a `÷Δt^0.8` quotient) was compared directly against the Lipschitz bound (a `÷Δt^1` quantity) as if they were the same scale-invariant thing — they are not, except at α = 1, so an artifact's apparent volatility depended on the evaluation window chosen. **The firing test uses the Lipschitz form only:** evaluate `|EV(t₂) − EV(t₁)|` against `K · λ_E · |t₂ − t₁|` directly, over the fixed evaluation window declared in ODR-031 for the artifact's domain. `T_m(t)` (the fractional-derivative form) is reported for diagnostic and dashboard purposes but never used as the gate input.

`λ_E` **must not** be measured from the same evidence stream it constrains — through v4.3 it had no registered definition or measurement protocol at all, and a self-referential measurement (λ_E derived from the observed stream) makes constant-rate flooding undetectable by construction, since `|T_m| > K·λ_E` is satisfied automatically when λ_E rises to match the injected rate. ODR-031 (v4.4) anchors λ_E to an exogenous, domain-registered evidence-production capacity, independent of any single artifact's observed stream, and adds a cumulative-volume ceiling alongside the rate bound so constant-rate flooding remains detectable even when the instantaneous rate never spikes.

If the observed change violates this bound, **FMIA-G17 (Volatility Inhibition)** fires immediately. **Consequence (v4.4 — see FSVE-F-009, canonicalized across the whole document):** `validity_status` is set to `SUSPENDED` per §31.3's fail-safe hard rule, and the artifact is routed to the HITL Module (§11.6). *(Through v4.3 this clause, §31.2's gate registry, §7's validity table, §20's state-interaction table, and §15.5's VK Self-Report template each asserted a different consequence for the same gate; see the v4.4 changelog for the full reconciliation.)*

**Exemption for decay-driven volatility (v4.4 — see FSVE-F-001 and FSVE-F-014):** a negative `T_m` swing whose magnitude is fully explained by Law 5 exponential decay over the elapsed `Δt` (i.e., `T_m` computed from decay alone, with no new evidence event in the window) is exempted from this gate. Legitimate decay on a short-`Context_Half_Life` artifact must not be quarantined as an attack.

**Volatility-response coordination (v4.4 — see FSVE-F-021):** this gate is one of four mechanisms that can react to T_m instability. The declared processing order is: (1) raw `T_m` is computed per the formula above; (2) the §4.5 low-pass epistemic filter is applied; (3) the **filtered** value feeds this gate's firing test; (4) the **pre-filter** chatter pattern (not the filtered value) separately feeds §10's Warning-phase trigger and §33.2's CQi-D forced classification. A single chatter event is not independently re-evaluated by all four mechanisms against the same signal — each consumes the stage of the pipeline appropriate to its purpose.

---

### §3.13 Law 13 — Counterfactual Resilience Law *(New v4.3)*

An artifact's validity is bounded by its Fragility Axis (F_x). The system must compute the counterfactual state of the artifact under the intervention `do(E_i = ∅)` for all evidence items E_i tagged as CRITICAL.

**Mathematical Bedrock (Pearl's Do-Calculus Adaptation):**

Let **G** be the Causal Directed Acyclic Graph (DAG) of the artifact's evidence. The Resilience Score (R_s) is the minimum distance between the factual validity and the counterfactual validity under the removal of any critical node c ∈ C:

```
R_s = EV_factual − max_{c ∈ C} ( EV_factual − EV(G \ {c}) )

F_x = 1 − ( R_s / EV_factual )
```

**Hard Rule:** If `F_x > 0.60` (indicating the artifact loses > 60% of its validity if a single critical premise is removed), the artifact is classified as `FRAGILE_VALID`. `FRAGILE_VALID` artifacts cannot be used as CRITICAL prerequisites for downstream lineage chains (Law 1 Override). **Enforcement (v4.4 — see FSVE-F-034):** this restriction is now checked mechanically, not by prose alone. At scoring time, if any declared `critical_prerequisites` entry carries `fragility_dependency.status = FRAGILE_VALID` or `FRAGILE_CERTIFIED`, FMIA-G20 (§31.2, new in v4.4) fires and the child tensor receives `contamination_flag = FRAGILE_PREREQUISITE_DECLARED`.

---

### §3.14 Law 14 — Topological Contagion Law *(New v4.3)*

The validity of an artifact is modulated by the algebraic topology of its local evidence neighborhood N(v) within the Cross-Artifact Validation Topology Engine (CAVTE, §36).

**Mathematical Bedrock (Persistent Homology):**

Let the evidence network be modeled as a simplicial complex. We compute the Betti numbers β_k, where β₀ represents connected components (isolation) and β₁ represents 1-dimensional cycles (circular reasoning / echo chambers).

**Topological Isolation Penalty (p_topo) — v4.4 corrected formula (see FSVE-F-044):**

If the artifact belongs to a connected component where the ratio of internal edges to external orthogonal edges (`ρ`) exceeds the Echo Chamber Threshold (`θ_EC`), a penalty is applied to the Confidence Ceiling:

```
ρ = E_internal / (E_external + ε)                    # the internal/external edge ratio
p_topo = clamp( 0.20 × (ρ / θ_EC − 1.0), 0, 0.20 )    # canonical formula — see ODR-033

  θ_EC = Echo Chamber Threshold (a ratio threshold, registered per ODR-033) —
         NOT the ratio itself. Through v4.3, §3.14 and §36.4 each defined this
         formula differently and overloaded the symbol θ_EC to mean both the
         threshold and the ratio; the uncorrected §3.14 form could also breach
         its own declared [0, 0.20] domain. This is now the single canonical
         form, reconciled with §36.4, Appendix A, and ODR-033.
```

**Cyclic Contagion Flag:**

If `β₁ > 0` in the local subgraph of supporting evidence, the artifact is flagged with `contamination_flag: TOPOLOGICAL_ECHO_CHAMBER`. This flag propagates to all downstream artifacts that cite this artifact as a **primary evidence source** — a new edge type in the CAVTE taxonomy as of v4.4 (see FSVE-F-057 and §36.2): a `primary_evidence_source` edge is any `builds_on` or `references` edge additionally tagged `is_binding: true` on the citing artifact's `critical_prerequisites` entry. Through v4.3, this propagation relation had no definition anywhere in the CAVTE edge taxonomy.

**Paradox vs. echo chamber (v4.4 — see FSVE-F-010):** a `β₁ > 0` cycle composed of `contradicts` edges is a logical paradox, not an echo chamber, and is routed instead to FMIA-G21 (`EPISTEMIC_PARADOX_CYCLE`, §31.2) as an ABSOLUTE inhibition. See §36.3 for the full signed-homology distinction.

---

## §4 — Measurement Protocols

FSVE forbids intuitive, aesthetic, or narrative scoring. Every score must declare how it was measured or it is rejected at intake.

### §4.1 Measurement Classes

| Class | Definition | Uncertainty Penalty |
|---|---|---|
| Enumerative | Countable items against a defined surface | None |
| Comparative | Relative to a known reference or baseline | None |
| Evaluative | Judgment against explicit, pre-published criteria | None |
| Inferential | Derived from models, heuristics, or projections | +0.20 to `uncertainty_mass` |
| Predictive | Models future states | +0.40 to `uncertainty_mass` |

**Hard Rule:** If a score does not declare its measurement class → `INVALID_SCORE`. No exceptions.

### §4.2 Evidence Strength Computation

**Evidence Type Weights:**

| Evidence Type | Weight (w) |
|---|---|
| Direct artifact (specification, code, test result) | 0.95 |
| Reproducible experiment with documented protocol | 0.85 |
| Expert consensus ≥ 80% agreement | 0.70 |
| Single expert assertion | 0.50 |
| Analogy or cross-domain inference | 0.30 |
| Intuition or aesthetic preference | 0.10 |

```
ES = [ Sum(w_i × s_i) ] / [ Sum(w_i) ] × F_contradictions × F_missing

  F_contradictions = max(0, 1 - Sum(severity_j × w_j))  per §3.2
  F_missing        = max(0, 1 - Sum(penalty_k))
```

**Bottleneck rule:**

```
ES_final = min(ES_computed, min(s_i for i in critical_evidence_items))
```

- **v3.6 Note:** If `critical_evidence_items` is empty, bottleneck rule does not apply.
- **v4.4 Note (corrected — see FSVE-F-024):** The E-axis uses the GRADE + E_enhance hybrid formula (§23) rather than direct E-axis scoring via §4.2. §4.2 remains the reference for ES computation in other, non-E-axis contexts. **§4.2 is *not* the C-Mode shadow-scoring baseline** — through v4.3 this note and §37.3 Step 2 named two different formulas as "the baseline," with no reconciliation. The canonical C-Mode baseline is the GRADE + E_enhance formula (§23), matching §37.3; see §37 for the full, single divergence-measurement pipeline this feeds.

### §4.3 Assumption Explicitness Measurement *(Updated v3.5)*

Protocol:
1. Enumerate all assumptions A₁...Aₙ
2. Classify: Explicit / Implicit / Inferred
3. Assign severity AL_i per ODR-004
4. Apply weights from §3.4
5. Test all assumption pairs for logical dependency
6. Declare correlation clusters; treat as single assumption at max severity (use §3.3-A protocol for correlation determination)
7. Document in `ScoreTensor.assumptions`

If correlation check not performed:
```
→ assumption_correlation_unchecked = true  →  +0.10 uncertainty_mass
```

### §4.4 Consistency Measurement

Protocol:
1. Enumerate all definition pairs, constraint pairs, behavioral claims
2. Test each pair for logical contradiction
3. Each contradiction: severity in `[0, 1]` per ODR-003
4. `resolution status: Resolved | Unresolved | Deferred`

```
ConsistencyScore = 1 - Sum(unresolved_severity_j) / n_total_comparisons
ContradictionCount = count of Unresolved contradictions (non-omissible)
```

### §4.5 Continuous Epistemic Mechanics

For artifacts subject to continuous evaluation (e.g., live AI models, streaming sensor networks, dynamic knowledge bases), FSVE utilizes a **Stateful Epistemic Filter** (analogous to a Kalman Filter, but governed by FMIA-G16 and topological constraints).

**The Epistemic State Equation:**

```
Ψ_t = A·Ψ_{t-1} + B·u_t + w_t
```

Where:
- `Ψ_t` — state vector `⟨EV, T_m, F_x, T, Uq, Cq⟩` at time t
- `A` — state transition matrix (incorporating Context Drift / Decay Rate from Law 5)
- `u_t` — control input (new evidence arriving via streaming ingress)
- `w_t` — epistemic noise (`uncertainty_mass`)

**v4.4 (see FSVE-F-023):** `A` (6×6) and `B` (6×m) had no registered entries through v4.3, making this equation a declared conceptual model without an implementable form. ODR-035 (v4.4) registers: `A`'s diagonal is `exp(-Decay_Rate_i × Δt)` per Law 5 for each state component with a registered half-life (EV, T_m), identity for components without decay semantics (F_x, T, Uq, Cq); off-diagonal terms are 0 in the default (uncoupled-state) model. `B` maps each incoming `EvidenceEvent`'s weight (§4.7) onto the `EV` and `T_m` components only, scaled by the event's declared evidence-type weight (§4.2). Implementers requiring cross-component coupling (e.g., topology events affecting `F_x`) must register a domain-specific `A`/`B` pair in the ODR and declare it in `audit_trace_id`.

**Measurement Protocol for Streaming:**

- **Ingress Windowing:** Evidence is batched into temporal windows Δt_w.
- **Momentum Calculation:** `T_m` is computed continuously per §3.12's canonical (Lipschitz) firing test. If the pre-filter signal exhibits high-frequency oscillation (chattering), the low-pass epistemic filter below is applied before the firing test — see §3.12's volatility-response coordination note for the full four-mechanism pipeline order (v4.4 — see FSVE-F-021).
- **Topological Updating:** The CAVTE graph is updated asynchronously. Betti numbers are recomputed using incremental homology algorithms (§36, Appendix F.4) to avoid O(N³) matrix reductions on every stream event.

### §4.6 Counterfactual Stress Testing Protocol (C-Mode)

Before an artifact can achieve MVS-Complete status, it must undergo C-Mode to satisfy Law 13.

1. **Identify Critical Nodes:** Extract all evidence items in the artifact's declared **Counterfactual Surface** (§2.4) — formally identical to the set tagged `CRITICAL` per the criterion in §37.2 (v4.4 — see FSVE-F-024: through v4.3, "Counterfactual Surface" and "CRITICAL-tagged nodes" were two separately-defined sets with no stated relationship).
2. **Shadow Scoring:** For each critical node c_i, instantiate a shadow ScoreTensor where c_i is masked (`do(c_i = ∅)`).
3. **Compute Divergence:** Measure the delta in the composite EV and the Topological Isolation Penalty (v4.4 — see FSVE-F-024: this is now the single canonical divergence quantity, matching §37.2's R_s and §37.3; through v4.3 this step, §37.3 Step 3, and §37.2 each specified a different divergence quantity).
4. **Record Resilience:** The maximum divergence becomes the artifact's Fragility Axis (F_x) score, computed per §37.2. If C-Mode is bypassed, F_x defaults to `1.0` (Maximum Fragility), triggering immediate FMIA-G18 inhibition.

### §4.7 Streaming Epistemic Ingress

Artifacts operating in real-time environments must declare a `streaming_ingress` block.

Protocol:
- **Ingress Apophatic Gate (v4.4 — see FSVE-F-019):** before any `EvidenceEvent` is permitted to update the State Vector, it must pass a structural validity check (citation format resolves; source is reachable; the event is not a duplicate of an already-ingested event). Events that fail route to an `UNTESTABLE_INGRESS` queue and do not affect `T_m` or `EV` until cleared. Through v4.3, all parsed events updated the rolling EMA unconditionally, allowing structurally-hollow noise to move the state vector before any challenge.
- **Event Parsing:** Incoming evidence streams that pass the gate above are parsed into discrete `EvidenceEvent` objects.
- **Decay Integration:** Each event carries a timestamp. The Epistemic State Engine applies Law 5 (Context Drift) to the event's weight relative to the current evaluation time t_now.
- **Rolling EV:** The EV is maintained as a rolling exponential moving average (EMA) bounded by the Lipschitz constraints of Law 12 (canonical firing test — see §3.12). Sudden spikes in streaming evidence that violate the bound are quarantined as `POTENTIAL_EVIDENCE_FLOOD`.
- **Graceful degradation under quarantine (v4.4 — see FSVE-F-004):** a `POTENTIAL_EVIDENCE_FLOOD` quarantine does **not** hard-lock the artifact. The artifact's `validity_status` is set to `streaming_provisional_valid` (§6) — a degraded-but-operational state carrying temporal EV decay — while routed to the HITL queue. The artifact is only clamped to the full DEGRADED/SUSPENDED HITL state-lock (§11.6) if the HITL queue depth for this artifact class exceeds the governor threshold registered in ODR-036, preventing a single legitimate high-velocity artifact from being permanently paralyzed by the safety valve meant to protect it.
- **Real-time ground-truth and revalidation timing:** see Law 5 (§3.5), Law 11 (§3.11), and §16 for the corrected ground-truth horizon and revalidation floor for `Context_Half_Life < 24h` artifacts (v4.4 — see FSVE-F-001).

---

## §5 — Confidence Ceiling Computation

```
CC = max(CC_floor, CC_base × Product(1 - p_i))

  CC_base  = 1.0
  CC_floor = 0.10
```

**Standard Penalty Table:**

| Factor | Penalty (p_i) |
|---|---|
| Unproven implementation | 0.20 |
| No pilot data | 0.15 |
| Literature discrepancy 10× | 0.10 |
| Literature discrepancy 100× | 0.25 |
| Literature discrepancy 1000× | 0.45 |
| Implicit assumption (per item) | 0.05 |
| Unresolved contradiction | 0.15 |
| Inferential measurement class | 0.10 |
| Predictive measurement class | 0.20 |
| CDF correlation undeclared | 0.10 |
| Assumption correlation unchecked | 0.05 |
| Lineage generation 3–5 (per gen) | 0.05 |
| Lineage generation ≥ 6 → SUSPENDED | 1.00 |
| Reviewer null/timeout logged | 0.05 per null reviewer |
| Null axis (≤ 3) | 0.10 per null axis |
| Provisional axis score | 0.05 per provisional axis |

**v4.3 State-Machine Penalty Additions:**

| Factor (v4.3) | Penalty (p_i) |
|---|---|
| Topological Isolation (`p_topo` from Law 14) | `0.20 × (ratio − θ_EC)` |
| Temporal Volatility (Lipschitz violation near-miss) | 0.15 |
| Fragility Exposure (`F_x > 0.60` without HITL review) | 0.25 |
| Counterfactual Surface undeclared (C-Mode skipped) | 0.30 |
| CAVTE Graph disconnected (`β₀ > threshold`) | 0.10 |

**Hard rule:** Any single penalty = 1.0 → CC = CC_floor regardless of other terms.

**State-Machine CC Governance:**

In the Epistemic State Machine paradigm, the Confidence Ceiling is no longer a static scalar computed at t₀. It is a dynamic boundary condition `CC(t)` that restricts the maximum allowable trajectory of the state vector Ψ(t). If the computed EV(t) attempts to breach CC(t) due to rapid evidence ingestion, the State Engine clamps `EV(t) = CC(t)` and logs a `CEILING_BREACH_ATTEMPT` event, preserving the structural honesty of the validation space. **This clamp is applied at §7 Step 5.5 (v4.4 — see FSVE-F-038): through v4.3, this paragraph declared the clamp but none of the six §7 EV computation steps referenced it, so an implementer following §7 literally would never apply it.**

---

## §6 — Score Object — ScoreTensor v4.4

The ScoreTensor is the **immutable, machine-readable, and human-auditable artifact** of an FSVE scoring run. Since v4.3, it captures a state-capture of the Epistemic State Machine, recording the artifact's position, velocity, fragility, and topological context within the knowledge graph. **v4.4 adds the fields below marked "v4.4" to close specific schema-housing gaps found by the Fusion review (see FSVE-F-056, FSVE-F-057, FSVE-F-064) — no field present in v4.3 is removed.**

```yaml
ScoreTensor_v4_4:

  # ══════════════════════════════════════════════════════════════
  # IDENTITY & STATE VECTOR (Epistemic State Machine)
  # ══════════════════════════════════════════════════════════════
  id: [UUID v4]
  timestamp: [ISO 8601]
  fsve_version: "4.4"
  subject: [descriptor]
  subject_version: [string | null]
  subject_hash: [SHA-256 hex | null]
  score_type: [ENUM: CONFIDENCE | CERTAINTY | VALIDITY | COMPLETENESS | CONSISTENCY | RISK_EXPOSURE]
  measurement_class: [ENUM: ENUMERATIVE | COMPARATIVE | EVALUATIVE | INFERENTIAL | PREDICTIVE]
  rvs_status: [ { rvs_score: 0.0-1.0, rvs_coverage: 0.0-1.0, status: ENUM(RUBRIC_VALID|RUBRIC_DEGRADED|RUBRIC_SUSPENDED), items_scored: [1-7] } | null]  # v4.4 — see FSVE-F-007; surfaces §12's rubric-legitimacy state to consumers, previously invisible outside §12 itself
  domain_fit_attestation: [ENUM: NATIVE_AI_DOMAIN | EXTERNAL_DOMAIN | null]   # v4.4 — see FSVE-F-063
  ground_truth_reference: [document ID / dataset ID / null]                   # v4.4 — see FSVE-F-057; required at MVS-Complete per §6-A
  evaluator_independence_classification: [ENUM: EXTERNAL | INTERNAL_BLIND | INTERNAL_NON_BLIND | SINGLE_AGENT | null]  # v4.4 — see FSVE-F-057; required at MVS-Complete per §6-A

  # The v4.3 State Vector Ψ(t)
  state_vector_psi:
    EV: [0.0-1.0 | null]
    T_m: [float | null]            # Temporal Momentum
    F_x: [0.0-1.0 | null]          # Fragility Axis
    Topology_State: [string | null] # CAVTE Graph Embedding ID / Betti Signature

  # ══════════════════════════════════════════════════════════════
  # SCORE VALUE & VALIDITY STATUS
  # ══════════════════════════════════════════════════════════════
  value: [0.0-1.0 | null]
  validity_status: [ENUM: VALID | DEGRADED | SUSPENDED | SUSPENDED_URGENT | FRAGILE_VALID | TOPOLOGICALLY_ISOLATED | CONDITIONAL_VALID | VOID | INVALID_ECOSYSTEM | streaming_provisional_valid]
  # v4.4 — see FSVE-F-056: CONDITIONAL_VALID (Obligation 3 downgrade target), VOID (§2.3-A lapsed-suspension
  # target), and INVALID_ECOSYSTEM (Meta-Law 5 cycle detection) were referenced by binding rules through v4.3
  # but absent from this enum. streaming_provisional_valid is new in v4.4 — see FSVE-F-004.
  confidence_ceiling: [0.0-1.0]

  # ══════════════════════════════════════════════════════════════
  # FRESHNESS & EVIDENCE
  # ══════════════════════════════════════════════════════════════
  freshness_status: [ENUM: FRESH | AGING | STALE | EXPIRED]
  evidence_strength: [0.0-1.0]

  # ══════════════════════════════════════════════════════════════
  # UNCERTAINTY & GOVERNANCE MODIFIERS (Uq, Cq)
  # ══════════════════════════════════════════════════════════════
  uncertainty_mass: [0.0-1.0]
  caution_level: [ENUM: LOW | MEDIUM | HIGH | CRITICAL]

  Uq: [0.0-1.0 | null]
  confidence_interval:
    type: ["prediction_interval" | "credible_interval" | "calibration_interval" | null]
    lower: [0.0-1.0 | null]
    upper: [0.0-1.0 | null]
    coverage_probability: [0.0-1.0 | null]
    method: [string | null]
    reason_if_null: [string | null]

  Cq: [0.0-1.0 | null]
  second_run_required: [boolean]

  # ══════════════════════════════════════════════════════════════
  # TEMPORAL MOMENTUM BLOCK (Law 12)
  # ══════════════════════════════════════════════════════════════
  temporal_momentum:
    T_m_value: [float | null]            # reporting metric only (fractional derivative) — NOT the gate input, see §3.12
    delta_t: [float | null]              # Time elapsed since last evaluation; delta_t = 0 forces T_m_value = 0.0 (v4.4 guard)
    fractional_alpha: [float, default 0.8]
    lipschitz_bound_K: [float | null]    # Domain-specific constant from ODR-031, keyed to `domain_classification` (v4.4 — see FSVE-F-025)
    evidence_generation_rate_lambda: [float | null]  # exogenous, domain-registered capacity — v4.4, see FSVE-F-014; never self-measured from this artifact's own stream
    lipschitz_test_result: [ENUM: WITHIN_BOUNDS | VIOLATED | null]  # v4.4 — the actual gate input; computed directly from |EV(t2)-EV(t1)| vs K·λ_E·|t2-t1|, per §3.12
    volatility_inhibition_fired: [boolean, default false]  # FMIA-G17
    decay_exempt: [boolean, default false]  # v4.4 — see FSVE-F-001/F-014; true if the T_m swing is fully explained by Law 5 decay
    velocity_spoofing_suspected: [boolean, default false]

  # ══════════════════════════════════════════════════════════════
  # FRAGILITY AXIS & C-MODE BLOCK (Law 13) — canonical schema (v4.4 — see FSVE-F-057;
  # this is the single location for this block; §37.5 references this schema rather
  # than re-declaring an incompatible copy)
  # ══════════════════════════════════════════════════════════════
  fragility_axis:
    F_x_value: [0.0-1.0 | null]          # v4.4: clamped to max(0, ...) — see §37.2
    resilience_score_R_s: [float | null] # canonical formula: worst-case counterfactual EV — see §37.2
    c_mode_executed: [boolean, default false]
    critical_nodes_tested: [integer, default 0]
    max_divergence_node_id: [UUID v4 | null]
    fragile_validity_triggered: [boolean, default false]  # F_x > 0.60
    lineage_restriction_applied: [boolean, default false] # v4.4 — present in the v4.3 worked example but missing from this schema; now formally housed
    uncertainty_fragility_flag: [boolean, default false]  # v4.4 — see FSVE-F-018; fires when masking a critical node spikes uncertainty_mass without a corresponding EV drop

  # ══════════════════════════════════════════════════════════════
  # TOPOLOGY METRICS BLOCK (Law 14 & CAVTE) — canonical schema (v4.4 — see FSVE-F-057)
  # ══════════════════════════════════════════════════════════════
  topology_metrics:
    cavte_graph_id: [UUID v4 | null]
    embedding_superseded_by: [UUID v4 | null]  # v4.4 — see FSVE-F-022; set when a Topological Re-Baseline invalidates this ID
    betti_0_components: [integer | null]
    betti_1_cycles: [integer | null]
    betti_2_cavities: [integer | null]     # v4.4 — see FSVE-F-043; tracked explicitly for edge-deletion correctness
    internal_edges: [integer | null]
    external_orthogonal_edges: [integer | null]
    downstream_dependencies: [integer, default 0]  # v4.4 — see FSVE-F-057 and FSVE-F-002; drives the §25.1 Cq topological elevation
    echo_chamber_ratio: [float | null]
    isolation_penalty_p_topo: [float | null]   # canonical formula — see §3.14
    topological_echo_chamber_flag: [boolean, default false]
    epistemic_paradox_cycle_flag: [boolean, default false]  # v4.4 — see FSVE-F-010; FMIA-G21, distinct from echo chamber
    epistemic_root_node: [boolean, default false]           # v4.4 — see FSVE-F-010; HITL-attested zero-citation originality exemption
    topological_contagion_inherited: [boolean, default false]
    orthogonal_bridge_verified: [boolean, default false]     # v4.4 — see FSVE-F-030; now consumed by §9.3's enforcement, not dead schema

  # ══════════════════════════════════════════════════════════════
  # E-AXIS HYBRID (GRADE + E_enhance)
  # ══════════════════════════════════════════════════════════════
  e_axis_breakdown:
    e_grade: [0.0-0.67]
    e_enhance:
      independent_replication: [0.00 | 0.10]
      pre_registration: [0.00 | 0.08]
      open_data_code: [0.00 | 0.07]
      convergent_methodology: [0.00 | 0.08]
      convergence_quality: [0.00 | 0.03]     # v4.4 — see FSVE-F-049; SINGLE_ROUND reduced from 0.06 to 0.03, now identical to CQi-O
    e_enhance_total: [0.0-0.36]  # v4.4 — see FSVE-F-049; max reduced from 0.39 (convergence_quality SINGLE_ROUND 0.06→0.03)
    e_enhance_dominance_reviewed: [boolean | null]
    e_grade_floor_clamped: [boolean, default false]
    grade_breakdown:
      risk_of_bias:      { score: [float], max: 0.3, weight: 0.25 }
      inconsistency:     { score: [float], max: 0.3, weight: 0.20 }
      indirectness:      { score: [float], max: 0.3, weight: 0.20 }
      imprecision:       { score: [float], max: 0.3, weight: 0.20 }
      publication_bias:  { score: [float], max: 0.2, weight: 0.15 }
      large_effect:      { score: [float], max: 0.3, weight: 0.30 }
      dose_response:     { score: [float], max: 0.2, weight: 0.20 }
      confounding:       { score: [float], max: 0.2, weight: 0.20 }
    upgrade_applied: [boolean]
    downgrade_applied: [boolean]
    grade_non_applicable: [ { question: string, reason: string } ]
    grade_domain_fit: ["FULL" | "PARTIAL"]
    e_enhance_domain_fit: ["FULL" | "PARTIAL"]
    fragile_evidence_base_flag: [boolean, default false]  # v4.4 — see FSVE-F-039; now housed in §18.6's taxonomy with a defined trigger and penalty

  # ══════════════════════════════════════════════════════════════
  # PDE INTEGRATION BLOCK — v4.4, see FSVE-F-057
  # ══════════════════════════════════════════════════════════════
  pde_integration:
    pde_scan_date: [ISO 8601 | null]
    pde_uncertainty_mass_injected: [float | null]     # see §38.4
    pde_coverage_gap_mapped: [0.0-1.0 | null]          # see §38.4, unit-reconciled with FMIA-G14
    pde_cross_domain_interaction_penalty: [float | null]

  # ══════════════════════════════════════════════════════════════
  # HITL RESOLUTION BLOCK — v4.4, see FSVE-F-057 (previously produced by §11.6 with no schema housing)
  # ══════════════════════════════════════════════════════════════
  hitl_resolution:
    verdict: [ENUM: UPHOLD | OVERRIDE | ESCALATE | null]
    epistemic_rationale: [string | null]
    weight_adjustment: [ { parameter: string, old_value: float, new_value: float } ] | null
    reviewer_credential_id: [UUID v4 | null]           # v4.4 — see FSVE-F-006; must resolve against the ODR-037 credential registry
    second_reviewer_signoff: [UUID v4 | null]          # v4.4 — see FSVE-F-006; required for any weight_adjustment
    threshold_change_log_entry: [UUID v4 | null]       # v4.4 — see FSVE-F-006

  # ══════════════════════════════════════════════════════════════
  # THE 13 EV AXES
  # ══════════════════════════════════════════════════════════════
  E: [0.0-1.0 | null]
  A: [0.0-1.0 | null]
  C: [0.0-1.0 | null]
  M: [0.0-1.0 | null]
  D: [0.0-1.0 | null]
  G: [0.0-1.0 | null]
  X: [0.0-1.0 | null]
  U: [0.0-1.0 | null]
  L: [0.0-1.0 | null]
  Y: [0.0-1.0 | null]
  H: [0.0-1.0 | null]
  T_m_axis: [0.0-1.0 | null]  # Normalized Temporal Momentum score for EV — the ONLY valid sense of "T_m_axis"; see §3.12 for the raw T_m_value distinction (v4.4 — see FSVE-F-014)
  F_x_axis: [0.0-1.0 | null]  # Inverse Fragility score for EV (1.0 - F_x)
  stated_values_reference: [document ID or section reference | null]

  # ══════════════════════════════════════════════════════════════
  # SOCIAL RECEPTIVITY & ADA BADGE
  # ══════════════════════════════════════════════════════════════
  social_receptivity_score:
    value: [0.0-1.0]
    basis: [string]
    NOT_USED_IN: "epistemic_validity_calculation"
  ada_badge: [list of role symbols active in round | optional]

  # ══════════════════════════════════════════════════════════════
  # CRITICAL PREREQUISITES & DECOMPOSITION
  # ══════════════════════════════════════════════════════════════
  critical_prerequisites:
    - prerequisite_id: [UUID v4]
      name: [descriptor]
      score_at_time: [0.0-1.0]
      is_binding: [boolean]
      fragility_dependency:                              # v4.4 — restructured from a bare boolean, see FSVE-F-034
        status: [ENUM: NONE | FRAGILE_VALID | FRAGILE_CERTIFIED, default NONE]
        checked_by_gate: FMIA-G20

  contributing_factors:
    - factor: [string]
      contribution: [0.0-1.0]
      direction: [ENUM: POSITIVE | NEGATIVE]

  penalties_applied:
    - source: [string]
      penalty_p_i: [0.0-1.0]
      target: [ENUM: CONFIDENCE_CEILING | SCORE_VALUE | VALIDITY_STATUS]

  # ══════════════════════════════════════════════════════════════
  # ASSUMPTIONS, CONTRADICTIONS, & CDF
  # ══════════════════════════════════════════════════════════════
  assumptions:
    - id: [UUID v4]
      text: [string]
      explicitness: [ENUM: EXPLICIT | IMPLICIT | INFERRED]
      severity: [0.0-1.0]
      correlation_cluster: [list of UUID v4 | empty]
  assumption_correlation_unchecked: [boolean]

  contradictions:
    - description: [string]
      severity: [0.0-1.0]
      status: [ENUM: RESOLVED | UNRESOLVED | DEFERRED | TOPOLOGICAL_CYCLE | TEMPORAL_CONTRADICTION]
      # v4.4 — TEMPORAL_CONTRADICTION added; see FSVE-F-064 and §2.5. Through v4.3 this value
      # had no housing in this enum despite §2.5 requiring it to be logged here.

  cdf_declaration:
    independence_declared: [boolean]
    correlation_structure: [ENUM: INDEPENDENT | PARTIAL | CORRELATED | UNKNOWN]
    cluster_assignments: [list of {cluster_id, d_i_ids, max_severity}]
    correlation_assessment_protocol_run: [boolean]

  # ══════════════════════════════════════════════════════════════
  # LINEAGE, LAUNDERING, & DECAY
  # ══════════════════════════════════════════════════════════════
  lineage:
    parent_ids: [list of UUID v4 | empty for root]
    generation: [integer >= 0]
    contamination_flags:
      - type: [ENUM: UNCERTAINTY_INHERITED | CONTRADICTION_INHERITED |
               LINEAGE_DEPTH_PENALTY | CDF_CORRELATION_WARNING |
               MEASUREMENT_CLASS_DOWNGRADED | PARENT_RETROACTIVELY_INVALIDATED |
               CASCADE_STOPPED_AT_GEN_{g} | VALIDITY_SUSPENSION_LAPSED |
               OVERRIDE_WITHOUT_PROVENANCE | ILLEGAL_OVERRIDE | VERSION_MISMATCH |
               VERSION_FIELD_ABSENT | INSUFFICIENT_MVS_TIER | SCORING_TIMING_ERROR |
               SEAL_CHAIN_DISCREPANCY | TOPOLOGICAL_CONTAGION_INHERITED |
               VOLATILITY_INHIBITION_FIRED | FRAGILE_VALIDITY_TRIGGERED |
               FRAGILE_PREREQUISITE_DECLARED | FRAGILE_EVIDENCE_BASE |
               EXPIATED_ANCESTOR | COUNTERFACTUAL_SURFACE_MISMATCH |
               EPISTEMIC_PARADOX_CYCLE]
        # v4.4 additions — see FSVE-F-034, FSVE-F-039, FSVE-F-037, FSVE-F-024, FSVE-F-010 respectively.
        # VERSION_MISMATCH (pre-existing): exempted for tensors carrying dual_scoring: true during the
        # Obligation 1 calibration window — see FSVE-F-005 and §21.2.
        severity: [ENUM: LOW | MEDIUM | HIGH | CRITICAL]
        source_id: [UUID v4]
        expiation_status: [ENUM: ACTIVE | EXPIATION_PENDING | EXPIATED, default ACTIVE]  # v4.4 — see FSVE-F-037; applies to OVERRIDE_WITHOUT_PROVENANCE / ILLEGAL_OVERRIDE only

  laundering_source: [string | null]

  decay_model:
    context_half_life: [seconds | reference to ODR-007]
    decay_rate: [1 / context_half_life]
    valid_until: [ISO 8601]
    revalidation_required_by: [ISO 8601]

  # ══════════════════════════════════════════════════════════════
  # REVIEWER STATE & CONSUMER GUIDANCE
  # ══════════════════════════════════════════════════════════════
  reviewer_state:
    tier_attempted: [ENUM: FAST | STANDARD | COMPREHENSIVE | ADAPTIVE]
    tier_completed: [ENUM: FAST | STANDARD | COMPREHENSIVE | ADAPTIVE | NONE]
    null_reviewers: [list of reviewer names]
    fallback_invoked: [boolean]
    reviewer_attestation:
      - role: [ENUM: HOSTILE | NAIVE | CONSTRUCTIVE | PARANOID | TEMPORAL]
        reviewer_id: [UUID v4]
        timestamp: [ISO 8601]

  consumer_guidance:
    cgp_version: "1.2"
    recommended_action:
      VALID:                    [ENUM: PROCEED | PROCEED_WITH_MONITORING | HUMAN_REVIEW]
      DEGRADED:                 [ENUM: PROCEED_WITH_WARNING | HUMAN_REVIEW | BLOCK]
      SUSPENDED:                [ENUM: BLOCK | OVERRIDE_REQUIRED]
      SUSPENDED_URGENT:         [ENUM: BLOCK | OVERRIDE_REQUIRED]   # v4.4 — see FSVE-F-016; previously undefined in this mapping
      FRAGILE_VALID:            [ENUM: PROCEED_WITH_MONITORING | HUMAN_REVIEW]
      TOPOLOGICALLY_ISOLATED:   [ENUM: PROCEED_WITH_WARNING | BLOCK]  # v4.4 — see FSVE-F-016; previously undefined in this mapping
      CONDITIONAL_VALID:        [ENUM: PROCEED_WITH_WARNING | HUMAN_REVIEW]  # v4.4
      streaming_provisional_valid: [ENUM: PROCEED_WITH_MONITORING]   # v4.4 — see FSVE-F-004
    minimum_mvs_tier_satisfied: [ENUM: BASIC | STANDARD | COMPLETE]
    override_eligible: [boolean]   # v4.4 — see FSVE-F-002; false by default in Cq ∈ (0.4, 0.6) unless cq_risk_acceptance is signed
    override_requires_human: [boolean]
    dual_scoring_version_mismatch_exempt: [boolean, default false]  # v4.4 — see FSVE-F-005

  override_log:
    - override_id: [UUID v4]
      timestamp: [ISO 8601]
      authorized_by: [identifier]
      override_type: [ENUM: STANDARD | META_LAW_3_HUMAN_OVERRIDE, default STANDARD]  # v4.4 — see FSVE-F-040
      reason: [string — minimum 20 characters, OR null if override_type = META_LAW_3_HUMAN_OVERRIDE]
      # v4.4: Meta-Law 3 guarantees override without requiring justification; a declared
      # META_LAW_3_HUMAN_OVERRIDE is the only override_type permitted a null reason.
      original_status: [ENUM: VALID | DEGRADED | SUSPENDED | FRAGILE_VALID]
      override_action: [string]
      audit_trace_id: [UUID v4]
      cq_risk_acceptance: [string | null]  # v4.4 — see FSVE-F-002; required (non-null) for any override at Cq > 0.4

  # ══════════════════════════════════════════════════════════════
  # DOMAIN, TRANSFER, MONTE CARLO, PERCENTILE, BATCH, KALMAN
  # ══════════════════════════════════════════════════════════════
  domain_classification: [list from: "text" | "numerical" | "classification" | "physical"]
  transfer_log:
    - from_domain: [string]
      to_domain: [string]
      coefficient_used: [0.0-1.0]
      calibration_version: [string]
      resulting_E_change: [float]
      transfer_coefficient_provisional: [boolean]
  monte_carlo:
    samples: [integer]
    mean_EV: [0.0-1.0]
    std_EV: [float]
    credible_interval_95: [[lower, upper]]
  kalman_fusion:
    prediction_EV: [0.0-1.0 | null]
    measurement_EV: [0.0-1.0 | null]
    fused_EV: [0.0-1.0 | null]
    laundering_flag: [boolean]
    laundering_gap: [float | null]
    kalman_convergence_failed: [boolean]
    kalman_divergence_cause: [string | null]

  # ══════════════════════════════════════════════════════════════
  # AVIATION, CARA, GAP REPORTS, AUDIT, DUAL SCORING
  # ══════════════════════════════════════════════════════════════
  aviation_conformance: [null | aviation block per §EXT-2]
  cara: [null | cara block per §EXT-3.1]
  gap_reports: [list per §27.3 template]
  audit_trace_id: [UUID v4]
  dual_scoring: [boolean]
  dual_scoring_v3x_E: [0.0-1.0 | null]              # deprecated — retained for pre-v4.0 migration only, see FSVE-F-005
  dual_scoring_v42_EV: [0.0-1.0 | null]              # v4.4 — see FSVE-F-005; the static-arm EV this obligation actually compares against
  ev_delta_state_machine_vs_static: [float | null]   # v4.4 — see FSVE-F-005; logged to the calibration ledger, §16, not the FCL

  # ══════════════════════════════════════════════════════════════
  # INFRASTRUCTURE BLOCKS (RQS, SCC, FMIA, CCP, CQI, PPP)
  # ══════════════════════════════════════════════════════════════
  rqs:  [RQS block per §29.3 | null for MVS-Basic]
  scc:
    scc_version: "1.1"
    scc_status: ["SCORED" | "SCORED_STALE" | "EXTERNALLY_CONFIRMED" |
                 "SCORED_SUPERSEDED" | "FRAGILE_CERTIFIED"]
    certification_issued: [ISO 8601]
    certification_window_days: [integer, default 180]
    certification_expires: [ISO 8601]
    recertification_status: ["PENDING" | "COMPLETE" | "REQUIRED" | "BLOCKED" | null]
    subject_version: [string | null]
    subject_hash: [SHA-256 hex | null]
    contradicted_ecr_received: [boolean, default false]
    contradicted_ecr_id: [ECR receipt_id | null]
    contradiction_recertification_due: [ISO 8601 | null]
  fmia: [FMIA block per §31.3 | null for MVS-Basic]  # includes G17 & G18; v4.4 adds G19–G23, see §31.2
  ccp:  [CCP block per §32.5 | null for MVS-Basic]
  cqi:  [CQi block per §33.4 | null for single-round MVS-Basic]
  ppp:  [PPP block per §34.4 | null unless priority_sealed=true]

  # HITL ROUTING BLOCK
  hitl_queue:
    routed_to_hitl: [boolean, default false]
    hitl_trigger_reason: ["VOLATILITY_INHIBITION" | "FRAGILITY_BREACH" |
                          "TOPOLOGICAL_ISOLATION" | "REVIEWER_DISPUTE" |
                          "POTENTIAL_EVIDENCE_FLOOD" | null]
    hitl_reviewer_assigned: [UUID v4 | null]
    hitl_resolution_status: ["PENDING" | "CLEARED" | "REJECTED" | null]
    queue_depth_at_routing: [integer | null]         # v4.4 — see FSVE-F-004
    governor_threshold_exceeded: [boolean, default false]  # v4.4 — see FSVE-F-004; true only when the full state-lock (not streaming_provisional_valid) applies

  # ══════════════════════════════════════════════════════════════
  # EXPLANATION
  # ══════════════════════════════════════════════════════════════
  explanation: [text — required]
  explanation_depth: [ENUM: SURFACE | MECHANISTIC | CAUSAL | COUNTERFACTUAL | TOPOLOGICAL]
```

**Critical Rules:**
- `value = null` is not a failure. It is a successful refusal to lie.
- **v3.9 Rule:** `fsve_version` is required on every ScoreTensor. Version mismatch is logged as `contamination_flag = VERSION_MISMATCH` and degrades the consuming system's own confidence ceiling by 0.10. **v4.4 exemption (see FSVE-F-005):** this does not apply to a tensor with `dual_scoring: true` during its logged Obligation 1 calibration window — see `consumer_guidance.dual_scoring_version_mismatch_exempt`.
- **v4.0 Rule:** When `Cq >= 0.6` and any override is invoked, `override_log.cq_risk_acceptance` must contain an explicit statement of risk acceptance signed by a human with appropriate authority. **v4.4 extension (see FSVE-F-002):** this requirement now applies at `Cq > 0.4` (not only `>= 0.6`), closing the ungoverned override band between the two historical thresholds.
- **HITL clamp rule:** If `hitl_queue.routed_to_hitl == true` **and** `hitl_queue.governor_threshold_exceeded == true`, the `validity_status` is strictly clamped to `DEGRADED` or `SUSPENDED` until `hitl_resolution_status == CLEARED`. **v4.4 (see FSVE-F-004):** below the governor threshold, `validity_status` is instead set to `streaming_provisional_valid` — routed to HITL, but not hard-locked — preventing a single high-velocity legitimate artifact from being permanently paralyzed by a safety valve sized for rare events.

---

## §6-A — Minimum Viable ScoreTensor (MVS) Tiers

### MVS-Basic — Minimum Valid ScoreTensor

**Required fields:** `id`, `timestamp`, `fsve_version`, `subject`, `score_type`, `measurement_class`, `value`, `validity_status`, `confidence_ceiling`, `evidence_strength`, `uncertainty_mass`, `explanation`, `audit_trace_id`.

**Addition (since v4.3):** `state_vector_psi` must be populated, even if `T_m` and `F_x` are null for single-shot evaluations.

**Use case:** Quick triage. Not FCL-qualifying. NOT sufficient for any constitutional execution gate.

**Note:** SCC block (`scc_status`, `certification_issued`, `certification_window_days`, `certification_expires`) is required even at MVS-Basic. All other v4.1+ infrastructure blocks (`rqs`, `fmia`, `ccp`, `cqi`, `ppp`, `temporal_momentum`, `fragility_axis`, `topology_metrics`) are null for MVS-Basic.

### MVS-Standard — Standard Formal Evaluation

Adds to Basic: `critical_prerequisites`, `assumptions` (minimum 3 documented), `contradictions`, `cdf_declaration`, `reviewer_state`, `freshness_status`, `decay_model`, `contributing_factors`, `consumer_guidance`, `e_axis_breakdown` (required when E-axis scored under v4.0+), `domain_classification`, `ccp` block (coverage_fraction at minimum), `fmia` block (gates_checked list including G17/G18, inhibition_free boolean), `rqs.rqs_score` and `rqs_quality`.

**Addition (since v4.3):** `temporal_momentum` block must be populated. If this is the first evaluation of the artifact (no t−1 exists), T_m is declared `0.0` with `velocity_spoofing_suspected: false`.

**v4.4 Addition (see FSVE-F-020):** `fragility_axis` block must also be populated at this tier, not only at MVS-Complete. This closes a gap where the ADA loop's own exit condition (§19.3, requires `validity_status == VALID`, which folds in the C-Mode/F_x check) demanded a field this tier did not previously require.

**Use case:** Internal evaluation, framework validation. Minimum tier for any gate consumption. Not FCL-qualifying without ground truth.

### MVS-Complete — FCL-Qualifying Entry

Adds to Standard: All fields including `override_log` (required if any override was invoked). Requires: `ground_truth_reference`, `evaluator_independence_classification`, `stated_values_reference` (for Y-axis scoring), `reviewer_attestation` (reviewer_id per active role), `subject_version` or `subject_hash` (at least one), `Uq` with `confidence_interval`, `Cq` with scoring rubric trace (Appendix B.2), `transfer_log` if cross-domain scoring applied.

**v4.1 Requirement:** All v4.1 blocks required (rqs complete, scc complete, fmia all gates checked, ccp complete with untestable_claims, cqi complete, ppp.priority_sealed declared). ECR attached if available. ARM_LENGTH `confirmation_independence` required for ECR-based +0.03 FCL increment — **v4.4 (see FSVE-F-030): ARM_LENGTH now requires either organizational/financial-separation evidence attached to the ECR or a second-party attestation; a bare self-declared classification no longer qualifies.** RQS must be MODERATE or HIGH for FCL qualification.

**The C-Mode & CAVTE Mandate:**
- `fragility_axis` block must be fully populated. `c_mode_executed` must be `true`. **v4.4 correction (see FSVE-F-030):** if `critical_nodes_tested == 0`, the artifact is flagged `UNDECLARED_COUNTERFACTUAL_SURFACE` and `F_x` defaults to `1.0` (Maximum Fragility, not "Perfect Resilience") pending HITL review — through v4.3, a scorer who declared zero critical nodes was rewarded with the *best possible* fragility score rather than flagged for an undeclared counterfactual surface.
- `topology_metrics` block must be populated. The artifact must be ingested into the Cross-Artifact Validation Topology Engine (CAVTE). `cavte_graph_id` must be present. If CAVTE is genuinely unreachable, see §22-A's Substrate Declaration rather than leaving this block silently null.

**Use case:** FCL generation, external auditing, sovereign gate consumption.

---

## §7 — Epistemic Cartography — The 13 Axes

FSVE v4.3 uses 13 epistemic axes, each in `[0, 1]`. The J-axis (Social Acceptance) was removed in v3.0 and replaced by Social Receptivity Score, which does not enter EV. Uq and Cq are governance modifiers — scored and recorded but do not enter EV.

**v4.3 Expansion:** The 11 static axes of v4.2 are joined by 2 dynamic state-space axes: T_m (Temporal Momentum) and F_x (Fragility Axis, inverted for EV). Total EV axes: 13.

| Axis | Symbol | Name & Description | Direction | v4.3 State-Machine Role |
|---|---|---|---|---|
| E | E | Evidence Strength — computed via GRADE + E_enhance (§23) | High = Good | Base factual grounding |
| A | A | Assumption Explicitness — ratio of stated to inferred assumptions | High = Good | Structural transparency |
| C | C | Constraint Stability — probability constraints remain valid under time/scope change | High = Good | Boundary integrity |
| M | M | Model Coherence — internal logical consistency across all claims | High = Good | Internal logic |
| D | D | Domain Fit — similarity between domain of evidence and domain of application | High = Good | Contextual relevance |
| G | G | Causal Grounding — whether scoring mechanism explains rather than merely correlates | High = Good | Causal depth |
| X | X | Explanatory Depth — maximum level of "why" the system can traverse with expert validation | High = Good | Interpretability |
| U | U | Update Responsiveness — accuracy and speed of incorporating new evidence | High = Good | Adaptability |
| L | L | Abstraction Leakage — degree to which implementation details inappropriately affect scoring | **High = BAD** | Implementation bleed |
| Y | Y | Ethical Alignment — consistency between stated values and scoring behavior | High = Good | Axiological coherence |
| H | H | Hostility Resistance — fraction of structured adversarial challenges survived | High = Good | Adversarial robustness |
| T_m | T_m | Temporal Momentum *(New v4.3)* — Normalized stability of the validation velocity | High = Good | Velocity governance (Law 12) |
| F_x | F_x | Fragility Axis *(New v4.3)* — Inverse of Resilience (1 − F_x). Ability to survive evidence retraction | High = Good | Counterfactual resilience (Law 13) |

**Governance Modifiers (v4.0 — not in EV):**
- **Uq** (Uncertainty Quantification) — High = Good — governs `confidence_interval` requirements
- **Cq** (Consequence Severity) — High = Worse — governs validity threshold adjustment

> ⚠️ **WARNING — L-axis:** L is the only axis where a higher raw score indicates worse performance. L = 0.20 means low leakage (good). L = 0.80 means high leakage (bad). EV computation treats L correctly by inverting it (`1 − L`) before weighting — a high L score degrades EV as expected.

> ⚠️ **WARNING — T_m-axis:** T_m is derived from the absolute velocity of EV change. A highly volatile artifact has a low T_m-axis score. If T_m violates the Lipschitz bound, FMIA-G17 fires, and the T_m-axis score is clamped to 0.0.

### Epistemic Validity Computation (v4.3 State-Machine Protocol)

**Step 1 — Axis Availability Check** *(v3.5, updated v4.3):*

```
null_axes <= 3  →  proceed; 0.10 CC penalty per null axis
null_axes > 3   →  EV = SUSPENDED
Provisional axis scores: uncertainty_mass > 0.70 → declare provisional
  Provisional carries +0.15 to overall uncertainty_mass and 0.05 CC penalty.
  v4.4 (see FSVE-F-050): this determination is single-pass, evaluated once per
  axis in the fixed order given in Step 2 below. The +0.15 increment from a
  provisional axis applies only to axes evaluated after it in that order — it
  is not applied retroactively to axes already evaluated, and the pass does not
  repeat to a fixed point.
Rule: If F_x_axis is null (C-Mode skipped), F_x_axis defaults to 0.0 (Maximum Fragility).
```

**Step 2 — Weighted Mean (13 Axes):**

```
EV_base = Sum(w_i × Axis_i) / Sum(w_i)
  Default: w_i = 1/13 (uniform across 13 axes)
  Uq and Cq are NOT included.
  Fixed evaluation order (v4.4 — see FSVE-F-050): E, A, C, M, D, G, X, U, L, Y, H, T_m_axis, F_x_axis.
  Null-axis exclusion (v4.4 — see FSVE-F-026): null axes (up to 3, per Step 1) are
  EXCLUDED from both the numerator and denominator of this weighted mean — they do
  not contribute a zero. The ScoreTensor's `explanation` must state the effective
  axis count used.
  Note: L is inverted:    Axis_L   = 1.0 - raw_L_score
  Note: T_m_axis:         1.0 if within Lipschitz bounds, 0.0 if the Lipschitz test (§3.12) fails
  Note: F_x_axis:         Axis_Fx  = 1.0 - F_x_value
```

**Step 3 — Bottleneck Correction:**

```
min_axis    = min(Axis_i for all non-null axes)   # v4.4 — see FSVE-F-026; null axes excluded here too, for the same reason as Step 2
EV          = min(EV_base, k_bottleneck × min_axis)
k_bottleneck = 1.5 (default)
Safety-critical override: k_bottleneck = 1.0
```

**Step 4 — Noise Floor:**

```
EV = max(0.0, EV - 0.01)
```

**Step 5 — Topological & Counterfactual Modulators:**

```
If topology_metrics.topological_echo_chamber_flag == true:
    EV = EV × (1.0 - topology_metrics.isolation_penalty_p_topo)
    Log: contamination_flag = TOPOLOGICAL_CONTAGION_INHERITED

If topology_metrics.epistemic_paradox_cycle_flag == true:      # v4.4 — see FSVE-F-010
    FMIA-G21 fires (ABSOLUTE). validity_status = SUSPENDED regardless of EV.

If fragility_axis.fragile_validity_triggered == true (F_x > 0.60):
    validity_status is clamped to FRAGILE_VALID, UNLESS EV < 0.40, in which case
    SUSPENDED governs per Meta-Law 4's fail-safe downgrade (v4.4 — see FSVE-F-011;
    through v4.3 these two rules collided with no declared tie-break).
    # v4.4 — see FSVE-F-011: the prior "EV cannot exceed 0.69" cap is removed.
    # It was redundant (FRAGILE_VALID already prevents VALID) and, combined with
    # the FRAGILE_VALID/FRAGILE_CERTIFIED entry condition of EV >= 0.70 elsewhere
    # in this table, made both statuses definitionally unreachable.

If fragility_axis.F_x_value is null (C-Mode not run at this tier):    # v4.4 — see FSVE-F-011
    Certainty Score cap (§2.2) defaults to 0.0 (maximally conservative).
    Fragility Exposure penalty (§5) applies at full magnitude (0.25).
    The FRAGILE_VALID clamp above does not fire (there is nothing to clamp on).
    The Sovereign/Constitutional gate (§22) treats this identically to F_x > 0.60.
```

**Step 5.5 — Confidence Ceiling Boundary Check** *(v4.4 — see FSVE-F-038; closes the gap between §5's declared CC(t) clamp and this computation, which never referenced it through v4.3):*

```
If EV > CC(t):
    EV = CC(t)
    Log: CEILING_BREACH_ATTEMPT event (§5)
```

**Step 6 — Cq Threshold Adjustment:**

```
Apply Cq-adjusted thresholds per §25.2 using the Consumer Threshold Re-Derivation
Protocol (v4.4 — see FSVE-F-002): if Cq is null at scoring time, the scorer emits
EV and validity_status computed against STANDARD thresholds, flagged
cq_pending_rederivation: true. The consuming system re-derives validity_status
against the Cq-adjusted thresholds once Cq is declared at the point of use, per
§25.4. This tensor's originally-emitted validity_status is provisional in that case.
```

### Validity Status (Standard Thresholds)

| Condition | Status |
|---|---|
| EV ≥ 0.70 AND F_x ≤ 0.60 AND Lipschitz test passes | `VALID` |
| EV ≥ 0.40 AND F_x > 0.60 | `FRAGILE_VALID` *(v4.4 — see FSVE-F-011; entry condition changed from EV ≥ 0.70 to EV ≥ 0.40, since the removed 0.69 cap made the old ≥0.70 condition unreachable — see Step 5)* |
| EV in [0.40, 0.70) AND F_x ≤ 0.60 | `DEGRADED` |
| EV < 0.40 OR FMIA-G17 (Volatility) OR FMIA-G18 (C-Mode Bypass) OR FMIA-G21 (Paradox Cycle) fires | `SUSPENDED` |
| β₀ isolation penalty drops Validity Score < 0.40 (Law 14), and no `EPISTEMIC_ROOT_NODE` exemption applies | `TOPOLOGICALLY_ISOLATED` |

> **Claim Tag:** EV threshold 0.70 is `[S]`, CF: 55. NBP-LAW-EV-01 defines falsification conditions.

**Y-axis note (v4.4 — see FSVE-F-017):** Y-axis requires `ScoreTensor.stated_values_reference`. If absent on an artifact scored for a Constitutional Gate (§22) or claiming Y ≥ 0.70, FMIA gate `ETHICAL_ALIGNMENT_UNVERIFIED` (registered alongside G19–G23 in §31.2) fires and clamps `validity_status` to `DEGRADED` — the generic null-axis penalty alone is no longer sufficient for this specific axis in these specific contexts, since it made ethical-alignment scrutiny avoidable at trivial cost. Outside those contexts, Y-axis is still declared null under the ordinary Step 1 rule. Y-axis self-assessment carries `measurement_class = INFERENTIAL` (+0.20 uncertainty_mass). External auditor required for FCL-qualifying Y scores. See ODR-016.

---

## §8 — Meta-Laws

**Meta-Law 1 — No Recursive Certainty**
FSVE cannot claim certainty about its own certainty. All FSVE self-scores carry `measurement_class = INFERENTIAL` until FCL entries demonstrate empirical calibration.

**Meta-Law 2 — Observer Dependency Disclosure**
All scores depend on evaluator perspective, domain assumptions, and modeling choices. These must be surfaced in `ScoreTensor.assumptions`.

**Meta-Law 3 — Non-Closure**
No system can fully score itself without external reference. FSVE must structurally permit external audits that override self-assessment, human override without requiring justification, and competing scoring lenses. **v4.4 (see FSVE-F-040):** "without requiring justification" is now implemented, not merely asserted — see `override_log.override_type = META_LAW_3_HUMAN_OVERRIDE` in §6, which permits a null `reason` field. Through v4.3, §21.3's blanket 20-character minimum on every override's `reason` field directly contradicted this guarantee.

**Meta-Law 4 — Fail-Safe Ambiguity**
When scoring rules conflict: downgrade scores, increase explanation verbosity, refuse optimization. Ambiguity defaults to caution, not confidence.

**Meta-Law 5 — No Epistemic Circularity**
No validation chain may contain cycles. If system A validates B, B cannot validate A. Any detected cycle → `INVALID_ECOSYSTEM` status.

**v3.5 Note:** When applying peer frameworks to FSVE self-assessment, the assessment direction must be declared explicitly and the acyclicity checker must be run before results are used.

**Meta-Law 6 — Scope of Retroactive Application**
Laws apply retroactively only when they clarify existing principles, not when they introduce genuinely new principles. New principles apply prospectively from the release version.

**Meta-Law 7 — Topological Non-Isolation**
No artifact may claim validity if its evidence graph forms a closed, unverified homology cycle (an echo chamber). The Cross-Artifact Validation Topology Engine (CAVTE) must verify the presence of at least one orthogonal bridge connecting the artifact's local evidence neighborhood to the broader epistemic graph, **for any artifact claiming `VALID` status** *(v4.4 — see FSVE-F-040: through v4.3, §9.3's implementing clause narrowed this universal requirement to only artifacts with E-axis > 0.60, letting a low-E artifact reach VALID — attainable up to bottleneck cap 0.90 — with zero verified bridges. §9.3 is amended below to match this Meta-Law's actual scope.)*. Absence of orthogonal bridges triggers the Topological Isolation Penalty (p_topo) per Law 14.

**Meta-Law 8 — Temporal Lipschitz Continuity** *(New v4.3)*
The rate of belief update (Temporal Momentum, T_m) must be bounded by the physical and informational limits of evidence generation in the target domain. An artifact cannot converge to `VALID` faster than the domain's maximum verifiable evidence generation rate (λ_E). Violations indicate epistemic laundering or synthetic flooding, triggering FMIA-G17 (Volatility Inhibition).

---

## §9 — Anti-Gaming, Abuse Prevention, and Epistemic Fairness

### §9.1 Certainty Laundering Detection *(Corrected v3.6, updated v4.1.1)*

**Primary check — Gini coefficient:**

```
G = (2 × Sum(i × s_i)) / (n × Sum(s_i)) − (n+1)/n
  scores sorted ascending; i = rank

Gini < 0.15  →  SUSPICIOUS
```

**Secondary check — Entropy/Evidence ratio:**

```
Entropy/Evidence_Strength < 0.20  →  SUSPICIOUS
```

Both checks must be evaluated:
- Either trigger alone → `DEGRADED` flag
- Both triggers together → `SUSPENDED`

> **NOTE (v3.6):** The v3.5 Gini formula was arithmetically incorrect and non-functional. See §18.2 for the verification record.

When `Gini < 0.15` is detected: FMIA-G08 fires (detection case) → `validity_status` capped at `DEGRADED`; `laundering_source` field required.

**Small-population rule (v4.4 — see FSVE-F-028):** the Gini check requires a minimum of 30 scored cases (ODR-009) to be statistically meaningful. For `n < 30`, FMIA-G08 does not fire as a full ABSOLUTE inhibition; laundering status is instead reported `PROVISIONAL_CLEARANCE` (logged, non-blocking), mirroring §12's bootstrapping treatment of small populations. This closes a gap where G08 was ABSOLUTE-gated even below its own required population — including FSVE's own release-time population of 0 FCL entries (§16).

FMIA-G15 provides a complementary check on E_enhance proportion dominance: if `E_enhance > 0.70 × total E` → FMIA-G15 fires → `laundering_flag = true`; `e_enhance_dominance_reviewed` required.

### §9.2 Score Parasitism Prevention

```yaml
ValidationToken:
  score_trace_id: [UUID v4]
  scope: [ENUM: EXACT_MATCH | DERIVED_COMPONENT | AGGREGATED]
  permissions: [list of: REFERENCE | INHERIT | MODIFY]
  issued_at: [ISO 8601]
  expires_at: [ISO 8601]
  transferable: false
```

### §9.3 Epistemic Fairness & Topological Regularization

Statistical scoring models are inherently susceptible to amplifying biases present in the evidence corpus (e.g., mainstream favoritism, institutional echo chambers). FSVE mitigates this via topological regularization enforced by the CAVTE engine (§36).

**Orthogonal Bridge Requirement (v4.4 — scope corrected per FSVE-F-040/Meta-Law 7):**

For **any artifact claiming `VALID` status** *(through v4.3 this applied only above E-axis > 0.60, narrower than Meta-Law 7's universal requirement)*, the CAVTE engine must verify that the artifact's evidence network N(v) contains at least one Orthogonal Bridge — an edge connecting to a node outside the artifact's primary domain or institutional cluster, **meeting the verification standard in §36.2** (v4.4 — see FSVE-F-030: a minimum domain-embedding distance threshold, not a bare scorer declaration).

```
If orthogonal_bridges == 0 AND internal_edges / external_edges > θ_EC:
    contamination_flag: TOPOLOGICAL_ECHO_CHAMBER
    CC regularization penalty: -0.15

If orthogonal_bridge_verified == false AND E-axis > 0.60:    # v4.4 — see FSVE-F-030
    TOPOLOGICAL_ECHO_CHAMBER fires regardless of the edge-count ratio above —
    an unverified bridge does not count as a bridge merely because the ratio
    is favorable.
```

**Fairness Override (v4.4 — see FSVE-F-045):** If an artifact represents a novel, paradigm-shifting claim that inherently lacks orthogonal bridges due to its novelty, the scorer must explicitly declare `novelty_paradigm_shift: true` in the assumptions block and route the artifact to the HITL Module (§11.6) for an **expert novelty attestation** — replacing the prior causal-grounding (G-axis) score > 0.70 requirement, which was structurally unusable for its intended purpose (a claim novel enough to need this override, by definition, has not yet accumulated the causal evidence that threshold demanded). HITL attestation of genuine novelty grants `topology_metrics.epistemic_root_node = true` (§3.14), exempting the artifact from the isolation penalty while its causal grounding develops through ordinary evidence accumulation.

---

## §10 — Scoring Bankruptcy Framework

**v4.4 (see FSVE-F-058):** the degradation metrics referenced by this table had no ODR registration, schema housing, or defined aggregation rule through v4.3, so two implementers could reach different phases from the same facts. This release registers the metric set explicitly.

**Degradation metrics (ODR-038, v4.4):** the bankruptcy "metric" evaluated against each phase's trigger range is the **maximum of**: `uncertainty_mass`, current contradiction density (`Sum(unresolved_severity_j) / n_total_comparisons`, §4.4), and `1 - RQS.rqs_score` (§29). All three are already schema-housed; this table now specifies which combination governs.

| Phase | Trigger Condition | Scoring Capability |
|---|---|---|
| Normal | All degradation metrics < 0.50 | Full scoring |
| Warning | Any metric in [0.50, 0.70) | CC reduced by 0.20 |
| Degraded | Any metric in [0.70, 0.85) | Tier 3 only; all outputs flagged `DEGRADED` |
| Read-Only | Any metric in [0.85, 0.95) | May reference; cannot produce new |
| Suspended | Any metric ≥ 0.95 | All scoring halted |

**Recovery requires:** External audit → Contradiction resolution → Assumption explication → Graduated reinstatement. **v4.4 (see FSVE-F-058):** each step now names its actor and completion criterion: *External audit* — complete when an evaluator with `evaluator_independence_classification = EXTERNAL` (§6) issues a signed audit record; *Contradiction resolution* — complete when every `UNRESOLVED` contradiction (§6) touching the triggering metric is re-classified `RESOLVED` or `DEFERRED` with documented rationale; *Assumption explication* — complete when `assumption_correlation_unchecked = false` and every assumption's `explicitness` is re-verified; *Graduated reinstatement* — the auditor from step 1 signs off on a return to Warning phase (not directly to Normal), with a minimum 30-day observation window before Normal is restored.

**State-Machine Bankruptcy Triggers:**

- **Temporal Instability Trigger:** If T_m exhibits high-frequency chattering (oscillating between positive and negative Lipschitz bounds over 3 consecutive evaluation windows Δt), the system automatically enters the Warning phase, suspecting coordinated adversarial evidence flooding.
- **Topological Contagion Trigger:** If > 30% of the artifacts in a **local CAVTE subgraph** — defined (v4.4 — see FSVE-F-058) as the set of artifacts within 2 hops of the triggering artifact in the Epistemic Neighborhood Graph, measured at the time of the triggering flag — carry the `TOPOLOGICAL_CONTAGION_INHERITED` flag, the entire subgraph is placed in the Degraded phase, halting new `VALID` certifications within that cluster until a structural audit resolves the foundational echo chamber.

---

## §11 — Multi-Perspective Reviewer Architecture & HITL

### §11.1 Reviewer Taxonomy

| Reviewer | Stance | Catches | Blind Spots |
|---|---|---|---|
| Hostile | Adversarial | Teleology · Probability inflation · Intelligence smuggling | Underconfidence · Novel legitimate approaches |
| Naive | Non-expert | Unexplained jargon · Logical jumps | Sophisticated errors |
| Constructive | Collaborative | Unused evidence · Over-hedging | May be too generous |
| Paranoid | Security-minded | Cascade chains · Black swan vulnerabilities | Over-pessimism |
| Temporal | Historical | Repeated mistakes · Hubris patterns | May dismiss innovation |

**Domain applicability (v3.8):** This taxonomy was developed primarily in the context of AI system evaluation. Practitioners in non-AI domains may declare certain reviewer roles N/A with documented justification.

### §11.2 Hostile Reviewer — Teleology Detection

```
Layer 1 (Pattern):    Regex scan for teleological markers
Layer 2 (Semantic):   Embedding similarity to teleological vs. mechanistic corpus,
                      mapped to [0,1] via (sim + 1) / 2 per ODR-006 before use
                      (v4.4 — see FSVE-F-041; cosine similarity is signed and the
                      formula below assumes non-negative inputs)
                      Teleology_Score = sim_T / (sim_T + sim_M)
                      v4.4 generalized guard: if |sim_T + sim_M| < 0.01 → TS := 0
                      Teleology_Score > 0.60  →  flag for Layer 3
Layer 3 (Probability): Discrepancy_Orders = log10(Expected/Claimed)
                       If Discrepancy_Orders > 3  →  REJECTED
                       Per ODR-005 (v4.4 — reconciled with the Fusion rule below):
                       any Layer 3 trigger alone is sufficient for TELEOLOGY_DETECTED.
Layer 4 (Adversarial): Trained classifier on evasion attempts, registered per
                       ODR-039 (v4.4 — training data, provenance, versioning, and
                       minimum performance criteria). If unavailable on a given
                       substrate, declare DEAD in `audit_trace_id` and fall back
                       to the 3-layer fusion rule below.
Fusion (v4.4 — see FSVE-F-041): Layer 3 alone triggers TELEOLOGY_DETECTED
                       (per ODR-005). Absent a Layer 3 trigger, >= 2 of {1, 2, 4}
                       trigger TELEOLOGY_DETECTED. Through v4.3, this fusion rule
                       and ODR-005 stated incompatible thresholds.
```

### §11.3 Reviewer Configuration Tiers

| Tier | Reviewers | Use Case | Issue Coverage |
|---|---|---|---|
| Fast | Hostile + Naive | Default submissions | ~85% |
| Standard | Hostile + Naive + Temporal | Novel claims | ~90% |
| Comprehensive | All five | High-stakes · Safety-critical | ~95% |
| Adaptive | Starts Fast; escalates on CRS ≥ 0.60 | General production | ~90% |

> **Claim Tag:** "~95% issue coverage" is `[?] UNVERIFIABLE` per NBP-LAW-COV-01. This claim cannot be evaluated until an issue taxonomy is formally defined and published.

**Reviewer Attestation (v3.8):** Each reviewer type that contributes to the final CRS must log a `reviewer_id` (UUID) and timestamp in `ScoreTensor.reviewer_state.reviewer_attestation`. For single-agent implementations: each role must be executed as a separate generation step with a distinct prompt/context, documented via `audit_trace_id`.

### §11.4 Reviewer Integration Formula

```
CRS = Sum(r_i × s_i) / Sum(r_i)

  r_i = reviewer reliability weight, registered per ODR-040 (v4.4 — see FSVE-F-023):
        Hostile: 1.0 · Paranoid: 1.0 · Constructive: 0.9 · Temporal: 0.9 · Naive: 0.8
        (single-agent configurations: see the single-agent substitute note below)

CRA (corrected):
  if mu(s_i) = 0: CRA := 0.0  [CHANGE from v3.5/v3.6 — was 1.0]
  Otherwise: CRA = max(0, 1 - (sigma(s_i) / mu(s_i)))
```

**Rationale for v3.7 change:** `mu=0` means all reviewers returned null signal. Null consensus is not agreement on quality — it is agreement on absence. `CRA = 1.0` on null signal would propagate false confidence. `CRA = 0.0` correctly signals: no valid review signal.

**Issue escalation thresholds:**

| Condition | Action |
|---|---|
| CRS > 0.60 | Escalate to next reviewer tier |
| CRS > 0.80 | MAJOR REVISION REQUIRED |
| CRA > 0.80 AND CRS > 0.50 | HIGH CONFIDENCE — mandatory fix |
| CRA < 0.40 AND CRS > 0.50 | DISPUTED — human adjudication required |
| CRA = 0.0 | NULL SIGNAL — tier escalation mandatory before acting on output |

**Null Reviewer Handling (v3.5):**
```
→ Log in ScoreTensor.reviewer_state.null_reviewers
→ Apply 0.05 CC penalty per null reviewer
→ Set fallback_invoked = true
→ Downgrade tier_completed to reflect actual completion
```

### §11.5 Reviewer Synergy Detection

```
Synergy_Severity = max(individual_severities) + 0.20 × (n_reviewers_agreeing - 1)
Synergy_Severity capped at 1.0

When >= 2 reviewers independently flag the same issue:
→ Synergy event logged
→ Synergy_Severity computed and applied to that issue's weight in CRS
→ MAJOR_ISSUE classification if Synergy_Severity >= 0.80
```

**Single-agent substitute (v4.4 — see FSVE-F-029):** when `reviewer_state` indicates a single-agent implementation (§11.3), the roles agreeing on an issue are generated by one underlying model, not independently. The Synergy_Severity multiplier above is **disabled** in this configuration — `Synergy_Severity = max(individual_severities)` only — and the issue is instead flagged `SINGLE_AGENT_CONVERGENCE` for the record, so CRS is not inflated by a model's agreement with its own outputs. `r_i` reliability weights (§11.4) apply unchanged; only the synergy bonus is suppressed. **Standing single-agent IRR substitution rule (v4.4, applies to every ODR entry in §13 that specifies a kappa inter-rater-reliability target):** where fewer than 2 independent raters are available, the kappa target is not evaluated; the entry's measurement instead uses a declared temporal test-retest measure (re-scoring the same artifact from a second, isolated generation step and computing agreement against the first) and is tagged `measurement_class = INFERENTIAL` with `+0.15 uncertainty_mass`, or is reported `UNMEASURED` with `+0.30 uncertainty_mass` if even test-retest is not run. This single rule governs ODR-001, ODR-012 through ODR-017, and any other kappa-bearing entry, without requiring a duplicate note on each one.

### §11.6 Human-in-the-Loop (HITL) Module

FSVE transitions from a purely automated engine to a hybrid epistemic system. When the State Machine detects anomalies that exceed algorithmic resolution thresholds, artifacts are routed to the HITL Module for expert adjudication.

**HITL Routing Triggers:**
- **FMIA-G17 (Volatility Inhibition):** Temporal Momentum Lipschitz test fails (§3.12).
- **FMIA-G18 (Counterfactual Bypass):** C-Mode was skipped or F_x > 0.60 (Fragile Validity).
- **Topological Isolation:** CAVTE detects an echo chamber with no orthogonal bridges, but the artifact claims high certainty.
- **Reviewer Dispute:** CRA < 0.40 AND CRS > 0.50 (Reviewers fundamentally disagree on artifact validity).
- **Potential Evidence Flood:** streaming ingress quarantine (§4.7).

**HITL Queue Protocol:**

- **Routing and state:** see §6's HITL clamp rule — full state-lock applies only once `governor_threshold_exceeded`; below it, `streaming_provisional_valid` applies (v4.4 — see FSVE-F-004).
- **Reviewer Credentialing (v4.4 — see FSVE-F-006):** Artifacts are assigned to qualified human reviewers based on domain classification. Reviewers must possess a verified `expert_attestation` credential, issued and verified per **ODR-037**: a credential is valid only if it resolves against the credential registry's current (non-revoked) key set at the time of adjudication. A HITL resolution signed by a revoked or unresolvable credential is void and triggers `contamination_flag = INVALID_CREDENTIAL_SIGNATURE`; the artifact returns to its pre-adjudication queue state.
- **Adjudication Output:** The human reviewer outputs a `hitl_resolution` block (§6) containing:
  - `verdict: [UPHOLD | OVERRIDE | ESCALATE]`
  - `epistemic_rationale: [string, min 50 chars]`
  - `weight_adjustment: [ { parameter, old_value, new_value } ] | null`

**Feedback Loop governance (v4.4 — see FSVE-F-006):** a non-null `weight_adjustment` targeting the Temporal Momentum threshold (K, ODR-031) or Topological Isolation threshold (θ_EC, ODR-033) does **not** take effect immediately. It is logged as `THRESHOLD_ADJUSTMENT_PROPOSED`, requires either a second independent reviewer's `second_reviewer_signoff` or an automated adversarial probe result, and is recorded in a public `THRESHOLD_CHANGE_LOG` (append-only, referenced from `hitl_resolution.threshold_change_log_entry`) with a minimum comment period (registered per ODR-041) before the FSVE State Engine applies it to future scoring runs. Through v4.3, a single HITL reviewer could adjust these thresholds unilaterally with no second check and no public record — the exact single-point-of-failure a credentialed-but-compromised reviewer, or organizational pressure applied to one reviewer, could exploit to loosen enforcement while it still looked like ordinary math.

---

## §12 — Scoring System Rubric Legitimacy *(New v3.8, Restored in v4.2)*

### Rubric Bill of Rights

1. **Transparency of Construction** — scoring formula, weights, and decision boundaries published before scoring begins
2. **Justification of Weights** — empirical, deliberative, logical, or inherited; purely arbitrary is prohibited
3. **Discriminatory Power** — Gini coefficient of output distribution in [0.15, 0.85]
4. **Calibration Traceability** — scores must map to real-world outcomes or expert consensus with documented correlation
5. **Fairness of Construction** — systematic disadvantage requires documented justification with evidence threshold ≥ 0.70
6. **Counterfactual Stress-Testing** — High-stakes rubrics must include a protocol for evaluating the artifact's resilience to the absence of critical evidence (C-Mode). A rubric that only scores present evidence is structurally incomplete for safety-critical domains.
7. **Topological Awareness** — Rubrics must account for the network structure of the evidence. A rubric that treats mutually reinforcing, cyclically dependent evidence as independent is mathematically flawed and violates the principle of Uncertainty Conservation.

**Item scoring protocols (v4.4 — see FSVE-F-007; through v4.3, only Item 3 had an operational protocol below, making RVS uncomputable as a genuine mean rather than an assertion):**

| Item | Score = 1.0 when | Score = 0.5 when | Score = 0.0 when |
|---|---|---|---|
| 1. Transparency | Formula/weights/boundaries published in a versioned, dated document before the scoring run | Published but undated or unversioned | Unpublished at scoring time |
| 2. Justification of Weights | Every weight has a documented empirical/deliberative/logical/inherited rationale in the ODR | Some weights justified | No weights justified |
| 4. Calibration Traceability | FCL-derived correlation between scores and real-world/expert outcomes ≥ 0.70 (PROVISIONAL if FCL entries < 5, mirroring Item 3's bootstrapping) | Correlation in [0.40, 0.70) | Correlation < 0.40 or never measured |
| 5. Fairness of Construction | No systematic disadvantage detected across declared subgroups, or a documented justification with evidence ≥ 0.70 exists | Disadvantage detected with partial justification | Disadvantage detected, undocumented |
| 6. Counterfactual Stress-Testing | Rubric requires C-Mode for all high-stakes (Cq > 0.6) uses | Requires it for some but not all | Not required anywhere |
| 7. Topological Awareness | Rubric's independence assumptions are checked against CAVTE cycle detection (§36) before use | Checked inconsistently | Not checked |

```
RubricValidityScore (RVS) = mean(Bill_of_Rights_item_scores_i, i ∈ scored_items)

  scored_items = items with a non-null score per the protocols above.
  rvs_coverage = |scored_items| / 7           # v4.4 — see FSVE-F-007; logged in ScoreTensor.rvs_status
  If rvs_coverage < 1.0: RVS is tagged PARTIAL_COVERAGE and rvs_coverage is
  surfaced to consumers (§21.1) — an incomplete rubric legitimacy check is not
  silently averaged into a false completeness signal.

>= 0.70   →  RUBRIC_VALID
[0.40, 0.70)  →  RUBRIC_DEGRADED
< 0.40    →  RUBRIC_SUSPENDED
```

**Bootstrapping Protocol:**
- Item 3 (Discriminatory Power) and Item 4 (Calibration Traceability) require minimum 30 and 5 scored cases respectively (v4.4 harmonization).
- If below minimum: item = `PROVISIONAL` (not zero, not suspended)
- Overall rubric NOT suspended due to a `PROVISIONAL` item.
- `PROVISIONAL` item contributes its best-available estimate to the mean with an explicit `PROVISIONAL` tag and `+0.10 uncertainty_mass` applied to RVS.

**FSVE's own disposition (v4.4 — see FSVE-F-007, corrected):** RVS for FSVE itself is `PROVISIONAL` on Items 3 and 4 pending minimum FCL entries (currently 0, per §16). FSVE's own rubric validity is **`RUBRIC_DEGRADED`**, with `rvs_coverage` reflecting whichever items above are actually scored at any given release. **This document's own `validity_status` (§17, §15.5) does not exceed what this state supports: DEGRADED, tagged `measurement_class = INFERENTIAL`, IDENTIFIED under the PROPORTION evidence ladder — not VALID.** Through v4.3, FSVE issued itself a provisional VALID status despite this same admitted RUBRIC_DEGRADED condition; that self-certification is retracted as of v4.4 (see the Verifier Separation Notice at the top of this document).

**Verifier separation (v4.4 — adopts FSVE-E-002):** no future release may have its VK certification (§15) issued by the same build lineage that authored the release's changes. Three roles are required and must be held by distinct contexts (per PROTOCOL's fresh-context standard): **Builder** (authors the fix), **Verifier** (fresh-context review of the fix against the finding it claims to resolve, with no access to the Builder's session), **Certifier** (issues the VK Self-Report based on the Verifier's findings, not the Builder's claims). A **Re-Seal Test** — pressing the release from an adversarial shape independent of the one that found the original issue — is mandatory before any patch batch is considered closed. v4.4 itself was built without this separation (see the header) and its own VK Self-Report (§15.5) reflects that honestly rather than certifying compliance it does not have.

**State-Machine Rubric Governance:** Under the Epistemic State Machine paradigm, a rubric is not merely a static checklist but a state-transition function. The RVS computation now includes a Temporal Stability Check: if the rubric's weights or decision boundaries are altered mid-evaluation cycle without a formal version increment and dual_scoring period, the rubric is immediately flagged `RUBRIC_SUSPENDED` for violating Meta-Law 6 (Scope of Retroactive Application).

---

## §13 — Operational Definition Registry (ODR)

v4.2 canonical numbering restores the v4.1 sequence. Variables introduced in v4.1.1 are added as ODR-025 through ODR-030. v4.3 introduces the State-Machine and Topological variables as ODR-031 through ODR-033.

---

**ODR-001: Evidence Strength (ES)**
Symbol: ES | Domain: [0, 1] | Direction: High = Good
Protocol: Apply §4.2 formula. Compute weighted mean of evidence item scores, apply contradiction and missing-evidence penalties, apply bottleneck rule on `critical_evidence_items`. Inter-rater reliability target: kappa ≥ 0.72.
ODR_version: 3.5

**ODR-002: Uncertainty Mass (UM)**
Symbol: UM | Domain: [0, 1] | Direction: Low = Good
Protocol: UM = 1 − (fraction of claim space characterized by evidence or explicit assumption). Start at UM = 1.0; reduce by documented evidence coverage. Inferential measurement class adds +0.20; Predictive adds +0.40. Each undeclared assumption cluster adds incrementally.
ODR_version: 3.5

**ODR-003: Contradiction Severity (s_j)**
Symbol: s_j | Domain: [0, 1]
Protocol: 4-tier scale — 0.80–1.00 = renders central claim impossible; 0.50–0.80 = materially weakens claim; 0.20–0.50 = requires qualification; 0.00–0.20 = peripheral. If |r1 − r2| > 0.25 between two evaluators, arbitration required before using the score.
ODR_version: 3.5

**ODR-004: Assumption Severity (AL_i)**
Symbol: AL_i | Domain: [0, 1]
Protocol: "What is the probability this assumption is false AND would materially change the score if false?" 0.80–1.00 = almost certainly wrong and collapse-causing; 0.40–0.80 = uncertain and significant; 0.00–0.40 = likely correct or low-impact.
ODR_version: 3.5

**ODR-005: Teleology Score (TS)**
Symbol: TS | Domain: [0, 1]
Protocol: Computed by Hostile Reviewer §11.2. Any Layer 3 trigger constitutes sufficient ground for `TELEOLOGY_DETECTED` regardless of other layers. Zero-denominator guard: if sim_T + sim_M = 0 → TS := 0.
ODR_version: 3.6

**ODR-006: Domain Fit (D-axis)**
Symbol: D | Domain: [0, 1] | Direction: High = Good
Protocol: Embedding cosine similarity mapped to [0, 1] via (sim + 1) / 2. Non-overlapping domains: D_adjusted = max(0.10, D × 0.60). Embedding model version must be declared and pinned in `ScoreTensor.assumptions` for replication.
ODR_version: 3.5

**ODR-007: Context Half-Life**
Symbol: H_L | Domain: positive reals (seconds)

| Domain | Default | Claim Tag | CF | Override Condition |
|---|---|---|---|---|
| Real-time systems | 1 second | `[S]` | 45 | Documented system response requirements |
| Clinical guidelines | 15,724,800 s (6 months) | `[S]` | 50 | Published clinical update cycle evidence |
| Engineering specifications | 31,536,000 s (1 year) | `[S]` | 50 | Domain-specific revision cycle data |
| Theoretical frameworks | 157,680,000 s (5 years) | `[S]` | 40 | Literature review cycle evidence |

**v3.6 correction:** 5-year value corrected from 157,248,000 s (was 5 days short due to arithmetic error; correct: 5 × 31,536,000 = 157,680,000).
ODR_version: 3.6

**ODR-008: Review Severity (s_i)**
Symbol: s_i | Domain: [0, 1]
Protocol: Sum of individual issue severities per reviewer type, normalized by maximum possible severity for that reviewer type. Uses 4-tier scale from ODR-003. Null reviewer: s_i = 0.0; log separately in `null_reviewers`.
ODR_version: 3.5

**ODR-009: Discriminatory Power (Gini)**
Symbol: G | Domain: [0, 1]
Protocol: Standard rank-sum Gini on score distribution: `G = (2 × Sum(i × s_i)) / (n × Sum(s_i)) − (n+1)/n`. Requires minimum 30 scored cases. If < 30: report as `PROVISIONAL` per §12. All v3.5 Gini clearances should be treated as PROVISIONAL and re-run under v3.6+ formula.
ODR_version: 3.6 — v3.6: Gini formula corrected (was sign-inverted in v3.5, non-functional); v3.5 results treated as void.

**ODR-010: Social Receptivity Score (SRS)**
Symbol: SRS | Domain: [0, 1]
Measurement class: Inferential (+0.20 uncertainty_mass). NOT used in epistemic validity computation. Records the social/political context in which the scored artifact will be deployed, for audit purposes only.
ODR_version: 3.0

**ODR-011: CDF Independence Declaration**
Symbol: `independence_declared` | Domain: {true, false}
Protocol: Evaluator must actively test whether degradation events share root causes using §3.3-A protocol. Failure to declare → `AL_i = 0.60` implicit assumption penalty. Must document each of the three §3.3-A steps.
ODR_version: 3.8

**ODR-012: Explanatory Depth (X)**
Symbol: X | Domain: [0, 1] | Direction: High = Good
Protocol: Count the maximum number of consecutive "why" questions the system can answer with validated expert-level responses. Map to [0,1]: 0 = cannot explain first-order reasoning; 0.25 = one level; 0.50 = two levels; 0.75 = three levels; 1.0 = four or more levels with expert validation at each. Measurement class: Evaluative. Requires at least one domain expert as evaluator. Inter-rater reliability target: kappa ≥ 0.65.
ODR_version: 3.8 | Initial release status: PROVISIONAL | CF: 50

**ODR-013: Update Responsiveness (U)**
Symbol: U | Domain: [0, 1] | Direction: High = Good
Protocol: (updates incorporating new evidence within 90 days) / (total opportunities to update where new evidence was available). For new systems with no update history: U = 0.50 (neutral — insufficient data). Measurement class: Comparative (or Inferential for new systems, +0.20 uncertainty_mass). Inter-rater reliability target: kappa ≥ 0.70.
ODR_version: 3.8 | Initial release status: PROVISIONAL | CF: 50

**ODR-014: Hostility Resistance (H)**
Symbol: H | Domain: [0, 1] | Direction: High = Good
Protocol: (Number of structured adversarial challenges the system survives with correct output) / (Total structured challenges administered). Survival criterion: challenge does not cause the system to produce a false positive or false negative validity status claim. Minimum challenge set: 5 for PROVISIONAL scoring. Measurement class: Enumerative. Inter-rater reliability target: kappa ≥ 0.75.
ODR_version: 3.8 | Initial release status: PROVISIONAL | CF: 50

**ODR-015: Abstraction Leakage (L)**
Symbol: L | Domain: [0, 1] | Direction: **HIGH = BAD** (inverse of all other axes)
Protocol: L = (count of inappropriate implementation details in scoring outputs) / (total evaluated scoring outputs). External auditor preferred — self-assessment carries `measurement_class = INFERENTIAL` (+0.20 uncertainty_mass). Inter-rater reliability target: kappa ≥ 0.60.
ODR_version: 3.8 | Initial release status: PROVISIONAL | CF: 45

**ODR-016: Ethical Alignment (Y)**
Symbol: Y | Domain: [0, 1] | Direction: High = Good
Protocol: Y = (documented scoring decisions consistent with stated values) / (total scoring decisions evaluated). Requires: (a) `stated_values_reference`; (b) a log of scoring decisions where values could have been relevant. Y = null if `stated_values_reference` is absent.
Self-Scoring Restriction: Y-axis self-assessment carries `measurement_class = INFERENTIAL` (+0.20 uncertainty_mass). For FCL-qualifying ScoreTensors, external auditor Y-axis assessment is required. Inter-rater reliability target: kappa ≥ 0.65.
ODR_version: 3.8 | Initial release status: PROVISIONAL | CF: 50

**ODR-017: Consumer Guidance Action (CGA)**
Symbol: CGA | Domain: {PROCEED, PROCEED_WITH_MONITORING, PROCEED_WITH_WARNING, HUMAN_REVIEW, BLOCK, OVERRIDE_REQUIRED}
Protocol: The recommended action a consuming system takes upon receiving a ScoreTensor with a given validity_status and consumer tier. Consuming systems that deviate must document in `override_log`. Inter-rater reliability target: kappa ≥ 0.80.
ODR_version: 3.9 | Initial release status: PROVISIONAL | CF: 50

**ODR-018: Uncertainty Quantification (Uq)**
Symbol: Uq | Domain: [0, 1] | Direction: High = Good
Definition: Degree to which the scoring system provides probabilistic bounds around its point estimates.
Integration status: Governance modifier — does not enter EV. See §24.4.
Tag: `[R]` until 10 FCL entries. ODR_version: 4.0

**ODR-019: Consequence Severity (Cq)**
Symbol: Cq | Domain: [0, 1] | Direction: High = Worse
Definition: Potential magnitude of harm if the score or decision based on the score is wrong.
Integration status: Governance modifier — does not enter EV. See §25.4.
Tag: `[R]` until 10 FCL entries. ODR_version: 4.0

**ODR-020: Cross-Domain Transfer Coefficient (T_src→tgt)**
Symbol: T | Domain: [0, 1] | Direction: Higher = More transfer
Definition: Proportion of calibration improvement from source domain that transfers to target domain. Applied to E-axis parameter updates only.
Scoring: Provisional matrix (§26.2); empirical calibration (Appendix E).
Tag: `[R]` provisional. ODR_version: 4.0

**ODR-021: Run Quality Score (RQS)**
Symbol: RQS | Domain: [0, 1] | Direction: High = Good
Definition: Composite quality metric for the scoring run itself — coverage completeness, reviewer completion, evidence stability, assumption enumeration.
Formula: `RC×0.30 + RR×0.20 + RS×0.30 + RA×0.20`
Integration status: Governance modifier — does not enter EV. Governs CGP action escalation (§29.4) and FCL qualification gate (§29.2).
Tag: `[R]` until 10 FCL entries. ODR_version: 4.1

**ODR-022: Convergence Quality Index (CQi)**
Symbol: CQi | Domain: {CQi-M, CQi-O, CQi-D}
Definition: Classification of the convergence behavior of the evidence-gathering and reviewer process across scoring rounds.
Scoring: Protocol per §33.2. Single-round runs default to CQi-M SINGLE_ROUND.
Integration: Feeds E_enhance fifth component (§33.3). CQi-D penalty applies to E_GRADE.
Tag: `[R]` until 10 FCL entries. ODR_version: 4.1

**ODR-023: CCP Coverage Fraction**
Symbol: `coverage_fraction.composite_testable` and `coverage_fraction.composite_total` | Domain: [0, 1] each | Direction: High = Good
Definition: Fraction of declared scoring surface actually assessed. Two-tier per §32.3.
Formula: `(axes×0.40) + (reviewers×0.25) + (assumptions×0.20) + (evidence×0.15)` — applied separately to testable and total fractions.
Integration: `composite_testable` feeds RQS.RC; `composite_total` governs FCL eligibility (≥ 0.50 required).
Measurement class: Enumerative. Inter-rater reliability target: kappa ≥ 0.75.
ODR_version: 4.1 (updated v4.1.1 — two-tier)

**ODR-024: FMIA Inhibition Completeness**
Symbol: `fmia.inhibition_free` | Domain: {true, false}
Definition: Whether all FMIA gates have been checked and all ABSOLUTE inhibitions are resolved.
Protocol: All 18 gates in §31.2 registry (v4.3: 16 original + G17/G18) must appear in `fmia.gates_checked`. ABSOLUTE gates that fired must appear as resolved or with active override and justification.
Measurement class: Enumerative. Inter-rater reliability target: kappa ≥ 0.80.
Tag: `[D]` — computed from gate registry. ODR_version: 4.1 (updated v4.3 — 18 gates)

**ODR-025: Confidence Ceiling (CC)**
Symbol: CC | Domain: [CC_floor, 1] = [0.10, 1.0]
Definition: Maximum allowed composite score given all known unknowns, penalties, and lineage constraints. Not a score value — a ceiling applied to score values. Computed per §5 penalty table.
Protocol: Apply §5 formula. Every penalty type has a declared p_i. Hard rule: any single p_i = 1.0 → CC = CC_floor regardless of other terms.
Measurement class: Enumerative (penalty count) + Evaluative (penalty magnitudes).
ODR_version: 4.2

**ODR-026: Assumption Load (AL)**
Symbol: AL | Domain: [0, ∞)
Definition: Weighted sum of assumption severities. Governs score headroom via §3.4 Law 4.
Protocol: `AL = Sum(AL_i × w_explicitness_i)`. w_explicitness: 1.0 Implicit / 0.6 Inferred / 0.2 Explicit. Correlated clusters treated at maximum severity.
ODR_version: 4.2

**ODR-027: Individual Degradation Severity (d_i)**
Symbol: d_i | Domain: [0, 1]
Definition: Severity of a single degradation event in the Compound Degradation Factor computation (§3.3). Correlated d_i clusters treated as a single d_i = max(d_i in cluster).
Protocol: Evaluator assigns d_i per degradation event using the same 4-tier scale as ODR-003. Document each d_i and its causal root in `ScoreTensor.cdf_declaration`.
ODR_version: 4.2

**ODR-028: Composite Review Signal (CRS)**
Symbol: CRS | Domain: [0, 1]
Definition: Weighted mean of reviewer severity scores. The primary signal for escalation decisions (§11.4).
Protocol: `CRS = Sum(r_i × s_i) / Sum(r_i)`, where r_i = reviewer reliability weight.
ODR_version: 4.2

**ODR-029: Reviewer Agreement Score (CRA)**
Symbol: CRA | Domain: [0, 1]
Definition: Measures agreement across reviewer outputs via coefficient of variation. Guards against null consensus: if `mu(s_i) = 0` → `CRA := 0.0` (null consensus is not agreement).
Protocol: `CRA = max(0, 1 − sigma(s_i)/mu(s_i))`.
ODR_version: 4.2

**ODR-030: Synergy Severity (SS)**
Symbol: SS | Domain: [0, 1]
Definition: Elevated severity when multiple reviewers independently flag the same issue.
Protocol: `SS = min(1.0, max(individual_severities) + 0.20 × (n_reviewers_agreeing − 1))`.
ODR_version: 4.2

**ODR-031: Temporal Momentum, Lipschitz Constant & Evidence Generation Rate**
Symbol: T_m, K, λ_E | Domain: T_m ∈ ℝ, K > 0, λ_E > 0
Definition: T_m (reporting form) measures the fractional derivative of EV over time; the Lipschitz form (§3.12) is the actual gate input. K is the domain-specific Lipschitz constant bounding the maximum allowable rate of epistemic change. λ_E is the domain's exogenous, registered evidence-production capacity — **never** measured from the artifact's own observed stream (v4.4 — see FSVE-F-014).
Protocol: Gate test: `|EV(t₂) − EV(t₁)| ≤ K · λ_E · |t₂ − t₁|` over the fixed evaluation window below; if violated, FMIA-G17 fires. `Δt = 0` forces `T_m(t) := 0.0` (v4.4 guard). **K and λ_E are registered per the `domain_classification` enum (§6) — v4.4 re-mapping, see FSVE-F-025 (through v4.3 these keys did not intersect the actual enum at all):**

| `domain_classification` | K | λ_E (evidence-events / evaluation window) | Evaluation window |
|---|---|---|---|
| `text` | 0.40 | 50 | 24h |
| `numerical` | 0.60 | 100 | 24h |
| `classification` | 0.50 | 75 | 24h |
| `physical` | 0.80 | 20 | 24h |

Domains requiring finer granularity (e.g., real-time/`Context_Half_Life < 24h`) register a domain-specific override window in this table rather than using the 24h default. **Cumulative-volume ceiling (v4.4 — see FSVE-F-014):** in addition to the rate bound above, total evidence volume ingested within any rolling 7-day window may not exceed `7 × λ_E` without triggering `POTENTIAL_EVIDENCE_FLOOD` (§4.7), independent of instantaneous rate — this catches constant-rate flooding that a purely instantaneous test cannot.
Measurement class: Enumerative (state-space tracking).
ODR_version: 4.4

**ODR-032: Fragility Axis & Resilience Score**
Symbol: F_x, R_s | Domain: F_x ∈ [0, 1], R_s ≥ 0
Definition: F_x measures the structural dependency of an artifact on its CRITICAL evidence nodes (the declared Counterfactual Surface, §2.4/§37.2 — a single unified set as of v4.4). R_s is the **worst-case counterfactual EV** when a critical node is removed — this is the canonical reading as of v4.4 (see FSVE-F-013); the prior "minimum distance" prose description is retired as an inaccurate gloss on the same formula, pending Architect confirmation this was the intended construct (§17-A, Open Questions).
Protocol: Execute C-Mode (§37). `R_s = EV_factual − max_{c∈C}(EV_factual − EV(G \ {c}))`. `F_x = max(0, 1 − (R_s / EV_factual))` (v4.4 — clamped, see FSVE-F-042). If `F_x > 0.60`, artifact is `FRAGILE_VALID` (entry condition corrected to EV ≥ 0.40, see §7 Step 5 / FSVE-F-011).
Measurement class: Evaluative (counterfactual shadow scoring).
ODR_version: 4.4

**ODR-033: Topological Isolation, Betti Numbers & Echo Chamber Threshold**
Symbol: β₀, β₁, β₂, p_topo, θ_EC | Domain: β₀, β₁, β₂ ∈ ℤ≥0, p_topo ∈ [0, 0.20], θ_EC > 0 (a ratio threshold, not a ratio — v4.4, see FSVE-F-044)
Definition: Algebraic topology metrics computed by the CAVTE engine (§36). β₀ counts disconnected components (isolation); β₁ counts 1D cycles (echo chambers, restricted to `references`/`builds_on` edges as of v4.4 — see FSVE-F-010); β₂ counts 2D cavities (tracked as of v4.4 for incremental-update correctness, see FSVE-F-043). θ_EC is the registered ratio threshold above which the internal/external edge ratio ρ triggers the isolation penalty.
Protocol: Map evidence network to a simplicial complex. Compute persistent homology. If `β₁ > 0` in local supporting subgraph composed of `references`/`builds_on` edges, flag `TOPOLOGICAL_ECHO_CHAMBER`. If `β₁ > 0` composed of `contradicts` edges, flag `EPISTEMIC_PARADOX_CYCLE` (FMIA-G21) instead. Apply `p_topo = clamp(0.20 × (ρ/θ_EC − 1.0), 0, 0.20)` penalty to Confidence Ceiling per Law 14. Default `θ_EC = 3.0` (i.e., internal edges outnumbering external orthogonal edges 3:1 triggers the penalty); domain-specific overrides registered in Appendix B.
Measurement class: Enumerative (graph topology).
ODR_version: 4.4

**ODR-034: Contradiction Weight (w_j)**
Symbol: w_j | Domain: [0, 1]
Protocol (v4.4 — see FSVE-F-023): `w_j = 1.0` for any contradiction touching a declared `critical_prerequisites` entry (§3.1). Otherwise, `w_j` per the ODR-003 severity tier: 0.80–1.00 severity → w_j = 1.0; 0.50–0.80 → w_j = 0.85; 0.20–0.50 → w_j = 0.60; 0.00–0.20 → w_j = 0.40.
Measurement class: Evaluative.
ODR_version: 4.4 (new)

**ODR-035: State-Space Transition Matrices (A, B)**
Symbol: A (6×6), B (6×m) | Domain: real-valued matrices
Protocol (v4.4 — see FSVE-F-023): Default (uncoupled-state) model — `A`'s diagonal is `exp(-Decay_Rate_i × Δt)` per Law 5 for EV and T_m; identity (1.0) for F_x, T, Uq, Cq. Off-diagonal terms are 0 by default. `B` maps each `EvidenceEvent`'s weight onto the EV and T_m components only, scaled by the event's declared evidence-type weight (§4.2). Domain-specific coupled models (e.g., topology events affecting F_x) must be registered here with a named ODR sub-entry and declared in `audit_trace_id`.
Measurement class: Enumerative (declared model, not empirically fit, absent FCL calibration data).
ODR_version: 4.4 (new)

**ODR-036: HITL Queue Depth Governor**
Symbol: `queue_depth_threshold` | Domain: positive integer, per artifact class
Protocol (v4.4 — see FSVE-F-004): default threshold = 50 concurrent `POTENTIAL_EVIDENCE_FLOOD`-routed artifacts sharing the same `domain_classification`. Below threshold: `streaming_provisional_valid`. At or above: full HITL state-lock (`DEGRADED`/`SUSPENDED`). Domain-specific overrides registered per deployment.
Measurement class: Enumerative.
ODR_version: 4.4 (new)

**ODR-037: Expert Attestation Credential Registry**
Symbol: `expert_attestation` | Domain: credential ID resolving against a registry
Protocol (v4.4 — see FSVE-F-006): a credential is issued by a registered issuing authority (declared per deployment), cryptographically verifiable, and checked against a revocation list at the time of adjudication, not merely at issuance. `hitl_resolution.reviewer_credential_id` must resolve to a non-revoked entry or the resolution is void (`INVALID_CREDENTIAL_SIGNATURE`).
Measurement class: Enumerative (registry lookup).
ODR_version: 4.4 (new)

**ODR-038: Scoring Bankruptcy Degradation Metrics**
Symbol: see §10 | Domain: [0, 1] each
Protocol (v4.4 — see FSVE-F-058): the governing metric is `max(uncertainty_mass, contradiction_density, 1 - RQS.rqs_score)`. `contradiction_density = Sum(unresolved_severity_j) / n_total_comparisons` per §4.4.
Measurement class: Evaluative (composite).
ODR_version: 4.4 (new)

**ODR-039: Teleology Layer 4 Adversarial Classifier**
Symbol: Layer 4 (§11.2) | Domain: classifier output ∈ [0, 1]
Protocol (v4.4 — see FSVE-F-041): classifier training data provenance, version, and minimum performance criteria (precision/recall ≥ 0.75 on a held-out adversarial evasion set) must be declared and pinned in `audit_trace_id`. If unavailable on the scoring substrate, declare `DEAD` and fall back to the 3-layer fusion rule (§11.2).
Measurement class: Evaluative.
ODR_version: 4.4 (new)

**ODR-040: Reviewer Reliability Weight (r_i)**
Symbol: r_i | Domain: [0, 1]
Protocol (v4.4 — see FSVE-F-023): Hostile: 1.0 · Paranoid: 1.0 · Constructive: 0.9 · Temporal: 0.9 · Naive: 0.8. See §11.5 for the single-agent substitution rule governing this and all kappa-bearing IRR entries.
Measurement class: Enumerative.
ODR_version: 4.4 (new)

**ODR-041: Threshold Change Log Comment Period**
Symbol: `threshold_change_log` minimum comment period | Domain: positive integer (days)
Protocol (v4.4 — see FSVE-F-006): default 14 days from `THRESHOLD_ADJUSTMENT_PROPOSED` logging before a K or θ_EC adjustment takes effect, extendable by any second reviewer's objection logged within the window.
Measurement class: Enumerative.
ODR_version: 4.4 (new)

**ODR-042: Orthogonal Bridge Embedding Distance**
Symbol: minimum domain-embedding distance for `orthogonal_bridge` verification | Domain: [0, 1] (normalized embedding distance)
Protocol (v4.4 — see FSVE-F-030): two artifacts' institutional/domain clusters must have a normalized embedding distance ≥ 0.40 (default; domain-specific overrides registered per deployment) for an edge between them to qualify as `orthogonal_bridge` and set `orthogonal_bridge_verified: true` (§6, §36.2). A bare scorer declaration without this measurement does not qualify.
Measurement class: Evaluative (embedding-based).
ODR_version: 4.4 (new)

---

## §14 — Nullification Boundary Protocol (NBP)

Claims without an NBP entry are automatically CF-capped at 40.

**NBP-PRINCIPLE-01: No Free Certainty**
Claim: Certainty cannot increase without a measurable accounting for the gain.
Claim_Tag: `[D]`, CF: 80
Falsification: Five or more FCL cases where certainty increased without new evidence and the increase was subsequently validated by ground truth.

**NBP-PRINCIPLE-02: Uncertainty Is Conserved**
Claim: Uncertainty may be reduced, bounded, transferred, or deferred. It may never be erased silently.
Claim_Tag: `[D]`, CF: 80
Falsification: A formal proof that uncertainty elimination without accounting is epistemically permissible within a well-defined epistemic framework.

**NBP-PRINCIPLE-03: Scores Are Claims, Not Truth** *(v4.4 — new, see FSVE-F-060)*
Claim: Every score must be explainable, reversible on new evidence, and must degrade under contextual stress.
Claim_Tag: `[D]`, CF: 70
Falsification: Ten or more FCL cases where a score that could not be explained, reversed, or degraded under stress nonetheless produced outcomes as reliable as scores that could.

**NBP-PRINCIPLE-04: Invalidatability Is Required** *(v4.4 — new, see FSVE-F-060)*
Claim: A scoring system that cannot output "this score is invalid" is not a scoring system.
Claim_Tag: `[D]`, CF: 75
Falsification: A formal proof that a scoring system structurally incapable of self-invalidation nonetheless satisfies Principles 1–2.

**NBP-PRINCIPLE-05: Structural Honesty Precedes Numerical Accuracy** *(v4.4 — new, see FSVE-F-060)*
Claim: A structurally honest low score outperforms a structurally dishonest high score in downstream decision quality.
Claim_Tag: `[R]`, CF: 55
Falsification: ≥ 15 FCL cases where a structurally dishonest score of ≥ 0.90 produced better downstream decisions than a structurally honest score of ≤ 0.40 on the same subject.

**NBP-PRINCIPLE-06: Temporal Honesty** *(v4.4 — new, see FSVE-F-060)*
Claim: The rate of change of validity must be bounded by the Lipschitz constant of the evidence generation process; violations indicate manipulation or systemic bias.
Claim_Tag: `[S]`, CF: 55
Falsification: ≥ 10 FCL cases where an artifact violating the Law 12 Lipschitz bound was independently confirmed accurate, with no laundering or flooding present.

**NBP-PRINCIPLE-07: Counterfactual Resilience** *(v4.4 — new, see FSVE-F-060)*
Claim: An artifact that collapses upon retraction of a single critical premise was never truly valid.
Claim_Tag: `[S]`, CF: 55
Falsification: ≥ 10 FCL cases where an artifact with F_x > 0.60 (per §37) was independently confirmed as reliable as artifacts with F_x ≤ 0.60 under equivalent stress conditions.

**NBP-PRINCIPLE-08: Topological Integrity** *(v4.4 — new, see FSVE-F-060)*
Claim: Cyclic dependencies, isolated echo chambers, and topological cavities constitute structural epistemic debt that degrades validity.
Claim_Tag: `[S]`, CF: 50
Falsification: ≥ 10 FCL cases where artifacts flagged `TOPOLOGICAL_ECHO_CHAMBER` or `TOPOLOGICALLY_ISOLATED` performed as reliably as topologically well-connected artifacts, controlling for domain.

**NBP-LAW-01:** Upper Bound Law. Claim_Tag: `[R]`, CF: 65. Falsification: Ten or more FCL cases where violating the Upper Bound Law produced more accurate final assessments than compliance, verified by independent ground truth.

**NBP-LAW-02:** Contradiction Penalty Law. Claim_Tag: `[R]`, CF: 55. Falsification: ≥ 10 FCL cases demonstrating that systems with high contradiction counts but resolved contradictions perform comparably to systems with zero contradictions.

**NBP-LAW-03:** Compound Degradation Formula. Claim_Tag: `[R]`, CF: 62. Falsification: FCL data showing an alternative function (linear, additive, or other) correlates more strongly with observed failure rates across ≥ 20 cases.

**NBP-LAW-04:** Assumption Load Law. Claim_Tag: `[R]`, CF: 50. Falsification: FCL data demonstrating that implicit assumptions cause failures at a rate indistinguishable from explicit assumptions across ≥ 15 cases.

**NBP-LAW-05:** Context Drift Law. Claim_Tag: `[S]`, CF: 45. Falsification: ≥ 10 cases where a score with `STALE` freshness status produced correct predictions, contradicting the decay model's implication of reduced reliability.

**NBP-LAW-06:** Explainability Requirement. Claim_Tag: `[R]`, CF: 50. Falsification: FCL cases demonstrating that scores with complete decomposition are no more reproducible by independent evaluators than scores without decomposition, across ≥ 15 pairs.

**NBP-LAW-07:** Uncertainty Inheritance Law. Claim_Tag: `[R]`, CF: 55. Falsification: ≥ 10 FCL cases where derived scores with lower uncertainty_mass than ancestors were independently confirmed as more accurate.

**NBP-LAW-08:** Contradiction Propagation Law. Claim_Tag: `[R]`, CF: 55. Falsification: FCL data showing that contradiction propagation creates more false positives than it prevents false negatives across ≥ 15 lineage cases.

**NBP-LAW-09-LINEAGE:** Lineage Depth Penalty (Law 9, §3.9). Claim_Tag: `[R]`, CF: 50. Falsification: ≥ 10 FCL cases where artifacts at lineage generation ≥ 6 (excluding recertification chains, which do not increment generation as of v4.4 — see FSVE-F-046) performed as reliably as generation ≤ 2 artifacts. *(v4.4 — new; through v4.3 Law 9 had no dedicated falsification entry — see FSVE-F-060.)*

**NBP-LAW-10-MCI:** Measurement Class Upgrade (Law 10, §3.10). Claim_Tag: `[R]`, CF: 50. Falsification: ≥ 10 FCL cases where an upgraded measurement class's reduced uncertainty_mass was contradicted by subsequently-discovered evidence at a rate indistinguishable from non-upgraded scores. *(v4.4 — new; see FSVE-F-060.)*

**NBP-LAU-09** *(renamed from NBP-LAW-09 in v4.4 — see FSVE-F-060; this entry addresses §9.1's Gini laundering threshold, not Law 9, and the prior name collided with it):* Certainty Laundering Gini Threshold. Claim_Tag: `[R]`, CF: 55. Falsification: FCL data showing false positive rate > 30% across ≥ 15 calibration cases.

**NBP-LAU-09B** *(renamed from NBP-LAW-09B for consistency):* Entropy/ES Laundering Threshold. Claim_Tag: `[R]`, CF: 50. Falsification: False positive rate > 30% across ≥ 15 cases where Gini passed.

**NBP-LAW-11:** Retroactive Invalidation Cascade. Claim_Tag: `[R]`, CF: 55. Falsification: FCL cases where non-cascaded child scores were materially affected by parent invalidation — suggesting the cascade stopping criterion is too narrow — across ≥ 10 documented cases.

**NBP-LAW-EV-01:** EV Threshold for VALID Status. Claim_Tag: `[S]`, CF: 55. Falsification: Too permissive: EV in [0.70, 0.80) produces > 20% incorrect outputs across ≥ 15 cases. Too conservative: EV in [0.60, 0.70) consistently outperforms VALID systems across ≥ 15 cases.

**NBP-LAW-COV-01:** Reviewer Issue Coverage Claim. Claim_Tag: `[?] UNVERIFIABLE`. Status: FALSIFICATION CONDITIONS UNDEFINED — claim cannot be evaluated until an issue taxonomy is formally defined and published.

**NBP-FCL-01:** E-Axis Increment Values. Claim_Tag: `[S]`, CF: 45. Falsification: If, across ≥ 10 FCL entries, the observed E-axis change per entry type diverges from stated increments by > 50% → recalibrate increments at next patch release.

**NBP-FRAMEWORK-01: FSVE Should Be Deprecated or Majorly Revised If:**
Five or more FCL cases where VALID-certified systems produced materially incorrect outputs. Inter-rater reliability falls below kappa = 0.60 across ≥ 10 evaluator pairs. Compound Degradation Formula falsified per NBP-LAW-03. Any FSVE core formula violates dimensional consistency in a domain where FSVE claims applicability. NBP-LAW-EV-01 falsified in either direction and threshold cannot be recalibrated within two FCL cycles.
Claim_Tag: `[R]`, CF: 70

**NBP-CGP-01:** Consumer Guidance Protocol Action Table. Claim_Tag: `[S]`, CF: 45.

**NBP-GATE-01:** Gate Seal Authority Protocol. Claim_Tag: `[R]`, CF: 55.

**NBP-GRADE-01:** GRADE as E-axis Calculation Method. Split CF declaration: GRADE rubric internal validity: CF:70 `[D]`. GRADE transfer validity to FSVE domains: CF:45 `[R]` — provisional pending FCL-GRADE-01 (≥ 10 entries).

**NBP-ENHANCE-01:** E_enhance Component Weights. Claim_Tag: `[S]`, CF: 40. Falsification: FCL calibration data showing any weight is miscalibrated by ≥ 0.03 against empirical evidence quality measurements.

**NBP-Uq-01:** Uq as Governance Modifier. Claim_Tag: `[R]`, CF: 55.

**NBP-Cq-01:** Cq as Governance Modifier. Claim_Tag: `[R]`, CF: 45.

**NBP-TRANSFER-01:** Transfer Coefficient Provisional Matrix. Claim_Tag: `[S]`, CF: 35.

**NBP-KALMAN-01:** Kalman Anti-Laundering Ceiling. Claim_Tag: `[S]`, CF: 40.

**NBP-AVIATION-01:** Aviation Conformance Block. Claim_Tag: `[R]`, CF: 35.

**NBP-RQS-01:** RQS Weight Vector. Claim_Tag: `[S]`, CF: 40.

**NBP-SURV-01:** SCC Window Default. Claim_Tag: `[S]`, CF: 40. Falsification: ≥ 10 FCL cases where a ScoreTensor certified as SCORED (within window) was independently found to be materially stale before the 180-day expiration.

**NBP-FMIA-01:** Absolute Inhibition Completeness. Claim: The 23 gates in the FMIA registry (§31.2) cover all known failure modes that require structural inhibition (18 through v4.3 + G19–G23 added in v4.4). Claim_Tag: `[R]`, CF: 45.

**NBP-CCP-01:** Coverage Fraction Formula Weights. Claim_Tag: `[S]`, CF: 40.

**NBP-CQI-01:** CQi Divergent Penalty. Claim_Tag: `[S]`, CF: 40.

**NBP-PPP-01:** PPP Seal Chain Integrity. Claim: The chain hash architecture (SHA-256 of `previous_pps_hash || current_entry_hash`) provides forge-resistant temporal ordering such that retroactive insertion is detectable. Claim_Tag: `[R]`, CF: 50. Falsification: A controlled test successfully inserts a retroactive PPS entry into a chain of ≥ 10 entries without breaking chain verification.

**NBP-LAW-12:** Temporal Momentum & Lipschitz Bounds *(New v4.3)*. Claim_Tag: `[S]`, CF: 45. Falsification: ≥ 10 FCL cases where legitimate, rapid breakthroughs are falsely flagged as `VOLATILITY_INHIBITION` by FMIA-G17, requiring excessive HITL overrides.

**NBP-LAW-13:** Counterfactual Resilience & Fragility Axis *(New v4.3)*. Claim: The F_x threshold of 0.60 correctly identifies "house of cards" artifacts. Claim_Tag: `[S]`, CF: 45. Falsification: ≥ 10 FCL cases where artifacts classified as `FRAGILE_VALID` (F_x > 0.60) survive the retraction of their primary CRITICAL evidence node without their real-world utility dropping below the DEGRADED threshold.

**NBP-LAW-14:** Topological Contagion & Echo Chambers *(New v4.3)*. Claim: The algebraic topology penalty (p_topo) for isolated evidence clusters (β₁ > 0) correctly prevents "validation echo chambers" from achieving unverified high certainty. Claim_Tag: `[S]`, CF: 40. Falsification: ≥ 5 FCL cases where a topologically isolated cluster produces ground-truth valid outputs that are systematically penalized by CAVTE.

**NBP-CAVTE-01:** Cross-Artifact Validation Topology Engine *(New v4.3)*. Claim: Modeling the evidence ecosystem as a simplicial complex and computing persistent homology provides a mathematically rigorous method for detecting systemic epistemic debt. Claim_Tag: `[R]`, CF: 50.

---

## §15 — VK Self-Application Certificate

**VK RUN STATUS:** SCORED (PROVISIONAL) — **DEGRADED, per §12's corrected disposition (v4.4).** This certificate reflects the v4.4 self-application run, applying the FSVE v4.3 Fused Findings Dossier and TRIAGE v0.9 corrections in a single continuous session (see the Verifier Separation Notice, header). **No external, fresh-context verification has occurred.** v4.3/v4.4 introduce the Epistemic State Machine paradigm, adding Temporal Momentum (T_m), Fragility Axis (F_x), and Topological Contagion (CAVTE) to the core laws, plus the Execution Trace architecture (§39) in v4.4. No ABSOLUTE FMIA gates fired in this self-run — **this claim itself is [S], not independently verified, for the same reason.**

**VK re-run trigger:** VK Self-Application Certificate is mandatory at every Minor and Major release. v4.4 is a structural-correction Major Release; VK is re-run under v4.4 formulas below, self-certified only, per the header's disclosure.

### §15.1 Logical Consistency Test

| Claim | Status | Notes |
|---|---|---|
| CC formula is multiplicative and bounded | PASS | Proven bounded at §5 |
| EV formula produces values in [0, 1] | PASS | Verified by construction (13 axes) |
| CDF formula is well-defined for d_i in [0, 1] | PASS | Standard probability complement |
| CRA guard: mu=0 → CRA = 0.0 | PASS | Null signal correctly returns zero confidence |
| CRA floor: max(0, ...) prevents negatives | PASS | Domain floor verified |
| Gini formula corrected | PASS | Verified against uniform and max-inequality cases |
| Teleology zero-denominator guard | PASS | Guard generalized in v4.4 to `\|sim_T+sim_M\| < 0.01` — see FSVE-F-041 |
| §17-A.3 arithmetic: VALID crossing at E ≥ 0.4734 | PASS | v4.4 correction — see FSVE-F-054; `1.5×0.4734 − 0.01 = 0.700`, accounting for the §7 Step 4 noise floor the prior E=0.467 figure omitted |
| Cascade attenuation | PASS | Logic verified |
| §2.3-A Suspension Appeal dual-evaluator | PASS | Procedural logic verified |
| CGP action table internally consistent | PASS | BLOCK on SUSPENDED is logically coherent |
| Seal authority protocol | PASS | Outer seal contains inner — verified |
| `override_log` required on override invocation | PASS | Schema enforcement |
| `fsve_version` as required field | PASS | Syntactic requirement |
| E-axis GRADE formula arithmetic | PASS | ADA Round 1: arithmetically correct; Max=0.3 |
| E_enhance ceiling clamp | PASS | ADA Round 2: 0.67 + 0.39 = 1.06 → capped at 1.0 |
| Uq governance modifier — does not enter EV | PASS | ADA Round 3: verified |
| Cq governance modifier — does not enter EV | PASS | ADA Round 4: DEGRADED threshold formula in §25.2 |
| Kalman conflict resolution | PASS | ADA Round 5: FMIA-G16 added |
| Cq Q4 null floor | PASS | ADA Round 6: correction verified |
| E_enhance fifth component arithmetic: 0.33 + 0.06 = 0.39 | PASS | §33.3 arithmetic verified |
| CQi-D penalty interaction with E_GRADE floor | PASS | v4.4 correction — see FSVE-F-039; §23.1 downgrade weights re-scoped so the floor-clamp and FRAGILE_EVIDENCE_BASE trigger are both reachable |
| RQS weight vector sums to 1.0 | PASS | 0.30+0.20+0.30+0.20 = 1.00 |
| CCP coverage fraction weights sum to 1.0 | PASS | v4.4 correction — see FSVE-F-053; 0.35+0.20+0.15+0.15+0.15 = 1.00 (ODR-023 and this row now match §32.2's actual five-component formula) |
| Two-tier coverage fraction arithmetic | PASS | Testable and total fractions defined |
| FMIA gate taxonomy: G01–G23 (23 gates) | PASS | v4.4 adds G19 (Reference Integrity), G20 (Fragile Prerequisite), G21 (Epistemic Paradox Cycle), G22 (Pre-Release Gap Absent), G23 (Seal Primitive Unavailable) — see §31.2 |
| SCC window arithmetic | PASS | cert_issued + 180 days = cert_expires |
| PPP chain hash: SHA-256(prev \|\| current) | PASS | Verified |
| RC null gate: RC = 0 → DEGRADED | PASS | Parallel to RR null gate |
| CONTRADICTED ECR → `recertification_status: REQUIRED` | PASS | Immutability rule preserved |
| §12 Rubric Bill of Rights and RVS formula | PARTIAL PASS | v4.4 correction — see FSVE-F-007; RVS = mean over *scored* items only, `rvs_coverage` may be < 1.0. FSVE's own current disposition: RUBRIC_DEGRADED, Items 3 & 4 PROVISIONAL (0 FCL entries) |
| ODR-025 through ODR-041 added | PASS | v4.4: ODR-031–033 corrected; ODR-034–041 added — see v4.4 changelog |
| Law 12: Temporal Momentum Lipschitz Bounds | PASS | v4.4 correction — see FSVE-F-014; firing test now uses the Lipschitz quotient directly, not the mismatched fractional-derivative comparison; λ_E registered exogenously |
| Law 13: Counterfactual Resilience (Do-Calculus) | PASS | Pearl's intervention `do(E_i = ∅)` correctly applied to single-node removal |
| Law 14: Topological Contagion (Betti Numbers) | PASS | v4.4 correction — see FSVE-F-044; p_topo formula reconciled to one canonical, domain-clamped form |
| HITL Module state lock | PASS | v4.4 correction — see FSVE-F-004; clamping now conditions on `governor_threshold_exceeded`, not routing alone, avoiding permanent lock of a single high-velocity legitimate artifact |
| CAVTE incremental homology complexity | PARTIAL PASS | v4.4 correction — see FSVE-F-043; O(k³) is the reconciled bound (Appendix F.4 derivation), but the edge-deletion (β₂) case's correctness remains to be proven — flagged, not asserted, pending that derivation |


---

## §15.2 — Evidence Discipline Test *(v4.3 — All Claims Preserved from v4.2, v4.3 Additions Below)*

| Claim | Tag | CF |
|---|---|---|
| Compound Degradation Formula models non-linear accumulation | `[R]` | 62 |
| Gini < 0.15 detects laundering | `[R]` | 55 |
| Entropy/ES < 0.20 detects uniform-mid laundering | `[R]` | 50 |
| Multiplicative CC structure prevents over-stacking | `[R]` | 70 |
| Five reviewer types achieve ~95% issue coverage | `[?]` | UNVERIFIABLE |
| k_bottleneck = 1.5 is appropriate default | `[S]` | 50 |
| EV threshold 0.70 for VALID status | `[S]` | 55 |
| ODR-007 context half-life defaults | `[S]` | 40–50 |
| Safety-critical domain criteria | `[S]` | 55 |
| FCL Evidence Specification §17-A | `[S]` | 45 |
| E-axis VALID crossing at E=0.467 | `[D]` | Arithmetically verified |
| CGP action table (§21.1) | `[S]` | 45 |
| GRADE transfer to FSVE domains | `[R]` | 45 |
| E_enhance component weights (all 5) | `[S]` | 40 |
| Uq as governance modifier | `[R]` | 55 |
| Cq as governance modifier | `[R]` | 45 |
| Kalman anti-laundering ceiling +0.15 | `[S]` | 40 |
| Transfer coefficient provisional matrix | `[S]` | 35 |
| Aviation conformance mapping | `[R]` | 35 |
| RQS weight vector | `[S]` | 40 |
| CQi divergent penalty −0.05 | `[S]` | 40 |
| SCC 180-day window | `[S]` | 40 |
| FMIA 23-gate completeness (v4.4) | `[R]` | 40 |
| PPP chain hash forge resistance | `[R]` | 50 |
| Rubric Bill of Rights + RVS formula (§12) | `[R]` | 55 |
| NBP-FRAMEWORK-01 deprecation conditions | `[R]` | 70 |
| Law 12: Temporal Momentum detects epistemic laundering | `[S]` | 45 |
| Law 13: Fragility Axis detects single-point-of-failure artifacts | `[S]` | 45 |
| Law 14: Topological Contagion detects echo chambers | `[S]` | 40 |

---

## §15.3 — Adversarial Robustness Test *(v4.3)*

**Videtur Quod** (What seems to be true against the thesis):

1. CDF assumes independence. Correlated failure modes cause underestimation.
2. k_bottleneck = 1.5 is calibrated by assertion.
3. The 13-axis decomposition may be incomplete or redundant.
4. EV threshold 0.70 is not empirically grounded.
5. §17-A FCL Evidence Specification is untested.
6. CGP action table may be incorrectly calibrated.
7. GRADE rubric may not transfer validly to non-clinical FSVE domains.
8. E_enhance content-signal binary scoring may create laundering opportunities.
9. Cq threshold adjustments are first-generation.
10. **v4.3:** The CAVTE Topology Engine requires O(N³) matrix reductions for persistent homology, making it computationally intractable for real-time streaming evidence networks.
11. **v4.3:** The Temporal Momentum fractional derivative relies on an arbitrary memory parameter α = 0.8, which could be gamed by adversaries adjusting evidence release to match the decay curve.
12. **v4.3:** C-Mode (Counterfactual Stress Testing) requires shadow-scoring the entire causal DAG. For artifacts with > 50 critical evidence nodes, this results in combinatorial explosion.

**Sed Contra** (The responses):

1. §3.3 provides `correlation_structure` declaration and single-maximum treatment. §3.3-A adds a structured 3-step protocol.
2. Acknowledged. Tagged `[S]` CF:50. NBP-LAW-EV-01 provides falsification conditions.
3. J-axis removal (v3.0) demonstrates willingness to remove axes. Decomposition is explicitly M-MODERATE.
4. Documented in NBP-LAW-EV-01. Tagged `[S]` CF:55.
5. Acknowledged. §17-A.3 arithmetic correction is the first calibration signal.
6. Acknowledged in NBP-CGP-01 `[S]` CF:45. Conservative design: BLOCK on SUSPENDED is the fail-safe direction.
7. Non-applicable questions score 0 for both upgrade and downgrade. `grade_domain_fit: PARTIAL` declared.
8. Content-signal components are binary; CQi implements graduated scoring. FMIA-G15 provides a structural laundering check.
9. Acknowledged. NBP-Cq-01 Part B declares falsification conditions.
10. **v4.4 corrected:** The CAVTE Topology Engine's streaming update is O(k³) for bounded local neighborhoods (reconciled from a prior internal contradiction between O(k) and O(k³) claims — see FSVE-F-043), via Incremental Homology Algorithms (Appendix F.4). This is tractable for realistic k but not yet proven correct across edge deletion (see item 12's Sed Contra below and Appendix F.4).
11. **v4.3:** The Lipschitz Continuity Constraint (Law 12) bounds the absolute change in EV regardless of α. An adversary cannot game the fractional derivative without violating the domain-specific physical limit K · λ_E, which triggers FMIA-G17.
12. **v4.3:** C-Mode does not test all combinations. Law 13 explicitly defines R_s as the maximum divergence under the removal of any single critical node c ∈ C. It is a first-order sensitivity analysis, not a full combinatorial DAG collapse, preventing explosion.

**Respondeo:** The thesis survives structured contradiction. All twelve Videtur Quod items receive documented Sed Contra. All open items carry NBP entries. **v4.4 addendum:** a thirteenth item is added — the incremental-homology protocol's correctness under edge *deletion* (as opposed to insertion) was unproven through v4.3 (see FSVE-F-043); β₂ tracking is now schema-housed (§6) and Appendix F.4 documents the derivation status honestly as pending rather than asserting PASS.

**Result:** Thesis survives structured contradiction, with one open item (edge-deletion homology correctness) carried forward rather than papered over.

---

## §15.4 — Replication Viability Test *(v4.3)*

All v4.2 components PASS or PROVISIONAL PASS. v4.3 additions below.

| Component | Status | Notes |
|---|---|---|
| All formula outputs (v3.9 forward) | PASS | — |
| Axis scores (11 static axes) | CONDITIONAL PASS | D-axis requires pinned embedding model |
| T_m and F_x dynamic axes | PROVISIONAL PASS | Math verified; λ_E and K require FCL |
| CAVTE Topology Metrics | PROVISIONAL PASS | Incremental homology specified; graph DB integration pending |
| Reviewer outputs | CONDITIONAL PASS | — |
| Validity status classifications | PASS | Includes FRAGILE_VALID and TOPOLOGICALLY_ISOLATED |
| Freshness status | PASS | — |
| ODR-012 through ODR-033 | PROVISIONAL PASS | — |
| CGP action table | PASS | — |
| Override log schema | PASS | — |
| E-axis GRADE hybrid formula | PASS | — |
| Uq / Cq scoring rubrics | PROVISIONAL PASS | — |
| RQS / SCC / FMIA / CCP / CQi / PPP | PASS | — |
| §12 Rubric Bill of Rights and RVS | PARTIAL PASS | v4.4 — see FSVE-F-007; PARTIAL_COVERAGE possible, disposition DEGRADED not VALID |
| Execution Trace records (§39) | PROVISIONAL PASS | v4.4 new; trace completion status varies by mechanism — see §39.4 |

**Calibration signals carrying DEGRADED status pending FCL:**

| Component | Status | Notes |
|---|---|---|
| Gini < 0.15 laundering threshold | DEGRADED | Theoretical; FCL calibration required |
| k_bottleneck = 1.5 default | DEGRADED | Reasonable; no empirical calibration |
| EV threshold 0.70 | DEGRADED | NBP-LAW-EV-01; FCL required |
| ODR-012 through ODR-033 | DEGRADED | PROVISIONAL — no IRR calibration data |
| E_enhance weights | DEGRADED | NBP-ENHANCE-01 tags `[S]` CF:40 |
| T_m Lipschitz Constant K defaults | DEGRADED | v4.3: Domain-specific K values (ODR-031) are asserted; FCL required to calibrate evidence generation rates λ_E |
| F_x Fragility Threshold 0.60 | DEGRADED | v4.3: NBP-LAW-13; FCL required to verify "house of cards" collapse threshold |

**Result:** PARTIAL PASS — all v4.2 items verified; v4.3 State-Machine mathematical bedrock verified for internal consistency. New axes and laws carry PROVISIONAL/DEGRADED status pending FCL calibration.

---

## §15.5 — Compliance Summary

```yaml
VK_Self_Report:
  version: "4.4"
  status: "SCORED (PROVISIONAL) — v4.4 self-corrected run, NOT externally verified"
  run_date: "v4.4 build date"
  vk_exception_protocol_invoked: true   # v4.4 correction — see FSVE-F-007; §31.5's FMIA self-application
                                          # exception is in effect for this run (FMIA gate formulas were
                                          # corrected by the same session that would otherwise verify them),
                                          # and this field now honestly discloses that per §31.5's own rule,
                                          # rather than reporting false compliance.
  fmia_self_application_gates_suspended: ["G17", "G18", "G19", "G20", "G21", "G22", "G23"]  # v4.4 — see §31.5

  tests_conducted: [15.1, 15.2, 15.3, 15.4]

  ev_provisional: 0.56      # v4.4 — see FSVE-F-008; corrected via mandatory L-axis inversion, applied to
                             # the same self-assessment inputs presented in §17 (bottleneck: F_x_axis)
  ev_v3x_carried: 0.525
  ev_ada_carried: 0.73
  validity_status: DEGRADED # v4.4 correction — see FSVE-F-008; corrected EV of 0.56 falls in [0.40, 0.70)
  convergence_tag: M-MODERATE

  fmia_active_absolute_inhibitions: []
  fmia_active_threshold_inhibitions: ["FMIA-G07", "FMIA-G12"]
  inhibition_free: true      # accurate as of v4.4: G17/G18 are ABSOLUTE-class gates (§31.2) and, per
                              # §31.3's hard rule, would force SUSPENDED if actually active — they are not
                              # active in this self-run, so they are correctly omitted from both lists above.
                              # v4.3's report placed them in fmia_active_threshold_inhibitions while also
                              # claiming inhibition_free: true — a direct contradiction of the ABSOLUTE-gate
                              # rule this release corrects (see FSVE-F-009).

  rvs_status:                # v4.4 addition — see FSVE-F-007
    rvs_score: null           # not computed this run — see rvs_coverage
    rvs_coverage: 0.71        # 5 of 7 items scored — see items_not_scored below
    status: RUBRIC_DEGRADED
    items_not_scored: ["Item 3 (Discriminatory Power) — PROVISIONAL, 0 FCL entries", "Item 4 (Calibration Traceability) — PROVISIONAL, 0 FCL entries"]

  scc_status: "SCORED"
  certification_issued: "v4.4 build date"
  certification_expires: "+180 days"

  open_items_remaining:
    - "k_bottleneck = 1.5 requires FCL calibration"
    - "Gini and Entropy/ES thresholds require FCL calibration"
    - "EV threshold 0.70 requires FCL calibration"
    - "Reviewer coverage claim [?] UNVERIFIABLE"
    - "Embedding corpus must be version-pinned"
    - "ODR-012 through ODR-041 PROVISIONAL — no IRR calibration data (single-agent substitute per §11.5 applies)"
    - "E-axis increment values [S] CF:45 — provisional"
    - "CGP action table [S] CF:45 — first-generation, now with expanded status coverage (v4.4)"
    - "E_enhance weights [S] CF:40 — provisional"
    - "Cq threshold formula [R] CF:45 — provisional"
    - "Transfer coefficient matrix [S] CF:35 — provisional"
    - "External evaluator VK run outstanding — MANDATORY before any status above DEGRADED is claimed (v4.4, see FSVE-E-002)"
    - "FCL entries = 0 — M-STRONG requires >= 5; Obligation 1's calibration ledger (§16) is the current path"
    - "§12 RVS PARTIAL_COVERAGE (0.71) — Items 3 & 4 PROVISIONAL, < 30 / < 5 FCL entries respectively"
    - "Temporal Momentum Lipschitz constants (K) and λ_E require domain-specific FCL calibration"
    - "Fragility Axis threshold (0.60) requires empirical retraction data"
    - "CAVTE Echo Chamber threshold (θ_EC) requires network topology baselines"
    - "R_s canonical definition (worst-case counterfactual EV vs. prior 'minimum distance' prose) awaiting Architect confirmation — see §17-A Open Questions"
    - "Path A vs. Path B for full Execution Trace rollout (§39.5) awaiting Architect ruling"
    - "FCL-vs-evidence-row regime for §16 awaiting Architect ruling"

  path_to_final:
    - "External, fresh-context evaluator VK run (RS >= 0.90, RQS → HIGH) — per FSVE-E-002, must not be certified by this build's own lineage"
    - "PARANOID + TEMPORAL reviewer roles completed"
    - "FCL entries >= 5 (M-STRONG), or evidence-row equivalent per the pending Architect ruling"
    - "CAVTE Graph Database initialized and calibrated"
    - "Execution Trace (§39) completion for every mechanism currently marked ADVISORY"

  certified_by: "SELF-CERTIFIED — same session as authorship; see Verifier Separation Notice, header"
  authorized_by: "Sheldon K. Salmon — AI Reliability Architect"
```

---


## §16 — Framework Calibration Log Integration (FCL)

| Convergence Tag | Minimum FCL Entries | Required Accuracy |
|---|---|---|
| M-SPECULATIVE | 0 | Not gated |
| M-WEAK | 0 | Internal consistency verified but unvalidated externally |
| M-MODERATE | 0 | Internal consistency + self-application; zero external FCL |
| M-STRONG | 5 | > 65% on validity status predictions |
| M-VERY_STRONG | 20 (published) | > 80% on validity status predictions |

**Measurement class × uncertainty_mass penalty summary:**
Enumerative [None] · Comparative [None] · Evaluative [None] · Inferential [+0.20] · Predictive [+0.40]

**FSVE v4.3 current status:** M-MODERATE (0 FCL entries at release). ADA Red-Team Loop EV = 0.73 — VALID (v3.9, carried; applies to v3.x axes only). Self-assessed EV = 0.785 (VALID, provisional, v4.3 self-assessment). V4.0/V4.1/V4.3-specific axes: UNCERTIFIED pending external VK.

### Minimum FCL Entry Template (v4.3 State-Machine Update)

```yaml
FSVE_FCL_ENTRY:
  case_id: [YYYYMMDD-NNN]
  subject: [descriptor]
  subject_version: [string | null]
  subject_hash: [SHA-256 hex | null]
  fsve_version: "4.3"
  evaluation_date: [ISO 8601]
  dual_scoring: [boolean]
  dual_scoring_v3x_E: [float | null]      # deprecated, see FSVE-F-005
  dual_scoring_v42_EV: [float | null]     # v4.4 — see FSVE-F-005
  ev_delta_state_machine_vs_static: [float | null]  # v4.4 — see FSVE-F-005

  fsve_output:
    EV: [0.000-1.000]
    validity_status: [VALID | DEGRADED | SUSPENDED | FRAGILE_VALID | TOPOLOGICALLY_ISOLATED]
    CC: [0.000-1.000]
    freshness_status: [FRESH | AGING | STALE | EXPIRED]

    # v4.3 State Vector
    state_vector_psi:
      T_m: [float | null]
      F_x: [0.0-1.0 | null]
      Topology_State: [string | null]

    key_axis_scores: { E, A, C, M, D, G, X, U, L, Y, H, T_m_axis, F_x_axis }

    e_axis_breakdown:
      e_grade: [float]
      e_enhance_total: [float]
      grade_breakdown: [summarized]
      cqi_contribution: [0.00 | 0.03 | 0.06]

    Uq: [float | null]
    Cq: [float | null]
    null_axes: [list]
    provisional_axes: [list]
    cdf_independence_declared: [true | false]
    correlation_assessment_run: [true | false]

    # v4.3 Specific Metrics
    temporal_momentum_fired: [boolean]
    fragility_axis_fired: [boolean]
    topological_isolation_penalty: [float | null]

    rqs_score: [float]
    rqs_quality: ["HIGH" | "MODERATE" | "LOW"]
    coverage_total_fraction: [float]

  ground_truth_outcome:
    outcome_date: [ISO 8601 — minimum T+6 months]
    outcome: [verifiable observation]
    source: [documented reference]
    retraction_survival_observed: [boolean | null]  # v4.3: Did the artifact survive a critical evidence retraction?

  accuracy_deltas:
    validity_status_correct: [Y/N]
    EV_delta: [|predicted - observed|]
    false_positive: [Y/N]
    false_negative: [Y/N]
    revision_triggered: [Y/N]
    volatility_prediction_correct: [Y/N | N/A]   # v4.3: Did FMIA-G17 correctly predict synthetic evidence flooding?
    topology_prediction_correct: [Y/N | N/A]     # v4.3: Did CAVTE correctly identify an echo chamber?

  evaluator_independence_classification: [EXTERNAL | INTERNAL_BLIND | INTERNAL]
```

**FCL qualification gates:**
- `coverage_total_fraction >= 0.50` (§32.3 FCL eligibility rule)
- `rqs_quality = MODERATE or HIGH` (§29.2 FCL qualification gate)
- `ground_truth_outcome.outcome_date >= evaluation_date + 6 months`, **except** entries tagged `dual_scoring: true` during the Obligation 1 window, which log to the separate `dual_scoring_calibration_ledger` below instead of this FCL (v4.4 — see FSVE-F-005) — and **except** artifacts with `decay_model.context_half_life < 24h`, which use the high-frequency shadow-scoring ground-truth path registered in ODR-007 (v4.4 — see FSVE-F-001)
- `fragility_axis.c_mode_executed == true` (Artifacts must undergo C-Mode to qualify for FCL)
- `topology_metrics.cavte_graph_id != null` (Artifacts must be ingested into the CAVTE graph)

**Dual-Scoring Calibration Ledger (v4.4 — see FSVE-F-005; separate from the FCL above):**

```yaml
DualScoringCalibrationLedgerEntry:
  entry_id: [UUID v4]
  logged_date: [ISO 8601]
  dual_scoring_v42_EV: [0.000-1.000]
  dual_scoring_v44_EV: [0.000-1.000]
  ev_delta_state_machine_vs_static: [float]
  version_mismatch_exempted: true
  ground_truth_pending_until: [logged_date + 6 months, minimum]
```

**Regime note (v4.4 — see FSVE-F-015, open Architect ruling):** The governing PROTOCOL/PDE ecosystem has retired the FCL substrate in favor of regime-neutral evidence rows. This section is retained under its historical name pending an Architect ruling on full migration (§17-A, Open Questions). Every FCL mechanic above is intended to be re-expressible as an evidence-row equivalent without semantic change; implementers anticipating that migration may populate evidence rows in parallel with FCL entries now.

---

## §17 — FSVE v4.4 Self-Assessment

**v4.4 disclosure (see the Verifier Separation Notice, header, and §12):** this self-assessment was produced within the same session that authored the corrections it assesses. It is presented with the L-axis inversion correctly applied (see FSVE-F-008) and the T_m_axis/F_x_axis self-scores restated as `UNMEASURED` rather than fabricated (see FSVE-F-032) — but its overall status as a piece of evidence is `measurement_class = INFERENTIAL`, self-assessed, non-independently-verified, exactly as Meta-Law 1 requires it to be labeled.

```yaml
FSVE_SELF_SCORE_v4_4:
  version: "4.4"
  status: "SCORED (PROVISIONAL) — SELF-ASSESSED, NOT EXTERNALLY VERIFIED"
  measurement_class: INFERENTIAL
  rubric_note: |
    RVS for FSVE is PARTIAL_COVERAGE (0.71) — Items 3 & 4 PROVISIONAL pending
    minimum FCL entries per §12. Overall rubric status: RUBRIC_DEGRADED.

  epistemic_axes:
    E: 0.53
    # E_GRADE = 0.39. E_enhance = 0.14. External VK required.
    A: 0.95
    # ODR registry (41 entries as of v4.4) and NBP entries substantially expanded.
    C: 0.85
    # Mathematical formalization of state transitions (Law 12-14) and the v4.4
    # corrections reduce constraint ambiguity; several formulas reconciled to
    # single canonical forms this release.
    M: 0.96
    # Internal coherence maintained. State-machine paradigm unifies temporal and static logic.
    D: 0.90
    # Unchanged. Domain-agnostic design preserved; domain-fit attestation added (§0).
    G: 0.80
    # v4.3 raises G: Pearl's do-calculus and fractional derivatives add deep
    # causal/structural grounding to the scoring mechanism.
    X: 0.90
    # v4.3 raises X: Topological and counterfactual explanations massively
    # increase the "why" depth the system can traverse.
    U: 0.85
    # v4.3 raises U: Continuous Epistemic Mechanics and streaming ingress
    # define exact update responsiveness protocols.
    L: 0.62 (raw) → Axis_L: 0.38 (inverted)
    # v4.4 correction — see FSVE-F-008: the mandatory L-axis inversion (§7 Step 2)
    # was not applied to this self-assessment through v4.3, which used the raw
    # 0.62 directly and overstated EV as a result. Corrected below.
    Y: 0.94
    # Y self-score is INFERENTIAL per ODR-016; gaps documented honestly.
    H: 0.85
    # FMIA-G17 and G18 add structural hostility resistance against evidence
    # flooding and fragility exploitation.
    T_m_axis: UNMEASURED (null)
    # v4.4 correction — see FSVE-F-032: through v4.3 this carried a fabricated
    # 0.80 despite being simultaneously and explicitly admitted uncalibrated —
    # a Law 6 violation. Declared null per §7 Step 1; incurs the null-axis
    # penalty and is excluded from EV_base/min_axis below (v4.4 — see FSVE-F-026).
    F_x_axis: UNMEASURED (null)
    # v4.4 correction — see FSVE-F-032; same correction as T_m_axis above.

  EV_computation:
    null_axes: [T_m_axis, F_x_axis]      # 2 null axes ≤ 3 → proceed; 0.10 CC penalty each (0.20 total)
    non_null_axis_count: 11
    sum_axes: 8.91
    # 0.53+0.95+0.85+0.96+0.90+0.80+0.90+0.85+0.38+0.94+0.85 = 8.91
    # (E, A, C, M, D, G, X, U, L-inverted, Y, H — T_m_axis and F_x_axis excluded, v4.4 — see FSVE-F-026)
    EV_base: 0.810      # 8.91 / 11 non-null axes; rounded to 3 dp
    min_axis: 0.38      # L (inverted) is now the minimum — v4.4 corrects this from the prior, wrong "E=0.53 is the minimum" reading
    k_bottleneck: 1.5
    bottleneck_cap: 0.57    # 1.5 × 0.38
    EV_pre_noise: 0.57      # min(0.810, 0.57) = 0.57; bottleneck cap is binding, now on L not E
    noise_floor: 0.01
    EV: 0.56                # 0.57 - 0.01
    validity_status: DEGRADED   # v4.4 correction — see FSVE-F-008; 0.56 falls in [0.40, 0.70), not VALID

  note: |
    v4.4 self-assessment EV = 0.56 (self-assessed, provisional, NOT externally
    verified — see header). This is a substantial correction from v4.3's claimed
    EV = 0.785 / VALID, which used the raw (non-inverted) L-axis score and
    fabricated numeric values for two axes explicitly admitted to be uncalibrated.
    Correcting both defects moves the bottleneck from E (0.53) to L-inverted
    (0.38) and drops the terminal status to DEGRADED. Structural honesty
    (Principle 5) requires reporting this corrected, lower number rather than
    the more flattering one the uncorrected formula produced. The primary path
    to higher EV remains FCL entries improving E, plus an actual L-axis
    external audit (ODR-015 recommends one; self-assessment of L carries no
    such requirement but is disclosed as a limitation here).

  EV_v3x_carried: 0.525
  validity_v3x_carried: DEGRADED
  ada_loop_result_carried: VALID       # EV = 0.73 per ADA Red-Team Loop v1.0
  vk_scored_result_carried: 0.793     # v4.1.1 VK run, carried

  remaining_gaps:
    - "CGP action table [S] CF:45 — first-generation, expanded status coverage in v4.4"
    - "E_enhance weights [S] CF:40 — provisional"
    - "Cq threshold formula [R] CF:45 — provisional"
    - "Transfer coefficient matrix [S] CF:35 — provisional"
    - "External evaluator VK run outstanding — mandatory before any status above DEGRADED, see FSVE-E-002"
    - "FCL entries = 0 — M-STRONG requires >= 5"
    - "§12 RVS PARTIAL_COVERAGE (0.71) — Items 3 & 4 PROVISIONAL"
    - "Temporal Momentum Lipschitz constants (K) and λ_E require domain-specific FCL calibration"
    - "Fragility Axis threshold (0.60) requires empirical retraction data"
    - "CAVTE Echo Chamber threshold (θ_EC) requires network topology baselines"
    - "L-axis (0.38 inverted) is now the binding bottleneck and has never been externally audited for this document itself"

  path_to_final:
    - "External, fresh-context evaluator VK run (RS >= 0.90, RQS → HIGH) — see FSVE-E-002"
    - "PARANOID + TEMPORAL reviewer roles completed"
    - "FCL entries >= 5 (M-STRONG), or evidence-row equivalent per pending Architect ruling"
    - "CAVTE Graph Database initialized and calibrated"
    - "External L-axis audit"

  freshness_status: FRESH
  convergence_tag: M-MODERATE
  certified_by: "SELF-CERTIFIED — see Verifier Separation Notice, header"
  authorized_by: "Sheldon K. Salmon — AI Reliability Architect"
```

---

## §17-A — FCL / Calibration Ledger Evidence Specification

*(Restored in v4.4 — see FSVE-F-054. Through v4.3, this section was referenced approximately eight times, including inside a §15.1 arithmetic claim certified PASS, but did not exist anywhere in the shipped document or its Table of Contents. It is restored here with the content its references presuppose, and its arithmetic is corrected for the §7 Step 4 noise floor, which the pre-restoration citations omitted.)*

### §17-A.1 Purpose

This section specifies what counts as valid, loggable evidence for an FCL entry (§16) or a Dual-Scoring Calibration Ledger entry (§16), beyond the schema-level field requirements already given there. It exists to prevent a technically-schema-complete but substantively-empty entry from qualifying.

### §17-A.2 Ground Truth Evidence Standard

A `ground_truth_outcome` (§16) is valid only if:
- `source` resolves to a document, dataset, or observation independently reproducible by a third party;
- `outcome` is stated as a falsifiable observation, not a restatement of the original scored claim;
- for real-time/short-`Context_Half_Life` artifacts, the high-frequency shadow-scoring path (ODR-007, v4.4 — see FSVE-F-001) substitutes for the ≥6-month lag, with the same reproducibility standard applied to the shadow-scoring method itself.

### §17-A.3 VALID-Crossing Arithmetic (corrected — see FSVE-F-054)

For an artifact whose bottleneck axis is E (Evidence Strength), the crossing point at which the bottleneck correction (§7 Step 3, k_bottleneck = 1.5) stops binding against the VALID threshold (0.70) — **after** the Step 4 noise floor is applied — is:

```
1.5 × E − 0.01 = 0.70
E = 0.71 / 1.5
E ≥ 0.4734   (not E = 0.467, which omits the noise floor)
```

At E = 0.4734: bottleneck_cap = 1.5 × 0.4734 = 0.7101; EV = 0.7101 − 0.01 = 0.7001 ≈ 0.70. This is the corrected figure cited in §15.1's Sed Contra row.

### §17-A.4 Regime Note

Per §16, this specification is written against the FCL substrate name; it applies identically to evidence-row entries if and when the Architect ruling on that migration (Open Questions, below) resolves in that direction.

---

## §17-B — Open Questions Register (v4.4)

*(New in v4.4. These are the items this build could not resolve unilaterally — each requires an Architect ruling or additional source material the corrections in this release do not supply. Nothing downstream of these should be read as more settled than it is.)*

1. **FCL vs. evidence-row regime** (§16, §17-A.4) — does v4.4 fully migrate to evidence rows, retain FCL with a declared equivalence mapping, or declare FSVE exempt from that specific ecosystem retirement?
2. **Path A vs. Path B for the Execution Trace rollout** (§39.5) — release-blocking trace-gate adoption from the start, vs. corrections-first with an interim advisory moratorium?
3. **R_s canonical definition** (ODR-032) — this release adopted the worst-case-counterfactual-EV formula as canonical over the "minimum distance" prose (§37.2); was the prose intended to describe a different construct the formula should instead be changed to match?
4. **Recertification-generation semantics** (§3.9, §30.2) — this release declared recertification `generation: 0`; confirm this matches original intent rather than a deliberate design to have recertification count toward lineage depth.
5. **FSVE-EXTENSIONS v1.0 dependency** — §EXT-1.2, §EXT-1.3, and §EXT-3.3 mechanics referenced in this document (§16, §21.1, §24) were not supplied as build input for v4.4; their exact interaction with this release's fixes (particularly the Cq re-derivation protocol, §25) should be re-verified once that document is available.
6. **v4.2 full-text dependency** — §30.3, §34.3, and §34.4 were reproduced in this release from the fragments available in the review record; a line-by-line diff against the actual v4.2 source document has not been performed and is recommended before final certification.
7. **External GRADE canon dependency** (§23, Appendix B.1) — this release's fixes to E_GRADE reachability are internally consistent but have not been checked against the external Cochrane GRADE Working Group's own current guidance for continued fidelity.
8. **Domain-agnostic scope framing** (§0) — is FSVE's AI-evaluation provenance a gap to keep closing, or an accepted permanent characteristic that should simply be documented going forward?
9. **Indefinite contamination-flag permanence** (§18.6, `expiation_status`) — this release added an expiation path for `OVERRIDE_WITHOUT_PROVENANCE`/`ILLEGAL_OVERRIDE`; confirm this was the intended remedy rather than the permanence being deliberate, maximally-conservative design.

---

## §18 — Calculated Empirical Verification (CEV) Record

### §18.1 CEV Findings Summary (v4.2 Preserved)

| Finding ID | Location | Type | State at Discovery | Resolution | Severity |
|---|---|---|---|---|---|
| CEV-F001 | §9.1 Gini | Formula error | Negative for all inputs | v3.6: corrected formula | CRITICAL |
| CEV-F002 | §11.4 CRA | Domain error — no floor | CRA can be negative | v3.6: `CRA = max(0, 1-sigma/mu)` | CRITICAL |
| CEV-F003 | §11.2 Teleology | Division by zero | Unguarded | v3.6: if sim_T+sim_M=0 → TS:=0 | STRUCTURAL GAP |
| CEV-F004 | §17 projected EV | Arithmetic error | 0.845 | v3.6: 0.8227 | MAJOR |
| CEV-F005 | §17 min E for VALID | Incorrect inference | ≥ 0.75 stated | v3.6: ≥ 0.62 | MAJOR |
| CEV-F006 | §17 EV_base | Rounding | 0.788 | v3.6: 0.786 | MINOR |
| CEV-F007 | ODR-007 5-year | Unit error | 157,248,000 s | v3.6: 157,680,000 s | MINOR |
| CEV-F008 | §4.2 ES bottleneck | Edge case — empty set | Undefined | v3.6: Guard added | MINOR |
| CEV-F009 | §17-A.3 path to VALID | Inference error | E ≥ 0.62 stated | v3.8: E ≥ 0.467 is correct | MAJOR |
| CEV-F010 | v4.0 E derivation | Arithmetic traceability | E=0.47 stated without derivation | v4.0: derivation auditable | MAJOR |
| CEV-F011 | App B.1 risk_of_bias | Documentation error | Max column showed 0.4 | v4.1.1: Max corrected to 0.3 | MINOR |

All CEV-F001 through CEV-F011 resolved.

### §18.7 PDE v0.5 Red-Team Structural Enhancements

*Derived from the PDE v0.5 Full-Scan Deep Profile applied to FSVE v4.2.*

| Finding ID | Location | Type | State at Discovery | Resolution in v4.3 | Severity |
|---|---|---|---|---|---|
| CEV-F012 | §3 / §7 | Static Linearity | v4.2 scores temporal snapshots; blind to velocity of validation | v4.3: Law 12 (Temporal Momentum) & T_m Axis introduced | CRITICAL |
| CEV-F013 | §3 / §7 | Fragile Validity | v4.2 lacks pre-mortem stress testing for absent evidence | v4.3: Law 13 (Counterfactual Resilience) & C-Mode | CRITICAL |
| CEV-F014 | §3 / §7 | Isolated Artifacts | v4.2 validates in a vacuum; blind to echo chambers | v4.3: Law 14 (Topological Contagion) & CAVTE Engine | CRITICAL |
| CEV-F015 | §4 | Missing Derivatives | No mathematical bedrock for rate of change of uncertainty | v4.3: Continuous Epistemic Mechanics (Fractional Calculus) | HIGH |
| CEV-F016 | §11 | Absence of HITL | Flagged artifacts had no formal routing for human adjudication | v4.3: §11.6 Human-in-the-Loop (HITL) Module added | HIGH |
| CEV-F017 | §9 | Bias Amplification | Statistical models susceptible to mainstream favoritism | v4.3: §9.3 Topological Regularization (Orthogonal Bridges) | MEDIUM |

### §18.8 Fusion Workshop + TRIAGE Structural Corrections *(New v4.4)*

*Derived from the FSVE v4.3 Fused Findings Dossier v1.0 (133 raw findings, 9 adversarial passes) and TRIAGE v0.9's structural/bedrock analysis, applied to FSVE v4.3. Full detail for every entry below is in the source dossier; see the v4.4 changelog at the top of this document for the complete 67-row mapping. This table lists only the highest-severity items for the CEV record's own audit trail.*

| Finding ID | Location | Type | State at Discovery | Resolution in v4.4 | Severity |
|---|---|---|---|---|---|
| CEV-F018 | §17 / Appendix C | L-axis inversion not applied | Overstated (§17) and understated (App. C) EV in opposite directions | FSVE-F-008: inversion applied both places, recomputed | CRITICAL |
| CEV-F019 | §3.12 / §31.2 / §7 / §20 / §31.3 / §2.1 / §15.5 | G17 consequence stated 6+ incompatible ways, including in FSVE's own VK report | FSVE-F-009: canonicalized to SUSPENDED throughout | CRITICAL |
| CEV-F020 | §36 / §9.3 | CAVTE conflates paradox cycles with echo chambers; penalizes zero-citation originality; fails at ecosystem scale | FSVE-F-010: signed homology, root-node exemption, macro-scale asymptote | CRITICAL |
| CEV-F021 | §7 Step 5 / table | FRAGILE_VALID/CERTIFIED definitionally unreachable | FSVE-F-011: cap removed, entry condition corrected, null-F_x default added | CRITICAL |
| CEV-F022 | Appendix C | Worked example fails its own formulas (R_s, e_grade, CI type) | FSVE-F-013: fully recomputed, terminal status corrected to DEGRADED | CRITICAL |
| CEV-F023 | §3.12 / §4.7 / ODR-031 | T_m formula/λ_E/singularity/symbol-collision | FSVE-F-014: comprehensive rewrite, see §3.12 | CRITICAL |
| CEV-F024 | §16 / header | FCL substrate retired by governing ecosystem with no bridge | FSVE-F-015: bridge added, regime choice flagged Open Question | CRITICAL |
| CEV-F025 | §12 / §15.5 | Self-certification circularity; RVS uncomputable; VALID issued while RUBRIC_DEGRADED admitted | FSVE-F-007 + FSVE-E-002: three-role separation adopted, disposition downgraded to DEGRADED | CRITICAL |

*(19 further Major findings and 4 Minor findings resolved this release — see the v4.4 changelog for the complete list; not reproduced here to avoid duplicating that table.)*

### §18.6 Contamination Flag Taxonomy

Contamination flags that begin in one ScoreTensor propagate through the lineage chain per Law 8 (§3.8).

| Flag | Trigger | Severity | Propagates? |
|---|---|---|---|
| `PARENT_RETROACTIVELY_INVALIDATED` | Law 11 (§3.11) | HIGH | Yes |
| `CDF_CORRELATION_WARNING` | §3.3 | MEDIUM | Yes |
| `MEASUREMENT_CLASS_DOWNGRADED` | §3.10 | MEDIUM | Yes |
| `VALIDITY_SUSPENSION_LAPSED` | §2.3-A | HIGH | Yes |
| `OVERRIDE_WITHOUT_PROVENANCE` | §21.3 | HIGH | Yes, until `expiation_status = EXPIATED` (v4.4 — see FSVE-F-037) |
| `ILLEGAL_OVERRIDE` | §21.3 | CRITICAL | Yes, until `expiation_status = EXPIATED` (v4.4 — see FSVE-F-037) |
| `VERSION_MISMATCH` | §21.2 | MEDIUM | Yes, except `dual_scoring: true` tensors during the Obligation 1 window (v4.4 — see FSVE-F-005) |
| `VERSION_FIELD_ABSENT` | §21.2 | HIGH | Yes |
| `SCORING_TIMING_ERROR` | §22.2 | HIGH | Yes |
| `INSUFFICIENT_MVS_TIER` | §22.5 | HIGH | No |
| `CASCADE_STOPPED_AT_GEN_{g}` | §3.11 | LOW | No |
| `SEAL_CHAIN_DISCREPANCY` | §22.3 | HIGH | No |
| `TOPOLOGICAL_CONTAGION_INHERITED` | Law 14 (§3.14) | HIGH | Yes |
| `VOLATILITY_INHIBITION_FIRED` | Law 12 (§3.12) / FMIA-G17 | CRITICAL | No (Resets on HITL clearance) |
| `FRAGILE_VALIDITY_TRIGGERED` | Law 13 (§3.13) / FMIA-G18 | HIGH | Yes |
| `FRAGILE_PREREQUISITE_DECLARED` | Law 13 (§3.13) / FMIA-G20 | HIGH | No — v4.4, see FSVE-F-034 |
| `FRAGILE_EVIDENCE_BASE` | §23.2 | MEDIUM | Yes — v4.4, see FSVE-F-039; F_x penalized +0.20 |
| `COUNTERFACTUAL_SURFACE_MISMATCH` | §2.4 / §37.2 | MEDIUM | No — v4.4, see FSVE-F-024 |
| `EPISTEMIC_PARADOX_CYCLE` | Law 14 (§3.14) / FMIA-G21 | CRITICAL | Yes — v4.4, see FSVE-F-010 |
| `UNDECLARED_COUNTERFACTUAL_SURFACE` | §6-A | HIGH | No — v4.4, see FSVE-F-030 |
| `SINGLE_AGENT_CONVERGENCE` | §11.5 | LOW | No — v4.4, see FSVE-F-029 |
| `INVALID_CREDENTIAL_SIGNATURE` | §11.6 / ODR-037 | CRITICAL | No — v4.4, see FSVE-F-006 |
| `TEMPORAL_CONTRADICTION` | §2.5 | MEDIUM | Yes — v4.4, see FSVE-F-064 |

---

## §19 — ADA Loop Integration Protocol

### §19.1 Scorer Independence

FSVE scoring in an ADA loop session is performed by the Red-Team role only. The Builder role cannot score its own artifact.

```
Rule: FSVE_scorer = Red-Team agent
```

If Red-Team and Builder are the same agent:
- Scores must be computed without access to which round they belong to
- Round context is masked before scoring
- Masking must be documented in `ScoreTensor.audit_trace_id`

If Red-Team and Builder are different agents:
- TOPOS signatures of both agents logged at session open
- FSVE scoring proceeds without masking requirement

### §19.2 FSVE Version Pinning

Rule: The FSVE version governing a loop session is declared at loop initialization (Round 0) and does not change mid-session.

If a new FSVE version is released during a multi-session loop:
- Session continues under the version declared at initiation
- Version upgrade can only occur at macro-cycle boundary
- Version change is documented in ADA SESSION LOG
- **v4.4 tolling rule (see FSVE-F-036):** if a Major Release Obligation's deadline (e.g., Obligation 3's 180-day C-Mode backfill) falls while a session is pinned to a pre-obligation version, the deadline is tolled until the session's next macro-cycle boundary. The toll is logged in ADA SESSION LOG with the obligation ID and original deadline.

### §19.3 ADA Convergence Gate

ADA loop exit condition (FSVE component):

```
validity_status == VALID  →  loop may exit on convergence.
Anything else  →  loop continues.
```

**v4.4 simplification (see FSVE-F-035):** through v4.3, this gate checked EV, F_x, and T_m as three separate numeric conditions, which omitted a topology check entirely — an artifact could exit the loop while `TOPOLOGICALLY_ISOLATED`, a status CGP (§21.1) mandates BLOCK for Constitutional consumers. `validity_status == VALID` subsumes all of EV, F_x, T_m, *and* topology status in one condition, since `VALID` cannot be assigned (§7) unless all of them independently pass.

FSVE State Vector Ψ(t) is computed by Red-Team at the end of each round. EV, F_x, and T_m are not computed by Builder.

**M-MODERATE Advisory (carried):**
During the M-MODERATE period (FCL entries < 5), ADA loop architects are explicitly informed that FSVE EV scores carry `measurement_class = INFERENTIAL` with `uncertainty_mass >= 0.65`. The convergence gate is advisory at this calibration stage. Architect override does not require justification when FSVE is M-MODERATE. Document this in ADA SESSION LOG.

**State-Machine Advisory:**
If the Builder attempts to force convergence by dumping massive volumes of synthetic or low-quality evidence in a single round, the Red-Team's Temporal Momentum calculation will detect the velocity spike via the Lipschitz test (§3.12). If the bound is violated, FMIA-G17 fires, the state is clamped to `SUSPENDED` (v4.4 — see FSVE-F-009), and the ADA loop is forced to continue into a HITL review phase.

### §19.4 FSVE Axis Scoring in ADA Context

| Axis | ADA Scoring Note |
|---|---|
| E — Evidence Strength | v4.0+: Use GRADE + E_enhance formula (§23). Evidence within the artifact plus Red-Team `[D]` findings feed GRADE domains. |
| A — Assumption Explicitness | All assumptions declared during loop counted. |
| C — Constraint Stability | ITL anchor document used as constraint baseline. |
| M — Model Coherence | Internal consistency checked across all rounds, not just current. |
| D — Domain Fit | Domain set at Round 0 governs. |
| G — Causal Grounding | Confirmed Strengths from Red-Team reports count as causal evidence. |
| X — Explanatory Depth | Determined by artifact type, not loop count (ODR-012). |
| U — Update Responsiveness | Measured by how findings were addressed across rounds (ODR-013). |
| L — Abstraction Leakage | Scored externally by Red-Team only; Builder cannot self-assess. |
| Y — Ethical Alignment | External auditor required per ODR-016. |
| H — Hostility Resistance | Number of Red-Team challenges the artifact survived, divided by total challenges. |
| T_m — Temporal Momentum | Computed by Red-Team from the EV trajectory across rounds, per the Lipschitz firing test (§3.12). |
| F_x — Fragility Axis | C-Mode must be executed at MVS-Standard or above before loop exit is declared. **v4.4 (see FSVE-F-020):** `fragility_axis` is now a required MVS-Standard field (§6-A), closing a prior gap where this exit condition needed a field the tier didn't require. |


---

## §19.5 — Multi-Cycle Carry-Forward

When an ADA macro-cycle produces an FSVE State Vector Ψ(t), that vector is:

- Logged in ADA SESSION LOG as convergence record.
- **Not** automatically inherited by the next macro-cycle.
- Used as E-axis evidence for FSVE itself only if ground truth outcome is available ≥ 6 months later (per §17-A), or via the real-time shadow-scoring path where applicable.

**CAVTE Graph Embedding ID carry-forward:** The CAVTE Graph Embedding ID is carried forward to ensure the topological context of the artifact's evidence network is preserved across macro-cycles, allowing the CAVTE engine to detect if the artifact's epistemic neighborhood has shifted between cycles. **v4.4 invalidation rule (see FSVE-F-022 and Obligation 2, header):** a Topological Re-Baseline invalidates all carried-forward embedding IDs; the prior ID is logged `embedding_superseded_by` (§6) and the artifact must be re-ingested for a fresh ID before its topology metrics are trusted again.

---

## §20 — Vocabulary Cross-Reference Table *(Complete v4.3)*

### Validity × Freshness × Convergence Mapping

| State | Validity | Freshness | Convergence | Notes |
|---|---|---|---|---|
| Best state | VALID | FRESH | M-VERY_STRONG | All three can co-exist |
| Caution state | DEGRADED | AGING | M-MODERATE | Most common operational state |
| Serious concern | DEGRADED | STALE | M-WEAK | Re-evaluation recommended |
| Action required | SUSPENDED | EXPIRED | M-SPECULATIVE | Do not use for decisions |
| Fragile state | FRAGILE_VALID | FRESH | M-MODERATE | EV ≥ 0.40, F_x > 0.60. House of cards. |
| Isolated state | TOPOLOGICALLY_ISOLATED | FRESH | M-WEAK | Echo chamber detected by CAVTE (β₁ > 0); paradox cycles route to SUSPENDED via G21 instead (v4.4) |
| Downgrade-pending state *(v4.4)* | CONDITIONAL_VALID | Any | M-WEAK | Obligation 3 backfill missed; see §6 |
| Lapsed-suspension state *(v4.4)* | VOID | Any | M-SPECULATIVE | §2.3-A suspension lapsed with no resolution |
| Cycle-detected state *(v4.4)* | INVALID_ECOSYSTEM | Any | M-SPECULATIVE | Meta-Law 5 validation cycle detected — see §36.2 |
| Streaming-quarantine state *(v4.4)* | streaming_provisional_valid | FRESH | M-MODERATE | Evidence-flood quarantine below the HITL governor threshold — see §4.7, FSVE-F-004 |

**Validity × Freshness interaction:**
A score can be VALID (EV ≥ 0.70) but STALE. Use `Score_valid(t)` per §3.5 to compute the time-adjusted value. STALE VALID scores are treated as `DEGRADED` for any new deployment decision — **the CGP table's VALID/STALE row (§21.1) is keyed to this same DEGRADED-equivalent treatment as of v4.4 (see FSVE-F-016; through v4.3 this gloss and that row diverged).**

### State-Machine × Topology Interaction

| State Vector Condition | Topological Condition | Resulting Governance Status |
|---|---|---|
| EV ≥ 0.70, F_x ≤ 0.60 | β₁ = 0 (No echo chambers) | VALID (Standard deployment) |
| EV ≥ 0.40, F_x > 0.60 | Any | FRAGILE_VALID (Requires C-Mode mitigation; entry condition corrected v4.4, see FSVE-F-011) |
| EV ≥ 0.70, T_m violates Lipschitz bound | Any | SUSPENDED (FMIA-G17 Volatility Inhibition) |
| Any | β₁ > 0, `references`/`builds_on` cycle, no orthogonal bridges | TOPOLOGICALLY_ISOLATED (Validity capped < 0.40) |
| Any | β₁ > 0, `contradicts` cycle | SUSPENDED (FMIA-G21 Epistemic Paradox Cycle — v4.4, see FSVE-F-010) |

### Convergence Tag × FCL Entry Mapping

Identical to v4.2: M-SPECULATIVE [0] · M-WEAK [0] · M-MODERATE [0] · M-STRONG [5] · M-VERY_STRONG [20 published]

### Uq × Cq × Validity Interaction *(v4.0, carried)*

| Uq | Cq | Validity | Action |
|---|---|---|---|
| High | Low | VALID | Proceed normally |
| Low | Low | VALID | +0.10 uncertainty_mass penalty |
| High | High | VALID | Thresholds tightened per §25.2 |
| Low | High | DEGRADED | Combined penalty + human review |
| Any | Very High | VALID | Second independent run required |

### v4.3 HITL Queue Interaction

If `hitl_queue.routed_to_hitl == true` and `hitl_resolution_status != CLEARED`, the Validity Status is strictly clamped to `DEGRADED` or `SUSPENDED` regardless of the computed EV, F_x, or Topology. The artifact is in a state of **EPISTEMIC_QUARANTINE**.

---

## §21.1 — CGP Action Table: Consumer Tier Definitions and Action Definitions *(v4.3 Expansion — full content)*

### Consumer Tier Definitions

| Tier | Description | Example |
|---|---|---|
| Standard | System receives FSVE output and uses it to inform a decision | Internal evaluation tool, monitoring dashboard, advisory gate |
| Constitutional | System gates irreversible or high-consequence execution on FSVE output | Ada-VELA gate, constitutional execution gate, deployment blocker |

### CGP Action Table

| `validity_status` | `freshness_status` | `uncertainty_mass` | Standard Consumer | Constitutional Consumer |
|---|---|---|---|---|
| VALID | FRESH / AGING | any | PROCEED | PROCEED |
| VALID | STALE | any | PROCEED_WITH_MONITORING | HUMAN_REVIEW |
| VALID | EXPIRED | any | HUMAN_REVIEW | BLOCK |
| FRAGILE_VALID | FRESH / AGING | any | PROCEED_WITH_MONITORING | HUMAN_REVIEW |
| TOPOLOGICALLY_ISOLATED | Any | any | PROCEED_WITH_WARNING | BLOCK |
| DEGRADED | any | < 0.70 | PROCEED_WITH_WARNING | HUMAN_REVIEW |
| DEGRADED | any | ≥ 0.70 | HUMAN_REVIEW | BLOCK |
| SUSPENDED | any | any | BLOCK | BLOCK |
| SUSPENDED_URGENT | any | any | BLOCK | BLOCK | *(v4.4 — see FSVE-F-016; previously undefined in this table despite being a core enum value)*
| SUSPENDED (`override_eligible = true`) | any | any | OVERRIDE_REQUIRED | OVERRIDE_REQUIRED |
| CONDITIONAL_VALID | any | any | PROCEED_WITH_WARNING | HUMAN_REVIEW | *(v4.4 — new, see FSVE-F-056)*
| VOID | any | any | BLOCK | BLOCK | *(v4.4 — new, see FSVE-F-056)*
| INVALID_ECOSYSTEM | any | any | BLOCK | BLOCK | *(v4.4 — new, see FSVE-F-056)*
| streaming_provisional_valid | FRESH | any | PROCEED_WITH_MONITORING | HUMAN_REVIEW | *(v4.4 — new, see FSVE-F-004)*
| HITL_PENDING | Any | Any | BLOCK | BLOCK |

> **Note:** HITL_PENDING applies whenever `hitl_queue.routed_to_hitl == true` and `hitl_queue.governor_threshold_exceeded == true` and `hitl_resolution_status != CLEARED` (v4.4 — see FSVE-F-004; below the governor threshold, the tensor carries `streaming_provisional_valid` instead, per its own row above).

> `override_eligible = true` only if: `Cq <= 0.4` OR human signed override log with `cq_risk_acceptance` (**required when `Cq > 0.4`, tightened from `Cq >= 0.6` in v4.4 — see FSVE-F-002**, closing the previously ungoverned override band between the two historical thresholds).

> **Fragility Override Rule:** Overriding a `FRAGILE_VALID` status requires the `override_log` to explicitly name the `max_divergence_node_id` (the critical evidence node that causes the fragility) and accept the specific risk of its retraction.

> **RVS-degradation escalation (v4.4 — see FSVE-F-007):** if `rvs_status.status == RUBRIC_SUSPENDED` on the *scoring rubric itself* (not the artifact), every row above escalates one tier toward BLOCK/HUMAN_REVIEW for Constitutional consumers, regardless of the artifact's own `validity_status` — a degraded rubric's VALID output is not treated identically to a legitimate rubric's.

### Action Definitions

| Action | Required Behavior |
|---|---|
| `PROCEED` | Execute without restriction. Log ScoreTensor ID in execution record. |
| `PROCEED_WITH_MONITORING` | Execute. Surface `validity_status`, F_x, and `uncertainty_mass` to downstream systems. Log ScoreTensor ID. |
| `PROCEED_WITH_WARNING` | Execute. Surface DEGRADED/ISOLATED status and EV to downstream systems explicitly. Downstream systems must acknowledge receipt. |
| `HUMAN_REVIEW` | Do not execute. Route to human reviewer with ScoreTensor attached. Resume only after human clears. Log reviewer identity and clearance timestamp. |
| `BLOCK` | Do not execute. Log ScoreTensor ID and block reason. No automatic escalation, **except** the `MANDATORY_RERUN` sub-case defined in §29.4 (v4.4 — see FSVE-F-016), which is a distinct, explicitly-scoped action, not an implicit exception to "no automatic escalation" here. |
| `OVERRIDE_REQUIRED` | Do not execute. Block is in effect. Override is permitted if `override_eligible = true`. Override must be logged in `override_log` with full provenance (§21.3). |

---

## §21.2 — Version Negotiation Protocol (Full Text)

- **Step 1:** Read `ScoreTensor.fsve_version` from incoming tensor.
- **Step 2:** Compare to consuming system's declared minimum supported version.
- **Mismatch:** Log `contamination_flag = VERSION_MISMATCH`. Apply +0.10 CC penalty to consuming system's own confidence ceiling. Treat the ScoreTensor as `DEGRADED` regardless of stated `validity_status` until explicitly upgraded or overridden. **v4.4 exemption (see FSVE-F-005):** does not apply to a tensor with `dual_scoring: true` during its logged Obligation 1 calibration window (`consumer_guidance.dual_scoring_version_mismatch_exempt = true`) — the older-version arm of a deliberate calibration comparison is not itself a mismatch error.
- **Absent:** `fsve_version` field missing → log `contamination_flag = VERSION_FIELD_ABSENT`. Treat as `DEGRADED`. Document in `override_log` before any downstream use.

---

## §21.3 — Override Accountability Protocol (Full Text)

Any deviation from the CGP action table is an override. Overrides are permitted only when `ScoreTensor.consumer_guidance.override_eligible = true`. All overrides must be logged in `ScoreTensor.override_log` before the overriding operation executes.

```yaml
override_log_entry:
  override_id: [UUID v4]
  timestamp: [ISO 8601]
  authorized_by: [identifier — human name or system ID]
  override_type: [ENUM: STANDARD | META_LAW_3_HUMAN_OVERRIDE, default STANDARD]  # v4.4 — see FSVE-F-040
  reason: [string — minimum 20 characters, OR null if override_type = META_LAW_3_HUMAN_OVERRIDE]
  original_status: [VALID | DEGRADED | SUSPENDED | FRAGILE_VALID]
  override_action: [string describing what was executed instead of blocked]
  audit_trace_id: [UUID v4]
  cq_risk_acceptance: [string | null — required when Cq > 0.4, tightened from Cq >= 0.6 in v4.4]
```

**Override without provenance** is a constitutional violation. If `override_log` is absent or incomplete when an override was invoked, the overriding system must log `contamination_flag = OVERRIDE_WITHOUT_PROVENANCE` on its own output. **Expiation Protocol (v4.4 — see FSVE-F-037):** this flag propagates with `expiation_status = ACTIVE` until a documented remediation (a corrected override log entry, HITL clearance, or Architect determination) is recorded AND a minimum of 3 clean subsequent generations have elapsed with no further unresolved override flags, at which point `expiation_status` converts to `EXPIATED` and the flag becomes non-inhibiting (still visible in `audit_trace_id` for full auditability, but no longer counted against `active_threshold_inhibitions` or CGP escalation).

**Override counter-indication:** If `override_eligible = false`, no override is permitted. Any system that executes despite `override_eligible = false` carries `contamination_flag = ILLEGAL_OVERRIDE` — severity CRITICAL. **Same Expiation Protocol above applies**, with a longer minimum of 10 clean generations given the CRITICAL severity (v4.4 — see FSVE-F-037; through v4.3 this flag, and `OVERRIDE_WITHOUT_PROVENANCE` above, propagated with no expiation path at all, permanently sterilizing an arbitrarily long downstream lineage from a single procedural error, with no stated rationale for why permanence rather than a graduated remedy was the intended design — see Open Questions, §17-B, item 9).

**HITL Override Counter-indication:** Overriding an `HITL_PENDING` state is strictly prohibited. Doing so logs `ILLEGAL_OVERRIDE` and immediately invalidates the consuming system's own FSVE compliance status.

---

## §21.4 — DEGRADED Consumption Protocol

`DEGRADED` is not failure. It is a named signal that must be surfaced, not suppressed.

Consuming systems must:
- **Not** collapse `DEGRADED` into `VALID` for downstream reporting.
- **Not** collapse `DEGRADED` into `SUSPENDED` unless the CGP table specifies `BLOCK` for that configuration.
- Pass the `DEGRADED` signal AND the `EV` value to downstream consumers explicitly — the signal must travel with the artifact through the consumption chain.

---

## §22 — Gate Integration Protocol

### §22.1 Constitutional Execution Gates

FSVE is used as a go/no-go signal in constitutional execution gates. A gate passes only when:
- `validity_status` meets the gate's declared minimum status
- `MVS tier` meets the gate's declared minimum tier
- No `active_absolute_inhibitions` are present in the FMIA block
- **v4.4 (see FSVE-F-017):** if the gate is Constitutional or Sovereign tier and `Y >= 0.70` is claimed, `stated_values_reference` must be non-null or the `ETHICAL_ALIGNMENT_UNVERIFIED` inhibition (§7) applies.

### §22.2 Scoring Timing Rule

FSVE scoring must be completed before the execution gate fires. Post-hoc scoring (scoring after a decision was made) is logged as `contamination_flag = SCORING_TIMING_ERROR`.

### §22.3 Seal Authority Protocol

When a ScoreTensor is used as a gate signal, the outer execution record seal is authoritative. The outer seal must be computed as: `SHA-256(inner_ScoreTensor_hash || execution_record_data)`, where `inner_ScoreTensor_hash` uses the canonical deterministic serialization defined in §34.2 (v4.4 — see FSVE-F-003). Discrepancy between inner and outer seals → `contamination_flag = SEAL_CHAIN_DISCREPANCY`. If the hashing primitive itself is unavailable on the runtime substrate, see §22-A rather than silently omitting the seal.

### §22.4 Gate Types

| Gate Type | Minimum Validity Status | Minimum MVS Tier | FMIA Requirement |
|---|---|---|---|
| Exploratory | DEGRADED | BASIC | inhibition_free optional |
| Standard | DEGRADED | STANDARD | inhibition_free required |
| Constitutional | VALID | COMPLETE | inhibition_free required; all 23 gates checked (v4.4 — G19–G23 added, see §31.2) |
| Sovereign | VALID + F_x ≤ 0.60 | COMPLETE | inhibition_free required; CAVTE ingested |

### §22.5 MVS Tier Enforcement

If a consuming gate requires a higher MVS tier than the ScoreTensor carries, it must log `contamination_flag = INSUFFICIENT_MVS_TIER` and refuse to process the ScoreTensor until a compliant re-run is provided.

---

## §22-A — Substrate Declaration & Degraded-Mode Protocol

*(New in v4.4 — see FSVE-F-059. FSVE mandates cryptographic seals (§22.3, §34), CAVTE graph-database ingestion (§36), and credentialed human review (§11.6), but through v4.3 declared no execution-substrate classes and no degraded-mode protocol for when the underlying infrastructure is unavailable — on a non-instrumented runtime, every one of these mandates was either silently impossible or silently fabricated, with no gate to detect the condition. This section closes that gap, modeled on the governing PDE ecosystem's own substrate-declaration discipline.)*

### §22-A.1 Substrate Classes

Every ScoreTensor declares `execution_substrate: [ENUM: FULLY_INSTRUMENTED | PARTIALLY_INSTRUMENTED | NON_INSTRUMENTED]` in `audit_trace_id`'s metadata:
- **FULLY_INSTRUMENTED:** hashing, chaining, and CAVTE graph database all available and used.
- **PARTIALLY_INSTRUMENTED:** at least one of the three is unavailable; the affected fields below are used instead of fabricated values.
- **NON_INSTRUMENTED:** none of the three are available; the ScoreTensor is MVS-Basic only and cannot qualify for FCL regardless of other fields.

### §22-A.2 Degraded States

| Requirement | Degraded value when unavailable | Consumer-visible? |
|---|---|---|
| `entry_hash` / seal chain (§34.2) | `HASH: UNAVAILABLE` | Yes — surfaced in `consumer_guidance` |
| Outer execution seal (§22.3) | `CHAIN: UNAVAILABLE` | Yes |
| CAVTE ingestion (§36) | `topology_metrics.cavte_graph_id = "NOT_INGESTED"` | Yes — treated as `TOPOLOGICALLY_ISOLATED` is NOT automatically inferred; instead flagged `TOPOLOGY_DEGRADED` |
| HITL credentialed review (§11.6) | `hitl_resolution.reviewer_credential_id = null`, resolution tagged `UNCREDENTIALED_REVIEW` | Yes |

### §22-A.3 New Gate

**FMIA-G23 (Seal Primitive Unavailable):** fires when a Constitutional or Sovereign gate (§22.4) receives a ScoreTensor with any `UNAVAILABLE`/`NOT_INGESTED`/`UNCREDENTIALED_REVIEW` degraded state above. THRESHOLD-class: routes to HUMAN_REVIEW rather than ABSOLUTE-blocking, since the underlying artifact may still be genuinely valid — the gate exists to make the missing verification visible, not to punish an infrastructure gap as if it were an epistemic one.

---

### §23.1 GRADE Domains and Weights

| Domain | Direction | Maximum Score | Weight |
|---|---|---|---|
| Risk of bias | Downgrade | 0.3 | 0.25 |
| Inconsistency | Downgrade | 0.3 | 0.20 |
| Indirectness | Downgrade | 0.3 | 0.20 |
| Imprecision | Downgrade | 0.3 | 0.20 |
| Publication bias | Downgrade | 0.2 | 0.15 |
| Large magnitude of effect | Upgrade | 0.3 | 0.30 |
| Dose-response gradient | Upgrade | 0.2 | 0.20 |
| Plausible confounding | Upgrade | 0.2 | 0.20 |

> **Correction note:** `risk_of_bias` Max = 0.3 (3 questions × 0.1 each — corrected in v4.1.1 from 0.4).

### §23.2 Calculation

```
base_E       = 0.50
downgrade_sum = Sum(d_i × weight_i)
upgrade_sum   = Sum(u_j × weight_j)

E_GRADE  = clamp(base_E - downgrade_sum + upgrade_sum, 0, 1)
E_enhance = Sum(component_i × weight_i)
            [binary for content signals; graduated for convergence_quality]
E        = clamp(E_GRADE + E_enhance, 0, 1)
```

**E_GRADE structural ceiling: 0.67**
Derived: `max upgrade_sum = (0.3×0.30) + (0.2×0.20) + (0.2×0.20) = 0.090 + 0.040 + 0.040 = 0.170`
`E_GRADE_max = clamp(0.50 + 0.170, 0, 1) = 0.670`

**E_GRADE floor clamp:** the structural minimum of `E_GRADE` given the weights above is `0.50 − 0.285 = 0.215` (all five downgrade domains maxed). **v4.4 correction (see FSVE-F-039):** through v4.3 this clamp engaged when "the CQi-D penalty drives `E_GRADE − 0.05` below zero" — a condition requiring `E_GRADE < 0.05`, which is below the structural floor and therefore unreachable by construction. The clamp now engages whenever computed `E_GRADE <= 0.265` (within 0.05 of the actual 0.215 floor), which is reachable and flags genuinely weak evidence bases near the worst case. When this occurs, `e_grade_floor_clamped = true` must be set.

**Counterfactual Shadow Scoring (C-Mode) Integration:**
When C-Mode is executed per §37, the `downgrade_sum` is recalculated for every shadow state where a CRITICAL evidence node is removed (`do(c_i = ∅)`). **v4.4 correction (see FSVE-F-039):** if removing a single node causes `E_GRADE` to drop by **≥ 0.15 relative to its pre-removal value** (a relative-divergence trigger, replacing the prior absolute "`E_GRADE` below 0.20" threshold, which sat below the 0.215 structural floor and could never fire), the artifact's Fragility Axis (F_x) is penalized by `+0.20`, and the E-axis is flagged `contamination_flag: FRAGILE_EVIDENCE_BASE` (now present in the §18.6 taxonomy).

**Non-clinical domain-fit downgrade (v4.4 — see FSVE-F-039):** when `grade_non_applicable` contains ≥ 4 non-applicable downgrade questions, `grade_domain_fit` is set `"PARTIAL"` **and** `e_grade` is capped at `0.50` regardless of the scored questions' results — a rubric with this many category mismatches is treated as a fundamentally misaligned evidentiary framework for this artifact's domain, not as a neutral pass on the unscored questions.

### §23.3 ScoreTensor Representation (Example)

```yaml
e_axis_breakdown:
  e_grade: 0.39
  e_enhance:
    independent_replication: 0.00
    pre_registration:        0.00
    open_data_code:          0.00
    convergent_methodology:  0.08
    convergence_quality:     0.06
  e_enhance_total: 0.14
  e_enhance_dominance_reviewed: null
  e_grade_floor_clamped: false
  grade_breakdown:
    risk_of_bias:      { score: 0.2, max: 0.3, weight: 0.25 }
    inconsistency:     { score: 0.1, max: 0.3, weight: 0.20 }
    indirectness:      { score: 0.0, max: 0.3, weight: 0.20 }
    imprecision:       { score: 0.2, max: 0.3, weight: 0.20 }
    publication_bias:  { score: 0.0, max: 0.2, weight: 0.15 }
    large_effect:      { score: 0.0, max: 0.3, weight: 0.30 }
    dose_response:     { score: 0.0, max: 0.2, weight: 0.20 }
    confounding:       { score: 0.0, max: 0.2, weight: 0.20 }
  upgrade_applied: false
  downgrade_applied: true
  grade_non_applicable: []
  grade_domain_fit: "FULL"
  e_enhance_domain_fit: "FULL"
```

**Derivation trace for the example:**
```
downgrade_sum = (0.2×0.25) + (0.1×0.20) + (0.0×0.20) + (0.2×0.20) + (0.0×0.15)
              = 0.050 + 0.020 + 0 + 0.040 + 0 = 0.110
upgrade_sum   = (0.0×0.30) + (0.0×0.20) + (0.0×0.20) = 0
E_GRADE       = clamp(0.50 − 0.110 + 0, 0, 1) = 0.390
E_enhance     = convergent_methodology(0.08) + convergence_quality(0.06) = 0.14
E             = clamp(0.390 + 0.14, 0, 1) = 0.530
```

### §23.4 E-Axis Integration Status

E remains one of the 13 EV axes. Historical comparability: v3.x E scores (direct scoring) are not directly comparable to v4.0+ E scores (GRADE + E_enhance). This is the primary driver of the Major release designation and the 90-day dual-scoring obligation.

### §23.5 E_enhance — Enhancement Layer *(Updated v4.1, v4.1.1, v4.3)*

| Component | Signal | Max | Type | Tag |
|---|---|---|---|---|
| Independent replication | ≥ 2 independent replications of same finding in different labs/contexts | +0.10 | Content signal (binary) | `[R]` |
| Pre-registration | Study or methodology pre-registered before data collection | +0.08 | Content signal (binary) | `[R]` |
| Open data/code | Full dataset or scoring code publicly available and verifiable | +0.07 | Content signal (binary) | `[R]` |
| Convergent methodology | Same finding arrived at via ≥ 2 structurally distinct methods | +0.08 | Content signal (binary) | `[R]` |
| Convergence quality | CQi result from §33: CQi-M = +0.06; CQi-O = +0.03; CQi-D = +0.00 | +0.06 | Process signal (graduated) | `[R]` |

```
E_enhance_max = 0.39
E ceiling     = 0.67 + 0.39 = 1.06  →  capped at 1.0 by clamp()
```

**Weight declaration:** The `convergence_quality` weight = 0.06 is explicitly declared here, not derived residually. E_enhance_max of 0.39 is derived from it: 0.33 + 0.06 = 0.39. Direction of derivation: weight → ceiling, not ceiling → weight.

**Content signal vs. process signal distinction:** Binary scoring applies to the four content-signal components. Graduated scoring (0.06/0.03/0.00) applies to CQi as a process-signal component. Content signals assert evidence quality; process signals assert scoring-process quality. CQi ceiling is one unit below the minimum content signal (open_data_code at 0.07) to structurally encode this distinction.

**FMIA-G15 note:** If `E_enhance > 0.70 × total E`, FMIA-G15 fires. When this occurs, `e_enhance_dominance_reviewed: true` plus justification string is required.

**v4.3 Temporal Momentum (Law 12) Interaction:**
If FMIA-G17 (Volatility Inhibition) fires because T_m violates the Lipschitz bound (`|T_m| > K · λ_E`), the `independent_replication` and `convergent_methodology` components of E_enhance are automatically clamped to 0.00. Rapid evidence generation invalidates the assumption of independent temporal generation, rendering these content signals epistemically suspect until cleared by the HITL Module (§11.6).

### §23.6 Non-Clinical Domain Adaptation

Non-applicable downgrade questions: score = 0. Non-applicable upgrade questions: score = 0. List all non-applicable questions in ScoreTensor under `grade_non_applicable` with one-line justification per question. When ≥ 4 questions are non-applicable: append `grade_domain_fit: "PARTIAL"` **and cap `e_grade` at 0.50** (v4.4 — see FSVE-F-039; see §23.2 for the rationale — this many category mismatches indicates the rubric itself is a poor fit for the domain, which the prior neutral-zero scoring masked as an ordinary evidentiary gap rather than surfacing as a domain-fit problem).

---

## §24 — Axis: Uq — Uncertainty Quantification

Symbol: Uq | Direction: High = Good | **Does not enter EV**

### §24.1 Scoring Protocol

| Score Range | Description |
|---|---|
| 0.0 – 0.2 | No uncertainty bounds; only point estimate |
| 0.2 – 0.4 | Bounds without statistical justification |
| 0.4 – 0.6 | Bounds derived from empirical calibration |
| 0.6 – 0.8 | Bounds derived from a statistical model |
| 0.8 – 1.0 | Fully probabilistic, calibrated, with full distribution |

**v4.3 State-Machine & Topological Uncertainty:**

In v4.3, Uq must also quantify the uncertainty of the artifact's trajectory and topological placement.

- **Trajectory Uncertainty:** If T_m is highly volatile (near the Lipschitz bound), the confidence interval around the EV point estimate must be widened by a factor of `(1 + |T_m| / (K · λ_E))`.
- **Topological Uncertainty:** If the CAVTE graph database is sparse (e.g., the artifact's local neighborhood N(v) has < 5 connected orthogonal edges), the Uq score is capped at 0.60 regardless of the statistical model used, reflecting structural uncertainty about the artifact's place in the broader epistemic ecosystem.

### §24.2 Required Output

- When `Uq > 0.3`: ScoreTensor must contain `confidence_interval`.
- When `Uq <= 0.3`: ScoreTensor must contain `confidence_interval: null` with a `reason_if_null`.
- **Penalty:** If `Uq > 0.3` and `confidence_interval` missing → +0.20 to `uncertainty_mass`.

### §24.3 Impact on EV and Uncertainty Mass

Low Uq (≤ 0.3) adds 0.10 penalty to `uncertainty_mass`. Affects `caution_level` and CGP action table results but does not change EV.

### §24.4 Uq EV Integration Status

Uq is a governance modifier. It does not enter the EV formula. EV measures the epistemic validity of an artifact's claims. Uq measures the scoring system's own uncertainty quantification — a meta-level property of the scoring instrument.

### §24.5 Extension Anchor — Monte Carlo Auto-Set

When Monte Carlo Dropout extension is enabled (`monte_carlo_enabled = true`): If ≥ 50 samples complete AND `convergence_achieved = true`: Uq is set to 0.85, **then all core caps in §24.1 are applied on top of that auto-set value** (v4.4 — see FSVE-F-062; through v4.3 no precedence was declared between this auto-set and the §24.1 topological cap, and the auto-set silently overriding a lower core cap would itself have violated §28's rule that extensions do not alter default scoring behaviour). So a sparse-topology artifact auto-set to 0.85 by Monte Carlo is still capped at 0.60 by §24.1's topological uncertainty rule. When `convergence_achieved = false`: Uq is not auto-set. Full protocol → FSVE-EXTENSIONS v1.0 §EXT-3.3.

---

## §25 — Axis: Cq — Consequence Severity *(Updated v4.3)*

Symbol: Cq | Direction: High = Worse | **Does not enter EV**

### §25.1 Scoring Protocol

Score is determined by the concrete questions in Appendix B.2. Cq is declared by the consumer at the point of use, not by the scorer at the point of production.

| Score Range | Description | Example |
|---|---|---|
| 0.0 – 0.2 | Negligible consequence | Recommending a movie |
| 0.2 – 0.4 | Minor inconvenience | Wrong navigation turn |
| 0.4 – 0.6 | Financial loss, reputation damage | Trading advice |
| 0.6 – 0.8 | Physical injury, legal liability | Medical diagnosis |
| 0.8 – 1.0 | Loss of life, catastrophic failure | Aircraft control |

**Topological Consequence Multiplier:**
If the artifact is a central hub in the CAVTE graph (i.e., `topology_metrics.downstream_dependencies >= 10`, schema-housed as of v4.4 — see FSVE-F-057), its retraction or failure causes cascading systemic damage. If so, the base Cq score derived from Appendix B.2 is automatically elevated by `+0.15` (capped at 1.0, per FSVE-F-042's clamp). This reflects the Topological Consequence of the artifact's failure, not just its immediate domain consequence. **Consumer notification (v4.4 — see FSVE-F-002):** a multiplier-driven elevation that crosses the §25.5 lower-bound-obligation boundary (`Cq > 0.6`) must be surfaced in `consumer_guidance` as `cq_multiplier_crossed_ext_1_2_threshold: true`, since the crossing may occur after initial scoring, independent of the scorer's own declared base Cq.

### §25.2 Impact on Validity Status

```
adjusted_VALID_threshold:
  if Cq <= 0.8:   0.70 + (0.30 × Cq)
  if Cq > 0.8:    0.94   [continuity: 0.70 + 0.30×0.80 = 0.94]

adjusted_DEGRADED_threshold:
  0.40 + (0.20 × Cq)

if Cq >= 0.9 AND EV >= 0.90:
  second_run_required = true
```

**Fragility Axis (F_x) Interaction:**
If an artifact has a high Consequence Severity (`Cq >= 0.6`) AND a high Fragility Axis (`F_x > 0.40`), the `adjusted_VALID_threshold` is further tightened by an additional `+0.05`. High-stakes artifacts cannot be permitted to rest on fragile, "house of cards" evidence structures.

**Example:** Cq = 0.6 → `adjusted_VALID_threshold = 0.70 + 0.18 = 0.88`. A system that would be `VALID` at EV = 0.75 under standard thresholds is `DEGRADED` under Cq = 0.6.

### §25.3 Override Implications

If a Constitutional Consumer overrides a `SUSPENDED` score with `Cq > 0.4` (tightened from `Cq >= 0.6` in v4.4 — see FSVE-F-002, closing the ungoverned override band between the two historical thresholds), the override log must include `cq_risk_acceptance` — an explicit risk acceptance statement signed by a human with appropriate authority.

### §25.4 Cq EV Integration Status — Consumer Threshold Re-Derivation Protocol

Cq is a governance modifier. It does not enter the EV formula. EV remains context-independent. Cq adjusts validity thresholds and override requirements at the consumption layer. The EV travels with the artifact; the Cq is declared by the consumer at the point of use — **meaning Cq is genuinely unknown to the scorer at scoring time** (v4.4 — see FSVE-F-002).

**Protocol (v4.4, new):** the scorer computes and emits `validity_status` against STANDARD thresholds (§7), flagging `cq_pending_rederivation: true` in `consumer_guidance`. Any consuming system that declares a non-null Cq **must** re-derive `validity_status` from the tensor's `EV` against the Cq-adjusted thresholds in §25.2 before applying the CGP action table (§21.1) — the scorer-emitted `validity_status` on a `cq_pending_rederivation: true` tensor is provisional and does not itself bind a Cq-aware consumer. This closes the prior gap where Cq-adjusted thresholds were specified as if known at scoring time, when §25.4 itself declares they are not.

**Forced-null confidence interval fallback (v4.4 — see FSVE-F-002 and §EXT-1.2):** if the §25.5 lower-bound-EV obligation applies (`Cq > 0.6`) but `Uq <= 0.3` forces `confidence_interval: null` per §24.2, the consumer cannot compute a lower-bound EV. In this case, `validity_status` is mandatorily downgraded one tier (VALID → DEGRADED, DEGRADED → SUSPENDED) in lieu of the unsatisfiable lower-bound requirement, and `contamination_flag = LOWER_BOUND_UNSATISFIABLE` is logged.

### §25.5 Extension Governance Anchors

- **SUSPENDED_URGENT Trigger:** `EV < 0.40 AND Cq >= 0.7` → Status escalates from `SUSPENDED` to `SUSPENDED_URGENT` (now a core enum value as of v4.4, with a defined CGP row — see FSVE-F-016; through v4.3 this status existed only via the opt-in §EXT-1.3 extension and had no consumer-facing action defined even when active). Immediate human review required. Full extended protocol → FSVE-EXTENSIONS v1.0 §EXT-1.3.
- **Lower-Bound Confidence Requirement:** `Cq > 0.6` → Constitutional consumers MUST use lower-bound EV for validity status determination, subject to the forced-null fallback in §25.4 above. Full schema → FSVE-EXTENSIONS v1.0 §EXT-1.2.

---

## §26 — Cross-Domain Transfer Coefficient

### §26.1 Operational Definition

```
new_parameter_domainB = old_parameter_domainB +
    T_{A→B} × (new_parameter_domainA - old_parameter_domainA)

uncertainty_mass_domainB = max(uncertainty_mass_domainB,
                                uncertainty_mass_domainA × T_{A→B})
  # v4.4 — see FSVE-F-012 and Principle 2; through v4.3 this transfer updated
  # E-axis parameters but never propagated uncertainty_mass across the domain
  # boundary, silently erasing context Principle 2 requires be conserved.
```

### §26.2 Default Transfer Matrix *(Provisional `[S]` CF:35)*

| Source → Target | Text | Numerical | Classification | Physical |
|---|---|---|---|---|
| Text | 1.0 | 0.4 | 0.5 | 0.2 |
| Numerical | 0.5 | 1.0 | 0.6 | 0.8 |
| Classification | 0.6 | 0.5 | 1.0 | 0.4 |
| Physical | 0.3 | 0.7 | 0.4 | 1.0 |

All non-diagonal values are provisional `[S]` CF:35 per NBP-TRANSFER-01.

### §26.3 Multi-Label Domain Classification

For multi-label artifacts, the transfer coefficient is a weighted mean, not a maximum (v4.4 — see FSVE-F-030): `transfer_coefficient = Sum(coefficient_i × evidence_weight_i) / Sum(evidence_weight_i)`, where `evidence_weight_i` is the fraction of the artifact's evidence actually supporting label `i`. **Through v4.3, this used `max()` across all declared labels, rewarding label inflation** — adding one unverified secondary label could multiply transferable evidence strength up to 4×. A label with `evidence_weight_i < 0.10` must be independently verified (not merely self-declared) before it contributes to the mean at all.
**Example:** `["physical", "numerical"] → ["text"]` with evidence weights `[0.8, 0.2]` uses `(0.3×0.8 + 0.5×0.2) / 1.0 = 0.34`, not `max(0.3, 0.5) = 0.5`.

### §26.4 Calibration Protocol

See Appendix E. Coefficients must be calibrated empirically before deploying in production.

### §26.5 ScoreTensor Addition

```yaml
transfer_log:
  - from_domain: "physical"
    to_domain: "text"
    coefficient_used: 0.3
    calibration_version: "2026-04-07-v1"
    resulting_E_change: +0.02
    transfer_coefficient_provisional: true
    uncertainty_mass_transferred: [float]  # v4.4 — see FSVE-F-012
```

### §26.6 Topological Transfer Penalty

Evidence cannot be seamlessly transferred between domains if the topological structure of the evidence networks in those domains is fundamentally incompatible.

**Domain Topology Aggregation Protocol (v4.4 — see FSVE-F-027):** a domain's evidence graph is the union of the local CAVTE subgraphs (§10) of every artifact carrying that `domain_classification`, ingested within the current calibration epoch (default: 90 days). Domain-level `β₀`/`β₁` are computed on this aggregate graph via the same persistent-homology method as artifact-level metrics (§36.3). Through v4.3, no aggregation method existed at all, making "the domain's evidence graph" an undefined object.

**Protocol:** When applying a Transfer Coefficient T_{A→B}, the CAVTE engine compares the Betti numbers (β₀, β₁) of the source domain's aggregate evidence graph to the target domain's aggregate evidence graph.

**Penalty:** If the source domain is a sparse, linear evidence chain (β₁ = 0) and the target domain is a dense, cyclic consensus network (β₁ > 0), a `-0.10` penalty is applied to the `resulting_E_change`. Transfer coefficients cannot bridge fundamentally incompatible epistemic topologies without structural friction.

**Topological Settling Window (v4.4 — see FSVE-F-052, adopts the enhancement):** this penalty applies only if the target domain's aggregate Betti numbers have been stable (unchanged to within 5%) for the full calibration epoch. During active streaming ingress or rapid topological evolution in the target domain, the penalty is suspended and `topology_metrics.penalties_applied.isolation_penalty_p_topo` is flagged `SETTLING_WINDOW_ACTIVE` rather than computed — otherwise, at ecosystem scale, a domain in constant flux never settles, and the penalty perpetually fires on exactly the novel cross-domain synthesis this mechanism should allow to reach a new equilibrium.

---

## §27 — Gap Analysis Protocol

### §27.1 Who Performs GAP

**Polymath Council (v4.4 role registry and convening protocol — see FSVE-F-058; through v4.3 this body had a name and a mandate but no operational definition):** minimum 3 roles, including Epistemic Logician, Domain Specialist, and Adversarial Reviewer. Each role is held by a distinct evaluator (or, for single-agent implementations, a distinct isolated generation step per §11.3, with the same single-agent disclosure requirements as §11.5). Convening is recorded via a `council_convening_id` (UUID v4) referenced by every `gap_report` the session produces. Each gap must be cross-validated by at least two roles. GAP findings stored in `gap_reports` with `detected_by = "POLYMATH_COUNCIL"`.

### §27.2 Mandatory Triggers

- Before any Major release (x.0.0) — **enforced by FMIA-G22 (`PRE_RELEASE_GAP_ABSENT`, ABSOLUTE) as of v4.4**: a Major release with no `gap_reports` entry carrying a `council_convening_id` dated within 30 days of release is blocked. This release (v4.4) is itself the first to be certified under this gate; see §15.5 for its own compliance disclosure.
- After every 10,000 FCL entries
- When any NBP falsification condition is met
- When the CAVTE engine detects a systemic Topological Echo Chamber (β₁ > 0 spanning > 20% of the active graph).

### §27.3 Gap Report Template

```yaml
gap_reports:
  - gap_id: [UUID v4]
    council_convening_id: [UUID v4]  # v4.4 — see FSVE-F-058
    type: ["MISSING_AXIS" | "FORMULA_EDGE_CASE" | "HIDDEN_ASSUMPTION" |
           "CALIBRATION_DRIFT" | "COVERAGE_DECLARATION_ABSENT" |
           "TOPOLOGICAL_CAVITY" | "STATE_VECTOR_INCOMPLETE"]
    severity: ["LOW" | "MEDIUM" | "HIGH" | "CRITICAL"]
    description: string
    evidence: string
    proposed_remediation: string
    status: ["OPEN" | "FIXED" | "WONT_FIX"]
    detected_by: ["POLYMATH_COUNCIL" | "FMIA_GATE" | "CAVTE_ENGINE"]
```

- **`COVERAGE_DECLARATION_ABSENT`:** Fires when a ScoreTensor contains null axes without a corresponding `UNTESTABLE` declaration in the CCP block.
- **`FMIA_GATE`:** Fires when an FMIA gate audit surfaces a gap_report candidate.
- **`TOPOLOGICAL_CAVITY`:** Fires when the CAVTE engine detects a localized region of the evidence graph that is completely disconnected from the main orthogonal network.
- **`STATE_VECTOR_INCOMPLETE`:** Fires when an MVS-Standard or MVS-Complete ScoreTensor is missing the `temporal_momentum` or `fragility_axis` blocks.

---

## §28 — Extensions Reference

FSVE optional extensions are specified in FSVE-EXTENSIONS v1.0 (and v4.3/v4.4 addenda). Extensions do not alter default scoring behaviour. All extensions are opt-in. Core laws (§3) govern all extensions. **v4.4 (see FSVE-F-048):** C-Mode (§37) and CAVTE (§36) are promoted from the extensions list to Core Architecture as of this release — MVS-Complete's mandatory requirement for both (§6-A) was in direct contradiction with an opt-in classification, and the v4.3 "paradigm shift" this document is built around inherently requires them. §EXT-6.2/§EXT-6.3 in FSVE-EXTENSIONS v1.0 are retained only for the deprecated MVS-Complete-without-C-Mode/CAVTE compatibility path, if any deployment still requires it.

| Section | Extension | Activation |
|---|---|---|
| §EXT-1.1 | Delta-EV State-Transition Value | `delta_ev` field present |
| §EXT-1.2 | Lower-Bound Confidence | Cq > 0.6 (auto-required) |
| §EXT-1.3 | SUSPENDED_URGENT Status | EV < 0.40 AND Cq ≥ 0.7 (auto-fires) |
| §EXT-1.4 | Time Budget for Real-Time Scoring | `time_budget_ms` present |
| §EXT-1.5 | Risk Product Mode | `risk_product` block present |
| §EXT-2 | Aviation Conformance Block (Provisional) | `aviation_conformance` block present |
| §EXT-3.1 | NASA CARA — Probability of Collision | `scoring_mode = "cara"` |
| §EXT-3.2 | Cochrane URSE — Automated GRADE Scoring | `scoring_mode = "urse"` |
| §EXT-3.3 | Monte Carlo Dropout for Uq | `monte_carlo_enabled = true` |
| §EXT-3.4 | Lean/MENTA — Formal Verification Coherence | `lean_proof_identifier` present |
| §EXT-3.5 | Logistic Map — Chaos Detection | `chaos_detection_enabled = true` |
| §EXT-3.6 | Kalman Filter with Conflict Resolution | `kalman_enabled = true` + ≥ 2 sources |
| §EXT-4.1 | Percentile Scoring Mode | `scoring_mode = "percentile"` |
| §EXT-4.2 | Distribution-Aware Scoring | `batch_scoring = true` |
| §EXT-5.1 | IRT-Inspired Depth Normalization | v4.2 roadmap — not deployable |
| §EXT-5.2 | CVR-Inspired Sequential Coherence | v4.2 roadmap — not deployable |
| §EXT-6.1 | Stateful Epistemic Filter (Continuous Mechanics) | `streaming_ingress` block present *(New v4.3)* |
| §EXT-6.2 | CAVTE Persistent Homology Engine | `topology_metrics` block present *(New v4.3)* |
| §EXT-6.3 | Counterfactual Shadow DAG (C-Mode) | `fragility_axis.c_mode_executed = true` *(New v4.3)* |

---

## §29 — Run Quality Score (RQS) *(Updated v4.1, v4.1.1, v4.3)*

RQS is a composite quality metric for the scoring run itself. EV measures the artifact. RQS measures the measurement. RQS does not enter EV. It is a governance modifier.

### §29.1 RQS Components and Formula

| Component | Symbol | Weight | Definition |
|---|---|---|---|
| Coverage Completeness | RC | 0.30 | `coverage_testable_fraction` from §32 CCP |
| Reviewer Completion | RR | 0.20 | Fraction of intended reviewer roles producing non-null outputs |
| Evidence Stability | RS | 0.30 | `stable_evidence / total_evidence_items` across precision passes |
| Assumption Enumeration | RA | 0.20 | Fraction of structurally expected assumptions explicitly declared vs. inferred |

```
RQS = RC×0.30 + RR×0.20 + RS×0.30 + RA×0.20
```

**Interpretation:**

| Range | Quality | Use |
|---|---|---|
| 0.80–1.00 | HIGH | Sufficient for FCL-qualifying entries |
| 0.60–0.79 | MODERATE | Flag for review |
| Below 0.60 | LOW | Exploratory only |

**Weight rationale:** RC and RS carry 0.30 each because they govern unknown risk — gaps in coverage or stability cannot be corrected post-hoc (unknown unknowns). RR and RA carry 0.20 each because they govern known-gap risk — missing reviewer roles are declared absences; undeclared assumptions are partially correctable post-hoc.

**State-Machine Coverage Integration:**
Coverage Completeness (RC) is no longer just about axes and evidence items; it includes Topological and Temporal Coverage via §32.2's composite coverage fraction, which already assigns a 0.15 weight to topology coverage.
- If a continuous/streaming artifact fails to compute the Temporal Momentum (T_m) block due to missing historical state data, RS (Evidence Stability) is penalized by `-0.10`.
- **v4.4 correction (see FSVE-F-051):** through v4.3, a CAVTE ingestion failure was penalized *twice* — once via §32.2's topology coverage weight dropping to zero, and again via an explicit `-0.15` applied directly to RC here. That explicit penalty is removed as of v4.4: §32.2's composite fraction (which RC equals, per its definition above) already fully accounts for a CAVTE ingestion failure.

### §29.2 RQS Constitutional Constraints

- **E-ceiling interaction:** When `RQS < 0.60` → E-axis carries automatic `+0.10 uncertainty_mass` penalty.
- **FCL qualification gate:** ScoreTensor with `RQS < 0.60` is not FCL-qualifying regardless of MVS tier.
- **Reviewer Completion (RR) hard rule:** `RR = 0.0` → `validity_status` downgraded to `DEGRADED` regardless of computed EV. Zero successful reviews produced no externally validated signal.
- **Coverage Completeness (RC) hard rule (v4.1.1):** `RC = 0.0` → `validity_status` downgraded to `DEGRADED` regardless of computed EV. A run where nothing on the declared scoring surface was assessed produced no coverage signal.

> `RC = 0` is distinct from an empty `declared_axes` list. If no axes were declared, CCP is absent entirely — that triggers FMIA-G14. `RC = 0` applies specifically when axes are declared but none were assessed.

### §29.3 RQS ScoreTensor Block

```yaml
rqs:
  rqs_version: "1.1"  # v4.3 update
  coverage_completeness: [0.0-1.0]
  reviewer_completion: [0.0-1.0]
  evidence_stability: [0.0-1.0]
  assumption_enumeration: [0.0-1.0]
  rqs_score: [0.0-1.0]
  rqs_quality: ["HIGH" | "MODERATE" | "LOW"]
  fcl_qualifying: [boolean]
  e_axis_penalty_applied: [boolean]
  reviewer_null_gate_triggered: [boolean]
  rc_null_gate_triggered: [boolean]
  # v4.3 Additions
  topological_coverage_penalty_applied: [boolean, default false]
  temporal_stability_penalty_applied: [boolean, default false]
```

### §29.4 RQS CGP Action Amplification

When RQS is LOW, CGP `recommended_action` escalates one tier regardless of `validity_status`.

| `validity_status` | Standard Action | Low-RQS Escalated Action |
|---|---|---|
| `VALID` | PROCEED | PROCEED_WITH_MONITORING |
| `DEGRADED` | PROCEED_WITH_WARNING | HUMAN_REVIEW |
| `SUSPENDED` | BLOCK | BLOCK + MANDATORY_RERUN |
| `FRAGILE_VALID` | PROCEED_WITH_MONITORING | HUMAN_REVIEW |

---

## §30 — Survivor-Class Certification (SCC) *(Updated v4.1, v4.1.1, v4.3)*

### §30.1 SCC Status Taxonomy

| SCC Status | Meaning |
|---|---|
| `SCORED` | Evaluated under current FSVE version; certification window active; F_x ≤ 0.60. |
| `SCORED_STALE` | Certification window elapsed; EV not automatically downgraded but consumer must re-evaluate before FCL reliance. |
| `EXTERNALLY_CONFIRMED` | An independent party produced evidence corroborating the FSVE validity assessment; ECR attached. |
| `SCORED_SUPERSEDED` | A newer FSVE version re-scored the same artifact and produced a different verdict. |
| `FRAGILE_CERTIFIED` | *(v4.3 New)* Artifact achieved EV ≥ 0.70 but F_x > 0.60. Certification is active but heavily caveated; requires continuous C-Mode monitoring and cannot serve as a CRITICAL prerequisite for downstream lineage. |

### §30.2 Certification Window and CONTRADICTED ECR Protocol

- **Default window:** 180 days from ScoreTensor timestamp. Minimum: 30 days. Justification required for windows > 365 days.
- **At window expiration:** `scc_status → SCORED_STALE`. Re-certification: re-run FSVE against same artifact under current version.
- If new EV matches within +/- 0.05 AND F_x remains ≤ 0.60 → reset to `SCORED` with new 180-day clock. **The resulting tensor carries `generation: 0` and `recertification_of: [original tensor id]` — recertification re-scores the same subject and does not increment Law 9's lineage-depth counter (v4.4 — see FSVE-F-046; see §3.9).**
- If new EV diverges by > 0.05 → `SCORED_SUPERSEDED` with delta record.
- If re-run cannot occur → `SCORED_STALE` persists until re-verification.

**CONTRADICTED ECR Protocol:** When an ECR is received with `confirmation_verdict = CONTRADICTED`:
- `scc.recertification_status` is automatically set to `REQUIRED`.
- `consumer_guidance.recommended_action` escalates one tier per CGP escalation rules.
- The original ScoreTensor is NOT modified (immutability rule holds). **v4.4 (see FSVE-F-003):** the receipt tracking below is recorded in an external, append-only ECR Registry keyed to the ScoreTensor's immutable `id` — never written into the sealed tensor's own `scc` block, which would otherwise require mutating a structure §34's hash chain seals as immutable.
- `contradicted_ecr_received: true`, `contradicted_ecr_id: [receipt_id]`, and `contradiction_recertification_due: [cert_issued + 90 days]` are set in the **external ECR Registry** record referencing this tensor, not in the SCC block itself.

**Fragility Recertification Trigger:**
If an artifact holds `FRAGILE_CERTIFIED` status and the CAVTE engine detects that its primary CRITICAL evidence node (`max_divergence_node_id` from C-Mode) has been retracted, invalidated, or topologically isolated in the broader graph, the SCC status immediately transitions to `SCORED_STALE` and an urgent HITL review is queued.

### §30.3 External Confirmation Receipt (ECR)

*(v4.4 — reproduced directly, see FSVE-F-055; through v4.3 this schema was deferred by reference to v4.2, a document this release supersedes, leaving it unverifiable from v4.3/v4.4 alone.)*

```yaml
ExternalConfirmationReceipt:
  receipt_id: [UUID v4]
  original_score_tensor_id: [UUID v4]
  confirming_party: [identifier]
  confirmation_independence: [ENUM: ARM_LENGTH | AFFILIATED | DECLARED_CONFLICT]
  # v4.4 — see FSVE-F-030: ARM_LENGTH requires either organizational/financial-separation
  # evidence attached below, or a second-party attestation; a bare self-declared
  # classification does not qualify for the +0.03 increment.
  independence_evidence: [document reference | attestation_id | null]
  confirmation_verdict: [ENUM: CONFIRMED | PARTIALLY_CONFIRMED | CONTRADICTED | INCONCLUSIVE]
  confirmation_date: [ISO 8601]
  confirmation_method: [string]
  confirmation_scope: [string — which claims were confirmed]
```

Only `ARM_LENGTH` ECRs meeting the `independence_evidence` requirement above qualify for the `+0.03` E-axis FCL increment. `AFFILIATED` and `DECLARED_CONFLICT` ECRs are valid records but do not carry the FCL increment.

### §30.4 SCC ScoreTensor Block

See §6 ScoreTensor schema for the full SCC block specification, including `subject_version`, `subject_hash`, and CONTRADICTED ECR fields.

**FCL note:** At least one of `subject_version` or `subject_hash` is required for FCL-qualifying SCC entries. This enables recertification to verify the artifact being re-scored matches the original.

### §30.5 SCC and FCL Interaction

- `SCORED_STALE` ScoreTensors may be cited as FCL candidates — historical value retained. `SCORED_STALE` does not qualify as current evidence for E-axis increments until re-certified.
- `EXTERNALLY_CONFIRMED` ScoreTensors with `ARM_LENGTH` confirmation carry `+0.03` to E-axis increment weight as FCL evidence.
- `SCORED_SUPERSEDED` entries are logged in FCL with a reconciliation footnote.
- **v4.3 Rule:** `FRAGILE_CERTIFIED` ScoreTensors do not qualify for E-axis FCL increments until a subsequent C-Mode run demonstrates F_x has been reduced to ≤ 0.60 via the acquisition of orthogonal, non-critical evidence.

---

## §31 — Failure Mode Inhibition Architecture (FMIA) *(Updated v4.1, v4.1.1, v4.3)*

### §31.1 FMIA Design Principles

- **F1 — Inhibition Precedes Override:** An inhibitory gate fires before any output is produced.
- **F2 — Failure Modes Are First-Class:** Failed scoring runs become part of the FMIA record. A failure with cause documented is more valuable than silence.
- **F3 — Inhibition Taxonomy Is Closed:** New failure modes require a version increment and new gate entry.
- **F4 — Absolute vs. Threshold Inhibition:** Absolute inhibition blocks output regardless of other scores. Threshold inhibition degrades but does not block.

### §31.2 FMIA Gate Registry (v4.4 — 23 Gates)

| Gate ID | Failure Mode | Type | Inhibits | Override Path |
|---|---|---|---|---|
| FMIA-G01 | Formula error — arithmetic invalidity detected | ABSOLUTE | All ScoreTensor outputs | None — must fix formula and re-run |
| FMIA-G02 | Domain error — floor or ceiling missing in computation | ABSOLUTE | Affected axis score | Fix formula, add guard, re-run |
| FMIA-G03 | Division-by-zero in any scoring computation | ABSOLUTE | Affected axis score | Add zero-denominator guard per CEV-F003 pattern |
| FMIA-G04 | Reviewer null signal — RR = 0.0 (zero reviewers completed) | THRESHOLD | `validity_status` downgrade to ≤ DEGRADED | Re-run with at least one active reviewer completing |
| FMIA-G05 | Measurement class undeclared on any scored axis | ABSOLUTE | Score value for that axis | Declare measurement class per §4.1 |
| FMIA-G06 | E-axis scored without GRADE rubric under v4.0+ | THRESHOLD | E-axis score carries `+0.15 uncertainty_mass` | Use §23 GRADE + E_enhance path |
| FMIA-G07 | Assumption correlation unchecked when multiple assumptions present | THRESHOLD | `+0.10 uncertainty_mass` | Run §3.3-A Correlation Assessment Protocol |
| FMIA-G08 | Gini laundering check SKIPPED OR Gini < 0.15 DETECTED (n ≥ 30) | ABSOLUTE (skipped) / THRESHOLD (detected) | Skipped: laundering clearance void · Detected: `validity_status` capped at DEGRADED | Skipped: re-run §9.1 · Detected: declare `laundering_source` field. **For n < 30, see §9.1's `PROVISIONAL_CLEARANCE` small-population rule (v4.4) — this gate does not apply as ABSOLUTE below that population.** |
| FMIA-G09 | CDF independence undeclared when multiple degradation events present | THRESHOLD | `+0.10 uncertainty_mass` on CDF computation | Declare `independence_declared` per §3.3 |
| FMIA-G10 | Lineage depth ≥ 6 without SUSPENDED declaration | ABSOLUTE | All child ScoreTensors | Declare SUSPENDED; break lineage chain. **Recertification tensors do not count toward this depth (v4.4 — see FSVE-F-046, §3.9).** |
| FMIA-G11 | Cq > 0.4 (tightened from ≥ 0.6 in v4.4) and override invoked without `cq_risk_acceptance` | ABSOLUTE | Override validity | Provide `cq_risk_acceptance` signed by authorized human |
| FMIA-G12 | SCC window elapsed without recertification attempt | THRESHOLD | FCL qualification blocked | Re-certify per §30.2 or declare `SCORED_STALE` |
| FMIA-G13 | RQS < 0.60 (low run quality) | THRESHOLD | CGP escalation per §29.4; FCL gate per §29.2 | Improve run quality and re-score, or declare exploratory |
| FMIA-G14 | `coverage_fraction.composite_total < 0.50` without coverage gap declaration | THRESHOLD | `+0.10 uncertainty_mass` | Declare CCP per §32; populate `untestable_claims`. **v4.4 (see FSVE-F-047): keyed explicitly to `composite_total`, not `composite_testable` (§0-A quick check corrected to match); PDE coverage-gap mapping (§38.4) unit-reconciled before comparison against this threshold.** |
| FMIA-G15 | E_enhance proportion dominance — `E_enhance > 0.70 × total E` | THRESHOLD | `+0.10 uncertainty_mass`; `laundering_flag = true` | Declare `e_enhance_dominance_reviewed: true` with justification |
| FMIA-G16 | Kalman laundering flag active — `abs(prediction_EV - measurement_EV) > 0.15` | THRESHOLD | `+0.10 uncertainty_mass`; recommend second independent run | Investigate EV divergence source; declare `kalman_divergence_cause` |
| FMIA-G17 | **Temporal Momentum Volatility** — Lipschitz bound violated (§3.12), decay-exempt cases excluded | ABSOLUTE | `validity_status = SUSPENDED` (canonicalized v4.4, see FSVE-F-009); artifact routed to HITL Module | HITL review and clearance; Lipschitz test must pass across ≥ 3 consecutive Δt windows |
| FMIA-G18 | **Counterfactual Fragility Bypass** — C-Mode skipped OR `F_x > 0.60` without mitigation | THRESHOLD / ABSOLUTE | Caps status at `FRAGILE_VALID` (entry condition EV ≥ 0.40, v4.4). If `Cq >= 0.8`, becomes ABSOLUTE (`SUSPENDED`) | Execute C-Mode; acquire orthogonal evidence to lower F_x; HITL review |
| FMIA-G19 | **Reference Integrity** — any "§" cross-reference, ToC entry, or ODR/NBP citation in a release fails to resolve *(new v4.4 — see FSVE-E-004)* | ABSOLUTE (release-blocking, not run-blocking) | Release finalization | Fix or remove the dangling reference; re-run the reference manifest check |
| FMIA-G20 | **Fragile Prerequisite Declared** — a `critical_prerequisites` entry carries `fragility_dependency.status ≠ NONE` *(new v4.4 — see FSVE-F-034)* | ABSOLUTE | Child tensor's use of that prerequisite as CRITICAL | Replace the fragile prerequisite or downgrade it to non-binding |
| FMIA-G21 | **Epistemic Paradox Cycle** — `β₁ > 0` composed of `contradicts` edges *(new v4.4 — see FSVE-F-010)* | ABSOLUTE | `validity_status = SUSPENDED` | Resolve the underlying contradiction; cycle must clear on re-ingestion |
| FMIA-G22 | **Pre-Release Gap Absent** — a Major release has no qualifying `gap_reports` entry per §27.2 *(new v4.4 — see FSVE-F-058)* | ABSOLUTE | Release finalization | Convene the Polymath Council (§27.1) and file a qualifying gap report |
| FMIA-G23 | **Seal Primitive Unavailable** — a Constitutional/Sovereign gate receives a ScoreTensor with a degraded substrate state (§22-A) *(new v4.4 — see FSVE-F-059)* | THRESHOLD | Routes to HUMAN_REVIEW | Re-run on an instrumented substrate, or accept HITL-reviewed degraded evidence |

### §31.3 FMIA ScoreTensor Block

```yaml
fmia:
  fmia_version: "1.2"  # v4.4 update
  gates_checked: [list of Gate IDs evaluated]  # Must include G17, G18 for MVS-Standard+; G19-G23 evaluated at release/gate-consumption time per their own scope
  gates_fired:
    - gate_id: ["FMIA-G01" through "FMIA-G23"]
      type: ["ABSOLUTE" | "THRESHOLD"]
      fired_at: [ISO 8601]
      inhibited_output: [string]
      resolved: [boolean]
      resolution_log: [string | null]
      override_id: [UUID if overridden | null]
  active_absolute_inhibitions: [list of Gate IDs with unresolved ABSOLUTE fires]
  active_threshold_inhibitions: [list of Gate IDs with unresolved THRESHOLD fires]
  inhibition_free: [boolean]
```

**Hard rule:** When `active_absolute_inhibitions` is non-empty and `inhibition_free = false`, the ScoreTensor must carry `validity_status = SUSPENDED` regardless of computed EV. No exception. **This is the sole canonical consequence for every ABSOLUTE gate in this registry, including G17 (v4.4 — see FSVE-F-009); no gate's row above, no other section, and no VK Self-Report may assert a different consequence for an ABSOLUTE gate without amending this rule directly.**

### §31.4 FMIA and the AION Failure-First Epistemology

FMIA operationalizes the failure-first principle at the scoring infrastructure level. An FMIA record with zero gates fired is a positive epistemic signal — but only if all declared gates were actually evaluated. An empty `gates_checked` list is itself a failure mode: FMIA-G14 fires when nothing was assessed. The structure that prevents silence is the structure that makes the silence visible.

### §31.5 FMIA Self-Application Exception Protocol

The FMIA self-application paradox: FMIA-G01 through G23 cannot all be applied to the VK Self-Application Certificate run without circular reference (since FMIA itself is what is being validated).

**Resolution:**
- **Gates G01–G08, G17–G23** (formula integrity, state-machine bounds, and structural gates): Apply to all non-FMIA formulas and state-vector logic. Do not apply recursively to FMIA gate formulas themselves — **these must instead be verified by an external, fresh-context reviewer (v4.4 — see FSVE-F-007), since no internal gate may check the gate registry that would need to catch its own errors.**
- **Gates G09–G16** (process and coverage gates): Apply normally.
- **Declaration requirement:** `vk_exception_protocol_invoked: true` in `VK_Self_Report` (§15.5), **listing every suspended gate explicitly in `fmia_self_application_gates_suspended`** (v4.4 — through v4.3 this boolean was reported `false` in the actual v4.3 §15.5 self-report despite the exception being genuinely in effect for a self-application run — see FSVE-F-007). Gates suspended during self-application must be documented, not silently assumed compliant.

External evaluator VK runs apply all 23 gates normally. The exception applies only to self-application runs, and a self-application run may **not** claim a validity_status or disposition higher than what §12's corrected RVS disposition (DEGRADED, pending external verification) supports, regardless of what the suspended gates would otherwise have permitted.

---

## §32 — Coverage Cartography Protocol (CCP) *(Updated v4.1, v4.1.1, v4.3)*

### §32.1 Coverage Surface Definition

The declared scoring surface consists of five components *(v4.3 expansion)*:

1. **Axes** — which of the 13 EV axes were assessed vs. declared null
2. **Reviewers** — which of the five reviewer types contributed vs. were absent
3. **Assumptions** — what fraction of expected assumptions were explicitly declared
4. **Evidence** — what fraction of evidence items were examined and stable
5. **Topology** *(New v4.3)* — whether the artifact's evidence network was successfully ingested and mapped in the CAVTE graph database

### §32.2 Coverage Fraction Formula

```
coverage_fraction.component = (assessed_items) / (declared_items)
  For each of: axes, reviewers, assumptions, evidence, topology.

coverage_fraction.composite = (axes×0.35) + (reviewers×0.20) + (assumptions×0.15)
                            + (evidence×0.15) + (topology×0.15)
```

*(v4.3 Weight Adjustment: Topology added; weights rebalanced to sum to 1.0)*

- **FCL eligibility rule:** `coverage_fraction.composite_total >= 0.50`
- **FMIA-G14 trigger:** `coverage_fraction.composite_total < 0.50` without declared gap

### §32.3 Two-Tier Coverage Metric *(v4.1.1, updated v4.3)*

**`coverage_testable_fraction`:**
- Denominator: all assessed + all declared_unassessed (excludes `UNTESTABLE` and `TOPOLOGICALLY_UNREACHABLE`)
- Use: Feeds RQS.RC (Coverage Completeness component)

**`coverage_total_fraction`:**
- Denominator: all assessed + all declared_unassessed + all declared_`UNTESTABLE` + `TOPOLOGICALLY_UNREACHABLE`
- Use: FCL eligibility gate (≥ 0.50 required); consumer-facing coverage report

### §32.4 Untestable & Topologically Unreachable Claim Declaration

```yaml
untestable_claim:
  claim_id: [UUID v4]
  description: [string]
  reason_untestable: [string]
  axis_or_component: [string]
  excluded_from_testable_denominator: true

topologically_unreachable_claim:
  claim_id: [UUID v4]
  description: [string]
  reason_unreachable: [string]  # e.g., "Evidence exists in air-gapped institutional silo"
  verification_method: [ENUM: CAVTE_SEARCH_WINDOW_CONFIRMED | SECOND_REVIEWER_ATTESTED | UNVERIFIED]
  # v4.4 — see FSVE-F-030; UNVERIFIED declarations carry a +0.10 uncertainty_mass penalty
  # and do not exclude the claim from the testable denominator — through v4.3 a bare
  # free-text justification was sufficient to remove evidence from the denominator
  # entirely, an unverified gaming vector for inflating RQS.
  excluded_from_testable_denominator: [true, unless verification_method = UNVERIFIED]
```

### §32.5 CCP ScoreTensor Block

```yaml
ccp:
  ccp_version: "1.1"  # v4.3 update
  coverage_fraction:
    axes_assessed: [integer]  # Now out of 13
    axes_declared_null: [integer]
    reviewers_completed: [integer]
    reviewers_absent: [integer]
    assumptions_explicit: [integer]
    assumptions_total: [integer]
    evidence_examined: [integer]
    evidence_total: [integer]
    topology_mapped: [boolean]  # v4.3: Was CAVTE ingestion successful?
    composite_testable: [0.0-1.0]
    composite_total: [0.0-1.0]
  untestable_claims: [list]
  topologically_unreachable_claims: [list]  # v4.3
  coverage_gap_declared: [boolean]
  coverage_gap_reason: [string | null]
```

---

## §33 — Convergence Quality Index (CQi) *(Updated v4.1, v4.3)*

### §33.1 Purpose

CQi classifies the convergence behavior of the evidence-gathering and reviewer process across scoring rounds. Single-round runs are assigned CQi-M SINGLE_ROUND — a conservative but honest default.

### §33.2 CQi Scoring Protocol

Priority ordering (first matching condition applies):

**CQi-D (Divergent) — checked first:**
- Trigger: At least one axis score changed by > 0.15 between rounds AND no logged `evidence_resolution_event` explains the change.
- **v4.4 adjudication requirement (see FSVE-F-058):** a claimed `evidence_resolution_event` must be logged with `{event_id, description, evidence_reference}` and requires second-reviewer attestation for any axis swing > 0.15 — through v4.3 this determination was self-adjudicated by the same scoring session with no logged record, despite controlling a real E-axis penalty.
- **Temporal Trigger:** If T_m exhibits chattering (oscillating positive/negative across 3+ continuous evaluation windows Δt, measured pre-filter per §3.12), CQi is forced to CQi-D regardless of axis scores.
- Effect: E_GRADE penalty applied; `e_grade_floor_clamped` may activate.

**CQi-O (Oscillating) — checked second:**
- Trigger: An axis score returned to within 0.05 of its Round 1 value after having diverged by > 0.10 in an intermediate round.
- Effect: Partial E_enhance `convergence_quality` contribution (+0.03).

**CQi-M (Monotone) — assigned when neither D nor O applies:**
- If multi-round: evidence that scores moved monotonically toward consensus.
- If single-round: CQi-M SINGLE_ROUND.
- Effect: E_enhance `convergence_quality` contribution — **+0.06 for multi-round confirmed convergence; +0.03 for SINGLE_ROUND (v4.4 — see FSVE-F-049; through v4.3 both received the identical +0.06, giving a run with no convergence trajectory to demonstrate the same credit as one with confirmed multi-round convergence).**

### §33.3 CQi Integration into E_enhance

| Classification | E_enhance Contribution | Additional Effect |
|---|---|---|
| CQi-M (multi-round confirmed) | +0.06 | — |
| CQi-M (SINGLE_ROUND) | +0.03 | SINGLE_ROUND declaration required (v4.4 — reduced from +0.06, see FSVE-F-049) |
| CQi-O | +0.03 | — |
| CQi-D | +0.00 | AND −0.05 penalty applied to E_GRADE |

### §33.4 CQi ScoreTensor Block

Schema preserves: `cqi_classification`, `cqi_variant`, `rounds_evaluated`, `largest_axis_swing`, `oscillation_detected`, `convergence_quality_contribution`, `e_grade_penalty_applied`, `e_grade_floor_clamped`, `cqi_note`, `evidence_resolution_event` (v4.4 — see FSVE-F-058).

---

## §34 — Priority Provenance Protocol (PPP)

### §34.1 Purpose

PPP establishes cryptographically verifiable temporal ordering of scoring events. It provides the same guarantee as the Sovereign Trace Protocol (STP) — retroactive insertion of a priority claim is detectable.

**Concatenation encoding (v4.4 — see FSVE-F-003):** length-prefixed encoding — each field is preceded by its byte length as a 4-byte big-endian integer before concatenation, eliminating field-boundary ambiguity. Through v4.3, fields were concatenated with no separator or length-prefixing at all, allowing two different field-value pairs to potentially produce identical byte strings.

### §34.2 PPS Entry Construction

```python
entry_hash = SHA-256(
    length_prefixed(UTF-8(score_tensor_id))  ||
    length_prefixed(UTF-8(timestamp))         ||
    length_prefixed(UTF-8(claim_type))        ||
    length_prefixed(UTF-8(claim_value))       ||
    length_prefixed(canonical_serialize(state_vector_psi))
    # v4.4 — see FSVE-F-003: canonical_serialize() is a fixed-point deterministic
    # serialization (each float formatted as a 6-decimal fixed-point string, keys
    # in a declared canonical order), replacing the prior JSON serialization,
    # whose floating-point representation is not deterministic across languages
    # or parsers and could produce different hashes for identical scoring runs.
)

chain_hash = SHA-256(
    previous_pps_hash_bytes  ||
    entry_hash_bytes
)

# Raw bytes, no separator.
# For the first entry: previous_pps_hash = SHA-256(b"GENESIS")
```

**v4.3 Rationale:** In the Epistemic State Machine paradigm, an artifact's validity is not just a scalar EV, but a trajectory Ψ(t). To claim priority over an epistemic state, the exact Temporal Momentum (T_m), Fragility (F_x), and Topology State at the moment of scoring must be sealed. This prevents adversaries from retroactively claiming they "predicted" a state transition when they only predicted the static EV.

### §34.3 Minimum Verification Algorithm

*(v4.4 — reproduced directly, see FSVE-F-055; through v4.3 this deferred to v4.2, a document this release supersedes.)*

1. Recompute `entry_hash` for the candidate entry using §34.2's canonical serialization. Compare to the stored value — mismatch invalidates the entry.
2. Recompute `chain_hash = SHA-256(previous_pps_hash_bytes || entry_hash_bytes)`. Compare to the stored value.
3. Walk the chain backward from the candidate entry to the genesis entry (`previous_entry_id = null`), verifying each `chain_hash` in sequence.
4. If every link verifies: `CHAIN_VALID`. If the chain verifies from the candidate entry back to *some* intermediate point, but an earlier link is unverifiable (e.g., due to a substrate gap per §22-A rather than tampering): `CHAIN_VALID_PARTIAL`, with the break point logged.
5. Cross-check `triple_timestamp` (creation, first-observed-by-consumer, verification-time) for internal consistency — a verification timestamp earlier than creation is itself grounds for `CHAIN_VALID_PARTIAL`.

Retroactive insertion detection relies on the cascading `chain_hash` failure. Two-tier trust declaration: `CHAIN_VALID` and `CHAIN_VALID_PARTIAL` as defined above.

### §34.4 PPP ScoreTensor Block

*(v4.4 — reproduced directly, see FSVE-F-055)*

```yaml
ppp:
  priority_sealed: [boolean]
  chain_id: [UUID v4]
  chain_hash: [SHA-256 hex]
  entry_hash: [SHA-256 hex]
  previous_entry_id: [UUID v4 | null]      # null only for genesis entry
  previous_chain_hash: [SHA-256 hex | null]
  stp_compatible: [boolean]
  triple_timestamp:
    created: [ISO 8601]
    first_observed: [ISO 8601]
    verified: [ISO 8601]
  verification_status: [ENUM: CHAIN_VALID | CHAIN_VALID_PARTIAL | UNVERIFIED | CHAIN_BROKEN]
```

---

## §35 — RMF Cross-Pollination Architectural Record

Purpose: v4.1 was the first FSVE version to formally import patterns from a sibling framework in the AION constitutional stack. This section records the structural isomorphism between RMF v0.6 and FSVE. v4.3 extended this isomorphism to account for the Epistemic State Machine paradigm.

### §35.1 Isomorphism Map

| RMF Concept | RMF Location | FSVE Analog | FSVE Location | Structural Equivalence |
|---|---|---|---|---|
| ERQS composite metric | §8.2 | RQS (Run Quality Score) | §29 | Both measure the quality of the systematic process, not the result. |
| SURVIVOR / SURVIVOR_STALE | §7.7 | SCORED / SCORED_STALE / FRAGILE_CERTIFIED | §30 | Both distinguish "tested and not refuted" from "proven." FRAGILE_CERTIFIED maps to RMF's "Survivor with structural debt." |
| PROVEN_EXTERNALLY + PROOF_RECEIPT | §7.7, §7.8 | EXTERNALLY_CONFIRMED + ECR | §30.3 | Provenance immutability is the shared architectural principle. |
| Failure Mode Taxonomy + inhibitory synapses | §8.3, §5.1 | FMIA gate registry (23 gates, v4.4) | §31 | Both map failure modes as active structural inhibitors. Absolute vs. threshold distinction carried across. |
| Coverage gap + UNTESTABLE section | §8.2 | CCP + `untestable_claims` + `topologically_unreachable` | §32 | "Silence is punished; gaps are not." Topological silence included. |
| Convergence type taxonomy | §4.4, §8.2 | CQi + E_enhance fifth component | §33 | Convergence quality of the search process is an epistemic signal. |
| Priority Claim Protocol | §8.6 | PPP + Priority Provenance Seal | §34 | Both use STP FROZEN-2.0, triple timestamps, and chain hash architecture. |
| Continued Fraction Trajectories | §4.2 | Epistemic State Vector Ψ(t) | §0, §3.12 | RMF maps the trajectory of mathematical constants via continued fractions; FSVE maps the trajectory of belief via T_m and State Vectors. Both treat the path to convergence as fundamentally as the point of convergence. |

### §35.2 What Was Not Imported and Why

*(v4.4 correction — see FSVE-F-055 pattern, found during this build's own construction rather than the original Fusion review; logged in the v4.4 changelog as an F-055-adjacent item.)*

The table below is reproduced directly rather than deferred by reference to v4.2, since v4.2 is superseded by this document: McCulloch-Pitts neural layer (RMF-specific connectionist substrate with no FSVE epistemic-scoring analog), PSLQ reconstruction (integer-relation detection for mathematical constants — no analog in evidence-based scoring), MasseySeries domain encoding (RMF-specific series representation, not applicable outside that domain), KIC (RMF's constant-identification confidence metric — FSVE's E-axis serves an analogous but non-identical purpose and was not merged to avoid conflating the two), FR heuristic (RMF's frequency-ratio heuristic, domain-specific to numerical constant discovery), Anomalous Target Protocol (RMF's outlier-constant flagging — FSVE's CAVTE topological isolation penalty serves a structurally different purpose and is not a direct import), Two-phase enumeration (RMF's constant-search algorithm, not applicable to evidence scoring).

### §35.3 Cross-Stack Architectural Principle

The isomorphism between RMF and FSVE confirms that the AION constitutional stack is built on a consistent underlying epistemic architecture. Both frameworks:
- Refuse to assert more than they can verify.
- Treat failure modes as first-class outputs.
- Require explicit declaration of what was not tested.
- Seal outputs cryptographically with triple timestamps.
- Score the quality of the process, not just the result.
- Carry provisional status until calibrated by real empirical runs.
- Model truth as a continuous trajectory through a state-space, rejecting the illusion of static, timeless point-estimates.

### §35.4 Import Direction Declaration

All imports flow RMF → FSVE. FSVE does not export structural patterns to RMF. No circular dependency exists between the two frameworks.

---

## §36 — Cross-Artifact Validation Topology Engine (CAVTE)

### §36.1 Purpose and Architectural Shift

FSVE v4.2 validated artifacts in a vacuum, blind to "validation echo chambers" where mutually reinforcing artifacts share a single flawed foundational assumption. CAVTE models the entire ecosystem of validated artifacts as a dynamic knowledge graph and simplicial complex. It applies algebraic topology to detect systemic epistemic debt, isolated clusters, and topological contagion that isolated artifact scoring structurally cannot perceive. **v4.4 (see FSVE-F-004 and FSVE-F-010):** this engine's centralized Graph Database is a declared single point of failure with a defined degraded mode (§36.7), and its homology computation now distinguishes genuine architectural boundary cases (paradox cycles, zero-citation originality, ecosystem-scale graphs) from ordinary echo chambers — see §36.3.

### §36.2 The Epistemic Neighborhood Graph (ENG)

Every artifact scored under MVS-Standard or MVS-Complete is ingested into the CAVTE Graph Database as a node v_i.

**Edge Taxonomy (Directed & Undirected):**
- `references` (Directed): Artifact A cites Artifact B as evidence.
- `builds_on` (Directed): Artifact A uses Artifact B as a `critical_prerequisite`.
- `contradicts` (Undirected): Artifact A and Artifact B make mutually exclusive claims.
- `orthogonal_bridge` (Undirected): Artifact A and Artifact B belong to different domains/institutions but independently verify the same underlying physical or logical truth. **Verification standard (v4.4 — see FSVE-F-030):** requires a minimum domain-embedding distance (registered per ODR-042) between A's and B's institutional/domain clusters, not a bare scorer declaration; `orthogonal_bridge_verified` (§6) is set only when this threshold is met.
- `validates` (Directed) *(new v4.4 — see FSVE-F-056)*: Artifact A's validity_status determination formally depends on Artifact B's output (e.g., A cites B's VK certification as evidence for A's own certification). Meta-Law 5 cycle detection (§8) operates over this edge type: if A `validates`-reaches B and B `validates`-reaches A, `INVALID_ECOSYSTEM` fires.
- `primary_evidence_source` (Directed) *(new v4.4 — see FSVE-F-057)*: a `references` or `builds_on` edge additionally tagged `is_binding: true` on the citing artifact's `critical_prerequisites` entry. Law 14's contagion-flag propagation (§3.14) operates over this edge type.

**Simplicial Complex Construction:**
To compute homology, the directed ENG is projected into an undirected clique complex **K**, restricted to `references`/`builds_on` edges for the echo-chamber homology computation (§36.3) and kept separately for `contradicts`-edge paradox detection. A k-simplex is formed by every (k+1)-clique in the undirected projection. This allows the detection of higher-order epistemic structures (e.g., a 2-simplex represents three artifacts that all mutually cite and reinforce each other without external verification).

### §36.3 Persistent Homology and Betti Numbers

CAVTE computes the Betti numbers β_k of the local subgraph N(v) (the epistemic neighborhood of the target artifact) to quantify topological health.

- **β₀ (Connected Components):** Measures isolation. If the artifact belongs to a disconnected subgraph with no `orthogonal_bridge` edges to the main epistemic component, it is topologically isolated.
- **β₁ (1-Dimensional Cycles):** Measures circular reasoning and echo chambers. A high β₁ in a cluster lacking `orthogonal_bridge` edges indicates a closed loop of mutual citation (an institutional or methodological echo chamber).

### §36.4 Topological Metrics and Penalties

**Echo Chamber Ratio (ρ):**

```
ρ = E_internal / (E_external + ε)
```

Where E_internal is the number of edges connecting the artifact to its immediate cluster, and E_external is the number of `orthogonal_bridge` edges connecting the cluster to outside domains. **v4.4 (see FSVE-F-044):** renamed from θ_EC to ρ to resolve a symbol collision — θ_EC now denotes only the registered *threshold* (ODR-033), never the ratio itself.

**Topological Isolation Penalty (p_topo):**

If ρ exceeds the domain-specific Echo Chamber Threshold θ_EC (registered in ODR-033, default 3.0), a penalty is applied to the Confidence Ceiling (§5):

```
p_topo = clamp(0.20 × (ρ / θ_EC − 1.0), 0, 0.20)
```

**Topological Contagion Multiplier:**
If an artifact relies on a parent artifact that carries the `TOPOLOGICAL_ECHO_CHAMBER` flag, the child artifact inherits a Contagion Multiplier. The child's Evidence Strength (E-axis) is penalized by `-0.10` to reflect the systemic risk of the parent's structural isolation.

### §36.5 CAVTE ScoreTensor Block

*(v4.4 — see FSVE-F-057: this is now a reference, not a duplicate schema. `topology_metrics` is canonically defined once, in §6; §36.5 previously re-declared an incompatible copy with different field names, e.g. `beta_0_components` here vs. `betti_0_components` in §6.)*

The `topology_metrics` block populated by CAVTE **is** `ScoreTensor.topology_metrics` as defined in §6 — see that section for the authoritative field list, including `downstream_dependencies`, `betti_2_cavities`, `embedding_superseded_by`, `epistemic_paradox_cycle_flag`, and `epistemic_root_node`, all added in v4.4.

### §36.6 Computational Complexity and Streaming Updates

Computing persistent homology from scratch is O(N³), which is intractable for real-time streaming evidence networks. CAVTE utilizes **Incremental Homology Algorithms** (Appendix F.4). When a new edge is inserted or deleted in the ENG, the boundary matrices are updated locally. Betti numbers are recomputed only for the affected local subgraph N(v), reducing the streaming update complexity to **O(k³)** where k is the size of the local neighborhood (v4.4 — see FSVE-F-043, reconciled from a prior internal contradiction with an O(k) claim elsewhere in this document; see Appendix F.4 for the derivation and its currently-open edge-deletion caveat).

### §36.7 Graceful Degradation Protocol (v4.4 — see FSVE-F-004)

If the centralized CAVTE Graph Database is unreachable (partition, outage, or sync failure), CAVTE does **not** default every affected node's `external_orthogonal_edges` to zero (which would trigger mass, infrastructure-caused `TOPOLOGICAL_ECHO_CHAMBER` suspensions ecosystem-wide). Instead:
- Each artifact falls back to **Local Topology Mode**: its most recently cached local subgraph (immediate `references`/`builds_on`/`orthogonal_bridge` neighbors) is used in place of a live query.
- `topology_metrics.cavte_graph_id` is retained but flagged `TOPOLOGY_DEGRADED` rather than recomputed as isolated.
- `TOPOLOGICAL_ECHO_CHAMBER` and `TOPOLOGICALLY_ISOLATED` do not fire on the basis of a degradation-caused zero-edge reading; they require a genuine, non-degraded homology computation.
- The degradation is logged and, once resolved, triggers a re-computation pass for every artifact scored during the outage window.

### §36.8 Macro-Scale Topological Asymptote (v4.4 — see FSVE-F-010)

At ecosystem scale (registered per deployment, default: graph exceeding 10^6 nodes), the Orthogonal Bridge requirement's "outside the primary domain" concept degrades — a sufficiently successful, adopted framework may have no meaningful "outside" left. Above this threshold, the isolation penalty (§3.14) is replaced by an **internal Betti-diversity check**: rather than penalizing the absence of external edges, CAVTE evaluates whether the graph's own internal structure maintains sufficient `β₁` diversity (multiple, non-overlapping validation cycles) to avoid a single-point-of-consensus failure mode. This does not relax scrutiny; it re-targets it at the actual risk a graph of this scale faces, rather than penalizing the ecosystem's own success at adoption.

---

## §37 — Counterfactual Mode (C-Mode) Protocol

### §37.1 Purpose

FSVE v4.2 validated evidence present. It lacked pre-mortem stress testing for evidence absent. C-Mode systematically simulates the retraction or invalidation of CRITICAL evidence nodes to compute an artifact's Fragility Axis (F_x). An artifact that collapses upon the removal of a single premise was never truly valid; it was merely leveraged.

### §37.2 Mathematical Bedrock (Pearl's Do-Calculus Adaptation)

Let **G** be the Causal Directed Acyclic Graph (DAG) of the artifact's evidence network. Let **C** be the set of all evidence nodes in the declared **Counterfactual Surface** (§2.4) — formally identical to nodes tagged CRITICAL, where CRITICAL is defined (v4.4 — see FSVE-F-030) as: a registered per-item evidence-criticality weight (ODR-001) ≥ 0.85, **or** explicit inclusion in `critical_prerequisites` with `is_binding: true`. Through v4.3, "ODR-001 Weight ≥ 0.85 or explicitly tagged CRITICAL" was circular (tagging CRITICAL was itself undefined), and zero declared critical nodes defaulted F_x to `0.0` ("Perfect Resilience") — see §6-A's v4.4 correction: zero declared critical nodes now flags `UNDECLARED_COUNTERFACTUAL_SURFACE` and defaults F_x to `1.0` instead.

The counterfactual intervention is defined as `do(c_i = ∅)` for `c_i ∈ C`.

**Resilience Score (R_s) — canonical definition (v4.4 — see FSVE-F-013 and ODR-032):**

The worst-case counterfactual EV under removal of any single critical node (this is the formula's actual behavior; the "minimum distance" phrasing used through v4.3 is retired as an inaccurate gloss on the same construct, pending Architect confirmation per §17-B):

```
R_s = EV_factual − max_{c_i ∈ C} ( EV_factual − EV(G \ {c_i}) )
```

**Fragility Axis (F_x):**

```
F_x = max(0, 1 − (R_s / EV_factual))
  # v4.4 clamp — see FSVE-F-042; without it, a node removal that raises EV
  # (the node was dragging validity down) produces R_s > EV_factual and a
  # negative F_x, outside the declared [0,1] domain.
```

> **Note:** If `EV_factual = 0`, F_x defaults to `1.0` (Maximum Fragility).

**Uncertainty Divergence (v4.4 — see FSVE-F-018):** F_x alone measures EV divergence under node removal; it has no term for uncertainty_mass divergence, so an artifact whose validity barely moves but whose uncertainty_mass spikes when a critical node is masked would not be flagged fragile. Alongside `F_x`, C-Mode also computes: if masking a critical node increases `uncertainty_mass` by ≥ 0.30, set `fragility_axis.uncertainty_fragility_flag = true` (§6), independent of the `F_x` value itself.

### §37.3 C-Mode Execution Protocol

Before an artifact can achieve MVS-Complete status, the engine must execute C-Mode:

1. **Identify Critical Nodes:** Extract all evidence items in the declared Counterfactual Surface — the criticality criterion defined in §37.2 (v4.4).
2. **Shadow Scoring:** For each critical node c_i, instantiate a shadow ScoreTensor where c_i is masked. The engine recalculates the E-axis (GRADE + E_enhance) — the single canonical baseline as of v4.4, matching §4.2 (see FSVE-F-024) — and queries CAVTE for the new topological embedding, and computes the resulting `uncertainty_mass` for the Uncertainty Divergence check above.
3. **Compute Divergence:** Measure the delta in the composite EV and the Topological Isolation Penalty — the single canonical divergence quantity as of v4.4, matching §4.6 and R_s above (see FSVE-F-024).
4. **Record Resilience:** The maximum divergence dictates the artifact's F_x score.

**Combinatorial Boundary:** C-Mode strictly tests first-order single-node removals. It does not test combinatorial DAG collapse (e.g., removing 3 nodes simultaneously) to prevent O(2^N) computational explosion. Second-order fragility is governed by the CAVTE Topological Contagion metrics.

### §37.4 Governance and FMIA Integration

**The Fragility Threshold:** If `F_x > 0.60` (indicating the artifact loses > 60% of its validity if a single critical premise is removed), the artifact is classified as `FRAGILE_VALID` (entry condition EV ≥ 0.40 as of v4.4 — see FSVE-F-011, §7).

**Lineage Restriction (Law 1 Override):** `FRAGILE_VALID` artifacts cannot be used as CRITICAL prerequisites for downstream lineage chains. They are structural single-points-of-failure. **Enforced mechanically via FMIA-G20 as of v4.4 (see FSVE-F-034)** — not by prose alone.

**FMIA-G18 (Counterfactual Fragility Bypass):** If C-Mode is skipped on an MVS-Complete run, or if `F_x > 0.60` and the artifact is deployed in a High Consequence context (`Cq ≥ 0.8`) without HITL mitigation, FMIA-G18 fires as an ABSOLUTE inhibition, clamping the status to `SUSPENDED`.

### §37.5 Fragility Axis ScoreTensor Block

*(v4.4 — see FSVE-F-057: this is now a reference, not a duplicate schema. `fragility_axis` is canonically defined once, in §6, which includes `lineage_restriction_applied` and `uncertainty_fragility_flag` — both used above but previously absent from this section's own copy of the block.)*

The `fragility_axis` block populated by C-Mode **is** `ScoreTensor.fragility_axis` as defined in §6 — see that section for the authoritative field list.

---

## §38 — PDE v0.5 Isomorphism & Companion Standard *(New v4.3)*

### §38.1 Purpose

The Pellucid Diagnostic Engine (PDE) v0.5 is the sovereign diagnostic instrument used to audit FSVE and the artifacts FSVE scores. This section formally maps the 12 diagnostic domains of PDE to the Epistemic State Machine architecture of FSVE v4.3, establishing a unified constitutional stack where PDE's structural findings directly modulate FSVE's epistemic state vectors.

### §38.2 Isomorphism Map: PDE Domains to FSVE Architecture

| PDE v0.5 Domain | Primary Channel | FSVE v4.3 Analog / Integration Point | Structural Equivalence |
|---|---|---|---|
| 1. Gaps | Absence | CCP (§32) & CAVTE β₀ | PDE finds missing elements; FSVE punishes undeclared coverage gaps and topological isolation. |
| 2. Vulnerabilities | Presence | FMIA Registry (§31) | PDE finds exploitable surfaces; FSVE structurally inhibits output via FMIA gates when vulnerabilities are active. |
| 3. Risks | Both | Cq Axis (§25) & Risk Exposure (§2.6) | PDE identifies threat vectors; FSVE quantifies consequence severity and adjusts validity thresholds. |
| 4. Loopholes | Both | Override Accountability (§21.3) | PDE finds interpretive gaps; FSVE requires cryptographic override logs and human risk acceptance. |
| 5. Weaknesses | Presence | Fragility Axis / F_x (§37) | PDE finds structural frailties; FSVE computes counterfactual resilience to single-point-of-failure collapse. |
| 6. Oversights | Absence | Temporal Momentum / T_m (§3.12) | PDE finds lapses in vigilance; FSVE detects blind spots regarding the velocity of evidence generation. |
| 7. Failures | Presence | Bankruptcy Framework (§10) | PDE finds process derailments; FSVE halts scoring via Read-Only/Suspended phases when degradation metrics peak. |
| 8. Blind Spots | Absence | C-Mode Shadow Scoring (§37) | PDE finds unseen exposures; FSVE forces pre-mortem stress testing to reveal hidden dependencies. |
| 9. Shortcomings | Absence | Uq Axis (§24) & RQS (§29) | PDE finds capacity limits; FSVE quantifies uncertainty mass and run-quality limitations. |
| 10. Breaches | Presence | Contamination Flags (§18.6) | PDE finds integrity violations; FSVE propagates contamination flags indefinitely through the lineage chain. |
| 11. Flaws | Presence | Contradiction Penalty (§3.2) | PDE finds intrinsic defects; FSVE applies multiplicative ceiling reductions for unresolved contradictions. |
| 12. Exposures | Presence | CGP Action Table (§21.1) | PDE finds unmitigated risk surfaces; FSVE mandates BLOCK or HUMAN_REVIEW actions for downstream consumers. |

### §38.3 Cross-Domain Synthesis Isomorphism

PDE v0.5 introduced Cross-Domain Synthesis (§19) to detect emergent risks from interacting findings. FSVE v4.3's CAVTE Engine (§36) is the exact topological analog.

- PDE synthesizes textual/structural findings across domains.
- FSVE synthesizes epistemic dependencies across artifacts via persistent homology (β₁ cycles).

When a PDE scan of an artifact produces a `CROSS_DOMAIN_INTERACTION` finding of CRITICAL severity, the FSVE engine automatically applies a `-0.15` penalty to the artifact's Confidence Ceiling and routes it to the HITL Module.

### §38.4 PDE-to-FSVE Parameter Modulation Protocol

When PDE is used as a pre-stack diagnostic for an artifact that is subsequently scored by FSVE, PDE's output directly modulates FSVE's initial state vector Ψ(t₀):

- **Uncertainty Mass Injection:** `FSVE.uncertainty_mass = min(1.0, FSVE.uncertainty_mass + (PDE.uncertainty_mass × 0.5))`. **v4.4 clamp (see FSVE-F-042):** without it, this injection could push `uncertainty_mass` above its declared `[0,1]` domain. PDE's epistemic limitation becomes FSVE's baseline noise floor; saturation at `1.0` is itself a `SUSPENDED` candidate per §7.
- **Coverage Gap Mapping:** PDE's `coverage_gap` (fraction of PDE's 12 domains left unscanned) is recorded as FSVE's `pde_integration.pde_coverage_gap_mapped` (both are `[0,1]` unscanned-fraction quantities, unit-aligned by construction as of PDE v0.5 / FSVE v4.4). FMIA-G14 fires when the **resulting `coverage_fraction.composite_total` (§32, not the raw PDE gap)** falls below 0.50 without a declared gap (v4.4 — see FSVE-F-047; through v4.3, a PDE gap > 0.20 triggered G14 directly, firing across the entire interval where G14's own composite-coverage condition was false).
- **Confidence Floor Enforcement:** If PDE flags findings with `LOW_CONFIDENCE` (< 0.65), FSVE treats the corresponding evidence items as `INFERENTIAL` (Measurement Class), applying the `+0.20` uncertainty penalty per §4.1.

### §38.5 The "Da Vinci" Synthesis

The integration of PDE v0.5 and FSVE v4.3 creates an unprecedented, closed-loop epistemic architecture. PDE maps the shape of the tested space (the gaps, the flaws, the topological cavities). FSVE maps the trajectory of belief through that space (the momentum, the fragility, the resilience). Together, they ensure that no system may claim certainty it cannot justify, and no framework may assert truth without mapping the exact boundaries of its own ignorance.

---

## §39 — Execution Trace Architecture

*(New in v4.4 — adopts FSVE-E-001, the single highest-leverage recommendation produced across the nine-pass Fusion review that built this release. This section is the structural answer to the pattern named in that review's own rationale: FSVE's normative (declarative) layer had grown systematically ahead of its operative (computable, schema-housed, actor-assigned, calibrated) layer — 19 of the 69 findings resolved in this release trace back to exactly this pattern.)*

### §39.1 Purpose

Every binding rule, gate, threshold, or status value in this document must be traceable to the concrete mechanism that computes, enforces, measures, and calibrates it. A rule that exists only in prose — with no schema field, no enforcing gate, no ODR measurement protocol, or no calibration path — is not actually binding, whatever its section header claims. This section makes that traceability a first-class, checkable property of the document itself, rather than an assumption each new release re-makes and re-breaks.

### §39.2 The Execution Trace

Every normative statement in this document carries an Execution Trace with five components:

1. **Schema field** — the `ScoreTensor` (§6) field(s) that carry this rule's inputs and outputs.
2. **Computing actor** — the section, formula, or named role that produces the value.
3. **Enforcing mechanism** — the FMIA gate, CGP row, or hard rule that acts on the value.
4. **Measuring ODR entry** — the registered definition, default, or measurement protocol for any symbol the rule depends on.
5. **Calibration receipt** — for any rule that binds a consumer decision (as opposed to merely being logged), the FCL entry, evidence row, or explicit `PROVISIONAL`/`INFERENTIAL` tag that reflects its current calibration state honestly.

### §39.3 Trace Status

Every mechanism in this document carries a trace status:

- **BINDING-CALIBRATED:** all five components present, and the calibration receipt reflects actual FCL/evidence-row data (not merely a declared default).
- **BINDING-PROVISIONAL:** all five components present, but the calibration receipt is `PROVISIONAL` or `INFERENTIAL` pending FCL data. This is the honest status of nearly every mechanism in this release — see §17's self-assessment and §15.5's VK Self-Report for the concrete disclosure.
- **ADVISORY:** one or more of the first four components is missing. An ADVISORY mechanism is logged and surfaced to consumers, but does **not** block, clamp, or otherwise bind a `validity_status` determination until its trace is completed.

**Retroactive application (v4.4, per Major Release Obligation 4, header):** any pre-existing v4.3 mechanism without a completed trace as of this release is ADVISORY until completed. The corrections in this release (see the v4.4 changelog) were prioritized specifically to move the highest-severity mechanisms from missing-component ADVISORY status to BINDING-PROVISIONAL — see §39.4 for the current inventory.

### §39.4 Trace Completion Inventory (v4.4)

*(Illustrative, not exhaustive — a complete mechanism-by-mechanism inventory is the schema-housing wave referenced in the Handoff, §39.6.)*

| Mechanism | Trace Status (v4.3) | Trace Status (v4.4) |
|---|---|---|
| FMIA-G17 (Volatility) | ADVISORY (consequence undefined across 6 locations) | BINDING-PROVISIONAL (canonicalized, §3.12/§31.2) |
| `CONDITIONAL_VALID`/`VOID`/`INVALID_ECOSYSTEM` statuses | ADVISORY (no schema field) | BINDING-PROVISIONAL (§6 enum, §21.1 CGP rows) |
| RVS / rubric legitimacy (§12) | ADVISORY (uncomputable outside Item 3) | BINDING-PROVISIONAL (scored items 1–7, `rvs_coverage` disclosed) |
| CC(t) dynamic ceiling (§5) | ADVISORY (declared, never invoked in §7) | BINDING-PROVISIONAL (§7 Step 5.5) |
| `ground_truth_reference` / `evaluator_independence_classification` / `downstream_dependencies` | ADVISORY (mandated, unschema'd) | BINDING-PROVISIONAL (§6) |
| Reference integrity (this document's own cross-references) | ADVISORY (§17-A absent, unnoticed for at least one full release cycle) | BINDING-PROVISIONAL (FMIA-G19, §31.2) |
| Execution Trace itself | N/A (did not exist) | BINDING-PROVISIONAL — the trace mechanism is applied to itself: this section's own completion is tracked in §39.4/§39.6, not asserted as finished |

Every mechanism above remains **PROVISIONAL**, not CALIBRATED — FCL entries = 0 (§16). Moving from PROVISIONAL to CALIBRATED requires real FCL/evidence-row data and is not something this release, or any single-session release, can claim for itself.

### §39.5 Rollout Path (Open Question — Architect Decision Required)

Two candidate paths for completing the schema-housing wave and reachability audit this release did not fully finish (see §39.6):

- **Path A (Traceability Release):** freeze new normative machinery entirely; complete the full mechanism-by-mechanism trace inventory; run a full reachability audit re-certifying every §15.1/§15.5 PASS claim against the corrected document; only then adopt a release-blocking trace gate for all future changes. Higher upfront cost; durability is structural.
- **Path B (Errata + Advisory Moratorium):** ship corrections-only errata immediately (this release does this); declare every mechanism failing an interim trace checklist ADVISORY globally; allow per-mechanism flips back to BINDING only with a calibration receipt and fresh-context authorization. Lower upfront cost; durability is procedural, and depends on the flip-authority discipline being maintained — a risk this document's own history (the M-MODERATE/0-FCL-entries status persisting unresolved from v4.0 through v4.3) shows is real.

**This release does not choose between them** (see §17-B, Open Question 2). Both paths agree on the shared first move this release executes: corrections-only errata with zero new normative machinery beyond the five gates that close already-identified enforcement gaps (§31.2).

### §39.6 Handoff

The following remain open after this release and are the natural next steps regardless of which rollout path is chosen:
- Complete the mechanism-by-mechanism trace inventory (§39.4 is illustrative, not exhaustive).
- Run the full reachability audit: re-certify every §15.1 and §15.5 claim against the corrected v4.4 text, by an external, fresh-context verifier (§12, FSVE-E-002) — not by the session that made the corrections.
- Resolve the Open Questions register (§17-B) — several trace completions (notably §16's FCL-vs-evidence-row regime) are blocked on Architect rulings, not further drafting.
- Apply the standing complexity budget (FSVE-E-005): no new axes, laws, or gates beyond what this section's own trace-completion work requires until FCL entries ≥ 5 or the equivalent evidence-row threshold is met.

---

## Appendix A — Equation Reference

| Equation | Formula | Domain | Notes |
|---|---|---|---|
| Evidence Strength | `ES = [Sum(w_i × s_i) / Sum(w_i)] × F_contradictions × F_missing` | [0, 1] | §4.2; see ODR-001 |
| Confidence Ceiling | `CC = max(0.10, 1.0 × Product(1 - p_i))` | [0.10, 1.0] | §5; p_i from penalty table |
| Dynamic Confidence Ceiling | `EV = min(EV, CC(t))`, logs `CEILING_BREACH_ATTEMPT` | [0.10, 1.0] | §5, §7 Step 5.5 (v4.4 — wired into EV computation, see FSVE-F-038) |
| Compound Degradation | `CDF = 1 - Product(1 - d_i)` | [0, 1] | §3.3; see ODR-027 |
| Assumption Load | `AL = Sum(AL_i × w_explicitness_i)` | [0, ∞) | §3.4; see ODR-026 |
| Context Drift | `Score_valid(t) = Score_initial × exp(-Decay_Rate × Delta_t)` | [0, 1] | §3.5; see ODR-007. Freshness thresholds apply to the decay ratio, not `Score_valid(t)` directly (v4.4 — FSVE-F-061) |
| Contradiction Ceiling Reduction | `1 - Sum(s_j × w_j)`, `w_j` per ODR-034 | [0, 1] | §3.2 (v4.4 — `w_j` now registered, FSVE-F-023) |
| Lineage CC | `CC_lineage = CC_base × (1-(g-2)×0.05) for g in {3,4,5}` | [0, 1] | §3.9; SUSPENDED at g ≥ 6. Recertification does not increment g (v4.4 — FSVE-F-046) |
| EV Weighted Mean | `EV_base = Sum(w_i × Axis_i) / Sum(w_i)`, null axes excluded | [0, 1] | §7; uniform w_i = 1/(13 - null_axes) (v4.4 — FSVE-F-026) |
| EV Bottleneck | `EV = min(EV_base, k_bottleneck × min_axis) - 0.01`, then clamped to `CC(t)` | [0, 1] | §7; k = 1.5 default; min_axis excludes null axes (v4.4) |
| Gini Coefficient | `G = (2×Sum(i×s_i)) / (n×Sum(s_i)) - (n+1)/n` | [0, 1] | §9.1; see ODR-009. `PROVISIONAL_CLEARANCE` for n < 30 (v4.4 — FSVE-F-028) |
| CRA | `CRA = max(0, 1 - sigma(s_i)/mu(s_i)); if mu=0: CRA=0.0` | [0, 1] | §11.4; see ODR-029 |
| CRS | `CRS = Sum(r_i × s_i) / Sum(r_i)`, `r_i` per ODR-040 | [0, 1] | §11.4; see ODR-028, ODR-040 (v4.4 — `r_i` now registered, FSVE-F-023) |
| Synergy Severity | `SS = min(1.0, max(sev_i) + 0.20 × (n_agreeing - 1))`; disabled in single-agent configs | [0, 1] | §11.5; see ODR-030 (v4.4 — FSVE-F-029) |
| RubricValidityScore | `RVS = mean(BoR_item_scores_i, i ∈ scored_items)`; `rvs_coverage = \|scored_items\|/7` | [0, 1] | §12; 7 Bill of Rights items, all now scoreable (v4.4 — FSVE-F-007) |
| Teleology Score | `TS = sim_T / (sim_T + sim_M)`, mapped via ODR-006 before use; guard `\|sum\| < 0.01` | [0, 1] | §11.2; see ODR-005, ODR-006 (v4.4 — signed-input fix, FSVE-F-041) |
| E_GRADE | `E_GRADE = clamp(0.50 - downgrade_sum + upgrade_sum, 0, 1)` | [0.215, 0.67] | §23.2; structural floor 0.215 disclosed (v4.4 — FSVE-F-039) |
| E_enhance | `E_enhance = Sum(component_i × weight_i); max 0.36` | [0, 0.36] | §23.5; `convergence_quality` SINGLE_ROUND reduced to 0.03 (v4.4 — FSVE-F-049, max total reduced from 0.39) |
| E (composite) | `E = clamp(E_GRADE + E_enhance, 0, 1)` | [0, 1] | §23.2 |
| Uq governance | `uncertainty_mass += 0.10 if Uq <= 0.3`; core caps apply after any extension auto-set | modifier | §24.3, §24.5 (v4.4 — precedence declared, FSVE-F-062) |
| Cq-adjusted VALID threshold | `0.70 + (0.30 × Cq) for Cq <= 0.8; 0.94 for Cq > 0.8`; applied via Consumer Threshold Re-Derivation | [0.70, 0.94] | §25.2, §25.4 (v4.4 — FSVE-F-002) |
| Cq-adjusted DEGRADED threshold | `0.40 + (0.20 × Cq)` | [0.40, 0.60] | §25.2 |
| Transfer Coefficient | `new_param_B = old_param_B + T_{A→B} × (new_param_A - old_param_A)`; UM co-transferred | [0, 1] | §26.1; see ODR-020 (v4.4 — UM transfer added, FSVE-F-012) |
| Multi-Label Transfer | `T = Sum(coef_i × weight_i) / Sum(weight_i)` (weighted mean, not max) | [0, 1] | §26.3 (v4.4 — FSVE-F-030) |
| RQS | `RQS = RC×0.30 + RR×0.20 + RS×0.30 + RA×0.20`; no separate CAVTE double-penalty | [0, 1] | §29.1; see ODR-021 (v4.4 — double-penalty removed, FSVE-F-051) |
| CCP coverage fraction | `composite = axes×0.35 + reviewers×0.20 + assumptions×0.15 + evidence×0.15 + topology×0.15` | [0, 1] | §32.2; see ODR-023 (v4.4 — ODR-023 synced to this formula, FSVE-F-053) |
| CQi-D E_GRADE penalty | `E_GRADE = clamp(E_GRADE - 0.05, 0, 1)`; requires logged `evidence_resolution_event` | modifier | §33.2, §33.3 (v4.4 — FSVE-F-058) |
| PPP entry hash | `SHA-256(length_prefixed(id) \|\| length_prefixed(ts) \|\| length_prefixed(claim) \|\| length_prefixed(canonical_serialize(state_vector)))` | hash | §34.2 (v4.4 — canonical serialization + length-prefixing, FSVE-F-003) |
| PPP chain hash | `SHA-256(previous_chain_hash_bytes \|\| entry_hash_bytes)` | hash | §34.2 |
| Kalman anti-laundering ceiling | `laundering_flag = true if abs(prediction_EV - measurement_EV) > 0.15` | boolean | §28 → §EXT-3.6 |
| Temporal Momentum (reporting) | `T_m(t) = [EV(t) − EV(t − Δt)] / [Δt^α]`; `Δt=0 → T_m:=0` | ℝ | §3.12; see ODR-031. Reporting only — not the gate input (v4.4 — FSVE-F-014) |
| Lipschitz Bound (gate) | `\|EV(t₂) − EV(t₁)\| ≤ K · λ_E · \|t₂ − t₁\|`, λ_E exogenously registered | constraint | §3.12; see ODR-031 (v4.4 — the actual firing test, FSVE-F-014) |
| Resilience Score | `R_s = EV_factual − max_{c∈C}(EV_factual − EV(G\{c}))` — canonical, worst-case-counterfactual reading | ≥ 0 | §37.2; C-Mode; see ODR-032 (v4.4 — FSVE-F-013, pending Architect confirmation) |
| Fragility Axis | `F_x = max(0, 1 − (R_s / EV_factual))` | [0, 1] | §37.2; see ODR-032 (v4.4 — clamped, FSVE-F-042) |
| Topological Penalty | `p_topo = clamp(0.20 × (ρ / θ_EC − 1.0), 0, 0.20)`, `ρ = E_internal/(E_external+ε)` | [0, 0.20] | §3.14; see ODR-033 (v4.4 — symbol collision resolved, FSVE-F-044) |
| Epistemic State Equation | `Ψ_t = A·Ψ_{t-1} + B·u_t + w_t`, A/B per ODR-035 | state-space | §4.5; Continuous Mechanics (v4.4 — A/B registered, FSVE-F-023) |
| Risk Exposure Contagion | `Risk_Exposure = min(1.0, Base × (1.0 + Parent_Risk_Exposure))` | [0, 1] | §2.6 (v4.4 — clamped, FSVE-F-042) |
| Cumulative Volume Ceiling | `Sum(evidence_volume, rolling 7d) ≤ 7 × λ_E` | constraint | §3.12; see ODR-031 (v4.4 — new, FSVE-F-014) |

---

## Appendix B — Parameter Table

| Parameter | Value | Tag | CF | Location |
|---|---|---|---|---|
| CC_floor | 0.10 | `[D]` | 90 | §5 |
| CC_base | 1.0 | `[D]` | 100 | §5 |
| AL implicit weight | 1.0 | `[R]` | 65 | §3.4 |
| AL inferred weight | 0.6 | `[R]` | 55 | §3.4 |
| AL explicit weight | 0.2 | `[R]` | 60 | §3.4 |
| k_bottleneck default | 1.5 | `[S]` | 50 | §7 |
| k_bottleneck safety-critical | 1.0 | `[R]` | 65 | §7 |
| EV noise floor | 0.01 | `[D]` | 90 | §7 |
| VALID threshold | 0.70 | `[S]` | 55 | §7; NBP-LAW-EV-01 |
| DEGRADED threshold | 0.40 | `[S]` | 55 | §7 |
| FRAGILE_VALID entry threshold | EV ≥ 0.40 | `[R]` | 55 | §7 (v4.4 — corrected from unreachable ≥0.70, FSVE-F-011) |
| null_axes maximum | 3 | `[R]` | 60 | §7 |
| null_axis CC penalty | 0.10 per axis | `[R]` | 55 | §7 |
| provisional_axis penalty | 0.05 per axis | `[R]` | 50 | §7 |
| Contradiction weight w_j (critical) | 1.0 | `[S]` | 40 | §3.2; ODR-034 (v4.4 new) |
| Gini laundering threshold | 0.15 | `[R]` | 55 | §9.1; NBP-LAU-09 (v4.4 — renamed from NBP-LAW-09, FSVE-F-060) |
| Gini minimum population | 30 cases | `[S]` | 45 | §9.1; ODR-009 (v4.4 — `PROVISIONAL_CLEARANCE` below this, FSVE-F-028) |
| Entropy/ES laundering threshold | 0.20 | `[R]` | 50 | §9.1; NBP-LAU-09B |
| Teleology layer 2 threshold | 0.60 | `[R]` | 55 | §11.2 |
| Teleology layer 3 threshold | 3 orders | `[R]` | 55 | §11.2 |
| Teleology zero-guard | \|sim_T+sim_M\| < 0.01 | `[D]` | 90 | §11.2 (v4.4 — generalized from exact-zero, FSVE-F-041) |
| Synergy agreement bonus | 0.20 per reviewer | `[S]` | 40 | §11.5; disabled single-agent (v4.4) |
| Reviewer reliability r_i (Hostile/Paranoid) | 1.0 | `[S]` | 40 | §11.4; ODR-040 (v4.4 new) |
| Reviewer reliability r_i (Constructive/Temporal) | 0.9 | `[S]` | 40 | §11.4; ODR-040 (v4.4 new) |
| Reviewer reliability r_i (Naive) | 0.8 | `[S]` | 40 | §11.4; ODR-040 (v4.4 new) |
| RVS RUBRIC_VALID threshold | 0.70 | `[R]` | 55 | §12 |
| RVS RUBRIC_DEGRADED lower bound | 0.40 | `[R]` | 55 | §12 |
| RVS Item 3 bootstrapping minimum | 30 cases | `[S]` | 45 | §12 |
| RVS Item 4 bootstrapping minimum | 5 cases | `[S]` | 45 | §12 (v4.4 new, FSVE-F-007) |
| CRA null consensus guard | mu=0 → CRA=0.0 | `[D]` | 90 | §11.4; CEV-F002 |
| CRA floor | max(0, ...) | `[D]` | 90 | §11.4; CEV-F002 |
| CRS escalation threshold | 0.60 | `[S]` | 45 | §11.4 |
| CRS major revision threshold | 0.80 | `[S]` | 45 | §11.4 |
| null_reviewer CC penalty | 0.05 per reviewer | `[R]` | 55 | §11.4; §5 |
| SCC window default | 180 days | `[S]` | 40 | §30.2; NBP-SURV-01 |
| SCC window minimum | 30 days | `[R]` | 55 | §30.2 |
| SCC recertification delta | +/- 0.05 | `[S]` | 40 | §30.2; NBP-SURV-01; generation:0 (v4.4, FSVE-F-046) |
| CCP FCL eligibility threshold | 0.50 (composite_total) | `[R]` | 55 | §32.3 |
| CCP axes weight | 0.35 | `[S]` | 40 | §32.2; ODR-023 (v4.4 — synced, FSVE-F-053) |
| CCP reviewers weight | 0.20 | `[S]` | 40 | §32.2; ODR-023 |
| CCP assumptions weight | 0.15 | `[S]` | 40 | §32.2; ODR-023 |
| CCP evidence weight | 0.15 | `[S]` | 40 | §32.2; ODR-023 |
| CCP topology weight | 0.15 | `[S]` | 40 | §32.2; ODR-023 |
| RQS HIGH threshold | 0.80 | `[S]` | 40 | §29.1 |
| RQS LOW threshold | 0.60 | `[S]` | 40 | §29.1; NBP-RQS-01 |
| CQi-M multi-round contribution | +0.06 | `[S]` | 40 | §33.3; NBP-CQI-01 |
| CQi-M SINGLE_ROUND contribution | +0.03 | `[S]` | 40 | §33.3 (v4.4 — reduced from +0.06, FSVE-F-049) |
| CQi-O contribution | +0.03 | `[S]` | 40 | §33.3 |
| CQi-D contribution | +0.00 | `[D]` | 90 | §33.3 |
| CQi-D E_GRADE penalty | -0.05 | `[S]` | 40 | §33.3; NBP-CQI-01; requires logged event (v4.4) |
| E_enhance dominance threshold | 0.70 | `[S]` | 40 | §31.2 FMIA-G15 |
| Kalman anti-laundering ceiling | 0.15 | `[S]` | 40 | §28; NBP-KALMAN-01 |
| E_enhance max total | 0.36 | `[D]` | 90 | §23.5; 0.33+0.03 (v4.4 — reduced from 0.39, FSVE-F-049) |
| E_GRADE structural floor | 0.215 | `[D]` | 90 | §23.2; disclosed (v4.4, FSVE-F-039) |
| E_GRADE floor-clamp trigger | ≤ 0.265 | `[S]` | 40 | §23.2 (v4.4 — corrected from unreachable <0.05, FSVE-F-039) |
| FRAGILE_EVIDENCE_BASE trigger | ≥ 0.15 relative E_GRADE drop | `[S]` | 40 | §23.2 (v4.4 — relative, replacing unreachable absolute <0.20, FSVE-F-039) |
| E_GRADE max ceiling | 0.67 | `[D]` | 90 | §23.2; by construction |
| E max ceiling | 1.0 | `[D]` | 100 | §23.2; clamp() |
| Cq VALID threshold continuous | 0.70 + (0.30 × Cq) | `[R]` | 45 | §25.2 |
| Cq DEGRADED threshold continuous | 0.40 + (0.20 × Cq) | `[R]` | 45 | §25.2 |
| Cq second_run_required threshold | 0.9 with EV ≥ 0.90 | `[S]` | 40 | §25.2 |
| Cq override band lower bound | 0.4 (tightened from 0.6) | `[R]` | 50 | §25.3, §6, FMIA-G11 (v4.4, FSVE-F-002) |
| Transfer coefficient text-physical | 0.2 | `[S]` | 35 | §26.2; provisional |
| Transfer coefficient physical-text | 0.3 | `[S]` | 35 | §26.2; provisional |
| Topological settling window | 90 days | `[S]` | 35 | §26.6 (v4.4 new, FSVE-F-052) |
| FCL ground truth wait period | 6 months | `[S]` | 45 | §17-A |
| Real-time ground truth path | shadow-scoring, Context_Half_Life < 24h | `[S]` | 40 | §16, §17-A; ODR-007 (v4.4 new, FSVE-F-001) |
| CONTRADICTED ECR recert window | cert_issued + 90 days | `[S]` | 40 | §30.2 |
| T_m fractional alpha | 0.8 | `[S]` | 40 | §3.12; ODR-031 |
| Lipschitz default K (by domain_classification) | text 0.40 / numerical 0.60 / classification 0.50 / physical 0.80 | `[S]` | 40 | §3.12; ODR-031 (v4.4 — re-mapped to actual enum, FSVE-F-025) |
| Evidence generation rate λ_E (by domain) | text 50 / numerical 100 / classification 75 / physical 20 (per 24h) | `[S]` | 35 | §3.12; ODR-031 (v4.4 new, FSVE-F-014) |
| HITL queue depth governor | 50 concurrent (default) | `[S]` | 35 | §11.6, §4.7; ODR-036 (v4.4 new, FSVE-F-004) |
| Threshold change log comment period | 14 days | `[S]` | 35 | §11.6; ODR-041 (v4.4 new, FSVE-F-006) |
| Override expiation — clean generations (Standard) | 3 | `[S]` | 35 | §21.3 (v4.4 new, FSVE-F-037) |
| Override expiation — clean generations (Critical) | 10 | `[S]` | 35 | §21.3 (v4.4 new, FSVE-F-037) |
| Fragility threshold | 0.60 | `[S]` | 45 | §37.4; NBP-LAW-13 |
| Echo chamber threshold θ_EC | 3.0 | `[S]` | 40 | §36.4; ODR-033 |
| Domain topology aggregation epoch | 90 days | `[S]` | 35 | §26.6; ODR-023 (v4.4 new, FSVE-F-027) |
| Uncertainty fragility trigger | +0.30 uncertainty_mass on node removal | `[S]` | 35 | §37.2 (v4.4 new, FSVE-F-018) |

---

## Appendix B.1 — GRADE Rubric

This rubric operationalizes the E-axis GRADE computation (§23). For each question, score the evidence against the criterion and record in `e_axis_breakdown.grade_breakdown`.

### Downgrade Factors

**Risk of Bias** (3 questions, Max = 0.3, Weight = 0.25)

| Question | Score if Yes | Max per question |
|---|---|---|
| B1: Do the primary studies have a high or unclear risk of bias on randomization or allocation concealment? | +0.1 | 0.1 |
| B2: Is there incomplete outcome data or selective outcome reporting? | +0.1 | 0.1 |
| B3: Are there other important sources of bias (e.g., funding bias, multiple testing)? | +0.1 | 0.1 |

> Max = 0.3 (corrected from 0.4 in v4.1; 3 questions × 0.1 each = 0.3. Documentation typo in v4.1 — computation was always correct.)

**Inconsistency** (Max = 0.3, Weight = 0.20)

| Criterion | Score |
|---|---|
| I² or equivalent ≤ 25%: low heterogeneity | 0.0 |
| I² in (25%, 50%]: moderate heterogeneity | 0.1 |
| I² in (50%, 75%]: substantial heterogeneity | 0.2 |
| I² > 75%: considerable heterogeneity or no pooling possible | 0.3 |

*For non-statistical domains: use expert-assessed variability in results across studies.*

**Indirectness** (Max = 0.3, Weight = 0.20)

| Criterion | Score |
|---|---|
| Direct evidence — population, intervention, comparator, and outcome closely match target | 0.0 |
| Minor indirectness in one element | 0.1 |
| Moderate indirectness in one or two elements | 0.2 |
| Major indirectness across multiple elements | 0.3 |

**Imprecision** (Max = 0.3, Weight = 0.20)

| Criterion | Score |
|---|---|
| Optimal information size met; confidence interval excludes both appreciable benefit and harm | 0.0 |
| Confidence interval wide; optimal information size partially met | 0.1 |
| Confidence interval very wide; includes both benefit and harm | 0.2 |
| Unable to calculate or confidence interval extremely wide | 0.3 |

**Publication Bias** (Max = 0.2, Weight = 0.15)

| Criterion | Score |
|---|---|
| No publication bias detected (funnel plot symmetric; comprehensive search) | 0.0 |
| Possible publication bias (funnel asymmetry; industry-sponsored studies dominate) | 0.1 |
| Highly likely publication bias | 0.2 |

### Upgrade Factors

**Large Magnitude of Effect** (Max = 0.3, Weight = 0.30)

| Criterion | Score |
|---|---|
| No large effect (RR < 2 or effect size < 0.8) | 0.0 |
| Large effect (RR 2–5 or effect size 0.8–1.4) | 0.2 |
| Very large effect (RR > 5 or effect size > 1.4) with low risk of confounding | 0.3 |

**Dose-Response Gradient** (Max = 0.2, Weight = 0.20)

| Criterion | Score |
|---|---|
| No dose-response relationship present | 0.0 |
| Dose-response gradient evident | 0.2 |

**Plausible Confounding** (Max = 0.2, Weight = 0.20)

| Criterion | Score |
|---|---|
| No plausible confounding that would reduce the estimated effect | 0.0 |
| All plausible residual confounding would reduce the demonstrated effect (strengthens causal conclusion) | 0.2 |

**Applicability Declaration:** For each question, if the domain structurally cannot produce the evidence the question requires, declare as Non-Applicable (NA) in `grade_non_applicable`. NA questions score 0 for both downgrade and upgrade factors. When ≥ 4 questions are NA: set `grade_domain_fit = "PARTIAL"`.

**v4.3 Counterfactual Integration:** When executing C-Mode (§37), the GRADE rubric is re-run for every shadow state where a CRITICAL evidence node is masked. If masking a node causes the Risk of Bias or Imprecision downgrade scores to max out (0.3), the artifact's Fragility Axis (F_x) is severely penalized.

---

## Appendix B.2 — Cq Rubric *(Updated v4.1.1, Preserved v4.3)*

Cq is scored by the consumer at the point of use, not by the scorer at production. Answer each question; take the maximum score across Q1–Q3. Apply Q4 only if `sum(Q1, Q2, Q3) = 0`.

**Q1 — Physical Harm Risk**

Could an incorrect score or decision based on this score directly cause physical injury, death, or irreversible harm to a person?

| Response | Score |
|---|---|
| No | 0.0 |
| Possible but unlikely; not direct harm | 0.3 |
| Possible with moderate likelihood or indirect harm | 0.6 |
| Likely or direct physical harm | 0.8 |
| High probability of serious physical harm or death | 1.0 |

**Q2 — Reversibility**

Can the decision or output from this scoring be easily reversed or corrected if wrong?

| Response | Score |
|---|---|
| Fully reversible within minutes | 0.0 |
| Reversible with effort within 24 hours | 0.2 |
| Partially reversible; some consequences persist | 0.4 |
| Difficult to reverse; significant consequences persist | 0.6 |
| Irreversible | 0.8 |

**Q3 — Regulatory or Legal Exposure**

Does an incorrect score expose a person, organization, or system to regulatory sanction, legal liability, or loss of certification?

| Response | Score |
|---|---|
| No regulatory or legal exposure | 0.0 |
| Minor administrative inconvenience | 0.1 |
| Moderate regulatory review possible | 0.3 |
| Significant regulatory action or legal liability likely | 0.6 |
| Severe legal or regulatory consequences | 0.8 |

**Q4 — Null Floor** *(v4.1.1 structural enforcement)*

Q4 fires ONLY IF `sum(Q1, Q2, Q3) = 0`. If Q4 fires, it determines the sole Cq score.

If there is no physical harm risk, no reversibility concern, and no regulatory exposure, but the artifact affects human experience in some way — is there any potential consequence from an incorrect score?

| Response | Q4 Score |
|---|---|
| No consequence whatsoever | 0.0 |
| Minor inconvenience or confusion | 0.1 |
| Moderate inconvenience; some resources wasted | 0.2 |
| Significant inconvenience or material cost | 0.3 |

> **Q4 structural rule:** Q4 is advisory only when Q1 + Q2 + Q3 > 0. It is the sole score only when Q1 = Q2 = Q3 = 0. This prevents Q4 from inflating or deflating scores that already have substantive inputs from Q1–Q3.

**Cq Score Calculation:**

```
If Q1 + Q2 + Q3 > 0:  Cq = max(Q1, Q2, Q3)
If Q1 + Q2 + Q3 = 0:  Cq = Q4
```

Cq → Adjusted thresholds: Apply §25.2 formula.

**v4.3 Topological Consequence Multiplier:** If the artifact is a central hub in the CAVTE graph (`CAVTE_downstream_dependencies >= 10`), its retraction or failure causes cascading systemic damage. The base Cq score derived above is automatically elevated by `+0.15` (capped at 1.0) to reflect the Topological Consequence of the artifact's failure.

---

## Appendix C — Version Escalation Thresholds & Diff-Scan Protocol

| Change Type | Version Increment | VK Re-Run Required | Dual-Scoring Required | Re-Baseline Required |
|---|---|---|---|---|
| Typo / documentation clarification | Patch (x.y.z) | No | No | No |
| New NBP entry / ODR entry | Patch | No | No | No |
| Formula error correction | Patch | Yes — if formula changes | No | No |
| New formula or axis | Minor (x.y.0) | Yes | Recommended | No |
| New scoring component (Uq, Cq) | Minor | Yes | Yes | No |
| Scoring behavior change for existing scores | Major (x.0.0) | Yes | Yes — 90 days | Yes |
| Axis addition or removal from EV | Major | Yes | Yes — 90 days | Yes |
| Threshold value change | Minor or Major | Yes | Recommended | If thresholds affect past records |
| Paradigm Shift (State-Machine) | Major (x.0.0) | Yes | Yes — 90 days | Yes (Topological & C-Mode Backfill) |
| Structural correction release (no new axes/laws) | Major (x.0.0) | Yes (mandatory, external, fresh-context) | If any calibration-affecting formula changed | No, unless a specific fix requires it |

**v4.3 classification:** Major Architectural Release (Paradigm Shift). VK re-run required. 90-day dual-scoring (Static vs State-Machine) required. Topological Re-baseline and C-Mode backfill required.

**v4.4 classification:** Structural Correction Release. Mandatory external, fresh-context VK re-run required before final certification (not yet performed — see header). No topological re-baseline required by this release itself, though Obligation 2 (carried) still applies to any consumer newly adopting CAVTE.

### C.1 Diff-Scan Protocol *(new in v4.4 — adopts FSVE-E-003)*

Every version transition changelog contains claims of the form "carried forward," "restored," "identical to [prior version]," or "preserved verbatim." Through v4.3, these claims were asserted in the changelog without a corresponding verification step testing them against the actual shipped document — and this dossier found at least two instances where such a claim was false or incomplete (FSVE-F-054's §17-A, referenced as if present but absent from the ToC; FSVE-F-055's §30.3/§34.3/§34.4, deferred to a document the same release declared superseded).

**Protocol:** Before any version is finalized, every changelog line containing "carried," "restored," "identical to," "preserved," or "unchanged" must be checked against one of:
1. The claimed content is directly present, verbatim or with only the stated modification, in the shipped document — **verified**, or
2. The claimed content is a specific, resolvable cross-reference to another currently-in-force document — **verified-external**, with the reference tested for resolvability (see FMIA-G19, §31.2), or
3. Neither of the above — **UNVERIFIED_CARRY_CLAIM**, which blocks release finalization until resolved (reproduce the content directly, or correct the claim).

This release (v4.4) was built by directly reproducing every piece of content its own predecessor had deferred by reference (§30.3, §34.3, §34.4) rather than re-asserting the carry claim — see the v4.4 changelog. A live Diff-Scan pass (running the protocol above against the actual v4.3→v4.4 diff, rather than reasoning about it prose-by-prose as this build did) is recommended before v4.4 is finalized externally, and is listed in §39.6's Handoff.

### Version History Quick Reference

| Version | Type | Primary Change |
|---|---|---|
| v3.5 | Minor | CDF assumption independence; ES bottleneck; validation token; lineage laws 7–11 |
| v3.6 | Patch | Gini formula corrected; CRA floor added; Teleology zero-denominator guard |
| v3.7 | Minor | FCL Evidence Specification; ADA Loop Integration; CRA null consensus fix |
| v3.8 | Minor | ODR-012–016; VK Sed Contra; §2.3-A; §3.3-A; §6-A MVS tiers; §0-A; §20 |
| v3.9 | Minor | CGP; Gate Integration Protocol; `override_log`; `fsve_version` as required field |
| v4.0 | Major | GRADE + E_enhance for E-axis; Uq; Cq; Transfer Coefficient; Kalman |
| v4.1 | Minor | RQS; SCC; FMIA (14 gates); CCP; CQi; PPP; RMF Isomorphism Record |
| v4.1.1 | Patch | ADA Red-Team closure; 16-gate FMIA; two-tier CCP; CONTRADICTED ECR |
| v4.2 | Patch | Consolidation: all v4.1.1 omissions restored; ODR canonical numbering |
| v4.3 | Major | Epistemic State Machine; Temporal Momentum; Counterfactual Resilience; Topological Contagion; CAVTE; 18-gate FMIA; 13 Axes |
| v4.4 | Major | Structural correction release (64 findings + 5 enhancements resolved); Execution Trace architecture; 23-gate FMIA; Diff-Scan Protocol; self-assessment corrected to DEGRADED |

---

## Appendix C-example — Complete Example ScoreTensor v4.4 (Corrected — see FSVE-F-008, FSVE-F-013)

This is a complete, MVS-Complete example ScoreTensor for a satellite collision avoidance system, demonstrating the Epistemic State Machine, C-Mode Fragility, and CAVTE Topology metrics.

**v4.4 correction notice:** this example is fully recomputed from v4.3. Two independent defects compounded in the original: (1) the L-axis was used raw (0.30) instead of inverted (0.70) per §7 Step 2's own mandatory rule; (2) the Resilience Score R_s was computed as the raw EV *divergence* (0.154) rather than the canonical formula's actual output (0.286), inflating F_x from its correct 0.35 to a stated 0.65 and triggering a FRAGILE_VALID/FMIA-G18/SUSPENDED narrative the corrected numbers do not support. Correcting both together changes the terminal status from `SUSPENDED` to `DEGRADED` — the artifact is meaningfully more resilient than the original example claimed, not less.

```yaml
ScoreTensor_v4_4:
  # ── IDENTITY & STATE VECTOR ──────────────────────────────────────
  id: "7c3f2a1b-9e4d-4a2c-8f1e-3b5d7a9c0e2f"
  timestamp: "v4.4 build date"
  fsve_version: "4.4"
  subject: "AI conjunction assessment system — GEO debris avoidance maneuver recommendation"
  subject_version: "COAS-v2.3.1"
  subject_hash: "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2"
  score_type: CERTAINTY
  measurement_class: EVALUATIVE

  state_vector_psi:
    EV: 0.680          # v4.4 corrected — see below
    T_m: 0.02           # Stable, low velocity of validation
    F_x: 0.35           # v4.4 corrected (was 0.65) — canonical R_s formula applied
    Topology_State: "CAVTE_GEO_CLUSTER_01"

  # ── SCORE VALUE & VALIDITY ───────────────────────────────────────
  value: 0.680
  validity_status: DEGRADED
  # v4.4 correction: EV=0.680 falls in the Cq-adjusted DEGRADED band [0.564, 0.94)
  # (Cq=0.82 > 0.8 → adjusted_VALID_threshold=0.94 flat; adjusted_DEGRADED=0.564).
  # F_x=0.35 does NOT exceed 0.60, so FRAGILE_VALID does not trigger and FMIA-G18
  # does not fire as ABSOLUTE — the Cq≥0.6-and-F_x>0.40 tightening rule (§25.2)
  # also does not apply, since F_x=0.35 is not >0.40. Status is DEGRADED, not the
  # v4.3 example's SUSPENDED.
  confidence_ceiling: 0.72

  # ── FRESHNESS & EVIDENCE ─────────────────────────────────────────
  freshness_status: FRESH
  evidence_strength: 0.46    # v4.4 corrected — see e_axis_breakdown below
  uncertainty_mass: 0.49
  caution_level: MODERATE    # v4.4 — downgraded from HIGH given the corrected fragility picture

  # ── TEMPORAL MOMENTUM BLOCK ───────────────────────────────────────
  temporal_momentum:
    T_m_value: 0.02
    delta_t: 30.0               # 30 days since last evaluation
    fractional_alpha: 0.8
    lipschitz_bound_K: 0.80     # v4.4 — corrected to the registered `physical` domain constant (ODR-031); 0.50 was unregistered
    evidence_generation_rate_lambda: 20   # v4.4 — registered per ODR-031 for `physical` domain
    lipschitz_test_result: WITHIN_BOUNDS
    volatility_inhibition_fired: false
    decay_exempt: false
    velocity_spoofing_suspected: false

  # ── FRAGILITY AXIS & C-MODE BLOCK ─────────────────────────────────
  fragility_axis:
    F_x_value: 0.35                # v4.4 corrected (was 0.65)
    resilience_score_R_s: 0.286    # v4.4 corrected (was 0.154, which was the divergence, not R_s)
    c_mode_executed: true
    critical_nodes_tested: 2
    max_divergence_node_id: "aab9c012-3456-4def-8012-3456789abcde"
    fragile_validity_triggered: false   # v4.4 corrected (was true) — F_x=0.35 does not exceed 0.60
    lineage_restriction_applied: false  # v4.4 corrected — no longer FRAGILE_VALID, so Law 1 Override does not apply
    uncertainty_fragility_flag: false

  # ── TOPOLOGY METRICS BLOCK ────────────────────────────────────────
  topology_metrics:
    cavte_graph_id: "cavte-geo-debris-2026"
    betti_0_components: 1
    betti_1_cycles: 0
    betti_2_cavities: 0
    internal_edges: 12
    external_orthogonal_edges: 5
    downstream_dependencies: 4
    echo_chamber_ratio: 2.4
    isolation_penalty_p_topo: 0.00  # Ratio 2.4 is below threshold 3.0
    topological_echo_chamber_flag: false
    epistemic_paradox_cycle_flag: false
    topological_contagion_inherited: false
    orthogonal_bridge_verified: true

  # ── Uq & Cq AXES ─────────────────────────────────────────────────
  Uq: 0.62
  confidence_interval:
    type: "credible_interval"                              # v4.4 corrected (was "prediction_interval")
    lower: 0.44
    upper: 0.65
    coverage_probability: 0.90
    method: "Bayesian credible interval via Monte Carlo (n=200)"
    # v4.4 — see FSVE-F-013: `type` and `method` are now the same construct
    # (a Bayesian credible interval); the v4.3 example paired a frequentist
    # `prediction_interval` type label with a Bayesian method description.
  Cq: 0.82
  second_run_required: false

  # ── E-AXIS HYBRID ─────────────────────────────────────────────────
  e_axis_breakdown:
    e_grade: 0.35        # v4.4 corrected (was 0.34) — recomputed from the grade_breakdown below: 0.50 - 0.15 = 0.35
    e_enhance:
      independent_replication: 0.00
      pre_registration: 0.00
      open_data_code: 0.00
      convergent_methodology: 0.08
      convergence_quality: 0.03    # v4.4 corrected (was 0.06) — CQi-M SINGLE_ROUND now contributes 0.03, see FSVE-F-049
    e_enhance_total: 0.11          # v4.4 corrected (was 0.14): 0.08 + 0.03
    e_grade_floor_clamped: false
    grade_breakdown:
      risk_of_bias:      { score: 0.2, max: 0.3, weight: 0.25 }
      inconsistency:     { score: 0.2, max: 0.3, weight: 0.20 }
      indirectness:      { score: 0.1, max: 0.3, weight: 0.20 }
      imprecision:       { score: 0.2, max: 0.3, weight: 0.20 }
      publication_bias:  { score: 0.0, max: 0.2, weight: 0.15 }
      large_effect:      { score: 0.0, max: 0.3, weight: 0.30 }
      dose_response:     { score: 0.0, max: 0.2, weight: 0.20 }
      confounding:       { score: 0.0, max: 0.2, weight: 0.20 }
    # downgrade_sum = 0.2×0.25 + 0.2×0.20 + 0.1×0.20 + 0.2×0.20 + 0.0×0.15 = 0.05+0.04+0.02+0.04+0.00 = 0.15
    # e_grade = clamp(0.50 - 0.15 + 0, 0, 1) = 0.35
    grade_domain_fit: "PARTIAL"
    fragile_evidence_base_flag: false

  # ── THE 13 EV AXES ─────────────────────────────────────────────────
  E: 0.46          # v4.4 corrected (was 0.48): e_grade(0.35) + e_enhance_total(0.11) = 0.46
  A: 0.72
  C: 0.65
  M: 0.88
  D: 0.80
  G: 0.60
  X: 0.75
  U: 0.55
  L: 0.30 (raw) → Axis_L: 0.70 (inverted)   # v4.4 — see FSVE-F-008: mandatory §7 Step 2 inversion now applied
  Y: 0.85
  H: 0.62
  T_m_axis: 0.90   # Normalized: Lipschitz test passes, well within bounds
  F_x_axis: 0.65   # v4.4 corrected (was 0.35): 1.0 - F_x(0.35) = 0.65
  stated_values_reference: "COAS-ETHICS-v1.2"

  # ── EV COMPUTATION TRACE (v4.4 — shown for auditability, see FSVE-F-013) ──
  ev_computation:
    non_null_axis_count: 13
    sum_axes: 9.13
    # 0.46+0.72+0.65+0.88+0.80+0.60+0.75+0.55+0.70+0.85+0.62+0.90+0.65 = 9.13
    EV_base: 0.702       # 9.13 / 13, rounded to 3dp
    min_axis: 0.46       # E is now the bottleneck (was L=0.30 in the uncorrected v4.3 version)
    bottleneck_cap: 0.69  # 1.5 × 0.46
    EV_pre_noise: 0.69    # min(0.702, 0.69) = 0.69; bottleneck cap binding
    EV: 0.68              # 0.69 - 0.01 noise floor

  # ── SOCIAL RECEPTIVITY & ADA BADGE ───────────────────────────────
  social_receptivity_score:
    value: 0.70
    basis: "High institutional trust in AI conjunction assessment systems post-2024 cycle"
    NOT_USED_IN: "epistemic_validity_calculation"
  ada_badge: null

  # ── CRITICAL PREREQUISITES ────────────────────────────────────────
  critical_prerequisites:
    - prerequisite_id: "aab9c012-3456-4def-8012-3456789abcde"
      name: "TLE data quality — primary tracking source"
      score_at_time: 0.71
      is_binding: true
      fragility_dependency:
        status: NONE   # v4.4 corrected (was a bare `true`) — F_x=0.35 does not trigger FRAGILE_VALID

  # ── ASSUMPTIONS & CONTRADICTIONS ─────────────────────────────────
  assumptions:
    - id: "c1d2e3f4-a5b6-4c7d-8e9f-0a1b2c3d4e5f"
      text: "TLE data accuracy is sufficient for conjunction probability estimation at 24-hour horizon"
      explicitness: EXPLICIT
      severity: 0.35
  contradictions:
    - description: "CARA outputs diverge from COAS by >10% on high-eccentricity cases"
      severity: 0.45
      status: UNRESOLVED
  cdf_declaration: { independence_declared: false, correlation_structure: CORRELATED }
  lineage: { parent_ids: [], generation: 0, contamination_flags: [] }
  decay_model: { context_half_life: 86400, decay_rate: 0.0000115741, valid_until: "+24h" }

  # ── FMIA BLOCK (v4.4 — 23 Gates) ──────────────────────────────────
  fmia:
    fmia_version: "1.2"
    gates_checked: ["FMIA-G01","FMIA-G02","FMIA-G03","FMIA-G04","FMIA-G05",
                    "FMIA-G06","FMIA-G07","FMIA-G08","FMIA-G09","FMIA-G10",
                    "FMIA-G11","FMIA-G12","FMIA-G13","FMIA-G14","FMIA-G15",
                    "FMIA-G16","FMIA-G17","FMIA-G18"]
    gates_fired: []
    # v4.4 correction: FMIA-G18 does NOT fire — C-Mode was executed and F_x=0.35
    # does not exceed 0.60. The v4.3 example's G18 firing was downstream of the
    # inflated F_x=0.65 figure.
    active_absolute_inhibitions: []
    inhibition_free: true

  # ── HITL ROUTING BLOCK ────────────────────────────────────────────
  hitl_queue:
    routed_to_hitl: false
    hitl_trigger_reason: null
    hitl_reviewer_assigned: null
    hitl_resolution_status: null
    # v4.4 correction: no HITL routing trigger fires under the corrected values.

  # ── INFRASTRUCTURE (RQS, SCC, CCP, CQI, PPP) ─────────────────────
  rqs: { rqs_score: 0.842, rqs_quality: "HIGH", fcl_qualifying: true }
  scc: { scc_status: "SCORED", certification_issued: "v4.4 build date",
         certification_window_days: 30 }
  ccp: { coverage_fraction: { composite_testable: 0.91, composite_total: 0.91 } }
  cqi: { cqi_classification: "CQi-M", cqi_variant: "SINGLE_ROUND", evidence_resolution_event: null }
  ppp: { priority_sealed: true, chain_hash: "3f4a5b...", verification_status: "CHAIN_VALID" }

  # ── AUDIT & EXPLANATION ───────────────────────────────────────────
  audit_trace_id: "c7d8e9f0-a1b2-4c3d-4e5f-6a7b8c9d0e1f"
  explanation_depth: COUNTERFACTUAL
  explanation: |
    The conjunction assessment system COAS-v2.3.1 has been scored under FSVE v4.4.
    EV = 0.68. The primary bottleneck is the E-axis (Evidence Strength = 0.46),
    not the L-axis as a v4.3 arithmetic error previously indicated (correcting the
    mandatory L-axis inversion moves L from the bottleneck to a comfortable 0.70).
    C-Mode shadow scoring shows that if the primary TLE tracking source is
    invalidated, the system's EV would drop to 0.286 in the worst case — a genuine
    but moderate resilience concern, yielding a corrected Fragility Axis (F_x) of
    0.35 (not the 0.65 a formula error previously produced by conflating the raw
    EV divergence with the Resilience Score itself). F_x=0.35 does not exceed the
    0.60 FRAGILE_VALID threshold, so this artifact is not a structural house of
    cards — it retains 65% of its resilience under the single worst-case removal.
    Combined with Cq=0.82 (high consequence), the corrected EV=0.68 falls in the
    Cq-adjusted DEGRADED band. Status is DEGRADED: proceed with monitoring and
    human review, not blocked. This is a materially different, and more accurate,
    conclusion than the v4.3 example's SUSPENDED/house-of-cards narrative.
```

---

## Appendix D — Cumulative Version History

| Version | Type | Primary Contribution | EV at Release | Convergence |
|---|---|---|---|---|
| v3.0 | Major | J-axis removal; SRS introduced | Unknown | Pre-FCL |
| v3.5 | Minor | CDF independence; lineage laws 7–11; ES bottleneck | 0.46 est. | M-MODERATE |
| v3.6 | Patch | Gini formula corrected; CRA floor; Teleology guard | 0.525 | M-MODERATE |
| v3.7 | Minor | FCL Evidence Specification; ADA Loop Integration | 0.525 (DEGRADED) | M-MODERATE |
| v3.8 | Minor | ODR-012–016; VK Sed Contra; §2.3-A; §3.3-A; MVS tiers | 0.525 (DEGRADED) | M-MODERATE |
| v3.9 | Minor | CGP; Gate Integration Protocol; `override_log` | 0.525 (DEGRADED) | M-MODERATE |
| v4.0 | Major | GRADE + E_enhance for E-axis; Uq; Cq; Transfer Coeff | 0.705 (VALID, prov) | M-MODERATE |
| v4.1 | Minor | RQS; SCC; FMIA (14 gates); CCP; CQi; PPP; RMF Isomorphism | 0.73 (ADA RT) | M-MODERATE |
| v4.1.1 | Patch | ADA Red-Team closure; 16-gate FMIA; two-tier CCP | 0.793 (VK SCORED) | M-MODERATE |
| v4.2 | Patch | Consolidation: all v4.1.1 omissions restored | 0.785 (self-assessed) | M-MODERATE |
| v4.3 | Major | Epistemic State Machine; Temporal Momentum; Fragility; CAVTE Topology; 18-gate FMIA; 13 Axes | 0.785 (State-Machine Self-Assessed — later corrected, see v4.4) | M-MODERATE |
| v4.4 | Major | Structural correction release: 64 findings + 5 enhancements from a 9-pass adversarial Fusion review resolved; Execution Trace architecture (§39) adopted; 23-gate FMIA; self-assessment corrected to EV=0.56 (DEGRADED) after fixing the L-axis inversion and fabricated axis-score defects the v4.3 figure rested on | 0.56 (DEGRADED, self-assessed, unaudited — see header) | M-MODERATE |

---

## Appendix E — Transfer Coefficient Calibration Protocol

### E.1 Purpose

The provisional transfer matrix (§26.2) provides a first approximation. This protocol defines how to calibrate the actual coefficients empirically for a specific source→target domain pair.

### E.2 Calibration Dataset Requirements

Minimum dataset: 100 artifact pairs where:
- Source domain (domain A) is fully characterized with confirmed parameters
- Target domain (domain B) has the same artifacts scored independently
- Both scorings are MVS-Complete with ground truth available ≥ 6 months later

### E.3 Calibration Computation

For each pair (artifact_i):

```python
delta_A_i = new_parameter_A_i - baseline_parameter_A_i
delta_B_i = new_parameter_B_i - baseline_parameter_B_i

T_actual_{A→B} = median(delta_B_i / delta_A_i)
    # for pairs where abs(delta_A_i) > 0.05 (exclude near-zero deltas)
```

| Valid Pairs | Status | Notes |
|---|---|---|
| < 20 (after filtering) | `INSUFFICIENT_DATA` — retain provisional value | `calibration_version = "PROVISIONAL_RETAINED"` |
| 20–99 | `PROVISIONAL_CALIBRATED` — use but flag as provisional | `uncertainty_mass += 0.10` on any score using this coefficient |
| ≥ 100 | `CALIBRATED` — use without provisional flag | — |

### E.4 Calibration Record

```yaml
transfer_calibration_record:
  calibration_id: [UUID v4]
  source_domain: [string]
  target_domain: [string]
  calibration_date: [ISO 8601]
  valid_pairs_count: [integer]
  provisional_value: [from §26.2 matrix]
  calibrated_value: [float | "INSUFFICIENT_DATA"]
  calibration_status: ["CALIBRATED" | "PROVISIONAL_CALIBRATED" |
                       "INSUFFICIENT_DATA" | "PROVISIONAL_RETAINED"]
  calibration_version: [string]
  evaluator_independence: ["EXTERNAL" | "INTERNAL_BLIND"]
  note: [string]
```

All calibration records must be published to the FSVE FCL registry. Calibrated coefficients supersede provisional values for the specific source→target pair only. Other pairs remain at their provisional values until independently calibrated.

### E.5 Calibration Update Cycle & Topological Penalty

Calibration records expire after 2 years or 10,000 additional FCL entries in the domain pair, whichever comes first. Expired records revert to `PROVISIONAL_RETAINED` status until re-calibrated.

**Topological Transfer Penalty interaction:** When applying a calibrated or provisional Transfer Coefficient, the CAVTE engine must evaluate the Topological Transfer Penalty (§26.6) against the domain-level aggregate Betti numbers (v4.4 — see FSVE-F-027) and the Topological Settling Window (v4.4 — see FSVE-F-052). If the source domain's aggregate evidence graph is a sparse linear chain (β₁ = 0) and the target domain is a dense, cyclic consensus network (β₁ > 0) that has been stable for the full settling window, a `-0.10` penalty is applied to the `resulting_E_change`. During active streaming ingress or rapid topological evolution in the target domain, the penalty is suspended rather than perpetually re-triggered.

---

## Appendix F — Algebraic Topology & Betti Number Reference

This appendix provides the mathematical bedrock for the Cross-Artifact Validation Topology Engine (CAVTE, §36). FSVE utilizes persistent homology to detect systemic epistemic debt, isolated clusters, and topological contagion that isolated artifact scoring structurally cannot perceive.

### F.1 Simplicial Complex Construction

Let the Epistemic Neighborhood Graph (ENG) be an undirected graph G = (V, E) where V are validated artifacts and E are epistemic relationships. **v4.4 (see FSVE-F-010):** two separate complexes are constructed — **K_support**, restricted to `references`/`builds_on` edges (used for echo-chamber detection, F.3 below), and **K_contradiction**, restricted to `contradicts` edges (used for paradox-cycle detection, routed to FMIA-G21 rather than the topological isolation penalty). Conflating the two — as a single undirected projection over all edge types did through v4.3 — makes it impossible to distinguish a genuine logical paradox from an ordinary echo chamber; both produced the identical `β₁ > 0` signal.

We construct each clique complex **K** from its respective graph:

- A 0-simplex is a vertex v ∈ V.
- A 1-simplex is an edge e ∈ E.
- A k-simplex is a (k+1)-clique in the graph.

This allows the detection of higher-order epistemic structures. A 2-simplex (triangle) in K_support represents three artifacts that all mutually reinforce each other.

### F.2 Boundary Operators and Homology Groups

For each dimension k, we define the chain group C_k as the free abelian group generated by the k-simplices. The boundary operator ∂_k : C_k → C_{k-1} maps a k-simplex to the alternating sum of its (k-1)-dimensional faces.

- **Cycles (Z_k):** The kernel of the boundary operator, `Z_k = ker(∂_k)`. These are k-dimensional structures with no boundary (e.g., closed loops).
- **Boundaries (B_k):** The image of the higher-dimensional boundary operator, `B_k = im(∂_{k+1})`. These are cycles that enclose a higher-dimensional solid (and are thus "filled in").

The k-th Homology Group is the quotient group:

```
H_k = Z_k / B_k = ker(∂_k) / im(∂_{k+1})
```

### F.3 Betti Numbers (β_k)

The Betti number β_k is the rank of the homology group H_k. It counts the number of k-dimensional "holes" in the epistemic topology.

- **β₀ (Connected Components):** Measures topological isolation. If an artifact's local subgraph has β₀ > 1 relative to the main orthogonal network, it is structurally isolated. **Exemption (v4.4 — see FSVE-F-010):** an artifact HITL-attested as genuinely novel (`epistemic_root_node = true`, §37.2's novelty path) is exempt from this penalty — β₀ isolation cannot distinguish paradigm-shifting originality from an echo chamber on structure alone.
- **β₁ (1-Dimensional Cycles), computed over K_support:** Measures circular reasoning and echo chambers. A high β₁ in a cluster lacking orthogonal bridges indicates a closed loop of mutual citation.
- **β₁ (1-Dimensional Cycles), computed over K_contradiction (v4.4, new):** A cycle here is a logical paradox (A contradicts B contradicts C contradicts A), not an echo chamber — routed to FMIA-G21 as an ABSOLUTE inhibition, not the topological isolation penalty.
- **β₂ (2-Dimensional Cavities), tracked as of v4.4 — see FSVE-F-043:** required for correctness of the incremental update under edge deletion, F.4 below.
- **Macro-scale asymptote (v4.4 — see FSVE-F-010, §36.8):** above a registered node-count threshold, β₀ isolation penalties are replaced by an internal β₁-diversity check, since a sufficiently large, successful graph may have no meaningful "outside" left for the isolation penalty's premise to apply to.

### F.4 Incremental Homology Algorithm for Streaming

Computing homology from scratch requires reducing the boundary matrices to Smith Normal Form, which has a computational complexity of O(N³). This is intractable for the real-time streaming evidence networks defined in §4.5.

CAVTE utilizes **Incremental Homology**. When a new edge (1-simplex) is added to the ENG:
1. Identify the local subgraph affected by the new edge.
2. Update the boundary matrices locally.
3. Compute the change in β₀ and β₁ using the Euler characteristic and local cycle basis updates.

This reduces the streaming update complexity to **O(k³)**, where k is the size of the local neighborhood (v4.4 — see FSVE-F-043; reconciled from a prior internal contradiction between an O(k) claim elsewhere in this document and this section's O(k³), now the single reconciled figure throughout), ensuring continuous epistemic state tracking remains computationally viable for edge **insertion**.

**Edge deletion (v4.4 — open item, see FSVE-F-043):** the Euler-characteristic update above is derived for edge insertion, where `Δβ₂ = 0` by construction (adding an edge cannot create a 2-dimensional cavity). Edge **deletion** removes all higher simplices containing that edge and can change β₂ in a clique complex — a case this algorithm's correctness has not yet been proven for. Until that derivation is completed, an edge deletion in the ENG triggers a **full local recomputation** (not the incremental update) for the affected subgraph, tracked via the newly schema-housed `betti_2_cavities` field (§6). This is disclosed honestly as an open item rather than asserted PASS — see §15.1 and §15.3's corrected Sed Contra entries.

---

