# PLIMSOLL v1.1.0

## Adversarial Disposition-Proportionality and Consequence-Severity Gate for Structural Review Artifacts

*Supersedes PROPORTION v1.0.0. Renamed and repaired after a red team review of v1.0.0. The change log is Appendix A.*

A build standard and a hostile verification gate. Every conclusion must be provably no stronger and no weaker than the evidence permits; every finding must be weighted by what happens if it is wrong; every review must inspect not only whether a formed thing is correct, but whether it should have formed at all; and every review must state the human and conceptual conditions under which it can itself fail.

| Field | Value |
|---|---|
| Framework | PLIMSOLL v1.1.0 (formerly PROPORTION v1.0.0) |
| Author | AionSystem, Sheldon K. Salmon |
| Format | Standalone specification, plain markdown |
| Purpose | Prevent the failure classes a correctness-only, overreach-only, single-verifier, severity-blind review does not catch |
| Roles | (1) Build standard; (2) adversarial verification gate; (3) separated certification |
| Cardinal rule | A disposition may be neither stronger nor weaker than the evidence permits; risk is disposition strength weighed against consequence severity |
| Severity rule | Every finding carries a consequence-severity class (S1 to S4), orthogonal to evidence strength; rigor is derived from severity, not chosen |
| Self-disposition | OPEN QUESTION (rung 1), severity S1 Catastrophic. See §8. |

**Design intent.** PLIMSOLL is a structural review framework for high-consequence artifacts: contracts, charters, AI governance frameworks, safety cases, and any governing document whose errors propagate to real parties. It is built around three principles that are often present in prose but rarely enforced mechanically: (1) disposition strength is bounded by evidence strength and by nothing else; (2) rigor is derived from consequence severity, not self-selected; (3) authorship, verification and certification are separate roles, each with its own independence requirements.

Reviews fail in ways the ordinary correct/incorrect distinction does not capture. §0 names nine review-failure classes, coded R-01 to R-09. §12 holds two registers: the R-codes, applied to findings on artifacts, and the F-codes, a defect register for the framework itself. The two are kept apart (§4.9).

---

## 0. The Failures This Exists To Prevent

A review artifact can be well-organized, correctly cited, honestly tagged, and still fail in ways that compound.

1. **Disposition overreach (R-01):** verdict ranked higher than the weakest declared load-bearing input permits.
2. **Disposition under-reach (R-02):** verdict ranked lower than the evidence supports, hiding a real finding.
3. **Evidence-class substitution (R-03):** a claim borrows strength from an evidence class it has not earned.
4. **Defeat by unexamined route or staleness (R-04):** true on the path inspected, reversible by a path not inspected or by source change.
5. **Formation-blindness (R-05):** the review confirms correctness without asking whether the object had standing to form, accumulated silently, can prove refusal, or can replay.
6. **Severity-blindness or mis-assessment (R-06):** the review ranks how sure it is but never how bad it is if wrong, or it sets the class too low (hiding risk) or too high (making the artifact uncertifiable).
7. **Verification monoculture (R-07):** a single verifier both checks and clears; or builder and verifier share a mental model that makes independence illusory (common-cause failure); or consensus is forced and dissent is discarded.
8. **Review-as-hazard (R-08):** the review delays a necessary decision past the point of safety, or is run by a degraded reviewer whose state the framework never modeled.
9. **Format-compliance theater (R-09):** the artifact fills every required section and passes every gate by form, while the substance behind a section is shallow, borrowed from the builder's own claim map, or never traced.

**Design case (over-reach).** A structural review labeled its finding CONFIRMED while its own conditions section listed five load-bearing items as not inspected. The body was sound; the verdict outran it. One word cost the outcome. This case is anecdotal: it has no pinned source and is classed ASSERTED (§3). It is the seed of failure classes 1 to 5. Classes 6 to 8 come from safety-engineering practice (Appendix B, named standards): severity is not confidence, one checker is not enough, and the review can be the hazard. Class 9 was added in v1.1 after the v1.0 red team.

---

## 1. Definitions: Inputs, Object Class, Severity, Independence, Adjudication, and the Two Ladders

Five things are fixed before a disposition is computed, never derived from it.

### 1.1 Declared Load-Bearing Inputs

Before any disposition is chosen, the reviewer declares the load-bearing inputs: the specific facts, sources, conditions, and inferences the finding is built on, against the structure of the finding, not its strength. Test, disposition-independent:

> An input is load-bearing if removing it means the finding can no longer be stated in the same form: the sentence of the finding changes or collapses. Assessable before any rung is assigned.

Inputs are declared first (claim map, §7). The determination flows one way: **declared inputs, then weakest evidence class, then disposition ceiling.** If you cannot declare the inputs without first knowing the disposition, the finding is not yet understood well enough to rank.

The builder's declaration is a judgment, and the ceiling is sensitive to it. It is therefore audited: the verifier derives its own input list blind (§5.2) and compares it with the builder's (check 4).

### 1.2 Object Class

- **STATIC ARTIFACT:** a document, contract, spec, standard, or record that does not itself act. Domains 1 and 2 apply directly; Domains 3 and 4 apply only in static analogue (§11.5).
- **HYBRID:** an artifact that specifies, governs, or authorizes a running system (a safety case, an AI governance charter, an API contract with runtime obligations). Domains 1 and 2 apply to the artifact. Domains 3 and 4 apply directly to every claim the review makes about the behavior of the governed system, and in static analogue only to claims about the text itself. Every claim in the claim map is labeled TEXT or SYSTEM.
- **RUNNING SYSTEM:** a live system that acts, outputs, refuses, or binds consequences. All four domains apply directly.

A review that does not declare its object class cannot claim to have cleared the runtime domains. Labeling a HYBRID artifact STATIC to avoid the runtime domains is a BREAK (check 12).

### 1.3 The Two Ladders, Kept Separate

- **Evidence class (§3):** how a claim is supported: asserted, cited, verified, derived, demonstrated, reproduced, reproduced-at-scale, formally-proven.
- **Disposition rung (§2):** how strongly the finding may be stated: open question to confirmed.

Checked separately, then combined by the rule in §2.4. Given a declared set of inputs, the combination is deterministic. The declaration of the inputs is a judgment, and §1.1 says how it is audited.

### 1.4 Consequence Severity

Separate from how sure you are is how bad it is if you are wrong. This is orthogonal to evidence strength and to disposition. A weakly-evidenced claim about a catastrophic consequence outranks, in priority and required rigor, a strongly-evidenced claim about a trivial one. Every finding carries a severity class.

**Bright-line boundaries.** The class is fixed by these thresholds, not by evaluator judgment:

