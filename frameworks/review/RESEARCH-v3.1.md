RESEARCH v3.1 — THE EMPIRICAL GROUNDING ENGINE
Architect: Sheldon K. Salmon
Status: ACTIVE | STANDALONE | FULL SPECIFICATION | ZERO SILENT OMISSION
Supersedes: RESEARCH v2.0 — retired; all modules dispositioned in §11 (Migration Table).
Schema Version: RESEARCH_ARTIFACT_SCHEMA_v3.1
Runtime target: Any LLM. Mode capability discovered at runtime (§3), never assumed.

Frameworks referenced: Build Protocol v1.0 (governs lifecycle), Structural Grammar v0.3.1 (structural reads), Scoring Bedrock v0.6 (score validation). None is a dependency; all are available when invoked.

§P — PURPOSE, τ, INVARIANT
§P.1 — Purpose
RESEARCH transforms an unverified concept into a citable, epistemically-bounded research artifact with a countable confidence score, so a build consumer can decide whether to build, defer, or return to ideation.

§P.2 — τ
RESEARCH v3.1 is finished when the protocol produces one complete research artifact whose confidence arithmetic is displayed, whose tag census matches the arithmetic, and whose SB §7 projection is fully populated — with the artifact usable by any reader without assistance from the author.

The τ is reachable within a single cycle. Auditing the artifact (fresh-context VSP) is a separate operation with its own τ.

§P.3 — Invariant
A research cycle is valid iff:
(a) the subject (concept + claim scope), scale (confidence with declared ceiling), and purpose (build/defer/return decision) are all declared and non-vacuous;
(b) the tag census is countable in-context;
(c) the confidence arithmetic is displayed;
(d) every [D] claim in EXTERNAL mode has a CES entry;
(e) no downstream consumer upgrades a claim above its declared ceiling.

The invariant survives every mode, every phase, every cycle.

§0 — THE REFLEXIVITY RULE
Every rule in this protocol declares whether it applies to the protocol itself. If it applies, the protocol proves it. If it does not apply, the protocol declares the exemption and its reason. The protocol is subject to its own standards at every level, or it says why not.

The rule closes three structural gaps at once:

The τ rule (§P.2) is applied to the protocol's own τ — reachable by the protocol's author.

The invariant rule (§P.3) is applied to the protocol itself — RESEARCH has an invariant.

The composition-rule rule (§4) is applied to the protocol's own composition — the phase sequence is declared under a named SG composition rule.

Sections exempt from reflexivity are marked at their head: (Prose — not subject to reflexivity.)

§1 — THE SUBJECT
§1.1 — Definition
The subject is the concept, decomposed into its claim set.

text
Subject:         the concept, named
Subject-scope:   the claim set produced by Phase 3, bounded at 15 claims
                 or clustered above that threshold
§1.2 — Three subject failures, checked
Failure	Test	Field
Wrong subject	Does the score describe the concept it claims?	Subject-check.wrong
Partial subject	Does the score cover the whole concept, or a part reported as whole?	Subject-check.partial
Drifted subject	Has the concept changed since the prior cycle?	Subject-check.drift
The prior-cycle-exists field triggers the drift check when true. When prior-cycle-exists = true and Subject-check.drift = not-checked, the artifact fails the invariant.

§1.3 — Non-vacuity
If the subject sentence cannot be completed with a specific concept, there is no subject. A confidence number without a subject is not a score.

§2 — THE SCALE
§2.1 — Definition
The scale measures the concept's confidence. It has two components: Range and Divisions.

text
Scale:
  Name:                 Confidence
  Kind:                 objective
  Range-min:            0
  Range-max:            {60, 70, 90, 100}
  Divisions:            1-unit integer
  Endpoint-min meaning: no externally verified claim
  Endpoint-max meaning: all material claims [D]-verified
  Tolerance:            N/A — objective scale
§2.2 — Range-max derivation
The maximum achievable confidence depends on mode and density:

