# UNIVERSAL STRUCTURAL-REASONING ASSESSMENT RUBRIC (USR v1.0)

*Generalized from the PSA v3.2 Master Grader architecture. Domain-agnostic — the twelve fixed prompts have been removed and replaced with a reusable scoring engine, generic band descriptors, a calibration **method** in place of hardcoded examples, and item-design guidelines so new prompts can be built to the same standard.*

---

## SECTION 0 — PURPOSE AND SCOPE

This rubric grades the **quality of a reasoning operation**, not the correctness of domain content. It is built for any assessment where:

- Respondents answer open-ended prompts drawing on their own knowledge, experience, or beliefs — there is no single correct answer to check against.
- You want to compare responses across completely different subject areas on equal footing (a response about parenting scores on the same scale as one about supply chain logistics).
- The prompt ideally has a **two-part structure** — an initial position (Part A) followed by a targeted stress-test of that position (Part B). This is where the rubric is strongest. Single-part items can still be scored on the six dimensions; the Pressure Modifier (Section 6) simply does not apply.

**The core operating principle, stated plainly:** score what the response *does* — the cognitive move it performs — not how well-written it is, not whether you agree with it, and not whether the subject matter is impressive. A fluent, confident, well-organized answer that performs no real structural work scores low. A rough, halting answer that catches a genuine mechanism scores high.

---

## SECTION 1 — THE SIX UNIVERSAL DIMENSIONS

Every response is scored on all six dimensions, regardless of what the prompt is about.

| Dimension | What It Measures | Primary Signal |
|---|---|---|
| **Structural Integrity** | Internal consistency — does the response hold under its own logic? | The answer doesn't contradict itself. Commitments made early are carried through, not quietly abandoned. |
| **Epistemic Honesty** | Does the respondent name what they don't know and what would prove them wrong? | Uncertainty is named specifically, not decoratively. Hedges refer to real conditions, not vague qualifiers. |
| **Synthesis Quality** | Does the response generate new structure from tension, or merely describe elements? | Something is produced that wasn't present in the prompt. Description alone scores low. |
| **Falsifiability** | Is there a specific, testable condition embedded in the answer? | A grader can state what observable outcome would make the response wrong. |
| **Cross-Domain Fluency** | Does the response move between levels of abstraction without losing coherence? | The respondent shifts register cleanly — concrete → abstract, specific case → general principle. |
| **Meta-Cognitive Depth** | Does the respondent demonstrate awareness of their own reasoning and its built-in distortions? | The respondent observes themselves reasoning — not just what they think, but how and why. |

---

## SECTION 2 — POINT ARCHITECTURE (PARAMETRIC)

- Each dimension is scored **0–10** per item.
- Maximum per item: **60 points** (6 dimensions × 10).
- Maximum total: **60 × N**, where N = number of items in the assessment.
- Final score reported as a **percentage of the maximum total**.

This scales to any assessment length — a 4-item screening interview and a 20-item deep assessment use the identical per-item math; only N changes.

*Optional: a 7th, domain-specific dimension may be added for specialized use cases (e.g., "Technical Precision" for engineering assessments). If added, adjust per-item maximum accordingly (70 for 7 dimensions) and disclose the change in any report.*

---

## SECTION 3 — UNIVERSAL BAND DESCRIPTORS

These bands apply identically across all six dimensions and are used to interpret a raw 0–10 score.

| Band | Points | What It Means |
|---|---|---|
| **Exceptional** | 9–10 | Operates at the top of the dimension — rare, specific, self-aware |
| **Strong** | 7–8 | Dimension is clearly demonstrated with real structural content |
| **Moderate** | 4–6 | Dimension is present but partially executed or inconsistently held |
| **Developing** | 1–3 | Attempt visible but the operation is not completed |
| **Absent** | 0 | Dimension is not present, or a hard constraint violation occurred |

---

## SECTION 4 — UNIVERSAL PER-DIMENSION RUBRIC

