# LEGAL v3.1

**Legal Epistemic Adversarial Review**

*A Formalized Framework for Attacking Documents Using Litigation, Cross-Examination, and Evidentiary Standards*

Architect: Sheldon K. Salmon, Red-Team Frameworks Designer (see §8 Bias Register for the standing this title carries within the document itself)
Version: 3.1
Status: M-NASCENT
Supersedes: LEGAL v3.0
Deployment Status: PROVISIONAL, pending validation runs against real documents (see §9); §9 Target 5 (self-application) is now complete — see §13
Pipeline Allocation: Workshop 7 (Gauntlet), Sequential Slot 2 (see §6)
Primary Function: To subject the target document to the formalized attack methods of litigation, cross-examination, and evidentiary standards that have been refined through centuries of adversarial legal practice, now with fifteen attack methods, claim-level finding consolidation, and an explicit reflexive-application requirement.

---

## §0: What LEGAL v3.1 Is

LEGAL v3.1 is an adversarial framework that translates the formalized attack methods of the legal profession into a systematic, repeatable, document-level red-team instrument.

It does not replace ANTI-FORGE or SAR. It complements them.

- ANTI-FORGE attacks the document as a hostile reviewer with 15 roles.
- SAR locks the assessor's biases before attacking.
- LEGAL attacks the document using the evidentiary standards and cross-examination methods of litigation.

Three lenses. Three attack surfaces. One verdict.

LEGAL treats the document as if it were a witness testifying under oath. Every claim is subject to cross-examination. Every framework is subject to expert-evidence attack. Every severity rating bears a burden of proof. Every inconsistency is grounds for impeachment. Every quotation of an outside source is subject to a completeness check. Every conspicuous silence is subject to an adverse inference. Every causal claim has to earn its causation. Every rubric has to survive being applied twice. Every number has to show its derivation. Every claim of novelty has to survive a diligence search. Every criticism of an outside party has to be one the document itself could pass. And every claim LEGAL makes about its own reliability is subject to the same standards it enforces on everything else.

The framework inherits all foundational principles from PROTOCOL v3.3 and the AION Constitutional Stack. It operates under strict epistemic tagging (§1.1) and produces findings that are themselves subject to the same standards it enforces.

**What changed from v1.0 to v2.0:** a ninth attack method (Rule of Completeness), a claim-registration and consolidation layer that prevents the same underlying defect from being scored multiple times, an explicit lifecycle for claims that have already been ruled dead, a corrected internal contradiction in the Burden of Proof severity ladder, a corrected doctrinal label on the Parol Evidence method, a corrected hearsay exception, a working decision rule connecting findings to the final verdict, a fix to a genuine internal contradiction between the Workshop 7 slot table and the Workshop 7 execution sequence, and the removal of a dependency on a retired certification-log system. Full detail in §11.

**What changed from v2.0 to v3.0:** six new attack methods (Spoliation, Causal Inference, Void for Vagueness, Chain of Custody, Constructive Notice, and Unclean Hands), a fully restructured fifteen-step attack sequence, an expanded Claim Lifecycle covering the new terminal statuses, and a new Foundational Principle (External Diligence Is Owed) grounding the one method that requires looking outside the document. Full detail in §12.

---

## §1: Foundational Principles

LEGAL inherits all FSVE Foundational Principles (No Free Certainty, Uncertainty Is Conserved, Scores Are Claims, Invalidatability Is Required, Structural Honesty Precedes Numerical Accuracy).

Additionally:

**LEGAL Principle 1, The Adversarial Presumption**
The document is presumed unreliable until proven reliable. It bears the burden of proof for every claim it makes. LEGAL does not ask "is this probably true?" It asks "has this been proven to the required standard?"

**LEGAL Principle 2, Materiality Governs**
Only material inconsistencies count. A typo is not a finding. A misquote is. A severity inflation is. A legal basis error is. LEGAL distinguishes material findings from noise.

**LEGAL Principle 3, Primary Source Supremacy**
No claim survives on a secondary citation. Hearsay is inadmissible. Every claim must trace to a primary source or be explicitly tagged [?] as unverified.

**LEGAL Principle 4, Prior Statements Are Impeachable**
Any inconsistency between versions, passes, or sections is grounds for impeachment. The document's own history is evidence against it.

**LEGAL Principle 5, Bias Is Named and Examined**
The author's financial stake, reputational interest, and methodological commitments are named and examined. The defense against bias is the killed list, proof that the method kills its own weak findings. But the defense must be tested, not assumed.

**LEGAL Principle 6, Consolidation Governs Severity, Not Accumulation**
A single underlying defect in a claim, framework, or resolution does not multiply in severity because multiple methods detect it. Findings against the same underlying defect are consolidated under one Claim ID (§3, Phase 0), and the reported severity is the maximum severity found across methods, not a sum or an average.

**LEGAL Principle 7, Reflexive Application**
LEGAL is itself a document that makes claims: its Self-EV score, its severity mappings, its doctrinal analogies. It is not exempt from its own methods. Before any Self-EV score is asserted, the score itself must survive Method 2 (Daubert) and Method 5 (Burden of Proof), or it must be marked UNTESTED rather than scored. A framework that demands proof from every other document and asserts an unproven number about itself has failed on its own terms.

**LEGAL Principle 8, External Diligence Is Owed** *(new in v3.0)*
A claim of novelty, priority, or ignorance is only as good as the diligence behind it. LEGAL does not confine itself to testing internal consistency; where a document claims to be first, unaware, or without precedent, LEGAL is entitled to look outside the document to test that claim against the discoverable state of the field (Method 14, Constructive Notice).

### §1.1: Epistemic Tag Legend *(reconciled in v3.1 — see §13)*

LEGAL now uses the master AION two-axis tagging system. Every claim carries a Type tag and, where testing has occurred, a Status tag. The two axes are independent: Type answers "what kind of claim is this," Status answers "what happened to it under testing." Collapsing them into one flat tag, as LEGAL v1.0–v3.0 did, loses information — a claim can be directly quoted and still ruled fabricated, or reasoned and only partially supported.

**Type Axis** (what kind of claim):

| Tag | Meaning |
|---|---|
| [D] | Data — directly observed, measured, quoted, or documented |
| [R] | Reasoned — logically derived from [D] evidence |
| [S] | Strategic — directional claim about future action |
| [?] | Unverified — open question, contested, or unknown |
| [M] | Meta — about the analysis itself |

**Status Axis** (what happened to the claim under testing):

| Tag | Meaning |
|---|---|
| :V | Verified — confirmed against primary source |
| :? | Unverified — pending confirmation or open question |
| :X | Failed — ruled DEAD under the Claim Lifecycle (§3) |
| :~ | Qualified — partially supported, or depends on a definition ruled VAGUE under Method 12 |

**Format:** `[Type:Status]`. Examples: `[D:V]`, `[R:~]`, `[S:?]`, `[M:V]`, `[D:X]`.

A claim not yet tested carries only a Type tag. A `[?]`-type claim needs no redundant `:?` status — it simply reads `[?]`. If a `[?]`-type claim is later resolved, it is re-typed to `[D]`, `[R]`, `[S]`, or `[M]` and carries the resulting status; `[?]` itself never carries a status tag, since by definition nothing has been confirmed about it yet.

