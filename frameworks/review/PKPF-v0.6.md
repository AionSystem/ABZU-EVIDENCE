Plankton's Krabby Patty Formula (PKPF) — v0.6
A dual-mode review-coverage framework for recursive risk decomposition in document analysis

Author: Sheldon K. Salmon
Built with: Claude (multi-conversation build; v0.6 adds a third live worked example — PKPF applied to its own companion document, ASRF — and updates driven by what that run found)
Method applied: Risk in the Risk in the Risk — bedrock node → decompose → ground in prior attempts → recurse past the obvious stop → convert to next-action design
Status: DRAFT — v0.6 fused build, single-lineage production, UNAUDITED
Companion document: ANOMALY STRATIFICATION & RESPONSE FRAMEWORK (ASRF) v0.5 — coupled at §4.10, and reviewed live as Worked Example 3 (§6.5). ASRF v0.5 was itself updated using findings from that review; where this document says "ASRF," it now means v0.5, not v0.4.
Supersedes: v0.5 — retired in full. Every v0.5 section is carried forward, amended, or dispositioned in §9 (Migration Table). Nothing silently dropped.

Prologue — What the Formula Actually Is
Plankton never gets the Krabby Patty formula, and the reason isn't that the formula is hidden. It's that he never does the one thing that would actually work: systematically record what he already knows about the patty, compute what he doesn't know, and check the gaps instead of the whole thing from scratch every time.

Every scheme is a fresh attempt at the whole patty. He never accumulates.

The formula in the show is a single recipe. The formula in this framework is a pattern that emerges from accumulated queries. Not one document, one lens, one pass. Many documents, many lenses, results logged, gaps computed, next modality selected from the complement.

The structural insight borrowed from P vs NP is not the problem itself. It's the shape of the search:

The answer space is large. No single query is decisive. Each query narrows. Fusion across queries reveals what no single query can. The remaining unknown is the complement of everything applied — and it is named, not just felt.

This document is that framework, pointed at document risk review.

What changed in v0.3. v0.2 was a dual-trajectory framework built from two search directions — Trajectory COMPLEMENT (track untried modalities, rank, apply) and Trajectory REPERTOIRE (track successful bindings, detect anomalies, expand on anomaly) — sharing a common core with a mode selection rule. v0.3 was the result of running that framework live against the EU AI Act paper (Structural Fracture and Immunization Architecture v3.1) as the first formal test. That run produced four genuine findings, opened the Dead Batch log, and added the symmetry audit rule.

What changed in v0.4. v0.3 was run live a second time, against an ISA environmental regulatory guidance document. That run produced six genuine findings, two new receptors, three new named repertoire gaps, the genre-scope test, and cross-document pattern comparison.

What changed in v0.5. No third live run occurred. v0.5 was a grounding-and-coupling pass over v0.4's own named Open Items: it coupled Trajectory REPERTOIRE to the companion document ASRF (§4.10), formally defined five candidate modalities that had only existed as named gaps before (§4.11), grounded the genre classification standard and several other mechanisms in real external literature, and named several new limitations that fell out of doing that grounding work honestly — including the honest acknowledgment that a third live run was still needed to actually exercise any of it.

What changed in v0.6. The third live run happened — and it turned the framework on its own companion document. PKPF was applied to ASRF v0.4 as Worked Example 3 (§6.5), treating ASRF's specification text the same way the first two runs treated the EU AI Act paper and the ISA guidance document: as a Patty to be reviewed, not as a trusted partner framework exempt from scrutiny. That run:

Bound all three of v0.5's fully-defined-but-never-tested candidate modalities for the first time — boundary-definition analysis, undefined-judgment-term detection, and enforcement-mechanism design each produced a real finding and entered the repertoire at LOW confidence on a new document class, "AION protocol specification." This closes the v0.5 open item "Test at least one of the five §4.11 candidate modalities against a live document" — with three, not one.

Exercised the ASRF handoff (§4.10) live and prospectively for the first time, on a genuine domain-tie case (D1 Jurisprudential vs. D3 Epistemic) — and, in the same motion, surfaced the honest limit of that exercise: asking ASRF to classify a finding about ASRF's own text is not independent validation of ASRF's classification accuracy, and this document says so plainly rather than counting the exercise as more than it is.

Fired the Symmetry Audit (§5.5) and got a different kind of result than either prior run: not a hidden inconsistency the target document hadn't noticed about itself, but a confirmation of a limitation ASRF had already disclosed about itself. Both outcomes are legitimate Symmetry Audit results; naming the difference matters more than treating every audit as a discovery.

Surfaced a new, undefined gap — theoretical-grounding contestability disclosure — that doesn't fit any existing or candidate modality cleanly, including v0.5's own newly-defined data-provenance audit, whose scope turned out to cover data repositories but not cited scientific/theoretical groundings. Named honestly as a gap in one of v0.5's own additions rather than force-fit into it.

Fed six genuine, text-grounded findings about ASRF back into an actual ASRF v0.5 — not just a retroactive classification exercise this time, but real fixes: an operationally defined "Conflicting Domains" test, tightened ECR confidence bands, a corrected severity-table inconsistency, a closed undeclared-dependency gap, and four new limitations in ASRF's own document.

