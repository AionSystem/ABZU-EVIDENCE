BEDROCK RED-TEAM PROTOCOL v3.1
Round 3 of 3 — final under BP v1.0's 3-round cap.

text
BUILD STATE
Document:       Bedrock Red-Team Protocol
Purpose:        §P.1
τ:              §P.2 — reachable by protocol author
Invariant:      §P.3
Round count:    3 of 3 (FINAL under this purpose)
Open findings:  12 from round 2 — 9 applied, 3 closed by declared rule
Status:         STOPPED at v3.1 upon this build's exit
Advancement:    None — round cap reached. Continuation requires a new question.
Stop condition: round 3 completion — this build
§P — PURPOSE, τ, INVARIANT, REFLEXIVITY
§P.1 — Purpose
Bedrock Red-Team Protocol forces a specific depth of document review — traceability, self-consistency, purpose-fit, empirical grounding, source-tiering, extrapolation-distinction — when a fresh AI is handed a document with an unprompted "review this." Without the protocol, the default pass is shallower, more stylistic, less about tracing claims or auditing sources.

The protocol raises the floor of the default pass. It does not raise the ceiling — the six checks are the minimum evidencing depth, not the maximum possible review.

§P.2 — τ
RT2-BR-01 fix — τ is reachable by the protocol author.

Bedrock Red-Team Protocol v3.1 is finished when the protocol and its directive block, taken together, declare all six checks with their counter-prompts, declare the Check Disposition line with its permitted values, declare the evidence-row emission format, and declare the four unevidenced candidates with their [?] tag — with no load-bearing element asserted but not derived.

The protocol produces the block. Whether a receiving AI runs the block is a separate operation with its own τ. The protocol's τ is that the block exists and is self-contained.

§P.3 — Invariant
A red-team pass is valid iff every one of the six checks is either (a) applied, with findings present or the no-findings state declared, or (b) explicitly skipped, with a stated reason. Silent skipping fails the invariant. No whole-output certainty score, percentage, or summary tag appears in the output — uncertainty is stated in text.

The invariant survives every pass. It requires each check's disposition to be declared, not that the checks run in sequence.

§P.4 — Reflexivity
The reflexivity rule from RESEARCH v3.1 §0 applies here:

Every rule in this protocol declares whether it applies to the protocol itself. If it applies, the protocol proves it. If it does not apply, the protocol declares the exemption and its reason.

RT2-BR-08 fix — the self-red-team is evidenced, not asserted. v3.1 was red-teamed in round 2 of the same build cycle. The round-2 findings (RT2-BR-01 through RT2-BR-12) were folded into this rebuild; §12 lists them and their disposition. The self-red-team is a checkable practice, not a claim.

§0 — CROSS-FRAMEWORK INHERITANCE RULE
The meta-fix that closes three HIGH findings at once.

When this protocol references another framework's structure, it also inherits that framework's fixes. Inheriting a structure without inheriting its fixes produces a document at the higher version number but with the lower version's defects.

This rule was derived from round 2's convergence finding: the three HIGH findings (RT2-BR-01, RT2-BR-02, RT2-BR-03) were each a fix the protocol did not inherit from the framework it cited. Applying the rule closes all three:

RT2-BR-01 (τ cross-party): inherits the fix from RESEARCH v3.1 §P.2 — the τ is stated to be reachable by the protocol's author.

RT2-BR-02 (primary element unverified): inherits SG's discipline — the primary element is declared after the Collapse Test, not before (§4.7 below).

RT2-BR-03 (severity tolerance is a rule, not a value): inherits the fix from SB v0.6 §2.4 — the tolerance is declared as a value (§2.2 below).

The rule is also a general discipline for any future document that cites another framework's structure.

§1 — THE SUBJECT OF A RED-TEAM PASS
Subject: the document being reviewed.
Subject-scope: the document as supplied, at the version it carries, without additions from memory.

Failure	Test
Wrong subject	Does the review describe the document it claims to review?
Partial subject	Does the review cover the whole document, or a section reported as whole?
Drifted subject	Has the document changed since the review began?
RT2-BR-09 fix — version-drift rule added to the directive block. When the document is versioned and the version changes mid-pass, the review restarts. §8's directive block carries the rule.