---

## §2: The Fifteen Legal Attack Methods

LEGAL deploys fifteen formalized attack methods. Each has a specific target, a specific test, and a specific output. Methods are numbered in the order they are defined below, which is not the order they execute in; execution order is governed by dependency, not by definition order, and is set out in §3.

---

### Method 1: Cross-Examination (CX)

**Target:** Every claim in the document.

**The Test:** Treat every claim as a witness. Attack on five grounds:

| Ground | Question |
|---|---|
| Perception | Did the claim actually observe what it asserts? Is the source reliable? |
| Memory | Is the claim's basis accurately recalled? Is the source cited correctly? |
| Narrative Consistency | Does this claim contradict any other claim in the document? |
| Bias | Does the claim's author have a motive to state this? |
| Competence | Is the claim within the author's demonstrated expertise? |

**Leading Question Format:** The cross-examiner does not ask open questions. They assert facts and force the claim to confirm or deny.

**Output:**
- CX Findings Register, each claim attacked with specific grounds
- Leading Questions List, the exact questions that expose the weakness
- Claim Status: SURVIVES / IMPEACHED / WITHDRAWN

A claim marked WITHDRAWN is ruled DEAD under the Claim Lifecycle (§3) and is not re-attacked by later methods in the same pass; its death is logged and carried into the Findings Register under its Claim ID.

**Severity Mapping:**

| Claim Status | Severity |
|---|---|
| SURVIVES | No finding |
| IMPEACHED | S2 (operational weakness) |
| WITHDRAWN | S3 (structural weakness), the claim cannot stand as stated |

---

### Method 2: Daubert Standard Attack (DAU)

**Target:** Every framework, instrument, severity rating, and methodology in the document.

**The Test:** Apply the five Daubert factors:

| Factor | Test |
|---|---|
| Testability | Can the claim be falsified? Is there a test that would prove it wrong? |
| Peer Review | Has the method been subjected to external review? |
| Error Rate | What is the known or potential error rate? |
| Standards | Does the method have governing standards? |
| General Acceptance | Is the method accepted in the relevant community? |

**Output:**
- Daubert Register, each framework, instrument, and severity rating tested
- Factor Results, pass/fail on each of the five factors
- Daubert Status: ADMITTED / CONDITIONALLY ADMITTED / EXCLUDED

A framework or instrument marked EXCLUDED is ruled DEAD under the Claim Lifecycle (§3): it is not admissible as support for any other claim in the document for the remainder of the pass, though the document may of course argue for its inclusion in a future version.

**Severity Mapping:**

| Daubert Status | Severity |
|---|---|
| ADMITTED | No finding |
| CONDITIONALLY ADMITTED | S2, requires qualification |
| EXCLUDED | S3, the framework or rating cannot stand as stated |

---

### Method 3: Impeachment by Prior Inconsistent Statement (IMP)

**Target:** The document's own history.

**The Test:** Hunt for any statement in the current version that contradicts a statement in a prior version, a prior pass, or a prior section.

**Procedure:**
1. Load all prior versions and passes into context.
2. For each material claim in the current version, search for a contradictory claim in prior versions.
3. If a contradiction is found, quote both statements.
4. Classify the contradiction.

**Contradiction Classification:**

| Type | Meaning |
|---|---|
| DIRECT | The statements cannot both be true |
| IMPLIED | One statement implies something the other denies |
| OMISSION | The current version omits something the prior version acknowledged |
| REVERSAL | The current version states the opposite of the prior version |

**Output:**
- Impeachment List, every prior inconsistent statement found
- Contradiction Type, for each finding
- Impeachment Status: MATERIAL / IMMATERIAL / EXPLAINED / NOT APPLICABLE

NOT APPLICABLE covers documents with no prior version, pass, or section to compare against, a first draft, or one sourced externally with no visible history. This is logged, not penalized.

**Severity Mapping:**

| Impeachment Status | Severity |
|---|---|
| IMMATERIAL | No finding |
| NOT APPLICABLE | No finding, logged as a scope gap |
| EXPLAINED | S2, the contradiction exists but is addressed |
| MATERIAL | S3, the contradiction undermines a claim |

---

### Method 4: Hearsay Rule Attack (HR)

**Target:** Every claim that relies on a secondary source.

**The Test:** Apply the hearsay rule. A claim made outside the document offered for the truth of the matter asserted is inadmissible unless it falls within an exception.

**Hearsay Exceptions:**

| Exception | Requirement |
|---|---|
| Primary Source Citation | The claim traces directly to the source document |
| Admitted Fact | The claim is independently verifiable |
| Judicial Notice | The claim is about a fact generally known or readily verified from an unimpeachable public source |
| Prior Consistent Statement | The claim is consistent with the document's own history |

**Output:**
- Hearsay Violations List, every claim not traceable to a primary source
- Exception Test, does the claim fall within an exception?
- Hearsay Status: ADMISSIBLE / CONDITIONALLY ADMISSIBLE / INADMISSIBLE

A claim ruled INADMISSIBLE is ruled DEAD under the Claim Lifecycle (§3): it does not proceed to Method 9 (Rule of Completeness has nothing to check completeness against once a source has already failed to be established) and is not re-attacked by later methods; its death is logged and carried forward.

**Severity Mapping:**

| Hearsay Status | Severity |
|---|---|
| ADMISSIBLE | No finding |
| CONDITIONALLY ADMISSIBLE | S2, requires qualification |
| INADMISSIBLE | S3, the claim cannot stand as stated |

---

### Method 5: Burden of Proof Attack (BOP)

**Target:** Every severity rating, every resolution, every conclusion.

**The Test:** The party making the claim bears the burden of proving it. If the claim fails to meet the burden, it fails, and the severity of that failure tracks how high the bar was that it failed to clear.

**Burden Standards:**

| Standard | Meaning | Applies To |
|---|---|---|
| Preponderance | More likely than not | Standard findings |
| Clear and Convincing | Highly probable | Elevated-severity findings, claims a reader would rely on for a major decision |
| Beyond Reasonable Doubt | Virtually certain | Catastrophic claims, claims central to the document's Unified Thesis, or claims of certainty the document asserts as its own highest-confidence output |

**Procedure:**
1. Identify the claim.
2. Identify the applicable burden standard.
3. Test whether the evidence meets that standard.
4. If not, the claim fails, at a severity set by which standard it failed to meet.

**Severity Mapping:**

| Standard Owed | MET | PARTIALLY MET | NOT MET |
|---|---|---|---|
| Preponderance | No finding | S2 | S3 |
| Clear and Convincing | No finding | S2 to S3 | S3 |
| Beyond Reasonable Doubt | No finding | S3 | S4 |

**Output:**
- Burden Failures List, every claim that fails to meet its burden
- Evidence Assessment, what evidence was offered and why it failed
- Burden Status: MET / NOT MET / PARTIALLY MET, tagged with the standard owed

A claim ruled NOT MET is ruled DEAD under the Claim Lifecycle (§3).

---

### Method 6: Materiality Standard Attack (MAT)

**Target:** The document as a whole.

**The Test:** Not every inconsistency matters. Only material ones, those that could change the outcome for a reader.