Condition	Ceiling
INTERNAL mode, no LOW DENSITY	70
EXTERNAL mode, no LOW DENSITY	100
INTERNAL mode, LOW DENSITY fired	60
EXTERNAL mode, LOW DENSITY fired	90
The four-value range is declared explicitly. A single-value range would hide the LOW DENSITY interaction.

§2.3 — Bound sub-mode
The ceilings are Separating Bounds (SG §IV). No overflow permitted. A confidence above the ceiling is invalid, not degraded.

§2.4 — Direction
Direction is the Relation(Purpose, Scale) — it says how the scale's ends relate to the purpose's target. Declared on the artifact as higher-is-better.

§2.5 — Why objective
The position on the scale is computed by the formula in §6, not by a judge. Two operators with the same tag census produce the same confidence. Inter-operator agreement holds by construction.

§3 — THE PURPOSE OF THE SCORE
The confidence score has its own declared purpose, distinct from the researcher's purpose.

text
Purpose of the confidence score:
  T — Target:      the research artifact declares a score a build
                   consumer can act on
  R — Operations:  {compare score to ceiling,
                    compare to consumer-declared threshold,
                    compare to prior version}
  τ — Termination: the artifact is emitted with a fully populated
                   projection (§7) and a displayed arithmetic line
  mode — Mode:     foundational
  c — Cost:        uniform
  μ — Exchange:    not needed
  λ — Discount:    medium

Direction (Relation(Purpose, Scale)): higher-is-better
§3.1 — Why this purpose, not another
The consumer of research output decides whether to build. The score exists to inform that decision. When the consumer's decision is not build/defer/return, the artifact must be re-declared with the new purpose before use.

§3.2 — Why the τ is reachable
The researcher emits the artifact. Whether the consumer acts on it is the consumer's decision, occurring later and outside the research cycle. The researcher's τ is emission. This makes RESEARCH a producer protocol; the consumer's purpose is a distinct purpose requiring re-declaration.

§3.3 — Purpose-mode
The purpose is foundational — the chain terminates at the artifact's emission. It does not refer to a higher purpose. Circular and regressive purposes fail Check 3.

§4 — THE THREE-PHASE ENGINE
The three phases compose by Function Composition (SG §XII, composition rule 6). Phase 1's output feeds Phase 2's input; Phase 2's output feeds Phase 3's input.

text
Phase 1 → Phase 2 → Phase 3     via Function Composition
All three phases are mandatory when the engine fires. No phase may be skipped.

§4.1 — Phase 1 — Prior Art Scan
Operation. Identify existing isomorphic systems.

Search axes:

Axis	Question
Functional	What does the concept do — identical function, any domain
Structural	What architectural pattern does it use — pipeline, mesh, hierarchy, feedback loop
Domain	What field does it operate in — within-domain and adjacent searched separately
Falsification filter. Surface-level name matches excluded. A precedent counts only if ≥ 2 of 3 axes match. Source: SB-fixed default; rationale: two-of-three balances precision against recall for adjacent-domain precedents.

Output — Prior Art Density:

Density	Criterion	Consequence
HIGH	Direct functional + structural precedent, named	Proceed as iteration; precedent cited in CES
MEDIUM	Adjacent precedent on 1–2 axes, named	Proceed as lateral synthesis; divergence points flagged
LOW	No named precedent on any axis	LOW DENSITY GATE fires
Named-evidence standard. Every density assignment must cite its evidence — for each matched axis, the named precedent (system, paper, patent). A HIGH or MEDIUM assignment with no named precedent is invalid and auto-degrades to LOW.

LOW DENSITY GATE:

Declare: LOW DENSITY GATE: no structural precedents found. Paradigm-level scrutiny active.

Ceiling reduced by 10 for this cycle.

Phase 2 requires a minimum of two falsification risks (primary + secondary).

Phase 3 requires decomposition to a minimum of 5 discrete claims.

Architect notified before any build handoff: LOW DENSITY finding requires Architect review before injection.

§4.2 — Phase 2 — Adversarial Falsification
Operation. Identify the strongest empirical reasons the concept fails.

Domain-sensitive fatal thresholds:

Domain	Fatal condition
Physical / hardware	Violates known physics, thermodynamics, or mathematics
Software / cognitive / protocol	Logical contradiction; irresolvable dependency cycle (A requires B requires A, no initialization path); proven impossibility result (halting, CAP within declared constraints)
Hybrid	Both sets apply; either suffices for [FALSIFIED]
Output:

text
PRIMARY FALSIFICATION RISK:   [≤ 18 words] | Domain: [...] | Fatal: [Y/N]
SECONDARY FALSIFICATION RISK: [statement, or DECLINED: single-mechanism concept]
The secondary field is always present. It is mandatory when density = LOW. Otherwise it may be declined only with the stated reason that the concept has a single failure mechanism. Silence is not an option.

FALSIFIED flag. If PRIMARY is fatal, flag [FALSIFIED]; recommend return to ideation; Phase 3 proceeds only on explicit Architect authorization.

§4.3 — Phase 3 — Epistemic Gap Map
Operation. Decompose the concept into independently falsifiable claims and categorize each.

Decomposition rules:

Rule	Value	Source
Minimum claims	3	SB-fixed (minimal decomposition)
Maximum claims	15	SB-fixed (working-memory bound)
Above 15	Clustered; each cluster treated as one claim	SB-fixed
LOW DENSITY minimum	5	SB-fixed
Stopping criterion	Next split would produce claims sharing > 50% of parent's evidence footprint	SB-fixed countable proxy
Atomicity confidence	LOW / MOD / HIGH — banded when proxy cannot be applied	SB-fixed
Categorization (Container-Count):

Category	Tags
KNOWN	[D]
INFERRED	[R], [S], [?R]
UNKNOWN	[?], [SPEC]
Output:

text
gap_map: {known: A, inferred: B, unknown: C, total: N}     # A+B+C = N by construction
Counts are the primitive. Percentages, when displayed, are derived and marked so. They are never the stored value.

§5 — THE TAG SYSTEM
§5.1 — Registry
The tag system is Container-Categorize at the top level (five exclusive categories) with a Rate sub-structure for [?] and [?R] (both measure verification distance).

Tag	Category	Penalty	SG equivalent
[D]	Directly verifiable	0	SG [D] Rung 4–5
[R]	Reasoned from [D]	0	SG [R] Rung 3
[S]	Strategic / structurally inferred / parametric	0	SG [S] Rung 1–2
[?]	Unverified / open	−10	SG [?] Rung 0
[?R]	Extrapolated beyond evidence	−5	(no exact SG analog)
[SPEC]	Speculative	−20	(no exact SG analog)
§5.2 — Coarsening from SG
RESEARCH's tag system is a declared coarsening of SG's tag+rung structure. SG uses tags plus rungs 0–5; RESEARCH uses tags only. [?R] and [SPEC] are RESEARCH extensions with no SG rung analog.

§5.3 — Downstream mapping
Consumers without the RESEARCH extensions treat [?R] and [SPEC] as [?]. Lossless in the conservative direction.

§5.4 — EXTERNAL mode [D] rule
No [D] tag may exit the artifact unless the corresponding retrieved snippet is first written to the CES (§8.2). Model memory is never [D].

§5.5 — INTERNAL mode restriction
[D] and [R] are unavailable in INTERNAL mode. Nothing in parametric-only mode is directly verifiable. The ceiling (70) is the honest cap.

§6 — THE CONFIDENCE FORMULA
§6.1 — Formula
text
confidence = ceiling − (20 × SPEC_count) − (10 × ?_count) − (5 × ?R_count), floored at 0

ceiling ∈ {60, 70, 90, 100} per §2.2
SPEC_count, ?_count, ?R_count: counted from the gap_map claim tags
Source: SB-fixed — the penalty ladder mirrors the declared tag-strength ladder in decreasing steps (20 > 10 > 5). Review at ≥ 10 evidence rows.

§6.2 — Arithmetic line
Every emitted score displays its own arithmetic. A score whose arithmetic cannot be displayed is invalid and does not exit the cycle.

text
confidence: 35 = 70 − 20×1 − 10×1 − 5×1
Every term is countable in-context.

