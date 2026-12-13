SCORING BEDROCK v0.6
Status: DRAFT · UNAUDITED · post-red-team + interface-audit revision
Author: Sheldon K. Salmon (ORCID 0009-0005-8057-5115) · AionSystem
Date: 2026-10-09
Grounding: STRUCTURAL GRAMMAR (revised_v2, post-purpose-metric)
Changelog v0.5 → v0.6: Red-team v0.5 findings (SBRT5-01 through SBRT5-12) and interface-audit findings (IA-01 through IA-10) applied. §5.1 is now a complete projection of §1–§4: every requirement has a field, every field traces to a requirement. Three unique HIGHs resolved: individual class-4 threshold (§4.2), applicable classes field (§5.1), check results field (§5.1). §15 SB Default Registry added. See §14 for the fix record.

§0 — What this is
§0.1 One sentence
A score is a subject placed on a scale, under a purpose.

Three parts. Not five. Not thirteen. Three.

§0.2 Why three parts
Every named scoring "part" collapses to one of the three:

Named part	Which of the three it is
Confidence, certainty	Position on the scale
Validity	Whether the scale is the right scale
Completeness	Whether the subject is fully identified
Consistency	Whether two scales are the same scale
Risk	Consequence of a wrong position
Evidence strength	Support for the position
Calibration, precision, accuracy	Whether positions match reality
The collapse table is exhaustive. No named scoring part has surfaced that is not one of subject, scale, or purpose.

[R] Rung 3 — the collapse follows from the definitions in §1–§3.

§0.3 Scope
SB is:

A framework for checking whether a number is a score.

Domain-agnostic. It applies wherever a score appears.

Bedrock. Three parts, three checks, one invariant.

Structural. Every part traces to an SG primitive; no new grammar.

Complete: §5.1 is a complete projection of §1–§4.

SB is not:

A statistics framework.

A machine-learning framework.

A domain-specific framework.

A replacement for the SG.

[S] Rung 2 — the scope claims are the framework's design choice.

§0.4 FSVE disposition
FSVE (v1.4 through v4.4) is shelved. Reasons: required math beyond high-school to verify; no invariant declared; regressive purpose chain. SB replaces it. See §14.

[M] Rung 4 — sourced to this document.

§0.5 Declared sources — and what this rule is
Any numeric threshold, duration, or consequence boundary in SB requires a declared source. Three source types are permitted:

SB-fixed. Declared by SB. Subject to the same design-choice discipline as any scorer's declaration. SB's defaults carry rationales and are registered in §15.

Domain-authority-fixed. Declared by an external authority (standards body, regulator, professional society) and cited by the score.

Declared-design-choice. The scorer declares the value with a one-line rationale, visible in the score.

No threshold may be declared without a source. The source appears in the score's Threshold-sources field (§5.1).

Visibility is the mechanism. Constraint is not. SB's design choice is to make threshold selection auditable, not to constrain it externally.

SB's own defaults are design-choice declarations. SB does not exempt itself from the declared-source rule. The framework's fixed values carry rationales (§15) and are revisable.

[R] Rung 3 — the class fix follows from SBRT4-01, SBRT4-08, SBRT5-03.

§1 — The subject
§1.1 What a subject is
The subject is what is being scored. Not what the number is about — what the score is about.

[D] Rung 4 — definitional.

§1.2 The three subject failures
Wrong subject — you scored something other than what you meant.
Partial subject — you scored part and reported it as whole.
Drifted subject — the subject changed since the score was made.

Failure	Test	Field for result
Wrong subject	Does the score describe the thing it claims?	Subject-check.wrong
Partial subject	Does the score cover the whole, or a part as whole?	Subject-check.partial
Drifted subject	Has the subject changed since made-at?	Subject-check.drift
[R] Rung 3 — the three failures follow from the definition. Field correspondence is required by IA-01.

§1.3 Declaring a subject
Two distinct fields:

Subject — the subject identification: "The fuel efficiency of car VIN-X."

Subject-scope — the set of instances the subject covers: "{this car, whole vehicle, standard cycle}."

Both are required.

If either field is empty, there is no subject. A number without a subject is not a score.

[D] Rung 4 — format follows from §1.2 and IA-03.

§2 — The scale
§2.1 What a scale is
The scale has two components:

Range — span from minimum to maximum.