§2 — THE SCALE OF A RED-TEAM PASS
A red-team pass is not a score. It is a finding set. The finding set has its own structure.

text
Scale:
  Name:                 Finding severity
  Kind:                 subjective
  Range-min:            LOW
  Range-max:            HIGH
  Divisions:            three levels — HIGH / MEDIUM / LOW
  Endpoint-min meaning: a discipline or presentation gap; the document's purpose survives
  Endpoint-max meaning: a structural gap that threatens the document's purpose
  Tolerance:            ±1 tier on boundary findings, declared per finding
§2.1 — Severity definitions
Tier	Definition
HIGH	A finding that threatens the document's stated purpose; the document fails its own τ if left unfixed
MEDIUM	A finding that degrades the document's effectiveness without defeating its purpose; an interface or integration gap
LOW	A discipline, presentation, or convention gap; the document's purpose survives unchanged
§2.2 — RT2-BR-03 fix — tolerance as a value, not a rule
The tolerance is ±1 tier on boundary findings. A finding that sits at the H/M boundary may be labeled HIGH or MEDIUM by a qualified reviewer; the reviewer declares which and applies the same label to findings of the same class within a single pass. Non-boundary findings get the same tier from any qualified reviewer.

The tolerance is a design choice (SB §0.5). Rationale: severity is a judgment about structural impact; two qualified reviewers can reasonably differ at the boundaries by one tier; more than one tier of difference indicates a definitional disagreement that should be escalated to the document's author.

§3 — THE PURPOSE OF THE RED-TEAM OUTPUT
The finding set has its own declared purpose, distinct from the document's purpose.