| Severity | Bright-line boundary (all must be met) | Pricing test |
|---|---|---|
| **S1 Catastrophic** | Any single failure event (a) causes or contributes to loss of life, mass harm, permanent loss of a fundamental right, or unrecoverable ruin of the artifact's governing party; AND (b) is not recoverable within the artifact's own lifecycle by any mechanism the artifact itself provides. | False clear: the harm described. False break: counted only against a declared decision deadline (§4.6), and S1 only if the delay itself meets (a) and (b). |
| **S2 Critical** | (a) causes serious injury, major harm to a real party, or significant but recoverable loss (recoverable means a party with legal or financial standing can be made whole within the artifact's normal lifecycle); OR (b) causes loss of a non-fundamental right, or a legal exposure that would survive one round of appeal. | False clear: recoverable. False break: measurable commercial or schedule harm against a declared deadline. |
| **S3 Marginal** | (a) causes minor, recoverable harm; OR (b) causes loss correctable downstream by the artifact's own operations within its normal lifecycle; AND (c) does not cross the S2 thresholds. | False clear: rework cost. False break: rework cost. |
| **S4 Negligible** | Cosmetic, immaterial, or no meaningful consequence if wrong in either direction. | Both near zero. |

**Direction rule.** Severity is the higher of the false-clear class and the false-break class. With no declared decision deadline, the false-break class is S3 or lower. This stops delay harm from being counted twice: time-criticality is handled in §4.6, not by inflating severity.

**Consequence chain.** The builder declares severity at Gate F.18 together with a consequence chain: the sequence from a wrong finding to the harm, naming which bright-line elements are met.

**Adjudication rule.**

1. The verifier re-assesses severity independently at check 5 and records what the next lower class would change in rigor.
2. If the verifier's class is higher and the verifier names each bright-line element it meets and traces it to a consequence chain, the higher class governs provisionally (the tier is computed at the higher class), the disagreement is a FLAG, and the certifier resolves it (§1.6).
3. A higher class asserted without named elements and a chain does not govern. It is recorded as a FLAG.
4. A builder who states no consequence chain, or who declares a class that the builder's own chain excludes, commits R-06 and the verifier BREAKs.

**Severity is not confidence.** A finding can be S1 Catastrophic and rung 1 OPEN QUESTION at once. That combination (barely-evidenced but potentially catastrophic) demands the most attention, not the least.

### 1.5 Independence

Independence of the verifier and certifier from the builder is defined on three axes, and all three are required for S1 and S2 findings. A single-axis definition ("fresh context") is insufficient because two fresh contexts of the same model, the same author, or the same institutional frame share most of their priors and cannot reliably catch common-cause errors.

| Axis | Meaning | Minimum test |
|---|---|---|
| **Lineage independence** | The verifier or certifier is not a descendant of, or trained from the same source as, the builder or the builder's framework. | **AI reviewers:** a different model family AND a different developing organization from the builder, and from each other for verifier and certifier, declared by name. A claimed difference in training corpus is not accepted as a lineage claim because it cannot be verified. **Humans:** different organization, no shared authorship history. Lineage is documentary; the blind-first rule (§5.2) is the operative control. |
| **Selection independence** | The verifier or certifier is selected by a party other than the builder, with no financial or institutional interest in the outcome. | S1: the certifier is selected by a party opposed to or independent of the builder's outcome. S2: selected by a party independent of the builder's reporting line. |
| **Frame independence** | The verifier or certifier works from a common-cause frame different from the builder's, and proves it with a frame probe. | The builder states a `builder_frame` (§7). The verifier names its frame and runs a **frame probe**: one specific way the builder's frame could make a finding wrong, applied to the artifact, with the result recorded. The certifier names a frame different from the builder's, or states "I share the builder's frame" (which triggers the S1 escalation rule below), and runs a frame probe from a different angle than the verifier's. A frame with no probe result is not accepted. |

**Tier by severity:**

| Severity | Lineage | Selection | Frame |
|---|---|---|---|
| S1 | Required | Required | Required; if the certifier cannot name a different frame than the builder's, certification is void |
| S2 | Required | Required | Required; if the certifier cannot name a different frame, escalate to the adjudicating reviewer per §1.6 |
| S3 | Required | Recommended | Not required |
| S4 | Recommended | Not required | Not required |

**S1 escalation rule.** If the certifier cannot name a plausible common-cause frame different from the builder's, the certification is void and must be re-run with a different certifier whose frame is genuinely different.

**Selection authority fields.** Every S1 or S2 review declares `verifier_selected_by` and `certifier_selected_by` in the output. These must name parties distinct from the builder. A `selection: NOT_DECLARED` blocks S1 and S2. Where no party other than the builder can select reviewers, §5.8 applies.

### 1.6 Adjudication Authority

For every dispute the framework recognizes (severity disagreement, disposition-floor dispute, unresolved dissent) the framework names the role that resolves it. There are three authorities, in increasing order of consequence:

1. **Verifier** resolves evidence-class disputes at checks 1, 2 and 7.
2. **Certifier** resolves severity-class disagreements and floor disputes at §5.5.
3. **Adjudicating reviewer** resolves disputes the certifier cannot, within the deadlines of §1.7, or disputes that cannot be resolved without naming the certifier's own frame.

**Selection and independence of the adjudicator.** The adjudicating reviewer is selected by the party that selected the certifier, subject to a veto for cause by the party that selected the verifier. For S1 and S2 the adjudicator must satisfy all three axes of §1.5 with respect to the builder, the verifier and the certifier, and completes the §4.7 attempt-and-report. The final authority is held to at least the same standard as the roles it overrules.

### 1.7 Adjudication Deadlines

| Severity | Deadline for adjudication | Consequence of missing the deadline |
|---|---|---|
| S1 | 24 hours from escalation | ADJUDICATION-EXPIRED: artifact returned to builder; if the decision is time-critical, the decision owner's pre-declared default action (§5.7) applies; the party responsible for appointing the adjudicator is recorded as the cause |
| S2 | 7 days from escalation | Same |
| S3 and S4 | No fixed deadline; the certifier records the open question and returns the artifact | No expiry |

Deadlines are design constants (Appendix B).

---

## 2. The Cardinal Rule, the Disposition Ladder, and the Risk Matrix

**Cardinal Rule.** A disposition may be neither stronger nor weaker than the evidence permits (ceiling and floor, §2.1 and §2.2).

**Risk Rule.** The priority and required rigor of a finding are set by its consequence severity (§1.4) weighed against its disposition strength, not by disposition strength alone.

### 2.1 Ceiling Rule (anti-overreach)

The **ceiling** is the lower of two rungs:

- **R_b:** the highest rung whose bright-line test below is YES, evaluated over all declared load-bearing inputs.
- **R_c:** the evidence cap of §3 for the weakest declared load-bearing class at the declared severity.

| Rung | Disposition | Bright-line test (must be YES) |
|---|---|---|
| 5 | **CONFIRMED** | Every declared load-bearing input at REPRODUCED-or-stronger (S2 to S4) or REPRODUCED-AT-SCALE-or-stronger (S1), AND no open condition can change the finding in any direction. |
| 4 | **SUBSTANTIATED** | Every declared load-bearing input at VERIFIED-or-stronger (DEMONSTRATED-or-stronger at S1, per §3), AND every open condition can change only magnitude, never whether the finding holds. |
| 3 | **IDENTIFIED (pending)** | At least one VERIFIED or CITED load-bearing input, AND at least one load-bearing condition open such that the finding stands only pending it. |
| 2 | **PROVISIONAL** | Core reasoning holds, but at least one load-bearing input is contested or unexamined such that the finding could be materially reshaped. |
| 1 | **OPEN QUESTION** | Insufficient inspected evidence to assert a finding; the artifact raises rather than concludes. |

The rung tests and the §3 cap table state the same thresholds at rung 5 and never conflict; the ceiling is their minimum, so the stricter always governs.

### 2.2 Floor Rule (anti-underreach)

The disposition is stated at the ceiling. Stating a finding below its ceiling is sandbagging, a violation in the opposite direction. A rung below the ceiling is allowed only when the builder names the specific load-bearing input or open condition that bars the higher rung, and that input or condition already appears in the claim map or the conditions list. Otherwise the verifier BREAKs at check 2.

### 2.3 The Risk Matrix

Severity and disposition combine into a risk posture that governs how the finding is handled. Disposition is not lowered or raised by severity; severity governs attention and rigor, disposition governs how strongly stated.

| | S1 Catastrophic | S2 Critical | S3 Marginal | S4 Negligible |
|---|---|---|---|---|
| **rung 1 to 2 (weak)** | HIGHEST PRIORITY: a barely-evidenced catastrophic possibility demands the most inspection, not the least. Escalate to full rigor and hazard-ID (§4.5). | High priority; full rigor. | Standard. | Note and move on. |
| **rung 3 (identified)** | Full rigor (T3+); certifier review mandatory. | Full rigor (T3). | Standard. | Note. |
| **rung 4 to 5 (strong)** | Full rigor (T3+); strength does not reduce the severity-driven scrutiny. | T3 Full (§4.0). | Standard. | Note. |

### 2.4 The Reconciliation Rule

The weakest declared class sets the cap and nothing else is computed from the strongest input. Mixed evidence classes do not by themselves make a finding indeterminate.

1. Compute **R_b** over all declared inputs.
2. Compute **R_c** from the weakest declared class.
3. The **ceiling** is min(R_b, R_c). The disposition is stated at the ceiling (§2.2).
4. **Undecided elements.** R_b may depend on a bright-line element that cannot yet be decided on the present record: whether an open condition changes only magnitude or also whether the finding holds (rung 4 versus 3), or whether it can change the finding in any direction (rung 5 versus 4). Compute the ceiling under each resolution: **ceiling_low** and **ceiling_high**. If they are equal, nothing is indeterminate.
5. If they differ, the finding is **DISPOSITION_INDETERMINATE**. It is stated at ceiling_low, ceiling_high is named, and a `resolution_required` action names the specific inspection that decides the element.
6. An indeterminate finding is never stated above ceiling_low. The certifier may issue CLEARED or CLEARED-WITH-CONDITIONS at ceiling_low only, with `resolution_required` and a `resolution_deadline` no later than `certification_valid_until`.

DISPOSITION_INDETERMINATE is a first-class outcome, not a failure state. It means: the evidence supports the lower rung now, and a named inspection could support the higher one.

---

## 3. The Evidence-Class Ladder and the No-Substitution Rule

Every claim is assigned exactly one class, by the strongest support that actually exists:

| Class | In this class when | Does NOT imply |
|---|---|---|
| **ASSERTED** | Stated without a fixed external referent. | That any source confirms it. |
| **CITED** | Pinned to a specific external source a reader could open. | That the source says exactly this. |
| **VERIFIED** | The cited source was opened and confirmed to contain the claim verbatim or by direct enumeration. | That the downstream conclusion holds. |
| **DERIVED** | Reasoning from named premises, with the chain written out step by step. Its class is the class of its weakest premise, capped at VERIFIED. A derivation with an unstated or unchecked step is ASSERTED. | That the conclusion is more reliable than its weakest premise. |
| **DEMONSTRATED** | A bounded, reproducible artifact was executed and exhibited the claimed behavior under declared conditions. | Production-wide or independent-of-tester validity. |
| **REPRODUCED** | An independent party repeated the bounded procedure and recorded a compatible result. | Validity outside the tested scope. |
| **REPRODUCED-AT-SCALE** | **Runtime or field findings:** independently reproduced 100 or more times, OR over 12 or more months of field use, with a declared measured failure rate at the tested scope. **Static findings:** independently re-derived by at least 3 reviewers of mutually distinct lineage (§1.5), with a declared disagreement record. | Validity outside the tested scope or outside the declared failure-rate bound. |
| **FORMALLY-PROVEN** | Mathematically proven or exhaustively state-explored within a declared formal scope. | Validity outside the formal scope. |

The scale thresholds, including the static definition, are design constants (Appendix B).

**Absence claims.** A claim that something does not appear ("no clause delegates X") is VERIFIED only within a declared search space and method (for example, a full-text search of the document at a stated hash). It says nothing outside that space. Without a declared space and method it is ASSERTED.

**No-Substitution Rule.** A claim may not borrow strength from a class it has not earned. Named source is not CITED; CITED is not VERIFIED; a VERIFIED source fact is not DEMONSTRATED behavior; a named artifact is not DEMONSTRATED until run; DEMONSTRATED is not REPRODUCED until independently repeated; REPRODUCED is not REPRODUCED-AT-SCALE until the scale thresholds are met. A narrative case, however apt, is ASSERTED unless pinned to a source.

**Severity raises the required floor.** For S1 findings, a load-bearing input at REPRODUCED or below cannot support CONFIRMED. S1 confirmation requires REPRODUCED-AT-SCALE or FORMALLY-PROVEN. For S2 and below, the standard mapping applies.

**Evidence class to disposition cap** (DERIVED claims use their inherited class):

| Weakest declared load-bearing class | Max rung (S2 to S4) | Max rung (S1 Catastrophic) |
|---|---|---|
| ASSERTED | 1 | 1 |
| CITED | 2 | 2 |
| VERIFIED | 4 | 3 |
| DEMONSTRATED | 4 | 4 |
| REPRODUCED | 5 | 4 (SUBSTANTIATED; cannot CONFIRM) |
| REPRODUCED-AT-SCALE | 5 | 5 |
| FORMALLY-PROVEN | 5 | 5 |

Rung 5 therefore requires REPRODUCED-or-stronger for S2 to S4, and REPRODUCED-AT-SCALE or FORMALLY-PROVEN for S1. The §2.1 bright-line test states the same thresholds.

---

## 4. The Build Standard (Author-Side Gate)

### 4.0 Severity-Derived Rigor Tiering

Tier is derived from severity (§1.4), not chosen by the author. The mapping is fixed:

| Severity | Derived tier | Mandatory |
|---|---|---|
| S4 Negligible | T1 Triage | Gates A, F |
| S3 Marginal | T2 Standard | Gates A, B, C, D, F |
| S2 Critical | T3 Full | All gates A to H + separated verifier (§5) |
| S1 Catastrophic | T3+ Full + Certifier | All gates + verifier + independent certifier (§5.5) + hazard-ID (§4.5) mandatory |

The author may raise a tier but never lower it below what severity dictates. A dispute about severity is resolved by §1.4's adjudication rule. Under-assessing severity to reduce rigor is R-06 and a Gate F break, independently re-checked by the verifier.

Each gate item is pass/fail; a single fail blocks submission until resolved or the disposition or severity is corrected. Do not negotiate.

### Gate A: Disposition Proportionality (both directions)

1. Declare load-bearing inputs first (§1.1) using the counterfactual test.
2. Record each input's evidence class (§3). The weakest sets R_c.
3. Read conditions and limitations beside the disposition. Any open load-bearing condition bars CONFIRMED and SUBSTANTIATED.
4. Apply the ceiling (§2.1): compute R_b and R_c.
5. Apply the floor (§2.2): confirm the disposition is not below the ceiling without a named barrier.
6. Apply the reconciliation rule (§2.4). If an undecided element makes ceiling_low differ from ceiling_high, mark DISPOSITION_INDETERMINATE and state `resolution_required`.
7. State in one sentence what would make the disposition wrong. If it points to something uninspected, the ceiling is over-ranked.

### Gate B: Claim-Evidence Fidelity and Falsification

8. Assign each claim's evidence class by the support that actually exists. Apply No-Substitution.
9. For every VERIFIED claim, quote or pinpoint-cite the exact source text.
10. Mark structural and interpretive conclusions DERIVED: name the chain and the class of each premise. Mark absence claims with their search space and method.
11. Every load-bearing claim states its falsification condition; none without one may be load-bearing at VERIFIED or above.

### Gate C: Completeness of Load-Bearing Inspection

12. Run the hazard-ID method (§4.5). Enumerate what must be inspected by guide-word decomposition. Mark each item inspected or not inspected; every not-inspected load-bearing item caps the disposition.
13. No load-bearing premise merely assumed; assumed premises are legitimate only if declared and reflected in the rung.

### Gate D: Substitution Checks

14. For "or, failing that, X applies", verify X is the same in kind, not merely adjacent.
15. Apply No-Substitution across the whole artifact.

### Gate E: Route and Staleness

16. Name the paths by which the finding could be defeated; any uninspected load-bearing route caps the disposition.
17. Declare the source version and date; carry an as-of date and staleness caveat where the finding depends on the source not changing.

### Gate F: Severity, Scope, Tier, and Self-Description

18. Declare consequence severity (§1.4) with its consequence chain, before tiering, using the bright-line boundaries and the direction rule.
19. Confirm object class (STATIC, HYBRID or RUNNING; §1.2), derived tier (§4.0), and boundary are stated and proportionate.
20. Name the adjudication authority who will resolve a severity dispute (§1.6).
21. Remove every sentence describing how carefully the review was done, or how reliable the framework or reviewer is. Qualification is shown, never asserted.

### Gate G: Formation Failures

22. Run the §11.6 applicability test for each of the four §11 domains against the object of its declared class. Inspect or scope out explicitly. The disposition may not imply a formation domain was cleared when it was not, nor claim runtime-domain coverage for a static artifact beyond the stated analogue. Rank surfaced formation findings by detection latency (§11.8).

### Gate H: Time-Criticality and Reviewer State

23. **Time-criticality check (§4.6).** If the decision the review informs has a deadline past which inaction causes harm, declare it, name the decision owner, and name the default action that applies if no qualified review completes. Where the stopping rule is available and the certifier invokes it, run the dependency-closed minimum gate set, log what was skipped and why, and mark the disposition TIME-BOUNDED.
24. **Reviewer-state attempt-and-report (§4.7).** Every role completes its own. The reviewer does not attest to not being degraded; the reviewer attempts to identify degrading conditions and reports the attempt. A reflexive "all clear" without attempting is a Gate H break.

### 4.5 Hazard-Identification Method

Completeness of inspection is made reproducible, not left to how clever the reviewer felt. For each finding, apply guide-words to the object under review and record what each surfaces (after HAZOP practice, Appendix B):

- **NO / NOT:** what if this element is entirely absent?
- **MORE / LESS:** what if it is present in excess or deficiency?
- **AS WELL AS:** what unintended thing comes along with it?
- **PART OF:** what if only a fragment operates?
- **REVERSE:** what if it operates backward?
- **OTHER THAN:** what if something entirely different happens?
- **EARLY / LATE / BEFORE / AFTER:** what if timing or sequence is wrong?

For fault-tree-style decomposition on S1 and S2 findings: state the top-level undesired outcome, then decompose downward into the conditions that would have to combine to produce it, until each leaf is either inspected or declared out of scope. Guide-word and fault-tree coverage are recorded in the completeness section; their absence caps the disposition for S1 and S2 findings.

### 4.6 Time-Criticality and the Stopping Rule

A review that delays a necessary decision past the point of safety is itself a hazard. When a decision is time-critical, declare:

- the deadline and the **decision owner** (the party who decides whatever the review concludes);
- the harm of inaction past the deadline, classed per §1.4;
- the harm of the worst finding that imperfect review could miss, classed per §1.4;
- the **default action** that applies if no qualified review completes in time, with the harm of acting and of not acting each stated. It is declared before the decision window opens.

**Availability test.**

1. If the class of the harm of inaction is higher than the class of the harm of a missed finding, the stopping rule is available.
2. If the classes are equal, compute in a single unit chosen by the decision owner: cost of delay = (harm per unit time past deadline) times (time past deadline); cost of imperfect review = (probability of a missed finding) times (harm of that finding). Probability is taken from the Gate C coverage record as a floor, not an estimate, since unknown unknowns are not counted; the certifier states a margin. The rule is available if cost of delay exceeds cost of imperfect review.
3. If the class of the missed-finding harm is higher, the rule is not available. §5.7 applies.

Harms of different classes are never netted against each other in arithmetic.

**When available.** The builder may request the rule; the **certifier decides and records it**, and the verifier checks that at check 14. Run the dependency-closed minimum gate set. B.8 and F.18 always run, since the tier and the ceiling cannot be computed without them. Beyond that: S1 runs A, C, G, H; S2 runs A, C, H; S3 and S4 run A. Mark the disposition TIME-BOUNDED and log every gate skipped.

A TIME-BOUNDED disposition is never CONFIRMED, carries a stated `follow_up_deadline`, and is escalated to the certifier at §5.5 with the follow-up owed. The stopping rule is not an escape hatch: it is invoked only when not deciding is the greater harm, it is logged, and it caps the disposition.

### 4.7 Reviewer-State Attempt-and-Report

The reviewer does not attest to a fact about their internal state, which the framework cannot verify and the reviewer cannot reliably perceive. They attempt to identify degrading conditions, report the attempt, and report the result. **Every role completes the attempt: builder, verifier, certifier and adjudicator.** An attempt is complete if the reviewer answers four questions:

1. Have I been working longer than 4 hours without a break?
2. Do I have a personal, financial, or institutional stake in this outcome?
3. Am I under authority-gradient pressure that would prevent me from reporting a violation?
4. Within my role, is my judgment on any S1 or S2 finding unchecked by any second pass (a second reviewer in my role, or the next role in the sequence), with none scheduled?

**Mapping from answers to outcomes.**

- **No degrading condition found:** all four answers are "no". A valid result, even if the reviewer is in fact degraded; the framework cannot see hidden degradation, only dishonest self-report.
- **Conditions identified:** one or more "yes", each with a named mitigation. Expected mitigations (not exhaustive): Q1, a break or a second pass; Q2, the stake is disclosed and the selecting party re-affirms the selection in writing; Q3, a named reporting channel to a party outside the authority gradient; Q4, a second pass scheduled with a date.
- **Degraded beyond mitigation:** a "yes" with no available mitigation. The role is deferred and escalated to the next role. An unmitigated Q2 disqualifies the reviewer for that artifact.

`state_attempt: not-attempted` is a Gate H break. The records appear in each role's own report (§6, §6.1).

### 4.8 Aggregate-Load Formula

For Domain 2 (Silent Accumulation, §11.2), the aggregate is computed, not eyeballed.

**d_i definition.** d_i is the share of the hazard that item i represents, on a 0 to 1 scale. Shares are additive. It is assigned using this rubric:

| d_i | When |
|---|---|
| 0.0 | The item does not contribute to the hazard. |
| 0.25 | The item contributes a small, independently-recoverable increment. |
| 0.50 | The item contributes a significant, non-independently-recoverable increment. |
| 0.75 | The item contributes a load-bearing share of the hazard on its own. |
| 1.0 | The item alone constitutes the full hazard. |

**Clusters.** Items that share a causal root, historical co-occurrence, or structural dependency overlap in the share of the hazard they represent. An overlapping group is one cluster, counted once at its maximum d_i; this removes double counting. A shared root that is itself a contribution to the hazard is entered as a separate item with its own d_i, so common-mode load is not hidden by clustering. The `correlation_structure` is declared per item. An item whose correlation is UNKNOWN is its own cluster: overlap assumed without evidence would hide load.

**Aggregate formula.**

```
Aggregate_Load = min(1, sum over clusters k of D_k)     where D_k = max d_i in cluster k
```

**Reporting and thresholds.** The rubric moves in steps of 0.25, so the aggregate is a multiple of 0.25 and is reported as one, never as a finer decimal. The threshold at which an accumulation becomes a finding in its own right is set per domain:

| Domain | Threshold | Rationale |
|---|---|---|
| Safety-critical systems | Aggregate_Load 0.50 or more | Safety disciplines routinely treat half-load as a finding. |
| Contractual obligations | Aggregate_Load 0.75 or more | A pattern of individually-valid clauses summing to three quarters of a hazard is a hazard. |
| Regulatory / statutory | Aggregate_Load 0.75 or more | Statutory accumulation tends to be more visible; same default. |
| Other / unspecified | Aggregate_Load 0.75 or more | Default; declared in the artifact's `domain_override` if changed. |

v1.0 listed 0.70 for contractual obligations. With sums on a 0.25 grid no aggregate lies between 0.50 and 0.75, so the two values behaved identically; v1.1 states 0.75.

**Blind assignment.** The builder and the verifier assign d_i values and cluster boundaries independently before comparing (§5.2). A difference of more than one rubric step on any item, or any difference in cluster boundaries that changes whether a threshold is crossed, is a FLAG. The higher aggregate governs provisionally, and the certifier resolves it.

When Aggregate_Load crosses the domain threshold, the accumulation is a finding in its own right, at its own rung and severity.

### 4.9 Traceability Requirements

Every finding on an artifact names a review-failure code from §12.2 (R-01 to R-09, with R-05.1 to R-05.4 for the four formation domains). A finding that cannot be assigned an R-code is presumed unanchored and caps the disposition at PROVISIONAL. The vocabulary is fixed: a finding either fits an existing code or declares `R-NEW: <name>` for consideration in the next version.

The F-codes are a defect register for the framework itself. They are applied when PLIMSOLL or a descendant is reviewed, not to findings on ordinary artifacts.

---

## 5. The Verifier and Certifier Gates (Three-Role Separation)

Three roles, never collapsed: the **builder** writes the artifact; the **verifier** tries to break it; the **certifier**, independent of both by lineage, selection and frame (§1.5), is the only role that may clear it.

**Language unification.** The verifier never clears. The verifier produces one of three verdicts:

- **BREAKS:** the artifact has at least one unresolved break; it cannot proceed to certification.
- **ENDORSES-TO-CERTIFIER:** no unresolved breaks; the verifier hands the artifact to the certifier with a stated endorsement.
- **ENDORSES-WITH-FLAGS:** no breaks, but flags that the certifier must resolve before clearing.

The verifier's verdict never contains the word "clear", "pass", or "approved". Only the certifier issues CLEARED, CLEARED-WITH-CONDITIONS, RETURNED, or TIME-BOUNDED-CLEARED.

### 5.1 Verifier and Certifier Independence

Per §1.5. Each verifier and each certifier produces an independence attestation containing `lineage`, `selected_by`, `frame`, `frame_probe` and `frame_vs_builder`. For S1 and S2, all three axes must be satisfied. For S3, lineage alone suffices. For S4, independence is recommended, not required.

### 5.2 Verifier Posture and the Blind-First Rule

Assume the disposition is over- or under-ranked; every VERIFIED claim CITED at best; every "confirmed" hides an uninspected condition; every "either way" hides a substituted object; every finding is defeatable by an uninspected route; every review checked correctness while ignoring formation; every severity assessment is wrong in some direction; and every complete-looking section may be hollow. Guilty until proven innocent. The verifier ENDORSES, BREAKS, or ENDORSES-WITH-FLAGS; it never rewrites and never clears.

**Blind-first rule.** Before reading the builder's claim map, declared inputs, d_i values or disposition, the verifier derives its own list of load-bearing inputs from the finding statement and the source object, assigns evidence classes, assigns d_i values and cluster boundaries where Domain 2 applies, and computes its own disposition and severity. The certifier does the same before reading the verifier's report. Both derivations are recorded and compared at check 4. For AI reviewers this is the operative defence against common-cause agreement, since a reviewer that reads the builder's reasoning first inherits it.

### 5.3 Verifier Checks (in order)

Sixteen checks. Each produces PASS, BREAK, or FLAG (a flag does not break but must be resolved by the certifier). A verdict follows the checks.

1. **DISPOSITION CEILING:** rung versus min(R_b, R_c) (§2.1). Exceeds the ceiling: BREAK.
2. **DISPOSITION FLOOR:** below the ceiling without a named barrier (sandbagging): BREAK.
3. **RECONCILIATION:** did the builder run §2.4? An undecided element not marked DISPOSITION_INDETERMINATE: BREAK. Marked indeterminate but stated above ceiling_low, or not escalated to the certifier: BREAK.
4. **INPUT DERIVATION AND SUBSTANCE TRACE:** compare the verifier's blind derivation (§5.2) with the builder's declared inputs. An input the verifier derived that the builder omitted, and that changes the weakest class, is a BREAK because it moves the ceiling. Other divergence is a FLAG. Also trace at least one load-bearing claim per §7 section to its source without using the builder's claim map. A section that is fully formed but whose traced claim fails is a BREAK (R-09).
5. **SEVERITY:** is severity assessed with a consequence chain and the bright-line boundaries (§1.4)? The verifier re-assesses independently. No consequence chain, or a class the builder's own chain excludes: BREAK. A reasoned disagreement: FLAG for the certifier, with the higher class governing provisionally if its elements and chain are named.
6. **CONTRADICTION:** do the conditions list something load-bearing that the disposition needs but says is uninspected? BREAK; quote both.
7. **EVIDENCE-CLASS:** each claim's class earned or substituted? Unearned: BREAK. DERIVED claims inherit the weakest premise; an unchecked step makes the claim ASSERTED.
8. **SOURCE-FIDELITY:** independently open every VERIFIED source; a claim that exceeds or is contradicted by its source: BREAK; quote the source.
9. **SUBSTITUTION:** is every "failing that" fallback the same in kind? A weaker one: BREAK.
10. **ROUTE:** name an uninspected defeating path; load-bearing and unreflected: BREAK.
11. **STALENESS:** version and date declared? Undeclared and possible: FLAG.
12. **FORMATION:** §11.6 applicability per domain against object class. Applicable and uninspected while the disposition implies coverage: BREAK. Runtime domain claimed for a static artifact beyond the analogue: BREAK. HYBRID artifact labeled STATIC: BREAK.
13. **HAZARD-ID COMPLETENESS:** for S1 and S2, was §4.5 guide-word and fault-tree decomposition run? Absent: BREAK.
14. **TIER AND TIME:** tier derived from severity, not under-declared? Time-criticality and the stopping rule invoked by the certifier and logged where applicable, with default action and decision owner declared? Violations: BREAK.
15. **REVIEWER-STATE:** was §4.7 run by every role so far, with all four questions answered and the answer-to-outcome mapping applied correctly? `not-attempted` or a misapplied mapping: BREAK. A named condition without a stated mitigation: FLAG.
16. **THREE-AXIS INDEPENDENCE:** did the verifier's own attestation satisfy §5.1 for the finding's severity? Did the certifier's? `lineage: from-builder` on an S1 or S2 finding: BREAK. A frame with no probe result: BREAK. `frame: same-as-builder` on an S1 finding voids the certification.

**Verdict:** BREAKS, ENDORSES-TO-CERTIFIER, or ENDORSES-WITH-FLAGS. Never CLEARS.

**What the verifier cannot do.** The verifier cannot verify that a reviewer honestly answered the four §4.7 questions; it can only verify that answers were given and the mapping applied. An outright dishonest reviewer can pass §4.7. The counter is that the next role sees the same answers and can reject them, the answers are on record, and a dishonest answer is discoverable if a finding later surfaces. This is stronger than self-attestation, and it is not unlimited. It is stated as a limit rather than papered over.

### 5.4 What the Verifier Reports, and What the Certifier Adds

The verifier produces a VERIFIER REPORT (§6) containing sixteen check results, the verdict, the risk-matrix cell, the load-bearing input table, the formation-domain table, the blind-first derivation, the dissent (if any), and the verifier's own §4.7 record. If the verdict is BREAKS, the verifier states the corrected disposition the artifact should carry.

The certifier receives the VERIFIER REPORT and the artifact together, produces a CERTIFICATION REPORT (§6.1), and issues one of:

- **CLEARED:** no breaks stand; the verifier endorsed; the certifier's attestation satisfies §1.5 for the severity; no unresolved flags.
- **CLEARED-WITH-CONDITIONS:** no breaks stand; flags are recorded as conditions the artifact must satisfy after clearance, with deadlines. An indeterminate finding is cleared only here and only at ceiling_low, with its `resolution_required` and `resolution_deadline`.
- **RETURNED:** one or more breaks stand; the artifact must be amended and re-verified.
- **TIME-BOUNDED-CLEARED:** the stopping rule (§4.6) was invoked; the artifact is cleared for the immediate decision, with the named follow-up owed at the stated deadline.

### 5.5 Certifier Independence

The certifier is a third role, independent of builder and verifier, and the only role that issues a final clear. For S1 the certifier satisfies all three axes of §1.5. For S2 the certifier also satisfies lineage, selection **and** frame. Its frame must differ from the builder's. It may coincide with the verifier's frame only if that is recorded and the certifier's frame probe approaches from a different angle than the verifier's. The verifier's attestation never substitutes for the certifier's own.

**S1 escalation rule restated.** If the certifier cannot name a plausible common-cause frame different from the builder's, the certification is void and must be re-run with a different certifier whose frame is genuinely different.

**Adjudicating reviewer.** If the certifier cannot resolve a dispute, it is escalated per §1.6, with the deadlines of §1.7.

### 5.6 Dissent Capture

Where multiple verifiers, or a verifier and the certifier, disagree, the disagreement is recorded as a standing signal, not resolved away into false consensus. A preserved minority dissent travels with the artifact. Sometimes the dissent was right; a framework that forces consensus destroys the one signal that would have caught the miss.

**Custody.** The certifier is the custodian of dissent. Every certification report has a `dissent: <preserved | none | suppressed>` field. `dissent: suppressed` must be justified in the text. A certification report that says `dissent: none` when the verifier report named a dissent is R-07 (verification monoculture: consensus forced and dissent discarded). The enforcement is documentary, not mechanical; a dishonest certifier can still suppress, but the suppression is on record.

### 5.7 Fallback Paths and Loop Termination

| Scenario | Fallback | Resulting status |
|---|---|---|
| S1 or S2, not time-critical, no qualified verifier or certifier available | The review is DEFERRED, with a stated urgency and a deadline for obtaining a qualified reviewer. | Not certified. |
| S2, time-critical, a partially qualified verifier or certifier available | The stopping rule (§4.6) applies; the certifier records the fallback path and names the qualification that was missing. | TIME-BOUNDED-CLEARED with a `qualification_deficiency` flag. |
| S1, time-critical, no qualified verifier or certifier available (or S2, time-critical, none at all) | The review does not certify. The decision owner's pre-declared default action applies. | UNREVIEWED-DEFAULT. Disposition capped at rung 1; follow-up deadline stated. |
| S3 or S4, no qualified reviewer | The builder's review is recorded and labeled UNREVIEWED. | Not certified. |

**Loop termination.** If a finding is RETURNED three times for the same underlying issue, the artifact is escalated to the adjudicating reviewer (§1.6), who must either accept the current state or declare the finding NOT-RESOLVABLE-UNDER-FRAMEWORK and return the artifact to the builder with a requirement to change the framework version. The framework does not guarantee resolution; it guarantees a bounded loop.

### 5.8 Solo and Under-Resourced Operation

Selection independence requires a party other than the builder to select the reviewers. Where none exists (a one-person operation, for example), S1 and S2 artifacts cannot be CLEARED. What such a builder can honestly claim:

- The artifact may carry the status **VERIFIER-ENDORSED-UNCERTIFIED**: the builder plus a lineage-independent verifier (§1.5), blind-first rule applied, no certifier.
- The disposition is capped at rung 3 for S1 and S2.
- The artifact states in its header that it is uncertified and why.

This is a floor on honesty, not a loophole. The status cannot be upgraded without a selecting party other than the builder and a certifier meeting §1.5.

---

## 6. The Verifier Output Schema

The verifier report is machine-readable. Every field below is required.

```
VERIFIER REPORT | PLIMSOLL v1.1.0
artifact:                 <name / id / version>
artifact_hash:            <sha256 of the file as received>
object_class:             STATIC_ARTIFACT | HYBRID | RUNNING_SYSTEM
consequence_severity:     S1 | S2 | S3 | S4
severity_chain:           <consequence chain; bright-line elements met; false-clear class; false-break class>
derived_tier:             T1 | T2 | T3 | T3+  (derived from severity, §4.0)
builder_frame:            <the builder's stated common-cause frame>

# Verifier identity and independence attestation (§5.1)
verifier_identity:        <name or model id>
verifier_developer:       <developing organization or employer>
verifier_lineage:         distinct | adjacent-to-builder | from-builder
verifier_selected_by:     <party name>
verifier_frame:           <one-sentence named common-cause frame>
verifier_frame_probe:     <one specific way the builder frame could make a finding wrong; applied; result>
verifier_frame_vs_builder: same-as-builder | different-from-builder

# Blind-first derivation (§5.2), recorded before reading the builder's inputs
verifier_blind_inputs:    <input | class>
verifier_blind_disposition: <rung>
verifier_blind_severity:  <S1-S4>

# The artifact's claimed disposition
claimed_disposition:      OPEN QUESTION | PROVISIONAL | IDENTIFIED | SUBSTANTIATED | CONFIRMED | DISPOSITION_INDETERMINATE
ceiling_low / ceiling_high: <rungs, if indeterminate; else "n/a">
claimed_severity:         S1 | S2 | S3 | S4
claimed_tier:             T1 | T2 | T3 | T3+

CHECK RESULTS (each: PASS | BREAK | FLAG, with one-line justification)
  1  disposition_ceiling:        <result>
  2  disposition_floor:          <result>
  3  reconciliation:             <result>
  4  input_derivation:          <result>
  5  severity:                   <result>
  6  contradiction:              <result>
  7  evidence_class:             <result>
  8  source_fidelity:            <result>
  9  substitution:               <result>
  10 route:                      <result>
  11 staleness:                  <result>
  12 formation:                  <result>
  13 hazard_id:                  <result>
  14 tier_and_time:              <result>
  15 reviewer_state:             <result>
  16 three_axis_independence:    <result>
VERDICT (computed from checks 1-16): BREAKS | ENDORSES-TO-CERTIFIER | ENDORSES-WITH-FLAGS

RISK-MATRIX CELL:         <severity x rung, per §2.3>   priority: <...>
LOAD-BEARING INPUT TABLE: <input | class | inspected? | caps at?>
FORMATION-DOMAIN TABLE:   <domain | applies? | inspected? | detection-latency rank | finding>
DISSENT (if any):         <preserved minority position>

# Reviewer-state records (§4.7): one block per role completed so far
role:                     builder | verifier
  attempt_status:         complete | not-attempted
  q1_over_4hrs:           yes | no
  q2_stake:               yes | no
  q3_authority_pressure:  yes | no
  q4_unchecked_S1S2:      yes | no
  outcome:                no-condition-found | conditions-identified | degraded-beyond-mitigation
  named_conditions:       <list or "none">
  named_mitigations:      <list or "none">

CORRECTED DISPOSITION (if any BREAK):
  should_be:              <rung>
  should_be_severity:     <S1-S4>
  why:                    <one paragraph>
```

### 6.1 The Certification Report Schema

The certifier appends their report to the verifier's report. It contains:

```
CERTIFICATION REPORT | PLIMSOLL v1.1.0
artifact:                  <name / id / version>
verifier_report_ref:       <artifact_hash of the verifier report>
framework_disposition_at_issue: <PLIMSOLL's own disposition when this certification issues, §9.5>

# Certifier identity and independence attestation (§5.1)
certifier_identity:        <name or model id>
certifier_developer:       <developing organization or employer>
certifier_lineage:         distinct | adjacent-to-builder | from-builder
certifier_selected_by:     <party name>
certifier_frame:           <one-sentence named common-cause frame>
certifier_frame_probe:     <a probe from a different angle than the verifier's; applied; result>
certifier_frame_vs_builder: same-as-builder | different-from-builder
certifier_blind_derivation: <inputs, disposition, severity, recorded before reading the verifier report>

# Reviewer-state record (§4.7)
  attempt_status / q1 / q2 / q3 / q4 / outcome / named_conditions / named_mitigations

# Resolution of verifier flags
flags_resolved:            <list of flags with resolution>
flags_outstanding:         <list or "none">

# Dissent custody (§5.6)
dissent:                   preserved | none | suppressed
if_suppressed_reason:      <text or "N/A">

# Certification decision
certification:             CLEARED | CLEARED-WITH-CONDITIONS | RETURNED | TIME-BOUNDED-CLEARED
if_conditions:             <list of conditions and deadlines>
if_indeterminate:          resolution_required: <inspection>; resolution_deadline: <date>
if_time_bounded:           follow_up_deadline: <date>

# Fallback (§5.7)
fallback_path_invoked:     yes | no
if_yes_reason:             <text or "N/A">
qualification_deficiency:  <flag name or "none">

# Lifecycle (§9)
monitor_owner:             <party who watches pinned sources for change>
certification_valid_until: <ISO date>
decay_triggers:            <list of conditions that will invalidate>
```

The certifier's signature (or, in AI sessions, the model id and session hash) and the certification date are the final fields. The verifier never signs a clearance; only the certifier does.

---

## 7. The Artifact Output Contract

Disposition comes last. The ordering below is not stylistic: it forces the writer to build from evidence upward and arrive at the disposition only after the input structure is fixed.

| Section | Contains |
|---|---|
| Object class + severity + tier | STATIC, HYBRID or RUNNING; S1 to S4 with consequence chain; derived tier |
| Builder frame | The one-sentence common-cause frame the builder works within (§1.5) |
| Fixed source object | Versioned, dated, pinned sources |
| Scope + boundary | In and out, correctness versus formation, as-of date, time-criticality, decision owner and default action if time-critical |
| Declared load-bearing inputs | Each input, declared before disposition (§1.1) |
| Claim map | Each claim: evidence class, TEXT or SYSTEM label (HYBRID), load-bearing flag, falsification condition |
| Governing provisions | Pinpoint-cited; quoted where VERIFIED |
| Evidence classification | Class justification per claim (§3), including premises and chain for DERIVED claims and search space for absence claims |
| Hazard-ID record | Guide-word and fault-tree coverage (§4.5) |
| Aggregate-Load record | d_i values, correlation structure, threshold (§4.8) |
| Contrary material | Counters weighed and dispositioned |
| Route inventory | Defeating paths; inspected versus not |
| Formation inventory | Four §11 domains: applies? inspected? detection-latency rank |
| Load-bearing conditions | Inspected versus not inspected |
| Reviewer-state record | §4.7 attempt-and-report answers for each role to date |
| Review failure codes | Each finding assigned an R-code from §12.2 |
| Finding | Stated at true strength; risk-matrix cell (§2.3) |
| Limitations | Boundaries; staleness; correctness-only if applicable; time-bounded if applicable |
| Disposition | Rung, chosen last, at the ceiling, with severity and as-of date |
| Verification status | Required level, actual level, certifier identity (if any); VERIFIER-ENDORSED-UNCERTIFIED where §5.8 applies |
| Expiry | `certification_valid_until` and `monitor_owner` per §9 |

An artifact that presents its disposition before its load-bearing inputs is not a PLIMSOLL artifact, even if it claims to be one.

---

## 8. Self-Application

The framework applied to itself, using its own rules. This is a v1.1 re-grade; v1.0's self-application graded its own inputs above what §3 allows (F-28).

**Object class:** STATIC ARTIFACT. It specifies a review process and does not itself act. Domains 3 and 4 apply in static analogue.

**Consequence severity: S1 Catastrophic.** A review framework's severity is the highest severity of the artifacts it is permitted to clear. PLIMSOLL is permitted to clear S1 artifacts. Under §1.4:

- (a) A false clear issued under PLIMSOLL could contribute to loss of life or permanent loss of a fundamental right: met.
- (b) That harm is not recoverable within the cleared artifact's own lifecycle by any mechanism the artifact provides: met.
- Direction rule: the framework has no declared decision deadline, so the false-break class is S3 or lower. The false-clear class, S1, governs.
- Consequence chain: defect in PLIMSOLL, then a defective S1 certification, then reliance on that certification, then irrecoverable harm.

**Derived tier:** T3+.

**Finding:** "This framework mitigates the nine review-failure classes of §0 in structural review artifacts." (v1.0 said "prevents". That was stronger than any input supports.)

**Declared load-bearing inputs (before disposition):**

- (a) Both-directions proportionality, ceiling and floor, is sound.
- (b) Two-ladder separation, with the §2.4 combination rule, is correct.
- (c) Declared-inputs-first, with blind-first derivation, breaks the circularity.
- (d) Severity orthogonal to disposition is the correct safety axis.
- (e) Three-role separation removes single-point clearance.
- (f) Three-axis independence defends against common-cause failure.
- (g) The formation domains are correctly typed by object class (STATIC, HYBRID, RUNNING).
- (h) The no-lie gaming routes found in the v1.0 review are closed by the v1.1 rules (§5.2, §4.8, §9.1).

**Evidence class of each:** all eight are design arguments from the rules in this document, with no external source, no executed artifact and no independent repetition. Each is ASSERTED. (A DERIVED claim inherits its weakest premise, and the premises are design choices.)

Material that does not raise any class:

- The §0 design case is an anecdote with no pinned source: ASSERTED.
- The v1.0 red team found defects by opening the document, so the claim "v1.0 contained internal contradictions" is VERIFIED. That claim is not an input to the finding above. It shows v1.0 needed repair; it does not show v1.1 works. The review was also one AI reviewer without selection or lineage independence.

**Weakest declared load-bearing class:** ASSERTED.

**Ceiling computed.** R_c = rung 1 (ASSERTED, S1). R_b = rung 1 or 2; no declared input is CITED or VERIFIED, so rung 3 is not reachable. Ceiling = rung 1. No bright-line element is undecided, so ceiling_low equals ceiling_high and nothing is indeterminate.

**Disposition: OPEN QUESTION (rung 1), severity S1 Catastrophic.** The framework does not clear itself and cannot. Under §9.5, certifications issued under it carry `framework_disposition_at_issue: OPEN QUESTION (rung 1)`, and a relier must declare whether they accept that.

**What would raise it.** Weakest input to CITED: pin the named standards and sources (Appendix B), giving rung 2. Beyond that, S1 caps rung 3 at VERIFIED, rung 4 at DEMONSTRATED, and rung 5 at REPRODUCED-AT-SCALE or FORMALLY-PROVEN. The practical route: run PLIMSOLL end to end on at least one real S2 artifact with a lineage- and selection-independent verifier and certifier (DEMONSTRATED for (a), (b), (e), (f), (g)); then have independent parties repeat it (REPRODUCED).

**Formation domains on itself:**

- **Standing-to-form:** the framework presents itself as a clearing authority. The `framework_disposition_at_issue` field and §9.5 stop it from being relied on beyond its own disposition.
- **Silent accumulation:** gate-count creep remains the long-latency risk. v1.1 adds a verifier check (input derivation), a section (§5.8), a second code register, and two appendices, and removes none. Severity-derived tiering still limits how many artifacts run T3+. The §4.8 aggregate on the framework's own clause structure has not been computed; it requires a blind second d_i assignment that has not been done.
- **Refusal (static analogue):** RETURNED, BREAKS, DISPOSITION_INDETERMINATE, ADJUDICATION-EXPIRED, UNREVIEWED-DEFAULT and VERIFIER-ENDORSED-UNCERTIFIED record what the framework declines to clear.
- **Replay (static analogue):** the fixed schema against a fixed version is re-derivable, and Appendix A maps each v1.0 finding to the v1.1 clause that answers it, so the repair itself can be re-derived.

**Detection-latency ranking on itself:** silent accumulation (Domain 2) has long latency and is prioritized.

**What this section proves and what it does not.** It shows PLIMSOLL v1.1.0 applying its own rules to itself, with its inputs graded by §3. It does not show the rules are correct; that requires independent review, which the framework cannot provide to itself.

---

## 9. Versioning, Hazard Configuration, and Lifecycle Controls

The framework's own validity depends on the artifact's lifecycle being managed.

### 9.1 Versioning

- Every artifact carries one title, version, date, disposition, as-of date, object class, severity, tier.
- New evidence amends by version increment, never silent edit; prior versions and dispositions remain on record.
- A disposition may not rise without naming the load-bearing input whose class improved; it may not fall without naming what was found unsound.
- **Reclassification record.** Removing, narrowing, or downgrading a load-bearing input between versions is a recorded change with a stated reason. An unrecorded change in the declared input list is an R-09 signal, and the verifier compares versions at check 4.

### 9.2 Hazard Configuration

Track not only the finding but the hazard it addresses. When a source changes, ask both "is my finding stale" and "did the hazard mutate". A finding can stay valid while the hazard beneath it changes shape; the safety case, not just the review, is under configuration control.

### 9.3 Certification Expiry

Every certification carries a `certification_valid_until` field. Default expiry durations are design choices, revisable (Appendix B):

| Severity | Default expiry |
|---|---|
| S4 | No expiry (immaterial) |
| S3 | 24 months |
| S2 | 12 months |
| S1 | 6 months |

The certifier may shorten the default without justification. Lengthening it requires a builder petition showing the artifact's operating environment has not changed, and a written justification from the certifier; both are on record. An artifact whose certification has expired is EXPIRED and cannot be relied upon as a cleared review until re-certified.

### 9.4 Revocation Triggers and Review Status

A certification is automatically void (not merely expired) when:

- **Source change:** a pinned source the finding depends on materially changes.
- **Hazard mutation:** the hazard configuration (§9.2) changes shape in a way that invalidates the finding's assumptions.
- **Confirmed post-certification defect:** a defect the certification should have caught is confirmed under the process below.

**Post-certification defect process.** Any party may submit a defect claim. To be accepted it must (a) name the specific certified finding, (b) show the clause, fact or source that exposes the defect, and (c) support that showing at VERIFIED or stronger (the source opened). An accepted claim places the certification **UNDER-REVIEW**. For S1 and S2, reliance is suspended while it is under review; for S3 and S4 it continues. The certifier resolves the claim within the §1.7 deadline for that severity: a confirmed defect voids the certification, an unconfirmed one is recorded and the certification resumes. A claim that fails (a) to (c) is recorded and does not change status.

**Framework retirement is not a revocation trigger.** It changes status under §9.5 and does not void anything.

### 9.5 Framework Retirement and Propagation

When a PLIMSOLL version is retired, every artifact certified under it carries the status CERTIFIED-UNDER-RETIRED-FRAMEWORK. This is not EXPIRED, REVOKED or CLEARED. A relier must declare whether they accept it; if they do not, the artifact must be re-certified under the new version.

**Framework disposition at issue.** Every certification records the framework's own disposition on the day it issues (`framework_disposition_at_issue`). While that disposition is below rung 4, the certification states it, and a relier must declare whether they accept it on the same terms as above. A certification cannot be more reliable than the framework it was issued under.

### 9.6 Follow-Up Deadline Enforcement

A TIME-BOUNDED certification (§4.6) carries a stated `follow_up_deadline`. At the deadline:

- If the follow-up review has been completed and certified, the status moves from TIME-BOUNDED-CLEARED to CLEARED (or another final status).
- If not, the status reverts to TIME-BOUNDED-EXPIRED, which behaves like EXPIRED. The artifact must be re-reviewed before further reliance.

There is no grace period. The deadline was declared when the stopping rule was invoked.

### 9.7 Source Monitoring

The builder owns monitoring of every pinned source for change and notifies the certifier when one changes. The certifier records the `monitor_owner` in the certification report. A source-change trigger with no named owner is a defect in the certification, found at check 11.

---

## 10. The One-Line Test

Before any artifact ships, answer four questions:

1. **Ceiling:** "Is my conclusion no stronger than the weakest thing it depends on?"
2. **Floor:** "Is my conclusion as strong as the evidence supports, or did I sandbag it?"
3. **Severity:** "How bad is it if I am wrong, did I set the class neither too low nor too high, and did I give the weak-evidence, catastrophic possibility the most attention, not the least?"
4. **Formation:** "Did I check whether this thing is correct, or also whether it should have formed at all, and for the right object class?"

A conclusion stronger than its weakest dependency fails. A conclusion weaker than its evidence fails. A review that spends equal rigor on the trivial and the catastrophic fails. A review that swept the floor and left the corners fails. A review run by one exhausted person under deadline on a life-and-death artifact, with no second check, is not a review; it is a hazard wearing a review's clothes. A conclusion stated at the wrong rung because an undecided element was hidden rather than marked DISPOSITION_INDETERMINATE fails as surely as a conclusion stated too strongly.

---

## 11. The Formation-Failure Domains

Four failure classes a correctness-only review does not catch. Shared property: each individual item passes; the failure is visible only in what forms, accumulates, goes unproven, or cannot be re-checked.

### 11.1 Domain 1: Standing-to-Form (R-05.1) · STATIC, HYBRID and RUNNING

**What it is.** Reviews inspect a formed object and ask whether it is correct; they rarely ask whether it had standing to form. An obligation can be perfectly drafted and still be one that should never have been created.

**Question.** Should this have been allowed to form? Does its formation create a binding, duty, reliance, or consequence that some party must carry without the standing, capacity, or authority to do so?

**Worked instance.** A contract correctly delegated a biometric consent-and-deletion duty to a provider whose intake instruments were never built to discharge it. Correctness review passes; standing-to-form catches it.

**Disposition consequence.** If the object can create a consequence and standing-to-form was not examined, the finding is at most a correctness finding, scoped as such.

### 11.2 Domain 2: Silent Accumulation (R-05.2) · STATIC, HYBRID and RUNNING

**What it is.** One valid item is survivable; a pattern of individually-valid items can accumulate into an unauthorized, unenforceable, or catastrophic aggregate invisible to any single-item review.

**Question.** If every item is individually valid, what do they sum to? Does the aggregate cross a threshold no single item crosses?

**Aggregation instrument (§4.8).** Aggregate_Load = min(1, sum over clusters of D_k), with additive d_i shares on a 0 to 1 rubric, clusters counted once at their maximum, shared roots entered as their own items, and the domain threshold set per §4.8. Unknown correlation is not assumed away: an item with UNKNOWN correlation is its own cluster.

**Distinction from harm-chains.** Harm-chains catch compliant steps summing to harm; silent accumulation catches valid items summing to unauthorized or unmanageable formation, harmful or not.

### 11.3 Domain 3: Refusal-Provability (R-05.3) · RUNNING SYSTEM, and HYBRID for SYSTEM claims (static analogue §11.5)

**What it is.** A system can prove what happened: records, receipts, provenance. That is not proving what was correctly prevented. A receipt that an event occurred is not a receipt that an invalid event was stopped.

**Question.** Can this system prove a refusal: a preserved object showing an invalid movement was attempted, which condition failed, and that it correctly did not bind? Or can it only prove what occurred, leaving every correct prevention invisible?

**Disposition consequence.** A finding that audit or provenance is sound may not extend to "safe" or "complete" unless refusal-provability was examined. Proof of occurrence is not proof of prevention.

### 11.4 Domain 4: Replayability (R-05.4) · RUNNING SYSTEM, and HYBRID for SYSTEM claims (static analogue §11.5)

**What it is.** A finding is defensible only if it can be re-run. Same-condition replay proves correctness at the time; changed-condition replay shows how it would differ now without corrupting the original record.

**Reproduce versus replay.** Replay is re-executing the same run under recorded conditions (a system property). Reproduction is independent re-derivation from scratch (the REPRODUCED class). Replay is not a precondition for reproduction.

**Relationship to staleness (Gate E).** Staleness declares a finding could drift; replay or re-derivation proves whether it did.

**Disposition consequence.** A finding neither replayable (system) nor independently re-derivable (static) cannot exceed SUBSTANTIATED on "checked once".

### 11.5 Static Analogues for Domains 3 and 4

- **Refusal-provability, static analogue.** Does the artifact record what it excludes or declines, not only what it asserts? Weaker than a runtime refusal receipt; label it as such.
- **Replayability, static analogue.** Can the finding be independently re-derived from fixed, versioned sources (reproduction, not replay)? Maps to the REPRODUCED class.

### 11.6 Applicability Test

- **Domain 1** applies iff the object can create, delegate, or trigger a binding, duty, reliance, or consequence; inert information does not.
- **Domain 2** applies iff the object is one of a class of similar items or contains multiple items that could aggregate; a singular standalone object does not.
- **Domain 3** applies directly iff RUNNING SYSTEM, or HYBRID for SYSTEM-labeled claims; static analogue iff the artifact could document exclusions.
- **Domain 4** applies directly iff RUNNING SYSTEM, or HYBRID for SYSTEM-labeled claims; static analogue iff the finding rests on re-derivable sources.

Answered in the Formation Inventory with a stated reason. The verifier independently re-runs the test; an author's "does not apply" that the verifier finds applies is a BREAK.

### 11.7 Provenance

These four domains were informed by studying the pre-effect and consequence-formation frame in adjacent high-consequence systems work and re-expressed in domain-neutral review language. They are four failure classes this framework finds useful and does not claim to have originated. No external framework's terminology is adopted.

### 11.8 Detection-Latency Ranking

Formation findings are ranked not only by severity but by detection latency: the time between when the failure becomes inevitable and when it becomes observable. A catastrophic failure that is instantly observable is more survivable than a moderate one silent for years. When multiple formation findings surface, sweep the longest-latency corner first. Silent accumulation (Domain 2) and standing-to-form (Domain 1) are both long-latency by nature and are prioritized over faster-surfacing defects of equal severity.

---

## 12. Glossary, Codes, Versioning and Name

### 12.1 Defined Terms

| Term | Definition |
|---|---|
| ceiling | The lower of R_b and R_c (§2.1). The rung at which a finding is stated. |
| R_b | Highest rung whose bright-line test is YES over all declared load-bearing inputs. |
| R_c | Evidence cap for the weakest declared load-bearing class at the declared severity (§3). |
| DISPOSITION_INDETERMINATE | State where an undecided bright-line element makes ceiling_low differ from ceiling_high (§2.4). Stated at ceiling_low; clearable only there. |
| ADJUDICATION-EXPIRED | An adjudication deadline was missed (§1.7); artifact returned to builder. |
| CERTIFIED-UNDER-RETIRED-FRAMEWORK | Status carried by artifacts certified under a retired PLIMSOLL version (§9.5). Not CLEARED; requires relier acceptance or re-certification. |
| TIME-BOUNDED-CLEARED | Certification issued under §4.6's stopping rule; carries a follow-up deadline. |
| TIME-BOUNDED-EXPIRED | Follow-up deadline missed; behaves as EXPIRED (§9.6). |
| UNREVIEWED-DEFAULT | S1 time-critical decision with no qualified reviewer, taken under the decision owner's pre-declared default action; not certified; rung capped at 1 (§5.7). |
| VERIFIER-ENDORSED-UNCERTIFIED | Status for artifacts that cannot obtain an independent selecting party; rung capped at 3 for S1 and S2 (§5.8). |
| UNDER-REVIEW | Status of a certification while an accepted post-certification defect claim is being resolved (§9.4). |
| HYBRID | Object class for an artifact that specifies, governs or authorizes a running system (§1.2). |
| DERIVED | Evidence class for reasoning from named premises; inherits its weakest premise (§3). |
| frame | A plausible common-cause mental model that could make both the builder and the verifier or certifier wrong at the same time. |
| frame probe | One specific way the builder's frame could make a finding wrong, applied to the artifact with the result recorded (§1.5). |
| blind-first rule | A reviewer derives inputs, classes, disposition and severity before reading the prior role's reasoning (§5.2). |
| decision owner | The party who decides a time-critical question whatever the review concludes (§4.6). |
| verifier_selected_by | Party who chose the verifier. Must be distinct from the builder for S1 and S2. |
| certifier_selected_by | Party who chose the certifier. Must be distinct from the builder for S1 and S2. |
| R-code | Review-failure class applied to findings on artifacts (§12.2). |
| F-code | Defect-register entry for the framework itself (§12.3). |

### 12.2 Review-Failure Codes (R-codes)

Every finding on an artifact names an R-code (§4.9). Several may apply; name the primary and list the others.

| Code | Review failure | Where it is defended |
|---|---|---|
| R-01 | Disposition overreach | §2.1, §2.4, check 1 |
| R-02 | Disposition under-reach | §2.2, check 2 |
| R-03 | Evidence-class substitution | §3, checks 7 and 9 |
| R-04 | Defeat by unexamined route or staleness | Gate E, checks 10 and 11 |
| R-05 | Formation-blindness | §11, check 12 |
| R-05.1 | Standing-to-form not examined | §11.1 |
| R-05.2 | Silent accumulation not examined | §11.2, §4.8 |
| R-05.3 | Refusal-provability not examined | §11.3 |
| R-05.4 | Replayability not examined | §11.4 |
| R-06 | Severity-blindness or mis-assessment (either direction) | §1.4, check 5 |
| R-07 | Verification monoculture; forced consensus; dissent suppressed | §1.5, §5.5, §5.6, check 16 |
| R-08 | Review-as-hazard; degraded reviewer | §4.6, §4.7, checks 14 and 15 |
| R-09 | Format-compliance theater | §5.2, check 4 |

### 12.3 Framework Defect Register (F-codes)

These describe defects in the framework itself and its descendants, not findings on ordinary artifacts. A review of PLIMSOLL or a successor names the F-code a defect falls under. The register is open; it carries no count. A defect that fits none declares `F-NEW: <name>`.

| Code | Framework defect | Defence |
|---|---|---|
| F-01 | Disposition overreach: a framework's own disposition exceeds its evidence. | §8 applies the framework to itself with inputs graded by §3; §2.4 makes indeterminate states first-class. |
| F-02 | Severity builder-declared without a rubric; under-assessment reduces required rigor. | §1.4 bright-line boundaries and consequence chain; §1.6 adjudication; check 5; §4.0 severity-derived tiering. |
| F-03 | Independence defined as "fresh context" only; common-cause failure survives. | §1.5 three-axis independence; §5.1 tier requirements; §5.5 certifier escalation. |
| F-04 | d_i and domain threshold undefined; aggregate formula inoperable. | §4.8 formal definitions and threshold table. |
| F-05 | Ceiling bright-line test conflicts with the evidence-class cap. | §2.1 takes the minimum; §2.4; §3 fixed cap table. |
| F-06 | Self-attestation theater: the reviewer attests to facts they cannot perceive. | §4.7 attempt-and-report; check 15; §5.3 states the residual limit. |
| F-07 | No lifecycle controls: no expiry, revocation, follow-up deadline, retirement propagation, or dissent custody. | §5.6; §9. |
| F-08 | Cost-of-delay method undefined; stopping rule inoperable. | §4.6. |
| F-09 | Evidence classes without thresholds. | §3 scale thresholds; Appendix B registers them as uncalibrated. |
| F-10 | No fallback when no qualified reviewer is available; no loop termination. | §5.7. |
| F-11 | Risk-matrix cell ambiguous against the derived-tier table. | §2.3 cells state the tier explicitly. |
| F-12 | Referenced codes or terms never defined. | §12.1; §12.2; §12.3; §4.9. |
| F-13 | Role-language residue: prose says one thing, mechanical rules another. | §5 opening language; verdict step is separate from the numbered checks. |
| F-14 | Under-assessing severity to reduce rigor (the motive behind F-02). | §4.0; check 5. |
| F-15 | Reconciliation rule derives a floor from the strongest input, so mixed evidence classes fire the indeterminate state. | §2.2, §2.4: the weakest class sets the cap and nothing is computed from the strongest. |
| F-16 | Reasoning and absence claims have no evidence class, so interpretive findings cap at rung 1. | §3 DERIVED class and absence rule; Gate B.10. |
| F-17 | Rung 5 test and the evidence cap table state different thresholds. | §2.1 and §3 state the same thresholds. |
| F-18 | Failure-code vocabulary written for frameworks is applied to artifact findings. | §4.9; §12.2 and §12.3 split the registers. |
| F-19 | Unknown correlation handled anti-conservatively; aggregation mixes additive and probabilistic semantics. | §4.8. |
| F-20 | Stopping rule skips gates its own minimum set depends on; S1 time-critical no-reviewer case undefined; interested party invokes it. | §4.6; §5.7. |
| F-21 | AI lineage satisfiable by deployment alone. | §1.5; §5.2 blind-first rule. |
| F-22 | Builder frame never recorded; frame claim unfalsifiable; certifier exempt from frame independence at S2. | §1.5 frame probe; §5.5; §7. |
| F-23 | Adjudicator unconstrained; adjudication expiry hands the decision back to the builder. | §1.6; §1.7. |
| F-24 | Severity ratchet with no over-assessment control; contradictory dispute flow; self-severity argued below the bright line. | §1.4; check 5; §8. |
| F-25 | Reviewer-state records for the builder only; no mapping from answers to outcomes. | §4.7; §6; §6.1. |
| F-26 | Lifecycle contradictions; unbounded post-certification voiding; unowned source monitoring. | §9.4; §9.5; §9.7. |
| F-27 | Builder discretion over input declaration and cluster assignment, unaudited. | §1.1; §4.8; §5.2; §9.1; check 4. |
| F-28 | Self-application grades its own inputs above the evidence. | §8 re-graded under §3. |
| F-29 | No honest status for builders who cannot obtain an independent selecting party. | §5.8. |
| F-30 | HYBRID artifacts scoped as STATIC, shrinking the runtime domains. | §1.2; §11.6; check 12. |
| F-31 | Drafting residue: stated counts, cross-references and check numbering that drift from the text. | No counts stated; cross-reference audit recorded in Appendix A. |
| F-32 | Uncalibrated constants and uncited provenance. | Appendix B registers each constant and each external reference with its status. |

### 12.4 Versioning

PLIMSOLL versions are sequential. Every version carries a declared self-disposition (§8). Prior versions are retired by the mechanism in §9.5. Artifacts certified under a retired version carry CERTIFIED-UNDER-RETIRED-FRAMEWORK until re-certified.

### 12.5 Name, and Retired Frameworks

**Name.** The load line, known in Britain as the Plimsoll line, marks how deep a merchant ship may be loaded. It is named for Samuel Plimsoll, who campaigned against overloaded ships. The Merchant Shipping Act 1876 made load lines compulsory but left owners to decide where the line was painted; later law fixed the position, using data from Lloyd's Register surveyors, and separate marks later covered different seasons and waters. The parallels to this framework are intended: a conclusion may not be loaded deeper than its evidence can carry (the ceiling); the safe limit depends on conditions (severity-derived rigor); and the party being checked must not place the mark (selection independence). Sources are listed in Appendix B and are CITED, not VERIFIED, for this document; later law is dated 1890 or 1894 depending on the source.

**Retired frameworks.** PLIMSOLL v1.1.0 supersedes PROPORTION v1.0.0, which is retired by the mechanism in §9.5. Artifacts certified under PROPORTION v1.0.0 carry CERTIFIED-UNDER-RETIRED-FRAMEWORK. No other framework is described or retired here.

---

## Self-Disposition (restated at close)

> **OPEN QUESTION (rung 1), severity S1 Catastrophic.** Not independently reviewed. Cannot self-certify. Every certification issued under PLIMSOLL v1.1.0 carries this disposition until it changes.

**Declared limits (mirrored from §8):**

- Not independently reviewed. The v1.1 repairs have not been run on a real artifact.
- Three-axis independence is documentary. The blind-first rule is the operative control, and it can be verified only through recorded divergence.
- The reconciliation rule now resolves ordinary mixed evidence; DISPOSITION_INDETERMINATE is reserved for undecided bright-line elements and still requires an inspection to resolve.
- The cost-of-delay method requires probability estimates the framework does not provide; they come from the decision owner and are treated as a floor.
- The Aggregate-Load rubric assigns d_i by reviewer judgment. A blind second assignment catches only disagreement between reviewers, and reviewers can share priors.
- The static definition of REPRODUCED-AT-SCALE (three independent reviewers) and every other constant in Appendix B are design choices, not calibrated values.
- R-code assignment is a discipline, not a mechanical check.

---

## Appendix A. Change Log: PROPORTION v1.0.0 to PLIMSOLL v1.1.0

Each row maps a red team finding on v1.0.0 to the v1.1 clause that answers it. "Finding" numbers refer to the v1.0.0 red team report.

| Finding | v1.0.0 defect | v1.1 answer |
|---|---|---|
| 1 | Reconciliation fired on ordinary mixed evidence (floor from strongest input) | §2.2, §2.4: weakest class sets the cap; indeterminate only for undecided elements; clearable at ceiling_low |
| 2 | Self-disposition graded its own inputs DEMONSTRATED | §8 re-graded: all inputs ASSERTED; disposition OPEN QUESTION, rung 1 |
| 3 | No evidence class for reasoning or absence | §3 DERIVED class and absence rule; Gate B.10 |
| 4 | Rung 5 test and cap table disagreed; S1 static findings could never confirm | §2.1, §3 state the same thresholds; static REPRODUCED-AT-SCALE defined |
| 5 | F-codes (framework defects) applied to artifact findings | §4.9; §12.2 R-codes and §12.3 F-codes |
| 6 | "Conservative" rule for unknown correlation was the least conservative; mixed semantics | §4.8: additive shares, unknown correlation is its own cluster, shared roots entered as items, reported on the 0.25 grid |
| 7 | Stopping rule skipped gates it depended on; S1 time-critical gap; interested party invoked it | §4.6; §5.7 rows 3 and 4; certifier decides; severity classes compared before any arithmetic |
| 8 | AI lineage satisfiable by deployment alone | §1.5 "AND" test; §5.2 blind-first rule |
| 9 | Builder frame never recorded; S2 certifier frame exemption | §1.5 frame probe; §5.5; §7 `builder_frame` |
| 10 | Adjudicator unconstrained; expiry returned the decision to the builder | §1.6 independence and veto; §1.7 default action |
| 11 | Severity ratchet; BREAK versus certifier contradiction; self-severity below bright line | §1.4 direction rule, consequence chain, FLAG for reasoned disagreement; §8 rewritten |
| 12 | Reviewer-state record for builder only; no outcome mapping | §4.7 all roles and mapping; §6, §6.1 |
| 13 | Retirement void versus status; any party could void; §9.3 sentence; unowned monitoring | §9.3, §9.4, §9.5, §9.7 |
| 14 | Input declaration discretion | §1.1; §5.2; check 4; §9.1 reclassification record |
| 15 | Escape from INDETERMINATE by weakening evidence | §2.4 (no longer triggered by mixed evidence); §9.1 |
| 16 | d_i and cluster choice discretion | §4.8 blind assignment |
| 17 | Format-compliance theater | R-09; §5.2; check 4 substance trace |
| 18 | Solo operation could never clear S1 | §5.8 |
| Part 4 | Count of failure modes; F-07 cross-reference; "sixteen checks" included the verdict; S4 independence wording | No counts stated; §5.6 cites R-07; sixteen real checks plus a verdict step; §1.5 and §5.1 both say recommended |
| Part 4 | Gate F.21 versus self-descriptions of honesty | §8 and the close use neutral statements; F.21 extended to the framework |
| Part 4 | Uncalibrated constants; uncited provenance | Appendix B |
| Part 4 | No HYBRID object class | §1.2; §11.6; check 12 |

**Cross-reference audit (v1.1).** Check 4 (input derivation) was inserted, so the former severity check moved from 4 to 5, contradiction from 5 to 6, evidence-class from 6 to 7, and so on through reviewer-state (14 to 15) and independence (15 to 16). The references in §1.4, §1.6, §4.0, §4.6, §4.7, §12.2 and §12.3 use the new numbers. A future version that renumbers checks must repeat this audit.

---

## Appendix B. Design Constants and External References

### B.1 Design constants register

Every number below is a design choice. None is calibrated against outcome data. A constant may be changed only by a version increment (§9.1).

| Constant | Value | Where used | Status |
|---|---|---|---|
| Break threshold in reviewer-state Q1 | 4 hours | §4.7 | Design choice, uncalibrated |
| REPRODUCED-AT-SCALE, runtime or field | 100 or more reproductions, or 12 or more months | §3 | Design choice, uncalibrated |
| REPRODUCED-AT-SCALE, static | 3 independent reviewers of distinct lineage | §3 | New in v1.1, design choice, uncalibrated |
| Aggregate-Load thresholds | 0.50 safety-critical; 0.75 contractual, regulatory, other | §4.8 | Design choice; 0.70 contractual in v1.0 collapsed to 0.75 on the 0.25 grid |
| d_i rubric steps | 0.0, 0.25, 0.50, 0.75, 1.0 | §4.8 | Design choice |
| Adjudication deadlines | 24 hours (S1), 7 days (S2) | §1.7 | Design choice, uncalibrated |
| Default certification expiry | 6, 12, 24 months for S1, S2, S3; none for S4 | §9.3 | Design choice, revisable |
| Severity-bound solo cap | Rung 3 for S1 and S2 | §5.8 | New in v1.1, design choice |

### B.2 External references

All are CITED, not VERIFIED, for the purposes of this document. The author of this version has not re-opened them.

- **HAZOP.** The guide-word method of §4.5 follows hazard and operability study practice; see IEC 61882.
- **Fault tree analysis.** The decomposition in §4.5 follows fault tree practice; see IEC 61025.
- **Load line history (§12.5).** Royal Museums Greenwich, "Samuel Plimsoll and ship safety"; Lloyd's Register Foundation Heritage Centre, "What is the Plimsoll line"; and a Lloyd's Register Foundation account of the Plimsoll line's 200th-anniversary history. These sources disagree on whether the position of the line was fixed by law in 1890 or 1894.

---

*End of PLIMSOLL v1.1.0.*