§6.3 — Boundary conditions
Condition	Behavior
Empty gap map (0 claims)	Cycle invalid; artifact carries Notices: empty-gap-map; invariant (a) fails
Floor reached	Artifact carries floor-reached: true and a Notices entry naming the dominant penalty term
Claim count > 15 without clustering	Cycle invalid; invariant (a) fails
Zero is never silently emitted.

§6.4 — Verification level
text
Verification-level: self-verified | independent-verified
Mode + applicable-classes	Required level
INTERNAL, any	self-verified (ceiling 70 caps below most build thresholds)
EXTERNAL, empty applicable-classes	self-verified
EXTERNAL, non-empty applicable-classes	independent-verified
§6.5 — Applicable-classes
Every artifact declares its applicable consequence classes (SB §4.2, classes 1–9) at cycle start.

Domain scope	Default applicable classes
Software / protocol	3, 4
Cognitive / behavioral	1 (if user-facing), 5
Physical / hardware	1, 6
Hybrid	Union of relevant sets
Deployments may extend the list; they may not remove a class that applies. When the default is inherited rather than declared, the artifact carries Notices: density-default-inherited.

§7 — THE RESEARCH ARTIFACT
Complete projection of SB §5.1. The artifact is SB-governed (a score), not BP-governed (a document). The Build State block governs RESEARCH the protocol, not each artifact RESEARCH produces.

yaml
schema_version: RESEARCH_ARTIFACT_SCHEMA_v3.1

Score:
  # ── IDENTITY & VERSIONING ──────────────────────────────
  Score-ID:              [UUID]
  Version:               [integer ≥ 1]
  Supersedes:            [prior ID+version, or NONE]
  Version-trigger:       new version iff {subject, subject-scope, mode,
                         density, gap_map, confidence} changes;
                         metadata changes do not trigger

  # ── SUBJECT ────────────────────────────────────────────
  Subject:               "[concept, named]"
  Subject-scope:         "[claim set, ≤ 15 or clustered]"
  Subject-check:
    wrong:               pass | fail
    partial:             pass | fail
    drift:               pass | fail | not-checked
  prior-cycle-exists:    true | false

  # ── SCALE ──────────────────────────────────────────────
  Scale:
    Name:                Confidence
    Kind:                objective
    Range-min:           0
    Range-max:           {60 | 70 | 90 | 100}
    Divisions:           1
    Endpoint-min:        no externally verified claim
    Endpoint-max:        all material claims [D]-verified
    Tolerance:           N/A
  Scale-check:
    wrong:               pass | fail
    coarse:              pass | fail
    fine:                pass | fail
    ambiguous:           pass | fail
  Position-check:
    agreement:           pass
    method:              computed-by-formula

  # ── PURPOSE ────────────────────────────────────────────
  Purpose:
    T:                   "artifact declares a score a build consumer
                          can act on"
    R:                   [compare-to-ceiling, compare-to-threshold,
                          compare-to-prior]
    tau:                 "artifact emitted with §7 populated and
                          arithmetic displayed"
    mode:                foundational
    c:                   uniform
    mu:                  not-needed
    lambda:              medium
  Direction:             higher-is-better
  Purpose-check:
    undeclared:          pass
    tau:                 pass
    circular:            pass
    current:             pass
    mode-verified:       pass

  # ── POSITION & ARITHMETIC ──────────────────────────────
  Position:              [integer]
  confidence_arithmetic: "[displayed]"
  floor-reached:         true | false

  # ── TIMING ─────────────────────────────────────────────
  Made-at:               [ISO 8601, or UNAVAILABLE if no time source]
  Valid-until:           [ISO 8601, or N/A]
  Valid-until-source:    design-choice — 7 days is the typical
                         decision-horizon for concept-to-build
                         transitions; review at ≥ 10 evidence rows

  # ── CONSEQUENCE CLASSES ────────────────────────────────
  Applicable-classes:    [list 1–9, or empty]
  Applicable-classes-source: deployment-declared | default-inherited
  Class-extensions:      NONE
  Threshold-sources:
    confidence-weights:  SB-fixed — weights mirror tag-strength ladder
    valid-until:         SB-fixed — 7 days per field above
    decomposition-max:   SB-fixed — 15, working-memory bound
    axes-threshold:      SB-fixed — 2-of-3, precision-recall balance
    class-4:             N/A

  # ── CHECKS SUMMARY ─────────────────────────────────────
  Check-1-result:        pass | fail
  Check-2-result:        pass | fail
  Check-3-result:        pass | fail
  Contest-status:        uncontested | contested | resolved-by-*

  # ── SCORER & VERIFIER ──────────────────────────────────
  Scorer:                [model + mode]
  Verified-by:           [self | independent-name]
  Verification-level:    self-verified | independent-verified

  # ── RESEARCH-SPECIFIC ──────────────────────────────────
  mode:                  INTERNAL | EXTERNAL
  density:               HIGH | MED | LOW
  low_density_gate:      true | false
  falsification:         "[primary, ≤ 18 words]"
  secondary:             "[risk, or DECLINED: reason]"
  gap_map:               {known: A, inferred: B, unknown: C, total: N}
  confidence:            [integer]
  citation_ref:          [source_ids, or null]
  ces_payload:           true | false
  atomicity-confidence:  LOW | MOD | HIGH

  # ── NOTICES ────────────────────────────────────────────
  Notices:               [flags]