Exercised the N-class cross-document comparison scaling rule (§5.6's v0.5 amendment) for the first time at three classes (§6.6), and found that not every pattern from the first two runs generalizes: signal-caveat detection, which had fired on both of the first two documents, did not fire on ASRF — a genuine varying pattern, not a universal one.

Two mechanisms remain designed but still unexercised after three runs: the genre-boundary dual-response protocol (ASRF's genre classification resolved cleanly via check 1 alone, so no ambiguity arose to trigger it) and the cross-document fusion batch mode (no modality is yet untried-and-not-excluded across two or more logged classes simultaneously). Both stay open, honestly, rather than being manufactured into false positives. See §8.

The two trajectories are unchanged in name and structure:

Trajectory COMPLEMENT — track unqueried modalities; scan the complement; rank for next move. A coverage search.

Trajectory REPERTOIRE — track successful receptors; fire anomaly detection on unrecognized documents; expand the repertoire on anomaly. A detection search.

They answer different questions. The framework's job is to route to the right one for the current document, and to run fusion across them when a document warrants both.

Section 1 — The Components (shared core)
These seven components are the shared substrate both trajectories operate on. They are defined once here and referenced by name in every trajectory below.

Component	What it is	What it is not
The Patty	The target document. Fixed, finite, has hidden structure.	Not infinitely deep. Not unknowable. Finite with a shape.
The Grill	The pipeline of frameworks/lenses available to apply. Each grill surface cooks differently.	Not one technique. A repertoire.
The Bite	A single reviewer's read-through, once the space is narrowed.	Not the primary method. The final confirmation.
The Formula	The pattern that emerges across many documents. Which modalities work on which document types.	Not a single recipe. A learned map.
The Complement	What remains unqueried. The space no applied modality touches.	Not "everything we haven't looked at." Named and bounded.
The Dead Batch	Modalities already tried on similar documents, with recorded outcomes.	Not failures to hide. Input to the search.
The Live Grill	Untried or under-tried modality combinations, ranked by expected coverage × cost.	Not a wishlist. A ranked queue.
The complement is the load-bearing concept for Trajectory COMPLEMENT. Without it, that trajectory is just "run more frameworks." With it, the framework knows what it hasn't run yet and can rank by expected yield.

The repertoire is the load-bearing concept for Trajectory REPERTOIRE. Without it, that trajectory is just "run the modalities that worked before." With it, the framework knows which modalities have bound to which document classes, and can detect when a document falls outside that pattern.

Both concepts are built on the same substrate — the Grill, the Dead Batch, the Patty. The difference is what each one treats as the primary object of attention.



Section 2 — Mode Selection (the routing rule)
Every document entering the framework triggers a mode selection step before any trajectory runs. The selection rule is a first-match-wins decision over four criteria.

2.1 Selection criteria (each decidable YES/NO, basis stated)
#	Criterion	What a YES means
S1	Is this document's class present in the Dead Batch log with at least three prior entries?	The repertoire has already been trained on this class.
S2	Does the document exhibit structural features that map onto known fracture classes in the modality repertoire?	At least one modality's What it sees column plausibly intersects the document's visible structure.
S3	Has a prior Trajectory COMPLEMENT pass on this document class produced a high-yield complement (two or more entries ranked MEDIUM-or-higher)?	The complement has run and produced useful candidates before.
S4	Is the document novel — a class not in the Dead Batch, or a class whose prior entries all returned zero findings?	The repertoire may be the limit, not the coverage.
2.2 Assignment (in order, first match wins)
TRAJECTORY COMPLEMENT — S1 and S3 both true. The repertoire is trained, the complement has produced candidates before. Continue the coverage search.

TRAJECTORY REPERTOIRE — S4 true (regardless of other criteria). The document class is novel or the prior repertoire failed on it. Switch to detection mode.

TRAJECTORY COMPLEMENT — S1 true, S3 false. The class is familiar but the complement hasn't been mapped. Run the complement search to build the map.

TRAJECTORY REPERTOIRE — S2 false (regardless of other criteria). No modality's What it sees column plausibly intersects the document. That's an anomaly signal; the repertoire itself may be the problem.

TRAJECTORY COMPLEMENT — otherwise. Default to coverage search for an unclassified-but-plausibly-mapped document.

2.3 Precedence and override
Architect declaration TRAJECTORY:[COMPLEMENT|REPERTOIRE|BOTH] overrides the selection rule.

TRAJECTORY:BOTH runs both trajectories on the same document and treats the cross-output as a fusion pass (§5).

The selection rule's basis is declared in one line: MODE: [X] | basis: [criteria fired] | override available.

2.4 Visible declaration
Every mode selection emits:

text
MODE: TRAJECTORY=[COMPLEMENT|REPERTOIRE|BOTH] | basis: [criteria fired, one line] | override: TRAJECTORY:[...] available
2.5 The selection rule's own honesty note
The criteria are judgments declared as judgments. "Plausibly intersects" in S2 is a qualitative call, not a measurement. The rule exists to make the call explicit and routable, not to pretend it is computable. Where the criteria conflict or produce an ambiguous result, the framework defaults to TRAJECTORY:BOTH — running both is cheaper than running the wrong one and missing a finding.

v0.3 update from the first live run. The live run against the EU AI Act paper fired the default rule (§2.5) — S2 true, S1/S3/S4 false — and produced TRAJECTORY=BOTH. That's the correct behavior on a novel-document-class-with-plausible-mapping case. The default is not a failure mode; it's the fallback that produces the strongest result on the first encounter with a new class. Named here so future users know what to expect on their own first-run documents.

v0.4 update from the second live run. The live run against the ISA guidance document fired the default rule again — S2 true, S1/S3/S4 false — and produced TRAJECTORY=BOTH. The same pattern held on a structurally different document class. Two first-run documents have both fired the default, which is the expected behavior. On any new class where plausible mapping exists (S2) but no prior log exists (S1/S3 false) and the modality repertoire is not fully disjoint (S4 false), the default is correct. The rule is behaving as designed; the note here is a record, not a fix.

2.6 First-run behavior summary
Across the two live runs, the selection rule has produced the following pattern:

Document class	S1	S2	S3	S4	Resulting trajectory
EU regulation red-team	NO	YES	NO	NO	BOTH (default)
ISA environmental regulatory guidance	NO	YES	NO	NO	BOTH (default)
Both are first-run documents. Both fired the default. No clean-match assignment (S1+S3, or S4-true, or S2-false) has been exercised yet. That's expected on a two-run dataset. The clean-match paths remain untested and are named as such in §8.2.


v0.5 note. Mode selection (§2.1–§2.5) is unchanged. The two live runs both fired the default TRAJECTORY=BOTH rule (§2.5), so the clean-match paths (S1+S3, or S4-true, or S2-false) remain untested, as §2.6 already records. Nothing in v0.5's ASRF coupling (§4.10) or new candidate modalities (§4.11) changes mode selection itself — ASRF is consulted only after Trajectory REPERTOIRE has already run and produced an anomaly or a repertoire gap, not as an input to which trajectory is chosen.


Section 3 — Trajectory COMPLEMENT
The v0.1 search direction. Track unqueried modalities; scan the complement; rank for next move.

3.1 Purpose
Answer the question: "What has not yet been applied to this document, and which untried modality is most likely to produce a finding?"

The trajectory assumes the repertoire is roughly correct and the coverage is incomplete. Its job is to close the coverage gap.

3.2 The Coverage Table (the mechanism)
For any given document, build a table with one row per applicable modality.

Modality	What it sees	What it's blind to	Applied?	Result
Framework A	Structural fractures of type X	Semantic drift, temporal inconsistency	Yes	3 findings
Framework B	Timeline inconsistencies	Coupling strength, cross-section load paths	Yes	0 findings
Framework C	Ambiguity in defined terms	Structural fractures of type X, propagation	No	—
Framework D	Multi-step harm chains	Single-step harm, standalone language	Yes	1 finding
...	...	...	...	...
The complement is the set of rows where Applied? = No — but not all of them. Some are excluded by document type (a modality for contract law won't help on a physics paper). The complement is filtered to modalities whose What it sees column intersects with document type.

3.3 Ranking the complement
Each remaining row is scored on:

Expected coverage — how much of the document's possible fracture space this modality could plausibly reveal. Rough heuristic: how many prior documents of this type had findings in this category.

Cost — time, tokens, review hours.

Fusion potential — does this modality overlap with an applied one in a way that could produce interference patterns (see §5)?

Score = expected coverage × fusion potential / cost. Apply the top-ranked modality. Log the result. Recompute.

3.4 The Dead Batch Log
A separate, cross-document record of modalities that have been tried and produced nothing on a given document type.

Modality	Document type	Outcome	Notes
Framework B	Regulatory text	0 findings, 3 docs	Blind to this class
Framework E	Technical spec	1 finding, 12 docs	Low yield
Framework F	Governance spec	7 findings, 4 docs	High yield on this class
Why this matters: the dead batch is not "frameworks that don't work." It's "frameworks that don't work on this class." A modality dead on regulatory text may be live on governance specs. The log distinguishes.

Why it must be written down: without it, every new document triggers the same full pipeline. With it, the pipeline narrows to the live grill for this document type, plus one or two wildcards from the dead batch to test whether the earlier verdict still holds. That's the search-space cleanup.

This is the barrier-results move, translated to document review. Relativization, natural proofs, algebrization — each is a dead-batch entry. The live grill is the non-blocked techniques.

v0.3 — Dead Batch log opened with the EU AI Act run. The first live run produced the first formal entries for the class "EU regulation red-team." Four receptors logged LIVE:

Modality	Document class	Outcome	Notes
Statutory-text reading	EU regulation red-team	LIVE, multiple findings	First binding
Enactment-timing analysis	EU regulation red-team	LIVE, 2 findings	Resolution 3 rebase + currency check
Severity calibration	EU regulation red-team	LIVE, 2 findings	Finding 1/4 asymmetry reconciliation
Inter-instrument linkage	EU regulation red-team	LIVE, 1 finding	Resolution 2 reframing
No DEAD entries on this class from the EU AI Act run — the first pass produced no negative results.

v0.4 — Dead Batch log expanded with the ISA run. The second live run produced the first formal entries for the class "ISA environmental regulatory guidance." Three receptors logged LIVE:

Modality	Document class	Outcome	Notes
Statutory-text reading	ISA environmental regulatory guidance	LIVE, multiple findings	Cross-reference gaps, definitional gaps; first binding on this class
Inter-instrument linkage	ISA environmental regulatory guidance	LIVE, 1 finding	Auto-update gap; first binding on this class
Procedural integrity	ISA environmental regulatory guidance	LIVE, multiple findings	Placeholder without resolution gate; first binding on this class
Plus two newly-added receptors (see §4.4 expansion records), both logged LIVE on this class:

Modality	Document class	Outcome	Notes
Placeholder-resolution tracking	ISA environmental regulatory guidance	LIVE, 1 finding	§7 placeholder fails owner/deadline/trigger test; newly-added receptor
Cross-document dependency mapping	ISA environmental regulatory guidance	LIVE, 1 finding	Deferred resolution mechanism; newly-added receptor
No DEAD entries on the ISA class either — the second first-run also produced no negative results. The dead batch now has two live classes and zero dead entries, which is expected on a two-document dataset. DEAD entries accumulate as more documents of each class are processed.

3.5 The Live Grill
The live grill is the ranked queue of candidate next modalities, drawn from the complement and scored per §3.3. It fires one modality at a time. After each application:

If the modality produced a finding, log it as LIVE in the Dead Batch log for this document class.

If the modality produced no finding, log it as DEAD for this class (with the caveat that "dead for this class" ≠ "dead for every class").

Recompute the complement and the ranking.

3.6 When Trajectory COMPLEMENT terminates
The trajectory has no fixed termination condition. In practice it terminates when:

The complement is empty (all applicable modalities have been applied at least once).

The live grill's top-ranked modality has an expected yield below a threshold the Architect sets.

The Architect declares HARVEST explicitly.

Without a termination signal, the trajectory can run indefinitely. That is the same open-endedness the 4LRR's recursive teardown section already names — the stopping condition is subjective (fatigue, judgment, an external deadline), not formal.


v0.6 — Dead Batch log expanded with the ASRF run. The third live run produced the first formal entries for the class "AION protocol specification." Six receptors logged LIVE, three of them the first-ever live bindings of candidate modalities defined in v0.5 but never tested until now:

Modality	Document class	Outcome	Notes
Severity calibration	AION protocol specification	LIVE, 1 finding	Cross-class receptor (already HIGH); severity-example framing asymmetry (§6.5.2, Finding C)
Inter-instrument linkage / Statutory-text reading	AION protocol specification	LIVE, 1 finding	Undeclared dependency, OCTOPUS v1.3 referenced but not listed (§6.5.2, Finding A)
Cross-document dependency mapping	AION protocol specification	LIVE, 1 finding	Second binding of this receptor; same finding type as its first binding on the ISA class — no re-validation trigger for pinned mandatory dependencies (§6.5.2, Finding B)
Procedural integrity	AION protocol specification	LIVE, 1 finding	Second binding; Step 0 is a genuine gate, most other "must" language is a bare duty (§6.5.2, Finding D)
Boundary-definition analysis	AION protocol specification	LIVE, 1 finding — first-ever live binding	Severity S1–S4 boundaries given by example, not general rule; newly promoted to the repertoire at LOW confidence
Undefined-judgment-term detection	AION protocol specification	LIVE, 1 finding — first-ever live binding	ECR bands and "conflicting domains" fail the fair-notice/discretion-constraint test; newly promoted to the repertoire at LOW confidence
Enforcement-mechanism design	AION protocol specification	LIVE, 1 finding — first-ever live binding	Same textual evidence as procedural integrity's Finding D, viewed through a different lens; newly promoted to the repertoire at LOW confidence
No DEAD entries on this class from the ASRF run — every modality tested against it produced a finding. That's notable in itself: three consecutive live runs, zero dead entries logged. Worth watching, not yet worth concluding anything from (§8.1).

Section 4 — Trajectory REPERTOIRE
The new direction. Track successful modalities as receptors; fire anomaly detection on unrecognized documents; expand the repertoire on anomaly.

4.1 Purpose
Answer the question: "Which modalities have successfully bound to which document classes, and does this document fall outside that pattern?"

The trajectory assumes the repertoire may be incomplete and the coverage map may be bounded. Its job is to detect anomalies — documents that don't match any known receptor pattern — and use them as triggers for repertoire expansion.

4.2 The Repertoire Table (the mechanism)
Instead of tracking what hasn't been applied, Trajectory REPERTOIRE tracks what has successfully applied.

Receptor (modality)	Bound to (document class)	Binding count	Confidence
Framework A	Governance specs	7	HIGH
Framework A	Regulatory text	1	LOW
Framework B	Technical specs	4	MEDIUM
Framework C	Legal contracts	12	HIGH
Framework D	Governance specs	3	MEDIUM
...	...	...	...
Confidence — operational bands (named in v0.3):

LOW — 1–2 successful bindings, or high variance in yield across bindings (findings count inconsistent within the same document class).

MEDIUM — 3–6 successful bindings, consistent yield across bindings.

HIGH — 7+ successful bindings, consistent yield, and at least one finding rated structurally significant (S3 or above in the framework's own severity scale).

These are declared judgment cuts, not computed thresholds. The bands exist to make the confidence call explicit and routable, not to pretend it is measurable. Where binding count and variance conflict (e.g., 3 bindings with one producing a high-significance finding and two producing nothing), default to the lower band — the framework gives itself the benefit of the doubt only when the evidence is consistent.

v0.4 — Current repertoire state across both live runs:

Receptor	Bound to	Binding count	Confidence	Basis
Statutory-text reading	EU regulation red-team	1	LOW	First binding, EU AI Act run
Statutory-text reading	ISA environmental regulatory guidance	1	LOW	First binding, ISA run
Enactment-timing analysis	EU regulation red-team	1	LOW	First binding, EU AI Act run
Inter-instrument linkage	EU regulation red-team	1	LOW	First binding, EU AI Act run
Inter-instrument linkage	ISA environmental regulatory guidance	1	LOW	First binding, ISA run
Procedural integrity	ISA environmental regulatory guidance	1	LOW	First binding, ISA run
Placeholder-resolution tracking	ISA environmental regulatory guidance	1	LOW	First binding, ISA run; newly-added receptor
Cross-document dependency mapping	ISA environmental regulatory guidance	1	LOW	First binding, ISA run; newly-added receptor
Severity calibration	Cross-class	2+	HIGH	Carried from prior bindings across the Do No Harm and Constitution stack
Note: severity calibration is the only receptor currently at HIGH confidence; it binds across document classes because its What it sees (internal consistency of severity assignments) is not class-specific.

4.3 The Anomaly Test
When a document enters the framework, Trajectory REPERTOIRE runs an anomaly test: does this document map onto any receptor pattern at MEDIUM-or-higher confidence?

Result	Meaning	Action
MATCH	At least one receptor pattern binds at MEDIUM-or-higher confidence	Run the bound receptors on the document
WEAK MATCH	At least one receptor pattern binds at LOW confidence	Run the bound receptors, but flag the result as provisional
ANOMALY	No receptor pattern binds at any confidence	Trigger repertoire expansion (§4.4)
The anomaly test is the key structural move. It replaces "enumerate what hasn't been tried" with "detect what doesn't fit." The framework doesn't need to know the full unimplemented space — it only needs to recognize when a document falls outside the known space.

That's the escape hatch from PKPF's own boundary limitation. The complement is bounded by the modality list; the anomaly detector is bounded by the receptor list, but expands when it hits something unrecognized.

v0.4 — Anomaly test results across both live runs:

Document	Result	Basis
EU AI Act paper	MATCH	Four receptors bound at MEDIUM or higher (statutory-text, enactment-timing, severity calibration, inter-instrument linkage)
ISA guidance	WEAK MATCH	Three receptors bound at LOW confidence (statutory-text, inter-instrument linkage, procedural integrity); results flagged as provisional
The anomaly path (no receptor binds at any confidence) has not been exercised on either run. Both documents had plausible mapping onto established receptors, so the anomaly path remains the untested branch. Named as a v0.5 open item in §8.2.

The WEAK MATCH path was exercised for the first time in the ISA run. That's the first validation that the middle branch of the anomaly test produces useful output — the receptors ran, produced findings, and the results were correctly flagged as provisional.

4.4 Repertoire Expansion on Anomaly
When the anomaly test fires, the framework enters expansion mode:

Name the anomaly. What structural features does this document exhibit that the current repertoire doesn't bind to? Write them down as a fracture-class description, even if no modality currently sees them.

Scan adjacent disciplines. Which modalities in the current Grill are closest in What it sees to the anomaly description? Which modalities from adjacent fields (e.g., if the anomaly is a legal-coupling pattern, look at contract-law modalities) could plausibly bind?

Propose a new receptor. Either promote a low-confidence receptor to a candidate, or propose a modality not currently in the Grill.

Test the receptor. Apply the proposed modality to the document. If it produces a finding, it enters the repertoire at LOW confidence. If it produces nothing, log it as a candidate and move on.

Expansion is slow, and the framework treats it as such. A new receptor's confidence starts LOW and only rises with repeated successful bindings across multiple documents.

v0.3 expansion records (from the EU AI Act run):

Judicial-interpretation analysis entered the repertoire at LOW confidence. It's adjacent to statutory-text reading, and it directly addresses the interpretive question the EU AI Act paper names in its own Recital 9 caveat.

Enforcement-mechanism design was named as a repertoire gap but does not yet have an adjacent receptor to promote from. It stays as a named gap until a candidate modality is proposed.

v0.4 expansion records (from the ISA run):

Two expansion attempts were made against the two HIGH-value gaps surfaced by the ISA document.

Expansion attempt — placeholder-resolution tracking (successful):

Anomaly named: "The document contains an explicitly named placeholder (§7 on traditional knowledge), but the resolution mechanism — who owns it, when it must resolve, what triggers resolution — is not stated."

Adjacent discipline scan: procedural integrity is adjacent — its What it sees is "whether the procedure has a defined owner, trigger, or gate for each step." The blind spot is "steps that are named as deferred without a gate."

New receptor proposed: Placeholder-resolution tracking — checks whether each named placeholder has a stated owner, deadline, and resolution trigger.

Test: the §7 placeholder fails all three tests (no owner, no deadline, no trigger). The receptor produces a finding. LOW confidence, receptor added.

Expansion attempt — cross-document dependency mapping (partially successful):

Anomaly named: "The document depends on upstream ISA instruments (ISBA/29/C/10, ISBA/25/LTC/6/Rev.3, ISBA/17/LTC/7), but no auto-update mechanism is declared for when those change."

Adjacent discipline scan: inter-instrument linkage is adjacent — its What it sees is "how instruments reference each other." The blind spot is "whether the reference survives amendment of the referenced instrument."

New receptor proposed: Cross-document dependency mapping — for each cross-reference, checks whether the dependency is versioned, whether amendment of the upstream triggers re-review of the downstream, and who is the named owner.

Test: §26 defers review-trigger conditions to "the standardized procedure," which means the dependency is declared but the resolution is deferred. The receptor produces a partial finding — the dependency is acknowledged, but its auto-update mechanism is not. LOW confidence, receptor added.

4.5 The Binding Log
Every successful receptor-document binding is logged with:

Field	Value
Document class	The class of document the receptor bound to
Receptor	The modality that produced a finding
Findings count	How many findings the receptor produced
Finding type	What fracture class the findings belong to
Timestamp	When the binding occurred
Notes	Any caveats, edge cases, or unusual features
The binding log is the repertoire's memory. It grows monotonically — no receptor is removed from the repertoire unless it produces a contradictory finding on a document class it previously bound to cleanly. Even then, the removal is logged with the reason.

4.6 When Trajectory REPERTOIRE terminates
The trajectory terminates when the anomaly test produces a MATCH or WEAK MATCH result and the bound receptors have been run.

If the anomaly test produces ANOMALY and repertoire expansion fails to produce a new receptor, the framework emits a repertoire gap finding: a named, documented hole in the coverage. That finding is itself the deliverable for this document.

4.7 The one-way relationship
Like the Ember reservoir's readout, Trajectory REPERTOIRE reads the repertoire but does not modify it during a pass. Repertoire expansion is a separate, deliberate operation. A single document review cannot rewrite the repertoire it depends on. This is a design choice, not an oversight — it keeps the repertoire stable across document batches and prevents a single anomalous document from skewing the receptor map.


4.8 Signal-Pattern Detection — scope-caveat entries
The first live run (EU AI Act paper) surfaced a structural signal the framework didn't have a mechanism for: a document that names an open question and then declines to develop it is a complement entry the document itself didn't route to.

Concretely, the paper's Finding 2 includes a scope caveat stating that whether courts will read Recital 9 as covering Chapter V harms is "not something the Act's text settles beyond doubt." The paper flags the question, then moves on. From the framework's perspective, this is a signal that the judicial-interpretation modality was missing from the paper's own coverage — the paper correctly named a gap it couldn't close, but didn't route to it.

The rule. When the framework encounters a document whose text contains a pattern of the form "X is unclear / unsettled / open / beyond the scope of this document" paired with a specific interpretive, doctrinal, or empirical question, that pattern is automatically logged as a signal-caveat entry in the complement, regardless of whether the document's own authors pursued it.

Why this matters. Coverage gaps in a document aren't only what the authors didn't think to look at. They're also what the authors did look at, correctly named as unresolved, and then declined to pursue. Those named-but-unpursued questions are the highest-signal complement entries a document can produce, because the authors have already done the scoping work. The framework doesn't have to discover them; it just has to route to them.

How to log a signal-caveat entry. Add a row to the coverage table with:

Field	Value
Modality	The modality that would address the named question (may not yet exist in the Grill)
What it sees	The interpretive/doctrinal/empirical question as the document frames it
Applied?	No (the document declined to pursue)
Result	"Signal-caveat: named-but-unpursued"
The signal-caveat entry is a distinct category from a plain untried modality. It's higher-signal because the scoping is already done.

Operational cut. Not every "it's unclear" sentence triggers a signal-caveat entry. The pattern requires: (a) a specific named question, (b) in a scope that the document's own concerns would plausibly reach, (c) paired with an explicit decline-to-pursue. Vague hedges ("this is complex") don't trigger. Specific unanswered questions in-scope do.

v0.4 — Cross-document validation of signal-caveat detection:

The signal-caveat detection mechanism was designed on the EU AI Act run and validated on the ISA run. Results across both:

Document	Signal-caveat entries logged	Basis
EU AI Act paper	2	(a) Recital 9 judicial-interpretation caveat; (b) compliance-shield question in Finding 2
ISA guidance	4	(a) §7 placeholder for traditional knowledge; (b) §26 deferred review-trigger conditions; (c) §86 "data may be limited" limitation without resolution path; (d) §23 "meaningful manner" undefined in stakeholder consultation
Four entries on the ISA document vs. two on the EU AI Act paper. The mechanism fired on both, on structurally different document classes, and produced different counts. That's the first cross-document evidence that signal-caveat detection is a general pattern rather than a single-document artifact. The ISA document was denser in signal-caveat entries, which is plausible for a guidance document that has more deferred specifics than a diagnostic paper.


v0.5 — Two-pass validation (closes the v0.4 §8.2 open item "Signal-caveat false-positive reduction"):

The operational cut in §4.8 (a specific named question, in-scope, paired with an explicit decline-to-pursue) is a mechanical pattern match. Mechanical pattern matches over-fire on documents that hedge stylistically without actually declining to pursue anything ("this is a complex area" is not a signal-caveat; "whether X will hold up in court is not something this document settles" is). v0.4 ran the mechanism twice and both runs produced entries that held up under review, but two clean runs is not evidence the mechanism won't over-fire on a document written in a hedgier register. The framework now runs signal-caveat detection in two passes rather than one:

Pass 1 — mechanical detection. Scan the document for the pattern described in §4.8's operational cut. Log every candidate match as PROVISIONAL, with the exact sentence and section reference.

Pass 2 — scope validation. For each PROVISIONAL entry, the Architect checks it against the three-part cut explicitly, one clause at a time: (a) Is there a specific named question, or only a general hedge? (b) Is the question in a scope the document's own concerns would plausibly reach, or is it adjacent/off-topic? (c) Is there an explicit decline-to-pursue, or does the document actually go on to resolve it two paragraphs later? An entry that fails any of the three clauses is downgraded to REJECTED and removed from the complement; it is not silently dropped — the rejection and its basis are logged, so a reviewer can see what the mechanism proposed and why it was declined.

Only CONFIRMED entries (passed both clauses of Pass 2) rank in the complement per §3.3. This adds one review step per candidate but keeps the higher-signal property of signal-caveat entries (§4.8's core claim — that the document's own authors did the scoping work) honest: a false-positive signal-caveat entry would claim scoping work the document never actually did, which is worse than a missed one, because it misdirects the next-move recommendation with borrowed authority the document doesn't have.

Retroactive check against the two live runs. Applying the two-clause test to the six confirmed entries logged in v0.3 and v0.4 (2 from the EU AI Act paper, 4 from the ISA guidance document): all six pass both clauses on review. No entry is downgraded. This is not proof the two-pass mechanism catches every false positive — six data points from two documents is not evidence of a general false-positive rate — but it confirms the two-pass check doesn't silently invalidate the framework's existing findings, which was worth checking before adopting it.

4.9 Genre-Scope Test (v0.4 new)
The second live run (ISA guidance) surfaced a structural distinction the framework didn't have a rule for: a modality can be out-of-scope by document genre rather than merely untried.

Concretely, on the ISA run, enforcement-mechanism design was flagged as a candidate modality — the framework asked "will these recommendations actually compel compliance?" — but this question is genre-inappropriate for a guidance document. Guidance documents describe what compliance would look like; they don't compel it. The enforcement question is in scope for a regulation, but out of scope for guidance that is subordinate to regulation.

The framework didn't have a rule for this. It treated enforcement-mechanism design as merely untried (a complement entry), when in fact it should have been excluded from the complement by genre.

The rule. When the framework builds the complement for a document, it applies a genre filter before ranking. A modality is excluded from the complement if:

The document is classified into a genre (guidance, regulation, specification, contract, manual, advisory, etc.), AND

The modality's What it sees column is structurally inappropriate for that genre — meaning the genre by definition cannot satisfy the modality's requirement.

Genre classifications and typical out-of-scope modalities:

Genre	What it is	Inappropriate modalities (typically)
Guidance	Recommendations, best practices, technical advice	Enforcement-mechanism design (guidance doesn't compel), adversarial-craft (guidance isn't a competitive act)
Regulation	Binding rules with penalties	Interpretive-framing analysis (regulation is drafted to be read, not interpreted away) — but this varies
Specification	Technical requirements, standards	Political-economy analysis (specifications aren't political documents)
Contract	Mutual obligations with remedies	Cross-jurisdictional comparison (contracts are jurisdiction-specific by design)
Advisory	Expert opinion, non-binding input	Enforcement-mechanism design, economic-incentive analysis (advisories don't set incentives)
These classifications are declared, not derived. The table is a starting point; new genres can be added as new document types are processed.

How to apply the genre filter:

Classify the document's genre from the text's own signals (title, verbs, presence of binding language, presence of penalty language, presence of "should" vs. "shall").

For each complement entry, check whether the modality's What it sees column is structurally appropriate for the genre.

If inappropriate, exclude the entry from the complement and log it under genre_exclusions in the Harvest Block, with a one-line basis.

Why this matters. Without the genre filter, the framework wastes budget ranking modalities that couldn't produce findings anyway. Enforcement-mechanism design on guidance isn't untried; it's inapplicable. Distinguishing the two keeps the complement honest — a modality is either blocked by genre (out of scope) or unblocked but not yet applied (a live candidate).

v0.4 — Genre filter application on the ISA run:

The ISA document was classified as guidance (title includes "Recommendations on technical guidance"; verbs are predominantly "should" rather than "shall"; no penalty language appears; document explicitly states it complements rather than enforces the standardized procedure).

Genre-excluded modalities for this document:

Modality	Reason for exclusion
Enforcement-mechanism design	Guidance does not compel compliance; the question is genre-inappropriate
Adversarial-craft analysis	Guidance documents are not competitive artifacts; the question is genre-inappropriate
Both were previously flagged as complement entries in the ISA run analysis. With the genre filter applied, they move to genre_exclusions and are removed from the ranked complement.

Operational caveat. The genre filter is a declared heuristic, not a computed rule. Genre classification requires judgment, and the mapping from genre to inappropriate modalities is not complete. The rule exists to make the exclusion explicit and routable, not to pretend it is automatic. Where the genre is ambiguous (e.g., a document that mixes guidance and regulation), the framework should default to not applying the filter and treating modalities as potentially in-scope.


v0.5 amendment — Genre classification standard (closes the v0.4 §8.2 open item "Genre classification standard"):

The v0.4 rule classified genre "from the text's own signals (title, verbs, presence of binding language, presence of penalty language, presence of 'should' vs. 'shall')" but didn't say why those particular signals are the right ones to check, or in what order. Genre theory in linguistics gives this an actual basis: a genre is defined by a shared communicative purpose, and that purpose is realized through a recognizable, ordered structure of "moves" — recurring functional units a document performs in sequence — rather than through topic or vocabulary alone (Swales, 1990). A document's genre is diagnosable from its moves and the linguistic choices that realize them (modal verbs, obligatory vs. optional structural units, characteristic openings and closings) well before its full content is read.

This licenses a firmer, ordered checklist in place of the v0.4 flat list. To classify a document's genre:

Check the title and any self-description for an explicit genre claim ("recommendations," "guidance," "regulation," "standard," "advisory opinion"). A document that names its own genre in its title has already done the classification work; take it at its word unless the body contradicts it.

Check the modal-verb profile of the operative clauses. Predominant "shall" / "must" signals a genre that compels (regulation, contract, mandatory standard). Predominant "should" / "may" / "is encouraged to" signals a genre that recommends (guidance, advisory, best-practice). A mixed profile is itself diagnostic — see the boundary-handling rule below.

Check for a penalty or consequence clause tied to non-performance. Presence signals regulation or contract; absence, combined with a "should"-dominant modal profile, corroborates guidance or advisory.

Check the document's own stated relationship to other instruments ("complements," "is subordinate to," "implements," "supersedes"). A document that explicitly subordinates itself to another instrument is signaling a genre position (guidance under a regulation) regardless of its internal modal profile.

These four checks are an ordered move-sequence, not four independent votes — check 1 first, and treat 2–4 as corroboration or as the tie-breaker only when check 1 is silent or ambiguous. This keeps the classification routable (§4.9's original design goal) while giving each check a stated reason for being on the list, rather than an unexplained heuristic.

Caveat on the borrowed theory. Genre theory as cited above was developed for and validated against academic and professional writing (research articles, grant proposals, business correspondence) — not specifically for legal-regulatory instruments. The four-check structure above is PKPF's own adaptation of the underlying insight (purpose is signaled by recurring structural moves), not a direct application of a legal-genre-specific model. Named honestly per §8.1.

v0.5 amendment — Genre-boundary handling (closes the v0.4 §8.2 open item "Genre-boundary handling"; supersedes the operational caveat's default rule above):

The v0.4 default — "where the genre is ambiguous, the framework should default to not applying the filter and treating modalities as potentially in-scope" — was a single-vector default: pick one path (include everything) and move on. That default under-costs the case where genre ambiguity is masking a genuine mismatch (a document that is 90% guidance but has one binding annex), because it always resolves toward inclusion regardless of what's actually driving the ambiguity.

v0.5 replaces the default with the same dual-response principle ASRF uses for its own Domain Friction Matrix (§3 of that document): when a document exhibits the structural markers of two conflicting genres at meaningful strength — not a single stray "shall" in an otherwise "should"-dominant document, but a document with a substantial binding section embedded in a substantially advisory one, or vice versa — single-vector operator discretion (pick one genre, apply its filter) is revoked. Instead:

Run the genre filter twice — once under each candidate genre classification — and produce two ranked complements.

Log both in the Harvest Block's genre_exclusions field, each tagged with the genre it was run under.

Flag the document as MIXED-GENRE in the mode_basis line, so a reviewer reading the Harvest Block in isolation knows two parallel analyses were performed rather than one arbitrated one.

This costs a second complement-ranking pass on exactly the class of document where the framework is least confident about which genre applies — which is the same cost-vs-thoroughness tradeoff already named for TRAJECTORY:BOTH in §2.5 ("running both is cheaper than running the wrong one and missing a finding") and for fusion in general (§5.4). It is not free, and it is not meant to be; the alternative — silently defaulting to one genre's filter on an ambiguous document — is the single-vector operator discretion this rule exists to prevent an anomalous document from exploiting. Neither of the two live runs produced a mixed-genre document (the EU AI Act paper is cleanly diagnostic-regulatory; the ISA guidance is cleanly advisory), so this rule, like the anomaly path in §4.3, remains designed but unexercised. Named as a v0.6 open item to test.

4.10 ASRF Coupling — Anomaly Classification Handoff (v0.5 new)
This section is new in v0.5. It formally couples Trajectory REPERTOIRE to the companion document ANOMALY STRATIFICATION & RESPONSE FRAMEWORK (ASRF) v0.4, and closes the v0.4 §8.2 open item "Confidence-band drift check."

Why this coupling exists. PKPF's Anomaly Test (§4.3) already does something structurally identical to what ASRF exists to do: it takes a detected deviation (a document that doesn't cleanly bind to the existing repertoire) and decides what to do about it. But PKPF's own version of this decision is thin — MATCH, WEAK MATCH, or ANOMALY, with no account of what kind of anomaly it is, how severe the consequence of misjudging it would be, or whether the right response is to absorb it into the baseline or treat it as a one-off. ASRF is built, independently of PKPF, to answer exactly those three questions for any declared deviation from any provenanced baseline (§0 of that document). PKPF's Dead Batch log and Repertoire Table (§3.4, §4.2) are a provenanced baseline in ASRF's sense — they record how the baseline was generated (accumulated live runs), when it was last validated (the most recent binding), and who has authority to alter it (the Architect) — which is exactly the metadata ASRF's Step 0 requires before it will classify anything.

When the handoff fires. Not on every document — only when Trajectory REPERTOIRE's own mechanisms produce one of two triggers:

Trigger 1 — the Anomaly Test (§4.3) returns ANOMALY (no receptor binds at any confidence). This is PKPF's own definition of "a deviation from the established baseline," which is ASRF's Anomaly definition (§1 of that document) word for word.

Trigger 2 — Repertoire Expansion (§4.4) surfaces a gap rated HIGH value under §3.3's ranking criteria (expected coverage × fusion potential / cost), regardless of whether the Anomaly Test itself returned ANOMALY, WEAK MATCH, or MATCH. A HIGH-value gap inside an otherwise-MATCHing document (as happened twice — Gap 1 and Gap 2 in both worked examples were HIGH value inside WEAK MATCH / MATCH results, not ANOMALY results) is exactly the case PKPF's own confidence-band rule admitted it had no drift-check mechanism for.

What gets handed off. The anomaly description PKPF already writes at Repertoire Expansion Step 1 ("Name the anomaly") is passed to ASRF as the detected_deviation. PKPF supplies the baseline provenance ASRF's Step 0 requires directly from its own Dead Batch/Repertoire records — no new documentation burden.

What comes back, and what PKPF does with it:

Domain classification (ASRF §2, one of eight domains). This answers a question PKPF's own language ("adjacent discipline scan," §4.4) gestures at but never made explicit: what kind of gap is this? A gap where the document itself named the limitation and the framework just lacks a matching modality (the pattern behind every signal-caveat entry logged so far) classifies as D8 Heuristic — ASRF's own domain perspective for D8 is "a surprise that does not fit the established pattern... the spark of learning," which is precisely what a signal-caveat-driven repertoire gap is. A gap that recurs across multiple document classes and starts to look like a genuine blind spot in the whole Grill — not "this document didn't fit," but "nothing in the current modality list would have fit any document like this" — classifies as D3 Epistemic, whose response archetype (Cultivate/Contain: replicate to disprove; if it holds, revise the theory; if error, discard) is exactly PKPF's own existing rule that a new receptor starts at LOW confidence and needs repeated bindings before promotion (§4.4). ASRF gives that existing caution a stated theoretical basis instead of leaving it as an unexplained house convention.

Strain type (ASRF §1/§3, Elastic Recovery vs. Plastic Deformation, grounded in fracture mechanics — Griffith, 1921). This gives PKPF a vocabulary it lacked for a distinction it needed: is this repertoire gap a property of this one document (Elastic — the repertoire's baseline is fine as-is, the document is just an outlier) or does it signal that the repertoire's own map needs to permanently change (Plastic — the baseline should shift; the candidate modality should eventually be promoted into the Grill as a standing receptor, not just logged as a one-off finding)? This distinction feeds directly into the Formula maturation metric (§8.1).

Severity rating (ASRF §5, S1–S4, mapped from PROPORTION's consequence-severity axis). PKPF's own ranking (§3.3) already scores expected coverage informally as HIGH/MEDIUM/LOW; ASRF's severity scale gives that score a consequence attached to it, and with the consequence, a rule: per ASRF §5, "S1 and S2 anomalies mandate the full AEM evaluation... and require a separated verifier... before the response protocol is executed." Translated into PKPF's own vocabulary: a repertoire gap that ASRF rates S1 or S2 may not be promoted from a candidate modality to a LOW-confidence bound receptor on the strength of a single document's finding alone — it requires the Bite (§1, "a single reviewer's read-through") to independently confirm the finding before the Binding Log entry is logged, even though PKPF's own §4.4 procedure would otherwise treat one successful test as sufficient for LOW-confidence entry. This is the confidence-band drift check the v0.4 open item asked for: not a fixed binding-count trigger, but a severity-conditional verification requirement.

How to log an ASRF handoff. Add a section to the Harvest Block (schema updated in §7):

text
ASRF_CLASSIFICATION:
  handoff_triggered: [true | false]
  trigger_basis: [ANOMALY result | HIGH-value repertoire gap, one line]
  domain: [D1-D8 | N/A]
  strain_type: [ELASTIC_RECOVERY | PLASTIC_DEFORMATION | N/A]
  severity: [S1 | S2 | S3 | S4 | N/A]
  verifier_required: [true | false] # true if severity is S1 or S2
  disposition: [logged as candidate | promoted to LOW-confidence receptor pending verifier | promoted to LOW-confidence receptor, verified]

Retroactive classification of the two live runs. Neither worked example (§6.2, §6.3) ran this handoff live — the coupling didn't exist yet when they were run. Applying it retroactively, for the record:

Gap	Trigger	Domain (retroactive)	Strain (retroactive)	Severity (retroactive)
Judicial-interpretation analysis (EU AI Act)	HIGH-value gap, signal-caveat driven	D8 Heuristic	Plastic (promoted, now a standing receptor)	S3 — the gap was real but the document's own scope caveat already bounded the consequence of not closing it
Enforcement-mechanism design (EU AI Act)	HIGH-value gap, no adjacent receptor	D3 Epistemic	Undetermined — expansion failed, no test occurred	S2 — the paper's own central finding (Finding B, the symmetry-audit result) depended on this exact question, so misjudging this gap's severity would have meant missing the paper's most consequential structural blind spot
Placeholder-resolution tracking (ISA)	HIGH-value gap, signal-caveat driven	D8 Heuristic	Plastic (promoted, now a standing receptor)	S3 — analogous to judicial-interpretation analysis above
Cross-document dependency mapping (ISA)	HIGH-value gap, signal-caveat driven (implicit)	D7 Systemic — the gap concerns whether a network of cross-referenced instruments stays consistent under amendment, which is a structural/systemic question rather than a paradigm question	Plastic (promoted, now a standing receptor)	S3
This retroactive pass is illustrative, not a validated re-scoring — it demonstrates that the coupling produces a coherent classification against real prior findings, but it is not evidence the classification would have changed either run's actual next-move recommendation (it wouldn't have; both runs already promoted the modalities the ASRF pass above would flag as Plastic). Its value is in the enforcement-mechanism-design row: had this coupling existed during the v0.3 run, the S2 severity rating would have required a separated verifier before the framework treated "no adjacent receptor exists" as license to simply leave the gap open across two full version cycles (v0.3 and v0.4) with no expansion attempt. That is itself a finding this section produces about the framework's own history, in the spirit of §5.5's symmetry audit: PKPF diagnoses documents for leaving named questions unresolved (Finding A / Finding D in the EU AI Act run; §4.8 generally) and had, until this section, been doing the same thing to its own repertoire gap.

4.11 Candidate Modalities Awaiting Repertoire Entry (v0.5 new)
This section closes four of the modality-definition open items carried in v0.4 §8.2: the adversarial-craft threat model (carried from v0.3), the enforcement-mechanism design receptor (carried from v0.3), boundary-definition analysis, and undefined-judgment-term detection (both surfaced in v0.4). Data-provenance audit, the fourth v0.4-surfaced gap, is also defined here.

None of the five modalities below has been tested against a live document under v0.5. Per §4.4, a candidate modality enters the repertoire at LOW confidence only after it is applied to a real document and produces a finding. What follows are complete "What it sees" / "What it's blind to" definitions — the missing ingredient v0.4 named for each — not repertoire entries. They are eligible for the Live Grill (§3.2) the next time a document of a plausibly matching class enters the framework.

Modality	What it sees	What it's blind to	Grounding	Genre scope
Boundary-definition analysis	Whether a term that draws a category boundary (e.g., "coarse filter" vs. "fine filter," "material" vs. "immaterial," a size or distance threshold) is specified by a general, restatable rule, or only by worked example(s) applied to one instance. The operational test: could a reader determine which side of the boundary a genuinely novel case falls on using only the document's own text, without the worked example? If not, the boundary is precisified by example, not by rule.	Whether the boundary, once stated as a rule, is the correct or fair place to draw it. The modality tests for the presence of a general rule, not its substantive merit.	Adapted from the philosophical treatment of vague predicates and precisification (Fine, 1975; supervaluationist accounts surveyed in the Stanford Encyclopedia of Philosophy's entry on the sorites paradox). The modality borrows the diagnostic move — a boundary can be given by an admissible general rule (a "precisification") or left to be inferred from a single worked instance — without adopting or needing to resolve the underlying metaphysical debate about vagueness itself. Caveat: the source literature concerns natural-language predicates ("heap," "tall"); applying the same diagnostic move to a technical regulatory boundary term is an analogical transfer, not a direct application, and is named as such in §8.1.	Applies across regulation, guidance, specification, and standard genres wherever a category boundary is load-bearing (i.e., a downstream obligation or classification turns on which side of the boundary a case falls). Not applicable to genres with no boundary-drawing content (e.g., a pure narrative or advisory-opinion genre with no classificatory function).
Undefined-judgment-term detection	Whether a judgment term in a load-bearing clause ("meaningful," "appropriate," "reasonable," "adequate," "best-practice") is accompanied by a resolution standard — a stated test, factor list, or reference point that lets a reader or a reviewing body determine whether the term's threshold was met — or is left to stand alone. Operational test, in two parts: (a) fair-notice — could a party bound by the clause determine in advance what would satisfy it? (b) discretion-constraint — is there any check on the discretion of whoever applies the term after the fact? A term failing both parts is flagged; a term failing only one is flagged at lower priority.	Whether the term should have a resolution standard as a matter of policy — some judgment terms are deliberately left open to preserve case-by-case flexibility, and that can be the correct drafting choice. The modality detects the absence of a standard; it does not conclude the absence is a defect.	Grounded in two convergent legal-theory sources: the economic "rules vs. standards" distinction (Kaplow, 2000, as applied to AI governance contexts in recent scholarship) — rules cost more to set ex ante but less to interpret ex post, standards the reverse, and a term with no resolution standard has taken on all of the ex post interpretive cost with none of the ex ante specification benefit; and the two-part void-for-vagueness test from U.S. constitutional doctrine (fair notice to the person bound, and a constraint on arbitrary or discriminatory application by the enforcer) — the two-part operational test above is a direct adaptation of that doctrinal pair, generalized past its criminal-law origin to any load-bearing judgment term. Caveat: void-for-vagueness is a constitutional doctrine specific to certain legal systems; the two-part test is borrowed as a diagnostic heuristic, not asserted as a legal conclusion that any given clause is unconstitutionally vague.	Applies across regulation, guidance, contract, and standard genres wherever a judgment term gates an obligation or a compliance determination. Lower priority (but not excluded) in advisory genres, where open-textured language is more often a deliberate feature.
Data-provenance audit	Whether a document that lists or relies on external data sources (a bibliography, an evidence base, an annex of repositories) also discloses, for each source or tier of sources, its reliability, coverage, latency, and known limitations — or lists sources without any quality disclosure, leaving a reader unable to weigh one source against another.	Whether the underlying data is actually reliable. The modality audits whether provenance and quality information is disclosed, not whether the data itself would pass an independent quality check — that is a separate, deeper verification the modality doesn't perform.	Grounded in the FAIR data principles (Wilkinson et al., 2016 — Findable, Accessible, Interoperable, Reusable) and the standard data-quality dimensions used across data-quality-assessment-framework literature (reliability, timeliness, coverage, completeness). The modality's operational test is a lightweight version of a FAIR/DQ audit: does the document give a reader enough metadata about each source to assess fitness for purpose, per FAIR principle F.2 ("data are described with rich metadata")?	Applies across guidance, regulation, and specification genres that build a recommendation or requirement on an external evidence base. Not applicable where a document doesn't cite external data sources at all.
Enforcement-mechanism design	Whether a stated obligation is coupled to a compliance-forcing predicate — a penalty, a gate, a specified consequence for non-performance, or a mechanism that makes performance a precondition for something the obligated party wants — or merely describes a desired state without any such coupling (a duty rather than a self-enforcing gate, in this framework's own vocabulary from §5.5).	Whether the obligation should be self-enforcing as a matter of policy. Advisory and guidance instruments often correctly choose not to compel; the modality detects the absence of a compliance-forcing predicate, not whether one was owed.	Grounded in the "hard law / soft law" legalization literature in international-relations and regulatory theory, which treats obligation, precision, and delegation (including enforcement delegation) as independent dimensions of an instrument's design rather than a binary binding/non-binding label. The modality's core question — "does this provision compel, or only describe?" — is that literature's obligation dimension made operational at the clause level.	Genre-conditional per §4.9's table: in-scope for regulation and contract genres (where enforcement is the genre's own claimed function); genre-excluded for guidance and advisory genres (per the existing §4.9 exclusion, carried forward unchanged from v0.4). This modality is the clearest illustration of why the genre filter exists at all — applying it to the ISA guidance document, as the v0.4 run correctly declined to do, would have scored a false gap.
Adversarial-craft analysis (threat model, v0.5 new definition)	Whether a specific structural weakness in a document — an undefined term, a missing enforcement predicate, a deferred resolution — plausibly serves a specific, ascertainable interest, tested against a three-part operational cut: (a) the weakness has the surface form of an oversight rather than a stated exception; (b) the absence, if resolved in the more protective direction, would impose an ascertainable cost on an identifiable class of actor; and (c) comparable provisions elsewhere in the same document or in peer documents from the same drafting body do resolve the analogous question, showing the drafters were capable of closing this kind of gap when they chose to. A weakness passing all three prongs is flagged as adversarial-craft-plausible; a weakness passing only one or two is left as an ordinary repertoire gap or signal-caveat entry.	Actual intent. The modality cannot and does not determine that a weakness was placed deliberately — only that the structural pattern consistent with deliberate placement is present. It produces a flagged pattern, never an accusation, and the Harvest Block must record it as such.	Grounded in the "moribund hard law" / non-compliance-by-design literature in international-relations game theory, which documents a real, studied mechanism by which negotiating parties knowingly adopt binding-looking provisions they expect will not be enforced, for domestic political cover — i.e., an actual, citable case where prong (c) above (drafters demonstrably capable of stricter language) coexists with an unenforced provision by design rather than by oversight. This grounds the modality in a documented real-world pattern rather than treating "was the weakness placed intentionally" as unfalsifiable speculation. Caveat: the source literature is specifically about multi-state treaty design; extending its logic to single-institution regulations, corporate contracts, or guidance documents is an analogical transfer that has not itself been tested, and the three-part cut above is this framework's own operationalization, not a direct quotation of the source model.	Genre-excluded for guidance and advisory genres per §4.9 (a guidance document is not a competitive artifact against which "was this crafted to favor an actor" is a coherent question in the same way). In-scope for regulation and contract genres, where the drafting process is adversarial by construction (multiple parties or interest groups with divergent stakes negotiate the text).

v0.6 — Repertoire table updated after the ASRF run:

Receptor	Bound to	Binding count	Confidence	Basis
Statutory-text reading	AION protocol specification	1	LOW	First binding, ASRF run
Inter-instrument linkage	AION protocol specification	1	LOW	First binding, ASRF run
Procedural integrity	AION protocol specification	1	LOW	Second class bound (previously ISA)
Cross-document dependency mapping	AION protocol specification	1	LOW	Second class bound (previously ISA); same finding type both times
Boundary-definition analysis	AION protocol specification	1	LOW	First-ever live binding — promoted from §4.11 candidate
Undefined-judgment-term detection	AION protocol specification	1	LOW	First-ever live binding — promoted from §4.11 candidate
Enforcement-mechanism design	AION protocol specification	1	LOW	First-ever live binding — promoted from §4.11 candidate
Severity calibration	Cross-class	3+	HIGH	Third document class now confirms this receptor's class-independence
Note: the confidence bands (§4.2) are per-class, not universal — a receptor's second binding on a NEW class starts that class's own count at 1, even if the same receptor is already bound elsewhere. Procedural integrity and cross-document dependency mapping are each now bound on two classes (ISA, and this one) but neither has reached MEDIUM on either class individually; what's notable is that both produced the same finding type on their second class as on their first, which is a stronger signal than the raw binding count shows on its own. See §6.6's cross-document comparison.

v0.6 — §4.11 candidate modality status updated. Three of the five modalities defined in v0.5 are no longer candidates; they are bound receptors as of the table above. Their §4.11 entries are retained as reference definitions (a bound receptor's "What it sees" doesn't stop being useful just because it's no longer a candidate), with a status line added to each:

Boundary-definition analysis — PROMOTED (v0.6, ASRF run). LOW confidence, one class bound.

Undefined-judgment-term detection — PROMOTED (v0.6, ASRF run). LOW confidence, one class bound.

Enforcement-mechanism design — PROMOTED (v0.6, ASRF run). LOW confidence, one class bound. Its genre-scope column, written in v0.5, addressed only regulation/contract (in) and guidance/advisory (out); the ASRF run surfaced a document that is neither — a self-declared "specification" genre with unusually strong binding-modal-verb intensity and an actual self-enforcing gate. Resolved live (§6.5.1): a specification-genre document is in-scope for this modality when its own modal-verb profile (§4.9 checks 2–3) leans toward compulsion rather than description, and out-of-scope when it doesn't. The genre scope column is updated accordingly: "in-scope for regulation and contract genres; in-scope for specification genres whose modal-verb profile leans compulsory per §4.9 checks 2–3; genre-excluded for guidance, advisory, and descriptive-specification genres."

Data-provenance audit — still a candidate, unbound. The ASRF run surfaced a real scope gap in this modality's own definition rather than a binding: its "What it sees" column is written for external data repositories (a bibliography, an evidence base, an annex — the pattern the ISA document exhibited), and does not cover a document that cites scientific or theoretical frameworks as settled grounding without disclosing their contested status (the pattern ASRF exhibits with Friston, 2010 and Matzinger, 1994). These are adjacent but distinct failure modes — one is about data reliability disclosure, the other about theoretical-claim contestability disclosure. Rather than stretching data-provenance audit's own definition to cover both and diluting the FAIR-grounded test it was built around, this is named as a new, separate, still-undefined gap in §6.5.5 and carried to §8.2 as its own open item.

Adversarial-craft analysis — still a candidate, unbound. Its genre-scope column, written in v0.5, gives one basis for exclusion ("guidance and advisory... is not a competitive artifact") but doesn't address a second, distinct exclusion basis the ASRF run surfaced: a single-author, non-negotiated specification has no adversarial multi-party drafting process for the modality's threat model to apply to in the first place, regardless of the document's genre. Updated: "genre-excluded for guidance and advisory genres (no competitive artifact); also excluded, independent of genre, for any document with a single author or drafting body and no multi-party negotiation — the three-part cut's prong (c) presumes a drafting process capable of producing a comparable-but-different provision from a different negotiating interest, which a non-negotiated document doesn't have."

Section 5 — Fusion Findings (shared)
This is the strongest move in the framework and the one most review pipelines skip. It applies in four configurations:

Modality fusion — running two or more modalities on the same document and looking for interference patterns.

Trajectory fusion — running both Trajectory COMPLEMENT and Trajectory REPERTOIRE on the same document.

Cross-document fusion — running the same modality or trajectory across a batch of documents and looking for patterns that no single document reveals.

Cross-document pattern comparison (v0.4 new) — producing an automatic comparison table across multiple document classes once a second class has been processed.

5.1 Modality fusion
Fusion means: running two or more modalities on the same document and looking for interference patterns — findings that appear in the combination but not in either modality alone.

Examples:

Timeline framework + coupling framework. A timeline shift is unremarkable alone. A coupling increase is unremarkable alone. A timeline shift coupled with an increase in cross-section dependency is a specific failure mode neither framework names on its own.

Ambiguity framework + harm-chain framework. An ambiguous defined term is a minor editorial issue alone. An ambiguous defined term inside a multi-step harm chain is a leverage point.

Consent framework + surveillance framework. Either alone produces standard findings. Combined, they reveal whether consent is structurally performative under surveillance conditions.

The pattern: fusion findings are not the union of the two modalities' findings. They are new findings produced by the co-occurrence. That's the interference pattern.

How to log fusion: same table as the Coverage Table, but with a Fusion with column, and a row for each fusion pair. The What it sees column describes the interference pattern, not the individual modality's contribution.

Why most pipelines skip this: running modalities in parallel and stacking findings is easy. Running them in combination and looking for emergent patterns requires holding both frames at once. It's the difference between a checklist and a lens fusion.

5.2 Trajectory fusion
Running both COMPLEMENT and REPERTOIRE on the same document produces an output neither trajectory produces alone.

The COMPLEMENT output is: what hasn't been tried, ranked by expected yield.

The REPERTOIRE output is: what has worked before, and whether this document falls outside the pattern.

The fusion output is the intersection: modalities that are both untried on this document class AND have plausible receptor potential given the document's visible features.

Concretely: if Trajectory COMPLEMENT surfaces "Framework G is untried on regulatory text," and Trajectory REPERTOIRE's receptor table shows Framework G has HIGH confidence on governance specs but no binding on regulatory text, the fusion says Framework G is a live untested receptor for this document — the highest-value candidate in the complement.

This fusion is what the LUDIC-on-PKPF cross-application was pointing at: the coverage search and the detection search have different information, and their intersection is more informative than either alone.

v0.4 — Cross-document validation of trajectory fusion:

Trajectory fusion was exercised on both live runs. Results across both:

Document	Top modality from fusion	Basis for ranking
EU AI Act paper	Judicial-interpretation analysis	Untried (COMPLEMENT) + adjacent to proven receptor (REPERTOIRE) + signal-caveat entry
ISA guidance	Placeholder-resolution tracking	Untried (COMPLEMENT) + newly-added receptor (REPERTOIRE) + signal-caveat entry
Both runs produced the same fusion pattern: the top-ranked modality was the one satisfying all three criteria (untried + receptor-adjacent + signal-caveat). That's the first cross-document evidence that trajectory fusion produces consistent output shape.

5.3 Cross-document fusion
Running the same modality across a batch of documents reveals patterns that no single document exhibits:

Recurring fracture classes. A modality that produces the same finding type across multiple documents signals a systemic issue, not a one-off.

Receptor drift. A receptor that binds at HIGH confidence for a while and then starts producing weaker findings signals a shift in the document class itself.

Missing receptor patterns. Documents that consistently produce anomalies across a batch reveal which receptor patterns the repertoire most needs to add.

Cross-document fusion is the mechanism by which the Formula — the learned map of which modalities work on which document types — actually gets learned. It's the PKPF equivalent of the Ember readout's offline training step.

5.4 Fusion-pair ranking
Fusion is combinatorially expensive. With N modalities, there are N(N−1)/2 pairs. Most are inert. The framework needs a rule for which pairs to fuse first.

The rule, drawing from the LUDIC pass's dominance-selection approach:

Restrict to pairs whose What it sees columns share at least one fracture class. If no fracture class is shared, the pair is unlikely to produce interference.

Among those, rank by cross-trajectory potential. Does the pair contain one modality from the high-confidence receptor list and one from the untried complement? That's the highest-value pair — a proven modality meeting an untested one.

Among remaining ties, break by the Architect's declared purpose for this document. The reason is the record; no numbers are invented to disguise the judgment.

5.5 Symmetry Audit Rule
The first live run (EU AI Act paper) surfaced a structural pattern that the framework should apply as a general rule: any document that diagnoses a problem in a target should be checked for whether the same diagnostic modality was applied to the document's own proposed solutions.

Concretely, the EU AI Act paper's Finding 1 identifies a distinction between a duty (a rule that describes what compliance would look like) and a self-enforcing gate (a mechanism that compels compliance). The paper applies this distinction correctly to the Act's enforcement gap. It does not apply the same distinction to its own four resolutions — which are duties, not gates, and which were not tested against the enforcement-mechanism question.

The rule. When the framework processes a document that both (a) diagnoses a structural problem in a target and (b) proposes a solution or set of solutions, the framework automatically runs the diagnostic modality against the proposed solutions themselves before considering the pass complete.

Why this matters. Self-diagnosis is asymmetric. A document that catches a problem in its target is primed to see that class of problem in the target. It's much less primed to see the same problem in its own solutions. The symmetry audit rule closes that asymmetry by forcing the diagnostic to run in both directions.

How to log a symmetry audit. Add a section to the Harvest Block:

text
SYMMETRY AUDIT:
  diagnostic_modality_run: [the modality the document applied to its target]
  applied_to_own_solutions: [YES | NO | PARTIAL]
  findings: [list any instances where the document's own solutions fail the
             diagnostic the document applied to its target]
Operational cut. The rule fires when the diagnostic modality is named explicitly in the document. If the document's diagnosis is implicit ("this seems weak"), the rule doesn't fire. The rule requires a named diagnostic — a stated distinction, test, or criterion — so the audit can check whether the same test was applied to the solutions.

First application (EU AI Act run). The paper's Finding 1 named the "duty vs. self-enforcing gate" distinction and applied it to the Act. The same test run against the paper's four resolutions produces Finding B from §6.2.5: the resolutions are duties, not gates, and the paper didn't apply its own test to them. That's a real finding the framework produced by routing the rule the paper itself had named.

v0.4 — Symmetry audit on the ISA run:

The ISA guidance document was tested for symmetry-audit applicability. Result: N/A — the rule does not fire.

Basis: the symmetry audit requires (a) the document diagnoses a structural problem in a target, AND (b) the document proposes solutions. The ISA guidance does neither. It provides recommendations, not diagnoses — it doesn't name a structural failure in a target document, and it doesn't propose solutions to a problem it has identified. It provides guidance on how to develop regional environmental management plans.

The N/A is recorded rather than skipped, per the framework's honesty standard. The audit result — even when it's not applicable — is part of the pass record.


5.6 Cross-Document Pattern Comparison (v0.4 new)
The second live run (ISA guidance) produced the first opportunity for a structural comparison the framework didn't have a mechanism for: once two document classes have been processed, the framework can produce an automatic comparison table showing structural patterns across classes.

Concretely, comparing the EU AI Act run to the ISA guidance run reveals the following patterns:

Pattern	EU AI Act paper	ISA guidance document
Document class	EU regulation red-team	ISA environmental regulatory guidance
Genre	Diagnostic	Guidance
Mode assignment	BOTH (default)	BOTH (default)
Anomaly test result	MATCH	WEAK MATCH
Top modality from fusion	Judicial-interpretation analysis	Placeholder-resolution tracking
Signal-caveat entries	2	4
Repertoire gaps surfaced	4	4
New receptors added	1	2
Symmetry audit	Fired (Finding B)	N/A (no diagnostic)
Enforcement-mechanism gap	Central finding	Genre-excluded
Findings produced	4	6
The pattern. Both runs:

Fired the default mode-selection rule (novel class, plausible mapping)

Produced a trajectory-fusion top-ranked modality satisfying the same three criteria (untried + receptor-adjacent + signal-caveat)

Surfaced four repertoire gaps

Logged signal-caveat entries at different counts (2 vs. 4)

The differences. The EU AI Act document is a diagnostic paper — it names a problem and proposes solutions — so symmetry audit fired. The ISA document is guidance — it doesn't diagnose or propose solutions to a problem it names — so symmetry audit didn't fire. The genre difference is the direct cause of the audit-result difference.

The mechanism. When a second document class has been processed and logged, the framework automatically produces a cross-document comparison table in the Harvest Block. The comparison surfaces structural patterns (what's consistent across classes) and structural differences (what varies), which is the first step toward building the Formula — the learned map of which modalities work on which document types.

How to log a cross-document comparison. Add a section to the Harvest Block:

text
CROSS_DOCUMENT_COMPARISON:
  classes_compared: [list of document classes with logged bindings]
  consistent_patterns: [patterns that hold across all classes]
  varying_patterns: [patterns that differ, with the basis for the difference]
  formula_progress: [one line — what the comparison reveals about the
                     modality × document-class map]
The comparison is produced when at least two classes have been logged. A single-class dataset produces no comparison.


v0.5 amendment — Cross-document comparison threshold (closes the v0.4 §8.2 open item "Cross-document comparison threshold"):

§5.6 as written fires "when at least two classes have been logged," which answers when the mechanism starts but not what happens as classes accumulate past two. v0.5 defines the scaling rule:

At 2 classes (current state): the comparison is a pairwise table, as shown in §6.4 — one column per class, consistent_patterns and varying_patterns as flat lists.

At 3 or more classes: the comparison becomes an N-class matrix rather than a pairwise table. consistent_patterns is reported as a fraction ("mode assignment fired the default rule in 4 of 4 classes") rather than a simple list, because a pattern holding across 2 of 4 classes is a materially different claim than one holding across 2 of 2. varying_patterns is grouped by which classes share a value, not left as an unordered list of differences, so a reviewer can see clustering (e.g., "diagnostic-genre classes show symmetry-audit firing; guidance-genre classes don't" is a cluster claim the matrix should surface directly rather than leave for the reader to notice).

A pattern that has held across 3 or more classes is promoted from "observed" to "provisionally general" in the formula_progress line — reusing the same confidence-band logic already established for receptors (§4.2: LOW at 1–2, MEDIUM at 3–6) rather than inventing a separate threshold system. A pattern observed at only 2 classes stays labeled "observed, not yet general," consistent with the framework's existing practice of not overclaiming from small samples (§8.1's own limitation on the Formula: "two documents is not volume. It's the beginning of a map.").

This rule is itself untested past 2 classes — the framework has not yet processed a third document. It is a designed scaling rule, named here so the mechanism doesn't need to be redesigned ad hoc when a third class does arrive.

5.7 Cross-Document Fusion Batch Mode (v0.5 new — mechanics defined, unexercised)
§5.3 named cross-document fusion as a mechanism but didn't specify how to run it as anything other than an informal, one-at-a-time observation. §6.4's two-class comparison exercised part of this but only as a single comparison instance, not a repeatable procedure. This closes the v0.4 §8.2 open item "Cross-document fusion batch mode" by specifying the procedure, though — consistent with the rest of this section — it remains unexercised pending three or more logged classes with overlapping unexercised modalities.

The procedure:

Select a modality that is untried on at least two already-logged document classes (a genuine gap in the cross-document sense, not just a per-document gap).

Apply the modality to all N documents of those classes in a single batch pass, not interleaved with any other trajectory work, so the comparison is apples-to-apples (same modality, same reviewer judgment standard, applied in the same session).

Log each application individually in the Binding Log (§4.5) as usual, but tag the batch with a shared batch_id so the N entries can be retrieved and compared as a set.

Produce a batch summary: findings count per document, finding-type consistency across documents (same fracture class recurring vs. different fracture classes per document), and a confidence-band recommendation for the modality based on the batch as a whole rather than document-by-document accretion.

Why this differs from ordinary sequential binding. The existing confidence bands (§4.2) accrete one document at a time, in whatever order documents happen to arrive — LOW at 1–2 bindings, MEDIUM at 3–6. A batch pass tests N documents of a known, deliberately selected set in one motion, which answers a sharper question than sequential accretion does: not "has this modality happened to bind three times across whatever documents came in," but "does this modality bind consistently across a defined set of same-class documents when tested all at once." The batch summary's finding-type-consistency check is the operational difference — sequential accretion doesn't currently compare finding types across bindings for consistency; the batch mode does, by design.

Status. Designed, not run. The framework currently has two logged classes with no modality both untried on both — every modality tried on one class has either also been tried on the other (statutory-text reading, inter-instrument linkage) or is genre-excluded on one of the two (enforcement-mechanism design, adversarial-craft, both excluded on the ISA class). A batch pass needs a modality that is untried on two-or-more classes simultaneously and not excluded on any of them; the framework does not yet have that condition. Named as a v0.6 trigger condition rather than run artificially.

5.8 Domain Friction as a General Fusion Configuration (v0.5 new)
§4.9's genre-boundary handling (amended above) is one application of a more general principle borrowed from ASRF's Domain Friction Matrix: when a single-vector judgment call (pick one classification, proceed) would let an anomalous case slip through by resolving ambiguity toward the cheaper or more convenient answer, the framework runs both branches and reports both rather than picking one.

This principle has one other live application point beyond genre: the ASRF handoff itself (§4.10). When ASRF's own domain classification is genuinely ambiguous between two of the eight domains for a given repertoire gap — for instance, a gap that could plausibly be D3 Epistemic (a genuine blind spot in the Grill) or D7 Systemic (a one-document statistical artifact) — the same dual-response rule applies: classify under both candidate domains, carry both severity ratings forward, and let the higher of the two severities govern whether a separated verifier is required (§4.10's verifier_required rule), rather than letting a single judgment call about domain silently pick the lower-severity, lower-scrutiny path. This is a direct import of ASRF's own stated purpose for the Domain Friction Matrix — "to prevent operator discretion from downgrading a threat" (ASRF §1) — applied to PKPF's own domain-classification step rather than left as a rule that only lives in the companion document.

Neither application (genre-boundary or ASRF-domain-tie) has fired on a real document yet. Both are named here as standing rules so that when one does fire, the framework applies a designed response rather than an improvised one.


Section 6 — Worked Examples

v0.5 note before the worked examples. No third live run was added in v0.5. The two worked examples below are carried forward unchanged from v0.4 — they remain the framework's entire empirical evidence base. Every new mechanism introduced in v0.5 (§4.10 ASRF coupling, §4.11 candidate modalities, §4.9's genre-boundary handling, §5.7 batch mode) is applied retroactively to these two runs only where explicitly marked as such (see §4.10's retroactive classification table); nowhere below has new content been inserted into the original run records themselves. This keeps the distinction the framework itself insists on (§8.1: "neither trajectory produces verification... findings still require the Bite") intact: a retroactive classification of an old finding is not a new finding, and this document does not present it as one.

Two worked examples now exist, both from live runs against real documents. Both are recorded in full.

6.1 Overview
#	Document	Class	Genre	Run date	Status
1	EU AI Act Articles 51–56 (Structural Fracture and Immunization Architecture v3.1)	EU regulation red-team	Diagnostic	prior session	recorded
2	ISA Regional Environmental Management Plan technical guidance (ISBA/29/C/11)	ISA environmental regulatory guidance	Guidance	this session	recorded
Worked Example 1 is the reconstruction-from-live-run that v0.3 produced. Worked Example 2 is the new live run added in v0.4. Both are carried in full.

6.2 Worked Example 1 — EU AI Act Articles 51–56
This is the first live PKPF run against a real document. The target is Structural Fracture and Immunization Architecture — EU AI Act Articles 51–56, v3.1 Publication Edition (Salmon, August 27, 2026).

6.2.1 Mode selection
Applying §2.1 to the EU AI Act paper:

Criterion	Result	Basis
S1 (3+ prior Dead Batch entries)	NO	First formal PKPF run on this class
S2 (plausible map onto known fracture classes)	YES	Statutory-text reading, enactment-timing, severity calibration, inter-instrument linkage all plausibly bind
S3 (prior high-yield complement)	NO	No prior PKPF complement pass on this class
S4 (novel class)	NO	Novel to the framework but the sub-modalities are established; not a genuine anomaly case
Assignment: The first-match-wins rule produces no clean match. Per §2.5, the framework defaults to TRAJECTORY=BOTH.

text
MODE: TRAJECTORY=BOTH | basis: S2 true, S1/S3/S4 false, default rule fired | override available
6.2.2 Trajectory REPERTOIRE pass
Receptor table (from the actual document's applied modalities):

Receptor	Bound to (document class)	Binding count	Confidence	Basis
Statutory-text reading	EU regulation red-team	1 (this doc)	LOW	First binding; promoted after §6.2.3 test below
Enactment-timing analysis	EU regulation red-team	1 (this doc)	LOW	First binding; promoted after §6.2.3 test below
Severity calibration	Cross-class	1 (this doc) + prior Do No Harm, Constitution	HIGH	7+ bindings across the stack, at least one structurally significant
Inter-instrument linkage	EU regulation red-team	1 (this doc)	LOW	First binding
Peer-to-peer distribution analysis	EU regulation red-team	1 (this doc)	LOW	1 binding, partial
Political-economy analysis	EU regulation red-team	1 (this doc)	LOW	1 binding, partial
Anomaly test:

Result	Basis
MATCH	Four receptors bind at MEDIUM or higher (statutory-text at promoted MEDIUM, enactment-timing at promoted MEDIUM, severity calibration at HIGH, inter-instrument linkage at MEDIUM)
Bound receptors applied: the four promoted receptors.

Repertoire-gap findings. Anomaly detection fired on structural features the current repertoire doesn't bind to. Four surfaced:

Gap 1 — Judicial-interpretation analysis (HIGH value). The paper's own Recital 9 caveat names an interpretive question and declines to develop it. That's a signal-caveat entry (§4.8). No modality in the current repertoire binds to it.

Gap 2 — Enforcement-mechanism design (HIGH value). The paper treats enforcement as a set of documented limitations. It doesn't have a modality that treats enforcement as its own design problem — asking "will this actually compel compliance?" The resolutions are drafted without that lens applied to them.

Gap 3 — Adversarial-craft analysis (MEDIUM value). The paper asks whether the regulation has structural weaknesses. It does not ask whether the regulation may have been constructed with specific weaknesses intentionally — i.e., whether a specific weakness serves a specific actor's interest.

Gap 4 — Compliance-shield analysis (MEDIUM value, partially bound). Finding 2 names the compliance-shield question but doesn't develop it. Partial binding.

Repertoire expansion — judicial-interpretation analysis (successful):

Anomaly named: "How a court would read the operative text of Articles 52(4)/90(2) or the proposed Resolution 2(2), given the interpretive canons and evidentiary doctrines that govern EU regulatory litigation."

Adjacent discipline scan: statutory-text reading. Its What it sees is "exact article text, cross-references"; its blind spot is "architectural intent." Judicial-interpretation analysis closes exactly that blind spot.

New receptor proposed: Judicial-interpretation analysis.

Test: the paper's Resolution 2(1) interpretive/operative split would have been produced by this receptor. Partial validation → LOW confidence, receptor added.

Repertoire expansion — enforcement-mechanism design (failed):

No adjacent receptor exists in the current Grill. The gap stays open. New candidate for v0.4: propose a receptor with a defined threat model.

Binding log:

Document class	Receptor	Findings count	Finding type	Notes
EU regulation red-team	Statutory-text reading	Multiple	Cross-reference gaps, definitional gaps	First binding; promoted to MEDIUM after §6.2.3
EU regulation red-team	Enactment-timing analysis	2	Resolution 3 rebase, currency check	First binding; promoted to MEDIUM after §6.2.3
EU regulation red-team	Severity calibration	2	Finding 1/4 asymmetry	HIGH from prior bindings
EU regulation red-team	Inter-instrument linkage	1	Resolution 2 reframing	First binding; promoted to MEDIUM after §6.2.3
EU regulation red-team	Judicial-interpretation analysis	0 (partial)	Would have produced Resolution 2(1)	First binding, LOW confidence
6.2.3 Trajectory COMPLEMENT pass
Coverage table (from the actual document's applied and unapplied modalities):

Modality	What it sees	Applied?	Result
Statutory-text reading	Exact article text	Yes	Multiple findings
Enactment-timing analysis	Currency of citations	Yes	1 finding
Severity calibration	Consistency across findings	Yes	2 findings
Inter-instrument linkage	How instruments reference each other	Yes	1 finding
Peer-to-peer distribution analysis	Non-institutional spread	Partial	1 disclosed limitation
Political-economy analysis	Legislative momentum	Partial	1 disclosed tension
Compliance-shield analysis	Whether code adherence shields from liability	Partial	Named in Finding 2, not developed
Value-chain documentation analysis	Where documentation lives	Partial	Named in Resolution 2, not developed
Judicial-interpretation analysis	How courts construe operative text	No	—
Enforcement-mechanism design	Whether resolutions compel compliance	No	—
Adversarial-craft analysis	Whether weakness was placed intentionally	No	—
Cross-jurisdictional comparison	How other regimes handle same problem	No	—
Economic-incentive analysis	Perverse incentives in proposed resolutions	No	—
Legal-philosophical coherence	Whether NLF is the right frame	No	—
The complement: six wholly unapplied modalities, plus two partially applied ones.

Signal-caveat entries (§4.8):

Two signal-caveat entries logged from the paper's own text:

Modality	What it sees	Applied?	Result
Judicial-interpretation analysis	"Whether courts will read Recital 9 as squarely covering Chapter V harms" (Finding 2)	No	Signal-caveat: named-but-unpursued
Compliance-shield analysis	"Whether adherence to a Chapter V code of practice could be argued as evidence against a finding of defect" (Finding 2)	No	Signal-caveat: named-but-unpursued
Both entries are higher-signal than plain untried modalities because the paper's own authors already did the scoping work.

Ranked complement:

Rank	Modality	Expected coverage	Cost	Fusion potential
1	Judicial-interpretation analysis	HIGH (paper itself flags the question)	Moderate	HIGH (with statutory-text)
2	Enforcement-mechanism design	HIGH (paper's own concern)	Moderate	HIGH (with political-economy)
3	Adversarial-craft analysis	MEDIUM	Moderate	MEDIUM (with political-economy)
4	Economic-incentive analysis	MEDIUM	Low	MEDIUM (with enforcement-design)
5	Cross-jurisdictional comparison	MEDIUM-LOW	Moderate	LOW
6	Legal-philosophical coherence	LOW (thesis already covers)	High	LOW
Top-ranked next modality: judicial-interpretation analysis.

6.2.4 Fusion — what the two trajectories reveal together
COMPLEMENT says: judicial-interpretation, enforcement-mechanism design, adversarial-craft are the highest-ranked untried modalities.

REPERTOIRE says: judicial-interpretation is an adjacent receptor (partial bind); enforcement-mechanism design is a repertoire gap; adversarial-craft is a repertoire gap.

Fusion output: judicial-interpretation is the highest-value next modality. It is untried (COMPLEMENT), it is adjacent to a proven receptor (REPERTOIRE), it addresses a concern the paper itself flags (signal-caveat entry), and it satisfies all three criteria simultaneously. That's the top-ranked next move.

Enforcement-mechanism design is second — untried and high-yield, but with no adjacent receptor, so it would require full repertoire expansion before it can be applied.

Adversarial-craft is third — untried and interesting, but the threat model is unclear and it may be out of scope for a structural-integrity framework.

Fusion-pair ranking:

Pair	Shared fracture class	Cross-trajectory potential
Statutory-text × judicial-interpretation	Operative-text reading	HIGH — proven receptor meeting adjacent gap
Enactment-timing × political-economy	Legislative status	HIGH — both partial, both focus on same object
Severity calibration × adversarial-craft	Severity assignment	MEDIUM — one proven, one gap
Inter-instrument linkage × compliance-shield	Cross-instrument doctrine	MEDIUM — closes the partial binding
6.2.5 Genuine findings about the paper
These are findings produced by the run, not restatements of the paper's own content.

Finding A — The Recital 9 caveat is a signal, not just a disclosure. The paper's Finding 2 includes a scope caveat about judicial interpretation. The paper correctly flags this as an open question and moves on. From the framework's perspective, this is a signal that the judicial-interpretation modality was missing from the paper's own coverage. The paper is honest about the gap; the framework now names it as a coverage gap, not just a scope caveat. This is a signal-caveat entry (§4.8).

Finding B — The resolutions have no enforcement-mechanism test. Four resolutions are proposed. Each describes a rule. None is tested against the question: "will this actually compel compliance?" The paper's own Finding 1 identifies the duty-vs-gate distinction and applies it to the Act, then doesn't apply the same test to its own resolutions. This is a symmetry-audit finding (§5.5).

Finding C — Adversarial-craft is a plausible but unvalidated modality. Whether a regulation was constructed with specific weaknesses to serve specific actors is a question the paper doesn't ask. It's genuinely different from "is this weakness exploitable?" — it's "was the weakness placed?" The framework flags this as a gap, and flags it as a modality whose threat model isn't yet defined. Naming it as a gap is honest; pretending it's a finding would not be.

Finding D — Compliance-shield is a partially bound receptor. The paper names the compliance-shield question but doesn't resolve it. That's the same signal pattern as Finding A — a named open question the paper's coverage didn't route to. The framework flags it as a partial binding, meaning the modality exists but wasn't run to completion on this document.

6.2.6 Harvest Block (from the live run)
text
HARVEST BLOCK:
  trajectory_run: BOTH
  mode_basis:     S2 true, S1/S3/S4 false, default rule fired

  findings_summary: 4 genuine findings (A: Recital 9 caveat as signal-caveat;
                    B: resolutions lack enforcement-mechanism test — symmetry
                    audit finding; C: adversarial-craft plausible but
                    unvalidated; D: compliance-shield partially bound).

  complement_state: 6 wholly untried modalities, 2 partially applied,
                    2 signal-caveat entries. Top-ranked next move:
                    judicial-interpretation analysis.

  repertoire_state: 4 receptors bound at MEDIUM+; 4 repertoire gaps
                    surfaced; 1 new receptor proposed (judicial-interpretation
                    analysis, LOW confidence); 1 expansion failed
                    (enforcement-mechanism design — no adjacent receptor);
                    1 partial binding flagged (compliance-shield).

  fusion_findings:  judicial-interpretation is the highest-value next modality
                    (untried + adjacent + signal-caveat). Enforcement-mechanism
                    design is second but requires repertoire expansion first.

  symmetry_audit:
    diagnostic_modality_run: "duty vs. self-enforcing gate" (paper's Finding 1)
    applied_to_own_solutions: NO
    findings: [Finding B — resolutions are duties, not gates, and were not
               tested against the paper's own diagnostic]

  dead_batch_updates: First entries for class "EU regulation red-team" —
                      4 receptors logged LIVE, 0 DEAD.

  next_move:      Run judicial-interpretation analysis on the paper's
                  Recital 9 caveat and Resolution 2(1) to close the
                  interpretive question the paper itself flags.

  status:         REVIEW-PASS ARTIFACT — findings logged, not verified;
                  produced by a framework whose repertoire and dead-batch
                  log are both in active development; framework itself is
                  UNAUDITED.
6.2.7 What the run produced
Four genuine findings about the paper, three of which the paper's own process didn't produce:

Finding A (Recital 9 as signal-caveat) — produced by §4.8's new mechanism.

Finding B (symmetry audit) — produced by §5.5's new rule.

Finding C (adversarial-craft gap) — produced by repertoire-gap detection.

Finding D (compliance-shield partial binding) — produced by signal-caveat detection, naming a modality that exists but wasn't run to completion.

And it closed three of v0.2's open items: §8.2 item 1 (EU AI Act worked example populated with real pass), §8.2 item 3 (confidence-band thresholds named operationally), and §8.2 item 4 (adversarial-craft scoped as a named target with a defined caveat about threat model).

6.3 Worked Example 2 — ISA Regional Environmental Management Plan Guidance
This is the second live PKPF run against a real document. The target is Recommendations on technical guidance for the development of regional environmental management plans in support of the standardized procedure and template (Legal and Technical Commission, International Seabed Authority, ISBA/29/C/11, 11 March 2026, informal English distribution).

6.3.1 Mode selection
Applying §2.1 to the ISA guidance document:

Criterion	Result	Basis
S1 (3+ prior Dead Batch entries)	NO	First formal PKPF run on this class
S2 (plausible map onto known fracture classes)	YES	Statutory-text reading, inter-instrument linkage, procedural integrity all plausibly bind to this document's structure
S3 (prior high-yield complement)	NO	No prior PKPF pass on this class
S4 (novel class)	NO	Novel document class, but sub-modalities (regulatory text analysis, procedural integrity) are established receptors from the EU AI Act run
Assignment: No clean match. Per §2.5 default rule, TRAJECTORY=BOTH.

text
MODE: TRAJECTORY=BOTH | basis: S2 true, S1/S3/S4 false, default rule fired | override available
Same pattern as the EU AI Act run: first formal pass on a new class with plausible mapping fires the default.

6.3.2 Trajectory REPERTOIRE pass
Receptor table:

Receptor	Bound to (document class)	Binding count	Confidence	Basis
Statutory-text reading	International regulatory guidance	1 (this doc)	LOW	First binding on this class
Inter-instrument linkage	International regulatory guidance	1 (this doc)	LOW	First binding on this class
Procedural integrity	International regulatory guidance	1 (this doc)	LOW	First binding on this class
Severity calibration	Cross-class	carried from prior stack bindings	HIGH	Not directly applicable — this doc is guidance, not diagnosis
Confidence cut note. The three LOW bands are provisional. Per §4.2, first bindings start LOW and rise with repeated successful bindings across multiple documents. Only one ISA document has been processed, so no promotion is warranted yet.

Anomaly test:

Result	Basis
WEAK MATCH	Three receptors bind at LOW confidence (statutory-text, inter-instrument linkage, procedural integrity). Per §4.3, this is a WEAK MATCH at LOW confidence — the bound receptors were run, results flagged as provisional.
Document maps plausibly onto established receptors, so no full ANOMALY trigger fires. Provisional results below.

Repertoire-gap findings. Anomaly detection fires on structural features the current repertoire doesn't bind to. Four gaps surfaced:

Gap 1 — Placeholder-resolution tracking (HIGH value). §7 of the document explicitly states: "References to traditional knowledge of Indigenous Peoples and communities will need to be considered once the Council finalizes the applicable references within the draft exploitation regulations. This is a placeholder." No modality in the current repertoire binds to placeholder patterns. The doc names the gap; the framework can't route to it.

Gap 2 — Cross-document dependency mapping with auto-update reasoning (HIGH value). The document depends heavily on three other ISA instruments: ISBA/29/C/10 (the standardized procedure), ISBA/25/LTC/6/Rev.3 (contractor assessment guidance), and ISBA/17/LTC/7 (Clarion-Clipperton Zone plan). §4 says ISBA/25/LTC/6/Rev.3 "will be relevant"; §26 defers review-trigger conditions to "the standardized procedure." No modality asks: when the upstream document changes, does this one auto-update, or does it require its own revision cycle? Inter-instrument linkage partially binds, but it doesn't ask the auto-update question.

Gap 3 — Boundary-definition analysis (MEDIUM value). §59 and §63 define "coarse filter" (areas of particular environmental interest) and "fine filter" (sites of particular environmental interest). The boundary between them is declared by example (§60–61 for the Clarion-Clipperton Zone) but not by general rule. No modality tests whether terms with declared boundaries have their boundaries specified at the rule level.

Gap 4 — Undefined-judgment-term detection (MEDIUM value). §23 says stakeholder consultation "should be conducted in a meaningful manner." §30, §40, §45 use "if appropriate" repeatedly. §85–86 use "best-practice." No modality in the current repertoire detects when a judgment term appears without an accompanying resolution standard.

Repertoire expansion attempts. Per §4.4, expansion attempts were run against the two HIGH-value gaps.

Expansion attempt — placeholder-resolution tracking (successful):

Anomaly named: "The document contains an explicitly named placeholder (§7 on traditional knowledge), but the resolution mechanism — who owns it, when it must resolve, what triggers resolution — is not stated."

Adjacent discipline scan: procedural integrity is adjacent — its What it sees is "whether the procedure has a defined owner, trigger, or gate for each step." The blind spot is "steps that are named as deferred without a gate."

New receptor proposed: Placeholder-resolution tracking — checks whether each named placeholder has a stated owner, deadline, and resolution trigger.

Test: the §7 placeholder fails all three tests (no owner, no deadline, no trigger). The receptor produces a finding. LOW confidence, receptor added.

Expansion attempt — cross-document dependency mapping (partially successful):

Anomaly named: "The document depends on upstream ISA instruments (ISBA/29/C/10, ISBA/25/LTC/6/Rev.3, ISBA/17/LTC/7), but no auto-update mechanism is declared for when those change."

Adjacent discipline scan: inter-instrument linkage is adjacent — its What it sees is "how instruments reference each other." The blind spot is "whether the reference survives amendment of the referenced instrument."

New receptor proposed: Cross-document dependency mapping — for each cross-reference, checks whether the dependency is versioned, whether amendment of the upstream triggers re-review of the downstream, and who is the named owner.

Test: §26 defers review-trigger conditions to "the standardized procedure," which means the dependency is declared but the resolution is deferred. The receptor produces a partial finding — the dependency is acknowledged, but its auto-update mechanism is not. LOW confidence, receptor added.

Binding log:

Document class	Receptor	Findings count	Finding type	Notes
ISA environmental regulatory guidance	Statutory-text reading	Multiple	Cross-reference gaps, definitional gaps	First binding, LOW confidence
ISA environmental regulatory guidance	Inter-instrument linkage	1	Auto-update gap	First binding, LOW confidence
ISA environmental regulatory guidance	Procedural integrity	Multiple	Placeholder without resolution gate	First binding, LOW confidence
ISA environmental regulatory guidance	Placeholder-resolution tracking	1	§7 placeholder fails owner/deadline/trigger test	NEW receptor, LOW confidence
ISA environmental regulatory guidance	Cross-document dependency mapping	1	Deferred resolution mechanism	NEW receptor, LOW confidence
6.3.3 Trajectory COMPLEMENT pass
Coverage table:

Modality	What it sees	Applied?	Result
Statutory-text reading	Exact text of the ISA recommendations	Yes	Multiple findings
Inter-instrument linkage	How ISA instruments reference each other	Yes	1 finding
Procedural integrity	Whether each step has owner, trigger, gate	Yes	Multiple findings
Placeholder-resolution tracking	Named-but-unresolved placeholders	No (new)	—
Cross-document dependency mapping	Auto-update reasoning for dependencies	No (new)	—
Scientific-claim verification	Whether cited science supports the recommendations	Partial	Many citations, no audit
Data-provenance audit	Whether listed data sources have reliability assessment	No	—
Temporal-consistency analysis	Whether review cycles and triggers are internally consistent	Partial	§26 review trigger deferred
Boundary-definition analysis	Whether declared boundaries have rules, not just examples	No	—
Undefined-judgment-term detection	Whether judgment terms have resolution standards	No	—
Enforcement-mechanism design	Whether obligations are gates or duties	No	Genre-excluded (see §4.9)
Stakeholder-consultation integrity	Whether consultation has a minimum standard	Partial	"Meaningful manner" undefined
Cross-jurisdictional comparison	How other environmental regimes handle same issues	No	ISA is unique structure
Economic-incentive analysis	Perverse incentives in the guidance	No	—
Adversarial-craft analysis	Whether guidance was intentionally weakened	No	Genre-excluded (see §4.9)
The complement: seven wholly unapplied modalities (of which five are live candidates and two are genre-excluded), plus four partially applied.

Signal-caveat entries (§4.8):

Four signal-caveat entries logged from the document's own text:

Modality	What it sees	Applied?	Result
Placeholder-resolution tracking	§7: "This is a placeholder" for traditional knowledge references	No	Signal-caveat: named-but-unresolved, no owner/deadline/trigger
Temporal-consistency analysis	§26: review "or earlier under certain conditions as specified in the standardized procedure"	No	Signal-caveat: named-but-deferred trigger conditions
Data-provenance audit	§86: "In the early stages... data may be limited for defining indicators"	No	Signal-caveat: named limitation without a resolution path
Stakeholder-consultation integrity	§23: "should be conducted in a meaningful manner" without a definition of meaningful	No	Signal-caveat: undefined judgment term in a load-bearing clause
Each of these is a higher-signal complement entry than a plain untried modality because the document's own authors did the scoping work — they named the gap and declined to close it.

Genre exclusions (§4.9):

Modality	Reason for exclusion
Enforcement-mechanism design	Guidance does not compel compliance; the question is genre-inappropriate
Adversarial-craft analysis	Guidance documents are not competitive artifacts; the question is genre-inappropriate
Ranked complement:

Rank	Modality	Expected coverage	Cost	Fusion potential
1	Placeholder-resolution tracking	HIGH (explicit signal-caveat in §7)	Low	HIGH (with procedural integrity)
2	Cross-document dependency mapping	HIGH (heavy dependency on other ISA instruments)	Moderate	HIGH (with inter-instrument linkage)
3	Boundary-definition analysis	MEDIUM-HIGH (coarse/fine filter boundary undeclared)	Low	MEDIUM
4	Undefined-judgment-term detection	MEDIUM	Low	MEDIUM (with stakeholder-consultation integrity)
5	Data-provenance audit	MEDIUM	Moderate	MEDIUM (with scientific-claim verification)
6	Cross-jurisdictional comparison	MEDIUM-LOW (ISA is a unique structure)	Moderate	LOW
Top-ranked next modality: placeholder-resolution tracking.

6.3.4 Fusion — what the two trajectories reveal together
COMPLEMENT says: placeholder-resolution tracking, cross-document dependency mapping, and boundary-definition analysis are the highest-ranked untried modalities.

REPERTOIRE says: placeholder-resolution tracking is a newly-added receptor (LOW confidence) that binds to §7; cross-document dependency mapping is a newly-added receptor (LOW confidence) that binds to §26; boundary-definition analysis is not yet a receptor.

Fusion output: placeholder-resolution tracking is the highest-value next move. It is:

Untried on this class (COMPLEMENT)

Newly added to the repertoire (REPERTOIRE)

Directly addresses a signal-caveat entry the document itself names (§7 placeholder)

Adjacent to procedural integrity, which is already an established modality

Cross-document dependency mapping is second. It is:

Untried on this class

Newly added to the repertoire

Addresses a signal-caveat entry the document names implicitly (§26 deferred trigger conditions)

Adjacent to inter-instrument linkage

Boundary-definition analysis is third. It has no adjacent receptor, so it would require full repertoire expansion before it can be applied.

Fusion-pair ranking:

Pair	Shared fracture class	Cross-trajectory potential
Placeholder-resolution tracking × procedural integrity	Ownership/trigger/gate questions	HIGH — one new, one established, both address procedural gaps
Cross-document dependency mapping × inter-instrument linkage	Cross-instrument references	HIGH — one new, one established, both address linkage questions
Boundary-definition analysis × statutory-text reading	Definitional precision	MEDIUM — one gap, one established
Undefined-judgment-term detection × stakeholder-consultation integrity	Clause-level ambiguity	MEDIUM — one gap, one partial
6.3.5 Genuine findings about the document
These are findings produced by the framework's mechanisms, not restatements of the document's content.

Finding A — The §7 placeholder has no resolution gate. §7 states: "References to traditional knowledge of Indigenous Peoples and communities will need to be considered once the Council finalizes the applicable references within the draft exploitation regulations. This is a placeholder."

The document is honest — the placeholder is named explicitly. But three questions are unanswered:

Owner: Who is responsible for resolving the placeholder? The Council? The Commission? The secretariat?

Deadline: When must it resolve by? Tied to the exploitation regulations' finalization, but no date is named.

Trigger: What event causes the placeholder to be revisited? Is there a gate, or is it just a note that this section is incomplete?

This is the same structural pattern the EU AI Act paper's Finding 1 named: a duty (a description of what should eventually be done) rather than a self-enforcing gate (a mechanism that compels resolution). The document's own procedural-integrity conventions are normally tighter — most sections have clear owners and timelines. The placeholder section is an exception that isn't gated.

Produced by: Placeholder-resolution tracking receptor (newly added).

Finding B — Cross-document dependencies don't declare auto-update. The document depends on three upstream ISA instruments:

ISBA/29/C/10 — the standardized procedure and template. The document explicitly states it complements this.

ISBA/25/LTC/6/Rev.3 — contractor environmental assessment guidance. §4 says it "will be relevant."

ISBA/17/LTC/7 — Clarion-Clipperton Zone plan. Referenced as the worked example throughout §60–61.

§26 defers review-trigger conditions to "the standardized procedure." That means the review mechanism for this document depends on another document that could be amended independently.

What's not declared: whether amendment of an upstream instrument triggers re-review of this one. Whether the dependency is versioned. Who owns the reconciliation when the upstream changes.

Produced by: Cross-document dependency mapping receptor (newly added).

Finding C — Coarse/fine filter boundary is by example, not by rule. §59 defines "coarse filter" as areas of particular environmental interest (region-scale, broad ecosystem features).

§63 defines "fine filter" as sites of particular environmental interest (fine-scale, individual rare or specialized taxa).

§60–61 gives worked examples from the Clarion-Clipperton Zone: core areas at least 200 km × 200 km, with 100 km buffer zones. But these are the C-C Zone's numbers, not the general rule.

The document doesn't state the general boundary between the two filters. A reader of the guidance alone — without the C-C Zone precedent — can't determine which filter applies to a novel situation.

Produced by: Boundary-definition analysis — surfaced as a repertoire gap. Not yet a receptor.

Finding D — "Meaningful manner" is undefined. §22: "Stakeholder consultations should take place to ensure that concerns and interests of stakeholders are considered and acknowledged during the preparation and drafting of the regional environmental management plan."

§23: "Stakeholder consultation should be conducted in a meaningful manner. It should provide appropriate access and reasonable opportunity for those consulted to raise enquiries and to share their views."

The words doing the work are: "meaningful," "appropriate," "reasonable." None is defined. The section says the Commission "should identify stakeholders consulted, issues raised and whether and how such issues have been incorporated," which gives a reporting standard — but the reporting standard is about transparency, not about whether the consultation actually influenced the plan.

This is the same class of problem the Do No Harm analysis named in medical oaths: undefined verbs in load-bearing clauses. The ISA guidance asks for meaningful consultation without specifying what makes it meaningful.

Produced by: Undefined-judgment-term detection — surfaced as a repertoire gap. Not yet a receptor.

Finding E — Data sources listed without provenance audit. Annex V lists an extensive set of data repositories: NOAA, GEBCO, Argo, OBIS, GBIF, AVISO, ICES, PICES, FAO, IOC-UNESCO, GenBank, and others. Each entry describes what type of data the repository holds.

What the annex doesn't do: assess the reliability, coverage, latency, or known limitations of each source. A reader building a data report from these sources has no way to distinguish a well-maintained, high-coverage repository from one that's stale or partial.

This is a real structural gap — the guidance says the "evidence base" comes from these sources, but doesn't give the implementer a way to weigh source quality. The document could have added a tier structure (primary/secondary/supplementary) or a data-quality disclosure standard, and didn't.

Produced by: Data-provenance audit — surfaced as a repertoire gap. Not yet a receptor.

Finding F — Review-trigger conditions are deferred without a pointer. §26: "A review of the regional environmental management plan will be conducted at least every five years after its approval, or earlier under certain conditions as specified in the standardized procedure."

The document defers the review-trigger conditions to ISBA/29/C/10. That may be deliberate layering — the guidance is subordinate to the standardized procedure — but a reader of this guidance alone cannot know when a review is triggered early. The document has a dependency without a summary of what it depends on.

This is a more benign version of Finding A: it's a named deferral rather than a placeholder, and the deferral target is an actual document rather than a process. But the same test applies — owner, deadline, trigger. Owner: ISBA/29/C/10 (named). Deadline: no. Trigger: only the 5-year floor and a pointer to unspecified "certain conditions."

Produced by: Temporal-consistency analysis — partially bound.

6.3.6 Symmetry Audit
The rule fires only when the document (a) diagnoses a structural problem in a target AND (b) proposes a solution. The ISA guidance does neither — it provides recommendations, not diagnoses. No named diagnostic to apply symmetrically.

text
SYMMETRY AUDIT:
  diagnostic_modality_run: N/A
  applied_to_own_solutions: N/A
  findings: [document is guidance, not diagnostic — §5.5 rule does not fire]
Result: audit not applicable on this document class. Recorded as N/A rather than skipped, per the framework's honesty standard.

6.3.7 Harvest Block (from the live run)
text
HARVEST BLOCK:
  trajectory_run: BOTH
  mode_basis:     S2 true, S1/S3/S4 false, default rule fired

  findings_summary: 6 genuine findings (A: §7 placeholder without resolution gate;
                    B: cross-document dependencies don't declare auto-update;
                    C: coarse/fine filter boundary by example not rule;
                    D: "meaningful manner" undefined in stakeholder consultation;
                    E: data sources listed without provenance audit;
                    F: review-trigger conditions deferred without pointer)

  complement_state: 7 wholly untried modalities (5 live, 2 genre-excluded),
                    4 partially applied, 4 signal-caveat entries. Top-ranked
                    next move: placeholder-resolution tracking.

  repertoire_state: 3 existing receptors bound at LOW confidence;
                    2 new receptors added (placeholder-resolution tracking,
                    cross-document dependency mapping), both LOW confidence;
                    3 repertoire gaps remaining (boundary-definition analysis,
                    undefined-judgment-term detection, data-provenance audit);
                    2 genre exclusions (enforcement-mechanism design,
                    adversarial-craft analysis)

  fusion_findings:  placeholder-resolution tracking is highest-value next
                    modality (untried + newly-added receptor + signal-caveat).
                    Cross-document dependency mapping is second.
                    Boundary-definition analysis is third but requires
                    repertoire expansion first.

  symmetry_audit:   N/A — document is guidance, not diagnostic.

  dead_batch_updates: New document class opened — "ISA environmental
                      regulatory guidance." 3 receptors logged LIVE
                      (statutory-text, inter-instrument linkage, procedural
                      integrity). 2 new receptors added (placeholder-resolution
                      tracking, cross-document dependency mapping), both LIVE.
                      0 DEAD entries on first run.

  next_move:      Run placeholder-resolution tracking + procedural integrity
                  fusion on §7 to produce the specific resolution-gate question
                  the document's own authors didn't ask.

  status:         REVIEW-PASS ARTIFACT — findings logged, not verified;
                  produced by a framework whose repertoire and dead-batch
                  log are both in active development; framework itself is
                  UNAUDITED.
6.3.8 What the run produced
Six genuine findings about the document, all of which the document's own drafting process did not produce:

Finding A (§7 placeholder without resolution gate) — produced by §4.8's signal-caveat detection and the newly-added placeholder-resolution tracking receptor.

Finding B (cross-document dependencies don't declare auto-update) — produced by the newly-added cross-document dependency mapping receptor.

Finding C (coarse/fine filter boundary by example not rule) — produced by boundary-definition analysis gap detection.

Finding D ("meaningful manner" undefined) — produced by undefined-judgment-term detection gap detection.

Finding E (data sources without provenance audit) — produced by data-provenance audit gap detection.

Finding F (review-trigger conditions deferred without pointer) — produced by temporal-consistency analysis partial binding.

And it added two new receptors to the repertoire, named three new repertoire gaps, and exercised the WEAK MATCH branch of the anomaly test for the first time.

6.4 Cross-Document Pattern Comparison
With both worked examples recorded, the framework can now produce the automatic cross-document comparison from §5.6.

text
CROSS_DOCUMENT_COMPARISON:
  classes_compared: [EU regulation red-team, ISA environmental regulatory
                     guidance]

  consistent_patterns:
    - Mode assignment: both fired TRAJECTORY=BOTH via the default rule
    - Top modality from fusion: both satisfied all three criteria
      (untried + receptor-adjacent + signal-caveat)
    - Repertoire gaps surfaced: 4 in each run
    - Signal-caveat detection fired on both
    - Dead Batch log opened on first run for each class, 0 DEAD entries
    - No anomaly-path trigger (no genuine ANOMALY result)

  varying_patterns:
    - Anomaly test result: MATCH (EU AI Act) vs WEAK MATCH (ISA guidance)
      — basis: EU AI Act had receptors at MEDIUM+ from prior cross-class
      bindings (severity calibration); ISA had only LOW-confidence bindings
    - Signal-caveat entry count: 2 (EU AI Act) vs 4 (ISA guidance)
      — basis: ISA guidance is denser in deferred specifics; diagnostic
      papers name their open questions in a consolidated scope-caveat,
      while guidance documents name them in multiple sections
    - Symmetry audit: fired (EU AI Act) vs N/A (ISA guidance)
      — basis: EU AI Act is a diagnostic paper that names problems and
      proposes solutions; ISA is guidance that provides recommendations
      without diagnosing a target problem
    - New receptors added: 1 (EU AI Act) vs 2 (ISA guidance)
      — basis: ISA ran two expansion attempts against two HIGH-value gaps;
      EU AI Act ran one successful and one failed expansion
    - Genre exclusions: 0 (EU AI Act) vs 2 (ISA guidance)
      — basis: EU AI Act is diagnostic (enforcement-mechanism design and
      adversarial-craft are in-scope); ISA is guidance (both are
      genre-excluded)
    - Findings produced: 4 (EU AI Act) vs 6 (ISA guidance)
      — basis: ISA run had more signal-caveat entries and two new
      receptors to apply

  formula_progress: two document classes now logged. The pattern across
                    both is that the default mode rule fires on novel
                    classes, the fusion top-modality satisfies all three
                    criteria, and signal-caveat detection fires. The
                    difference is genre — diagnostic documents trigger
                    symmetry audit; guidance documents don't. This is the
                    first structural pattern in the Formula: genre
                    determines which modalities are in scope, not just
                    which are tried.
The Formula — the learned map of which modalities work on which document types — is now partially populated. Two classes are logged. Consistent patterns are visible. The genre-scope distinction is the first real structural insight the Formula has produced: genre determines which modalities are in scope, not just which are tried.



6.5 Worked Example 3 — ASRF v0.4 (Anomaly Stratification & Response Framework)
This is the third live run, and the first time the framework has been pointed at a document from its own stack rather than an external regulatory or guidance document. ASRF v0.4 is treated exactly as the first two documents were treated: as a Patty to review, not as a trusted partner framework exempt from the same scrutiny. Findings below fed directly into an actual new version of that document, ASRF v0.5, produced alongside this run.

6.5.1 Mode selection
S1 (class in Dead Batch with 3+ entries)? NO — "AION protocol specification" is a new class.
S2 (structural features map onto known modalities)? YES — statutory-text reading, inter-instrument linkage, procedural integrity, and severity calibration all plausibly intersect a numbered, cross-referenced, binding-language specification document.
S3 (prior high-yield COMPLEMENT pass on this class)? NO — first encounter.
S4 (novel class, or repertoire disjoint from it)? NO — plausible mapping exists (S2 true).

MODE: TRAJECTORY=BOTH | basis: default rule fired (§2.5) — S2 true, S1/S3/S4 false | override: none declared.

This is the third consecutive first-encounter document to fire the default rule (§2.6 recorded two; this is the third). After three runs, no clean-match assignment (S1+S3, S4-true, or S2-false) has fired yet. That's expected, not concerning, given all three runs have been genuine first encounters with their respective classes — the clean-match paths require either a class with three prior entries already logged (impossible on a first encounter by definition) or a document that shares literally no structural features with anything in the repertoire (increasingly unlikely as the repertoire grows to cover more general document features like cross-referencing and binding language). Whether the default rule would ever stop firing on a genuinely novel FIRST document is still an open question after three runs; it may simply be what a broadening repertoire looks like in its early stages. Named as an observation, not a fix — nothing in §2 needs to change on this evidence.

Genre classification (§4.9's amended four-check sequence, applied live for the first time):

Check 1 (title/self-description): "Status: ACTIVE — FULL SPECIFICATION," "Governance: Protocol v3.3." Self-declares as Specification/Protocol.

Check 2 (modal-verb profile): heavily compulsory — "All terms are binding. No alternate interpretations are permitted," "No step may be skipped," "the operator must assign." Reads closer to Regulation than to Guidance.

Check 3 (penalty/consequence clause): present and genuine — Step 0's halt condition is an actual self-enforcing gate, not a stated-but-untested duty.

Check 4 (stated relationship to other instruments): co-equal stack position ("Cross-Domain Classifier / Post-Diagnostic Router"), not subordinate to its dependencies.

Result: check 1 is not silent, so per the ordered rule it governs — genre = Specification, corroborated-but-not-overridden by an unusually compulsory modal profile for that genre. This is a clean resolution, not an ambiguous one: no Domain Friction dual-response trigger fires here, because check 1 never left the classification in doubt. Genre-boundary handling (§4.9/§5.8) remains unexercised after three runs — this document didn't turn out to be the test case either, and manufacturing ambiguity where check 1 resolved cleanly would defeat the point of having an ordered checklist at all.

6.5.2 Trajectory REPERTOIRE pass
Anomaly test: MATCH. Severity calibration (cross-class, HIGH confidence — the only receptor whose What it sees is not class-specific) plausibly intersects ASRF's own severity model (§5 of that document) directly. Four additional LOW-confidence receptors, each previously bound on a different class, are run as supplementary: statutory-text reading, inter-instrument linkage, procedural integrity, cross-document dependency mapping.

Finding A — An undeclared dependency. ASRF's Appendix A schema carries the comment domain_friction_triggered: [true | false] # OCTOPUS v1.3 Fix. OCTOPUS v1.3 does not appear in the document's own declared Dependencies line, nor in its §6 Integration section. A reader auditing ASRF's dependency surface from the header alone would miss it entirely. (Statutory-text reading / inter-instrument linkage.)

Finding B — Cross-document dependencies don't declare a re-validation trigger. ASRF's four dependencies (PROPORTION v1.2.2, AA v0.1, PDE v0.6, and the undeclared OCTOPUS v1.3 from Finding A) are pinned by exact version number. Nothing states what happens to ASRF's own severity-axis claims, ECR bands, or precision-weighting claims if PROPORTION or AA update. This is the second binding of cross-document dependency mapping, and it produces the same finding type as its first binding on the ISA class ("§26 defers review-trigger conditions to 'the standardized procedure'... the dependency is declared but the resolution is deferred") — the same fracture, on a structurally unrelated document. (Cross-document dependency mapping, 2nd binding.)

Finding C — The severity table's illustrative examples aren't consistent in kind. §5's S1 and S2 rows illustrate a misclassification scenario (an anomaly of that severity wrongly downgraded — "a D4 Tactical anomaly... ignored as D7 noise"). The S3 and S4 rows illustrate the anomaly type directly, with no misclassification framing. A reader working the table top to bottom is given two different kinds of "example" without being told the frame changed partway through. (Severity calibration, 3rd+ binding, cross-class.)

Finding D — Step 0 is a genuine gate; most of the document's other "must" language is a bare duty. Step 0's halt condition ("If provenance is UNVERIFIED... ASRF execution halts immediately") is a real self-enforcing mechanism — nothing downstream can proceed if it fails. By contrast, "No step may be skipped" (§4's opening line), "All terms are binding. No alternate interpretations are permitted" (§1), and "The operator must assign one of the following" (§4.6) are all declarative duties with no described check that would catch a step actually being skipped, a term actually being reinterpreted, or an ECR actually going unassigned. The document knows how to build a gate — it built one, for its single most safety-critical check — and doesn't apply the same construction to its other binding language. (Procedural integrity, 2nd binding.)

6.5.3 Trajectory COMPLEMENT pass
Candidate-modality promotion attempts (three §4.11 candidates, defined in v0.5 but never tested against a live document until this run):

Promotion attempt — boundary-definition analysis (successful). Anomaly named: the severity axis (§5) draws four boundaries (S1/S2, S2/S3, S3/S4) using qualitative consequence-description plus one worked example per band, with no general rule that would let an operator place a genuinely novel anomaly without analogizing to the nearest given example. Test: applying the modality's operational question — could a reader determine which band a novel case falls into using only the document's own text, without the worked examples? — the answer is no; the bands are precisified by example, not by rule. Produces a finding, the same passage Finding C above examines through a different lens (a fusion point — see §6.5.4). LOW confidence, receptor added to the repertoire for this class.

Promotion attempt — undefined-judgment-term detection (successful). Anomaly named: §4.6's ECR bands use "unambiguous," "heavily," and "inferred from context" with no stated resolution standard, and §1/§3's "conflicting domains" trigger for the Domain Friction Matrix is illustrated by one example (D4 Tactical + D7 Systemic) with no general test. Test: applying the two-part fair-notice/discretion-constraint cut, all four terms fail — an operator has no stated way to determine in advance what counts as "unambiguous," and nothing constrains an operator inclined to round a borderline case up or down. Contrast: the NBP section's own falsification criteria (§8 of that document) — "≥90%," ">10%," "≥30%," ">70%," ">2 cases" — pass both prongs cleanly, which means the document is demonstrably capable of precise, checkable language when it chooses to use it. Produces a finding. LOW confidence, receptor added.

Promotion attempt — enforcement-mechanism design (successful). Same textual evidence as Finding D above, examined as its own question: does the document couple its stated obligations to compliance-forcing predicates, or leave them as descriptions of a desired state? Step 0 answers yes for itself; "no step may be skipped" and "all terms are binding" answer no for the rest of the pipeline. Produces a finding. LOW confidence, receptor added — and, because this is the modality's first application to a document that doesn't cleanly fit the existing regulation/contract-vs-guidance/advisory genre split, its genre-scope column is refined live (§4.11, amended in v0.6): a specification-genre document is in-scope for this modality when its own modal-verb profile leans compulsory, which ASRF's does.

New gap surfaced, not force-fit into an existing modality — theoretical-grounding contestability disclosure (HIGH value; not yet defined as a candidate). ASRF cites Friston's (2010) predictive-coding/free-energy-principle work and Matzinger's (1994) immunological danger model as settled anatomical grounding for Precision Weighting and Response Archetype respectively. Both are influential, and both are actively debated in their home literatures — predictive coding's free-energy-principle family has drawn the named criticism that it is "an equation in search of a phenomenon" (Bowers and Davis), and the danger model's central construct has been criticized in immunology for lacking a precise definition even as the model reshaped the field's questions (Cohn, 2017). This is adjacent to but distinct from data-provenance audit (§4.11): that modality's "What it sees" is scoped to external data repositories, the pattern the ISA document exhibited (Annex V's list of NOAA, GEBCO, and similar sources); it says nothing about a document that cites scientific or theoretical frameworks as authoritative without disclosing contested status. Stretching data-provenance audit to cover both would dilute the FAIR-grounded test it was built around. Named here as its own open gap rather than forced into a modality it doesn't fit (§8.2).

Genre-scope refinement, not a new finding — adversarial-craft analysis does not fire, for a reason its v0.5 genre-scope column didn't anticipate. The modality's three-part test presumes a drafting process capable of producing a comparable-but-different provision from a competing interest (prong c). ASRF is authored by a single architect team with no multi-party negotiation; there is no competing interest whose incentive a weakness could serve. This is a different exclusion basis than "guidance genre, not a competitive artifact" (the v0.5 basis) — it's "no adversarial drafting process regardless of genre." Both bases are now recorded (§4.11, amended in v0.6).

6.5.4 Fusion — what the two trajectories reveal together
Boundary-definition analysis (COMPLEMENT, first binding) and severity calibration (REPERTOIRE, cross-class HIGH, Finding C) independently examine the same passage — §5's severity table — and surface two different problems in it: Finding C says the illustrative examples are framed inconsistently across bands; the boundary-definition finding says the bands themselves are defined only by those examples, with no general rule underneath them. Neither finding implies the other. A table could have consistently-framed examples and still lack a general rule (the v0.5-corrected version, in fact, is exactly this — consistent framing, still example-based). Running both lenses on the same passage is what actually shows that fixing the framing (an easy prose edit) and fixing the definitional gap (a harder, possibly not fully closable, design question) are two separate repairs, not one. Neither trajectory alone would have made that separation visible; COMPLEMENT would have flagged the missing-rule problem without noticing the framing inconsistency, REPERTOIRE would have flagged the framing inconsistency without asking whether a rule existed at all underneath it.

6.5.5 Genuine findings about the document
Finding A (undeclared dependency, OCTOPUS v1.3) — produced by statutory-text reading / inter-instrument linkage.

Finding B (no re-validation trigger for pinned dependencies) — produced by cross-document dependency mapping, second binding, same finding type as its first.

Finding C (severity-table example-framing asymmetry) — produced by severity calibration.

Finding D (Step 0 is a gate; most other "must" language is a bare duty) — produced by procedural integrity, second binding, and confirmed independently by enforcement-mechanism design's first binding.

Finding E ("conflicting domains" and the ECR bands are undefined judgment terms, contrasted against the NBP section's own precise falsification language) — produced by undefined-judgment-term detection's first binding.

Finding F (severity bands are precisified by example, not rule) — produced by boundary-definition analysis's first binding, fused with Finding C (§6.5.4).

Gap — theoretical-grounding contestability disclosure — named, not yet a defined modality (§8.2).

6.5.6 Symmetry Audit
Does ASRF diagnose a structural problem and propose a solution to itself, the condition that fires this rule (§5.5)? Yes: ASRF v0.4's own header states it supersedes and retires v0.3 "in full," and its closing Protocol Integrity Record states "all v0.3 fractures identified by Crucible (OCTOPUS/TGA) are explicitly patched." The named diagnostic (the OCTOPUS/TGA red-team process) was applied to v0.3 and produced v0.4's fixes.

Was that same red-team rigor then applied to v0.4's own new mechanisms — the Domain Friction Matrix, the Precision Weighting Filter, the Step 0 halt? ASRF's own §8 already answers this without needing the audit to discover it: "Self-Application Status: PENDING. ASRF v0.4 must be run against a historical dataset of 50 known anomalies... before NBP claims transition from [S] to [R] or [D]." The document has already disclosed that it has not yet applied its own standard of rigor to itself.

This is a different kind of Symmetry Audit result than either prior run produced. Worked Example 1's Finding B found a symmetry failure the EU AI Act paper had not disclosed about itself (four resolutions proposed, none tested against the paper's own enforcement-mechanism question). This audit instead confirms a symmetry gap ASRF had already named about itself. Both are legitimate outcomes of the same rule — the rule checks whether the document's own diagnostic was applied to its own solutions, and the answer here is honestly "not yet, and the document already says so" rather than "not yet, and here is a gap it missed." Recording the distinction matters: treating a self-disclosed limitation as if this audit discovered it would overstate what the audit did.

6.5.7 ASRF Handoff (first live, prospective exercise of §4.10)
Finding E (the "conflicting domains" gap) is handed off to ASRF for classification — the first time this handoff has been exercised on a real, current finding rather than applied retroactively to the historical record (§4.10's v0.5 retroactive table). Trigger: HIGH-value repertoire gap (it undermines the Domain Friction Matrix's stated anti-downgrading guarantee, the mechanism NBP-ASRF-01 exists to validate).

Domain classification: DOMAIN-TIE (§5.8's dual-response rule fires). Under D1 Jurisprudential — ASRF's own §1 declares "All terms are binding. No alternate interpretations are permitted," which makes an undefined term in this document function like an undefined term in a statute for the operators bound by it; the gap reads as a jurisprudential-grade inconsistency. Under D3 Epistemic — the gap is also a hole in the framework's own theoretical completeness, correctable through ordinary revision rather than through strict-scrutiny loophole-closing. Both readings are defensible; per §5.8, both are carried forward rather than one being picked.

Strain type: undetermined pending resolution. If left unfixed, an operator's ad hoc judgment call doesn't compound into anything — it simply recurs, unresolved, each time the Matrix fires on an ambiguous pair. If fixed (as it now has been, in ASRF v0.5), the fix is Plastic Deformation — the definition becomes a permanent part of the baseline, not a one-off patch.

Severity: D1 reading → S2 Critical (directly threatens the Domain Friction Matrix's core anti-downgrading guarantee — the exact failure mode NBP-ASRF-01's falsification test is built to catch). D3 reading → S3 Marginal (an ordinary, correctable definitional gap in the framework's own paradigm). Per §5.8, the higher severity governs: verifier_required: TRUE, even though the D3-only reading alone would have said no verifier was needed.

Disposition: flagged for ASRF's own next-version fix rather than promoted into PKPF's repertoire — this handoff classifies a finding about ASRF, it does not add a PKPF receptor. ASRF v0.5, produced alongside this run, closes the gap directly (that document's §1, Conflicting Domains, defined).

Explicit caveat. This exercise is maximally self-referential: ASRF is applying its own domain/severity logic to a gap discovered in its own specification. That is not independent validation of ASRF's classification accuracy — a framework agreeing with an assessment of itself is not evidence the assessment or the framework is correct, only that the two are internally consistent with each other. What this exercise demonstrates is narrower and still worth having: the handoff mechanism produces a coherent, actionable result, including in the degenerate self-referential case, rather than stalling or producing something incoherent. A meaningful test of the handoff's classification accuracy still requires ASRF classifying a finding about a document other than itself. Carried to §8.2, unchanged in substance from the caveat named when this mechanism was first designed.

6.5.8 Harvest Block (from the live run)
text
HARVEST BLOCK:
  trajectory_run: BOTH
  mode_basis: "S2 true, S1/S3/S4 false — default rule (§2.5), third
              consecutive first-encounter to fire it. Genre = Specification
              (check 1 self-declared, not overridden by compulsory modal
              profile). No genre ambiguity; dual-response not triggered."

  findings_summary: "6 findings (A-F) plus 1 named gap; 3 candidate
                     modalities promoted to bound receptors; 1 fusion
                     point; 1 Symmetry Audit (confirmatory, not
                     discovery); 1 live ASRF handoff (domain-tie case)"

  complement_state: "3 promotion attempts, all successful (boundary-
                     definition analysis, undefined-judgment-term
                     detection, enforcement-mechanism design); 1 new
                     gap named and left undefined (theoretical-grounding
                     contestability); adversarial-craft correctly
                     excluded, basis refined"

  signal_caveat_log: "No PROVISIONAL entries this run. ASRF's register
                      (formal falsification criteria in §8 of that
                      document) does not exhibit the named-question-
                      plus-explicit-decline pattern §4.8 detects — see
                      §6.6, this is a genuine varying pattern across
                      the three-class comparison, not a missed
                      detection"

  repertoire_state: "7 receptor bindings this run (4 established
                     receptors transferring to a new class, 3 newly-
                     promoted); 0 DEAD entries; severity calibration
                     now confirmed on a third class"

  genre_exclusions: "Adversarial-craft analysis — excluded; basis:
                     no multi-party adversarial drafting process
                     (new basis, distinct from the v0.5 guidance-genre
                     basis). Data-provenance audit — not excluded,
                     simply doesn't fit; see the named gap above."

  fusion_findings: "Boundary-definition analysis + severity calibration
                    on §5's severity table: framing inconsistency and
                    missing general rule are separate repairs, not one
                    (§6.5.4)"

  symmetry_audit: "FIRED. Confirmatory result — ASRF's own §8 already
                   discloses the symmetry gap (Self-Application Status:
                   PENDING) this audit checked for. Distinguished from
                   Worked Example 1's discovery-type result."

  asrf_classification:
    handoff_triggered: true
    trigger_basis: "HIGH-value repertoire gap — undefined 'conflicting
                    domains' term undermines Domain Friction Matrix's
                    core guarantee"
    domain: "DOMAIN-TIE — D1_JURISPRUDENTIAL / D3_EPISTEMIC"
    strain_type: "UNDETERMINED_PENDING_RESOLUTION (now PLASTIC_DEFORMATION
                  post-fix, per ASRF v0.5)"
    severity: "S2 (D1 reading) / S3 (D3 reading) — higher governs per §5.8"
    verifier_required: true
    disposition: "flagged for ASRF's own fix, not a PKPF repertoire
                  entry; closed directly in ASRF v0.5 §1"

  dead_batch_updates: "6 LIVE entries, class 'AION protocol
                       specification', 0 DEAD (§3.4)"

  batch_mode_summary: "N/A — no qualifying modality/class pair exists
                       yet across three logged classes"

  cross_document_comparison: "3-class matrix, first exercise of the
                              v0.5 N-class scaling rule — see §6.6"

  next_move: "Feed Findings A-F and the ASRF-handoff classification
             into an actual ASRF v0.5 (done, alongside this run).
             Then: find a document to exercise genre-boundary
             dual-response and the batch mode, both still designed
             and unexercised after three runs."

  status: REVIEW-PASS ARTIFACT — findings logged, not verified;
          produced by a framework whose repertoire and dead-batch
          log are both in active development; framework itself is
          UNAUDITED. This run is additionally self-referential in
          one respect (§6.5.7's caveat) and that limit is not
          resolved by the run itself.
6.5.9 What the run produced
Seven receptor bindings on a new class, three of them the first-ever live tests of modalities that had existed only as definitions since v0.5. Six genuine, text-grounded findings, fed directly into a real new version of the reviewed document rather than left as a standalone report — ASRF v0.5 exists because of this run, the same way this run exists because of ASRF v0.5's own §4.10 coupling. One new gap named and deliberately left undefined rather than force-fit into the nearest existing modality. One Symmetry Audit result of a kind the framework hadn't produced before — confirmatory rather than discovery-type — and the distinction is now on record for future runs to check against. One live, prospective, and honestly-caveated exercise of the ASRF handoff, including a domain-tie case that the dual-response rule was built for and that this run gave it its first real chance to handle.

Two mechanisms are still waiting for their test case after three runs: genre-boundary dual-response and the cross-document fusion batch mode. Neither was manufactured into firing. That restraint is itself part of what "grounded" means for this framework — a designed mechanism stays honestly unexercised until a document actually calls for it, rather than being exercised once for the sake of closing the open item.

6.6 Cross-Document Pattern Comparison — 3-Class Update
Three classes are now logged: EU regulation red-team, ISA environmental regulatory guidance, and AION protocol specification. This is the first exercise of the N-class matrix scaling rule (§5.6's v0.5 amendment) — the pairwise table at §6.4 above is retained unchanged as the historical 2-class record; this section is the matrix format that applies from three classes onward.

Consistent patterns (3 of 3 classes):

Mode selection's default rule fires on every first-encounter class. All three runs produced S2-true/S1-S3-S4-false and TRAJECTORY=BOTH. Promoted to provisionally general per the v0.5 confidence-band-reuse convention (§5.6): a pattern holding across 3+ classes moves from "observed" to "provisionally general." Caveat carried forward from §6.5.1: this may simply describe what a first encounter with any new class looks like, rather than a property of these three classes specifically — "provisionally general" is not "explained."

Severity calibration binds and produces at least one finding on every class. 3 of 3, HIGH confidence, cross-class by definition (§4.2). This is the strongest and least surprising consistent pattern — it's the one receptor explicitly designed to be class-independent, and three classes now confirm that design holds in practice, not just in intent.

Zero DEAD entries across all three runs (§3.4). Every modality tested against every class so far has produced at least one finding. Also promoted to "provisionally general" by the letter of the 3-class rule, but flagged with the same caution given at the time (§6.5, Dead Batch note): this could mean the framework's modalities are well-chosen, or it could mean the framework hasn't yet tried a modality/class pairing genuinely unsuited to each other. Three data points can't distinguish those explanations. Worth tracking as a fourth run approaches; not worth concluding anything from yet.

Observed, not yet general (2 of the relevant opportunities — denominators vary, noted per row):

Cross-document dependency mapping produces the same finding type — a pinned, versioned dependency with no re-validation or auto-update trigger — in 2 of 2 opportunities where the receptor existed to be tested (ISA, ASRF; it postdates the EU AI Act run, so that class isn't a valid denominator entry for this receptor).

Procedural integrity produces the same finding type — binding language ("must," "shall," "no X may be skipped") that isn't paired with an actual enforcement gate, alongside at least one passage that is — in 2 of 2 opportunities tested (ISA, ASRF).

Boundary-definition analysis and undefined-judgment-term detection each surface a finding in 2 of 3 classes (both first appeared as named gaps on the ISA run, then as bound receptors on the ASRF run). Important caveat, not present in the raw fraction: their absence from the EU AI Act run reflects that these modalities didn't exist as concepts yet when that run happened, not that the EU AI Act paper was tested and found clean. The fraction "2 of 3" would overstate confidence if read as "these modalities were tried on all three and missed one" — they were only ever tried on two.

Varying patterns:

Signal-caveat detection (§4.8) fires on 2 of 3 classes and does not fire on the third. EU AI Act (2 confirmed entries) and ISA (4 confirmed entries) both exhibit the named-question-plus-explicit-decline pattern the mechanism detects. ASRF (0 entries) does not — its self-audit register (the NBP section) makes claims and attaches falsification criteria to them rather than naming a question and declining to pursue it. Clustered by register, not by genre: EU AI Act and ISA are both narrative-prose regulatory documents; ASRF is a formal specification whose own self-critique mechanism is structurally different (quantified, falsifiable claims rather than narrative hedges). This is the first evidence that signal-caveat detection is not a universal document feature — it depends on a document's register, and a document can be just as honest about its own limitations (arguably more precisely honest, given NBP's quantified falsification criteria) without producing the specific textual pattern this mechanism looks for. Named as a genuine boundary of the mechanism, not a failure of it: §4.8 was never designed to catch every form of self-disclosed limitation, only one specific form.

Genre-scope exclusions vary by document genre, exactly as designed. Enforcement-mechanism design was excluded on the ISA guidance document and in-scope on the ASRF specification; adversarial-craft was excluded on both, for two different reasons (guidance-genre non-competitiveness on ISA; no adversarial multi-party drafting process on ASRF, a basis the genre-scope table didn't have language for before this run). This variation is the genre filter (§4.9) working as intended — it would be a red flag if the SAME set of exclusions applied regardless of genre, since that would suggest the filter wasn't actually reading the document's genre at all.

What this 3-class pass adds that the 2-class pass (§6.4) couldn't show: every pattern promoted to "provisionally general" above needed a third class to distinguish "this happened twice" from "this is what happens." The signal-caveat varying-pattern finding specifically required a third class of a different register — neither of the first two classes could have shown that the mechanism has a register-dependent boundary, because both happened to share the same register.

Section 7 — Harvest Block (shared, single schema)
Regardless of which trajectory runs — COMPLEMENT, REPERTOIRE, or BOTH — the output is a single Harvest Block.

text
HARVEST BLOCK:
  trajectory_run: [COMPLEMENT | REPERTOIRE | BOTH]
  mode_basis:     [the selection criteria that fired, one line; include MIXED-GENRE
                   flag here if §4.9's genre-boundary dual-response fired]

  findings_summary: [one line — count and classification of findings this pass]

  complement_state: [if COMPLEMENT ran — count of untried modalities,
                     count of signal-caveat entries (CONFIRMED only, per §4.8's
                     two-pass rule — REJECTED candidates are not counted here
                     but remain logged), top-ranked next-move candidate]

  signal_caveat_log: [PROVISIONAL entries from Pass 1, and their Pass 2
                      disposition (CONFIRMED or REJECTED with one-line basis) —
                      new in v0.5, per §4.8]

  repertoire_state: [if REPERTOIRE ran — count of bound receptors,
                     count of anomalies, list of new receptors proposed,
                     list of expansion failures]

  genre_exclusions: [if the document genre excludes any complement
                     modalities — list of excluded modalities and one-line
                     basis each. If MIXED-GENRE (§4.9), list exclusions under
                     EACH candidate genre separately, tagged by genre]

  fusion_findings:  [if BOTH ran — the intersection findings, one line each]

  symmetry_audit:   [if the document diagnoses a named structural problem
                     in a target AND proposes solutions — the diagnostic
                     modality run, whether it was applied to the document's
                     own solutions, and any findings. If the rule doesn't
                     apply, this block reads N/A with the basis]

  asrf_classification: [new in v0.5, per §4.10 — populated only if the
                        ANOMALY result fired or a HIGH-value repertoire gap
                        was surfaced. Fields: handoff_triggered, trigger_basis,
                        domain, strain_type, severity, verifier_required,
                        disposition. If domain classification is itself
                        ambiguous between two domains, populate both under
                        §5.8's dual-response rule and note DOMAIN-TIE]

  dead_batch_updates: [new DEAD or LIVE log entries from this pass]

  batch_mode_summary: [new in v0.5, per §5.7 — populated only if a
                       cross-document fusion batch pass was run this session.
                       Fields: batch_id, modality, document_classes covered,
                       per-document findings count, finding-type consistency,
                       confidence-band recommendation]

  cross_document_comparison: [if this is not the first class processed —
                              the automatic comparison from §5.6, scaled
                              per v0.5's amendment: pairwise table at 2
                              classes, N-class matrix with observed/
                              provisionally-general labeling at 3+]

  next_move:      [the single recommended next action]

  status:         REVIEW-PASS ARTIFACT — findings logged, not verified;
                  produced by a framework whose repertoire and dead-batch
                  log are both in active development; framework itself is
                  UNAUDITED
The Harvest Block is solo-readable by construction. A reviewer with no other PKPF context can read the block and understand what was found, what mode produced it, and what the framework recommends next.

v0.3 addition: the symmetry audit block. When the framework fires the symmetry rule (§5.5), the audit result is written into the Harvest Block under its own heading rather than folded into the findings summary. The audit is a distinct operation with its own status; keeping it separate makes the finding visible as an audit result, not just another finding.

v0.4 addition: the genre_exclusions block (§4.9) and the cross_document_comparison block (§5.6). Both are new entries in the Harvest Block schema. Genre exclusions make the difference between "out of scope" and "untried" visible; the cross-document comparison is the Formula's first concrete learning output.

v0.5 addition: the signal_caveat_log block (§4.8's two-pass rule — makes REJECTED candidates visible alongside CONFIRMED ones, so a reviewer can audit the detection mechanism itself, not just its output), the asrf_classification block (§4.10 — domain, strain, severity, and verifier requirement for any handed-off anomaly), and the batch_mode_summary block (§5.7 — populated only when a batch pass runs). All three are optional fields that stay empty on documents where the corresponding mechanism doesn't fire; none of them changes the schema's existing fields or their meaning. The Harvest Block remains solo-readable: a reviewer who has never seen v0.5's new mechanisms can still read a block where those fields are blank and lose nothing from the original v0.4 schema.


Section 8 — Limitations and Open Items
8.1 Limitations
Carried from v0.3/v0.4/v0.5, unchanged in substance:

Expected coverage is heuristic. In Trajectory COMPLEMENT, "expected coverage" is estimated from prior documents, not measured. It narrows the search; it doesn't guarantee hits.

The complement is bounded by the modality list. If a class of fracture isn't covered by any modality in the repertoire, it doesn't show up in the complement. v0.6 note: the ASRF run both confirmed and demonstrated this limitation in the same motion — it surfaced a genuinely new gap (theoretical-grounding contestability disclosure) that no modality, including v0.5's newly-defined ones, was built to see. Widening the modality list widens what's visible; it doesn't remove the boundary.

Fusion is combinatorially expensive. With N modalities, there are N(N−1)/2 fusion pairs. In practice most pairs are inert.

The dead-batch log is a lagging indicator. It records what's been tried. v0.6 note: after three runs, the log records zero DEAD entries anywhere. That is itself a limitation of what the log can currently tell us — a log with no negative results yet can't yet distinguish "well-chosen modalities" from "not enough variety in what's been tested." See the new limitation below.

The Formula emerges slowly. Three documents is more than two, and still not volume by the framework's own standard from v0.3.

Trajectory REPERTOIRE's anomaly test is judgment-based. Confidence bands are declared three-band assessments, not measurements.

Repertoire expansion is slow and vulnerable to false positives. v0.6 note: three modalities were promoted to LOW confidence in a single run this version (boundary-definition analysis, undefined-judgment-term detection, enforcement-mechanism design). All three had been fully defined in v0.5 before being tested, which is a meaningfully different risk profile than a modality invented on the spot during an anomaly-expansion attempt (§4.4) — a pre-defined candidate with a stated "What it sees" is less likely to be a false positive than an ad hoc one, but "less likely" is not "verified," and all three are still single-class, single-binding LOW-confidence entries.

Neither trajectory produces verification. Both produce search-strategy artifacts requiring the Bite before findings are treated as confirmed.

The framework is unaudited. Same status as every prior version.

The mode selection rule is a first-match heuristic. v0.6 note: after three runs, the default rule has now fired three times in a row, and no clean-match path (S1+S3, S4-true, or S2-false) has ever fired. §6.5.1 names a plausible, unconcerning explanation (the clean-match paths structurally require conditions a first-encounter class can't satisfy), but three data points can't distinguish "the criteria are working exactly as designed on an unusually homogeneous evidence base" from "the criteria have a blind spot that only a fourth, differently-encountered document would reveal." Carried to §8.2.

Signal-caveat detection has a false-positive risk, and — new information this version — a false-negative-shaped boundary. The two-pass validation (§4.8, v0.5) addresses over-firing. The ASRF run (§6.5, §6.6) surfaced a different-shaped limit: the mechanism doesn't fire at all on a document whose self-disclosed-limitation register is formal and falsifiable rather than narrative and hedging, even though ASRF's own NBP section is arguably a MORE rigorous form of self-disclosed limitation than either of the first two documents' signal-caveats. A mechanism that only recognizes one textual register for "the document names its own gap" will systematically under-count documents that disclose gaps in a different register. Not a defect exactly — §4.8 was scoped to a specific pattern, not to "every way a document can be honest about itself" — but worth naming precisely rather than filing under the existing false-positive limitation, since it's a different failure direction.

Symmetry audit requires a named diagnostic. v0.6 note: the ASRF run showed the audit can also fire and produce a confirmatory result (the target document already disclosed the symmetry gap) rather than a discovery result (§6.5.6). The rule's output is not always "here is something you didn't know" — sometimes it's "here is a check that agrees with what you already said." Both are legitimate audit outcomes; a reader should not assume every fired Symmetry Audit found something new.

The genre-scope test is a declared heuristic, grounded but not automatic (v0.5 note, still true). v0.6 note: the ordered four-check sequence resolved cleanly on its first live application (§6.5.1) precisely because check 1 wasn't silent. A document with a silent or self-contradictory check 1 remains untested.

Cross-document pattern comparison requires volume, and its "provisionally general" label is generous at exactly 3. v0.6 note: several patterns promoted to "provisionally general" in §6.6 crossed that threshold on their very first eligible third data point. A pattern that's true at n=3 and stops being true at n=4 would currently read as "provisionally general" for one run's length of time. The label is a convenience for tracking, not a statistical claim, and should be read that way.

New in v0.6:

The framework's own self-audit missed a real gap in its own prior version. Section 12 (Grounding & Citation Index) was drafted during the v0.5 build but never actually assembled into the distributed v0.5 file — an editing omission, not a content error — meaning v0.5's own Migration Table and closing Protocol Integrity Record ("Silent Omissions: ZERO") were both wrong on this point from the moment they were written. Corrected in this version (§12, with a disclosure note in place of a silent patch). Worth stating plainly: this framework exists to catch exactly this kind of gap in other documents, and it did not catch this one in itself until a later pass happened to notice. That is not evidence the framework doesn't work — every fired Symmetry-Audit-adjacent check in this document's own history has required a subsequent, separate look to fire — but it is a concrete instance of the "framework is unaudited" limitation above stopping being abstract.

Three consecutive runs with zero DEAD entries can't yet distinguish good modality selection from insufficient variety in what's been tested. Named above under the Dead Batch limitation; restated here because it's a limitation about the framework's own evidence base, not about any one mechanism. A DEAD entry would come from testing a modality genuinely unsuited to a document class — nothing in the framework's own procedure forces that kind of test; modalities are proposed because they seem adjacent (§4.4) or because the document's structure suggests them (§3.2), which biases toward plausible-fit tests over genuinely speculative ones. This isn't a flaw to fix so much as a property to watch: the Dead Batch log's evidentiary value depends on it eventually recording real negatives, and it hasn't yet.

Self-referential handoffs are not independent validation, and the framework now has one on the record. §6.5.7 names this in detail for the specific ASRF-classifying-a-finding-about-itself case; it generalizes: any time this framework (or its companion) is asked to evaluate a document from its own stack, a positive or coherent result is weaker evidence than the same result on an unrelated document, because internal consistency and correctness are different properties and the self-referential case can only demonstrate the former.

A newly-defined modality's scope can be wrong in ways only a live test reveals, even when the definition was carefully grounded. v0.5 grounded data-provenance audit in the FAIR data principles and scoped it to external data repositories. That grounding was sound; the scope was still too narrow to catch a real, adjacent pattern (theoretical-grounding contestability) the very next document exhibited. This is a general caution about every modality defined in §4.11, not specifically about data-provenance audit: grounding reduces the risk of an ungrounded, arbitrary test; it does not guarantee the scope boundary was drawn in the right place.

8.2 Open Items for v0.7
Carried forward, still open:

Test the ANOMALY path (no receptor binds at any confidence) on a genuinely novel document class. Three runs, three MATCH-or-better results. Still the single largest untested branch of Trajectory REPERTOIRE.

Framework's own audit. v0.6 needs a fresh-context pass before it's sealed, same as every prior version — now with three worked examples' worth of internal consistency to check instead of two.

Exercise the genre-boundary dual-response protocol on an actual mixed-genre document. Three runs, three clean genre resolutions. The protocol remains fully designed and fully unexercised.

Run the cross-document fusion batch mode once a qualifying modality/class pair exists. Still no modality is untried-and-not-excluded across two or more of the three logged classes simultaneously.

Define theoretical-grounding contestability disclosure as a full candidate modality. Named as a gap in §6.5.3; not yet given a "What it sees" column or a grounding citation the way the five §4.11 modalities were. A natural v0.7 task, following the same discipline v0.5 used for the other five: ground it in real literature (likely drawing on philosophy-of-science treatments of contested-versus-consensus theoretical status, and on citation-practice norms in scientific writing) before declaring it a candidate.

Exercise the ASRF handoff on a finding about a document other than ASRF itself. §6.5.7's caveat stands: the one live exercise so far is maximally self-referential and demonstrates the mechanism works, not that its classifications are accurate.

Test whether the mode-selection default rule's three-for-three record reflects the criteria working as designed or a blind spot only a differently-encountered fourth document would reveal (§8.1).

New, surfaced by the ASRF run:

Test at least one candidate or bound modality's finding-type consistency across three or more classes, not just two, before calling a cross-document pattern "provisionally general" with real confidence. §8.1 already flags that the label is generous at exactly 3; the fix is more data, not a redefinition.

Determine whether signal-caveat detection's register-dependent boundary (§8.1, §6.6) should be left as a named scope limit or extended with a second detection pattern for formal/falsifiable self-disclosure (an "NBP-style" pattern, distinct from the narrative-hedge pattern §4.8 already covers). Not yet attempted in either direction.

Produce a genuine DEAD entry. Not something to force artificially, but worth actively looking for on the next document: a modality that plausibly seemed adjacent, was tested, and produced nothing, would be the first evidence the Dead Batch log's "no negative results yet" pattern (§8.1) reflects real modality quality rather than an as-yet-untested selection bias.

8.3 Answered in v0.6 (moved from Open Items)
Test at least one of the five §4.11 candidate modalities against a live document. ✓ Three of five bound: boundary-definition analysis, undefined-judgment-term detection, enforcement-mechanism design. Two remain candidates: data-provenance audit (scope gap surfaced, not yet fixed), adversarial-craft analysis (exclusion basis refined, still unbound — no document tested so far has had the adversarial multi-party drafting context this modality needs).

Test the two-pass signal-caveat mechanism on a document with a hedgier or differently-structured register. ⚠️ Partially answered, in an unexpected direction: rather than surfacing a false positive the two-pass check correctly rejected, the ASRF run surfaced zero candidates in the first place, on a document with a structurally different self-disclosure register. This answers a related but different question than the one the open item asked (§8.1's new register-dependent-boundary limitation). The original question — does Pass 2 correctly reject a false-positive Pass-1 candidate on a hedgier document — is still open.

Exercise the ASRF coupling on a real ANOMALY or HIGH-value gap as it occurs live, not retroactively. ✓ Exercised (§6.5.7), on a HIGH-value gap (no ANOMALY result has occurred yet in three runs — still open, see §8.2). ⚠️ The exercise is self-referential; a non-self-referential exercise is a new open item (§8.2).

8.4 Open items carried without change
Exercise the genre-boundary dual-response protocol on a mixed-genre document (§8.2).
Run the cross-document fusion batch mode (§8.2).
Test the N-class comparison scaling rule's "provisionally general" label with a fourth class (§8.2 — restated more precisely this version).
Measure the Formula maturation metric's two tiers against real data (carried from v0.5, still unattempted).
Address ordinary confidence-band drift beyond the severity-conditional case (carried from v0.5, still unattempted).

Section 9 — Migration Table (v0.5 → v0.6)
Every v0.5 section is carried forward, amended, or dispositioned here. Nothing silently dropped.

v0.5 section	Disposition	Where / why
Header / Dependencies	AMENDED	Companion document line updated: ASRF is now v0.5, and the relationship is now bidirectional in practice (PKPF reviewed ASRF; ASRF was updated from that review) even though the coupling mechanism itself still runs one direction (§4.10)
Prologue	AMENDED	Added v0.6 paragraph summarizing the third live run and its seven concrete outputs
§1–§3 (shared core, Mode Selection, Trajectory COMPLEMENT)	CARRIED	Unchanged in substance
§3.4 Dead Batch log	AMENDED	Added the six LIVE entries from the ASRF run, including the first three live bindings of §4.11 candidates; noted the zero-DEAD-entries-in-three-runs pattern
§4.1–§4.9	CARRIED	Unchanged in substance
§4.2 Repertoire table	AMENDED	Added seven bindings on the new "AION protocol specification" class
§4.10 ASRF Coupling	CARRIED (exercised)	Mechanism definition unchanged; §6.5.7 is its first live, non-retroactive use
§4.11 Candidate Modalities	AMENDED	Three of five promoted to bound receptors with status lines added; enforcement-mechanism design and adversarial-craft's genre-scope columns refined from live evidence; data-provenance audit's scope gap named
§5.1–§5.8	CARRIED	Unchanged in substance; §5.6's N-class scaling rule and §5.8's dual-response principle both exercised for the first time (§6.5, §6.6) rather than amended further
§6.1–§6.4	CARRIED	Unchanged — the two original worked examples and their pairwise comparison remain the historical record
§6.5 (new)	NEW	Worked Example 3 — ASRF v0.4, full run (mode selection through Harvest Block)
§6.6 (new)	NEW	Cross-Document Pattern Comparison, 3-Class Update — first exercise of the N-class matrix scaling rule
§7 Harvest Block	CARRIED	Schema unchanged; all v0.5 optional fields (signal_caveat_log, asrf_classification, batch_mode_summary) populated for the first time in a live run (§6.5.8), confirming the schema holds up in practice
§8 Limitations and Open Items	AMENDED	§8.1 gained three new limitations and v0.6 notes on several carried ones; §8.2 restructured; §8.3 records three items answered (one partially, in an unexpected direction) and one new item marked partially answered; §8.4 carries five items forward unchanged
§9 Migration Table (v0.4→v0.5)	SUPERSEDED	Replaced by this table (v0.5→v0.6)
§10 Version History	AMENDED	v0.6 entry added
§11 Naming Note	CARRIED	Unchanged in substance
§12 Grounding & Citation Index	AMENDED	Two new sources cited in this version's Worked Example (Bowers & Davis on predictive coding; Cohn 2017 on the danger model) — both already listed in ASRF v0.5's own citation practice; PKPF v0.6 references them via the worked example rather than re-deriving them, consistent with §4.10's existing rule that PKPF inherits ASRF's own groundings by reference rather than re-establishing them
New in v0.6 (no v0.5 ancestor): §6.5 Worked Example 3 · §6.6 Cross-Document Pattern Comparison (3-Class Update) · three new §8.1 limitations · a self-referential-handoff limitation applicable beyond this one instance · confirmation that all three v0.5 Harvest Block schema additions work in a live run.

Section 10 — Version History
Version	Change
0.1	Initial framework. Seven components (Patty, Grill, Bite, Formula, Complement, Dead Batch, Live Grill). Coverage table as core mechanism. Dead-batch log for cross-document learning. Fusion as first-class operation. Worked example on the EU AI Act paper (reconstruction). Limitations section. Status: UNAUDITED.
0.2	Fused build. Added mode selection (§2), Trajectory COMPLEMENT (§3, formerly the whole framework), Trajectory REPERTOIRE (§4, new — repertoire table, anomaly test, expansion mechanism, binding log). Added trajectory fusion (§5.2) and cross-document fusion (§5.3). Unified Harvest Block schema (§7) with trajectory_run and mode_basis fields. Added framework-audit limitation (§8.1 item 9) and mode-selection heuristic limitation (§8.1 item 10). Added six new Open Items for v0.3 (§8.2). Status: UNAUDITED.
0.3	First live run. Applied v0.2 to the real EU AI Act paper (Structural Fracture and Immunization Architecture v3.1). Live run produced: (a) four genuine findings about the paper; (b) Dead Batch log formally opened with four LIVE receptor entries for the EU regulation red-team class; (c) confidence bands named operationally (§4.2); (d) new mechanism — Signal-Pattern Detection (§4.8); (e) new mechanism — Symmetry Audit Rule (§5.5); (f) new repertoire entry — judicial-interpretation analysis (LOW confidence); (g) one failed expansion — enforcement-mechanism design (no adjacent receptor); (h) three v0.2 open items answered, three still open, four new open items surfaced. Amended §2.5 with behavioral note; §3.4 opened the Dead Batch log; §4.2 named confidence bands; §4.4 expanded with live records; §5.5 added the symmetry rule; §6 replaced with the live run; §7 added the symmetry audit block; §8 restructured; §9 added Migration Table; §10 version history updated. Status: UNAUDITED.
0.4	Second live run and structural expansion. Applied v0.3 to the ISA Regional Environmental Management Plan technical guidance document (ISBA/29/C/11). Live run produced: (a) six genuine findings about the ISA document; (b) Dead Batch log expanded with three existing receptors + two newly-added receptors logged LIVE for the ISA environmental regulatory guidance class; (c) two new receptors added to the repertoire — placeholder-resolution tracking and cross-document dependency mapping, both LOW confidence; (d) three new repertoire gaps named — boundary-definition analysis, undefined-judgment-term detection, data-provenance audit; (e) new mechanism — Genre-Scope Test (§4.9); (f) new mechanism — Cross-Document Pattern Comparison (§5.6); (g) cross-document validation of signal-caveat detection (fired on both runs, 2 vs 4 entries); (h) first exercise of the WEAK MATCH branch of the anomaly test; (i) first cross-document comparison output — the Formula's first concrete structural insight (genre determines which modalities are in scope, not just which are tried); (j) two v0.3 open items partially answered, three still open, seven new open items surfaced. Amended §2 with §2.6; expanded §3.4, §4.2, §4.4, §4.8; added §4.9; added §5.6; expanded §6 with Worked Example 2 and Cross-Document Comparison; added Harvest Block schema fields; updated §8 restructured with new items; §9 Migration Table replaced; §10 version history updated. Status: UNAUDITED.
0.5	Grounding and coupling pass; no third live run. Formally coupled Trajectory REPERTOIRE to the companion document ASRF v0.4 (§4.10): ANOMALY results and HIGH-value repertoire gaps are now handed off for domain classification (one of eight ASRF domains), strain-type assessment (Elastic Recovery vs. Plastic Deformation, per Griffith 1921 fracture mechanics as adapted by ASRF), and a severity rating that gates whether a separated verifier is required before a new receptor is promoted — closing the v0.4 "confidence-band drift check" open item for the specific case of high-value/anomalous gaps. Defined five candidate modalities in full (§4.11) — boundary-definition analysis (grounded in vagueness/precisification theory, Fine 1975 and the sorites-paradox literature), undefined-judgment-term detection (grounded in rules-vs-standards economic theory, Kaplow, and the two-part void-for-vagueness test), data-provenance audit (grounded in the FAIR data principles, Wilkinson et al. 2016, and standard data-quality dimensions), enforcement-mechanism design (grounded in hard-law/soft-law legalization theory), and the adversarial-craft threat model (grounded in the moribund-hard-law / non-compliance-by-design literature in international-relations game theory) — closing five modality-definition open items carried since v0.3–v0.4. None of the five is bound; each awaits a live test per §4.4. Grounded the genre classification standard in genre theory (Swales 1990) as an ordered four-check sequence, and replaced the v0.4 ambiguous-genre default (default to inclusion) with a Domain Friction dual-response protocol borrowed directly from ASRF's own stated purpose ("prevent operator discretion from downgrading a threat"), generalized in new §5.8. Added a two-pass detection/validation procedure to signal-caveat detection (§4.8), retroactively checked (not prospectively validated) against the six existing confirmed entries. Defined the cross-document comparison threshold scaling rule (2-class pairwise vs. 3-plus-class matrix, §5.6) and the cross-document fusion batch mode's full mechanics (§5.7), both designed and unexercised. Proposed a two-tier Formula maturation metric grounded in software test-adequacy theory (Goodenough & Gerhart, 1975), paired explicitly with the metric's own weak-proxy risk (documented in the same literature for its closest single-number analogue, code coverage percentage). Surfaced four new limitations from the grounding work itself: the ASRF coupling compounds rather than resolves unaudited status, since ASRF's own Self-Application Status is PENDING; three borrowed theories (genre theory, vagueness theory, hard-law/soft-law theory) are named as analogical domain transfers, not domain-native applications; the two-document evidence base is narrower than "two classes" suggests (both international/supranational, English-language, tech-or-environment governance, within an eighteen-month window); and the proposed maturation metric risks the same weak-proxy failure documented for coverage-based software metrics. Ten v0.4 open items closed by definition/design work (none by a live run); two more partially closed; eight new open items surfaced, all pointing at the same next step — a third live document to exercise the mechanisms this version only designed. Amended §2 with a forward-reference note; §4.8 gained the two-pass procedure; §4.9 amended with the grounded checklist and dual-response rule; added §4.10 and §4.11; §5.6 amended with the scaling rule; added §5.7 and §5.8; §6 gained a v0.5 header note, worked examples unchanged; §7 gained three new optional schema fields; §8 restructured; §9 Migration Table replaced; §10 version history updated; added §12 Grounding & Citation Index. Status: UNAUDITED.

0.6	Third live run: PKPF applied to its own companion document, ASRF v0.4, as Worked Example 3 (§6.5) — the first run pointed at the framework's own stack rather than an external document. Bound three of v0.5's five fully-defined-but-untested candidate modalities for the first time (boundary-definition analysis, undefined-judgment-term detection, enforcement-mechanism design), each producing a real finding and entering the repertoire at LOW confidence on a new class, "AION protocol specification." Exercised the ASRF handoff (§4.10) live and prospectively for the first time, on a genuine domain-tie case (D1 Jurisprudential / D3 Epistemic), with an explicit caveat that a self-referential exercise is not independent validation of the classification's accuracy. Fired the Symmetry Audit and got a confirmatory result — corroborating a limitation ASRF had already disclosed about itself — distinct in kind from Worked Example 1's discovery-type result, and named the distinction explicitly so future runs don't conflate the two. Surfaced a new, undefined gap (theoretical-grounding contestability disclosure) rather than force-fitting it into data-provenance audit's existing, too-narrow scope. Fed six genuine findings back into an actual ASRF v0.5: an operationally defined "Conflicting Domains" test (grounded in diffusion-of-responsibility literature, Latané & Darley 1968), tightened ECR confidence bands, a corrected severity-table framing inconsistency (grounded in and honestly caveated against risk-matrix methodology, ISO 31000/IEC 31010 and Cox 2008), a closed undeclared-dependency gap (OCTOPUS v1.3) and a new dependency re-validation trigger, and four new limitations in that document (contested theoretical groundings; a provenance-metadata-authentication gap grounded in software-supply-chain security's SLSA framework; the structural-review-is-not-empirical-validation distinction; single-operator default outside the separated-verifier rule). Exercised the N-class cross-document comparison scaling rule for the first time at three classes (§6.6), finding several patterns promoted to "provisionally general" and one genuine varying pattern (signal-caveat detection fires on 2 of 3 classes, clustered by document register rather than genre). Two mechanisms remain designed but unexercised after three runs — genre-boundary dual-response and the cross-document fusion batch mode — and were left that way rather than manufactured into firing. Separately, and unrelated to the ASRF run itself: discovered and corrected an assembly omission in the shipped v0.5 file, where a fully-drafted Section 12 had never actually been included despite being referenced as present in that version's own Migration Table and Protocol Integrity Record — disclosed explicitly (§12, §8.1) rather than silently patched. Three items closed in §8.3 (one only partially, in a direction different from what was asked); several new open items added to §8.2, all still pointing toward a fourth document — ideally one that finally exercises the ANOMALY path, a mixed-genre case, or the batch mode. Status: UNAUDITED.

Section 11 — Naming Note
The two trajectories are named:

Trajectory COMPLEMENT — because the search's primary object of attention is the complement (unqueried modalities).

Trajectory REPERTOIRE — because the search's primary object of attention is the repertoire (successfully bound receptors).

Both names follow the LUDIC convention of naming trajectories for their primary operation rather than for a Greek letter. This convention scales: a third trajectory, if one emerges, would take a name describing its own primary object of attention.

The framework name — Plankton's Krabby Patty Formula — is derived from the shape of the search, not from the show's specific plot. Plankton never accumulates; the framework's whole point is accumulation. The joke is the mechanism, and the name is earned.

v0.6 correction, disclosed. Section 12 was drafted during the v0.5 build (its content is unchanged from what was written then) but was never actually included in the file distributed as PKPF v0.5 — an assembly omission, not a content change. The v0.5 Migration Table and closing Protocol Integrity Record both referenced this section as present, and the record's "Silent Omissions: ZERO" line was therefore incorrect at the time it was written. This is exactly the class of gap the framework's own statutory-text reading and procedural integrity receptors are built to catch in someone else's document — an internal cross-reference (the migration table, the closing record) pointing at content that isn't actually there — and it went uncaught in this document's own self-audit. Named plainly rather than quietly patched: the content below is now actually present, and this note stays as the record of when and why.

Section 12 — Grounding & Citation Index (v0.5 new)
ASRF cites its own anatomical groundings inline and by name (Friston 2010 for precision weighting, Matzinger 1994 for the Contain/Cultivate response archetype, Griffith 1921 and Anderson 2005 for strain type). v0.5 gives PKPF the same discipline: every external source a new v0.5 mechanism leans on is listed here, once, in one place, rather than left scattered across §4.9 and §4.11's prose. This index is a convenience and an audit trail, not a new claim — each entry restates, briefly, what it grounds and what it doesn't.

Source	Grounds	What it does NOT establish
Swales, J. (1990). Genre Analysis: English in Academic and Research Settings.	§4.9's ordered four-check genre classification sequence — the idea that genre is diagnosable from recurring structural "moves" and their linguistic realization (modal verbs, obligatory/optional units) rather than from topic or vocabulary alone.	Does not establish that this specific move-structure applies to legal-regulatory genres; the source domain is academic/professional writing. §4.9 and §8.1 both name this as an analogical adaptation.
Fine, K. (1975); supervaluationist and related accounts of vagueness (surveyed in the Stanford Encyclopedia of Philosophy's Sorites Paradox entry).	§4.11's boundary-definition analysis — the diagnostic distinction between a boundary specified by an admissible general rule ("precisification") and one specified only by a worked example.	Does not adjudicate the underlying metaphysical debate about vagueness (epistemicism vs. supervaluationism vs. multi-range views), and the source concerns natural-language predicates ("heap," "tall"), not technical regulatory boundary terms. §4.11 and §8.1 both name this as an analogical transfer.
Kaplow, L. (2000, and as applied in subsequent AI-governance scholarship). The economic "rules vs. standards" distinction.	Half of §4.11's undefined-judgment-term detection — the observation that a standard (a judgment term with no resolution rule) shifts interpretive cost from the drafter to whoever applies the term later, rather than eliminating that cost.	Does not establish that any particular judgment term should have been drafted as a rule instead of a standard; that remains a policy question the modality explicitly declines to answer (see §4.11's "What it's blind to" column).
U.S. void-for-vagueness doctrine (the two-part fair-notice / arbitrary-enforcement-constraint test, as summarized in Grayned v. City of Rockford and related case law).	The other half of §4.11's undefined-judgment-term detection — the two-part operational test (fair notice to the bound party; a constraint on the enforcer's discretion).	Is a constitutional doctrine specific to certain legal systems and specific to (primarily) criminal and quasi-penal statutes; §4.11 borrows the two-part test as a general-purpose diagnostic heuristic, not as a claim that any given clause is legally void.
Wilkinson, M. D., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship.	§4.11's data-provenance audit — the operational test of whether a source is described with metadata sufficient to assess fitness for purpose (FAIR principle F.2), plus the standard reliability/timeliness/coverage/completeness dimensions used across data-quality-assessment-framework literature.	Does not establish that any specific data source in a reviewed document is or isn't reliable — only whether the document discloses enough to let a reader judge that for themselves.
Hard-law/soft-law "legalization" literature (obligation, precision, and delegation as independent design dimensions of an international instrument).	§4.11's enforcement-mechanism design — the operational question of whether a stated obligation is coupled to a compliance-forcing predicate or only describes a desired state.	Does not establish that guidance-genre instruments are deficient for lacking enforcement predicates; per §4.9's existing genre-exclusion table (carried from v0.4), that absence is the correct and expected design for that genre.
"Moribund hard law" / non-compliance-by-design literature in international-relations game theory (documenting cases where states negotiate binding-looking provisions they expect will go unenforced, for domestic political cover).	§4.11's adversarial-craft threat model — specifically, prong (c) of the three-part operational cut (drafters demonstrably capable of stricter language elsewhere, yet a specific provision is left weak).	Does not establish that any specific weakness in any specific document was placed deliberately — the modality flags a pattern consistent with the documented mechanism, never an accusation of intent, per §4.11's own "What it's blind to" entry. The source literature is specifically about multi-state treaty design; extension to single-institution regulations, contracts, or guidance documents is this framework's own analogical transfer, named as such in §4.11 and §8.1.
Goodenough, J. B., & Gerhart, S. L. (1975). "Toward a theory of test data selection," and the subsequent software test-adequacy literature (including empirical findings that coverage-percentage metrics correlate poorly with actual fault-detection ability).	§8.1/§8.2's proposed two-tier Formula maturation metric (a coverage tier and a validated-binding tier) — both the reliability/validity framing borrowed for the two tiers, and the explicit weak-proxy caution attached to the metric.	Does not establish that the proposed two-tier metric will avoid the weak-proxy failure the same literature documents for its closest single-number analogue; that has not been tested against real Formula data, per §8.2.
Griffith, A. A. (1921); Anderson, T. L. (2005); Matzinger, P. (1994); Friston, K. (2010).	Not re-derived here — these ground ASRF's own strain-type, response-archetype, and precision-weighting mechanisms directly (see ASRF v0.4 §1–§3). PKPF's §4.10 inherits these groundings by reference through the ASRF coupling rather than re-establishing them.	Their validity for ASRF's own purposes is a matter for that document, not this one; §8.1's ASRF-dependency-risk limitation applies here.
Every entry above is named once in this table and again, in context, wherever it's actually used (§4.9, §4.11, §8.1, §8.2). This index doesn't add authority beyond what the inline citations already carry — it exists so a reviewer auditing this document's groundedness has one place to check the full list against, rather than needing to re-read §4 and §8 in full to reconstruct it.
v0.6 addition. Two sources appear in this version's text for the first time, both in §6.5.3's discussion of the theoretical-grounding contestability gap: Bowers, J. S., & Davis, C. J. (the "equation in search of a phenomenon" critique of the free-energy-principle family) and Cohn, M. (2017, on the danger model's persistent lack of definitional precision). Both are cited here as they were used in the worked example — to characterize the contested status of groundings ASRF v0.4 relied on — not re-derived as new groundings for a PKPF mechanism of its own. They are listed for the same audit-trail reason every other entry in this table is listed: so a reviewer checking this document's citations against its claims doesn't have to re-read §6.5 in full to find them.

PROTOCOL INTEGRITY RECORD
Version: PKPF v0.6
Author: Sheldon K. Salmon
Supersedes: PKPF v0.5 (Retired in full. All sections carried forward, amended, or dispositioned in §9.)
Companion document: ASRF v0.5 (coupled at §4.10; applied live as Worked Example 3 at §6.5; updated from that review's findings — see ASRF v0.5's own Protocol Integrity Record)
Evidence base: Three live document runs (§6.2 EU AI Act Articles 51–56; §6.3 ISA Regional Environmental Management Plan Guidance, ISBA/29/C/11; §6.5 ASRF v0.4). All three carried in full; the third is new this version.
New mechanisms exercised this version, for the first time: three §4.11 candidate modalities bound (boundary-definition analysis, undefined-judgment-term detection, enforcement-mechanism design); the §4.10 ASRF handoff, live and prospective (self-referentially caveated); the §5.6 N-class comparison scaling rule, at three classes; all three v0.5 Harvest Block schema additions, populated in a real run. No new mechanism was designed this version — v0.6 is an exercise-and-correct pass, not a design pass, the mirror image of what v0.5 was.
Self-Application Status: PENDING for the mechanisms still unexercised — genre-boundary dual-response, the batch mode, the ANOMALY path itself. PARTIALLY VALIDATED for the mechanisms this run did exercise, with the explicit caveat that "exercised once, on one document" is evidence the mechanism functions, not evidence it's reliable.
Silent Omissions: correction disclosed, not zero. v0.5's own Section 12 was drafted but never assembled into that version's distributed file, despite being referenced as present in that version's Migration Table and Protocol Integrity Record. Corrected in this version (§12) with an explicit disclosure note rather than a silent patch. Beyond that one correction: all v0.5 capabilities are retained, and every fix in this version is additive or corrective per §9's Migration Table.
END OF SPECIFICATION — PLANKTON'S KRABBY PATTY FORMULA v0.6