**Materiality Test:**
1. Would a reasonable reader change their conclusion based on this inconsistency?
2. Does the inconsistency affect a severity rating?
3. Does the inconsistency affect a resolution?
4. Does the inconsistency undermine the Unified Thesis?

**Output:**
- Materiality Register, every inconsistency classified
- Materiality Status: MATERIAL / IMMATERIAL
- Materiality Justification, why the finding is material or not

**Severity Mapping:**

| Materiality Status | Severity |
|---|---|
| IMMATERIAL | No finding |
| MATERIAL, affects a single isolated finding | S2 |
| MATERIAL, affects a severity rating or a resolution | S3 |
| MATERIAL, undermines the Unified Thesis | S4 |

Method 6 also serves as the final consolidation pass: it is where dead claims, consolidated Claim IDs, [~]-tagged vagueness carryover, and every other method's output are filtered for reader-facing impact before the Verdict is assembled (§3, Phase 4; §4).

---

### Method 7: Bias Attack (BIAS)

**Target:** The author's financial stake, reputational interest, and methodological commitments.

**The Test:** Name the bias. Examine the defense. Test whether the defense holds. A pattern of unusually many claims ruled DEAD across any method, and any UNCLEAN HANDS finding from Method 15, is itself evidence for the Confirmation Bias test below: it suggests the author sought confirming rather than disconfirming evidence, or held itself to a lighter standard than it applies elsewhere, and should be weighed as such rather than treated as an unrelated statistic.

**Bias Types:**

| Type | Question |
|---|---|
| Financial Stake | Does the author benefit financially from the findings? |
| Reputational Interest | Does the author benefit reputationally from the findings? |
| Methodological Commitment | Is the author committed to the method producing certain types of findings? |
| Confirmation Bias | Did the author seek confirming evidence rather than disconfirming evidence? |

**The Defense:**
- The Killed List, proof that the method kills its own weak findings
- Severity Downgrades, proof that the method calibrates honestly
- Disclosed Limitations, proof that the method names its own gaps
- Verification Records, proof that quotes were checked against primary sources

**Output:**
- Bias Register, each bias type named and examined
- Defense Assessment, does the defense hold?
- Bias Status: MITIGATED / PARTIALLY MITIGATED / UNMITIGATED

**Severity Mapping:**

| Bias Status | Severity |
|---|---|
| MITIGATED | No finding |
| PARTIALLY MITIGATED | S2, the bias is addressed but not fully neutralized |
| UNMITIGATED | S3, the bias undermines the findings |

---

### Method 8: Integration and Operative Text Supremacy Attack (PAR)

**Target:** The relationship between the document's headline claims (Executive Summary, cover page, document status page, abstract, or any summary layer) and its operative body text.

**Doctrinal Note:** Named in continued reference to the Parol Evidence Rule and the drafting convention that headings and summaries do not control construction where an integrated document exists. This is not a literal application of the Parol Evidence Rule, which governs prior or contemporaneous agreements external to a final written contract, not the relationship between a summary and a body within a single document. The abbreviation PAR is kept for continuity.

**The Test:** The operative body text controls. A headline, summary, abstract, or cover-page statement that claims something the body text does not support, qualifies away, or contradicts, is a defect regardless of which one was drafted first.

**Procedure:**
1. Extract every headline claim (Executive Summary, cover page, document status page).
2. Compare each against the body text.
3. If the headline claims something the body contradicts or fails to support, that is a defect.

**Output:**
- Integration Violations List, every headline claim not fully supported by the body
- Contradiction Type, as in Method 3
- Parol Status: CONSISTENT / QUALIFIED / INCONSISTENT

**Severity Mapping:**

| Parol Status | Severity |
|---|---|
| CONSISTENT | No finding |
| QUALIFIED | S2, the headline overstates what the body supports |
| INCONSISTENT | S3, or S4 if the contradicted headline claim is the document's central or Unified Thesis claim |

---

### Method 9: Rule of Completeness Attack (ROC)

**Target:** Every quotation, close paraphrase, or specific citation of an external source used within the document.

**The Test:** Adapted from the evidentiary Rule of Completeness (the principle that when part of a writing or statement is introduced, an adverse party may require that the remainder be considered at the same time, to prevent a misleading impression). A quotation or citation is attacked by retrieving its surrounding context in the original source and testing whether that context changes, qualifies, or reverses the meaning the document assigns to it.

**Procedure:**
1. Extract every quotation, close paraphrase, or specific citation attributed to an external source.
2. Retrieve the surrounding context of that quotation in the original source.
3. Test whether the full context is consistent with, qualifies, or reverses the meaning the document assigns to the excerpt.
4. Classify the result.

**Completeness Classification:**

| Type | Meaning |
|---|---|
| FAIR | The surrounding context is consistent with the document's use of the excerpt |
| QUALIFIED | The surrounding context adds a material qualifier the document omits, a hedge, a condition, a "but" |
| REVERSING | The surrounding context contradicts or reverses the meaning the document assigns to the excerpt |
| UNVERIFIABLE | The source cannot be retrieved to check context; the claim is flagged, not failed |

**Output:**
- Completeness Register, every external quotation or citation tested
- Context Comparison, the excerpt as used, and the fuller context found
- Completeness Status: FAIR / QUALIFIED / REVERSING / UNVERIFIABLE

**Severity Mapping:**

| Completeness Status | Severity |
|---|---|
| FAIR | No finding |
| QUALIFIED | S2, requires added qualification |
| REVERSING | S3, the document's use of the source cannot stand as stated |
| UNVERIFIABLE | S1, logged as a gap, not a defect |

---

### Method 10: Spoliation of Evidence / Adverse Inference Attack (SPOL) *(new in v3.0)*

**Target:** Every conspicuous gap, unexplained omission, or withheld dataset the document had demonstrated access to or control over.

**Doctrinal Note:** In litigation, a party that destroys, fails to preserve, or withholds evidence it had a duty to produce can face an adverse inference: the factfinder is permitted to presume the missing evidence would have been unfavorable to that party. Every other method in this framework treats an absence as neutral, at most a Materiality gap or an UNVERIFIABLE tag. SPOL is the one method built to treat a suspicious absence as affirmative evidence against the claim it surrounds, not as mere silence.

**The Test:** Did the document have demonstrated access to or control over material that would bear on a claim it makes, and does it fail to produce that material without explanation? A methodology section that describes running an evaluation but never shows the results, a claim of "extensive testing" with no test log, a reference to "additional cases" never named, all qualify. SPOL does not penalize honest absence of evidence that was never available to the author in the first place.

**Procedure:**
1. Identify every claim that implies the existence of supporting material (data, test results, prior drafts, named cases, named sources) beyond what is shown.
2. Determine whether the author plausibly had access to or control over that material.
3. Check whether the document explains the omission (page limits, confidentiality, ongoing work).
4. If access is plausible and no explanation is given, apply the adverse inference.

**Classification (Spoliation Status):**

| Status | Meaning |
|---|---|
| PRODUCED | The implied material is shown, or a working link or citation is given |
| EXPLAINED | The material is withheld but the document says why |
| ADVERSE | Access was plausible, no explanation is given, and the claim is now presumed unsupported by the missing material rather than merely unverified |

A claim ruled ADVERSE is marked DEAD under the Claim Lifecycle (§3).

**Severity Mapping:**