Divisions — how finely the range is divided.

Direction ("which end is good") is not a scale component. It is a Relation(Purpose, Scale) — the connection between the purpose and the scale.

[R] Rung 3 — the correction follows from SG §II (Relation) and §IV (Bound, Container).

§2.2 Two kinds of scale
Objective scale. Two qualified scorers on the same subject land at the same position.

Subjective scale. Two qualified scorers may land at different positions within a declared tolerance.

Every scale declares which kind it is.

[R] Rung 3.

§2.3 The three scale failures
Failure	Test	Field for result
Wrong scale	Does the scale measure what the purpose cares about?	Scale-check.wrong
Coarse scale	Can two subjects that matter differently land on the same point?	Scale-check.coarse
Fine scale	Does extra precision change any decision?	Scale-check.fine
[R] Rung 3.

§2.4 Declaring a scale
Each of the following is a required sub-field of the score's Scale field:

text
Scale:
  Name:                [name]
  Kind:                objective | subjective
  Range-min:           [value]
  Range-max:           [value]
  Divisions:           [N] equal steps
  Endpoint-min-meaning: [one sentence]
  Endpoint-max-meaning: [one sentence]
  Tolerance:           [range] + [source]
All sub-fields required. Empty sub-field → no scale.

IA-04 fix — sub-fields required. The Scale field is not a string; it is a structured object with these sub-fields. Tolerance is required if Kind = subjective, and its source follows §0.5.

[D] Rung 4 — format follows from IA-04.

§3 — The purpose
§3.1 What a purpose is
The purpose is why this scale, for this subject, now. Declared using the SG purpose tuple:

text
P = (T, R, τ, mode, c, μ, λ)
Field	Meaning	Required?
T	Target	Required
R	Relevance — which operations apply	Required
τ	Termination	Required
mode	Termination mode	Required
c	Cost	Optional (may be "uniform")
μ	Exchange	Optional (only if c is a vector)
λ	Discount	Optional (default medium)
[R] Rung 3 — from SG purpose metric (CS-88 through CS-101) + SG §XIII.5.

§3.2 The three purpose failures
Failure	Test	Field for result
Undeclared	Is a purpose stated?	Purpose-check.undeclared
Moved	Is the stated purpose still the purpose?	Purpose-check.moved
Circular	Does the purpose refer to anything outside itself?	Purpose-check.circular
[R] Rung 3.

§3.3 Declaring a purpose
Each of the following is a required sub-field of the score's Purpose field (with exceptions per §3.1):

text
Purpose:
  T — Target:         [one sentence]
  R — Operations:     [list]
  τ — Termination:    [one sentence]
  mode — Mode:        foundational | regressive | circular
  c — Cost:           [per operation, or "uniform"]
  μ — Exchange:       [scalar or "not needed"]
  λ — Discount:       [low / medium / high]
Direction (Relation(Purpose, Scale)): [higher/lower] is better
IA-05 fix — purpose sub-fields required. The Purpose field is a structured object.

If mode is regressive, valid-until must be capped per §5.1.
If mode is circular, Check 3 fails.

[D] Rung 4 — format follows from IA-05.

§4 — The three checks
§4.1 The rule
Three checks. One per part.

Check 1 — Subject check.

Does the subject description match what the number is about? (Subject-check.wrong)

Does the score cover the whole, or a part as whole? (Subject-check.partial)

Has the subject changed since made-at? (Subject-check.drift)

Check 2 — Scale-and-Position check.

Is the scale the right scale for the purpose? (Scale-check.wrong)

Are the scale's divisions appropriate? (Scale-check.coarse, Scale-check.fine)

Does the scale have unambiguous endpoints? (Scale-check.ambiguous)

For objective scales: would a second qualified person land at the same position? (Position-check.agreement)

For subjective scales: would a second qualified person land within the declared tolerance? (Position-check.tolerance)

Check 3 — Purpose check.

Is a purpose declared? (Purpose-check.undeclared)

Does it have a τ? (Purpose-check.tau)

Is it non-circular? (Purpose-check.circular)

Is it still current? (Purpose-check.current)

Is the termination mode correctly declared? (Purpose-check.mode-verified)

IA-01 fix — every sub-check has a field. Each sub-check result is stored in the score (§5.1). No check result is silent.