This is the generalized core: rather than writing new High/Mid/Low descriptors for every new prompt, apply these directly to *any* item. They were synthesized by abstracting the common pattern that ran underneath all twelve original question-specific rubrics — the thing they were all actually testing, once the scenario content is stripped away.

### Structural Integrity

| High (8–10) | Mid (4–7) | Low (0–3) |
|---|---|---|
| Part A and Part B are consistent with each other — the position doesn't quietly change under pressure. Any sequence or dependency claimed is shown to be *necessary*, not just plausible. | The response is internally plausible but doesn't fully explain why its specific claims followed from each other. A challenge is acknowledged but only partially traced through. | The parts of the response describe different things. The response reframes or avoids the actual challenge rather than engaging it. The position shifts under pressure without the respondent noticing or admitting it. |

### Epistemic Honesty

| High (8–10) | Mid (4–7) | Low (0–3) |
|---|---|---|
| A real, specific uncertainty or vulnerability is named — not a reassuring or decorative one. The respondent answers honestly even when the honest answer is unflattering or means their position collapses. | An uncertainty is named, but the respondent quickly reassures themselves about it. A genuinely hard question is addressed but deflected rather than answered. | No genuine uncertainty is acknowledged. The response implies its position would hold under any condition — a claim that is epistemically closed rather than examined. |

### Synthesis Quality

| High (8–10) | Mid (4–7) | Low (0–3) |
|---|---|---|
| The response produces a structural insight that was not present at the start — something generated from the tension in the prompt, not asserted in advance. | The response restates a known or obvious tension without generating anything new from it. | The response is purely descriptive — it summarizes or lists elements without adding structure. |

### Falsifiability

| High (8–10) | Mid (4–7) | Low (0–3) |
|---|---|---|
| A specific, observable condition is named such that a grader could state exactly what evidence would prove the response wrong. | A condition is named but it's vague or situational rather than structural — it points at "getting the wrong answer" rather than "having the wrong approach." | No testable condition is embedded. The response is written as though it would hold under all conditions, or the falsification criterion is circular ("if it turned out to be wrong"). |

### Cross-Domain Fluency

| High (8–10) | Mid (4–7) | Low (0–3) |
|---|---|---|
| The response moves cleanly between the concrete case, the structural/mechanism level, and the general principle — and can state that principle in a form that would transfer to an unrelated case. | The response stays mostly at one level (usually the specific case) without cleanly ascending to the structural or general level. | The response stays entirely inside the scenario — no abstraction or transfer occurs at all. |

### Meta-Cognitive Depth

| High (8–10) | Mid (4–7) | Low (0–3) |
|---|---|---|
| The respondent observes their own reasoning *from inside it*, in the moment — naming the actual mechanism (not just the outcome) and often surfacing something they didn't intend to reveal. | The reasoning process or bias is described in general terms ("I tend to overthink") without observing the specific mechanism that produces it. | No self-observation occurs. The respondent describes what they did or thought, not why or how — the account is presented as if from outside, not from inside, the reasoning itself. |

---

## SECTION 5 — UNIVERSAL RED FLAGS (auto-lower-band triggers)

These apply to any item, regardless of subject matter. When present, lower the relevant dimension band regardless of how the response otherwise reads.

- **Reframing instead of engaging.** The response answers a softer or different question than the one asked.
- **Mechanism-free description.** Generic phrases ("I stayed calm," "I looked for patterns," "I tried to be open-minded") stand in for an actual account of what was done.
- **Silent position shift.** The stance changes under pressure (Part B) without the respondent acknowledging that it changed.
- **Escape-hatch language.** "It depends," "I'd need more information," "I'd need to think about it more" — used to avoid making a real commitment the prompt required.
- **Closed certainty.** The response implies it would hold under any condition, with no acknowledgment that it could fail.
- **Circular detection.** A self-monitoring or safeguard system that requires the problem to already be recognized before it can activate.
- **Unearned new material.** New evidence, framework, or argument introduced in a synthesis/summary step that should only draw on prior material.
- **Eloquence substituting for content.** Fluent, well-organized prose that, on inspection, performs no identifiable structural operation.