| Spoliation Status | Severity |
|---|---|
| PRODUCED | No finding |
| EXPLAINED | S1, logged, not penalized |
| ADVERSE | S3, the claim is presumed unsupported and cannot stand as stated |

---

### Method 11: Causal Inference Attack (RIA) *(new in v3.0)*

**Target:** Every causal claim in the document, any assertion that X produced, caused, reduced, improved, or drove Y.

**Doctrinal Note:** Adapted from res ipsa loquitur, the doctrine that allows a factfinder to infer negligence from an outcome alone, without direct proof of mechanism, when that outcome doesn't ordinarily happen absent negligence. Courts extend this reasoning cautiously and only under tight conditions. A document that asserts causation purely from the co-occurrence of X and Y, without a shown mechanism or a ruled-out alternative, is borrowing res ipsa reasoning without earning it. RIA is built to catch that borrowing, using the same family of questions courts and epidemiologists apply when assessing causation testimony in toxic tort and product liability matters.

**The Test:**

| Ground | Question |
|---|---|
| Mechanism | Does the document show or cite a plausible causal pathway from X to Y, or only the outcome? |
| Alternative Explanation | Does the document identify and rule out the obvious confounding explanations for Y? |
| Temporal Precedence | Does the document establish that X actually preceded Y, or could the sequence be reversed or simultaneous? |
| Consistency | Does the claimed relationship hold across the cases the document itself presents, or only in the one it highlights? |
| Strength and Specificity | Is the claimed effect large and specific enough to be distinguishable from noise? |

**Output:**
- RIA Findings Register, each causal claim attacked on the five grounds
- Causal Status: SUPPORTED / QUALIFIED / UNSUPPORTED

A claim ruled UNSUPPORTED relied on improper res ipsa reasoning and is marked DEAD under the Claim Lifecycle (§3): the causal claim cannot stand as stated, though the underlying correlation, if real, may still be reported as a correlation.

**Severity Mapping:**

| Causal Status | Severity |
|---|---|
| SUPPORTED | No finding |
| QUALIFIED | S2, the causal claim should be downgraded to a correlational one or hedged |
| UNSUPPORTED | S3, the causal claim cannot stand as stated |

---

### Method 12: Void for Vagueness Attack (VAG) *(new in v3.0)*

**Target:** Every operative definition, rubric, or standard the document uses to make a determination, including LEGAL's own severity ratings under Principle 7.

**Doctrinal Note:** A law is void for vagueness if a person of ordinary intelligence, reading it, cannot tell what it requires. Applied to a document's rubric, the equivalent question is whether two independent, competent reviewers, given the same fact pattern, would apply the definition the same way.

**The Test:** Does the stated definition alone, without importing outside judgment the document never bounds, resolve a classification?

**Procedure:**
1. Extract every operative definition, rubric, or standard.
2. For each, construct or identify a plausible fact pattern the term would need to classify.
3. Apply the stated definition to that fact pattern using only what the definition itself says.
4. Determine whether the definition resolves the classification without requiring an unstated judgment call.

**Classification (Vagueness Status):**

| Status | Meaning |
|---|---|
| BRIGHT-LINE | The definition resolves the classification without added judgment |
| INTERPRETABLE | The definition resolves the classification within a reasonably bounded range of judgment |
| VAGUE | The definition could not be reliably applied the same way twice |

Because VAG's target is a definition rather than an individual claim, a VAGUE finding does not mark any single claim DEAD under the Claim Lifecycle. Instead, every claim whose classification depended on the vague term is tagged [~] (§1.1), and the finding is carried directly into Method 6 (Materiality): a vague core rubric is exactly the kind of finding that can undermine a Unified Thesis and reach S4 there, even though VAG itself never asserts above S3 (see §5).

**Severity Mapping:**

| Vagueness Status | Severity |
|---|---|
| BRIGHT-LINE | No finding |
| INTERPRETABLE | S1, logged, not penalized |
| VAGUE | S3, the definition cannot support the classifications built on it |

---

### Method 13: Chain of Custody Attack (COC) *(new in v3.0)*

**Target:** Every numeric or data-derived claim in the document.

**Doctrinal Note:** Physical evidence is inadmissible if there is an unaccounted-for gap between the original event and its presentation in court, who handled it, how, and whether it could have been altered. The equivalent question for a document is whether a reported number can be traced backward, step by step, to its source data, or whether it simply appears with the intermediate work unshown.

**The Test:** Can every transformation between the raw source and the reported figure (aggregation, normalization, weighting, exclusion of outliers, rounding) be identified and, in principle, reproduced?

**Procedure:**
1. Identify every numeric or data-derived claim.
2. Trace backward from the reported figure toward its stated source.
3. Identify each transformation step between source and figure.
4. Determine whether each step is shown or only asserted.

**Classification (Custody Status):**

| Status | Meaning |
|---|---|
| TRACEABLE | Every transformation step from source to figure is shown and could be reproduced |
| PARTIALLY TRACEABLE | Some steps are shown; at least one material step is missing |
| UNTRACEABLE | The figure appears with no shown derivation from its stated source |

A claim ruled UNTRACEABLE is marked DEAD under the Claim Lifecycle (§3): the figure cannot stand as stated and cannot be used to support any other claim in the document until the derivation is shown.

**Severity Mapping:**

| Custody Status | Severity |
|---|---|
| TRACEABLE | No finding |
| PARTIALLY TRACEABLE | S2, requires the missing step to be shown |
| UNTRACEABLE | S3, the figure cannot stand as stated |

---

### Method 14: Constructive Notice Attack (CN) *(new in v3.0)*

**Target:** Every novelty claim ("first," "no framework does this," "novel approach") and every disclosed "not aware of X" hedge.

**Doctrinal Note:** Constructive notice treats a party as knowing what it had reasonable means to discover, whether or not it actually looked. Applied to a novelty claim, the question is not whether the author actually knew of a counter-example, but whether a reasonably diligent practitioner in the field, using ordinary search effort, would have found one. This is the one method in the framework that requires the assessor to look outside the document, per Principle 8.

**The Test:** Would ordinary diligence have surfaced a prior instance or counter-example?

**Procedure:**
1. Extract every novelty claim and every "not aware of X" hedge.
2. Conduct a reasonable-diligence search for prior art or counter-examples.
3. If a reasonably discoverable counter-example is found, the novelty claim fails.
4. If a genuine, disclosed diligence effort turns up nothing, the claim survives.

**Classification (Notice Status):**

| Status | Meaning |
|---|---|
| DILIGENT | A disclosed search was conducted and found no counter-example, or the hedge is honestly scoped |
| CONSTRUCTIVELY NOTICED | A reasonably discoverable counter-example exists that the document should have found |
| UNDILIGENT | No search effort is shown at all before the novelty claim is asserted |

A claim ruled CONSTRUCTIVELY NOTICED is marked DEAD under the Claim Lifecycle (§3), for that specific novelty claim only; the surrounding work may still stand.

**Severity Mapping:**

| Notice Status | Severity |
|---|---|
| DILIGENT | No finding |
| UNDILIGENT | S2, the novelty claim is unearned as stated and needs a disclosed search |
| CONSTRUCTIVELY NOTICED | S3, the novelty claim cannot stand as stated |

---