SBRT5-09 — mode-correctness. The Purpose-check.mode-verified sub-check tests whether the mode declaration is internally consistent (regressive modes produce shorter valid-until; circular modes fail). Whether the mode is correct is a §10 scope limit — SB cannot test mode-fit, only mode-declaration-consistency.

[D] Rung 4 — the checks are the framework's core mechanism.

§4.2 Fixed consequence-class list
Nine classes. Each deployment declares which apply (§4.8).

Class	Name	Trigger
1	Physical harm	Wrong position could contribute to injury, illness, death, or loss of physical function
2	Legal liability	Wrong position could expose to regulatory sanction, criminal exposure, or contractual breach
3	Irreversible decision	Wrong position could trigger a decision that cannot be undone
4	Significant financial loss	Wrong position could cause monetary loss above the applicable threshold (see below)
5	Rights impact	Wrong position could deny or restrict rights, opportunities, or access
6	Safety-critical systems	Wrong position feeds into a system whose failure mode causes physical harm
7	Environmental harm	Wrong position could contribute to damage to ecosystems, species, or long-lived environmental systems
8	Reputational harm	Wrong position could materially damage a person's or organization's reputation in a way difficult to reverse
9	Systemic risk	Wrong position feeds into a system where failure could cascade to other systems
Class-4 threshold.

For organizations:

The higher of (a) 5% of the organization's annual operating budget, or (b) 30 days of normal operation cost.

For individuals:

SBRT5-01 fix. Class-4 thresholds for individuals are domain-authority-fixed. The threshold is sourced from a declared standard — tax authority, credit regulator, benefits authority, or the applicable domain's professional standard. SB does not provide an SB-fixed default for individuals, because "operating budget" and "normal operation" are undefined for persons. Deployments scoring individuals must cite their source per §0.5.

If no applicable domain-authority source exists for a deployment that scores individuals, the deployment declares a design-choice source with a rationale. The absence of a source is visible in the score (Threshold-sources.class-4 = "none declared"), and the score is flagged Thresholds-undeclared.

SBRT3-06 (carried) — retroactive tier shift. If a score declared at one tier is used at a higher tier, it must be re-declared at that tier before use.

§4.3 What passing means
Checks passed	What the number is
All three	A score
Any one fails	Not a score
Scorers disagree	Contested (see §4.7)
No middle category between score and non-score.

[D] Rung 4.

§4.4 Why three checks
The three checks correspond to the three parts. Check 2 is compound (scale + position) because position is a placement on the scale.

[R] Rung 3.

§4.5 Running the checks — worked example
Claim: "The fuel efficiency of this car is 42 mpg."

Check 1 — Subject. Subject: "fuel efficiency of car VIN-X." Scope: {this car, whole vehicle, standard cycle}. Wrong: no. Partial: no. Drift: no. Pass.

Check 2 — Scale-and-Position. Scale: mpg, objective, 0–100, 1 mpg divisions. Wrong: no. Coarse: no. Fine: no. Ambiguous endpoints: no. Position 42 on standard EPA cycle, independently verified (class 4 applies). Pass.

Check 3 — Purpose. T = "choose most efficient among 5." τ = "a car is ranked highest." mode = foundational. Non-circular. Current. Mode-verified (foundational matches no observed purpose change). Pass.

All three pass → 42 mpg is a score.

[R] Rung 3.

§4.6 Consequence-class verification requirement
A number in any applicable consequence class without independent verification is not a score. The applicable classes are stored in the score's Applicable-classes field.

[R] Rung 3.

§4.7 Contested scores
If two qualified scorers disagree on whether the checks pass, the score is contested and not usable until resolution. Resolution options:

Majority. A third qualified scorer is added.

Higher bar. The stricter reading wins.

Authority. A declared authority resolves.

IA-07 fix — contest status stored. The score's Contest-status field records: uncontested | contested | resolved-by-majority | resolved-by-higher-bar | resolved-by-authority.

[R] Rung 3.

§4.8 Class extension and applicable-classes declaration
Applicable classes required. Every score declares which of the nine classes apply to it in the Applicable-classes field. A score produced without an applicable-classes declaration is not a score.

Deployments may extend the list with a declared-source declaration (§0.5). Extensions are recorded in the score's Class-extensions field.

Deployments may not remove a class that applies.

