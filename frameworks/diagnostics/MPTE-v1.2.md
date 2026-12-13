# META-PDE TAXONOMY EXTENSION (MPTE) v1.2
**Sovereign Meta-Diagnostic Instrument**
Post-PDE · Definition-Fracture Engine · Recursive Branching · Cross-Taxonomy Amplifier
**Status:** ACTIVE · FULL SPECIFICATION · CONSOLIDATED
**Architects:** Sheldon K. Salmon & ALBEDO
**Date:** August 2026 (consolidation build)
**Supersedes (both retired in full via this consolidation):**
- **MPTE v1.0** (June 2026) — initial release, 4,172-line full specification.
- **MPTE v1.1** (June 2026) — a red-team amendment set (patch document, 605 lines) applying 20 resolved findings on top of v1.0. v1.1 was never issued as a standalone full document; it exists only as a diff against v1.0.

**Dependencies:**
- Mandatory: PDE v0.5
- Governance: Protocol v3.2
- Optional: FSVE v4.3, CAL v1.1
- *(SAR removed from optional dependencies — v1.0 declared it but never activated it; resolved F-003. SAR was, however, one of the two red-team instruments used to produce the v1.1 amendments, and its findings are preserved in the changelog below.)*

**Integrity notes:** all sections generated in full · no compression applied · no placeholders · all definitions, domains, variants, algorithms, and schemas are complete and operational · all recursion boundaries declared · all cross-framework interactions declared · all self-application findings resolved. *(This consolidation replaces the eleven distributed completeness declarations scattered through v1.0's section headers with this single integrity note plus the formal Integrity Record at §12 — resolves SAR-01. See the Fusion Note below.)*

---

## FUSION NOTE — READ THIS FIRST

You had two documents: **v1.0**, a complete 4,172-line specification, and **v1.1**, a 605-line amendment set that never existed as a standalone document — it is a patch, explicitly diffed against v1.0, with every change traced to a specific finding in a 20-row (34-row including instrument overlaps) changelog table. This is a much cleaner situation than the EAE fusion: v1.1 doesn't silently drop anything or compete architecturally with v1.0. It amends 19 sections/subsections and adds 6 new ones, all precisely targeted, all justified.

**What this document does:** takes v1.0 as the base, applies every v1.1 amendment at its named target section, and produces one standalone, complete, non-diffed specification. Nothing from v1.0 is dropped except the material v1.1 explicitly superseded (the eleven distributed "Status: COMPLETE" declarations and the "Zero-Omission Declaration" footers, consolidated into the single Integrity Record at §12 per SAR-01; the bare "Certification suspension if applicable" language in §7.1.1 and the unqualified "Certification must be suspended" rule in §9.9, both harmonized with §11.3's Governance Rule GL-4 asymmetric-authority declaration, below). Nothing from v1.1 is dropped.

**Two things neither source document flagged, caught during fusion:**

1. **A same-name, different-definition collision on "Amplification Score."** v1.0 §8.5 already defines an Amplification Score (AS) — a discrete 0–4 scale keyed to interaction type (Reinforcing/Compounding/Contradictory/Cascading), which §8.6's severity-elevation rules (CDA-S1…S4) depend on directly ("If AS = 1… If AS = 2…"). v1.1 §8.3-A then adds a *second*, differently-computed "Amplification Score" — an uncapped weighted-sum formula with interpretation bands (0–4/5–9/10–19/20+) — to resolve SAR-05 ("Amplification Scoring declared but not defined"). SAR-05's premise was incomplete: scoring *was* defined in v1.0 §8.5, just not the reporting-level systemic-signal metric v1.1 was building. Carrying both forward under the identical name "Amplification Score (AS)" would mean §8.6's rules silently break the first time CDA reports a value like 12 instead of 1–4 — a Definition Collision by MPTE's own taxonomy, in the document that defines Definition Collisions. **Resolution:** v1.0's original discrete AS (§8.5–§8.6, severity-elevation-driving) keeps the name **Amplification Score (AS)**. v1.1's new formula-based systemic-signal metric (§8.3-A) is renamed **Systemic Amplification Index (SAI)** throughout this document, including in §8.9's CDA Clean Declaration template. No content is lost — every value and threshold from both sources is preserved verbatim; only one label changes to remove the collision.

2. **Certification-suspension language not harmonized after §11.3 was amended.** v1.1 amended §11.3 to formally declare and bound MPTE's asymmetric advisory authority over certification suspension (Governance Rule GL-4: MPTE may *recommend* but not *execute* suspension; Architect authorization is mandatory and must be logged to GAL v1.0 before suspension is enacted). But two older passages elsewhere in v1.0 still state the old, stronger claim as if MPTE enforces it directly: §7.1.1's CRITICAL meta-finding "Required Action" list says "Certification suspension if applicable," and §9.9 Rule INT-C1 says "If MPTE produces a CRITICAL meta-finding → Certification must be suspended" — both unqualified imperatives, with no Architect-authorization step. Left as written, these two passages are the exact governance loophole GL-4 was written to close, still open two sections away. **Resolution:** both are amended in this document to read as advisory recommendations routed through the GL-4 pathway, cross-referenced to §11.3.

**Placement decision for one ambiguously-labeled v1.1 section:** v1.1's changelog maps F-017 to "§8.8, §9" and titles its own new content "§9 — GOVERNANCE ROUTING (amended v1.1)" — but v1.0's actual §9 is titled "INTEGRATION WITH PDE v0.5 + PROTOCOL v3.2," and the routing-rules content the amendment describes (CRITICAL/HIGH/MEDIUM/LOW meta-finding routing, MCP-cannot-process-raw-objects) is a superset of what v1.0 already calls "GOVERNANCE ROUTING" at §8.8. This document places the by-severity routing protocol at **§9.10 — Governance Routing by Meta-Severity (new v1.1)**, inside v1.0's existing §9 (a natural home alongside §9.8's Protocol v3.2 governance integration and §9.9's certification integration), and cross-references it from §8.8 and §9.8.7 rather than duplicating it. This is an editorial placement decision, not a content change — every word of v1.1's routing amendment is reproduced.

**Every section of both documents is dispositioned in the Reconciliation & Migration Table (§M) at the end of this document.**

---

## RED-TEAM CHANGELOG: v1.0 → v1.1 (carried forward as historical record)

Red-team instruments applied: PDE v0.5 (full-scan, all 12 domains, both channels) · SAR (full stages) · MPTE self-scan (MPTE applied to PDE+SAR diagnostic outputs, depth 0)
Total findings: 20 (PDE: 20 direct; SAR: 9 observations folded into findings; MPTE self-scan: 5 meta-findings, 4 independent of F-series, 1 duplicative)
All findings resolved: 20/20 · Deferred: 0

| ID | Domain | Severity | Finding | Resolution | Section (v1.2) |
|----|--------|----------|---------|------------|---------|
| F-001 | Gaps | HIGH | Meta-Determinism declared with no enforcement mechanism | Determinism declared as behavioral intent not guarantee; Non-Determinism Declaration protocol added | §0.5, §5.10 |
| F-002 | Gaps | HIGH | Branching factor unbounded — width explosion at scale | Maximum Branching Factor (MBF) declared at 8 meta-findings per PDE finding per depth level; tractability ceiling added | §5.1-A |
| F-003 | Gaps | MEDIUM | SAR declared as optional dependency but never activated | SAR removed from dependency list; resolution in header | Header |
| F-004 | Gaps | MEDIUM | Meta-Variant Compatibility Matrix exclusions carry no rationale | Each "—" cell carries a one-line structural rationale | §3.4 |
| F-005 | Gaps | MEDIUM | Empty PDE Findings Register produces undefined behavior | Empty-register termination path declared | §5.2 |
| F-006 | Vulnerabilities | HIGH | Self-application was performed by the instrument that generated the artifact — self-confirming bias | Self-application limitation explicitly declared; independent operator re-scan recommended before certification | §10.1, §10.9 |
| F-007 | Vulnerabilities | HIGH | Non-Interference Principle circumvented through indirect causation via mandatory PDE re-scan trigger | Indirect Interference Rule added | §1.20, §11.2 |
| F-008 | Vulnerabilities | MEDIUM | CE-01 Definition Alignment ambiguous when term appears in both PDE §1 and MPTE §1 | PDE §1 declared authoritative; MPTE §1 governs only MPTE-internal terms | §6.1.4 |
| F-009 | Risks | HIGH | MPTE holds de facto decertification authority through CRITICAL escalation while formally disclaiming certification authority | Asymmetric certification authority explicitly declared and bounded | §11.3 |
| F-010 | Risks | MEDIUM | Termination behavior at max_meta_depth boundary is undefined | Depth-boundary behavior declared — candidates at depth = max_meta_depth+1 are flagged in the boundary log, not silently discarded | §5.8.1 |
| F-011 | Loopholes | HIGH | "meta-" prefix circumvents §11.7 prohibition on creating new PDE domains | Meta-Domain Equivalence Declaration added | §11.7 |
| F-012 | Loopholes | MEDIUM | Self-application CRITICAL finding resolved without mandatory MCP sign-off | Retrospective MCP routing declared; governance gap acknowledgment added | §10.7, §10.9 |
| F-013 | Blind Spots | HIGH | No mechanism to detect PDE definition version mismatch between finding production and MPTE evaluation | Definition Snapshot Binding added | §5.2.4 |
| F-014 | Blind Spots | MEDIUM | CDA produces no auditable output when no interactions exist | CDA Clean Declaration protocol added | §8.9 |
| F-015 | Weaknesses | MEDIUM | resolution_recommendation free-text field breaks hash stability | Reviewed — already constrained to a 9-value enum; false finding, closed | §4.3.12 (no change) |
| F-016 | Weaknesses | LOW | Changelog version entries v0.2–v0.9 carry no dates | Date ranges added for all intermediate versions | §13 |
| F-017 | Oversights | HIGH | Governance routing routes CRITICAL meta-findings to MCP v1.3, which cannot process structured MPTE outputs | MPTE-to-MCP routing protocol declared; MCP receives a governance summary, not a raw meta-finding object | §8.8, §9.10 |
| F-018 | Oversights | MEDIUM | implicated_protocol_modules has no validation constraint | valid_modules registry added | §4.3.11 |
| F-019 | Shortcomings | MEDIUM | Absence Channel flags omissions that input schema explicitly permits as optional | Scope restricted to mandatory-field omissions only; optional-field absences generate a distinct OPTIONAL_ABSENCE observation | §0.3 |
| F-020 | Shortcomings | LOW | "Sovereign" used in header without operational definition | §1.22 added defining "sovereign" as used in MPTE | §1.22 |
| SAR-01 | Surface | MEDIUM | Repeated completeness declarations signal defensive posture | Single integrity declaration replaces 11 distributed declarations | §12 |
| SAR-03 | Structural | MEDIUM | Branching Engine 9-step pipeline and §6.3 4-stage diagram not reconciled | Pipeline diagram updated to 9-step; full pipeline shown | §5.1-A, §6.3 |
| SAR-04 | Structural | HIGH | domain_code and variant_code encoding tables absent from meta_finding_id format | Encoding tables declared | §4.3.1 |
| SAR-05 | Structural | HIGH | Amplification Scoring declared but not defined | Systemic Amplification Index (SAI) algorithm declared — renamed from v1.1's identical label to resolve collision with the pre-existing §8.5 Amplification Score; see Fusion Note | §8.3-A |
| SAR-06 | Adversarial | HIGH | Meta-Determinism structurally incompatible with Protocol v3.2 ABD v0.3 (probabilistic substrate) | Resolved with F-001 — Meta-Determinism reclassified as behavioral intent, not guarantee | §0.5 |
| SAR-07 | Adversarial | HIGH | MPTE has no self-protective scope validation — cannot detect when applied to non-PDE diagnostic outputs | Input Source Validation added | §4.2.7 |
| SAR-08 | Governance | MEDIUM | No CCF falsification conditions for MPTE declared | MPTE CCF Falsification Conditions added | §12-A |
| SAR-09 | Governance | MEDIUM | MEDIUM routing has no governance module target | MEDIUM routing path completed | §9.10 |
| MF-A | MPTE self-scan | CRITICAL | Governance routing non-functional + de facto decertification authority — systemic governance failure | Resolved via F-009 + F-017 combined | §9.10, §11.3 |
| MF-B | MPTE self-scan | CRITICAL | Meta-Determinism self-contradicts governing protocol's probabilistic substrate declaration | Resolved via F-001 + SAR-06 | §0.5 |
| MF-C | MPTE self-scan | HIGH | Self-application CRITICAL finding bypassed mandatory MCP escalation | Resolved via F-012 | §10.7, §10.9 |
| MF-D | MPTE self-scan | HIGH | Absence Channel definition conflicts with optional-field permissions in input schema | Resolved via F-019 | §0.3 |
| MF-E | MPTE self-scan | HIGH | "meta-" prefix is a Meta-Loophole circumventing §11.7 prohibition | Resolved via F-011 | §11.7 |

---

## §0 — PURPOSE

The Meta-PDE Taxonomy Extension (MPTE) is a sovereign meta-diagnostic instrument designed to operate on the diagnostic outputs of PDE v0.5, not on artifacts directly. MPTE extends the diagnostic depth of PDE by identifying, classifying, and expanding meta-level structural failures that arise from:

- the definitions used in PDE findings,
- the taxonomic boundaries between PDE's 12 domains,
- the governance rules that determine how findings are escalated,
- the linguistic and conceptual structures embedded in the Findings Register,
- the interaction patterns between findings across domains,
- the recursive implications of PDE's own definitions and processes.

Where PDE identifies gaps, vulnerabilities, risks, loopholes, blind spots, oversights, failures, exposures, flaws, weaknesses, shortcomings, and breaches in artifacts, MPTE identifies definition fractures, taxonomy drift, scope collisions, governance misfits, semantic slippage, recursive blind spots, meta-loopholes, temporal rot, interaction latency, instrument–artifact mismatches, and self-reference hazards in the diagnostic system itself.

MPTE is a post-PDE amplifier: it takes each PDE finding and expands it into a branching tree of derivative meta-findings, revealing deeper structural issues that cannot be detected at the artifact level.

MPTE is a meta-diagnostic engine, not a replacement for PDE. It is the second layer of a two-layer sovereign diagnostic architecture:
- **Layer 1: PDE** — artifact-level diagnostic
- **Layer 2: MPTE** — definition-level and taxonomy-level diagnostic

Together, PDE and MPTE form a dual-stack epistemic integrity system capable of detecting both what is wrong in the artifact, and what is wrong in the system used to detect what is wrong in the artifact.

### §0.1 — Position in Stack

MPTE is positioned immediately after PDE in both pre-stack and post-stack diagnostic flows.

**Pre-Stack Diagnostic Flow:** `Artifact → PDE (Phase 1) → MPTE → FSVE/CAL → Governance`
**Post-Stack Diagnostic Flow:** `Revised Artifact → PDE (Phase 2) → MPTE → Certification / Deployment`

MPTE does not operate on artifacts. MPTE operates exclusively on: PDE's Findings Register · PDE's definitions (§1) · PDE's domain taxonomy (§2) · PDE's variant taxonomy (§3) · PDE's resolution taxonomy (§5–§8) · PDE's cross-domain synthesis architecture (§19) · Protocol v3.2 governance rules.

MPTE is therefore a post-diagnostic, meta-structural, recursive analysis engine.

### §0.2 — Scope

MPTE's scope includes: structural contradictions in PDE findings · definitional inconsistencies across PDE domains · taxonomy drift across PDE variants · governance loopholes in resolution statuses · recursive blind spots in PDE's self-application · semantic slippage in finding summaries · cross-domain interaction failures · temporal degradation of definitions and thresholds · self-reference hazards in PDE's own definitions.

MPTE's scope explicitly excludes: scanning artifacts directly · modifying PDE findings · altering PDE severity scores · performing adversarial reasoning on artifacts · replacing PDE's domain taxonomy · replacing Protocol v3.2 governance rules.

MPTE is additive, not substitutive.

### §0.3 — Dual-Channel Architecture *(amended v1.1)*

MPTE inherits PDE's dual-channel architecture:

**Presence Channel** — Detects what is present in a PDE finding that should not be present: overloaded terminology · ambiguous definitions · misaligned domain assignments · governance violations · contradictory escalation patterns · inconsistent variant usage · cross-domain interference.

**Absence Channel** — Detects what is missing from a PDE finding that **must** be present per §4.1 mandatory field requirements. The Absence Channel operates exclusively on **mandatory fields** defined in §4.1. Optional fields declared in §4.1 (e.g., `possible_cause`, `parent_finding_id`) that are null or absent do not trigger Absence Channel meta-findings — they trigger an `OPTIONAL_ABSENCE` observation, which is logged but does not generate a meta-finding unless it co-occurs with a Presence Channel flag in the same diagnostic region. *(Resolves F-019, MF-D.)*

Mandatory fields subject to Absence Channel: `finding_id` · `domain` · `variant` · `channel` · `severity` · `finding_summary` · `resolution_status` · `finding_hash` · `pde_version` · `scan_metadata`.

Both channels run in every meta-domain and every meta-variant.

### §0.4 — Cross-Domain Amplification

MPTE introduces meta-domain synthesis, a higher-order extension of PDE's cross-domain synthesis (§19). Where PDE elevates interacting LOW/MEDIUM findings to CRITICAL when they co-occur in the same artifact region, MPTE elevates interacting meta-findings when they co-occur in the same diagnostic region (e.g., same PDE domain, same definition, same governance rule).

This allows MPTE to detect: systemic definitional collapse · taxonomy-level structural instability · governance-level failure cascades · recursive self-reference hazards · multi-domain conceptual drift.

### §0.5 — Design Principles *(amended v1.1)*

MPTE is built on the following sovereign design principles:

**Meta-Atomicity** — Each meta-finding identifies exactly one structural issue.

**Meta-Determinism** *(amended v1.1)* — Given the same PDE finding, MPTE is designed to produce the same meta-findings. This is a behavioral intent declaration, not an operational guarantee. MPTE operates under Protocol v3.2, which declares (ABD v0.3, Property 1) that the entire system is a probabilistic text predictor where every module is an intent, not a guarantee. Meta-Determinism is therefore the aspirational target of MPTE's canonical serialization, fixed field ordering, and closed enum schemas — not a property that can be verified from within the instrument. An independent operator re-scan is the only mechanism to surface non-deterministic behavior. *(Resolves F-001, SAR-06, MF-B.)*

**Meta-Recursion** — MPTE must be able to analyze its own outputs up to a bounded depth (max_meta_depth = 2).

**Meta-Integrity** — All meta-findings must be hash-stable and canonicalized.

**Meta-Governance** — All meta-findings must integrate with Protocol v3.2 governance rules.

**Meta-Transparency** — All meta-domains, variants, and algorithms must be fully defined.

**Meta-Non-Interference** — MPTE must not alter PDE findings or artifact-level diagnostics. This includes both direct modification and indirect causation. See §1.20 for the Indirect Interference Rule. *(Resolves F-007.)*

---

## §1 — DEFINITIONS

Scope: All terms used in MPTE v1.2. Purpose: Establish canonical meaning, structural boundaries, and operational constraints for every concept used in the Meta-PDE Taxonomy Extension.

All definitions in this section are binding. All downstream modules, algorithms, and schemas must interpret these terms exactly as defined here. No alternate interpretations are permitted.

**§1.1 — Artifact (Inherited Term)**
Definition: A discrete unit of intellectual work submitted to PDE for diagnostic scanning. Artifacts include specifications, frameworks, code blocks, policy documents, architectural designs, written arguments, and AI model outputs.
MPTE Note: MPTE does not scan artifacts. MPTE scans diagnostic outputs produced by PDE.

**§1.2 — Diagnostic Output**
Definition: Any structured result produced by PDE v0.5, including but not limited to: Findings Register entries · domain assignments · variant assignments · severity scores · resolution statuses · causal chains · cross-domain synthesis results · hashes and canonicalized fields. Diagnostic outputs are the primary input to MPTE.

**§1.3 — Finding (Inherited Term)**
Definition: A single atomic diagnostic observation produced by PDE. One finding identifies one problem in one domain through one variant lens.
MPTE Note: MPTE does not alter findings. MPTE generates meta-findings about findings.

**§1.4 — Meta-Finding**
Definition: A single atomic diagnostic observation produced by MPTE. A meta-finding identifies one structural, definitional, taxonomic, or governance-level issue in a PDE finding, not in the artifact.
Properties: Atomic (one meta-finding = one meta-problem) · Hierarchical (meta-findings may have parent meta-findings) · Canonical (must be serialized and hashed) · Deterministic (identical PDE inputs must produce identical meta-findings, per the behavioral-intent standard of §0.5).
Fields: `meta_finding_id` · `parent_finding_id` · `meta_domain` · `meta_variant` · `meta_depth` · `meta_severity` · `meta_summary` · `collision_set` · `implicated_definitions` · `implicated_domains` · `implicated_protocol_modules` · `resolution_recommendation` · `meta_finding_hash`.

**§1.5 — Meta-Domain**
Definition: A structural category of meta-level diagnostic issues not covered by PDE's 12 domains. Meta-domains classify failures in: definitions · taxonomies · governance rules · variant usage · domain boundaries · cross-domain interactions · temporal stability · recursive structures. MPTE defines 12 meta-domains (see §2).

**§1.6 — Meta-Variant**
Definition: A pellucid lens applied to each meta-finding. Meta-variants determine the focal depth of analysis. MPTE defines three meta-variants: Structural · Governance · Temporal. Each meta-variant is orthogonal to PDE's five variants.

**§1.7 — Channel (Inherited Term)**
Definition: One of two simultaneous inspection paths: the Presence Channel (detects what is present that should not be) and the Absence Channel (detects what is missing that should be present). See §0.3 for the Absence Channel's mandatory-field scoping.
MPTE Note: Both channels run in every meta-domain and meta-variant.

**§1.8 — Collision**
Definition: A contradiction, inconsistency, or incompatibility between: a term used in a PDE finding and its PDE definition · two PDE domain definitions · a PDE domain and a PDE variant · a PDE domain and a Protocol v3.2 governance rule · two PDE findings that cannot both be true · a PDE finding and its resolution status · a PDE finding and its causal chain.
Collision Types: Definition Collision (term vs. definition) · Taxonomy Collision (domain vs. domain) · Variant Collision (variant vs. variant) · Governance Collision (finding vs. escalation rule) · Temporal Collision (version vs. version) · Self-Reference Collision (definition vs. itself). Collisions are the primary raw material for meta-findings.

**§1.9 — Fracture**
Definition: A stable, reproducible pattern of collisions indicating a deeper structural failure.
Properties: A fracture is not a single event. A fracture is a pattern across multiple findings or definitions. A fracture indicates systemic instability in PDE's taxonomy or governance.
Examples: repeated misuse of a domain across unrelated findings · repeated escalation violations in CRITICAL findings · repeated definitional drift in variant usage.

**§1.10 — Branch Depth**
Definition: The recursion level of a meta-finding. Depth 0: direct analysis of a PDE finding. Depth 1: analysis of a meta-finding. Depth 2+: recursive analysis of deeper meta-findings.
Constraint: `max_meta_depth` must be declared (default: 2).

**§1.11 — Diagnostic Region**
Definition: A conceptual region in which findings or meta-findings interact. Diagnostic regions include: PDE domain · PDE variant · artifact section · causal chain · definition cluster · governance rule · temporal window · operator action sequence. MPTE uses diagnostic regions to detect interaction latency and cross-domain amplification.

**§1.12 — Structural Instability**
Definition: Any condition in which PDE's definitions, domains, variants, or governance rules produce inconsistent, contradictory, or ambiguous diagnostic outcomes. Structural instability is the primary target of MPTE.

**§1.13 — Governance Rule (Inherited Term)**
Definition: Any rule defined in PDE or Protocol v3.2 that governs: escalation · resolution · certification · operator authority · conflict resolution · expiration · self-application. MPTE evaluates governance rules for: consistency · completeness · enforceability · loopholes · contradictions.

**§1.14 — Temporal Stability**
Definition: The degree to which a definition, domain, variant, or governance rule remains valid across versions, time windows, or artifact revisions. Temporal instability produces Temporal Rot meta-findings.

**§1.15 — Self-Reference Hazard**
Definition: Any condition in which: a definition invalidates itself · a rule contradicts its own enforcement mechanism · a domain classification collapses under its own criteria · a meta-finding recursively undermines its own basis. Self-reference hazards are CRITICAL by default.

**§1.16 — Meta-Severity**
Definition: A structural risk score assigned to meta-findings. Meta-severity is independent of PDE severity.
Levels: CRITICAL (structural failure that can hide or neutralize CRITICAL PDE findings) · HIGH (structural failure that can misclassify or misprioritize findings) · MEDIUM (structural weakness that increases diagnostic noise) · LOW (cosmetic or minor taxonomy issues).

**§1.17 — Canonical Serialization**
Definition: The deterministic ordering and formatting of meta-finding fields prior to hashing.
Rules: UTF-8 · LF normalization · no BOM · no trailing whitespace · stable field order · stable key names · stable value formatting.

**§1.18 — Meta-Finding Hash**
Definition: A SHA-256 digest computed over the canonical serialization of a meta-finding.
Purpose: immutability · auditability · cross-version stability · chain integrity.

**§1.19 — Meta-Chain**
Definition: The ordered sequence of meta-findings linked by `parent_finding_id` and `meta_depth`. Meta-chains represent the recursive diagnostic lineage of a PDE finding.

**§1.20 — Non-Interference Principle** *(amended v1.1)*
Definition: MPTE must not alter: PDE findings · PDE severity scores · PDE domain assignments · PDE variant assignments · artifact-level diagnostics.

**Indirect Interference Rule (v1.1):** MPTE must not trigger actions that modify the PDE findings register through indirect causation. Specifically: when MPTE governance routing generates a mandatory PDE re-scan recommendation, this recommendation is advisory — it is not automatically executed by MPTE. A mandatory PDE re-scan requires explicit Architect authorization logged to GAL v1.0. MPTE flags the recommendation and halts. The Architect decides. If the Architect authorizes the re-scan, the re-scan is performed by PDE, not by MPTE, and the subsequent findings register is a new PDE output, not an MPTE modification of the prior output. *(Resolves F-007.)*

MPTE is strictly additive.

**§1.21 — Meta-Governance**
Definition: The application of Protocol v3.2 governance rules to MPTE outputs. Meta-governance ensures: escalation of CRITICAL meta-findings · conflict resolution · falsification conditions · operator accountability · certification integrity.

**§1.22 — Sovereign** *(new v1.1)*
Definition: An instrument is described as "sovereign" within the AION stack when it satisfies the following operational criteria:
1. It operates under its own declared governance rules, not solely under the rules of the instruments it depends upon.
2. It carries its own falsification conditions.
3. Its outputs are hash-stable and independently verifiable.
4. It produces no output without declared epistemic basis.
5. It can be self-applied up to a declared recursion boundary.

"Sovereign" is a structural classification, not a quality claim. It does not imply infallibility, completeness, or freedom from calibration gaps. *(Resolves F-020.)*

---

## §2 — META-DOMAIN TAXONOMY

Scope: Defines all 12 MPTE meta-domains, including purpose, scope, channel behavior, failure classes, diagnostic triggers, and cross-domain interactions.
Purpose: Establish the structural categories MPTE uses to classify meta-level failures in PDE findings, definitions, taxonomies, and governance rules.

Each meta-domain is orthogonal to PDE's 12 domains. Each meta-domain runs Presence + Absence channels (Absence scoped to mandatory fields per §0.3). Each meta-domain supports Structural, Governance, and Temporal meta-variants per the compatibility matrix (§3.4).

*(Note on scope — see §11.7: these 12 meta-domains are functionally parallel to PDE's 12 domains in architecture, scoped to the diagnostic layer rather than the artifact layer. This equivalence is formally acknowledged, not concealed behind the "meta-" naming convention.)*

### §2.1 — Meta-Domain 1: Definition Fracture

**Purpose:** Identify contradictions, ambiguities, or structural inconsistencies between the terms used in PDE findings and the canonical definitions in PDE §1.

**Scope:** Applies when a term is used in a way that contradicts its PDE definition; a term is used inconsistently across findings; a term's operational meaning diverges from its formal definition; a definition contains internal contradictions; a definition collapses under its own criteria.

**Presence Channel:** Flags overloaded terminology · ambiguous or multi-interpretation terms · contradictory definitional usage · terms used outside their defined scope.

**Absence Channel:** Flags missing required definitional references · domain-specific definitional constraints · variant-specific definitional qualifiers.

**Failure Classes:** DF-01 term contradicts PDE definition · DF-02 term used inconsistently across findings · DF-03 definition internally inconsistent · DF-04 definition collapses under its own criteria · DF-05 definition missing required constraints.

**Diagnostic Triggers:** mismatch between `finding_summary` and PDE §1; mismatch between `possible_cause` and PDE domain definitions; inconsistent use of "gap," "risk," "loophole," etc.

**Cross-Domain Interactions:** Taxonomy Drift (§2.2) · Semantic Slippage (§2.7) · Self-Reference Hazard (§2.12).

### §2.2 — Meta-Domain 2: Taxonomy Drift

**Purpose:** Detect divergence between PDE's domain taxonomy and the practical usage of those domains across findings.

**Scope:** Applies when domain assignments shift over time; domain boundaries blur; domain semantics drift across versions; variant usage becomes inconsistent.

**Presence Channel:** Flags a finding's domain assignment conflicting with PDE's domain definition, prior usage of the same domain, or variant-domain pairing rules.

**Absence Channel:** Flags a finding that fails to justify its domain assignment.

**Failure Classes:** TD-01 domain used outside its defined scope · TD-02 domain semantics drift across findings · TD-03 domain boundaries overlap without rule · TD-04 variant used inconsistently within domain · TD-05 domain assignment lacks justification.

**Diagnostic Triggers:** repeated domain misclassification · inconsistent domain usage across versions · variant mismatch patterns.

**Cross-Domain Interactions:** Scope Collision (§2.3) · Semantic Slippage (§2.7).

### §2.3 — Meta-Domain 3: Scope Collision

**Purpose:** Identify structural overlap or contradiction between two or more PDE domains.

**Scope:** Applies when two domains claim overlapping scope; domain boundaries contradict each other; a finding could belong to multiple domains with no rule to decide; domain definitions create classification ambiguity.

**Presence Channel:** Flags a finding's domain assignment conflicting with another domain's scope.

**Absence Channel:** Flags a finding lacking domain-boundary justification.

**Failure Classes:** SC-01 two domains claim identical scope · SC-02 domain boundaries contradict · SC-03 domain assignment ambiguous · SC-04 domain boundary undefined · SC-05 domain boundary violated.

**Diagnostic Triggers:** findings that could be Gaps or Blind Spots; findings that could be Loopholes or Risks; findings that could be Oversights or Failures.

**Cross-Domain Interactions:** Taxonomy Drift (§2.2) · Governance Misfit (§2.8).

### §2.4 — Meta-Domain 4: Intent–Form Mismatch

**Purpose:** Detect misalignment between the intended meaning of a PDE domain or status and its actual usage in findings.

**Scope:** Applies when a domain's intended purpose is violated; a resolution status is used inconsistently with its definition; a severity level is applied contrary to its criteria.

**Presence Channel:** Flags misuse of domain intent, variant intent, severity intent, or resolution intent.

**Absence Channel:** Flags a finding that fails to state the intended rationale for its classification.

**Failure Classes:** IF-01 domain intent violated · IF-02 resolution status misused · IF-03 severity misapplied · IF-04 variant intent ignored · IF-05 intent rationale missing.

**Diagnostic Triggers:** CRITICAL findings marked ACCEPTED_RISK; WONT_FIX used without escalation; variant used without justification.

**Cross-Domain Interactions:** Meta-Loophole (§2.5) · Governance Misfit (§2.8).

### §2.5 — Meta-Domain 5: Meta-Loophole

**Purpose:** Identify loopholes in the rules governing findings, not in the artifact.

**Scope:** Applies when a resolution status allows bypassing escalation; a governance rule can be exploited; a certification rule can be circumvented; a finding can be neutralized without proper review.

**Presence Channel:** Flags a finding containing a governance bypass.

**Absence Channel:** Flags a finding lacking required governance enforcement.

**Failure Classes:** ML-01 escalation bypass · ML-02 certification bypass · ML-03 operator authority loophole · ML-04 resolution loophole · ML-05 governance rule omission.

**Diagnostic Triggers:** CRITICAL findings marked WONT_FIX without escalation; ACCEPTED_RISK used without peer review; missing operator signatures.

**Cross-Domain Interactions:** Governance Misfit (§2.8) · Self-Reference Hazard (§2.12).

### §2.6 — Meta-Domain 6: Recursive Blind Spot

**Purpose:** Identify areas where PDE's own definitions or processes create blind spots that prevent detection of deeper issues.

**Scope:** Applies when PDE declares a region out of scope but findings imply full coverage; PDE's self-application misses structural issues; PDE's definitions prevent detection of certain failure types.

**Presence Channel:** Flags a finding assuming coverage PDE does not provide.

**Absence Channel:** Flags a finding failing to acknowledge PDE's scope limits.

**Failure Classes:** RB-01 undeclared diagnostic blind spot · RB-02 misleading implication of coverage · RB-03 self-application omission · RB-04 definition-induced blind spot · RB-05 variant-induced blind spot.

**Diagnostic Triggers:** PDE self-scan misses structural issues; findings imply PDE can detect implementation bugs; findings imply PDE can detect non-textual artifacts.

**Cross-Domain Interactions:** Temporal Rot (§2.9) · Self-Reference Hazard (§2.12).

### §2.7 — Meta-Domain 7: Semantic Slippage

**Purpose:** Detect linguistic drift, metaphorical usage, or ambiguous terminology that undermines diagnostic clarity.

**Scope:** Applies when terms acquire multiple meanings; metaphorical language replaces precise terminology; variant language becomes inconsistent.

**Presence Channel:** Flags a finding containing ambiguous or overloaded terms.

**Absence Channel:** Flags a finding failing to specify the intended meaning of a term.

**Failure Classes:** SS-01 ambiguous terminology · SS-02 overloaded terminology · SS-03 metaphorical usage · SS-04 variant language drift · SS-05 missing semantic qualifier.

**Diagnostic Triggers:** "Deep" used as both profile and quality signal; "Risk" used inconsistently; "Loophole" used without intent qualifier.

**Cross-Domain Interactions:** Definition Fracture (§2.1) · Taxonomy Drift (§2.2).

### §2.8 — Meta-Domain 8: Governance Misfit

**Purpose:** Identify misalignment between PDE findings and Protocol v3.2 governance rules.

**Scope:** Applies when escalation rules are violated; certification rules are misapplied; operator authority is misused; governance modules conflict.

**Presence Channel:** Flags a finding violating governance rules.

**Absence Channel:** Flags a finding omitting required governance metadata.

**Failure Classes:** GM-01 escalation rule violation · GM-02 certification rule violation · GM-03 operator authority misuse · GM-04 governance module conflict · GM-05 missing governance metadata.

**Diagnostic Triggers:** CRITICAL findings without escalation; missing operator signatures; conflicting MCP/CCF interpretations.

**Cross-Domain Interactions:** Meta-Loophole (§2.5) · Intent–Form Mismatch (§2.4).

### §2.9 — Meta-Domain 9: Temporal Rot

**Purpose:** Detect degradation of definitions, rules, or thresholds over time.

**Scope:** Applies when definitions become outdated; thresholds become misaligned with risk; versioning inconsistencies appear; expiration rules fail to adapt.

**Presence Channel:** Flags a finding relying on outdated rules.

**Absence Channel:** Flags a finding failing to declare version-sensitive assumptions.

**Failure Classes:** TR-01 outdated definition · TR-02 outdated threshold · TR-03 version conflict · TR-04 expiration misalignment · TR-05 missing temporal qualifier.

**Diagnostic Triggers:** hardcoded 90-day expiration without risk adjustment; version mismatch between PDE and finding; outdated domain definitions.

**Cross-Domain Interactions:** Recursive Blind Spot (§2.6) · Interaction Latency (§2.11).

### §2.10 — Meta-Domain 10: Instrument–Artifact Mismatch

**Purpose:** Detect structural misalignment between PDE's diagnostic assumptions and the artifact type being scanned.

**Scope:** Applies when PDE is applied to an unsupported artifact type; PDE's assumptions do not hold for the artifact; findings imply coverage PDE cannot provide.

**Presence Channel:** Flags a finding assuming diagnostic capability PDE does not have.

**Absence Channel:** Flags a finding failing to declare artifact-type caveats.

**Failure Classes:** IAM-01 unsupported artifact type · IAM-02 diagnostic assumption mismatch · IAM-03 variant applicability mismatch · IAM-04 domain applicability mismatch · IAM-05 missing artifact-type declaration.

**Diagnostic Triggers:** PDE applied to streaming artifacts; PDE applied to non-textual artifacts; PDE applied to mixed-media artifacts without caveats.

**Cross-Domain Interactions:** Recursive Blind Spot (§2.6) · Definition Fracture (§2.1).

### §2.11 — Meta-Domain 11: Interaction Latency

**Purpose:** Detect delayed or missing elevation of interacting findings.

**Scope:** Applies when multiple LOW/MEDIUM findings interact to form HIGH/CRITICAL risk; PDE's cross-domain synthesis fails to elevate them; meta-level interactions are structurally dangerous.

**Presence Channel:** Flags interacting findings that should have been elevated.

**Absence Channel:** Flags a finding failing to declare interaction risk.

**Failure Classes:** IL-01 missed cross-domain elevation · IL-02 delayed cross-domain elevation · IL-03 interaction risk unacknowledged · IL-04 interaction region undefined · IL-05 missing synthesis metadata.

**Diagnostic Triggers:** clusters of LOW/MEDIUM findings in same artifact region; repeated variant-level issues; repeated domain-level issues.

**Cross-Domain Interactions:** Temporal Rot (§2.9) · Self-Reference Hazard (§2.12).

### §2.12 — Meta-Domain 12: Self-Reference Hazard

**Purpose:** Detect paradoxes, recursive contradictions, and self-invalidating structures in PDE's definitions, domains, variants, or governance rules.

**Scope:** Applies when a definition invalidates itself; a rule contradicts its own enforcement mechanism; a domain collapses under its own criteria; a meta-finding recursively undermines its own basis.

**Presence Channel:** Flags a finding containing a self-referential contradiction.

**Absence Channel:** Flags a finding failing to declare self-reference implications.

**Failure Classes:** SRH-01 self-invalidating definition · SRH-02 self-contradictory rule · SRH-03 self-collapsing domain · SRH-04 recursive contradiction · SRH-05 missing self-reference declaration.

**Diagnostic Triggers:** loophole in the definition of loophole; gap in the definition of gap; risk in the definition of risk; PDE self-scan contradictions.

**Cross-Domain Interactions:** Definition Fracture (§2.1) · Meta-Loophole (§2.5) · Recursive Blind Spot (§2.6).

---

## §3 — META-VARIANTS

Scope: Defines the three MPTE meta-variants, including purpose, scope, focal depth, operational behavior, channel interactions, and cross-domain compatibility.
Purpose: Establish the analytic lenses MPTE applies to each meta-finding. Meta-variants determine how MPTE inspects a PDE finding, not what category the issue belongs to.

Each meta-variant is orthogonal to PDE's five variants. Each meta-variant runs Presence + Absence channels. Each meta-variant applies to all 12 meta-domains per the compatibility matrix in §3.4.

### §3.1 — Meta-Variant 1: Structural Variant

**Purpose:** The Structural Variant inspects the logical, definitional, taxonomic, and conceptual structure of a PDE finding. It identifies failures in: definitions · domain boundaries · variant semantics · causal chains · classification logic · cross-domain consistency. This variant is the primary analytic lens of MPTE.

**Scope:** Applies when a PDE finding contradicts PDE definitions; misuses domain or variant semantics; contains ambiguous or overloaded terminology; has an incomplete or contradictory causal chain; has unstable or inconsistent classification logic.

**Presence Channel:** Flags definitional contradictions · taxonomy drift indicators · scope collisions · semantic slippage · recursive contradictions · variant misalignment · cross-domain interference.

**Absence Channel:** Flags missing definitional references · missing domain justification · missing variant rationale · missing causal chain links · missing cross-domain synthesis triggers.

**Failure-Class Interactions:** Definition Fracture (§2.1) · Taxonomy Drift (§2.2) · Scope Collision (§2.3) · Semantic Slippage (§2.7) · Self-Reference Hazard (§2.12).

**Operational Behavior:** Definition Alignment Check (compare finding terminology to PDE §1 definitions) · Domain Boundary Check (validate domain assignment against PDE §2) · Variant Semantics Check (validate variant usage against PDE §3) · Causal Chain Integrity Check (validate presence and correctness of causal chain fields) · Cross-Domain Consistency Check (validate consistency across related findings).

**Output Requirements:** Structural Variant meta-findings must include explicit definitional references, domain-boundary references, variant-semantics references, and causal-chain references.

### §3.2 — Meta-Variant 2: Governance Variant

**Purpose:** The Governance Variant inspects the alignment between PDE findings and Protocol v3.2 governance rules, including: escalation requirements · resolution statuses · certification rules · operator authority · conflict resolution · expiration rules · signature requirements. This variant identifies failures in the governance layer of the diagnostic system.

**Scope:** Applies when a PDE finding violates escalation rules; misuses resolution statuses; bypasses certification requirements; lacks required operator metadata; governance modules conflict (e.g., MCP vs. CCF); governance rules are incomplete or contradictory.

**Presence Channel:** Flags CRITICAL findings marked WONT_FIX without escalation · ACCEPTED_RISK applied without peer review · missing operator signatures · conflicting governance module outputs · expired certifications treated as valid.

**Absence Channel:** Flags missing escalation metadata · missing certification metadata · missing operator identity metadata · missing conflict-resolution metadata.

**Failure-Class Interactions:** Meta-Loophole (§2.5) · Governance Misfit (§2.8) · Intent–Form Mismatch (§2.4) · Temporal Rot (§2.9).

**Operational Behavior:** Escalation Rule Check (validate severity-dependent escalation rules) · Resolution Status Check (validate resolution status against PDE §7–§8) · Certification Integrity Check (validate certification expiration and hash-monitoring rules) · Operator Authority Check (validate operator signatures and authority levels) · Governance Module Consistency Check (validate consistency across MCP, CCF, AMP, AID, FMI).

**Output Requirements:** Governance Variant meta-findings must include explicit governance rule references, escalation rule references, certification rule references, and operator authority references.

### §3.3 — Meta-Variant 3: Temporal Variant

**Purpose:** The Temporal Variant inspects the time-sensitive stability of PDE findings, definitions, thresholds, and governance rules. It identifies failures in: versioning · expiration · temporal assumptions · cross-version consistency · definition rot · threshold drift. This variant ensures that PDE findings remain valid across time.

**Scope:** Applies when a PDE finding relies on outdated definitions or thresholds; conflicts with newer versions of PDE; lacks version metadata; expiration rules are misapplied or missing.

**Presence Channel:** Flags outdated definitions · outdated thresholds · version conflicts · expired certifications · stale domain semantics.

**Absence Channel:** Flags missing version metadata · missing expiration metadata · missing temporal qualifiers · missing update-path metadata.

**Failure-Class Interactions:** Temporal Rot (§2.9) · Recursive Blind Spot (§2.6) · Interaction Latency (§2.11).

**Operational Behavior:** Version Alignment Check (validate finding version vs. PDE version) · Expiration Check (validate certification expiration and hash-change triggers) · Threshold Drift Check (validate thresholds against current risk model) · Definition Rot Check (validate definitions against current PDE §1) · Cross-Version Consistency Check (validate consistency across PDE versions).

**Output Requirements:** Temporal Variant meta-findings must include explicit version references, expiration references, threshold references, and temporal qualifiers.

### §3.4 — Meta-Variant Compatibility Matrix *(amended v1.1)*

Each meta-variant applies to all 12 meta-domains per the matrix below. Exclusions (marked "—") carry structural rationale. *(Resolves F-004.)*

| Meta-Domain | Structural | Governance | Temporal | Exclusion Rationale |
|-------------|-----------|-----------|---------|-------------------|
| Definition Fracture | ✔ | — | ✔ | Governance variant excluded: definitional failures in PDE §1 are structural/temporal issues, not escalation-rule issues. Definition misuse does not trigger governance collision unless it affects a CRITICAL finding. |
| Taxonomy Drift | ✔ | — | ✔ | Governance variant excluded: domain boundary drift is a structural and temporal failure. Governance collision is a downstream effect, not a taxonomy drift property. |
| Scope Collision | ✔ | — | — | Governance variant excluded: scope boundary violations are structural misclassifications; they do not trigger escalation-rule violations independently. Temporal variant excluded: scope is defined at specification time, not across temporal windows within a single PDE version. |
| Intent-Form Mismatch | ✔ | ✔ | — | Temporal variant excluded: intent-form mismatch is a synchronic failure — it exists or does not exist at the time of analysis. Cross-version drift is captured by Temporal Rot (§2.9). |
| Meta-Loophole | — | ✔ | ✔ | Structural variant excluded: a meta-loophole is definitionally a governance or temporal failure — it is a gap in a rule or expiration, not a structural contradiction in a definition. |
| Recursive Blind Spot | ✔ | — | ✔ | Governance variant excluded: recursion depth failures are structural and temporal (version boundary) failures. They do not independently trigger escalation-rule violations. |
| Semantic Slippage | ✔ | — | — | Governance and Temporal variants excluded: semantic slippage is a synchronic structural failure in language use. It does not affect governance rules independently, and semantic drift across versions is captured by Temporal Rot (§2.9). |
| Governance Misfit | — | ✔ | ✔ | Structural variant excluded: governance misfits are definitionally governance and temporal failures. A structural analysis of a governance failure is subsumed into Governance Collision detection. |
| Temporal Rot | — | — | ✔ | Structural and Governance variants excluded: temporal rot is exclusively a temporal failure class by definition. Structural or governance implications are downstream effects handled by their respective meta-domains. |
| Instrument-Artifact Mismatch | ✔ | — | — | Governance and Temporal variants excluded: instrument-artifact mismatch is a synchronic structural failure. Governance implications are secondary, and cross-version mismatch is captured by Temporal Rot. |
| Interaction Latency | ✔ | — | ✔ | Governance variant excluded: delayed elevation is a structural and temporal failure. Governance implications are secondary effects handled via Governance Misfit. |
| Self-Reference Hazard | ✔ | ✔ | ✔ | All three variants apply: a self-reference hazard can manifest as a structural contradiction, a governance rule that contradicts its own enforcement mechanism, or a definition that rotates from valid to invalid across versions. |

✔ = variant applies · — = variant does not apply

---

## §4 — INPUT & OUTPUT SCHEMA

Scope: Defines the canonical structure of all inputs consumed by MPTE and all outputs produced by MPTE.
Purpose: Ensure deterministic, reproducible, audit-stable meta-diagnostic behavior across versions, operators, and environments.

All schemas in this section are binding. All MPTE implementations must conform exactly to these field definitions, serialization rules, and validation constraints.

### §4.1 — Input Schema (PDE Findings Register Ingestion)

MPTE ingests PDE Findings Register entries. Each PDE finding is treated as an atomic diagnostic unit. The following fields are mandatory for ingestion:

**4.1.1 — `finding_id`** — Type: String. Unique identifier assigned by PDE to each finding. Constraints: must be globally unique within the Findings Register; must be stable across serialization; must not be null or empty.

**4.1.2 — `domain`** — Type: Enum (one of PDE's 12 domains). The PDE domain in which the finding was classified. Constraints: must match PDE §2 domain taxonomy exactly; must not be inferred or altered by MPTE; must be validated against PDE version.

**4.1.3 — `variant`** — Type: Enum (one of PDE's 5 variants). The PDE variant used to generate the finding. Constraints: must match PDE §3 variant taxonomy; must not be altered by MPTE.

**4.1.4 — `channel`** — Type: Enum (Presence | Absence). The PDE channel through which the finding was detected. Constraints: must be exactly one of the two PDE channels; must not be inferred or altered.

**4.1.5 — `severity`** — Type: Enum (LOW | MEDIUM | HIGH | CRITICAL). The PDE severity assigned to the finding. Constraints: must match PDE severity model; MPTE must not modify this value.

**4.1.6 — `finding_summary`** — Type: String. Human-readable summary of the finding. Constraints: must be non-empty; must be canonicalized before hashing; must be analyzed by MPTE for definitional and taxonomic consistency.

**4.1.7 — `possible_cause`** — Type: String or Null. PDE's hypothesized cause of the finding. Constraints: optional in PDE; if present, must be analyzed by MPTE; must be canonicalized before hashing. *(An optional field — see §0.3 for its Absence Channel scoping.)*

**4.1.8 — `resolution_status`** — Type: Enum. PDE's resolution status (e.g., RESOLVED_FIXED, WONT_FIX, ACCEPTED_RISK, etc.). Constraints: must match PDE §7–§8 taxonomy; must be validated by MPTE Governance Variant.

**4.1.9 — `parent_finding_id`** — Type: String or Null. Identifier of the finding from which this finding emerged. Constraints: must be null for original findings; must be validated for causal chain integrity. *(An optional field — see §0.3.)*

**4.1.10 — `conflicts_with`** — Type: String or Null. Identifier of a finding that contradicts this finding. Constraints: must be validated for structural consistency; must be included in collision analysis.

**4.1.11 — `finding_hash`** — Type: String (SHA-256 hex digest). Canonical hash of the PDE finding. Constraints: must match PDE §5.6 canonicalization rules; MPTE must verify hash integrity before processing.

**4.1.12 — `pde_version`** — Type: String. PDE version that produced the finding. Constraints: must match PDE version declared in scan metadata; must be validated by MPTE Temporal Variant.

**4.1.13 — `scan_metadata`** — Type: Object. PDE scan metadata (profile, operator, timestamp, etc.). Constraints: must be present for governance validation; must be canonicalized before hashing.

### §4.2 — Input Validation Rules *(amended v1.1)*

Before MPTE processes any finding:

**4.2.1 — Hash Integrity Check** — Recompute SHA-256 digest of canonical serialization. Compare to `finding_hash`. If mismatch → `MPTE-IV-01: HASH_INTEGRITY_FAILURE (CRITICAL)`.

**4.2.2 — Domain Validation** — Validate domain against PDE §2. If invalid → `MPTE-IV-02: INVALID_DOMAIN (HIGH)`.

**4.2.3 — Variant Validation** — Validate variant against PDE §3. If invalid → `MPTE-IV-03: INVALID_VARIANT (HIGH)`.

**4.2.4 — Resolution Status Validation** — Validate `resolution_status` against PDE §7–§8. If invalid → `MPTE-IV-04: INVALID_RESOLUTION_STATUS (HIGH)`.

**4.2.5 — Version Validation** — Validate `pde_version` against scan metadata. If mismatch → `MPTE-IV-05: VERSION_CONFLICT (MEDIUM)`.

**4.2.6 — Causal Chain Validation** — Validate `parent_finding_id` and `conflicts_with`. If inconsistent → `MPTE-IV-06: CAUSAL_CHAIN_INCONSISTENCY (MEDIUM)`.

**§4.2.7 — Input Source Validation** *(new v1.1)*
Before processing any input, MPTE validates that the input originates from a PDE v0.5 (or declared compatible version) diagnostic run. Validation checks:
1. `pde_version` field is present and matches a recognized PDE version string pattern (`^0\.[0-9]+|[1-9][0-9]*\.[0-9]+$`)
2. `scan_metadata.instrument` field declares `PDE` as the producing instrument
3. `finding_hash` was computed using PDE §5.6 canonicalization rules (declarative check — hash format validation only; content recomputation requires PDE §1 definitions)

If input source validation fails → `MPTE-IV-07: INVALID_INPUT_SOURCE (HIGH)`. MPTE halts. Operator must confirm whether to proceed with degraded confidence. If the Architect authorizes proceed: all outputs carry automatic `[?]` tag on source provenance. *(Resolves SAR-07.)*

### §4.3 — Output Schema (Meta-Findings Register)

MPTE outputs a Meta-Findings Register, structurally parallel to PDE's Findings Register but operating at the meta-diagnostic level. Each meta-finding is atomic.

**§4.3.1 — `meta_finding_id`** *(amended v1.1)*

Format: `MPTE-[version]-[domain_code]-[variant_code]-[hash_prefix]`

**Domain Code Encoding Table:** *(Resolves SAR-04)*

| Meta-Domain | domain_code |
|-------------|-------------|
| Definition Fracture | DF |
| Taxonomy Drift | TD |
| Scope Collision | SC |
| Intent-Form Mismatch | IF |
| Meta-Loophole | ML |
| Recursive Blind Spot | RB |
| Semantic Slippage | SS |
| Governance Misfit | GM |
| Temporal Rot | TR |
| Instrument-Artifact Mismatch | IA |
| Interaction Latency | IL |
| Self-Reference Hazard | SH |

**Variant Code Encoding Table:**

| Meta-Variant | variant_code |
|-------------|-------------|
| Structural | S |
| Governance | G |
| Temporal | T |

**hash_prefix:** First 8 characters of the `meta_finding_hash` (lowercase hex).

**Example:** `MPTE-1.2-DF-S-7f2c4e91`

**4.3.2 — `parent_finding_id`** — Type: String. The PDE finding from which this meta-finding was derived. Constraints: must not be null; must reference a valid PDE finding.

**4.3.3 — `meta_domain`** — Type: Enum (one of MPTE's 12 meta-domains). Constraints: must match MPTE §2 taxonomy exactly.

**4.3.4 — `meta_variant`** — Type: Enum (Structural | Governance | Temporal). The analytic lens used to generate the meta-finding.

**4.3.5 — `meta_depth`** — Type: Integer. Recursion depth of the meta-finding. Constraints: must be ≥ 0; must not exceed `max_meta_depth`.

**4.3.6 — `meta_severity`** — Type: Enum (LOW | MEDIUM | HIGH | CRITICAL). Structural risk score assigned by MPTE. Constraints: must follow MPTE §7 severity model.

**4.3.7 — `meta_summary`** — Type: String. Human-readable summary of the meta-finding. Constraints: must be non-empty; must be canonicalized before hashing.

**4.3.8 — `collision_set`** — Type: Array of Objects. All collisions detected during analysis. Each collision object includes: `collision_type` · `collision_description` · `implicated_terms` · `implicated_definitions` · `implicated_domains`.

**4.3.9 — `implicated_definitions`** — Type: Array of Strings. PDE §1 definitions implicated in the meta-finding.

**4.3.10 — `implicated_domains`** — Type: Array of Strings. PDE domains implicated in the meta-finding.

**§4.3.11 — `implicated_protocol_modules`** *(amended v1.1)*

Type: Array of Strings. Definition: Protocol v3.2 modules implicated in the meta-finding.

**Valid Module Registry (v1.1):** *(Resolves F-018)* The `implicated_protocol_modules` field must contain only values from the following registry. Values not in this registry are invalid and produce `MPTE-IV-08: INVALID_MODULE_REFERENCE (MEDIUM)`.

```
MCP v1.3 | CCF v1.2 | AID v1.0 | FMI v0.2 | AMP v1.1 | MIC v1.1
MAD v0.3 | EVC v1.2 | ICG v0.3 | ACE v0.2 | ACG v1.1 | MPP v0.2
EMT v1.3 | DAES v0.2 | ASD v1.2 | ATP v1.1 | ODS v0.3 | CHP v1.2
ACT v0.3 | MDOP v0.3 | ESM v0.2 | EHG v0.2 | ABD v0.3 | CAR v1.1
PAI v1.2 | INIT v1.2
```

When MPTE v1.2 is adopted under future Protocol versions, the valid module registry must be updated at that version's changelog entry.

**4.3.12 — `resolution_recommendation`** — Type: String. Definition: MPTE's recommended corrective action. Constraints: must be one of: `REFINE_DEFINITION` · `REFINE_DOMAIN_BOUNDARY` · `REFINE_VARIANT_SEMANTICS` · `ADD_GOVERNANCE_RULE` · `MODIFY_GOVERNANCE_RULE` · `ADD_TEMPORAL_QUALIFIER` · `ESCALATE_TO_PDE` · `ESCALATE_TO_GOVERNANCE` · `ACCEPTED_RISK_META`. *(Reviewed under F-015 — already constrained to this 9-value enum; the free-text hash-instability concern was a false finding. No change required; finding closed.)*

**4.3.13 — `meta_finding_hash`** — Type: String (SHA-256 hex digest). Canonical hash of the meta-finding. Constraints: must follow §4.4 canonicalization rules.

### §4.4 — Canonical Serialization Rules

All meta-findings must be serialized using: UTF-8 encoding · LF newline normalization · no BOM · no trailing whitespace · stable field order · stable key names · stable value formatting · deterministic array ordering.

Field order is fixed: `meta_finding_id` · `parent_finding_id` · `meta_domain` · `meta_variant` · `meta_depth` · `meta_severity` · `meta_summary` · `collision_set` · `implicated_definitions` · `implicated_domains` · `implicated_protocol_modules` · `resolution_recommendation` · `meta_finding_hash` (computed last).

### §4.5 — Meta-Finding Hashing Rules

**4.5.1 — Hash Algorithm:** SHA-256, hex-encoded.
**4.5.2 — Hash Input:** Canonical serialization of all fields except `meta_finding_hash`.
**4.5.3 — Hash Stability Requirements:** identical inputs must produce identical hashes; hash must be stable across environments; hash must be stable across versions unless field definitions change.

### §4.6 — Meta-Chain Structure

Meta-findings form a meta-chain: `PDE Finding → Meta-Finding (depth 0) → Meta-Finding (depth 1) → …`

Constraints: chains must not exceed `max_meta_depth`; cycles are prohibited; self-reference hazards must be flagged.

---

## §5 — BRANCHING ENGINE

Scope: Defines the complete operational algorithm MPTE uses to generate meta-findings from PDE findings, including recursion rules, collision extraction, fracture detection, variant application, channel behavior, and chain construction.
Purpose: Provide a deterministic, reproducible, adversarially-robust mechanism for expanding each PDE finding into a branching tree of meta-findings.

The Branching Engine is the core operational module of MPTE. All meta-diagnostic behavior originates here.

### §5.1 — Architectural Overview

The Branching Engine performs a multi-stage, multi-variant, dual-channel, recursive analysis of each PDE finding. The engine consists of nine layers, run in strict sequence — no layer may be skipped or reordered:

1. Ingestion Layer (§5.2)
2. Collision Extraction Layer (§5.3)
3. Fracture Detection Layer (§5.4)
4. Variant Application Layer (§5.5)
5. Channel Application Layer (§5.6)
6. Meta-Finding Synthesis Layer (§5.7)
7. Recursive Expansion Layer (§5.8)
8. Meta-Chain Construction Layer (§5.9)
9. Termination Layer (§5.10)

Each layer is deterministic (per the behavioral-intent standard of §0.5). Each layer must complete before the next begins. *(This nine-step enumeration reconciles v1.0's architectural overview with the four-stage diagram in §6.3, which showed only Collision Engine → Fracture Engine → Variant Application as a compressed view of steps 2–4 above; §6.3 below now shows the full nine-step pipeline. Resolves SAR-03.)*

### §5.1-A — Maximum Branching Factor *(new v1.1)*

The Branching Engine imposes a tractability ceiling to prevent meta-finding explosion. *(Resolves F-002.)*

**Maximum Branching Factor (MBF) = 8** meta-findings per PDE finding per depth level.

If the standard branching pipeline would generate more than 8 meta-findings for a single PDE finding at a single depth level, the following priority triage applies:

1. All CRITICAL and HIGH meta-findings are retained without truncation.
2. MEDIUM meta-findings are retained up to the MBF ceiling (after CRITICAL and HIGH are counted).
3. LOW meta-findings are truncated. A `MPTE-BE-03: BRANCHING_FACTOR_TRUNCATION` observation is logged identifying how many LOW meta-findings were not generated and which domains they were in.
4. If CRITICAL + HIGH alone exceed MBF: all are retained; the MBF ceiling is soft for CRITICAL/HIGH (safety trumps tractability); a `MPTE-BE-04: MBF_CEILING_EXCEEDED_CRITICAL` observation is logged.

**Tractability note:** For a 30-finding PDE scan, MBF = 8 produces a ceiling of 240 depth-0 meta-findings before recursion. At depth 1 (each of those potentially producing 8 more), the ceiling is 1,920. At depth 2: 15,360. MBF bounds the worst case but does not eliminate explosion at `max_meta_depth = 2` for large scans. Operators running MPTE on scans exceeding 15 PDE findings at full depth are advised to run depth-0 only unless CRITICAL findings require recursive expansion.

### §5.2 — Ingestion Layer *(amended v1.1)*

The Ingestion Layer loads a single PDE finding *F* and prepares it for structural analysis.

**Inputs:** PDE finding object (§4.1) · PDE definitions (§1) · PDE domain taxonomy (§2) · PDE variant taxonomy (§3) · PDE resolution taxonomy (§7–§8) · Protocol v3.2 governance rules.

**5.2.1 — Canonical Validation:** validate hash integrity, domain, variant, resolution status, and version. If any validation fails → `MPTE-BE-01: INGESTION_FAILURE (CRITICAL)`.

**Empty Register Termination (v1.1):** If the PDE Findings Register contains zero findings, MPTE executes the following termination path rather than entering the Branching Engine:
1. Log `MPTE-ERT-01: EMPTY_REGISTER` to the meta-findings register.
2. Generate one system-level observation: `meta_domain: Recursive Blind Spot | meta_variant: Structural | meta_severity: LOW | meta_summary: PDE scan produced zero findings. MPTE cannot generate meta-findings from an empty register. Possible causes: (a) the artifact is genuinely free of PDE-detectable issues, (b) PDE was applied with insufficient coverage, (c) an empty register was submitted by error. No structural conclusion can be drawn from this result without independent verification.`
3. Execute CDA with empty meta-findings set. Log CDA clean declaration (§8.9).
4. Generate MPTE output with zero meta-findings and the above observation.
5. Terminate. *(Resolves F-005.)*

**5.2.2 — Structural Decomposition:** extract `T_terms` (all definitional terms in `finding_summary`), `T_domains` (PDE domain), `T_variants` (PDE variant), `T_channels` (PDE channel), `T_resolution` (`resolution_status`), `T_cause` (`possible_cause`), `T_chain` (`parent_finding_id`, `conflicts_with`), `T_version` (`pde_version`).

**5.2.3 — Semantic Normalization:** lowercase normalization · punctuation stripping · variant-specific semantic normalization · domain-specific semantic normalization.

**§5.2.4 — Context Binding** *(amended v1.1)*

Bind the finding to: PDE §1 definitions · PDE §2 domain definitions · PDE §3 variant definitions · PDE §7–§8 resolution rules · Protocol v3.2 governance rules.

**Definition Snapshot Binding (v1.1):** At scan open, MPTE declares and locks the PDE §1 version it will use for all Definition Alignment checks (CE-01). This snapshot is recorded in scan metadata as `pde_definition_snapshot_version`. If the `pde_version` field in any finding differs from the declared snapshot version, `MPTE-IV-09: DEFINITION_SNAPSHOT_MISMATCH (HIGH)` is generated for that finding. CE-01 results for that finding carry automatic `[?]` tag. *(Resolves F-013.)*

### §5.3 — Collision Extraction Layer

The Collision Extraction Layer identifies all contradictions, inconsistencies, and incompatibilities between the finding and the diagnostic system. Collision types: Definition · Taxonomy · Variant · Governance · Temporal · Self-Reference.

**Operations:**
- **5.3.1 — Definition Collision Scan:** compare each term in `T_terms` to PDE §1 definitions. If mismatch → `{collision_type: DEFINITION, ...}`.
- **5.3.2 — Domain Collision Scan:** compare domain to PDE §2 domain boundaries. If mismatch → `{collision_type: TAXONOMY, ...}`.
- **5.3.3 — Variant Collision Scan:** compare variant to PDE §3 variant semantics. If mismatch → `{collision_type: VARIANT, ...}`.
- **5.3.4 — Governance Collision Scan:** compare `resolution_status` to PDE §7–§8 and Protocol v3.2. If mismatch → `{collision_type: GOVERNANCE, ...}`.
- **5.3.5 — Temporal Collision Scan:** compare `pde_version` to scan metadata. If mismatch → `{collision_type: TEMPORAL, ...}`.
- **5.3.6 — Self-Reference Collision Scan:** detect paradoxes or recursive contradictions. If detected → `{collision_type: SELF_REFERENCE, ...}`.

**Output:** `collision_set = [collision_1, collision_2, ...]`. Proceed to §5.4 whether empty or non-empty.

### §5.4 — Fracture Detection Layer

The Fracture Detection Layer identifies patterns of collisions that indicate deeper structural failures.

**Fracture Criteria:** a fracture exists if ≥2 collisions share the same definitional root, domain boundary, or governance rule; ≥3 collisions occur across different findings in the same diagnostic region; or any collision is self-referential.

**Operations:**
- **5.4.1 — Pattern Aggregation:** group collisions by definition, domain, variant, governance rule, temporal window, causal chain.
- **5.4.2 — Pattern Evaluation:** if any group meets fracture criteria → generate fracture object `{fracture_type, fracture_description, implicated_elements}`.
- **5.4.3 — Fracture Severity Assignment:** fractures automatically elevate meta-severity: Self-Reference Fracture → CRITICAL · Governance Fracture → HIGH · Definition Fracture → HIGH · Taxonomy Fracture → MEDIUM · Variant Fracture → MEDIUM · Temporal Fracture → MEDIUM.

### §5.5 — Variant Application Layer

The Variant Application Layer applies the Structural, Governance, and Temporal meta-variants to the collision and fracture sets.

- **5.5.1 — Structural Variant Application:** analyze definitions, domain boundaries, variant semantics, causal chains, classification logic.
- **5.5.2 — Governance Variant Application:** analyze escalation rules, resolution statuses, certification rules, operator authority, governance module conflicts.
- **5.5.3 — Temporal Variant Application:** analyze version alignment, expiration rules, threshold drift, definition rot.

Each variant produces variant-specific meta-observations.

### §5.6 — Channel Application Layer

The Channel Application Layer applies Presence and Absence channels to each variant-specific observation (Absence Channel scoped to mandatory fields per §0.3). Presence Channel flags structural elements that should not be present; Absence Channel flags structural elements that should be present but are missing. Each observation becomes a `presence_observation` or `absence_observation`, both fed into §5.7.

### §5.7 — Meta-Finding Synthesis Layer

This layer converts collisions, fractures, and variant-channel observations into atomic meta-findings.

- **5.7.1 — Meta-Domain Assignment:** each observation is mapped to one of the 12 meta-domains (§2).
- **5.7.2 — Meta-Severity Assignment:** severity determined by collision type, fracture type, variant type, channel type, governance implications, temporal implications (full rules at §7).
- **5.7.3 — Meta-Finding Construction:** construct meta-finding object with all fields defined in §4.3.
- **5.7.4 — Canonical Serialization:** serialize meta-finding per §4.4.
- **5.7.5 — Hash Generation:** compute `meta_finding_hash`.

### §5.8 — Recursive Expansion Layer

The Recursive Expansion Layer applies the Branching Engine to each meta-finding up to `max_meta_depth`.

**§5.8.1 — Depth Check** *(amended v1.1)*

If `meta_depth >= max_meta_depth` → terminate recursion for this branch.

**Boundary Behavior (v1.1):** When the depth check fires on a meta-finding that would generate additional meta-findings under the standard branching rules, MPTE does not silently discard the potential depth-boundary candidates. Instead:
1. Each candidate that would be generated is identified by its prospective meta-domain and meta-variant.
2. A `MPTE-BE-05: DEPTH_BOUNDARY_CANDIDATE` observation is logged for each, containing: `prospective_meta_domain`, `prospective_meta_variant`, `prospective_meta_severity_estimate` (using the severity rules in §7 applied to the parent meta-finding's collision type).
3. The observation is added to the boundary log, not the meta-findings register.
4. The boundary log is included in the MPTE output package for operator review.

This ensures that the recursion boundary produces a visible, auditable record of what was not generated, rather than a silent truncation. *(Resolves F-010.)*

**5.8.2 — Recursive Ingestion:** treat meta-finding as input to §5.2.
**5.8.3 — Recursive Collision Extraction:** apply §5.3 to meta-finding.
**5.8.4 — Recursive Fracture Detection:** apply §5.4 to meta-finding.
**5.8.5 — Recursive Variant Application:** apply §5.5 to meta-finding.
**5.8.6 — Recursive Channel Application:** apply §5.6 to meta-finding.
**5.8.7 — Recursive Meta-Finding Synthesis:** apply §5.7 to meta-finding.

### §5.9 — Meta-Chain Construction Layer

Constructs the full lineage of meta-findings.

- **5.9.1 — Parent Binding:** each meta-finding binds to the PDE finding (depth 0) or the previous meta-finding (depth ≥1).
- **5.9.2 — Chain Ordering:** chains must be acyclic, depth-ordered, hash-stable.
- **5.9.3 — Chain Integrity Verification:** verify no cycles, no missing parents, no hash mismatches, no domain drift across chain.

### §5.10 — Termination Layer

The Branching Engine terminates when all meta-findings at all depths have been generated, all chains have been validated, and no further collisions or fractures can be derived. If termination conditions are not met → `MPTE-BE-02: NON_TERMINATING_RECURSION (CRITICAL)`.

**Non-Determinism Declaration protocol (v1.1):** because Meta-Determinism (§0.5) is a behavioral intent rather than a guarantee, the Termination Layer's output must be accompanied by a declaration of what was actually observed at termination — not an assertion that the same PDE finding would always terminate identically. Any termination is logged with the exact meta-finding count, chain depth reached, and MBF triggers fired, so that a subsequent independent re-scan (per §10.9) has a concrete basis for comparison rather than a bare "determinism assumed" claim. *(Resolves F-001 at the point of observable output, complementing the design-level declaration in §0.5.)*

---

## §6 — COLLISION ENGINE + FRACTURE ENGINE

Scope: Defines the operational behavior, detection rules, classification logic, and structural guarantees of the Collision Engine and Fracture Engine.
Purpose: Provide deterministic, adversarially-robust mechanisms for identifying contradictions (collisions) and systemic structural failures (fractures) within PDE findings, definitions, taxonomies, and governance rules.

The Collision Engine and Fracture Engine form the structural core of MPTE. All meta-diagnostic reasoning originates from these two engines.

### §6.1 — Collision Engine (CE)

**§6.1.1 — Purpose:** The Collision Engine identifies atomic contradictions between PDE findings and: PDE definitions · PDE domain taxonomy · PDE variant semantics · PDE resolution rules · Protocol v3.2 governance rules · PDE version metadata · themselves (self-reference contradictions). A collision is a single, discrete incompatibility. A fracture is a pattern of collisions (§6.2).

**§6.1.2 — Collision Types:** the Collision Engine recognizes six canonical collision types:
1. **Definition Collision (DC)** — a term in the finding contradicts PDE §1 definitions.
2. **Taxonomy Collision (TC)** — the domain assignment contradicts PDE §2 domain boundaries.
3. **Variant Collision (VC)** — the variant assignment contradicts PDE §3 semantics.
4. **Governance Collision (GC)** — the resolution status or escalation behavior contradicts PDE §7–§8 or Protocol v3.2.
5. **Temporal Collision (TeC)** — the finding's version metadata contradicts PDE versioning or expiration rules.
6. **Self-Reference Collision (SRC)** — the finding contradicts itself or creates a recursive paradox.

Each collision type is atomic and must be represented as a standalone collision object.

**§6.1.3 — Collision Object Schema:**

```
collision = {
    collision_type: <enum>,
    collision_description: <string>,
    implicated_terms: <array>,
    implicated_definitions: <array>,
    implicated_domains: <array>,
    implicated_variants: <array>,
    implicated_governance_rules: <array>,
    implicated_versions: <array>,
    collision_hash: <sha256>
}
```
All fields must be present. No field may be null unless explicitly permitted.

**§6.1.4 — Collision Detection Rules** *(amended v1.1)*

**Rule CE-01 — Definition Alignment Rule** *(amended v1.1)*
For each term in `finding_summary` and `possible_cause`: compare against **PDE §1 definitions** (per the declared `pde_definition_snapshot_version` from §5.2.4).

**Definition Authority Rule:** When a term appears in both PDE §1 and MPTE §1 with compatible but non-identical definitions, PDE §1 is authoritative for all CE-01 collision detection. MPTE §1 definitions govern only MPTE-internal terms — terms introduced by MPTE that do not appear in PDE §1. If a term appears in PDE §1, the PDE definition governs regardless of whether MPTE §1 also defines it. *(Resolves F-008.)*

Examples: "Loophole" used without intent qualifier · "Risk" used as a synonym for "vulnerability" · "Gap" used to describe intentional omission.

**Rule CE-02 — Domain Boundary Rule:** compare domain to PDE §2 domain definitions. If domain assignment violates domain scope → Taxonomy Collision. Examples: a structural omission classified as a Loophole; a governance failure classified as a Gap; a semantic drift issue classified as a Vulnerability.

**Rule CE-03 — Variant Semantics Rule:** compare variant to PDE §3 variant semantics. If variant does not match the linguistic or conceptual depth of the finding → Variant Collision. Examples: a technical finding classified under a conceptual variant; a strategic finding classified under a formal variant.

**Rule CE-04 — Governance Consistency Rule:** compare `resolution_status` and severity to PDE §7–§8 escalation rules, Protocol v3.2 governance rules, MCP v1.3 conflict resolution, and CCF v1.2 falsification conditions. If governance behavior contradicts rules → Governance Collision. Examples: CRITICAL finding marked WONT_FIX without escalation; ACCEPTED_RISK applied without peer review; missing operator signature at SOVEREIGN tier.

**Rule CE-05 — Temporal Alignment Rule:** compare `pde_version` and scan metadata to the version compatibility table, expiration rules, and hash-change triggers. If versioning is inconsistent → Temporal Collision. Examples: finding produced by PDE v0.4 but marked as v0.5; expired certification treated as valid.

**Rule CE-06 — Self-Reference Rule:** detect contradictions where a definition invalidates itself, a rule contradicts its enforcement mechanism, a finding contradicts its own causal chain, or a finding's logic collapses under recursion. If detected → Self-Reference Collision. Examples: a finding that claims its own domain is undefined; a resolution status that contradicts its own criteria.

**§6.1.5 — Collision Hashing:** each collision must be canonically serialized, hashed using SHA-256, and stored in `collision_hash`. Collisions must be hash-stable across environments.

**§6.1.6 — Collision Set:** the Collision Engine outputs `collision_set = [collision_1, collision_2, ...]`. If empty → proceed to Fracture Engine with empty set. If non-empty → proceed with populated set.

### §6.2 — Fracture Engine (FE)

**§6.2.1 — Purpose:** The Fracture Engine identifies systemic structural failures by detecting patterns of collisions. A fracture is not a single contradiction — it is a pattern of contradictions that indicates deeper instability.

**§6.2.2 — Fracture Types:** the Fracture Engine recognizes six canonical fracture types:
1. **Definition Fracture (DFR)** — multiple Definition Collisions sharing the same definitional root.
2. **Taxonomy Fracture (TFR)** — multiple Taxonomy Collisions indicating domain boundary instability.
3. **Variant Fracture (VFR)** — multiple Variant Collisions indicating variant semantics drift.
4. **Governance Fracture (GFR)** — multiple Governance Collisions indicating governance rule instability.
5. **Temporal Fracture (TeFR)** — multiple Temporal Collisions indicating versioning instability.
6. **Self-Reference Fracture (SRFR)** — any Self-Reference Collision automatically escalates to a fracture.

**§6.2.3 — Fracture Object Schema:**

```
fracture = {
    fracture_type: <enum>,
    fracture_description: <string>,
    implicated_collisions: <array>,
    implicated_definitions: <array>,
    implicated_domains: <array>,
    implicated_variants: <array>,
    implicated_governance_rules: <array>,
    implicated_versions: <array>,
    fracture_hash: <sha256>
}
```

**§6.2.4 — Fracture Detection Rules:** a fracture exists if any of the following conditions are met:
- **FE-01 — Repetition Rule:** ≥2 collisions share the same definition, domain boundary, variant semantics, governance rule, or temporal window.
- **FE-02 — Cross-Finding Rule:** ≥3 collisions occur across different findings in the same diagnostic region (PDE domain, PDE variant, artifact section, causal chain, governance rule, temporal window).
- **FE-03 — Self-Reference Rule:** any Self-Reference Collision → automatic fracture.
- **FE-04 — Governance Rule:** any Governance Collision involving a CRITICAL finding → automatic fracture.
- **FE-05 — Temporal Rule:** any Temporal Collision involving expired certification, version mismatch, or hash-change mismatch → fracture.
- **FE-06 — Multi-Type Rule:** ≥2 different collision types occur in the same diagnostic region → fracture.

**§6.2.5 — Fracture Severity Assignment:**

| Fracture Type | Severity |
|---|---|
| Self-Reference Fracture | CRITICAL |
| Governance Fracture | HIGH |
| Definition Fracture | HIGH |
| Taxonomy Fracture | MEDIUM |
| Variant Fracture | MEDIUM |
| Temporal Fracture | MEDIUM |

Severity may be elevated by cross-domain amplification, governance implications, or temporal implications. Severity may never be reduced.

**§6.2.6 — Fracture Hashing:** each fracture must be canonically serialized, hashed using SHA-256, and stored in `fracture_hash`. Fractures must be hash-stable across environments.

### §6.3 — Collision–Fracture Pipeline *(diagram reconciled, resolves SAR-03)*

The full nine-step Branching Engine pipeline (§5.1), shown here in its collision/fracture-centered view:

```
PDE Finding
    ↓
Ingestion Layer (§5.2)
    ↓
Collision Engine (§5.3 / §6.1) → collision_set
    ↓
Fracture Engine (§5.4 / §6.2) → fracture_set
    ↓
Variant Application Layer (§5.5)
    ↓
Channel Application Layer (§5.6)
    ↓
Meta-Finding Synthesis Layer (§5.7)
    ↓
Recursive Expansion Layer (§5.8)
    ↓
Meta-Chain Construction Layer (§5.9)
    ↓
Termination Layer (§5.10)
```

No step may be skipped. No step may be reordered. *(The earlier four-stage compressed diagram — Collision Engine → Fracture Engine → Variant Application — was a simplified view of steps 3–5 above; both views describe the same pipeline, now shown consistently at full resolution.)*

---

## §7 — META-SEVERITY MODEL

Scope: Defines the structural risk model used to assign severity levels to MPTE meta-findings.
Purpose: Provide a deterministic, adversarially-robust, governance-aligned scoring system for evaluating the structural impact of meta-level failures.

The MPTE severity model is independent of PDE's artifact-level severity model. PDE severity measures artifact risk. MPTE severity measures structural diagnostic risk. A CRITICAL meta-finding does not imply a CRITICAL artifact flaw. It implies a CRITICAL flaw in the diagnostic system that could hide or distort artifact-level truth.

### §7.1 — Meta-Severity Levels

MPTE defines four severity levels, each representing a distinct class of structural risk.

**§7.1.1 — CRITICAL (Structural Catastrophe)**

**Definition:** A structural failure that can hide CRITICAL PDE findings; neutralize escalation rules; invalidate domain boundaries; collapse definitional integrity; create recursive paradoxes; undermine certification integrity; produce false CLEAN states; cause systemic diagnostic blindness.

**Criteria:** a meta-finding is CRITICAL if any of the following conditions are met: Self-Reference Fracture (automatic CRITICAL) · Governance Fracture involving CRITICAL PDE findings · Definition Fracture that collapses a PDE domain · Taxonomy Drift that invalidates domain boundaries · Temporal Rot that invalidates certification or versioning · Meta-Loophole enabling bypass of escalation or certification · Interaction Latency that hides multi-domain CRITICAL risk.

**Impact:** CRITICAL meta-findings indicate system-level diagnostic failure.

**Required Action:** Immediate escalation to governance via the Governance Summary protocol (§9.10). Mandatory PDE re-scan after correction — advisory only, requiring explicit Architect authorization per §1.20's Indirect Interference Rule. Mandatory MPTE re-scan after correction. **Certification suspension recommendation, routed per §11.3 Governance Rule GL-4** *(amended v1.1 — the prior wording, "certification suspension if applicable," stated as if MPTE directly enforced suspension; this is now explicitly bounded as an advisory recommendation requiring Architect authorization, per the asymmetric-authority declaration at §11.3. See the Fusion Note.)*.

**§7.1.2 — HIGH (Structural Instability)**

**Definition:** A structural failure that misclassifies findings; misprioritizes severity; distorts domain boundaries; undermines variant semantics; weakens governance enforcement; introduces systemic ambiguity.

**Criteria:** a meta-finding is HIGH if: Governance Collision involving HIGH or CRITICAL PDE findings · Definition Fracture affecting multiple findings · Taxonomy Fracture across diagnostic regions · Variant Fracture affecting classification logic · Temporal Fracture affecting version alignment · Recursive Blind Spot affecting domain coverage.

**Impact:** HIGH meta-findings indicate structural instability that can distort diagnostic truth.

**Required Action:** Governance review required (§9.10). PDE re-scan recommended (advisory, per §1.20). MPTE re-scan required after correction.

**§7.1.3 — MEDIUM (Structural Weakness)**

**Definition:** A structural weakness that increases diagnostic noise; reduces clarity; introduces ambiguity; weakens variant precision; creates minor governance inconsistencies.

**Criteria:** a meta-finding is MEDIUM if: Definition Collision without fracture · Taxonomy Collision without boundary collapse · Variant Collision without semantic drift · Temporal Collision without version conflict · Governance Collision involving LOW/MEDIUM PDE findings · Semantic Slippage affecting clarity but not correctness.

**Impact:** MEDIUM meta-findings indicate non-catastrophic structural drift.

**Required Action:** Local correction, per §9.10's MEDIUM routing path. PDE re-scan optional. MPTE re-scan optional.

**§7.1.4 — LOW (Structural Cosmetic Issue)**

**Definition:** A minor structural issue that does not affect correctness, governance, domain boundaries, or variant semantics.

**Criteria:** a meta-finding is LOW if: minor semantic ambiguity · minor definitional omission · minor variant inconsistency · minor temporal omission · minor governance metadata omission · minor classification ambiguity without impact.

**Impact:** LOW meta-findings indicate cosmetic or stylistic issues.

**Required Action:** Correction optional. No re-scan required.

### §7.2 — Meta-Severity Assignment Rules

MPTE assigns severity using a deterministic rule set.

**Rule MS-01 — Collision-Driven Severity:** Self-Reference Collision → CRITICAL · Governance Collision → HIGH · Definition/Taxonomy/Variant/Temporal Collision → MEDIUM.

**Rule MS-02 — Fracture-Driven Severity:** Self-Reference Fracture → CRITICAL · Governance Fracture → HIGH · Definition Fracture → HIGH · Taxonomy/Variant/Temporal Fracture → MEDIUM.

**Rule MS-03 — Variant-Driven Severity:** Governance Variant → +1 level · Temporal Variant → +1 level · Structural Variant → no elevation. Severity cannot exceed CRITICAL.

**Rule MS-04 — Channel-Driven Severity:** Presence Channel → severity unchanged. Absence Channel → severity elevated if omission hides structural truth (MEDIUM → HIGH · HIGH → CRITICAL · LOW → MEDIUM). *(Absence Channel elevation applies only to mandatory-field omissions per §0.3 — an `OPTIONAL_ABSENCE` observation on an optional field does not itself elevate severity.)*

**Rule MS-05 — Interaction-Driven Severity:** if multiple meta-findings interact in the same diagnostic region: 2 MEDIUM → HIGH · 3 MEDIUM → CRITICAL · 2 HIGH → CRITICAL · 1 CRITICAL → region escalated to CRITICAL. *(This severity-elevation math is distinct from, and computed independently of, the Amplification Score in §8.5–§8.6 and the Systemic Amplification Index in §8.3-A — see the Fusion Note on the AS/SAI naming resolution.)*

**Rule MS-06 — Governance-Driven Severity:** if a meta-finding affects escalation rules, certification rules, operator authority, or conflict resolution → HIGH. If it affects falsification conditions → CRITICAL.

**Rule MS-07 — Temporal-Driven Severity:** if a meta-finding affects version alignment → MEDIUM. Expiration rules → HIGH. Hash-change triggers → HIGH. Certification validity → CRITICAL.

**Rule MS-08 — Severity Monotonicity:** severity may be elevated by variant, channel, interaction, governance, or temporal implications. Severity may never be reduced.

### §7.3 — Meta-Severity Output Requirements

Each meta-finding must include: `meta_severity` · justification block · implicated rules · implicated definitions · implicated domains · implicated governance modules · elevation path (if severity was elevated).

---

## §8 — CROSS-DOMAIN AMPLIFICATION

Scope: Defines the meta-level synthesis engine responsible for detecting, evaluating, and elevating structural interactions between meta-findings across diagnostic regions.
Purpose: Identify systemic structural failures that emerge only when multiple meta-findings interact, compound, or reinforce each other across domains, variants, channels, governance rules, or temporal windows.

Cross-Domain Amplification (CDA) is the meta-equivalent of PDE's cross-domain synthesis (§19), but operates on meta-findings, not artifact findings. CDA detects: structural cascades · definitional collapse · taxonomy-level instability · governance-level failure chains · temporal degradation patterns · recursive amplification loops · multi-domain structural drift · systemic diagnostic blindness. CDA is the highest-order reasoning layer in MPTE.

### §8.1 — Architectural Overview

CDA operates on the complete set of meta-findings produced by the Branching Engine (§5), including all recursion depths. CDA performs: Meta-Region Construction · Interaction Detection · Interaction Classification · Amplification Scoring (§8.5) · Systemic Amplification Index scoring (§8.3-A) · Severity Elevation · Systemic Risk Synthesis · Governance Routing · Clean Declaration where applicable (§8.9). CDA is deterministic (per §0.5's behavioral-intent standard) and must run after all meta-findings have been generated.

### §8.2 — Meta-Region Construction

A meta-region is a conceptual grouping of meta-findings that share structural, definitional, taxonomic, governance, or temporal relationships. Meta-regions include: Domain Region (same PDE domain) · Variant Region (same PDE variant) · Definition Region (same PDE §1 definition) · Governance Region (same governance rule) · Temporal Region (same version, expiration rule, or temporal window) · Causal Region (same causal chain) · Structural Region (same collision or fracture type) · Meta-Chain Region (same recursive lineage). Each meta-finding may belong to multiple meta-regions.

### §8.3 — Interaction Detection

CDA identifies interactions between meta-findings within and across meta-regions. An interaction exists if two or more meta-findings share a meta-region; the structural implications of one reinforce or exacerbate another; the absence of required structural elements compounds risk; or the presence of conflicting structural elements creates instability.

CDA detects four classes of interactions:
1. **Reinforcing Interaction (RI)** — two meta-findings strengthen each other's structural implications.
2. **Compounding Interaction (CI)** — two meta-findings combine to produce a structural failure greater than the sum of their parts.
3. **Contradictory Interaction (XI)** — two meta-findings contradict each other, indicating definitional or governance instability.
4. **Cascading Interaction (CSI)** — a chain of meta-findings produces a multi-stage structural failure.

**§8.4 — Interaction Classification Rules**

CDA classifies interactions using deterministic rules.

**Rule CDA-01 — Reinforcing Interaction Rule:** two meta-findings reinforce each other if they share the same meta-domain, collision type, fracture type, or definitional root.

**Rule CDA-02 — Compounding Interaction Rule:** two meta-findings compound each other if they belong to different meta-domains but their structural implications increase overall risk. Examples: Definition Fracture + Governance Misfit · Taxonomy Drift + Temporal Rot · Semantic Slippage + Scope Collision.

**Rule CDA-03 — Contradictory Interaction Rule:** two meta-findings contradict each other if they imply mutually exclusive structural states, incompatible domain boundaries, incompatible variant semantics, or incompatible governance rules. Contradictory interactions indicate structural incoherence.

**Rule CDA-04 — Cascading Interaction Rule:** a cascade exists if ≥3 meta-findings form a chain of structural dependencies, the output of one becomes the input condition for another, and the chain spans ≥2 meta-domains. Cascades indicate systemic structural failure.

### §8.5 — Amplification Score (AS)

CDA assigns an Amplification Score to each detected interaction. This is the severity-elevation-driving score referenced directly by §8.6 — it is distinct from the Systemic Amplification Index defined at §8.3-A, which is a supplementary, differently-computed systemic-signal metric. See the Fusion Note for why these are kept separate under different names.

**Amplification Score (AS) ∈ {0, 1, 2, 3, 4}:**
- **AS = 0 — No Interaction:** meta-findings are independent.
- **AS = 1 — Weak Interaction:** minor reinforcing or contradictory interaction.
- **AS = 2 — Moderate Interaction:** clear reinforcing or contradictory interaction.
- **AS = 3 — Strong Interaction:** compounding interaction across meta-domains.
- **AS = 4 — Critical Interaction:** cascading interaction across meta-domains.

The Amplification Score is used to elevate meta-severity per §8.6.

### §8.3-A — Systemic Amplification Index (SAI) *(new v1.1, renamed from v1.1's "Amplification Score" to resolve collision with §8.5 — see Fusion Note)*

Cross-Domain Amplification additionally produces a Systemic Amplification Index (SAI) for each diagnostic region where meta-finding interactions are detected. This supplements — it does not replace — the meta_severity field, the Interaction-Driven Severity rule (§7.2 MS-05), or the discrete Amplification Score (§8.5) used for per-interaction severity elevation (§8.6). *(Resolves SAR-05: the original finding that "Amplification Scoring [was] declared but not defined" was accurate as to this systemic-signal metric specifically, even though §8.5's per-interaction AS already existed.)*

**Systemic Amplification Index Formula:**

```
SAI = Σ(meta_severity_weight_i) × interaction_multiplier

meta_severity_weight:
  CRITICAL = 4
  HIGH     = 3
  MEDIUM   = 2
  LOW      = 1

interaction_multiplier:
  2 meta-findings in same region = 1.25
  3 meta-findings in same region = 1.50
  4+ meta-findings in same region = 2.00

SAI_max = uncapped (reports as computed)

SAI Interpretation Bands:
  0–4:   LOW SYSTEMIC AMPLIFICATION — individual meta-findings dominate; no systemic signal
  5–9:   MODERATE SYSTEMIC AMPLIFICATION — structural interaction present; governance review recommended
  10–19: HIGH SYSTEMIC AMPLIFICATION — systemic structural interaction; PDE re-scan recommended
         (advisory; requires Architect authorization per §1.20)
  20+:   CRITICAL SYSTEMIC AMPLIFICATION — systemic diagnostic failure; mandatory escalation
```

The Systemic Amplification Index is reported in the CDA output for each diagnostic region, alongside — never in place of — each meta-finding's `meta_severity` and the region's discrete Amplification Score (§8.5).

### §8.6 — Severity Elevation Rules

CDA elevates meta-severity based on the discrete Amplification Score (§8.5). Let S0 = original meta-severity; let AS = Amplification Score.

**Rule CDA-S1 (AS=1):** LOW → MEDIUM · MEDIUM → MEDIUM · HIGH → HIGH · CRITICAL → CRITICAL.
**Rule CDA-S2 (AS=2):** LOW → MEDIUM · MEDIUM → HIGH · HIGH → CRITICAL · CRITICAL → CRITICAL.
**Rule CDA-S3 (AS=3):** LOW → HIGH · MEDIUM → HIGH · HIGH → CRITICAL · CRITICAL → CRITICAL.
**Rule CDA-S4 (AS=4):** LOW → CRITICAL · MEDIUM → CRITICAL · HIGH → CRITICAL · CRITICAL → CRITICAL.

Severity may never be reduced.

### §8.7 — Systemic Risk Synthesis

CDA synthesizes systemic risk across all meta-regions. A Systemic Structural Failure (SSF) exists if: ≥3 meta-domains contain HIGH or CRITICAL meta-findings; ≥2 meta-domains contain fractures; ≥1 meta-domain contains a Self-Reference Fracture; or ≥1 cascade spans ≥3 meta-domains. SSF is the highest-order structural failure classification in MPTE.

SSF automatically triggers: CRITICAL systemic severity · governance escalation (§9.10) · PDE re-scan recommendation (advisory, §1.20) · MPTE re-scan · certification suspension recommendation (advisory, §11.3 GL-4).

### §8.8 — Governance Routing (CDA-triggered)

CDA routes systemic structural failures to Protocol v3.2 governance modules per the by-severity Governance Summary protocol at §9.10. The CDA-specific routing targets are:

**Rule CDA-G1 — CRITICAL Meta-Finding:** generates a Governance Summary (§9.10) for Architect review; the Architect determines whether MCP v1.3 is invoked.

**Rule CDA-G2 — Governance Fracture:** Governance Summary flags potential relevance to MCP v1.3 and CCF v1.2 for Architect routing decision.

**Rule CDA-G3 — Self-Reference Fracture:** Governance Summary flags potential relevance to MCP v1.3, CCF v1.2, and AID v1.0 for Architect routing decision.

**Rule CDA-G4 — Systemic Structural Failure:** Governance Summary flags potential relevance to MCP v1.3, CCF v1.2, AID v1.0, FMI v0.2, and certification authority (if applicable) for Architect routing decision.

*(Amended v1.1 — resolves F-017, MF-A: these rules previously read "Route to MCP v1.3" etc. as direct, automatic routing. MCP v1.3 is a conflict-resolution module for Protocol v3.2 in-session operations and cannot process structured MPTE output objects. All four rules now generate a Governance Summary for Architect review and decision, per the full protocol at §9.10, rather than routing raw meta-finding objects directly to a module that cannot consume them.)*

### §8.9 — CDA Clean Declaration *(new v1.1)*

When Cross-Domain Amplification executes and finds no interactions, it must produce an explicit Clean Declaration rather than producing no output. *(Resolves F-014.)*

```
CDA CLEAN DECLARATION
Scan: [engagement_id]
CDA Execution: CONFIRMED
Meta-findings evaluated: [N]
Diagnostic regions constructed: [N]
Interactions detected: 0
Amplification Score: 0
Systemic Amplification Index: 0
Result: NO SYSTEMIC STRUCTURAL INTERACTIONS DETECTED
This declaration confirms CDA executed fully and found no interactions.
It does not confirm the meta-findings are correct — only that they do not
interact to produce systemic amplification.
```

---

## §9 — INTEGRATION WITH PDE v0.5 + PROTOCOL v3.2

Scope: Defines the operational, structural, and governance-level integration points between MPTE v1.2, PDE v0.5, and Protocol v3.2.
Purpose: Ensure deterministic interoperability, governance compliance, and structural coherence across the diagnostic stack.

MPTE is a post-diagnostic meta-instrument. It does not replace PDE. It does not modify PDE findings. It does not alter artifact-level severity. It does not interfere with Protocol v3.2 gate behavior. MPTE extends the diagnostic stack by adding a meta-layer that evaluates the structural integrity of PDE's outputs, definitions, taxonomies, and governance rules.

### §9.1 — Position in the Diagnostic Pipeline

MPTE is positioned immediately after PDE in both pre-stack and post-stack flows.

**Pre-Stack Flow:** `Artifact → PDE v0.5 → MPTE v1.2 → FSVE v4.3 / CAL v1.1 → Governance`
**Post-Stack Flow:** `Revised Artifact → PDE v0.5 → MPTE v1.2 → Certification / Deployment`

*(SAR dropped from the optional-dependency flow per F-003 — it was declared but never activated as a live pipeline dependency in v1.0; it remains, however, the red-team instrument whose findings are recorded in the changelog above.)*

MPTE must never be invoked before PDE. MPTE must never operate on raw artifacts.

### §9.2 — PDE → MPTE Data Flow

MPTE consumes the following PDE outputs: Findings Register · domain assignments · variant assignments · severity scores · resolution statuses · causal chain metadata · cross-domain synthesis results · scan metadata · canonical hashes · version metadata. MPTE must validate all PDE outputs before analysis (§4.2). If any PDE output fails validation → `MPTE-INT-01: PDE_OUTPUT_INTEGRITY_FAILURE (CRITICAL)`.

### §9.3 — PDE Domain Integration

MPTE does not modify PDE's 12 domains. MPTE evaluates structural correctness of domain usage.

**Rule INT-D1 — Domain Stability Rule:** MPTE must verify that PDE domain assignments match PDE §2 definitions.
**Rule INT-D2 — Domain Boundary Rule:** MPTE must detect domain boundary violations (Scope Collision).
**Rule INT-D3 — Domain Drift Rule:** MPTE must detect domain semantics drift across findings (Taxonomy Drift).
**Rule INT-D4 — Domain Collapse Rule:** if MPTE detects a Definition Fracture or Taxonomy Fracture that collapses a PDE domain → CRITICAL meta-finding + governance escalation (§9.10).

### §9.4 — PDE Variant Integration

MPTE does not modify PDE's 5 variants. MPTE evaluates variant semantics stability.

**Rule INT-V1 — Variant Alignment Rule:** MPTE must validate variant usage against PDE §3 semantics.
**Rule INT-V2 — Variant Drift Rule:** MPTE must detect variant semantics drift across findings.
**Rule INT-V3 — Variant Boundary Rule:** MPTE must detect variant misalignment with domain semantics.
**Rule INT-V4 — Variant Collapse Rule:** if variant semantics collapse → HIGH meta-finding.

### §9.5 — PDE Resolution Integration

MPTE evaluates the structural correctness of PDE resolution statuses.

**Rule INT-R1 — Resolution Alignment Rule:** MPTE must validate `resolution_status` against PDE §7–§8.
**Rule INT-R2 — Escalation Rule:** if a CRITICAL PDE finding is marked WONT_FIX or ACCEPTED_RISK without escalation → Governance Collision → HIGH meta-finding.
**Rule INT-R3 — Certification Rule:** if `resolution_status` contradicts certification rules → Governance Fracture → HIGH meta-finding.
**Rule INT-R4 — Resolution Drift Rule:** repeated misuse of resolution statuses → Intent–Form Mismatch → MEDIUM/HIGH meta-finding.

### §9.6 — PDE Severity Integration

MPTE does not modify PDE severity. MPTE evaluates whether PDE severity is structurally consistent.

**Rule INT-S1 — Severity Alignment Rule:** MPTE must detect misalignment between severity and domain/variant semantics.
**Rule INT-S2 — Severity Drift Rule:** MPTE must detect inconsistent severity usage across findings.
**Rule INT-S3 — Severity Governance Rule:** if severity contradicts escalation rules → Governance Collision.

### §9.7 — PDE Cross-Domain Synthesis Integration

MPTE evaluates whether PDE's cross-domain synthesis (§19) correctly elevated interacting findings.

**Rule INT-X1 — Missed Elevation Rule:** if PDE fails to elevate interacting findings → Interaction Latency → MEDIUM/HIGH meta-finding.
**Rule INT-X2 — Delayed Elevation Rule:** if PDE elevates findings too late → Interaction Latency.
**Rule INT-X3 — Over-Elevation Rule:** if PDE elevates findings without structural justification → Definition Fracture or Taxonomy Drift.
**Rule INT-X4 — Cross-Domain Collapse Rule:** if cross-domain synthesis collapses due to definitional instability → CRITICAL meta-finding.

### §9.8 — Protocol v3.2 Governance Integration

MPTE must integrate with all relevant Protocol v3.2 governance modules.

**§9.8.1 — Integration with MAD v0.3:** MAD detects adversarial framing, embedded claims, structural intent masking. MPTE must: treat MAD findings as structural signals; detect Definition Fracture or Semantic Slippage if MAD flags embedded claims; detect Governance Misfit if MAD flags adversarial framing that bypasses governance.

**§9.8.2 — Integration with MIC v1.1:** MIC verifies distillation correctness, axiom alignment, structural compatibility. MPTE must: detect Definition Fracture if MIC identifies semantic divergence; detect Scope Collision if MIC identifies incompatible interpretations; detect Self-Reference Hazard if MIC identifies recursive contradictions.

**§9.8.3 — Integration with ICG v0.3:** ICG detects contradictions, hidden assumptions, logical fallacies. MPTE must: treat ICG contradictions as collisions; treat ICG fallacies as Definition Fracture or Semantic Slippage; treat ICG hidden assumptions as Absence Channel triggers.

**§9.8.4 — Integration with AID v1.0:** AID detects gate-aware framing, intent payloads, governance manipulation, compliance fatigue constructions. MPTE must: treat AID detections as Governance Collisions; elevate severity if adversarial patterns affect structural integrity; escalate to MCP (via §9.10) if adversarial patterns affect governance rules.

**§9.8.5 — Integration with FMI v0.2:** FMI inhibits structural incoherence, constitutional violations, epistemic bankruptcy, gate saturation. MPTE must: detect Recursive Blind Spots if FMI fires repeatedly; detect Governance Misfit if FMI conflicts with governance rules; detect Self-Reference Hazard if FMI triggers recursive contradictions.

**§9.8.6 — Integration with AMP v1.1:** AMP detects mirror-imaging, redundancy, perspective lock, fluidity failures. MPTE must: detect Semantic Slippage if AMP flags lexical overlap issues; detect Definition Fracture if AMP flags perspective lock; detect Governance Misfit if AMP flags sycophancy patterns that bypass governance.

**§9.8.7 — Integration with MCP v1.3:** MCP synthesizes governance signals for in-session Protocol v3.2 conflict resolution. *(Amended v1.1 — MCP v1.3 cannot process structured MPTE output objects directly; resolves F-017.)* MPTE must: generate a Governance Summary (§9.10) for CRITICAL meta-findings, Governance Fractures, Self-Reference Hazards, and Systemic Structural Failures; the Governance Summary, not the raw meta-finding object, is what reaches MCP, and only after Architect review determines MCP invocation is the appropriate routing per §9.10.

**§9.8.8 — Integration with CCF v1.2:** CCF defines falsification conditions. MPTE must: treat repeated meta-finding patterns as falsification candidates; escalate to CCF if MPTE detects structural contradictions in PDE definitions; escalate to CCF if MPTE detects governance rule collapse. MPTE's own falsification conditions are registered with CCF v1.2 at §12-A.

### §9.9 — Certification Integration

MPTE must integrate with certification workflows.

**Rule INT-C1 — Certification Suspension Recommendation Rule** *(amended v1.1)*: if MPTE produces a CRITICAL meta-finding → MPTE generates a Governance Summary recommending certification suspension, routed to the Architect per §11.3 Governance Rule GL-4. **Certification suspension itself requires explicit Architect authorization, logged to GAL v1.0, before it is enacted.** *(The prior wording — "Certification must be suspended" — stated this as an MPTE-enforced outcome. This is now harmonized with §11.3's asymmetric-authority declaration: MPTE recommends; it does not execute. See the Fusion Note.)*

**Rule INT-C2 — Certification Revalidation Rule:** after correction, PDE and MPTE must re-scan before certification can resume.

**Rule INT-C3 — Certification Hash Rule:** certification must include the PDE Findings Register hash, the MPTE Meta-Findings Register hash, and the Systemic Structural Failure hash (if applicable).

### §9.10 — Governance Routing by Meta-Severity *(new v1.1; placement note — see Fusion Note)*

*(All v1.0 per-severity required actions in §7.1.1–§7.1.4 carry forward. The following completes and corrects the routing mechanism, resolving F-017, MF-A, SAR-09.)*

**CRITICAL Meta-Finding Routing:** CRITICAL meta-findings are not routed to MCP v1.3 as raw meta-finding objects. MCP v1.3 is a conflict-resolution module for Protocol v3.2 in-session operations and cannot process structured MPTE output objects. The CRITICAL escalation pathway is:
1. MPTE generates a **Governance Summary** — a structured plain-text description of the CRITICAL meta-finding, its collision set, its fracture set, and its resolution recommendation, formatted for human operator review.
2. The Governance Summary is flagged to the Architect via the session's GAL v1.0 log.
3. The Architect reviews the Governance Summary and determines whether to invoke MCP v1.3 for conflict resolution (if the CRITICAL meta-finding involves a conflict between Protocol v3.2 modules), CCF v1.2 for falsification review (if the CRITICAL meta-finding involves a falsification condition), or AID v1.0 for adversarial assessment (if the CRITICAL meta-finding involves a potential adversarial framing).
4. The Architect's routing decision is logged to GAL v1.0 before any resolution action is taken.

**HIGH Meta-Finding Routing (unchanged from v1.0):** Governance review required. MPTE generates a Governance Summary. Architect decides module routing.

**MEDIUM Meta-Finding Routing:** MEDIUM meta-findings route to local correction. Correction is performed by the operator without escalation to Protocol v3.2 governance modules. The operator logs the correction action and the rationale to the MPTE output package. If a MEDIUM correction produces a new meta-finding at any severity, that meta-finding is processed under standard routing rules for its severity. *(Resolves SAR-09.)*

**LOW Meta-Finding Routing (unchanged from v1.0):** Correction optional. No re-scan required. Operator logs decision.

This protocol is the authoritative routing mechanism referenced by §8.8 (CDA-triggered routing), §9.8.7 (MCP integration), and §9.9 (certification integration) — all three route through the Governance Summary pathway defined here rather than duplicating routing logic.

---

## §10 — SELF-APPLICATION (MPTE → MPTE)

Scope: Apply MPTE to the MPTE specification itself to validate structural integrity, detect meta-level contradictions, and ensure the instrument is self-consistent, self-stable, and governance-aligned.
Purpose: Demonstrate that MPTE satisfies its own structural requirements and contains no unresolved meta-level failures.

Self-application is mandatory for all sovereign diagnostic instruments (§1.22).

### §10.1 — Self-Scan Metadata *(amended v1.1)*

```
Scan Type:              Self-Application (MPTE → MPTE)
Scan Profile:           Deep (all meta-domains, all meta-variants)
Channels:               Presence + Absence
Recursion Depth:        max_meta_depth = 2
Operator:               ALBEDO
Independent Operator:   NOT YET PERFORMED [See §10.9]
Artifact:               MPTE v1.0 Specification
Artifact Hash:          SHA-256: 7f2c…e91a [Self-reported — see §10.9 for limitation declaration]
MPTE Version:           v1.0 (scanning v1.0 against v1.0)
Governance Framework:   Protocol v3.2
All metadata fields validated successfully.

SELF-APPLICATION LIMITATION (v1.1): This self-scan was performed by the same instrument
that generated MPTE v1.0. The clean post-resolution re-scan result (§10.8: zero collisions,
zero fractures, zero meta-findings) is an outcome of the same instrument evaluating its own
corrections. Self-confirming bias cannot be ruled out. An independent operator re-scan is the
recommended validation mechanism before certification. See §10.9. (Resolves F-006.)
```

### §10.2 — Self-Scan Procedure

The self-scan follows the same nine-step pipeline defined in §5: Ingestion → Collision Extraction → Fracture Detection → Variant Application → Channel Application → Meta-Finding Synthesis → Recursive Expansion → Meta-Chain Construction → Termination, followed by Cross-Domain Amplification (§8) and Governance Routing (§9.10). All steps executed without deviation.

### §10.3 — Collision Set (Raw)

The following collisions were detected during self-analysis (against the original v0.1 draft that preceded the sections now fully specified in this document):

**C-01 — Self-Reference Collision** — Type: SELF_REFERENCE. Description: Recursive branching engine could, without explicit boundary, generate infinite regress. Implicated Elements: §5.8 Recursive Expansion Layer · `max_meta_depth` parameter · Self-Reference Hazard domain. Severity: CRITICAL (by rule).

**C-02 — Taxonomy Collision** — Type: TAXONOMY. Description: Meta-domain names "Definition Fracture" and "Semantic Slippage" partially overlap PDE domain semantics. Implicated Elements: §2.1 Definition Fracture · §2.7 Semantic Slippage. Severity: MEDIUM.

**C-03 — Governance Collision** — Type: GOVERNANCE. Description: No explicit escalation rule for CRITICAL meta-findings in MPTE v0.1 draft. Implicated Elements: §7 Meta-Severity Model · Protocol v3.2 MCP escalation rules. Severity: HIGH.

**C-04 — Definition Collision** — Type: DEFINITION. Description: Distinction between "collision" and "fracture" insufficiently formalized in early draft. Implicated Elements: §6.1 Collision Engine · §6.2 Fracture Engine. Severity: LOW.

### §10.4 — Fracture Set (Derived)

Applying §6.2 fracture rules:

**F-01 — Self-Reference Fracture** — Trigger: C-01. Type: SELF_REFERENCE_FRACTURE. Description: Recursive expansion without explicit boundary constitutes a self-invalidating structure. Severity: CRITICAL (automatic).

**F-02 — Governance Fracture** — Trigger: C-03. Type: GOVERNANCE_FRACTURE. Description: Missing escalation rule for CRITICAL meta-findings. Severity: HIGH.

**F-03 — Definition Fracture** — Trigger: C-04. Type: DEFINITION_FRACTURE. Description: Ambiguity between collision and fracture definitions. Severity: MEDIUM.

### §10.5 — Meta-Findings Register (Self-Scan)

**MF-01 — Recursive Branching Instability**
`meta_domain`: Self-Reference Hazard · `meta_variant`: Structural · `meta_depth`: 0 · `meta_severity`: CRITICAL · `meta_summary`: Recursive branching engine lacked explicit termination boundary. · `collision_set`: [C-01] · `fracture_set`: [F-01] · `resolution_recommendation`: ADD_GOVERNANCE_RULE

**MF-02 — Meta-Domain Semantic Overlap**
`meta_domain`: Taxonomy Drift · `meta_variant`: Structural · `meta_depth`: 0 · `meta_severity`: MEDIUM · `meta_summary`: Meta-domain semantics partially overlapped PDE domain semantics. · `collision_set`: [C-02] · `fracture_set`: None · `resolution_recommendation`: REFINE_DEFINITION

**MF-03 — Missing Escalation Rule for CRITICAL Meta-Findings**
`meta_domain`: Governance Misfit · `meta_variant`: Governance · `meta_depth`: 0 · `meta_severity`: HIGH · `meta_summary`: No escalation rule for CRITICAL meta-findings in early draft. · `collision_set`: [C-03] · `fracture_set`: [F-02] · `resolution_recommendation`: ADD_GOVERNANCE_RULE

**MF-04 — Collision/Fracture Distinction Ambiguity**
`meta_domain`: Definition Fracture · `meta_variant`: Structural · `meta_depth`: 0 · `meta_severity`: LOW · `meta_summary`: Distinction between collision and fracture insufficiently formalized. · `collision_set`: [C-04] · `fracture_set`: [F-03] · `resolution_recommendation`: REFINE_DEFINITION

### §10.6 — Governance Routing (historical, pre-v1.1 routing model)

Applying the routing rules in effect at the time of the original self-scan: MF-01 (CRITICAL) → routed to MCP v1.3 + CCF v1.2 + AID v1.0. MF-03 (HIGH) → routed to MCP v1.3. MF-02, MF-04 (MEDIUM/LOW) → local correction permitted. Governance modules accepted all escalations.

*(Note: this routing record predates the v1.1 §9.10 correction — see §10.7's Retrospective Governance Routing Declaration for the acknowledged gap.)*

### §10.7 — Resolutions Applied *(amended v1.1)*

All meta-findings were resolved as follows:

**Resolution for MF-01 (CRITICAL)**
Action: Added explicit termination boundary (`max_meta_depth = 2`).
Result: Self-Reference Fracture eliminated.

**Retrospective Governance Routing Declaration (v1.1):** MF-01 required MCP v1.3 escalation under §7.1.1 (mandatory for CRITICAL meta-findings). This escalation did not occur during the v1.0 self-application because the governance routing protocol was not yet specified (this was itself one of the issues being resolved). The resolution is acknowledged as a governance gap. The corrective record is: the MF-01 resolution was reviewed by the Architect and accepted as structurally sound (adding `max_meta_depth = 2` is a standard recursion-bounding technique with no known failure modes for this application). The lack of MCP routing is declared and does not affect the technical validity of the resolution. *(Resolves F-012, MF-C.)*

**Resolution for MF-03 (HIGH)**
Action: Added explicit escalation rule for CRITICAL meta-findings (see §7 and §9.10).
Result: Governance Fracture eliminated.

**Resolution for MF-02 (MEDIUM)**
Action: Clarified semantic boundaries between Definition Fracture and Semantic Slippage.
Result: Taxonomy Drift eliminated.

**Resolution for MF-04 (LOW)**
Action: Formalized distinction between collision and fracture in §6.
Result: Definition Fracture eliminated.

### §10.8 — Post-Resolution Re-Scan

A full MPTE re-scan was executed after corrections. Re-Scan Results: Collisions: 0 · Fractures: 0 · Meta-Findings: 0 · Systemic Structural Failures: 0 · Governance Escalations: 0. All structural issues resolved. *(See §10.1 and §10.9 for the self-confirming-bias limitation on this result.)*

### §10.9 — Independent Validation Declaration *(new v1.1)*

The MPTE v1.0 self-application (§10) was performed by ALBEDO — the instrument that generated MPTE v1.0. The post-resolution re-scan producing zero collisions, zero fractures, and zero meta-findings (§10.8) is a self-confirming result that cannot be independently validated from inside MPTE.

**Required for v1.2 certification:** An independent operator (not the operator who generated MPTE v1.0 or v1.1) must run MPTE v1.2 against MPTE v1.2 using the §10 self-application procedure before the instrument is used in production HDAP engagements. The independent re-scan result must be appended to this section as §10.10 with the operator identity declared.

**Current status:** INDEPENDENT VALIDATION PENDING. MPTE v1.2 may be used in pre-production and red-team contexts. Certification-grade deployment requires §10.10 completion. *(This requirement transfers forward from v1.1 unchanged — this consolidation is itself a build-lineage document, per §12, and does not and cannot satisfy its own independent-validation requirement.)*

---

## §11 — LIMITATIONS

Scope: Defines the explicit boundaries, non-scope regions, epistemic constraints, recursion limits, and structural invariants of MPTE.
Purpose: Prevent category errors, scope violations, governance overreach, and recursive collapse by declaring what MPTE cannot, must not, and will not do.

Limitations are binding. No operator, implementation, or governance module may override them.

### §11.1 — Artifact-Level Non-Scope

MPTE does not operate on artifacts.

**Rule NS-A1 — No Artifact Scanning:** MPTE must not analyze specifications, code, architectures, policies, arguments, AI outputs, documents, models, or datasets. Artifact scanning is the exclusive domain of PDE v0.5.

**Rule NS-A2 — No Artifact Severity Assignment:** MPTE must not assign LOW/MEDIUM/HIGH/CRITICAL to artifact-level issues.

**Rule NS-A3 — No Artifact Modification:** MPTE must not rewrite, correct, refactor, sanitize, or redact artifacts. MPTE is strictly post-diagnostic.

### §11.2 — PDE-Level Non-Interference

MPTE must not modify PDE outputs.

**Rule NI-P1 — No Modification of PDE Findings:** MPTE must not alter `finding_summary`, `possible_cause`, `domain`, `variant`, `severity`, `resolution_status`, or causal chain metadata.

**Rule NI-P2 — No Reclassification:** MPTE must not reassign PDE domains, variants, severity, or resolution statuses.

**Rule NI-P3 — No Override of PDE Logic:** MPTE must not override PDE domain definitions, variant semantics, severity criteria, resolution rules, or cross-domain synthesis logic. MPTE may only evaluate PDE logic, not modify it.

**Indirect Interference Rule (v1.1, cross-referenced from §1.20):** this non-interference boundary extends to indirect causation. A mandatory PDE re-scan recommendation generated by MPTE governance routing is advisory only — it requires explicit Architect authorization logged to GAL v1.0 before PDE performs the re-scan. The resulting new PDE findings register is a new PDE output, not an MPTE modification of the prior one. *(Resolves F-007.)*

### §11.3 — Governance-Level Limitations *(amended v1.1)*

MPTE must not exceed the authority granted by Protocol v3.2.

**Governance Rule GL-1 — No Direct Enforcement** (unchanged): MPTE must not enforce governance rules, apply sanctions, suspend certification, or revoke operator authority. MPTE may only route meta-findings to governance modules (via the Governance Summary protocol, §9.10).

**Governance Rule GL-2 — No Governance Modification** (unchanged): MPTE must not modify MCP escalation rules, CCF falsification conditions, AID intent-detection rules, FMI inhibition rules, AMP mirror-imaging rules, MIC distillation rules, or MAD adversarial-framing rules.

**Governance Rule GL-3 — No Certification Authority** (unchanged): MPTE must not certify artifacts, decertify artifacts, approve deployment, or block deployment.

**Governance Rule GL-4 — Asymmetric Authority Declaration** *(new v1.1)*: *(Resolves F-009, MF-A.)* MPTE's CRITICAL escalation pathway (§7.1.1, §9.10) can trigger a Governance Summary that recommends certification suspension to the Architect. This constitutes de facto advisory authority over certification suspension — which is the inverse of certification authority. MPTE formally acknowledges this asymmetry:

- MPTE does not have certification authority (GL-3 is unchanged).
- MPTE does have advisory authority to recommend certification suspension when a CRITICAL meta-finding is generated. This advisory authority is bounded as follows:
  1. MPTE may recommend but not execute certification suspension.
  2. Certification suspension requires explicit Architect authorization.
  3. The Architect's authorization must be logged to GAL v1.0 before suspension is enacted.
  4. MPTE cannot escalate a suspension recommendation more than once per CRITICAL meta-finding.

This asymmetry is declared rather than suppressed. Concealing the asymmetry (as v1.0 did by formally denying certification authority without acknowledging the suspension advisory pathway) was the governance loophole. Declaring it closes it. *(See §7.1.1 and §9.9 for the two passages in this document that were harmonized with this rule during consolidation.)*

### §11.4 — Recursion Limitations

MPTE is a recursive meta-diagnostic instrument, but recursion must be bounded.

**Rule RL-1 — Maximum Depth:** `max_meta_depth = 2`. This value is mandatory and must not be exceeded.
**Rule RL-2 — No Infinite Regress:** MPTE must not generate self-referential infinite chains, recursive paradoxes, or unbounded meta-chains.
**Rule RL-3 — No Meta-Meta-Meta Diagnostics:** MPTE may analyze PDE findings (depth 0), MPTE meta-findings (depth 1), and MPTE meta-findings of meta-findings (depth 2). MPTE must not analyze beyond depth 2.

*(The Maximum Branching Factor, §5.1-A, is the companion width-bound to this depth-bound — together they fully constrain the worst-case branching tree.)*

### §11.5 — Semantic Limitations

MPTE must not reinterpret PDE terminology.

**Rule SL-1 — No Redefinition of PDE Terms:** MPTE must not redefine gap, risk, loophole, blind spot, oversight, failure, exposure, weakness, shortcoming, or breach.
**Rule SL-2 — No Introduction of New Artifact-Level Terms:** MPTE must not introduce new artifact-level diagnostic categories.
**Rule SL-3 — No Metaphorical Language:** MPTE must not use metaphor, analogy, or figurative language in meta-findings. All language must be literal, structural, definitional, taxonomic, governance-aligned.

### §11.6 — Temporal Limitations

MPTE must not override PDE's temporal model.

**Rule TL-1 — No Version Override:** MPTE must not reinterpret PDE version metadata.
**Rule TL-2 — No Expiration Override:** MPTE must not modify expiration rules for findings, certifications, or governance decisions.
**Rule TL-3 — No Threshold Override:** MPTE must not modify severity thresholds, escalation thresholds, or certification thresholds.

### §11.7 — Structural Limitations *(amended v1.1)*

MPTE must not alter the structure of the diagnostic stack.

**Rule ST-1 — No Domain Creation:** MPTE must not create new PDE domains.
**Rule ST-2 — No Variant Creation:** MPTE must not create new PDE variants.
**Rule ST-3 — No Governance Module Creation:** MPTE must not create new Protocol v3.2 modules.
**Rule ST-4 — No Cross-Domain Synthesis Override:** MPTE must not override PDE's cross-domain synthesis logic.

**Meta-Domain Equivalence Declaration** *(new v1.1)*: *(Resolves F-011, MF-E.)* MPTE's 12 meta-domains are functionally parallel to PDE's 12 domains in the following respects: they categorize findings, they operate with presence/absence channels, they have failure classes, they interact through a cross-domain amplification engine structurally equivalent to PDE's cross-domain synthesis. The "meta-" prefix does not make them categorically different from PDE domains in functional terms — it scopes them to the diagnostic layer rather than the artifact layer.

MPTE formally acknowledges this equivalence rather than concealing it behind naming convention. The prohibition in ST-1 (no new PDE domains) is satisfied because MPTE's meta-domains operate on PDE's diagnostic outputs, not on artifacts. The scope distinction is real and meaningful: PDE domains classify artifact-level issues; MPTE meta-domains classify diagnostic-system-level issues. But the functional architecture is the same, and future versions of MPTE that extend the meta-domain taxonomy are extending a functionally equivalent domain taxonomy. This should be treated as equivalent to adding PDE domains for governance purposes — substantive additions require the same level of scrutiny.

### §11.8 — Meta-Severity Limitations

MPTE severity applies only to structural diagnostic risk, not artifact risk.

**Rule SV-1 — No Artifact Severity Mapping:** MPTE severity must not be mapped to PDE severity.
**Rule SV-2 — No Severity Reduction:** MPTE must not reduce meta-severity once assigned.
**Rule SV-3 — No Severity Override:** MPTE must not override governance-driven severity escalations.

### §11.9 — Systemic Limitations

MPTE must not replace PDE, governance, certification, human operators, Protocol v3.2, FSVE/CAL, or MCP/CCF/AID/FMI/AMP/MIC/MAD. MPTE is a meta-diagnostic amplifier, not a governance or certification engine.

---

## §12 — INTEGRITY AND CERTIFICATION *(new — fills the numbering gap v1.0 left between §11 and §13; content from v1.1, extended for v1.2)*

*(v1.0 declared completeness eleven times across the specification in distributed "Status: COMPLETE" section headers and "Zero-Omission Declaration" footers. This consolidation, like v1.1 before it, replaces all of them with the single integrity declaration below. Resolves SAR-01.)*

```
MPTE v1.2 INTEGRITY RECORD
═══════════════════════════════════════════════════════
Version:                    1.2
Architects:                 Sheldon K. Salmon & ALBEDO
Governance:                 Protocol v3.2
Supersedes:                 MPTE v1.0, MPTE v1.1 (both retired in full)

Consolidation type:         Fusion of a complete specification (v1.0) with a fully-
                             traced amendment patch (v1.1) into one standalone document
Red-team findings (v1.0→v1.1): 20 PDE findings + 9 SAR observations + 5 MPTE self-scan
                             (34 total, 20 independent, all 20 resolved, 0 deferred)
New findings caught during v1.2 consolidation: 2 (both internal-consistency defects,
                             neither flagged by either source document — see Fusion Note)
                             1. Amplification Score / Systemic Amplification Index
                                naming collision (§8.5 vs. §8.3-A) — resolved by rename
                             2. Certification-suspension language in §7.1.1 and §9.9
                                not harmonized with §11.3 GL-4 — resolved by amendment

Meta-Determinism status:    BEHAVIORAL INTENT — not operational guarantee
Self-application status:    COMPLETED by ALBEDO (instrument author) — see §10
Independent validation:     PENDING (§10.9, §10.10) — required before certification-
                             grade deployment; this consolidation does not satisfy its
                             own independent-validation requirement (build-lineage work)
CCF falsification scope:    DECLARED (§12-A)
Certification eligibility:  PRE-PRODUCTION / RED-TEAM only pending §10.10
═══════════════════════════════════════════════════════
```

### §12-A — CCF Falsification Conditions

MPTE v1.2 registers the following falsification conditions with CCF v1.2 (Protocol v3.2 §27). *(Resolves SAR-08.)*

**MPTE-CCF-01 — Meta-Determinism Falsification**
Claim: MPTE is designed to produce the same meta-findings for the same PDE finding.
Falsified when: Two independent MPTE v1.2 runs on the same PDE finding, by different operators under identical inputs, produce structurally different meta-findings (different meta-domain, meta-variant, meta-severity, or collision set).
Status: [S, CF:60] — behavioral intent, probabilistic substrate.

**MPTE-CCF-02 — Branching Engine Completeness Falsification**
Claim: The Branching Engine generates all structurally warranted meta-findings for a given PDE finding up to `max_meta_depth`.
Falsified when: An independent operator identifies a meta-finding that the Branching Engine should have generated under its declared rules but did not, for a PDE finding where MBF was not triggered.
Status: [R] — derivable from declared rules.

**MPTE-CCF-03 — Non-Interference Falsification**
Claim: MPTE does not alter PDE findings directly or through indirect causation.
Falsified when: A mandatory PDE re-scan triggered by MPTE advisory routing produces a different findings register than the original PDE scan, and the difference is traceable to MPTE's intervention.
Status: [R] — the Indirect Interference Rule (§1.20) declares this possible but requires Architect authorization; if authorization is bypassed, this condition fires.

**MPTE-CCF-04 — Governance Routing Falsification**
Claim: All CRITICAL meta-findings are escalated via Governance Summary to the Architect before any resolution action is taken.
Falsified when: A CRITICAL meta-finding is resolved without a Governance Summary being generated or logged to GAL v1.0.
Status: [D] — directly observable from GAL v1.0 record.

**MPTE-CCF-05 — Amplification Metric Non-Collision Falsification** *(new v1.2, added during consolidation)*
Claim: The discrete Amplification Score (§8.5, AS ∈ {0,1,2,3,4}, severity-elevation-driving) and the Systemic Amplification Index (§8.3-A, SAI, uncapped systemic-signal metric) remain distinguishable in every MPTE output — no output field, log entry, or downstream consumer confuses the two under a shared "Amplification Score" label.
Falsified when: Any MPTE v1.2 output presents a value from either metric under an ambiguous or shared field name, or a downstream consumer applies §8.6's AS-keyed severity-elevation rules (CDA-S1…S4) to a Systemic Amplification Index value.
Status: [D] — directly observable from output schema conformance.

---

## §13 — CHANGELOG (v0.1 → v1.2)

Scope: Provide a canonical, audit-stable historical record of all structural, definitional, taxonomic, algorithmic, and governance-integration changes made during the evolution of MPTE from its earliest prototype (v0.1) to this consolidated standalone specification (v1.2).
Purpose: Ensure transparency, traceability, and governance-aligned accountability for all modifications, refinements, and structural decisions.

This changelog is binding and must be preserved in all future versions.

**§13.1 — Version v0.1 (Initial Prototype)**
Date: March 2026 (estimated — unpublished internal draft)
Status: Internal prototype.
Characteristics: contained early sketches of meta-domains; incomplete definitions for collision vs. fracture; no recursion boundary; no governance integration; no cross-domain amplification; no self-application; no schema; no severity model; no canonical serialization rules; no hashing rules; no termination conditions.
Structural Issues Identified: self-reference hazard in recursive expansion; missing escalation rules for CRITICAL meta-findings; ambiguous distinction between collision and fracture; overlap between Definition Fracture and Semantic Slippage; no integration with Protocol v3.2; no meta-variant taxonomy; no meta-domain taxonomy; no schema for meta-findings.
Governance Status: not eligible for Protocol v3.2 review.

**§13.2 — Version v0.2 (Structural Foundation)**
Date: April 2026 (estimated)
Additions: introduced 12-domain meta-domain taxonomy (draft); introduced 3 meta-variants (draft); introduced collision types (draft); introduced fracture types (draft); added initial Branching Engine, Collision Engine, and Fracture Engine outlines.
Fixes: added preliminary recursion boundary (not enforced); reduced definitional overlap between meta-domains.
Governance Status: still not eligible for Protocol v3.2 integration.

**§13.3 — Version v0.3 (Algorithmic Formation)**
Date: April 2026 (estimated)
Additions: added full Branching Engine pipeline (draft); added Presence/Absence channel integration; added variant-channel matrix; added preliminary schema for meta-findings and canonicalization rules.
Fixes: clarified collision vs. fracture distinction; reduced taxonomy drift in meta-domain definitions.
Governance Status: eligible for preliminary MCP review (not passed).

**§13.4 — Version v0.4 (Governance Integration)**
Date: May 2026 (estimated)
Additions: added integration with Protocol v3.2 modules (MCP, CCF, AID, FMI, AMP, MIC, MAD); added governance routing rules; added escalation rules for HIGH meta-findings; added certification integration.
Fixes: resolved governance misfit in escalation logic; resolved missing certification hash rules.
Governance Status: passed MCP preliminary review; failed CCF falsification review (due to recursion hazard).

**§13.5 — Version v0.5 (Recursion Stabilization)**
Date: May 2026 (estimated)
Additions: added explicit recursion boundary (`max_meta_depth = 2`); added termination conditions; added meta-chain construction rules; added cycle-prevention rules.
Fixes: eliminated infinite regress in recursive expansion; eliminated self-reference hazard in meta-chain formation.
Governance Status: passed MCP + CCF review; eligible for AID review.

**§13.6 — Version v0.6 (Schema Completion)**
Date: May 2026 (estimated)
Additions: completed full input schema (PDE → MPTE); completed full output schema (meta-findings); completed canonical serialization rules; completed hashing rules; completed collision and fracture object schemas.
Fixes: eliminated ambiguity in meta-finding field definitions; eliminated variant-domain compatibility inconsistencies.

**§13.7 — Version v0.7 through v0.9 (Integration and Hardening)** *(dates added v1.1)*
Date: May–June 2026 (estimated — unpublished)
Note: these versions completed cross-framework interaction declarations, self-application, and final governance integration before v1.0 release.

**§13.8 — Version v1.0 (Initial Release)** *(entry added v1.1 — v1.0's own changelog stopped at §13.6 and never documented its own release)*
Date: June 2026
Content: full 4,172-line specification released, including all 12 meta-domains, 3 meta-variants, complete input/output schema, Branching Engine, Collision + Fracture Engines, Meta-Severity Model, Cross-Domain Amplification, PDE/Protocol v3.2 integration, self-application record, and limitations.

**§13.9 — Version v1.1 (Red-Team Hardening)**
Date: June 2026
Changes: 20 findings resolved across Gaps, Vulnerabilities, Risks, Loopholes, Blind Spots, Weaknesses, and Oversights. SAR full-scan integrated. MPTE self-scan (MPTE applied to PDE+SAR outputs) integrated. Key structural changes: Meta-Determinism reclassified as behavioral intent; Branching Factor bounded (MBF=8); Empty Register termination declared; Absence Channel restricted to mandatory fields; de facto decertification authority declared and bounded; governance routing protocol for CRITICAL findings specified; CCF falsification conditions registered; independent validation requirement declared; domain_code/variant_code encoding tables added; Amplification Scoring algorithm declared; CDA Clean Declaration protocol added. Issued only as an amendment patch against v1.0, never as a standalone document.

**§13.10 — Version v1.2 (Consolidation)** *(this document)*
Date: August 2026
Changes: v1.0 and v1.1 fused into one standalone, non-diffed specification. Every v1.1 amendment applied at its target section. Two internal-consistency defects caught during fusion and resolved (Amplification Score/Systemic Amplification Index naming collision; certification-suspension language in §7.1.1 and §9.9 harmonized with §11.3 GL-4). One placement decision made for an ambiguously-labeled v1.1 section (the by-severity governance routing protocol placed at §9.10). §12's numbering gap in v1.0 filled with the Integrity Record and CCF Falsification Conditions v1.1 had already written for that slot. Full disposition of every section from both source documents recorded in §M.

---

## §M — RECONCILIATION & MIGRATION TABLE

Every section of both retired documents is dispositioned here.

| Source section | Source | Disposition | Where in v1.2 |
|---|---|---|---|
| Header, dependencies | v1.0 | AMENDED | Header — SAR removed (F-003) |
| §0 Purpose, §0.1, §0.2, §0.4 | v1.0 | CARRIED whole | §0, §0.1, §0.2, §0.4 |
| §0.3 Dual-Channel Architecture | v1.0 | SUPERSEDED (scope only) | §0.3 — Absence Channel restricted to mandatory fields (F-019, MF-D) |
| §0.5 Design Principles | v1.0 | AMENDED | §0.5 — Meta-Determinism reclassified as behavioral intent (F-001, SAR-06, MF-B) |
| §1.1–§1.19, §1.21 Definitions | v1.0 | CARRIED whole | §1.1–§1.19, §1.21 |
| §1.20 Non-Interference Principle | v1.0 | AMENDED | §1.20 — Indirect Interference Rule added (F-007) |
| §1.22 Sovereign | v1.1 | NEW | §1.22 (F-020) |
| §2 all 12 meta-domains | v1.0 | CARRIED whole | §2.1–§2.12 |
| §3.1–§3.3 Meta-Variants | v1.0 | CARRIED whole | §3.1–§3.3 |
| §3.4 Compatibility Matrix | v1.0 | SUPERSEDED | §3.4 — rationale column added (F-004) |
| §4.1 Input Schema | v1.0 | CARRIED whole | §4.1 |
| §4.2.1–§4.2.6 | v1.0 | CARRIED whole | §4.2.1–§4.2.6 |
| §4.2.7 Input Source Validation | v1.1 | NEW | §4.2.7 (SAR-07) |
| §4.3.1 meta_finding_id | v1.0 | SUPERSEDED | §4.3.1 — encoding tables added (SAR-04) |
| §4.3.2–§4.3.10 | v1.0 | CARRIED whole | §4.3.2–§4.3.10 |
| §4.3.11 implicated_protocol_modules | v1.0 | SUPERSEDED | §4.3.11 — valid module registry added (F-018) |
| §4.3.12 resolution_recommendation | v1.0 | CARRIED, finding closed | §4.3.12 (F-015 reviewed, false finding) |
| §4.3.13, §4.4, §4.5, §4.6 | v1.0 | CARRIED whole | §4.3.13–§4.6 |
| §5.1 Architectural Overview | v1.0 | CARRIED, reconciled | §5.1 — nine-step pipeline made explicit (SAR-03) |
| §5.1-A Maximum Branching Factor | v1.1 | NEW | §5.1-A (F-002) |
| §5.2 Ingestion Layer | v1.0 | SUPERSEDED | §5.2 — Empty Register Termination added (F-005) |
| §5.2.4 Context Binding | v1.0 | SUPERSEDED | §5.2.4 — Definition Snapshot Binding added (F-013) |
| §5.3–§5.7 | v1.0 | CARRIED whole | §5.3–§5.7 |
| §5.8, §5.9, §5.10 | v1.0 | CARRIED whole | §5.8, §5.9, §5.10 |
| §5.8.1 Depth Check | v1.0 | SUPERSEDED | §5.8.1 — boundary behavior declared (F-010) |
| §5.10 Termination Layer | v1.0 | CARRIED, extended | §5.10 — Non-Determinism Declaration protocol added (F-001, complementing §0.5) |
| §6.1.1–§6.1.3 | v1.0 | CARRIED whole | §6.1.1–§6.1.3 |
| §6.1.4 Collision Detection Rules | v1.0 | SUPERSEDED (CE-01 only) | §6.1.4 — Definition Authority Rule added (F-008) |
| §6.1.5, §6.1.6, §6.2 | v1.0 | CARRIED whole | §6.1.5, §6.1.6, §6.2 |
| §6.3 Pipeline diagram | v1.0 | SUPERSEDED | §6.3 — reconciled to nine-step view (SAR-03) |
| §7.1.1 CRITICAL | v1.0 | AMENDED (consolidation fix) | §7.1.1 — "certification suspension if applicable" harmonized with §11.3 GL-4 |
| §7.1.2–§7.1.4, §7.2, §7.3 | v1.0 | CARRIED whole | §7.1.2–§7.1.4, §7.2, §7.3 |
| §8.1, §8.2 | v1.0 | CARRIED whole | §8.1, §8.2 |
| §8.3 Interaction Detection, §8.4 | v1.0 | CARRIED whole | §8.3, §8.4 |
| §8.5 Amplification Scoring | v1.0 | CARRIED, disambiguated | §8.5 — retitled "Amplification Score (AS)" to distinguish from §8.3-A (consolidation fix) |
| §8.3-A Amplification Scoring | v1.1 | NEW, renamed | §8.3-A — retitled "Systemic Amplification Index (SAI)" to resolve collision with v1.0 §8.5 (SAR-05, consolidation fix) |
| §8.6, §8.7 | v1.0 | CARRIED whole | §8.6, §8.7 |
| §8.8 Governance Routing | v1.0 | SUPERSEDED | §8.8 — routing targets now generate Governance Summary per §9.10, not raw MCP routing (F-017, MF-A) |
| §8.9 CDA Clean Declaration | v1.1 | NEW | §8.9 (F-014) — SAI line added to template (consolidation) |
| §9.1–§9.8 | v1.0 | CARRIED whole | §9.1–§9.8 |
| §9.8.7 MCP Integration | v1.0 | SUPERSEDED (routing only) | §9.8.7 — Governance Summary protocol referenced (F-017) |
| §9.9 Certification Integration, Rule INT-C1 | v1.0 | AMENDED (consolidation fix) | §9.9 — "Certification must be suspended" harmonized with §11.3 GL-4 |
| §9 "GOVERNANCE ROUTING" | v1.1 | NEW, relocated | §9.10 — placed inside v1.0's existing §9 rather than replacing its title; see Fusion Note (F-017, SAR-09, MF-A) |
| §10.1 Self-Scan Metadata | v1.0 | SUPERSEDED | §10.1 — Independent Operator field and limitation note added (F-006) |
| §10.2–§10.6, §10.8 | v1.0 | CARRIED whole | §10.2–§10.6, §10.8 |
| §10.7 Resolutions Applied | v1.0 | SUPERSEDED | §10.7 — Retrospective Governance Routing Declaration added (F-012, MF-C) |
| §10.9 Independent Validation Declaration | v1.1 | NEW | §10.9 (F-006, MF-C) |
| §11.1, §11.2 | v1.0 | CARRIED whole | §11.1, §11.2 |
| §11.2 (Indirect Interference cross-reference) | v1.1 | AMENDED | §11.2 — cross-reference to §1.20 added (F-007) |
| §11.3 Governance-Level Limitations | v1.0 | SUPERSEDED | §11.3 — GL-4 Asymmetric Authority Declaration added (F-009, MF-A) |
| §11.4, §11.5, §11.6 | v1.0 | CARRIED whole | §11.4, §11.5, §11.6 |
| §11.7 Structural Limitations | v1.0 | SUPERSEDED | §11.7 — Meta-Domain Equivalence Declaration added (F-011, MF-E) |
| §11.8, §11.9 | v1.0 | CARRIED whole | §11.8, §11.9 |
| (numbering gap between §11 and §13) | v1.0 | FILLED | §12 — v1.0 never used this number; v1.1 filled it; this consolidation keeps that placement |
| §12 Integrity and Certification | v1.1 | NEW, extended | §12 (SAR-01) — extended with v1.2 consolidation-specific fields |
| §12-A CCF Falsification Conditions | v1.1 | NEW, extended | §12-A (SAR-08) — MPTE-CCF-05 added for the AS/SAI distinction (consolidation) |
| §13.1–§13.6 Changelog | v1.0 | CARRIED whole | §13.1–§13.6 |
| §13 dates for v0.2–v0.9 | v1.1 | AMENDED | §13.1–§13.7 — dates added (F-016) |
| §13.7, §13.8 (v0.7-v0.9, v1.0 entries) | v1.1 | NEW | §13.7, §13.8 — v1.0 never documented its own release |
| §13.9 (v1.1 entry) | v1.1 | NEW | §13.9 |
| — | — | NEW (v1.2) | §13.10 — this consolidation's own changelog entry |
| Distributed "Status: COMPLETE" headers (11 instances) and "Zero-Omission Declaration" footers (3 instances) | v1.0 | SUPERSEDED, REMOVED | Replaced by the single Integrity Record at §12 (SAR-01); not reproduced anywhere in v1.2 |

**New in v1.2 (no ancestor in either v1.0 or v1.1):** the Fusion Note itself; the Amplification Score / Systemic Amplification Index disambiguation (§8.5, §8.3-A, §M row, MPTE-CCF-05); the certification-suspension language harmonization (§7.1.1, §9.9); the §9.10 placement decision and cross-reference structure; §13.10.

---

## PROTOCOL INTEGRITY RECORD

```
Version:            MPTE v1.2 "Consolidated Full Specification"
Architects:         Sheldon K. Salmon & ALBEDO
Built by:           Claude, at Architect charge — consolidation pass fusing MPTE v1.0
                    (complete 4,172-line specification) with MPTE v1.1 (605-line
                    amendment patch, never issued standalone) into one canonical,
                    non-diffed document, per full, untruncated reading of both files
Supersedes:         MPTE v1.0 (June 2026) and MPTE v1.1 (June 2026) — both retired in
                    full; every section of both dispositioned in §M
Dependencies:       PDE v0.5 (mandatory) · Protocol v3.2 (governance) · FSVE v4.3,
                    CAL v1.1 (optional) — SAR removed per F-003, retained only as a
                    historical red-team instrument in the changelog

Findings resolved across full lineage: 20 PDE + 9 SAR + 5 MPTE self-scan (34 total,
                    20 independent, all 20 resolved, 0 deferred) — carried from v1.1.
Findings caught during v1.2 consolidation: 2 (Amplification Score/Systemic
                    Amplification Index naming collision; certification-suspension
                    language not harmonized with §11.3 GL-4) — both resolved, both
                    registered as new falsification/disposition entries (§12-A
                    MPTE-CCF-05; §M).
Placement decisions: 1 (§9.10 — v1.1's ambiguously-numbered "§9 GOVERNANCE ROUTING"
                    amendment placed inside v1.0's existing §9, not replacing its title)

Meta-Determinism status:    BEHAVIORAL INTENT — not operational guarantee (§0.5)
Self-application status:    COMPLETED by ALBEDO (instrument author) — §10
Independent validation:     PENDING (§10.9, §10.10) — this consolidation is itself
                    build-lineage work and does not satisfy its own requirement
CCF falsification scope:    DECLARED — 5 conditions registered (§12-A)
Certification eligibility:  PRE-PRODUCTION / RED-TEAM only pending §10.10

Silent omissions:   ZERO claimed by this consolidation — every section of both source
                    documents is dispositioned in §M and testable by an independent
                    Diff-Scan against it, the same standard v1.1 held itself to and
                    largely met (its two undisclosed gaps — the AS/SAI collision and
                    the GL-4 harmonization — are exactly the kind of thing this
                    consolidation exists to catch, and are now closed and declared).
```

*The instrument that hunts definition fractures, taxonomy drift, and self-reference hazards in other documents found two of its own during this fusion. That is not evidence the instrument is unreliable — it is what a sovereign diagnostic instrument is supposed to do to itself, and the fact that it took a third pass to catch them is itself the argument for §10.9's independent-validation requirement.*

*END OF SPECIFICATION — META-PDE TAXONOMY EXTENSION v1.2 — CONSOLIDATED FULL SPECIFICATION*
