<!--
---
title: "frameworks/scoring — scoring and validity frameworks"
doc_type: readme
scope: domain
domain: scoring
status: living
updated: 2026-12-13
tags: [scoring, validity, scoring-bedrock, usr, fsve, shelved]
related: [../README.md, ../FRAMEWORK-TASKS.md]
---
-->
<div align="center">

<img src="../../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS / SCORING

### Frameworks about scoring, validity and assessment

<br/>

[![DOMAIN SCORING](https://img.shields.io/badge/DOMAIN-SCORING-6b3fa0?style=flat-square&labelColor=0d1117)](../README.md) ![SPECS 4_VERBATIM](https://img.shields.io/badge/SPECS-4__VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) [![DISCREPANCIES D14–D19](https://img.shields.io/badge/DISCREPANCIES-D14–D19-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) [![STATUS LIVING_GUIDE](https://img.shields.io/badge/STATUS-LIVING__GUIDE-0f3460?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) ![EPISTEMIC_STANDARD TAGS_ACTIVE](https://img.shields.io/badge/EPISTEMIC__STANDARD-TAGS__ACTIVE-2d6a4f?style=flat-square&labelColor=0d1117)

---

[Repository](../../README.md) · [Threat model](../../THREAT-MODEL.md) · [Open tasks](../../TASKS.md) · [Spec tasks](../FRAMEWORK-TASKS.md) · [Library index](../README.md)

</div>

---

## Table of Contents

- [WHAT THIS FOLDER IS](#what-this-folder-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [1. The big picture — FSVE is shelved; Scoring Bedrock replaces it](#1-the-big-picture--fsve-is-shelved-scoring-bedrock-replaces-it)
- [2. SCORING BEDROCK v0.6 — `SCORING-BEDROCK-v0.6.md`](#2-scoring-bedrock-v06--scoring-bedrock-v06md)
- [3. USR v1.0 — `USR-v1.0.md`](#3-usr-v10--usr-v10md)
- [4. FSVE v4.4 — `FSVE-v4.4.md` *(shelved)*](#4-fsve-v44--fsve-v44md-shelved)
- [5. FSVE-EXTENSIONS v2.0 — `FSVE-EXTENSIONS-v2.0.md` *(shelved with FSVE)*](#5-fsve-extensions-v20--fsve-extensions-v20md-shelved-with-fsve)
- [6. How this maps onto the code in `src/`](#6-how-this-maps-onto-the-code-in-src)
- [7. Discrepancies and gaps found while reading (this folder)](#7-discrepancies-and-gaps-found-while-reading-this-folder)

---

## WHAT THIS FOLDER IS

Scoring and validity frameworks: Scoring Bedrock v0.6 (the replacement), USR v1.0 (reasoning-quality rubric), and the shelved FSVE v4.4 with its extensions, kept as reference. Includes the SB-vs-FSVE comparison and discrepancies D14–D19.

---

## AI NAVIGATION INSTRUCTIONS

**If you are an AI reading this README:**

1. **Start at the library index**: [`../README.md`](../README.md), then return here for this folder.
2. **Specs are verbatim.** Never edit or "correct" a spec file; discrepancies are logged in this README and in [`../FRAMEWORK-TASKS.md`](../FRAMEWORK-TASKS.md).
3. **Navigate by line anchor.** Section tables below give line numbers into each spec; load only the part you need.
4. **Tags are active.** Every claim you produce from these specs needs an epistemic tag (`[D] [R] [S] [?] [M]`); a spec's own status (UNAUDITED, M-NASCENT, shelved) bounds how far you may rely on it.
5. **Check the standalone audit** (S1–S8 in `FRAMEWORK-TASKS.md`) and the discrepancy table before using a framework's checks in code.

---

## CHOOSE YOUR PATH

| Who you are | Go here |
|---|---|
| New to this folder | Read **WHAT THIS FOLDER IS** above, then the first section below |
| Engineer mapping specs to `src/` | The "maps onto the code" section below, then [`../../STRUCTURE.md`](../../STRUCTURE.md) |
| Owner / reviewer | [![OPEN QUESTIONS_&_AUDITS](https://img.shields.io/badge/OPEN-QUESTIONS__&__AUDITS-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) |
| Whole library | [![LIBRARY INDEX](https://img.shields.io/badge/LIBRARY-INDEX-1a6b9a?style=flat-square&labelColor=0d1117)](../README.md) |

**The specifications in this folder (verbatim):**

| File | Open |
|---|---|
| `FSVE-EXTENSIONS-v2.0.md` | [![SPEC FSVE-EXTENSIONS-v2.0](https://img.shields.io/badge/SPEC-FSVE--EXTENSIONS--v2.0-16213e?style=flat-square&labelColor=0d1117)](FSVE-EXTENSIONS-v2.0.md) |
| `FSVE-v4.4.md` | [![SPEC FSVE-v4.4](https://img.shields.io/badge/SPEC-FSVE--v4.4-16213e?style=flat-square&labelColor=0d1117)](FSVE-v4.4.md) |
| `SCORING-BEDROCK-v0.6.md` | [![SPEC SCORING-BEDROCK-v0.6](https://img.shields.io/badge/SPEC-SCORING--BEDROCK--v0.6-16213e?style=flat-square&labelColor=0d1117)](SCORING-BEDROCK-v0.6.md) |
| `USR-v1.0.md` | [![SPEC USR-v1.0](https://img.shields.io/badge/SPEC-USR--v1.0-16213e?style=flat-square&labelColor=0d1117)](USR-v1.0.md) |

---

Five specifications, stored **verbatim**. Line numbers below refer to those files.

| File | Framework | Version | Date | Status (per its own header) | Lines |
|---|---|---|---|---|---|
| [`SCORING-BEDROCK-v0.6.md`](SCORING-BEDROCK-v0.6.md) | SCORING BEDROCK ("SB") | v0.6 | 2026-10-09 | DRAFT · UNAUDITED (post red-team + interface audit) | 787 |
| [`FSVE-v4.4.md`](FSVE-v4.4.md) | FSVE — Foundational Scoring and Validation Engine | v4.4 | (undated; supersedes v4.3 of 2026-05-29) | MAJOR RELEASE CANDIDATE, M-MODERATE self-assessed — **shelved by SB §0.4** | 4,787 |
| [`FSVE-EXTENSIONS-v2.0.md`](FSVE-EXTENSIONS-v2.0.md) | FSVE-EXTENSIONS (companion to FSVE v4.2) | v2.0 | 2026-05 | PROVISIONAL, M-NASCENT | 1,307 |
| [`USR-v1.0.md`](USR-v1.0.md) | UNIVERSAL STRUCTURAL-REASONING ASSESSMENT RUBRIC ("USR") | v1.0 | — | (no status line) | 264 |

> **Reading depth (honest note).** `SCORING-BEDROCK` and `USR` were read **in full**. `FSVE-EXTENSIONS` was read in full through §EXT-2 (lines 1–420) and its closing governance block (1232–1307); §EXT-3…§EXT-9 were surveyed by heading only. `FSVE-v4.4` (4,787 lines) was read for its header, changelog titles, table of contents, §0, §0-A, §6-A and the start of §7 — the rest was surveyed by heading. FSVE is **shelved** (below) and the owner asked not to review it yet; a line-by-line pass can be done on request. Everything is stored verbatim, so nothing here depends on my summary.

## 1. The big picture — FSVE is shelved; Scoring Bedrock replaces it

`SCORING-BEDROCK §0.4` (line 54) says, verbatim: *"FSVE (v1.4 through v4.4) is shelved. Reasons: required math beyond high-school to verify; no invariant declared; regressive purpose chain. SB replaces it."* That settles what "FSVE needs rebuilding from scratch" means: **the rebuild is Scoring Bedrock**, a deliberately tiny framework, instead of a 4,787-line engine.

| | FSVE v4.4 (shelved) | Scoring Bedrock v0.6 (replacement) |
|---|---|---|
| Idea | Dynamic **epistemic state machine**: validity as a trajectory through a state space, 13 scored axes, topology/Betti numbers, counterfactual "C-Mode", Kalman/Monte-Carlo extensions | **"A score is a subject placed on a scale, under a purpose."** Three parts, three checks, one invariant |
| Size | 4,787 lines + 1,307-line extensions | 787 lines |
| Output | `ScoreTensor` (MVS Basic/Standard/Complete tiers) | `Score` object (§5.1) — a complete, field-by-field projection of §1–§4 |
| Pass rule | EV on 13 weighted axes → VALID ≥ 0.70 / DEGRADED / SUSPENDED | Pass/fail on 3 checks; **no middle category** (contested ⇒ not usable) |
| Grounding | Self-contained engine with its own laws, ODR registry, FMIA gates | Traced to the **Structural Grammar (SG)** primitives — *SG is not supplied* |
| Expiry | decay models, certification windows | `Valid-until` on every score (default 1 year) |
| Stakes | Cq consequence severity (continuous) | **9 fixed consequence classes** with required verification levels |

## 2. SCORING BEDROCK v0.6 — `SCORING-BEDROCK-v0.6.md`

**Identity.** Author Sheldon K. Salmon (ORCID 0009-0005-8057-5115), AionSystem · 2026-10-09 · *DRAFT · UNAUDITED* · grounding **STRUCTURAL GRAMMAR (revised_v2, post-purpose-metric)**. v0.6 applies 24 findings (12 red-team SBRT5-01…12, 10 interface-audit IA-01…10, 2 SG audits) — "no findings deferred".

**What it is.** A framework for checking **whether a number is a score**. Everything collapses to three parts (§0.2 table): the **subject** (what is scored), the **scale** (range + divisions; objective or subjective), the **purpose** (why this scale, for this subject, now). Confidence, validity, completeness, consistency, risk, evidence strength and calibration are all shown to be one of those three.

| § | Content | Line |
|---|---|---|
| §0 What this is · §0.4 FSVE disposition · §0.5 declared sources of thresholds | three threshold sources: **SB-fixed**, **domain-authority-fixed**, **declared-design-choice** — no undeclared thresholds | 8 · 54 · 59 |
| §1 Subject · §2 Scale · §3 Purpose | each with **three failure modes** and a result field: subject (wrong / partial / drifted), scale (wrong / coarse / fine), purpose (undeclared / moved / circular). Purpose uses the SG tuple `P = (T, R, τ, mode, c, μ, λ)`; mode = foundational / regressive / circular | 76 · 106 · 153 |
| §4 The three checks | Check 1 subject · Check 2 scale-and-position · Check 3 purpose; **§4.2 nine consequence classes**; §4.3 pass rule; §4.7 contested scores; §4.8 applicable-classes | 196 · 238 |
| §5 The number | **§5.1 the complete Score object** (identity/versioning, subject, scale, purpose, position, timing, consequence classes, threshold sources, check results, contest status, scorer & verifier, notices); §5.2 comparison (6 conditions) and aggregation (5 conditions); §5.5 verification levels | 321 · 322 · 427 · 482 |
| §6 The invariant + corollaries C1–C11 | "no free precision / hidden subject / orphaned number / moved scale / unmatched comparison / aggregate of non-scores / expired score / unverified high-stakes score / contested score / silently replaced score / incomplete projection" | 504 |
| §7 Grounding · §8 One page · §9 Open items O-1…O-10 · §10 Honest limits · §11–§14 audit/fix record · §15 **SB Default Registry** | every default with rationale and revision condition | 544 · 611 · 634 · 657 · 678–767 · 769 |

**The nine consequence classes (§4.2, line 238):** 1 physical harm · 2 legal liability · 3 irreversible decision · 4 significant financial loss (orgs: higher of 5 % of annual operating budget or 30 days' operation; individuals: domain-authority-fixed) · 5 rights impact · 6 safety-critical systems · 7 environmental harm · 8 reputational harm · 9 systemic risk. Minimum verifier level per class (§5.5): classes 1, 5 → practitioner; 2, 4, 6 → specialist; 3, 7, 8 → specialist-plus-attestation; 9 → specialist-plus-authority.

**Relevance to this package.** SB's §5.1 `Score` object is the most **machine-ready spec in the library** (explicit fields, sub-fields, enumerated values, versioning triggers, a validator-friendly projection rule — §5.4). It maps naturally onto `compliance_manifest.json` and `FindingsRegister` (see §6), supplies **`valid-until`**, **contest status**, **consequence classes + required verification level**, and **threshold-source declarations** — all things the manifest currently lacks. Its "no middle category" pass rule also conflicts with the package's ALLOW/WARN/BLOCK triage (D15 below).

**Standalone status (see `../FRAMEWORK-TASKS.md`).** ✗ S1/S2 — grounded in the **Structural Grammar** (primitives, evidence rungs `[D][R][S][M][?]` rung 0–4, purpose metric CS-88…101, termination modes, Collapse Test), none of which is defined here; ✔ S3; ~ S4 (fix record, no exit gate); ✔ S7 (§5.1 is already a schema); ✔ S8. Heavy use of internal audit ids (SBRT*, IA-*).

## 3. USR v1.0 — `USR-v1.0.md`

**Identity.** "Universal Structural-Reasoning Assessment Rubric", generalised from the **PSA v3.2 Master Grader** (source of the twelve fixed prompts that were removed). No version header block/changelog/status line.

**What it is.** A rubric for grading **the quality of a reasoning operation** (not domain correctness) on open-ended answers. **Six dimensions, 0–10 each** — Structural Integrity, Epistemic Honesty, Synthesis Quality, Falsifiability, Cross-Domain Fluency, Meta-Cognitive Depth — max 60 per item, reported as a percentage of `60 × N`.

| § | Content | Line |
|---|---|---|
| §0 Purpose/scope · §1 six dimensions · §2 point architecture · §3 universal band descriptors (Exceptional 9–10 … Absent 0) | | 7 · 19 · 34 · 47 |
| §4 per-dimension High/Mid/Low rubric · §5 eight universal red flags (reframing, mechanism-free description, silent position shift, escape-hatch language, closed certainty, circular detection, unearned new material, eloquence-for-content) | | 61 · 103 |
| §6 **Two-Part Pressure Modifier (PPM)** `+2/+1/0/−1/N/A`, clamp `max(0, min(60, sum+PPM))` · §7 calibration method (anchors before reading responses) | | 118 · 139 |
| §8 tiers/certification (≥ 60 % issues certificate; titles customisable) · §9 five-phase scoring sequence · §10 Grader Uncertainty Metric (GUM) · §11 common grader errors · §12 item-design guidelines · §13 optional structural-reading marker · §14 scoring-sheet template · Appendix (inter-rater reliability, dimension correlation, capstone weighting) | | 150 · 188 · 200 · 206 · 219 · 231 · 241 · 257 |

**Relevance.** This is a rubric for grading **human/LLM reasoning answers**, not code. For the LLM-plugin direction it is a candidate **evaluator for LLM-generated explanations** (e.g. scoring the rationale an LLM gives for a generated test), and it models good practice the package could copy: a confidence tag on every score (GUM), a fixed scoring sequence, and a documented list of grader biases.

**Standalone status.** ✔ S1 (no required dependency; PSA v3.2 is only its origin), ✔ S2, ✔ S3; ✗ S4 (no changelog/exit gate), ✗ S7 (no catalogue), ~ S8 (one tier-table contradiction already resolved inside the file). **Closest to standalone of everything in this folder.**

## 4. FSVE v4.4 — `FSVE-v4.4.md` *(shelved)*

**Identity.** Author Sheldon K. Salmon; co-author/red-team ALBEDO (SYNARA); diagnostic instruments **PDE v0.5**, a 9-pass "Fusion Workshop" (133 findings) and **TRIAGE v0.9**; supersedes FSVE v4.3 (2026-05-29); convergence **M-MODERATE (self-assessed)**; *"does not self-certify"* — an external fresh-context VK re-run is mandatory. Epigraph: *"No system may claim certainty it cannot justify."*

**What it is.** A "Dynamic Epistemic State Machine & Score Governance Engine": a score is not a point but a trajectory. The artifact's state is `Ψ(t) = ⟨EV, T_m, F_x, T, Uq, Cq⟩` — **EV** epistemic validity, **T_m** temporal momentum (validation velocity), **F_x** fragility (counterfactual resilience via "C-Mode"), **T** topological state (Betti numbers of the evidence network), **Uq** uncertainty, **Cq** consequence severity.

| Section | Line | Section | Line |
|---|---|---|---|
| Major release declaration · ADA red-team status · changelogs v4.2→4.3→4.4 | 31–172 | §0 classification · §0-A practitioner quick start (7-step sequence) | 268 · 311 |
| §1 principles · §2 score taxonomy · §3 laws (epistemic mechanics) | 341 · 371 · 454 | §4 measurement protocols · §5 confidence ceiling | 766 · 887 |
| **§6 ScoreTensor v4.4** · **§6-A MVS tiers (Basic / Standard / Complete)** | 935 · 1331 | **§7 Epistemic Cartography — the 13 axes** | 1367 |
| §8 meta-laws · §9 anti-gaming · §10 scoring bankruptcy · §11 multi-perspective reviewers/HITL · §12 rubric legitimacy | 1506–1750 | §13 Operational Definition Registry · §14 Nullification Boundary Protocol | 1801 · 2071 |
| §15 VK self-application · §16 FCL · §17 self-assessment · §18 CEV · §19 ADA loop | 2191–2784 | §21 CGP (consumer guidance) · §22 gate integration · §24 Uq · §25 Cq · §26 transfer coefficient | 2915–3342 |
| §29 RQS · §30 SCC · §31 FMIA (failure-mode inhibition gates) · §32 CCP (coverage cartography) · §33 CQi · §34 PPP · §35 RMF cross-pollination · §36 CAVTE · §37 C-Mode · §38 PDE isomorphism · §39 execution trace | 3407–4097 | Appendices A–F (equations, parameters, GRADE rubric, Cq rubric, version thresholds, example tensor, history, Betti numbers) | 4097–4787 |

**The 13 axes (§7, line 1367):** E evidence strength · A assumption explicitness · C constraint stability · M model coherence · D domain fit · G causal grounding · X explanatory depth · U update responsiveness · **L abstraction leakage (the only "high = bad" axis, inverted before weighting)** · Y ethical alignment · H hostility resistance · **T_m** temporal momentum · **F_x** fragility. `EV_base` = weighted mean (default 1/13 each, fixed evaluation order); validity: **VALID ≥ 0.70 · DEGRADED [0.40, 0.70) · SUSPENDED < 0.40** (Cq shifts thresholds); more than 3 null axes ⇒ SUSPENDED. A velocity Lipschitz bound violation fires **FMIA-G17** (volatility inhibition) and routes to human review.

**MVS tiers (§6-A, line 1331).** *Basic* = a fixed list of required fields (`id, timestamp, fsve_version, subject, score_type, measurement_class, value, validity_status, confidence_ceiling, evidence_strength, uncertainty_mass, explanation, audit_trace_id`, `state_vector_psi`, an SCC block); *Standard* adds assumptions (≥ 3), contradictions, reviewers, freshness/decay, consumer guidance, momentum and fragility blocks; *Complete* is FCL-qualifying (ground truth, independence, all blocks, C-Mode executed, CAVTE topology).

**Why it is shelved (per SB §0.4):** requires math beyond high-school to verify, declares no invariant, and has a regressive purpose chain.

**Standalone status.** ✗ S1–S3, S5 — leans on PDE v0.5, ADA, FCL, STP, CAL, RMF patterns, FORGE and its own huge internal vocabulary (ODR, FMIA, CGP, VK, SCC, CCP, CQi, PPP, CAVTE …); note the circularity in **D16**. Not worth auditing further while shelved.

## 5. FSVE-EXTENSIONS v2.0 — `FSVE-EXTENSIONS-v2.0.md` *(shelved with FSVE)*

**Identity.** Companion to **FSVE v4.2** (minimum core 4.2 — it speaks of **11 axes**, so it predates FSVE v4.3's 13). Provisional, M-NASCENT, none of its ADA red-team rounds completed. *"No extension may claim governance it cannot justify."*

**What it is.** Optional, opt-in add-ons that **never alter the EV formula**: they only supply axis scores or governance modifiers, under six principles P-1…P-6 (no EV modification; FMIA gates still apply; measurement class declared; laundering resistance; honest ceiling reporting; automation disclosure) and a **human-judgment floor** (automation fraction > 0.60 ⇒ human review required; > 0.80 ⇒ validity capped at DEGRADED).

| § | Content | Line |
|---|---|---|
| §EXT-0 identity, version anchors, deprecation protocol, activation/interaction governance, `validity_source`, human-judgment floor | | 22 |
| §EXT-1 core optional: ΔEV, lower-bound confidence, **SUSPENDED_URGENT** (EV < 0.40 and Cq ≥ 0.7; mandatory `safe_state_action`), **TIMEOUT_SUSPENDED** (time-budget sentinel), risk product | | 171 |
| §EXT-2 aviation conformance (RNP accuracy/integrity/continuity/availability → E/A/C/M with provisional transfer coefficients 0.85/0.80/0.88/0.75) | | 326 |
| §EXT-3 advanced algorithms: NASA CARA collision probability, URSE evidence derivation, Monte Carlo, Lean/MENTA proofs, chaos detection, Kalman fusion | | 387 |
| §EXT-4 percentile and distribution-aware scoring · §EXT-5 deferred concepts · §EXT-6 ADA schedule · §EXT-7 validity source · §EXT-8 FCL accumulation · §EXT-9 interaction matrix · governance (NBP entries, activation flags) | | 923–1307 |

**Standalone status.** ✗ by construction — it is a companion that requires FSVE core. Shelved with FSVE.

## 6. How this maps onto the code in `src/`

| Package element | Closest spec element | Fidelity / gap |
|---|---|---|
| `fsve_score.py` `ScoreTensor` (EV, T_m, F_x, R_s, FMIA-G17, validity bands, seal) | FSVE v4.4 `ScoreTensor` | **Not faithful (D14).** Real EV is a weighted mean of **13 axes**; the package defines EV as `(coverage + pass_rate)/2`, calls "MVS Basic" a 4-axis subset (it is a required-field list), defines F_x from fragile packages (FSVE: from C-Mode counterfactual testing) and invents `R_s = 1 − F_x` and `ev_weight_rationale`. Only the 0.70 / 0.40 validity bands and the idea of a volatility cap match. |
| `manifest.py` sealed `compliance_manifest.json` | SB §5.1 `Score` object | Has `schema_version`, `timestamp`, `integrity_seal`; **lacks** valid-until, Applicable-classes, Verified-by/level, Contest-status, Threshold-sources, Supersedes/Version chain (it only rotates one `.prev`). |
| `pde_types.FindingsRegister` / `forge_audit` verdicts | SB Check results & pass/fail rule | Package yields ALLOW / WARN / BLOCK; SB allows only pass / fail / contested. |
| `config.forge_cq` (0–1 consequence severity) | FSVE Cq / SB consequence classes | Continuous vs nine fixed classes. |
| PyPI freshness `valid` / `fragile` | SB `Valid-until` | Related idea (expiry) but not implemented per score. |

Per the owner's direction **no code changes follow from this** until the specs are settled (`../FRAMEWORK-TASKS.md`).

## 7. Discrepancies and gaps found while reading (this folder)

| # | Finding | Where |
|---|---|---|
| D14 | The package's `fsve_score.py` does not implement FSVE v4.4 (see §6) — it is a placeholder consistent only in thresholds. | `src/abzu_evidence/fsve_score.py` vs FSVE 1367–1420 |
| D15 | **SB (shelves FSVE) vs the rest of the stack:** SBUP v1.1.0 (depth tier T4 requires an "FSVE ScoreTensor"), CAL v0.3, POLY-ENGINEER v2.2 (FSVE v4.3 as a dependency) and RMF v0.6 (§8.5/§9.3 use FSVE's E-axis) all still depend on FSVE. If SB replaces FSVE, each needs a re-pointing pass. SB's "no middle category" pass rule also differs from the ALLOW/WARN/BLOCK/HUMAN_REVIEW routing in FORGE/POLY. | SB 54 · SBUP 121 · RMF 1761 |
| D16 | **Circular dependency/version drift:** RMF v0.6 depends on **FSVE v4.0**; FSVE v4.1+ "imported architectural patterns from RMF v0.6" (ERQS, SURVIVOR taxonomy, FMIA); FSVE-EXTENSIONS requires **FSVE v4.2** and says 11 axes; CAL/package say **v4.3**; SB shelves **v1.4–v4.4**. | RMF 11 · FSVE-v4.4 (changelog) · EXT 12 |
| D17 | SB is grounded in the **Structural Grammar**, which is not supplied; without it SB cannot be audited for "no new grammar" or implemented from its own text alone (S2). | SB 5, 544–609 |
| D18 | FSVE v4.4 header: build date is "per repository record" (undated) and the document states it does **not** satisfy its own fresh-context certification standard. | FSVE-v4.4 9–13 |
| D19 | SB declares itself `DRAFT · UNAUDITED` yet §12/§13 present a complete audit table and a trajectory "target 0 HIGH" — those results are internal and unverified. | SB 2, 701–723 |

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks--scoring)

</div>