SBRT5-06 fix — aggregation can introduce new classes. When scores are aggregated (§5.2), the aggregation itself is classified against §4.2. The aggregate's class is the maximum of (component classes, aggregation class).

[R] Rung 3 — the field requirements follow from IA-02, IA-10, SBRT5-02, SBRT5-06.

§5 — The number
§5.1 The complete score — a projection of §1–§4
IA-01, IA-02, IA-03, IA-04, IA-05, IA-06, IA-07, IA-08, IA-10 fix. Every requirement in §1–§4 has a field. Every field traces to a requirement. No orphans in either direction.

text
Score:

  # ── IDENTITY & VERSIONING ──────────────────────────────
  Score-ID:           [UUID or stable identifier]
  Version:            [integer, starting at 1]
  Supersedes:         [prior Score-ID + version, or NONE]

  # ── SUBJECT (§1) ────────────────────────────────────────
  Subject:            [subject identification]
  Subject-scope:      [set of instances covered]
  Subject-check:
    wrong:            pass | fail | contested | self-assessed
    partial:          pass | fail | contested | self-assessed
    drift:            pass | fail | contested | self-assessed

  # ── SCALE (§2) ──────────────────────────────────────────
  Scale:
    Name:             [name]
    Kind:             objective | subjective
    Range-min:        [value]
    Range-max:        [value]
    Divisions:        [N]
    Endpoint-min:     [meaning]
    Endpoint-max:     [meaning]
    Tolerance:        [range] + [source]    (required if subjective)
  Scale-check:
    wrong:            pass | fail | contested | self-assessed
    coarse:           pass | fail | contested | self-assessed
    fine:             pass | fail | contested | self-assessed
    ambiguous:        pass | fail | contested | self-assessed
  Position-check:
    agreement:        pass | fail | contested | self-assessed | independent
    tolerance:        pass | fail | contested | self-assessed | independent   (subjective scales)

  # ── PURPOSE (§3) ────────────────────────────────────────
  Purpose:
    T:                [one sentence]
    R:                [list]
    tau:              [one sentence]
    mode:             foundational | regressive | circular
    c:                [per operation, or "uniform"]
    mu:               [scalar or "not needed"]
    lambda:           [low | medium | high]
  Direction:          higher-is-better | lower-is-better    (Relation(Purpose, Scale))
  Purpose-check:
    undeclared:       pass | fail | contested | self-assessed
    tau:              pass | fail | contested | self-assessed
    circular:         pass | fail | contested | self-assessed
    current:          pass | fail | contested | self-assessed
    mode-verified:    pass | fail | contested | self-assessed

  # ── POSITION ────────────────────────────────────────────
  Position:           [the number, on the scale]

  # ── TIMING ──────────────────────────────────────────────
  Made-at:            [ISO 8601]
  Valid-until:        [ISO 8601]
  Valid-until-source: SB-default | domain-authority | design-choice | regressive-capped

  # ── CONSEQUENCE CLASSES (§4.2) ──────────────────────────
  Applicable-classes: [list of class numbers 1–9]
  Class-extensions:   [list of extension declarations, or NONE]
  Threshold-sources:
    class-4:          SB-default-org | domain-authority | design-choice | none-declared
    valid-until:      (per Valid-until-source)
    subjective-tol:   (per Scale.Tolerance.source, or N/A)
    [other]:          [as applicable]

  # ── CHECKS SUMMARY ──────────────────────────────────────
  Check-1-result:     pass | fail | contested
  Check-2-result:     pass | fail | contested
  Check-3-result:     pass | fail | contested
  Contest-status:     uncontested | contested | resolved-by-majority | resolved-by-higher-bar | resolved-by-authority

  # ── SCORER & VERIFIER ───────────────────────────────────
  Scorer:             [name, method]
  Verified-by:        [name, method — required if any class applies]
  Verification-level: [practitioner | specialist | specialist-plus-attestation | specialist-plus-authority]   (see §5.5)

  # ── NOTICES ─────────────────────────────────────────────
  Notices:            [list of flags — e.g., "Thresholds-undeclared", "Self-assessed-check", "Regressive-mode-capped"]
IA-08 fix — Valid-until-source. The cap applied to valid-until is declared.

IA-06 fix — Threshold-sources. Every threshold's source is stored.

IA-03 fix — Subject-scope. Distinct field.

IA-04 fix — Scale sub-fields. Required.