§7.1 — BYPASS schema
When a companion protocol fires BYPASS (Annex A), the artifact is a distinct schema, not a variant:

yaml
BYPASS-SCHEMA:
  schema_version:  RESEARCH_BYPASS_SCHEMA_v3.1
  mode:            BYPASS
  research_executed: false
  ima_tag:         [Anchor | Leap]
  rationale:       "Grounded concept — tethered by RES"
  ledger_entry:    written
  confidence_ceiling: not_applicable
A consumer receiving mode: BYPASS knows research was bypassed, not broken. N/A is not used in required fields.

§7.2 — Word ceiling
The artifact is compact by word ceiling: ≤ 60 words across value fields. If the falsification field alone exceeds 20 words, it truncates to 18 and the full statement writes to CES as falsification_full.

§8 — LEDGER, HANDOFF, CES
§8.1 — Ledger scope
The ledger is session-scoped, keyed by concept_id. Cross-session retrieval requires explicit tool availability and is a separate operation, not part of a cycle.

Ledger entries are Directed Relations (a claim → its source; not symmetrical).

§8.2 — Citation Evidence Stream (CES)
The CES is a separate stream with no length ceiling, traveling alongside the artifact. It carries all raw evidence produced under the show-your-work rule.

CES entry per [D] claim:

yaml
source_id:    [N]
url_or_doi:   [verified URL or DOI — from an actual retrieval this cycle]
snippet:      "[minimal excerpt, ≤ 50 words, verbatim]"
claim_ref:    [claim identifier from gap_map]
tag_granted:  [D]
hash:         [SHA-256 of snippet — computed only where code execution
               exists; otherwise HASH: UNAVAILABLE — no execution runtime]
The artifact references CES via citation_ref. Empty CES (INTERNAL mode): citation_ref: null.

§8.3 — Storage tiers
Tier	Implementation	Available when
1	Vector DB (ChromaDB or equivalent)	Persistent-storage runtimes; full relevance retrieval
2	Flat file (JSON or Markdown ledger)	Container runtimes; full record, linear retrieval
3	Session-only	No file system; declared: LEDGER: SESSION-ONLY — no decay tracking this cycle
Init declaration: LEDGER INIT: [tier + implementation] | Path: [if any] | Session: [id].

§8.4 — Epistemic Decay Protocol
Audit triggers: RESEARCH: AUDIT, or re-encounter of a previously researched concept_id. Never autonomous — session architectures have no background processes.

On audit, per [D] entry — executable only where fetch tools exist:

Re-fetch URL → compare stored hash where hashes exist, else compare snippet text.

On mismatch or dead URL: degrade [D] → [?] in the ledger; write TAG_DEGRADATION_EVENT {timestamp, source_id, old_tag, new_tag, reason, downstream_claims}; propagate one-tier degradation to all downstream claims citing the source; surface: DECAY EVENT: source [N] degraded [D]→[?]. [N] downstream claims affected. Re-injection recommended.