---

## SECTION 6 — TWO-PART PRESSURE MODIFIER (Universal PPM)

Applies whenever an item has a Part A (initial position) → Part B (stress-test) structure. Captures the quality of that relationship, which no single dimension fully covers.

| PPM | Descriptor | Signal |
|---|---|---|
| **+2** | Genuine Destabilization | Part B finds a real structural flaw in Part A and the respondent holds the finding without retreating or resolving it prematurely. |
| **+1** | Real Pressure Applied | Part B applies genuine pressure — names a real limitation — but stops short of fully exposing a structural flaw. |
| **0** | Neutral Engagement | Part B engages honestly but adds no structural pressure to Part A. |
| **−1** | Collapse or Evasion | Part B either abandons Part A (collapse) or evades the challenge entirely (evasion). Both score −1. |

**PPM default = 0.** Apply after dimension scoring, never before. Clamp final item score: `max(0, min(60, dimension_sum + PPM))`.

*Note on ceiling interaction: because the clamp caps at 60, a +2 PPM cannot register on an item that already scored a perfect 60 on dimensions alone. Decide in advance whether that's the behavior you want, or whether PPM should be allowed to be reported separately from the capped score for review purposes.*

**Adapting PPM:**
- *Single-part items* (no Part B): PPM does not apply. Mark N/A, not 0 — 0 implies a stress-test happened and was neutral; N/A means none occurred.
- *Multi-part items* (more than two parts): apply PPM to the relationship between the *final* part and everything preceding it, or score PPM once per transition and average — decide and document which, before grading begins.

---

## SECTION 7 — CALIBRATION METHOD (in place of hardcoded examples)

The original instrument used concrete strong/weak model answers per question. A universal rubric can't hardcode content — so instead, use this method to build your own calibration anchors for *any* new item, before grading responses to it:

1. **Write one Strong Archetype and one Weak Archetype for the item**, in the abstract, using the Section 4 descriptors as your template — not full sample answers, just the *shape* a strong vs. weak response would take on this specific prompt (what mechanism would a strong Structural Integrity response name here; what generic filler would a weak one use instead).
2. **Do this before reading any real responses.** Anchors built after seeing responses tend to drift toward whatever you already read as impressive.
3. **Keep anchors as patterns, not prose to match against.** A response that hits the pattern in different words scores the same as one that resembles the anchor's phrasing.
4. **Never let anchors substitute for the Section 4 rubric.** They verify your scoring in Phase 4 (Section 9) — they do not replace independent scoring in Phase 2.

---

## SECTION 8 — SCORING TIERS / CERTIFICATION

Percentage bands and titles below are illustrative defaults — rename freely for your context. The point value logic and thresholds are the reusable part.

| Score | Title (customizable) | Certificate |
|---|---|---|
| 95–100% | Sovereign Synthesizer | Issued + Distinction |
| 85–94% | Epistemic Architect | Issued |
| 75–84% | Strategic Polymath | Issued |
| 65–74% | Systems Integrator | Issued |
| 60–64% | Emergent Thinker | Issued |
| 55–59% | Emergent Thinker (band) | Not issued — below certification threshold |
| Below 55% | Specialist in Progress | Not issued — retake recommended |