IA-05 fix — Purpose sub-fields. Required.

IA-07 fix — Contest-status. Stored.

IA-10 fix — Class-extensions. Stored.

SBRT5-04 fix — Versioning triggers. A new version is created if any of the following changes: Subject, Subject-scope, Scale (any sub-field), Purpose (any sub-field), Direction, Position, Applicable-classes, Check results. Changes to metadata fields (Made-at, Scorer, Notices) do not trigger a new version.

SBRT5-05 fix — Comparison of versions. Two versions of the same score are comparable as historical records (the trajectory of the construct), not as current scores (which version is more accurate). The current version supersedes the prior for current use; both are readable for the trajectory.

[D] Rung 4 — the format is a complete projection of §1–§4, per IA-01 through IA-10.

§5.2 Comparison and aggregation
Comparison. Two scores can be compared iff:

Subject-scope matches

Scale matches (all sub-fields)

Purpose matches (all sub-fields)

Verification tier matches

Both are unexpired (unless explicitly historical)

Both have the same Contest-status = uncontested

If any of the six differ, the scores are not comparable without re-scoring to a common frame.

Aggregation. An aggregate of valid scores is a score iff:

All components share the same subject-scope, scale, and purpose

The aggregation method is declared in the purpose

The aggregate is reported with the components visible

The aggregate inherits the highest consequence class of any component, and the aggregation itself is classified against §4.2 (SBRT5-06)

The aggregate's valid-until is the earliest valid-until of any component

If any of the five fail, the aggregate is not a score — it is a statistic.

[R] Rung 3.

§5.3 What to do when a number fails
A — Refuse. State which part failed.

B — Narrow the purpose. If the purpose is the problem, narrow until a scale exists.

C — Repair the subject or scale.

D — Contest. Route to §4.7.

E — Re-declare. If a valid score is used for a different purpose, re-declare it with the new purpose before use.

SBRT4-06 fix (carried) — purpose-mismatched use. A score declared for purpose P is not valid for purpose P'. If used for a different purpose, it must be re-declared with the new purpose.

[R] Rung 3.

§5.4 Structured fields versus strings
Where §5.1 declares a field as a structured object (e.g., Scale, Purpose, Subject-check), the score must fill all required sub-fields. Where a field is a string (e.g., Subject), the string may be free-form within the format declared in §1.3.

Structured fields make the projection mechanical: a validator can check that every sub-field is present without parsing free-form text.

[D] Rung 4.

§5.5 Verification levels
SBRT5-08 fix — per-class qualification levels. The Verification-level field declares the qualification level of the verifier. Minimum levels per class:

Class(es)	Minimum verification level
1, 5	practitioner
2, 4, 6	specialist
3, 7, 8	specialist-plus-attestation
9	specialist-plus-authority
Definitions:

Practitioner — declared expertise in the domain; no formal credential required.

Specialist — formal credential or peer-attested experience in the domain.

Specialist-plus-attestation — specialist plus a second-party attestation.

Specialist-plus-authority — specialist plus external authority sign-off.

SB does not define who qualifies in each domain. That remains a domain question (§10). SB declares the level required per class.

[R] Rung 3 — the levels follow from SBRT5-08.

§6 — The invariant
§6.1 Stated
A score is valid iff:

(a) its subject, scale, and purpose are declared, checkable, and non-vacuous, with the purpose-chain mode and the Direction (Relation(Purpose, Scale)) declared, and all sub-fields of §5.1 populated;

(b) the score is unexpired, and if a consequence class applies, independently verified at the required level, and no qualified scorer has contested it.

[R] Rung 3.

§6.2 What the invariant does
The invariant is what survives every transformation of the scoring mechanism. Any scoring system — however its numbers, scales, purposes, or mechanisms change — the invariant applies.

[R] Rung 3.

§6.3 Corollaries
C1 — No free precision. A number reported with more precision than the scale's divisions allow is not a score. [R] Rung 3.

C2 — No hidden subject. A number whose subject is not stated is not a score. [D] Rung 4 — DR of §1.3.

C3 — No orphaned number. A number whose purpose is not stated is not a score. [D] Rung 4 — DR of §3.3.

C4 — No moved scale. A number whose scale changed between scoring and use is not a score. [R] Rung 3.

C5 — No unmatched comparison. Two numbers on different scales cannot be compared without re-scoring both. [R] Rung 3.