On runtimes without fetch tools: DECAY AUDIT: UNAVAILABLE — no retrieval tools on this runtime, declared, never simulated.

§8.5 — Handoff
To Build Protocol: the artifact is SB-governed. BP does not apply the Build State block requirement to individual artifacts. The artifact is handed to the build as a constraint block.

To SB consumers: confidence is a 0–100 integer. Divide by 100 for FSVE ratio. Maps to SG EHG bands as HIGH ≥ 70, MODERATE 40–69, LOW < 40.

Ceiling propagation. No downstream consumer may upgrade a constraint above its declared confidence_ceiling. An INTERNAL-mode claim carries 70 forever.

Version guard. Schema-vs-consumer version mismatch is declared and blocks injection until confirmed. No silent schema migration.

§8.6 — Constraint block format
text
CONSTRAINT_BLOCK:
  source_id / claim / tag / source_mode
  confidence_at_research: [integer + arithmetic]
  confidence_ceiling: [integer]
  relevance_score: [N — counted]
  session_id / timestamp
§8.7 — GTL and MEASURE feeds
Every UNKNOWN-category claim and every [SPEC] claim auto-populates a Ground Truth Ledger with a concrete verification method (fetch the named source class · run the test · consult the named domain expert).

Each completed cycle emits one evidence row: {date, mode, density, gate_fires, tag_census, confidence + arithmetic, verdict: blank}.

§9 — OPERATIONAL MODES
§9.1 — Mode selection tree
Execute in order:

Architect declared a mode (MODE:INTERNAL or MODE:EXTERNAL)? Use it. Stop.

Runtime capability check: are retrieval tools (web search/fetch or equivalent APIs) actually present on this runtime? Checked, never assumed.

Present → EXTERNAL default. Stop.

Absent → INTERNAL. Stop.

If STATE:FRICTION (DSP) or a FRICTION band is active, default flips to INTERNAL with a one-line offer: FRICTION declared — defaulting INTERNAL. Override: MODE:EXTERNAL.

§9.2 — INTERNAL mode
Mechanism: model's parametric knowledge only.

Tags available: [S] (with or without source annotation), [?R], [SPEC], [?]. [D] and [R] are unavailable.

Ceiling: 70.

Floor: 0.

§9.3 — EXTERNAL mode
Mechanism: structured queries via the Query Adapter; retrieved text ingested before any tag is granted.

Tags available: full registry. [D] requires show-your-work via §5.4.

Ceiling: 100.

Floor: 0.

§9.4 — Query Adapter
Template (carried):

text
Primary axis:       [core mechanism of the concept / its tether]
Analogical axis:    [known isomorphic system]
Falsification axis: [anticipated failure mode]
Domain scope:       [Software/Cognitive/Physical/Hybrid]
Minimum one query per phase: Phase 1 targets prior art; Phase 2 targets failure cases, retractions, negative results; Phase 3 targets claim-level verification.

Runtime bindings:

Chat runtimes with web tools: natural-language search queries built from the axes; full-page fetch for verification reads.

API runtimes: Tavily {"query": "[primary] [analogical]", "search_depth": "advanced", "max_results": 5} at ≤ 1 request/second; ArXiv ti:[primary] AND abs:[analogical] with 3-second spacing. Rate limits apply only where these APIs are the binding in use.

No retrieval tools: EXTERNAL mode is unavailable; the tree (§9.1) already routed to INTERNAL.

§9.5 — Result ingestion
Extract title, URL/DOI, date, key passage → assign sequential source_id per cycle → pass through CIG v2.0 before any tag is granted → retrieved text that cannot be matched to query intent tags [?] and is excluded from [D] claims → retrieval gaps (rate limits, dead links) recorded in the CES.

§10 — TRIGGER MECHANICS
§10.1 — Manual trigger (primary)
RESEARCH: [QUERY] fires at any point, in any configuration, no companion required.

Without a companion tag, the concept is treated as [Warp]-equivalent for mode selection and phase execution.