### Method 15: Unclean Hands Attack (UH) *(new in v3.0)*

**Target:** Every claim that criticizes, sets a standard for, or makes a demand of an external party, competitor, or prior framework.

**Doctrinal Note:** An equitable doctrine: a party seeking relief cannot get it if it engaged in the same misconduct it complains of. Applied to a document, the question is whether the document meets the same bar it sets for the thing it is criticizing.

**The Test:** Does the document's own conduct or output meet the standard it applies to the external target?

**Procedure:**
1. Extract every external-facing critical or normative claim (a claim that judges, ranks, or sets a requirement for something outside the document).
2. Identify the implicit or explicit standard being applied.
3. Test whether the document itself, by that same standard, would pass.

**Classification (Hands Status):**

| Status | Meaning |
|---|---|
| HANDS CLEAN | The document meets the standard it applies to the external target |
| HANDS QUALIFIED | The document partially meets it, with the gap disclosed |
| UNCLEAN HANDS | The document fails a standard it demands of something else |

A claim ruled UNCLEAN HANDS is marked DEAD under the Claim Lifecycle (§3), for that specific critical claim; it is also carried into Method 7 (Bias) as direct evidence for the Confirmation Bias and Methodological Commitment tests.

**Severity Mapping:**

| Hands Status | Severity |
|---|---|
| HANDS CLEAN | No finding |
| HANDS QUALIFIED | S2, the criticism stands but needs the gap disclosed |
| UNCLEAN HANDS | S3, the criticism cannot stand as stated from this author |

---

## §3: The LEGAL v3.1 Attack Sequence

LEGAL executes its fifteen methods in a specific order, designed to maximize surface coverage while preventing echo and double jeopardy.

### Phase 0: Intake and Claim Registration

**Step 0, Claim Registration:** Before any attack method runs, every material claim, framework, severity rating, resolution, and headline statement in the document is extracted and assigned a unique Claim ID (C-001, C-002, and so on). Every finding produced by every method below is filed against a Claim ID, never as a freestanding finding. A Claim ID may accumulate findings from multiple methods; the Findings Register reports one consolidated severity per Claim ID, the maximum severity found across methods, not a sum (Principle 6).

Statements that assert nothing, boilerplate, formatting, purely definitional text, are not registered and do not enter the attack sequence. This is a scope decision, not a Materiality ruling, and is logged in a separate Exclusions list for transparency.

### Claim Lifecycle and Dead-Claim Handling

Once a claim, framework, or resolution is ruled WITHDRAWN (Method 1), EXCLUDED (Method 2), INADMISSIBLE (Method 4), NOT MET (Method 5), ADVERSE (Method 10), UNSUPPORTED (Method 11), UNTRACEABLE (Method 13), CONSTRUCTIVELY NOTICED (Method 14), or UNCLEAN HANDS (Method 15), it is marked DEAD under its Claim ID. DEAD claims are not re-attacked by later methods in the same pass, a dead claim cannot be further impeached, but the DEAD status, the ruling method, and the reasoning are carried into the Findings Register and into the Bias Attack (Method 7), where an unusual concentration of DEAD claims is itself evidence for the Confirmation Bias test.

Five methods do not produce a DEAD ruling, and this is now stated explicitly rather than left implicit *(clarified in v3.1 — see §13)*:

- **Method 12 (Void for Vagueness)** targets a definition or rubric, not an individual claim, so a VAGUE finding does not kill any single claim outright. Every claim whose classification depended on the vague term is tagged [~] and the finding escalates directly to Method 6 (Materiality).
- **Method 6 (Materiality)** is the final aggregator (§5, §15): it consolidates and filters what every other method already found. It has nothing left to kill — by the time it runs, any claim it's evaluating has already survived or been marked DEAD upstream.
- **Method 3 (Impeachment), Method 7 (Bias), and Method 9 (Rule of Completeness)** each test a pattern across claims (a contradiction with prior versions, a bias pattern, a fair-use-of-source pattern) rather than the standing of one claim in isolation. Their most severe statuses (MATERIAL, UNMITIGATED, REVERSING) are treated as high-severity findings that flow into Materiality rather than as claim-killing rulings, even though REVERSING (S3) uses the same "cannot stand as stated" language HR's INADMISSIBLE (S3) uses to trigger DEAD. The distinction: HR/DAU/BOP/SPOL/RIA/COC/CN/UH each test whether *this specific claim* clears an admissibility bar; IMP/BIAS/ROC test whether the *document's handling of a pattern* clears one. A single quotation ruled REVERSING is a defect in that quotation, not proof the underlying claim it supported is unrecoverable the way an untraceable number or an unsourced assertion is.

All other terminal statuses — WITHDRAWN (Method 1), EXCLUDED (Method 2), INADMISSIBLE (Method 4), NOT MET (Method 5), ADVERSE (Method 10), UNSUPPORTED (Method 11), UNTRACEABLE (Method 13), CONSTRUCTIVELY NOTICED (Method 14), and UNCLEAN HANDS (Method 15) — mark a claim DEAD as before.

### Phase 1: Foundation Attacks

**Step 1, Hearsay Rule (HR):** Verify every claim traces to a primary source. If a claim fails hearsay, it fails before any other test and is marked DEAD.

**Step 2, Rule of Completeness (ROC):** For every claim that survives Hearsay, verify that its source was quoted or cited fairly and in context.

**Step 3, Spoliation / Adverse Inference (SPOL):** Check for conspicuous, unexplained gaps in material the author plausibly had access to. Apply the adverse inference where warranted.

**Step 4, Chain of Custody (COC):** For every numeric or data-derived claim, verify the derivation from source to figure is traceable.

**Step 5, Burden of Proof (BOP):** Test every severity rating and resolution against its burden standard. If the burden is not met, the claim is downgraded or marked DEAD, at a severity tied to the standard owed.

### Phase 2: Consistency Attacks

**Step 6, Integration and Operative Text Supremacy (PAR):** Compare headline claims against body text. Find inconsistencies.

**Step 7, Impeachment (IMP):** Compare the current version against prior versions and passes. Find prior inconsistent statements, or return NOT APPLICABLE where no prior version exists.

**Step 8, Constructive Notice (CN):** For every novelty claim or "not aware of X" hedge, conduct a reasonable-diligence search and test the claim against the discoverable state of the field.

### Phase 3: Method Attacks

**Step 9, Void for Vagueness (VAG):** Test every surviving operative definition or rubric for whether it can be applied consistently.

**Step 10, Daubert (DAU):** Test every surviving framework, instrument, and severity rating against the five Daubert factors.

**Step 11, Causal Inference (RIA):** For every surviving causal claim, test mechanism, alternative explanation, temporal precedence, consistency, and strength.

**Step 12, Cross-Examination (CX):** Attack every surviving claim using the five cross-examination grounds.

### Phase 4: Meta Attacks

**Step 13, Unclean Hands (UH):** For every external-facing critical claim, test whether the document meets the standard it demands of the target.

**Step 14, Bias (BIAS):** Name and examine the author's biases, including any pattern in the DEAD-claim record and any UNCLEAN HANDS findings. Test the defense.

**Step 15, Materiality (MAT):** Consolidate every finding by Claim ID (Principle 6), fold in every [~]-tagged vagueness carryover, and filter through the materiality standard. Only material, consolidated findings go forward to the final verdict.