C6 — No aggregate of non-scores. A statistic computed from numbers that are not scores is not a score. [R] Rung 3.

C7 — No expired score. A number used after valid-until without re-verification is not a score. [R] Rung 3.

C8 — No unverified high-stakes score. A number in an applicable consequence class without independent verification at the required level is not a score. [R] Rung 3.

C9 — No contested score. A number with unresolved disagreement among qualified scorers is not a score. [R] Rung 3.

C10 — No silently replaced score. A score whose position, scale, purpose, subject, Direction, applicable classes, or check results have changed is a new version, not a silent replacement. [R] Rung 3.

C11 — No incomplete projection. A score whose §5.1 structured fields are not all populated is not a score. [R] Rung 3 — derivation from (a) and §5.4.

[R] Rung 3 — the tagging is per SG §T3.1.

§7 — Grounding
§7.1 The traces
SB part	SG primitive	Trace type
Subject	Substrate (§II)	Direct
Scale	Bound + Container-Categorize (§IV)	Direct
Divisions sub-mode	Container-Categorize	Declared
Direction	Relation(Purpose, Scale) (§II)	Declared
Purpose	Purpose tuple + termination mode (§XIII.5)	Direct
Score itself	Container-Describe (§XIII, CS-12)	Direct
Versioning	SG §XIV.13-inspired, not identical (see §7.5)	Inspired-by
Aggregation	SG §XII composition (N-ary-Connect applied)	Named-composition
Threshold declarations	Bound parameter	Direct
[R] Rung 3.

§7.2 Collapse Test on Scale
Component	SG primitive	Sub-mode
Range	Bound	Separating
Divisions	Container	Container-Categorize
Scale reduces to Bound + Container-Categorize. Direction is not a scale component; it is Relation(Purpose, Scale).

[R] Rung 3.

§7.3 Collapse Test on Direction
Direction connects two elements: Purpose and Scale. This is a Relation in SG's sense (§II: "connections between elements"). Direction = Relation(Purpose, Scale).

[R] Rung 3.

§7.4 Collapse Test on Aggregation
Aggregation joins N valid scores into one. It is an instance of SG's N-ary-Connect (§XII composition rule 3), applied with the constraints in §5.2. Aggregation is a Named Composition under SG §XIII: Aggregate — Members: N-ary-Connect + Container-Describe (composite score).

SG audit 8 fix — the trace is now declared.

[R] Rung 3.

§7.5 Versioning trace — corrected
SBRT5-07 fix. SB's versioning is inspired by SG §XIV.13 (read-rule-versioning) but not identical.

SG §XIV.13	SB versioning
Reads are bound to the SG's rule version	Scores are bound to their own declaration version
Two reads under different rule versions are not comparable	Two versions of the same score are comparable as historical records
The version is the SG's	The version is the score's
Both use version-binding as a mechanism for preserving comparability discipline. SB's version is a distinct construct, not an inherited one.

SG audit 7 fix — the trace is now honest about the divergence.

[R] Rung 3.

§7.6 What SB inherits from the SG
Tag discipline, evidence rungs, honesty rules (SG §T3.1).

Purpose metric (CS-88 through CS-101).

Termination modes (CS-89, CS-107, §XIII.5).

Drift finding (CS-90).

Collapse Test procedure (§XII).

Named Composition framework (§XIII).

[R] Rung 3.

§7.7 What SB does not inherit
SB does not inherit FSVE. SB does not inherit SG's read-rule-versioning directly (see §7.5).

[M] Rung 4.

§8 — The framework in one page
A score is a subject placed on a scale, under a purpose.

Three checks decide whether a number is a score:

1. Subject check — is this the right subject, at the right scope, with no drift?
2. Scale-and-Position check — is this the right scale? Is the position right? Does the scale have unambiguous endpoints? (Independent verification at the required level for applicable consequence classes.)
3. Purpose check — is the purpose declared, non-circular, current, with a declared termination mode that is internally consistent?

If all three pass, and no qualified scorer contests the result, the number is a score. Otherwise it is not.

A score is always reported with all fields of §5.1 populated: subject, subject-scope, scale, purpose, direction, position, timing, applicable classes, threshold sources, check results, contest status, scorer, verifier, verification level.