Mode may be declared inline: RESEARCH: [QUERY] MODE:INTERNAL or MODE:EXTERNAL. Declared mode wins.

RESEARCH: AUDIT triggers the decay audit (§8.4).

§10.2 — Pipeline triggers
Companion-driven triggering (AUTO-TRIGGER, BYPASS, HALT handling) lives in Annex A and activates only when a companion protocol is detected. Core sections make no reference to companion mechanics beyond this pointer.

§10.3 — Citation Evidence Stream
EXTERNAL mode generates evidence that cannot fit in the compact artifact. All evidence produced under the show-your-work rule writes to the CES. The artifact references CES via citation_ref. Empty CES (INTERNAL mode): citation_ref: null.

§11 — MIGRATION FROM RESEARCH v2.0
All v2.0 sections are dispositioned here. Nothing is silently dropped.

v2.0 section	Disposition	Where / why
Header bindings	RE-TARGETED	BP v1.0 / SG v0.3.1 / SB v0.6; RESEARCH v3.1 is standalone
§0 Tag Registry	AMENDED	§5 — coarsening from SG declared; INTERNAL [D] restriction carried; [?R]/[SPEC] retained
§1 Purpose + NBP Declarations	AMENDED	§P — purpose/τ/invariant declared; falsifiability declarations retained in §12
§2.1 Normal Execution Sequence	MOVED	Annex A — companion coupling out of core
§2.2 Citation Evidence Stream	CARRIED	§10.3, §8.2
§2.3 BYPASS Protocol	MOVED	Annex A — record, signal, justification whole
§2.4 Halt Protocol	MOVED	Annex A
§2.5 Manual Trigger	PROMOTED	§10.1 — now the primary, standalone entry
§3 Mode Selection Tree	AMENDED	§9.1 — RCP check first; DSP declarations replace numeric tension
§3.1 INTERNAL / §3.2 EXTERNAL	AMENDED	§9.2–9.3 — ceilings/floors carried; INTERNAL tag set corrected
§3.3 Query Adapter	AMENDED	§9.4 — template carried; API formats demoted to bindings
§3.4 Result Ingestion	CARRIED	§9.5
§4 Phase 1 + LOW DENSITY GATE	AMENDED	§4.1 — axes, filter, gate carried; ±1-tier standard replaced by named-evidence standard
§4 Phase 2	AMENDED	§4.2 — thresholds, FALSIFIED flag, primary/secondary carried
§4 Phase 3	AMENDED	§4.3 — decomposition rules carried; percentages → counts
§5 CIG v2.0	AMENDED	§5, §6 — two-stream + show-your-work carried; hash RCP-conditional; snippet ≤ 50 words; confidence formula made countable
§6.1 Research Artifact	AMENDED	§7 — schema v3.1; word ceilings; confidence_arithmetic field; complete SB §5.1 projection
§6.2 CES / Ledger / Decay	AMENDED	§8 — storage tiers; decay protocol RCP-conditioned; ledger session-scoped
§6.3 BYPASS/ABORT records	CARRIED	§7.1, Annex A
§7 Handoff	AMENDED	§8.5 — ceiling propagation carried; GTL + MEASURE feeds added
§8 Integrity Record	SUPERSEDED	§13 — v3.1 record
New in v3.1: §0 reflexivity rule · §P.2 reachable τ · §P.3 invariant · §2.2 four-value Range-max · §3 purpose of the score · §4.3 atomicity countable proxy · §5.2 coarsening declaration · §6.3 boundary conditions · §7 complete SB §5.1 projection · §7.1 BYPASS schema · §8.1 session-scoped ledger.

§12 — FALSIFIABILITY DECLARATIONS
The protocol's own epistemic ground.