---

## §4: The LEGAL Verdict Format (LVF)

```
═══════════════════════════════════════════════════════════════════
LEGAL v3.1 VERDICT, Session: [SESSION_ID]
Artifact: [Name, Version]
Date: [DATE]
═══════════════════════════════════════════════════════════════════

FINDINGS REGISTER (consolidated by Claim ID)
─────────────────────────────────────────────
[Claim ID] [Method(s)] [Target] [Consolidated Severity] [Status Summary]

C-001: HR, BOP -- "Framework X reduces error by 40%" -- S3 --
    INADMISSIBLE (HR): no primary source traced.
    NOT MET (BOP): preponderance standard not satisfied.
    (Consolidated severity is the maximum of the two: S3, not S3+S3.)

C-002: DAU -- "Severity Instrument Y" -- S2 -- CONDITIONALLY ADMITTED

C-003: COC -- "40% reduction figure" -- S3 -- UNTRACEABLE, no shown derivation

C-004: VAG -- "S2 vs S3 definition" -- S3 -- VAGUE, [~] carried to all claims
    classified using this rubric
... etc.

DEAD-CLAIM LOG
──────────────
[Claim ID] [Ruling Method] [Status] [Reason]

MATERIALITY FILTER
───────────────────
Material Findings: [N]
Immaterial Findings (Excluded): [N]

BIAS ASSESSMENT
────────────────
Financial Stake: [Named] [Defense Tested] [MITIGATED/PARTIALLY/UNMITIGATED]
Reputational Interest: [Named] [Defense Tested] [Status]
Methodological Commitment: [Named] [Defense Tested] [Status]
Confirmation Bias: [Dead-claim concentration and UNCLEAN HANDS findings noted] [Status]

FINAL VERDICT
─────────────
Document Status: [ADMISSIBLE / CONDITIONALLY ADMISSIBLE / INADMISSIBLE]
Material Findings: [N]
Required Revisions: [List]
Recommended Revisions: [List]
THRESHOLD VALIDITY: UNTESTED (see §9) — this verdict is produced by the
    Verdict Decision Rule (§4), whose thresholds are stipulated defaults,
    not empirically derived, and which has not itself passed Daubert
    against external validation runs. Read this verdict as a structured,
    well-reasoned opinion, not a certification, until §9 completes.

═══════════════════════════════════════════════════════════════════
```

### Verdict Decision Rule

- **ADMISSIBLE:** zero material findings at S2 or above.
- **CONDITIONALLY ADMISSIBLE:** material findings exist, but none at S4, and fewer than three at S3. The document proceeds with Recommended Revisions; Required Revisions, if any, are non-blocking.
- **INADMISSIBLE:** any S4 finding, or three or more S3 findings, or any S3+ finding against a Claim ID that carries the document's central or Unified Thesis claim.

These thresholds are stipulated defaults, not empirically derived, and should be tuned once LEGAL has been run against real documents (§9). With fifteen methods now contributing findings instead of nine, the "three S3 findings" threshold has more ways to be tripped than it did in v2.0; this is exactly the kind of threshold the first validation runs should stress-test early, since a document that was CONDITIONALLY ADMISSIBLE under v2.0's nine methods could land at INADMISSIBLE under v3.0's fifteen purely from added surface area, not from the document getting worse.

---

## §5: On S4, Why Only Three Paths Reach It Directly