Every threshold has a declared source: SB-fixed (registered in §15), domain-authority-fixed, or declared-design-choice.

Comparison requires matching subject-scope, scale, purpose, verification tier, expiry, and contest status. Aggregation requires shared parts, a declared method, visible components, inherits the strictest class of component-or-aggregate, and the earliest expiry.

The invariant: a score is valid iff its parts are declared, checkable, and non-vacuous with the mode declared; and it is unexpired, verified-if-high-stakes at the required level, and uncontested.

Scale = Bound + Container-Categorize. Direction = Relation(Purpose, Scale). Aggregation = N-ary-Connect composed. Versioning is inspired-by SG §XIV.13, not identical.

No new grammar. Every element traces to an SG primitive.

§9 — Open items
O-1. Class extension (§4.8) — requires design-choice declaration, or state-and-cite enough?

O-2. Subjective tolerance — does its source need independent verification?

O-3. Meta-scoring out of scope (§10).

O-4. Minimum viable report format — which fields are essential vs. required?

O-5. Contested-score resolution — which of the three options (§4.7) is the default?

O-6. "Qualified person" — SB declares the required level per class (§5.5), but domain-specific qualification remains outside SB (§10).

O-7. "Observed purpose-change interval" measurement for regressive-mode caps (§5.1).

O-8. Aggregation of scores with different valid-until — earliest-rule too strict?

O-9. Cross-language / cross-cultural scoring — do the six checks translate?

O-10. Versioning trigger list (§5.1) — is the whitelist of non-triggering metadata fields complete?

[?] Rung 0 — all open.

§10 — What this is not, honestly
SB cannot test purpose-fit (SBRT2-01). Check 3 tests whether *a* purpose is declared, non-circular, current, with an internally consistent mode. It cannot test whether that purpose is the right purpose.

SB cannot test scorer qualification in-domain (SBRT2-08 + SBRT5-08). SB declares the required level per class (§5.5). The definition of who qualifies in each domain remains outside SB.

SB cannot test non-vacuity mechanically (SBRT2-09). "Non-vacuous" is a judgment.

SB cannot test mode-fit (SBRT5-09). Check 3 tests mode-declaration-consistency. Whether the mode matches the actual purpose trajectory is a domain question.

Meta-scoring is out of scope (SBRT-09).

"Plain language, not mathematics" (SBRT2-11).

Check 2 is a compound check (SBRT3-05).

§0.5 is mitigation, not closure (SBRT4-08).

SB's own defaults are design-choice declarations (SBRT4-01 class fix). Registered in §15.

[R] Rung 3 — the limits are declared, not hidden.

§11 — What survived
Three-part decomposition. Subject, scale, purpose.

Three-check alignment. Check 2 compound by declaration.

Objective/subjective distinction.

Fixed consequence-class list. Nine classes; extension permitted.

Pass/fail rule. No middle category.

SG primitive traces. Subject, Purpose direct; Scale = Bound + Container-Categorize; Direction = Relation(Purpose, Scale); Aggregation = N-ary-Connect composed.

Corollaries C1–C11.

The invariant. Two clauses: parts and state.

Complete projection. §5.1 → §1–§4, bidirectional.

Default registry (§15).

[R] Rung 3.

§12 — SG audit record (v0.6)
Audit	Result
1. Three-part decomposition	PASS
2. Scale = Bound + Container-Categorize	PASS
3. Direction = Relation(Purpose, Scale)	PASS
4. Invariant × Purpose Chain modes	PASS
5. Tag discipline	PASS
6. "No new grammar"	PASS
7. Versioning trace	PASS after correction. Inspired-by, not identical. §7.5.
8. Aggregation trace	PASS after correction. N-ary-Connect composed. §7.4.
9. Thresholds → Bound	PASS
10. Interface projection	PASS. §5.1 is complete projection of §1–§4.
[R] Rung 3.

§13 — Trajectory
Version	Red-team HIGH	Interface HIGH	Total unique HIGH
v0.1	3	—	3
v0.2	2	—	2
v0.3	2	—	2
v0.4	1	—	1
v0.5	2	2 (1 duplicate)	3
v0.6	0 (target)	0 (target)	0 (target)
The interface audit revealed that section-level HIGH count was converging while interface-level HIGH count was not visible. v0.6's fixes target both. Expected: 0 HIGH across both audit types.

[R] Rung 3.