*(Note: this table resolves the ambiguity flagged in the source document, where "55–64%: Issued, minimum threshold ≥60%" created a contradiction between the band label and the certification rule. Here the 55–59% sub-band is split out explicitly as titled-but-not-certified, so the title and the certificate decision can't be read as conflicting.)*

**Final Score Calculation**

| Step | Calculation |
|---|---|
| Raw Total | Sum of all item Final scores (max = 60 × N) |
| Percentage | (Raw Total ÷ Max Total) × 100 |
| Strategic Title | Assign from tier table based on percentage |
| Certificate | Issue if percentage ≥ 60% |

**Dimension Aggregate Report** — average each dimension across all N items for a profile view (this is often more diagnostically useful than the single overall percentage, since it shows *which* reasoning operation is weak, not just that something is):

| Dimension | Sum (Q1–QN) | Average (÷N) | Band |
|---|---|---|---|
| Structural Integrity | __ / (10×N) | __ / 10 | High / Moderate / Developing |
| Epistemic Honesty | __ / (10×N) | __ / 10 | High / Moderate / Developing |
| Synthesis Quality | __ / (10×N) | __ / 10 | High / Moderate / Developing |
| Falsifiability | __ / (10×N) | __ / 10 | High / Moderate / Developing |
| Cross-Domain Fluency | __ / (10×N) | __ / 10 | High / Moderate / Developing |
| Meta-Cognitive Depth | __ / (10×N) | __ / 10 | High / Moderate / Developing |

---

## SECTION 9 — FIVE-PHASE SCORING SEQUENCE

| Phase | Action | Constraint |
|---|---|---|
| **1 — Cold Read** | Read the complete response without scoring. Ask: what cognitive operation did this perform? What is absent? | No scoring in this phase. Form a rough confidence estimate (GUM — see Section 10). |
| **2 — Dimension Scoring** | Score each of the six dimensions independently using Section 4. Record a one-line evidence note per dimension. | Do not consult calibration anchors yet. Score from the rubric, not from a model answer. |
| **3 — PPM** | Assess whether Part B genuinely stress-tests Part A. Apply PPM: −1, 0, +1, or +2. | Default PPM = 0. Only deviate if the relationship is clearly stronger or weaker than neutral engagement. |
| **4 — Calibration Check** | Consult the anchors you built in Section 7. Do your dimension scores align with the band the response is in? | Anchors verify scores; they don't replace them. Do not adjust scores just to match an anchor. Flag for a second grader if genuinely uncertain. |
| **5 — Record** | Log all six dimension scores, evidence notes, PPM, final score, and GUM level. | High-GUM items are flagged as "Score Confidence: LOW" in any reporting. |

---

## SECTION 10 — GRADER UNCERTAINTY METRIC (GUM)

A simple Low / Medium / High confidence tag applied to each scored item, reflecting how confident the grader is in what they scored — independent of the score itself. A grader can be highly confident in a low score, or genuinely uncertain about a high one. Track GUM across an assessment: an assessment with **zero** High-GUM flags across many items is itself a signal (see "GUM Avoidance" below) — it usually means the grader isn't engaging critically enough to notice their own uncertainty.

---

## SECTION 11 — COMMON GRADER ERRORS

| Error | Symptom | Correction |
|---|---|---|
| **Eloquence Bias** | High scores correlate with writing quality rather than dimensional evidence | Score the operation, not the prose. A well-written response describing the wrong thing scores 0–3. |
| **Anchor Anchoring** | Calibration anchors consulted before scoring; scores adjusted to match them | Phase 2 must complete before Phase 4. Anchors are verification, not prescription. |
| **PPM Inflation** | PPM averages +1.5 or higher across items | Most responses should score PPM = 0. A response that genuinely destabilizes its own Part A is uncommon by design. |
| **GUM Avoidance** | No High-GUM flags across a full assessment | At least a few items per assessment should generate genuine grader uncertainty. Flag them rather than smoothing over them. |
| **Collapse Avoidance** | All scores cluster in 5–7; no zeros, no 9s–10s | Strong responses on primary dimensions should reach 8–10. Absent dimensions score 0. Resist the pull toward the middle. |
| **Capstone Constraint Miss** | A synthesis/summary item allowed to introduce new material without penalty | If the assessment includes a "no new material" capstone item, cross-reference it against everything prior before scoring Structural Integrity on it. |

---

## SECTION 12 — ITEM DESIGN GUIDELINES

If you're writing new prompts to be graded with this rubric, the following patterns — extracted from what made the source instrument's twelve items work — are what actually produce gradable responses:

1. **Force real, current stakes.** A hypothetical, already-resolved, or low-stakes scenario lets respondents describe rather than perform. Ask about a decision they are actually facing or have recently faced.
2. **Remove the common escape hatches in the prompt language itself.** Explicitly close off "it depends," "I'd need more information," and similar deflections if the assessment is meant to test commitment under incomplete information.
3. **Build in a genuine Part B.** Part B should target a specific, real vulnerability in whatever Part A would naturally produce — not a generic "any objections?" follow-up. Design it to apply pressure to the *load-bearing* assumption, not a peripheral one.
4. **Ask for mechanism, not intention.** "What did you do" and "what were you trying to do" are different questions — the second lets respondents describe a goal instead of an operation. Ask for the operation.
5. **If including a capstone/synthesis item, make it materially constrained.** A rule like "nothing here may be new — everything must trace to a prior response" is what makes a synthesis item ungameable. Without that constraint, a fluent respondent can write a convincing-sounding synthesis that isn't actually derived from anything they said earlier.

---

## SECTION 13 — OPTIONAL: STRUCTURAL-READING MARKER

A non-scored, qualitative bonus mechanic, generalized from the source instrument's cipher design. Purpose: detect respondents who read the *instrument itself* structurally, as a side signal separate from the graded content.

**How to build one:** embed a pattern across the item set that only becomes visible if someone notices the item set is itself structured — e.g., the first letter of each item's title or epigraph spells something; the last word of each item's framing sentence, read in sequence, forms a phrase describing what the assessment is actually measuring. A useful design trick: leave one instance **syntactically incomplete** (a phrase that trails off oddly) — the friction is what prompts an attentive respondent to notice the pattern exists at all.

**Handling:** log discovery as a qualitative behavioral note (e.g., under Meta-Cognitive Depth or Cross-Domain Fluency in the candidate report). Do **not** add numeric points for it — it's an interesting signal about structural attention, not a substitute for the actual scored performance, and letting it affect the number invites people to hunt for the puzzle instead of doing the assessment.

---

## SECTION 14 — SCORING SHEET TEMPLATE (Parametric)

Complete one row per item. All six dimensions scored 0–10. PPM applied after dimension sum (or N/A for single-part items). Clamp: `max(0, min(60, sum + PPM))`.

| Item | SI | EH | SQ | F | CDF | MCD | Dim Sum | PPM | Final |
|---|---|---|---|---|---|---|---|---|---|
| Item 1 | _ | _ | _ | _ | _ | _ | __/60 | −1/0/+1/+2/N/A | __/60 |
| Item 2 | _ | _ | _ | _ | _ | _ | __/60 | −1/0/+1/+2/N/A | __/60 |
| … | | | | | | | | | |
| Item N | _ | _ | _ | _ | _ | _ | __/60 | −1/0/+1/+2/N/A | __/60 |
| **TOTAL** | | | | | | | | | **__ / (60×N)** |

*SI = Structural Integrity · EH = Epistemic Honesty · SQ = Synthesis Quality · F = Falsifiability · CDF = Cross-Domain Fluency · MCD = Meta-Cognitive Depth*

---

## APPENDIX — ADDITIONAL CONSIDERATIONS (not in the source instrument)

These are my own suggestions for hardening the rubric further, kept separate from the converted content above so it's clear what was generalized versus what's new:

- **Inter-rater reliability.** With six holistic dimensions and only three anchor bands each, agreement between independent graders on the same response is worth actually measuring (e.g., double-score a sample and check agreement) rather than assumed from the rubric's clarity alone.
- **Dimension correlation.** Synthesis Quality/Cross-Domain Fluency and Epistemic Honesty/Meta-Cognitive Depth are conceptually adjacent. If you ever have enough scored data, it's worth checking whether these six are functioning as six distinct signals or as two or three underlying factors viewed through six lenses — that would change how much weight the "average across six" total actually deserves.
- **Capstone weighting.** If a synthesis-style capstone item is meant to function as the keystone check on whether everything preceding it was genuine, consider whether it should be weighted more heavily than a flat 1/N share of the total, rather than counting exactly the same as every other item.