Claim	Tag	Status
The three-phase engine produces accurate Prior Art Density assignments	[?]	UNCALIBRATED — 0 evidence rows logged. Density scoring is heuristic until ≥ 10 rows exist and the Architect's test regime reviews them.
Adversarial Falsification identifies the strongest falsification risk	[?]	UNCALIBRATED — single-operator heuristic; same review condition.
The Gap Map distribution is meaningful at ≤ 10 claims decomposed	[S]	Structurally sound; counts at low claim totals are coarse but honest.
The show-your-work rule prevents fabricated [D] in EXTERNAL mode	[S]	Structurally prevents fabricated [D] in EXTERNAL mode; cannot prevent parametric confabulation in INTERNAL mode — the 70 ceiling is the control.
Each completed cycle emits one evidence row (§8.7). These declarations are reviewed against accumulated rows by whatever test regime the Architect adopts.

§13 — INTEGRITY RECORD
text
Version:            RESEARCH v3.1
Architect:          Sheldon K. Salmon
Built by:           Claude, at Architect charge, under BP v1.0
Supersedes:         RESEARCH v2.0 — all modules dispositioned in §11
Standalone:         YES — no companion required; SG/SB/BP are available
                    standing frameworks, not dependencies

Purpose:            §P.1
τ:                  §P.2 — reachable by protocol author
Invariant:          §P.3 — declared
Reflexivity rule:   §0 — declared foundational

Schema version:     RESEARCH_ARTIFACT_SCHEMA_v3.1
SB compliance:      §7 projection complete; three checks pass
SG grounding:       §0 traces primitives; §4 declares composition rule
BP lifecycle:       governed by BP; not a BP document itself

Audit status:       UNAUDITED — fresh-context VSP audit required before seal.
Silent omissions:   ZERO — §11 disposition table complete.
Confabulated values: ZERO — every count in this document is countable in-context.
§14 — ANNEX A — COMPANION BINDING
Activates only when a companion protocol is detected at first fire.

Companion detection: COMPANIONS: [BP | SG | SB | none] — checked against context, never assumed. Only detected annex bindings activate.

Valid configurations: RESEARCH solo (manual trigger, §10.1) · RESEARCH + BP (handoff §8.5) · RESEARCH + SG (structural read of concept) · RESEARCH + SB (score validation) · all.

Annex A.1 — Pipeline triggers
BYPASS: when a companion protocol fires BYPASS (grounded concept, no research needed). The artifact uses BYPASS-SCHEMA (§7.1). Explicit BYPASS signal to any build consumer. Ledger bypass entry {timestamp, concept_id, companion_tag, status: BYPASS, rationale}. Grounded concepts don't need cycles; the minimal record preserves auditability without execution cost.

AUTO-TRIGGER: when a companion tag requires research. Full cycle fires. The companion's tether clause seeds the Query Adapter's primary axis.

Halt contract: on COMPANION_HALT: [stage, reason], RESEARCH does not fire. Ledger abort record {timestamp, concept_id: null, halt_reason, research_status: ABORTED}. Surfaced: RESEARCH ABORT: companion halted at [stage]. No concept reached research. Cycle skipped.

Return path: the Research Artifact appends to the companion block as research_ref. Companion translation gates consume the verdict.

Annex A.2 — Full handshake
text
HANDSHAKE:
  protocol:              RESEARCH
  version:               v3.1
  standalone:            true
  exports:               Research Artifact (§7), Constraint Blocks (§8.6),
                         CES evidence
  consumes (optional):   companion-tagged blocks; context from BP/SG/SB
  confidence_semantics:  0–100 integer; ÷100 for FSVE; SG EHG bands
                         HIGH ≥ 70 / MOD 40–69 / LOW < 40
  non_suspendable_floor: Law 6 (Runtime Honesty); CAR constitutional laws
§15 — CITATIONS
Heuer, Richards J. Jr. (1999). Psychology of Intelligence Analysis. CIA Center for the Study of Intelligence.

Liu, N. F. et al. (2023). "Lost in the Middle: How Language Models Use Long Contexts." [S — attributed from model memory; verify before citing onward.]

Supporting: Joint Military Intelligence College, Beneath the Surface · FBI Law Enforcement Bulletin, "Perspective: Need for Critical Thinking in Police Training," May 2020 · DIA, A Tradecraft Primer · CIA, Analytic Culture in the U.S. Intelligence Community.

END OF SPECIFICATION — RESEARCH v3.1