§14 — Fix record
v0.1 → v0.2 through v0.3 → v0.4 → v0.5 (carried)
See prior versions.

v0.5 → v0.6
Red-team v0.5 findings:

Finding	Severity	Fix
SBRT5-01	HIGH	Class-4 threshold for individuals is domain-authority-fixed. §4.2.
SBRT5-02	HIGH	Applicable-classes field required. §4.8, §5.1.
SBRT5-03	MEDIUM	§15 SB Default Registry added.
SBRT5-04	MEDIUM	Versioning trigger list extended; metadata whitelist declared. §5.1.
SBRT5-05	MEDIUM	Version comparison rule declared. §5.1.
SBRT5-06	MEDIUM	Aggregation class = max(components, aggregation). §5.2.
SBRT5-07	MEDIUM	Versioning trace restated as inspired-by. §7.5.
SBRT5-08	MEDIUM	Per-class verification levels declared. §5.5.
SBRT5-09	MEDIUM	Mode-correctness moved to §10 scope limit. §4.1, §10.
SBRT5-10	LOW	Check 2 sub-test result has field. §5.1 (Scale-check.ambiguous).
SBRT5-11	LOW	"Checkable" — subsumed by C11 and §5.4.
SBRT5-12	LOW	1-year rationale registered in §15.
Interface-audit findings:

Finding	Severity	Fix
IA-01	HIGH	All check results have fields. §5.1, §4.1.
IA-02	HIGH	(Duplicate of SBRT5-02.)
IA-03	MEDIUM	Subject-scope distinct field. §1.3, §5.1.
IA-04	MEDIUM	Scale sub-fields required. §2.4, §5.1.
IA-05	MEDIUM	Purpose sub-fields required. §3.3, §5.1.
IA-06	MEDIUM	Threshold-sources field. §5.1.
IA-07	MEDIUM	Contest-status field. §4.7, §5.1.
IA-08	LOW	Valid-until-source field. §5.1.
IA-09	LOW	"Checkable" subsumed by C11.
IA-10	LOW	Class-extensions field. §4.8, §5.1.
SG audits:

Finding	Fix
SG audit 7 (versioning)	§7.5 restated.
SG audit 8 (aggregation)	§7.4 trace declared.
All 24 findings applied. No findings deferred.

[D] Rung 4.

§15 — SB Default Registry
SBRT5-03 fix. Every SB-fixed default, with rationale and revision condition.

Default	Value	Location	Rationale	Revision condition
Default valid-until	1 year from made-at	§5.1	Typical annual review cycle for most operational decisions	If evidence shows annual review is uncommon in scored domains, shorten or lengthen
Regressive-mode valid-until cap	min(1/4 × observed purpose-change interval, 90 days)	§5.1	Regressive purposes move; the score's validity is bounded by observed movement	If data shows typical regressive purposes move faster or slower, adjust
Class-4 threshold — organizations	max(5% of operating budget, 30 days operation)	§4.2	Both terms scale with the deployment's actual operating capacity	If evidence shows either term is disproportionate, adjust
Class-4 threshold — individuals	domain-authority-fixed (no SB default)	§4.2	"Operating budget" undefined for persons; deferring to domain standards is more honest than imposing a currency floor	If a universal individual-relative standard emerges, adopt it
Check 2 compound	scale + position combined	§4.4	Position is a placement on the scale; failures of either are failures of the complex	If user feedback shows splitting is clearer, split
Divisions sub-mode	Container-Categorize	§7.2	Each division is a category the position can be placed in	If a different sub-mode fits better in some domain, declare per-domain override
Direction	Relation(Purpose, Scale)	§7.3	Direction connects two elements (Purpose, Scale)	None anticipated
Aggregation model	Named Composition, N-ary-Connect + Container-Describe	§7.4	Aggregation joins N scores into one; composition rule applies	If a different composition fits, register
Contest resolution default	(not declared; three options permitted)	§4.7	Domains differ in which resolution mechanism is appropriate	If evidence shows one option is universally better, make it default
Threshold-source categories	SB-fixed, domain-authority, design-choice	§0.5	Three-way split covers the meaningful cases	If a fourth category emerges, add
SB's defaults are design choices. Each is revisable if the rationale fails or a better default emerges from use.

[D] Rung 4.

END OF SCORING BEDROCK v0.6