Only three of the fifteen methods can produce an S4 finding directly: Burden of Proof (a claim that fails to meet a Beyond Reasonable Doubt standard), Materiality (a finding that undermines the Unified Thesis), and Integration/Operative Text Supremacy (a headline contradiction on the document's central claim). The other twelve methods, Cross-Examination, Daubert, Impeachment, Hearsay, Bias, Rule of Completeness, Spoliation, Causal Inference, Void for Vagueness, Chain of Custody, Constructive Notice, and Unclean Hands, cap at S3.

This is intentional, not an oversight. The twelve capped methods test claim-level, definition-level, or data-level defects: is this specific claim reliable, is this specific instrument sound, is this specific quotation fair, is this specific number traceable. A single claim being unreliable is serious, but it does not by itself mean the document's overall thesis has failed. The three uncapped methods are the ones that test whole-document stakes directly: the document's own asserted certainty (BOP), the document's own central argument (MAT), and the document's own headline promise (PAR).

Void for Vagueness (Method 12) is the one method built with an explicit indirect path to S4: it cannot assert S4 itself, but a VAGUE finding against a core rubric is carried straight into Materiality, where it can be judged to undermine the Unified Thesis and reach S4 there. This is the intended pattern for every other capped method too: a claim-level defect reaches S4 only by being severe and pervasive enough that Materiality, the final aggregator, rules it so, never by the originating method asserting it directly.

---

## §6: Integration with Workshop 7 (Gauntlet)

**Constant Anchor** (present throughout, not a sequential step): PROTOCOL v3.3

**Input Artifact**: Workshop 6 FORGE-Certified Output plus the Original Artifact

**Sequential Attack Order:**

1. SAR v0.2, Pre-Engagement Gate. Locks the assessor's biases before any attack begins.
2. LEGAL v3.1, Legal Epistemic Adversarial Review. Runs its fifteen methods against the FORGE-certified input.
3. ANTI-FORGE v1.3, Rejection-Oriented Adversarial Review. Runs its 15-role hostile council against the legally-attacked document.

**Combined Output:** The findings from LEGAL and ANTI-FORGE are merged and, where they hit the same underlying defect, consolidated to a single maximum severity per Claim ID (Principle 6) rather than stacked. If the document survives LEGAL and ANTI-FORGE under this consolidated view, it is ADMISSIBLE. If it fails, it is INADMISSIBLE and requires revision.

---

## §7: Relationship to Other Frameworks

| Framework | What It Does | Overlap with LEGAL |
|---|---|---|
| ANTI-FORGE | 15-role hostile council | LEGAL complements by adding formalized legal standards |
| SAR | Pre-engagement bias locking | LEGAL adds bias examination as a formal method (BIAS), sharpened in v3.0 by the Unclean Hands method (UH) |
| EAE | Negation testing | LEGAL adds burden of proof and materiality filters, completeness testing (ROC) as a companion form of negation, and, as of v3.0, causal-inference testing (RIA), which negates a claimed cause rather than a claimed fact |
| FORGE | Certainty scoring | LEGAL attacks the FORGE scores using Daubert, and, as of v3.0, tests whether the scoring rubric itself is precise enough to apply consistently (VAG) |
| TDAF | Conceptual independence | LEGAL adds legal evidentiary independence, enforced structurally through Claim ID consolidation (Principle 6) |

No framework in the stack currently does what LEGAL does: apply formalized legal evidentiary standards to document claims.

**External landscape** *(added in v3.1, per Method 14 self-application — see §13)*: this is not a claim of novelty against the field, only against the stack. Outside it, two adjacent bodies of work exist and are worth tracking as §9 external-diligence context rather than treated as prior art LEGAL needs to distinguish itself from: legal scholarship applying the Daubert standard to AI-generated evidence (including a pending Federal Rule of Evidence 707), which addresses admissibility of AI outputs in court rather than red-teaming a document's own claims; and published multi-agent LLM-evaluation work using courtroom-style advocate/judge/jury architectures, which evaluates model outputs through simulated adversarial dialogue rather than the fifteen discrete evidentiary tests defined here. Neither does what §2 does. Both are close enough that a future validation pass should name them rather than let LEGAL's novelty claim go unexamined by omission.

---

## §8: Self-Assessment

LEGAL v3.1 is marked M-NASCENT, structurally complete but lacking validation-record entries.

**Strengths:**
- Fifteen distinct attack methods, each with a clear target and test
- Materiality filter with an explicit severity sub-rubric
- Claim ID registration and consolidation prevent the same defect from being scored by multiple methods (Principle 6)
- An explicit Claim Lifecycle, now covering nine terminal statuses across the fifteen methods, prevents dead claims from being re-attacked
- Bias examination is built in, not optional, and now draws on both the dead-claim record and Unclean Hands findings
- Hearsay, Rule of Completeness, and Spoliation jointly enforce source-tracing, fair use of sources, and non-omission
- Chain of Custody extends that same discipline to numeric and data-derived claims specifically
- Causal Inference closes a real and common gap: a document can be honest about its data and still overclaim what caused what
- Void for Vagueness tests the precision of the document's own rubric, not just whether a rubric exists
- Constructive Notice is the one method that checks a claim against the outside world rather than only the document's internal consistency (Principle 8)
- Burden of proof severity tracks the standard actually owed
- Doctrinal corrections to Method 8 (relabeled) and Method 4 (Judicial Notice, not Reputation Evidence)
- An explicit, adjustable Verdict Decision Rule connecting findings to the final call
- A reflexive self-application requirement (Principle 7) that this document itself is bound by, including its own severity tables under Method 12

**Weaknesses:**
- No validation entries yet; this remains true of v3.0 exactly as it was true of v1.0 and v2.0
- Error rate unknown
- General acceptance in the legal and red-team community not established
- The Verdict Decision Rule's thresholds (§4) are stipulated defaults, and the six new methods increase the surface area for S3 findings without the thresholds having been re-tuned for that; §4 flags this directly
- Method 9 (Rule of Completeness) and Method 14 (Constructive Notice) both depend on retrieving material outside the document itself, sources for ROC, the state of the field for CN, which will not always be fully possible; UNVERIFIABLE and DILIGENT-with-disclosed-limits mitigate but do not eliminate this
- Method 11 (Causal Inference) requires the assessor to have enough domain familiarity to identify plausible confounders; a shallow pass could rubber-stamp SUPPORTED on a causal claim whose real confounders are simply not obvious to a non-specialist reviewer
- Self-EV is UNTESTED, not scored, per Principle 7
- Cover-page role claims (v3.0) asserted expertise the body never substantiated; softened in v3.1 (see §13)
- Five methods (IMP, MAT, BIAS, PAR-adjacent ROC) had no stated DEAD-triggering rationale until v3.1 named it explicitly (§3)

**Bias Register** *(first formal run, per Method 7, self-applied — v3.1)*:

```
BIAS REGISTER — LEGAL v3.1, self-applied (first run was against the v3.0 text)
Financial Stake: Named — the framework is part of a portfolio the architect
    uses for professional positioning. Defense: Disclosed Limitations (strong,
    this section) + Killed List (partial, via §11–§12's corrections).
    Status: PARTIALLY MITIGATED.
Reputational Interest: Named — same portfolio positioning. Same defense.
    Status: PARTIALLY MITIGATED.
Methodological Commitment: Named — committed to legal-doctrine metaphor as
    differentiator (§0, §7). Defense: the framework flags its own doctrinal
    corrections (§11) rather than defending every original label, which is
    evidence against blind commitment. Status: PARTIALLY MITIGATED.
Confirmation Bias: Low DEAD-claim concentration in the v3.1 self-application
    pass; no UNCLEAN HANDS finding against the document itself.
    Status: MITIGATED.
```

**Self-EV: UNTESTED.** No numeric score is asserted here. Under Principle 7, LEGAL does not score itself until it has run Method 2 (Daubert) and Method 5 (Burden of Proof) against its own claims, including the twelve new claims introduced by the six new methods in v3.0. The v3.1 self-application pass (§13) ran the full fifteen-method sequence in the document's own LVF format for the first time and returned CONDITIONALLY ADMISSIBLE — one S4 finding (the Verdict Decision Rule fails Daubert reflexively) and four S2 findings, none fatal individually. This is a determination, not a score, and Principle 7's bar for asserting a number has still not been cleared.

---

## §9: Validation Plan

To build a validation record, LEGAL v3.1 must be run against:

1. The EU AI Act v3.1 report, retrospectively, to see what it finds
2. The ISBA review, to see if it catches what the original method missed
3. A known-bad document, to verify it catches planted flaws
4. A known-good document, to verify it doesn't manufacture findings
5. **Self-application**, per Principle 7: run LEGAL v3.1 against this specification itself, including its own Self-EV status, its severity tables (Method 12, Void for Vagueness, applies directly here), its Verdict Decision Rule thresholds, and its Method 8 doctrinal note. A framework that has never survived its own scrutiny has not earned the right to score anything else. **COMPLETE as of v3.1 — see §13.** Result: CONDITIONALLY ADMISSIBLE. The other five targets remain pending.
6. **A document with real numeric claims**, run specifically to test Method 13 (Chain of Custody) and Method 11 (Causal Inference) against material they were built for, since the first five targets above were chosen before those two methods existed.

Each run builds the validation record for LEGAL v3.1. LEGAL does not depend on a formal certification-log system to track these runs.

---

## §10: Handoff Block

```
FRAMEWORK HANDOFF
framework: LEGAL v3.1
architect: Sheldon K. Salmon
version: 3.1
status: M-NASCENT
pipeline_allocation: Workshop 7, Sequential Slot 2 (see §6)
supersedes: LEGAL v3.0
validated_against: Self (§9 Target 5, complete — see §13)
validation_runs_completed: 1
self_ev: UNTESTED, still not scored (Principle 7 unchanged). CONDITIONALLY ADMISSIBLE is
    a self-application determination, not a Self-EV number — the two are not the same
    thing and this document does not conflate them.
next_validation_target: §9 Targets 1, 2, 3, 4, and 6, unchanged and still pending. Target 5
    complete; if re-run at a future version, re-run in full rather than assumed carried
    forward.

directive:
  LEGAL v3.1 is the legal adversarial instrument. It attacks documents
  using cross-examination, Daubert, impeachment, hearsay, burden of proof,
  materiality, bias, integration/operative-text supremacy, rule of
  completeness, spoliation/adverse inference, causal inference, void for
  vagueness, chain of custody, constructive notice, and unclean hands. It
  complements ANTI-FORGE and SAR in Workshop 7. It does not replace them.
  It does not find new findings on its own initiative. It attacks the
  findings that exist.

  Run LEGAL v3.1 after FORGE certification and before ANTI-FORGE (see §6).
  Let the legal attacks weaken the document before the hostile council
  finishes it.

  Register every material claim under a Claim ID before running any
  method (§3, Phase 0). Consolidate every finding to one maximum severity
  per Claim ID, never a sum (Principle 6). Do not re-attack a claim marked
  DEAD (§3), with the sole exception of Method 12 (Void for Vagueness),
  which escalates through Materiality instead of killing a claim directly.

  If the document survives LEGAL and ANTI-FORGE under the consolidated
  view, it is ADMISSIBLE. If it fails, it is INADMISSIBLE and requires
  revision. Every rendered verdict carries THRESHOLD VALIDITY: UNTESTED
  (§4) until the Verdict Decision Rule itself clears external validation.

status: SEALED. READY FOR VALIDATION. SELF-APPLICATION TARGET (§9-5) MET.
```

---

## §11: Changelog from v1.0 to v2.0

- Added Method 9, Rule of Completeness (ROC), attacking selective or out-of-context quotation of external sources, adapted from the evidentiary Rule of Completeness.
- Added Phase 0, Claim Registration: every material claim, framework, severity rating, resolution, and headline statement gets a Claim ID before any method runs.
- Added Principle 6 (Consolidation Governs Severity, Not Accumulation) and the corresponding rule that findings against the same Claim ID are consolidated to one maximum severity, not stacked.
- Added the Claim Lifecycle and DEAD-claim handling rule: once a claim is ruled WITHDRAWN, EXCLUDED, INADMISSIBLE, or NOT MET, it is not re-attacked by later methods in the same pass.
- Added Principle 7 (Reflexive Application). LEGAL's own Self-EV score became UNTESTED rather than an asserted, undefended "0.500 (DEGRADED)."
- Corrected an internal contradiction in Method 5 (Burden of Proof): v1.0's Burden Standards table implied a catastrophic tier above what its own Severity Mapping table allowed. v2.0 tied severity to the standard actually owed, up to S4 for a Beyond Reasonable Doubt failure.
- Corrected the doctrinal basis of Method 8: relabeled from "Parol Evidence Rule Attack" to "Integration and Operative Text Supremacy Attack."
- Corrected Method 4's "Reputation Evidence" hearsay exception to "Judicial Notice."
- Added a QUALIFIED middle state to Method 8's Parol Status.
- Added a NOT APPLICABLE state to Method 3 (Impeachment) for documents with no prior version history.
- Added an explicit severity sub-rubric to Method 6 (Materiality).
- Added §5, explaining why only three of the (then) nine methods could reach S4.
- Added an explicit, adjustable Verdict Decision Rule (§4).
- Fixed a direct contradiction between the Workshop 7 Slot Allocation table and the Workshop 7 Sequence.
- Removed the dependency on FCL entries, a certification-log system that had already been discontinued.
- Added §1.1, a local epistemic tag legend.
- Added a fifth validation target: self-application of LEGAL against this specification, per Principle 7.
- Methods 1, 2, 6's underlying test questions, and 7 carried forward with no material finding against their core design.

## §12: Changelog from v2.0 to v3.0

- Added Method 10, Spoliation of Evidence / Adverse Inference Attack (SPOL), the first method to treat a conspicuous, unexplained gap as affirmative evidence against a claim rather than neutral silence.
- Added Method 11, Causal Inference Attack (RIA), adapted from res ipsa loquitur, closing a gap none of the prior nine methods covered: a document can be well-sourced and still overclaim causation from mere co-occurrence.
- Added Method 12, Void for Vagueness Attack (VAG), testing whether the document's own operative definitions and rubrics are precise enough for two independent reviewers to apply consistently; explicitly includes LEGAL's own severity tables under Principle 7.
- Added Method 13, Chain of Custody Attack (COC), testing whether every numeric or data-derived claim can be traced from source to reported figure.
- Added Method 14, Constructive Notice Attack (CN), the first method requiring the assessor to look outside the document; tests novelty and "not aware of X" claims against the discoverable state of the field.
- Added Method 15, Unclean Hands Attack (UH), testing whether the document meets the standards it demands of the external parties it criticizes.
- Added Principle 8 (External Diligence Is Owed), grounding Method 14's requirement to search outside the document.
- Fully restructured the attack sequence from eight steps across four phases to fifteen steps across the same four phases plus Phase 0: HR, ROC, SPOL, and COC now run together in Phase 1 as a foundation cluster testing sourcing, completeness, non-omission, and traceability before BOP; CN joins PAR and IMP in Phase 2; VAG now runs before DAU in Phase 3 so a rubric's precision is checked before the rubric is Daubert-tested, followed by RIA and CX; UH now opens Phase 4, feeding directly into BIAS, before the final MAT consolidation.
- Expanded the Claim Lifecycle to cover five new terminal statuses (ADVERSE, UNSUPPORTED, UNTRACEABLE, CONSTRUCTIVELY NOTICED, UNCLEAN HANDS) and documented the one method, VAG, that does not kill a claim directly and instead escalates through Materiality.
- Updated §5 to reflect that twelve of fifteen methods now cap at S3, with VAG's indirect escalation path through Materiality made explicit as the intended pattern for any capped method's path to S4.
- Flagged in §4 that the Verdict Decision Rule's "three S3 findings" threshold has more surface area to trip against with fifteen methods than it did with nine, and needs early validation attention.
- Added a sixth validation target: a document with real numeric claims, chosen specifically to exercise Method 13 and Method 11.

## §13: Changelog from v3.0 to v3.1

This revision is the product of §9 Target 5: the first full, formal fifteen-method self-application pass, run in the document's own LVF format rather than as informal self-assessment prose.

- Reconciled §1.1 to the master AION two-axis tagging system (Type × Status), replacing the flat four-tag local convention that conflated claim-type and verification-outcome.
- Ran the fifteen-method self-attack and returned **CONDITIONALLY ADMISSIBLE**. Headline finding: the Verdict Decision Rule (§4) fails Daubert (Method 2) when tested against itself — no peer review, unknown error rate, no external general acceptance — which under this document's own Claim Lifecycle rule disqualifies it from certifying any verdict, including its own, until §9's remaining targets run.
- Added a persistent `THRESHOLD VALIDITY: UNTESTED` line to the LVF output template (§4) so every rendered verdict carries this caveat, not just this framework's internal self-assessment.
- Named the four previously-unexplained non-DEAD exceptions (Methods 3, 6, 7, 9) alongside Method 12's existing named exception, with the rationale distinguishing pattern-level tests from single-claim-admissibility tests (§3).
- Added an external-landscape note to §7 acknowledging adjacent published work (Daubert-for-AI-evidence legal scholarship; courtroom-metaphor multi-agent LLM evaluation) that the novelty claim in §7 does not conflict with but had not previously named.
- Softened the cover-page role claims, which were asserted without in-document substantiation (Methods 1, 4, 8 all flagged the same underlying defect, consolidated under Principle 6), and added the framework's first formal Bias Register (§8) naming the financial and reputational stake Principle 5 requires be named.
- Marked §9 Target 5 complete. Targets 1, 2, 3, 4, and 6 remain pending and are unchanged by this revision.
- Self-EV remains UNTESTED. This revision's CONDITIONALLY ADMISSIBLE determination is a self-application result, not a Self-EV score, and Principle 7's bar for asserting a number is unchanged.

---

That is the complete LEGAL v3.1 framework, fully self-contained per house standard, ready to supersede LEGAL v3.0 as the Workshop 7 legal adversarial instrument once external validation (§9 Targets 1–4, 6) is complete.