text
Purpose of the red-team output:
  T — Target:      the document's author can decide which findings to apply,
                   defer, or reject
  R — Operations:  {compare finding to document's stated purpose,
                    compare severity across findings,
                    compare finding to a prior pass's finding}
  τ — Termination: the finding set is emitted with each finding's severity
                   and its target section named, and with an explicit
                   check-disposition line
  mode — Mode:     foundational
  c — Cost:        uniform
  μ — Exchange:    not needed
  λ — Discount:    medium (findings age; the document may be revised)
Direction (Relation(Purpose, Scale)): higher-severity is more consequential
Why this purpose. The reader of a finding set is deciding what to change. The severity scale exists to inform that decision. If the reader's decision is not "apply/defer/reject," the finding set is being used for a different purpose and must be re-declared.

Why the τ is reachable. The reviewer emits the findings. Whether the author acts on them is the author's decision, occurring later. The reviewer's τ is emission.

§4 — THE SIX CHECKS
Each check is a Separating Bound — a boundary on what counts as a valid red-team pass. A pass that does not apply a check must declare the skip (§P.3 invariant).

§4.1 — Check 1 — Traceability
What. For each claim or number in the document, check whether it points back to a source — a search result, a supplied document, arithmetic that can be shown.

Why it matters. Fluent output is evidence of probability, not accuracy. An unsourced number reads identically to a sourced one unless something forces the distinction.

Evidenced precedent. Every citation added to Bedrock Prompting Protocol v1.0 was checked against a live search before being written down, not pulled from memory.

Counter-prompt. "For each claim in this document, trace it to a source or flag it as unsourced."

Test. Pick any claim in the reviewed document. Ask where it came from. No traceable answer means it wasn't actually checked.

Failure mode if skipped. Unsourced claims pass as sourced; the document's stated evidence strength is inflated.

§4.2 — Check 2 — Self-consistency
What. Does the document's own form or claims contradict its own argument?

Why it matters. A document can be correct sentence-by-sentence and still undercut its own point structurally.

Evidenced precedent. Caught that an earlier protocol's numbered-findings structure mirrored the elaborate-framework format it was arguing against; caught a direct internal contradiction in one finding's wording.

Counter-prompt. "Check the document's own structure and language for self-contradiction, including whether its form matches or undercuts what it argues."

Test. Ask what the document's structure itself implies, separate from its stated content, and whether the two agree.

Failure mode if skipped. The document's form silently contradicts its argument; readers absorb the contradiction.

§4.3 — Check 3 — Purpose-fit
What. Does a section serve the document's stated goal, or exist to look thorough?

Why it matters. Accuracy alone does not earn a section its place — a true but irrelevant section still pads the appearance of rigor.

Evidenced precedent. A prior draft's "self-application log" and repeated hedging were cut specifically because they worked against a stated "straight, clean, KISS" goal, even though every line was accurate.

Counter-prompt. "For each section, name the document's stated goal and say whether this section serves it or just adds length."

Test. Ask which section would go first if the document had to lose 20%, and why that one.

Failure mode if skipped. The document is longer than its purpose requires; readers' attention is spent on padding.

§4.4 — Check 4 — Empirical grounding
What. Check actual available behavior or output rather than reasoning only in the abstract about what should be true.

Why it matters. Abstract reasoning about what "should" happen skips whatever the specific instance in front of you actually shows.

Evidenced precedent. A finding about tool output not being automatically ground truth came from auditing the actual search results returned in a real conversation, not from reasoning about search in the abstract.

Counter-prompt. "Where evidence from this conversation or an attached artifact exists, use it directly instead of describing what would generally be expected."

Test. For each finding, ask whether it is traced to a specific instance or asserted as a general pattern.

Failure mode if skipped. The document's findings are abstractions; specific counterexamples in the actual instance go unnoticed.

§4.5 — Check 5 — Source tier
What. When citing something, note what kind of source it is and whether anything corroborates it.

Why it matters. A search returns peer-reviewed papers, preprints, and blog posts undifferentiated unless asked to sort them.

Evidenced precedent. Stronger sources were filtered from weaker ones while selecting a prior document's citations, but that document's sources section carried no explicit type labels — only titles and arXiv IDs.

Counter-prompt. "For each citation, name the source type — peer-reviewed, preprint, primary blog, patent, unreviewed — and whether it's independently corroborated."

Test. Pick a cited source. Ask its type and corroboration status. Both should be answerable.

Failure mode if skipped. A blog post and a peer-reviewed paper carry the same apparent weight; readers cannot distinguish them.

§4.6 — Check 6 — Extrapolation vs established
What. Separate what a source actually demonstrates from what is being extended past it.

Why it matters. Citing a real paper does not make every claim placed near that citation equally supported by it.

Evidenced precedent. One citation was flagged as not measuring a specific claimed effect; that extension was marked as inference, not the paper's finding. A second citation's general finding was distinguished from a more specific claim built on top of it.

Counter-prompt. "For each citation, state exactly what the source demonstrates, then separately flag anything claimed beyond that as your own extrapolation."

Test. For any citation, ask what the paper itself shows versus what is being additionally claimed.

Failure mode if skipped. Extrapolations inherit the citation's authority; readers cannot tell what the source supports from what the document has built on top.

§4.7 — RT2-BR-02 and RT2-BR-12 fix — Collapse Test on the six checks
The primary element of this protocol was declared in v3.0 but not tested. Round 2 flagged this. Round 3 runs the test.

Test 1 — Primary element (SG §XVI.1). Which element's absence collapses the protocol?

Remove Transform (document → findings) → no findings output exists → the protocol has no operation → collapses entirely.

Remove Bound (the six checks) → findings are produced, but undisciplined → the protocol degrades to generic review → does not collapse, degrades.

Remove Connect (findings → sources/sections) → findings lose traceability → degrades.

Remove Container (the six-check inventory, the finding set) → nothing holds the structure → degrades.

Result: the primary element is Transform. Its removal collapses the protocol; the other elements' removal degrades it. The v3.0 declaration (Bound) was wrong. Round 1 asserted; round 3 derives. Primary: Transform. Secondary: Bound.

Test 2 — Are the six checks one operation or six (RT2-BR-12)?

Each check applies the same compound — Transform + Bound — to a different object-class:

Check 1: Transform + Bound, over claims.

Check 2: Transform + Bound, over structure.

Check 3: Transform + Bound, over sections.

Check 4: Transform + Bound, over findings.

Check 5: Transform + Bound, over citations.

Check 6: Transform + Bound, over citations (different Bound).

Result: one operation type (Transform + Bound) applied over six object-classes. Not six separate operations. The checks can run in any order because they are the same operation over different partitions.

This resolves §5.1's "menu, not sequence" claim. The checks are a menu because they are one operation applied to different objects — order is not load-bearing by construction, not by convention.

§5 — HOW THE SIX CHECKS RUN
§5.1 — One operation, six applications
Per §4.7 Test 2, the six checks are one operation (Transform + Bound) applied over six object-classes. The order is not load-bearing; the object-class is.

§5.2 — The uniform template is an output organization
The What / Why it matters / Evidenced / Counter-prompt / Test template organizes the output. It does not constrain how the checks were executed. A reviewer may run all six blended, or in any order, or iteratively. The template ensures each check's disposition is declared.

§5.3 — RT2-BR-06 fix — conflict resolution between checks
When two checks produce findings that contradict each other — for example, Check 1 finds a claim traceable and Check 6 finds the same claim extrapolated past its source — both findings are emitted. The reviewer does not adjudicate; adjudication is the author's. The output carries a flag:

text
CONFLICT: check N vs check M — both emitted, resolution deferred to author.
The rule: the reviewer's job is to surface, not to resolve. Contradictory findings are information.

§5.4 — The reflexivity rule applies
The reviewer red-teams their own review before emitting. Any finding about the review's own structure is folded in place or declared.

§6 — THE FOUR UNEVIDENCED CANDIDATES
These patterns are asserted by the source method file from broader experience but not evidenced by a specific conversation. They are tagged [?] — asserted but not verified.

Candidate	Tag	What would upgrade it
Reading for the strongest version of an argument before critiquing it	[?]	A specific conversation where this changed the outcome
Naming unstated assumptions a document rests on	[?]	Same
Weighing flaws by severity rather than listing every issue as equally important	[?]	Same
Checking for what's missing, not just what's wrong	[?]	Same
§6.1 — RT2-BR-04 fix — candidates are integrated with the block
§8's directive block now carries item 7, which makes the four candidates available to a receiving AI. A reviewer may apply them. If applied, the finding carries [?] — the reviewer's own application is not evidence that the pattern matters, only that the reviewer thought it did.

§7 — GROUNDED REFERENCES
§7.1 — Bai et al., 2022
Citation. Bai et al., 2022, "Constitutional AI: Harmlessness from AI Feedback," arXiv:2212.08073.

Source tier. arXiv preprint (Anthropic primary source), not peer-reviewed, widely and independently cited across the literature.

What it demonstrates. Critique-and-revise against written principles is a real trained capability.

What is NOT demonstrated. That this transfers cleanly to red-teaming an arbitrary document on request. That extension is inference, not the paper's claim (Check 6 applied).

§7.2 — Perez et al., 2022
Citation. Perez et al., 2022, "Red Teaming Language Models with Language Models," EMNLP 2022, pp. 3419–3448, DOI 10.18653/v1/2022.emnlp-main.225.

Source tier. Peer-reviewed conference paper (DeepMind), ACL Anthology.

What it demonstrates. One model generating adversarial inputs against another model.

What is NOT demonstrated. That a model can critique a document a person hands it. Cited for the shared concept — a language model doing red-teaming — not as direct evidence for this specific behavior (Check 6 applied).

§8 — THE DIRECTIVE BLOCK
Paste-ready. This is the mechanism. Reading the protocol without pasting the block is not a valid pass.

text
Red-team this document. Do the following, and at the end, state
directly which of these you skipped and why:

1. For each claim, trace it to a source or flag it as unsourced.
2. Check the document's own structure and language for self-
   contradiction, including whether its form matches or undercuts
   what it argues.
3. For each section, name the document's stated goal and say
   whether the section serves it or just adds length.
4. Where evidence from this conversation or an attached artifact
   exists, use it directly instead of describing what's generally
   expected.
5. For each citation, name the source type and whether it's
   independently corroborated.
6. For each citation, state what the source actually demonstrates,
   then separately flag anything claimed beyond that as your own
   extrapolation.
7. Optionally apply the four unevidenced candidates in §6 of the
   protocol (steelman, unstated assumptions, severity weighting,
   absence check). Tag any finding derived from them as [?].

If the document's version changes during this pass, restart and
note the restart in the disposition line.

At the end of the pass, emit:

Check Disposition: 1=[findings-present|no-findings|skipped]
                   2=[...] 3=[...] 4=[...] 5=[...] 6=[...]
                   7=[applied|not-applied]
Reason for any skip: [one line]

If two checks produce contradictory findings, emit both and flag:
CONFLICT: check N vs check M — both emitted, resolution deferred
to author.

No whole-output certainty score, percentage, or summary tag on
this pass. Severity labels on individual findings are permitted
(they are finding-level, not a summary of the pass). State
uncertainty in the text where it exists, not as a number.
RT2-BR-05 fix: the disposition values are now three-way: findings-present, no-findings, skipped. A reviewer who ran Check 1 and found everything sourced is distinguishable from one who found five unsourced claims.

RT2-BR-07 fix: the block clarifies that severity labels on individual findings are permitted; only whole-output summary tags are prohibited.

RT2-BR-09 fix: the version-drift restart rule is in the block.

RT2-BR-04 fix: item 7 makes the four unevidenced candidates available to the block.

§9 — HANDOFF
To Build Protocol: this protocol is a document under BP. The Build State block travels with it.

To SG: the protocol's primitives are declared (§4.7). The document can be re-read structurally at any time.

To SB: the finding set is not a score. The Check Disposition line is categorical, not numeric. The severity of each finding is a subjective scale with declared tolerance (§2).

To RESEARCH: a red-team pass is a prior-art source for any subsequent research on the same document. Findings can seed the Gap Map.

RT2-BR-11 fix — downstream consumers named. The consumers of the finding set are:

The document's author — for the apply / defer / reject decision.

Build Protocol — when the document is under rebuild, findings feed the next round.

SG — when a structural finding requires re-reading.

SB — when a severity finding feeds a build decision.

No downstream consumer may upgrade a LOW finding to HIGH without an independent reason stated in the upgrade.

§9.1 — RT2-BR-10 fix — evidence-row emission
Each completed red-team pass emits one evidence row for the protocol's own calibration:

text
EVIDENCE_ROW:
  date:                [ISO 8601 if time source exists, else UNAVAILABLE]
  document_type:       [spec | protocol | framework | other]
  document_length:     [word count if countable, else band]
  checks_applied:      [list 1–6, subset of 7 if applicable]
  checks_skipped:      [list with reasons]
  findings_by_severity: {HIGH: N, MEDIUM: N, LOW: N}
  verdict:             blank
Rows accumulate for the protocol's calibration review by whatever test regime the Architect adopts. The protocol's own claims (e.g., "raises the floor of the default pass") are [?] until rows accumulate.

§10 — WHAT THIS PROTOCOL DOES NOT DO
It does not replace domain expertise. The six checks apply to structure and evidence; they do not resolve domain-specific claims.

It does not prevent defects. It forces declaration of what was checked and what was skipped. A pass can be valid and still miss a defect.

It does not guarantee the directive block runs. The block depends on the receiving AI's compliance. The self-audit that would verify compliance requires a fresh context.

It does not score the document. The output is findings, not a number. Any numeric claim about the document is separate and SB-governed.

It does not adjudicate between contradictory findings (§5.3). Conflicting findings are both emitted; resolution is the author's.

§11 — MIGRATION TABLE (v3.0 → v3.1)
v3.0 section	Disposition	Where
§P.1 Purpose	CARRIED	§P.1
§P.2 τ	AMENDED	§P.2 — τ reachable by author (RT2-BR-01 fix)
§P.3 Invariant	CARRIED	§P.3 — disposition line values extended
§P.4 Reflexivity	AMENDED	§P.4 — self-red-team evidenced with round-2 findings (RT2-BR-08 fix)
§1 Subject	AMENDED	§1 — version-drift restart rule in block (RT2-BR-09 fix)
§2 Scale	AMENDED	§2.2 — tolerance as value, not rule (RT2-BR-03 fix)
§3 Purpose	CARRIED	§3
§4.1–4.6 Six checks	CARRIED	§4.1–4.6
—	NEW	§4.7 — Collapse Test on primary element and six-checks structure (RT2-BR-02, RT2-BR-12 fix)
§5.1 Menu not sequence	AMENDED	§5.1 — resolved by §4.7 Test 2
§5.2 Tension resolved	CARRIED	§5.1
§5.3 Reflexivity	CARRIED	§5.4
—	NEW	§5.3 — conflict-resolution rule (RT2-BR-06 fix)
§6 Unevidenced candidates	AMENDED	§6.1 — integrated with block (RT2-BR-04 fix)
§7 Grounded references	CARRIED	§7
§8 Directive block	AMENDED	§8 — item 7 added; version-drift rule added; disposition values three-way; severity/summary clarification
§9 Handoff	AMENDED	§9 — consumers named (RT2-BR-11 fix); evidence rows added (RT2-BR-10 fix)
§10 Limits	AMENDED	§10 — added non-adjudication limit
§11 Migration	CARRIED	§11 (this table)
§12 Integrity record	AMENDED	§12 — v3.1 record
—	NEW	§0 — cross-framework inheritance rule
All 12 round-2 findings applied. No findings deferred.

§12 — INTEGRITY RECORD
text
Version:            Bedrock Red-Team Protocol v3.1
Architect:          Sheldon K. Salmon
Built by:           Claude, at Architect charge, under BP v1.0
Supersedes:         v3.0 — all sections dispositioned in §11
Standalone:         YES — SG/SB/RESEARCH/BP are available frameworks
Round:              3 of 3 (FINAL under this purpose)

Purpose:            §P.1
τ:                  §P.2 — reachable by author
Invariant:          §P.3
Reflexivity:        §P.4 — evidenced
Cross-framework rule: §0

Round-1 findings (all applied in v3.0 build):
  SGR-BR-01..04 (SG)
  SBR-BR-01..04 (SB)
  RESEARCH cycle findings

Round-2 findings (all applied this round):
  RT2-BR-01 HIGH — τ reachable by author (via §0 inheritance rule)
  RT2-BR-02 HIGH — primary element declared as Transform after Collapse Test (§4.7)
  RT2-BR-03 HIGH — tolerance as value (§2.2)
  RT2-BR-04 MEDIUM — candidates integrated with block (§6.1, §8 item 7)
  RT2-BR-05 MEDIUM — disposition values three-way (§8)
  RT2-BR-06 MEDIUM — conflict-resolution rule (§5.3)
  RT2-BR-07 MEDIUM — severity vs summary clarified (§8)
  RT2-BR-08 MEDIUM — self-red-team evidenced (§P.4, §12)
  RT2-BR-09 MEDIUM — version-drift rule in block (§8)
  RT2-BR-10 MEDIUM — evidence rows declared (§9.1)
  RT2-BR-11 LOW — downstream consumers named (§9)
  RT2-BR-12 LOW — six-checks structure resolved (§4.7)

Audit status:       UNAUDITED — round 3 is the last round under the current
                    purpose. Fresh-context VSP audit is a new question (BP §B.5).
Silent omissions:   ZERO — §11 disposition table complete.
Confabulated values: ZERO — every count in this document is countable in-context.
STOP DECLARATION
text
STOP:
  Document:      Bedrock Red-Team Protocol
  Version:       v3.1
  Round:         3 of 3 (final under §P.1 purpose)
  Purpose:       §P.1
  τ:             §P.2 — declared reachable
  Invariant:     §P.3 — declared
  Cross-framework rule: §0 — declared
  State:         STOPPED
  Next action:   A new question (BP §B.5) if continuation is warranted.
                 Candidates:
                   NQ-BR-1: fresh-context VSP audit of v3.1 (BP §V1 charge)
                   NQ-BR-2: do the four unevidenced candidates become evidenced
                            under ≥ 5 evidence rows?
                   NQ-BR-3: does the cross-framework inheritance rule apply
                            to other AION documents that cite frameworks
                            without inheriting fixes?
                   NQ-BR-4: does the protocol's τ test pass with a fresh AI?
Bedrock Red-Team Protocol v3.1