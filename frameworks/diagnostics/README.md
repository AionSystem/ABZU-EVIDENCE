<!--
---
title: "frameworks/diagnostics — risk, failure and review-gate frameworks"
doc_type: readme
scope: domain
domain: diagnostics
status: living
updated: 2026-12-13
tags: [diagnostics, risk, failure-codes, pde, mpte, pce, octopus, plimsoll]
related: [../README.md, ../FRAMEWORK-TASKS.md, ../../src/abzu_evidence/pde_types.py]
---
-->
<div align="center">

<img src="../../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS / DIAGNOSTICS

### Risk, failure and review-gate frameworks

<br/>

[![DOMAIN DIAGNOSTICS](https://img.shields.io/badge/DOMAIN-DIAGNOSTICS-6b3fa0?style=flat-square&labelColor=0d1117)](../README.md) ![SPECS 5_VERBATIM](https://img.shields.io/badge/SPECS-5__VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) [![DISCREPANCIES D53–D66](https://img.shields.io/badge/DISCREPANCIES-D53–D66-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) [![STATUS LIVING_GUIDE](https://img.shields.io/badge/STATUS-LIVING__GUIDE-0f3460?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) ![EPISTEMIC_STANDARD TAGS_ACTIVE](https://img.shields.io/badge/EPISTEMIC__STANDARD-TAGS__ACTIVE-2d6a4f?style=flat-square&labelColor=0d1117)

---

[Repository](../../README.md) · [Threat model](../../THREAT-MODEL.md) · [Open tasks](../../TASKS.md) · [Spec tasks](../FRAMEWORK-TASKS.md) · [Library index](../README.md)

</div>

---

## Table of Contents

- [WHAT THIS FOLDER IS](#what-this-folder-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [1. PDE v0.6 — `PDE-v0.6.md`](#1-pde-v06--pde-v06md)
- [2. MPTE v1.2 — `MPTE-v1.2.md`](#2-mpte-v12--mpte-v12md)
- [3. PCE v0.1 — `PCE-v0.1.md`](#3-pce-v01--pce-v01md)
- [4. OCTOPUS v1.3 — `OCTOPUS-v1.3.md`](#4-octopus-v13--octopus-v13md)
- [5. PLIMSOLL v1.1.0 — `PLIMSOLL-v1.1.0.md`](#5-plimsoll-v110--plimsoll-v110md)
- [6. How this maps onto the code in `src/`](#6-how-this-maps-onto-the-code-in-src)
- [7. Discrepancies and gaps found while reading batch 7](#7-discrepancies-and-gaps-found-while-reading-batch-7)

---

## WHAT THIS FOLDER IS

PDE (12 domains × 5 variants × 2 channels), MPTE (faults in PDE's own output), PCE (low-frequency failure paths), OCTOPUS (seam-finding red team) and PLIMSOLL (evidence ceiling and floor, severity bright lines, R-codes).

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
| `MPTE-v1.2.md` | [![SPEC MPTE-v1.2](https://img.shields.io/badge/SPEC-MPTE--v1.2-16213e?style=flat-square&labelColor=0d1117)](MPTE-v1.2.md) |
| `OCTOPUS-v1.3.md` | [![SPEC OCTOPUS-v1.3](https://img.shields.io/badge/SPEC-OCTOPUS--v1.3-16213e?style=flat-square&labelColor=0d1117)](OCTOPUS-v1.3.md) |
| `PCE-v0.1.md` | [![SPEC PCE-v0.1](https://img.shields.io/badge/SPEC-PCE--v0.1-16213e?style=flat-square&labelColor=0d1117)](PCE-v0.1.md) |
| `PDE-v0.6.md` | [![SPEC PDE-v0.6](https://img.shields.io/badge/SPEC-PDE--v0.6-16213e?style=flat-square&labelColor=0d1117)](PDE-v0.6.md) |
| `PLIMSOLL-v1.1.0.md` | [![SPEC PLIMSOLL-v1.1.0](https://img.shields.io/badge/SPEC-PLIMSOLL--v1.1.0-16213e?style=flat-square&labelColor=0d1117)](PLIMSOLL-v1.1.0.md) |

---

Frameworks that **find, classify and gate defects** in artifacts and in the review process itself. This is the closest domain in the library to the package's north star ("risk and failure codes"): PDE is the schema the package's `pde_types.py` was written from, and the other four are adversarial/diagnostic instruments that sit around it.

| File | Framework | Version | Date | Status (own header) | Lines |
|---|---|---|---|---|---|
| [`PDE-v0.6.md`](PDE-v0.6.md) | PELLUCID DIAGNOSTIC ENGINE ("PDE") | v0.6 (supersedes v0.5) | July 2026 | Standalone · UNAUDITED (build-lineage only) · no certification issued | 1,613 |
| [`MPTE-v1.2.md`](MPTE-v1.2.md) | META-PDE TAXONOMY EXTENSION ("MPTE") | v1.2 (fuses v1.0 + v1.1) | August 2026 | ACTIVE · pre-production only pending independent validation | 1,769 |
| [`PCE-v0.1.md`](PCE-v0.1.md) | PELLUCID CASCADE ENGINE ("PCE") | v0.1 | `[CURRENT DATE]` (unfilled) | M-NASCENT — first specification, no red team | 594 |
| [`OCTOPUS-v1.3.md`](OCTOPUS-v1.3.md) | OCTOPUS — Adversarial Boundary & Escape Protocol | v1.3 | 2026-08-28 | ACTIVE — Revised | 528 |
| [`PLIMSOLL-v1.1.0.md`](PLIMSOLL-v1.1.0.md) | PLIMSOLL — disposition-proportionality and consequence-severity gate (formerly PROPORTION v1.0.0) | v1.1.0 | — | Self-disposition **OPEN QUESTION (rung 1), severity S1** | 1,022 |

> **Reading depth.** All five read **in full**, line by line. Line numbers below are for the stored (verbatim, never edited) copies.

**How they fit.** PDE scans an *artifact* through 12 domains × 5 variants × 2 channels and emits a Findings Register. **MPTE** scans PDE's *output* for definition and taxonomy faults. **PCE** hunts the low-frequency failure paths PDE/ITF miss. **OCTOPUS** attacks the *seams* between clauses. **PLIMSOLL** gates how strongly any conclusion may be stated and who may clear it.

---

## 1. PDE v0.6 — `PDE-v0.6.md`

**Identity.** Architect Sheldon K. Salmon; built by Claude "under PROTOCOL v3.3 with LUDIC v4.0 and RESEARCH v2.0 active"; **Dependencies: None (standalone)** — companion bindings live in Annexes A–C only. Supersedes PDE v0.5 (dispositioned in §M). **Status: UNAUDITED**; a separated fresh-context self-scan including a Diff-Scan of v0.5→v0.6 is still owed (§17).

**What it is.** "Pre- and post-stack diagnostic instrument." Every artifact is inspected through **12 domains** (Gaps, Vulnerabilities, Risks, Loopholes, Weaknesses, Oversights, Failures, Blind Spots, Shortcomings, Breaches, Flaws, Exposures), **5 "pellucid" variants** (V1 conceptual … V5 granular), and **two channels** (Presence: what is there that should not be; Absence: what is missing). Output is a **Findings Register** (YAML, full field schema), a severity **census**, an optional score (**PDES**), a heatmap and a **ScoreTensor**. v0.6's headline change is the **Execution Substrate Layer (§S)**: every scan declares `SCRIPTED`, `LLM-SESSION` or `HYBRID`, and *every numeric output is computed, banded, counted, or omitted accordingly* — an LLM operator may **not** emit decimal confidences, PDES, hashes or signatures it cannot measure. It adds **Diff-Scan (§20)**: a version pair plus its migration table is the artifact, and every "carried/kept/merged" claim is a testable assertion (any silent change ⇒ finding ≥ HIGH).

| Part | Line |
|---|---|
| Handshake · changelog · red-team record PD-01…11 | 15 · 33 · 56 |
| **§S Execution Substrate Layer** (field-behaviour table) | 84 |
| §0 purpose · §1 definitions · §2 twelve domains · §3 five variants | 118 · 144 · 200 · 225 |
| **§4 scoring** (severity census; compounding formula for SCRIPTED/HYBRID; uncertainty mass; cross-domain score) | 247 |
| **§5 scan protocol** (checklist, domain scan, dedup with corroboration weighting, **Findings Register schema §5.4**, canonical `finding_hash` §5.6, log, sandboxing, certification lifecycle §5.11, incremental scan, FNR calibration, three-store sync) | 302 |
| §6 ACK protocol & framework conflicts · §7 Phase-2 entry & escalation · §8 Phase-2 scan, exit conditions, deep scrub | 683 · 726 · 758 |
| §9 heatmap (ANSI + JSON, `heatmap_schema_version` semver) · §10 certification tiers · §11 self-application under verifier separation | 831 · 911 · 953 |
| §12 NBP-PDE-01…11 · **§13 ScoreTensor** · **§20 Diff-Scan** · §14 limits · §15 legal · §16 roadmap · §17 certification record · §18 multi-operator conflicts · §19 cross-domain synthesis | 978 · 1019 · 1093 · 1133 · 1161 · 1173 · 1187 · 1203 · 1221 |
| Annexes A–C (CORE v3.3, LUDIC v4.0 GAUNTLET, legacy stack) · Appendices A–F · §M migration · integrity record | 1276 · 1321 · 1502 · 1564 |

**Relevance — very high.** This is the **authoritative spec for the package's `pde_types.py`** (which cites "PDE v0.5 §5.4/§5.6/§5.7"). Confirmed matching: the 12 domains + `INTER_DOMAIN`, the 8 resolution statuses, the 0.65 confidence floor, the SHA-256 `finding_hash` over `finding_id, scan_pass, domain, variant, artifact_region, severity, finding, evidence`, falsification difficulty 1–5. **Not matching:** see D53. Its **substrate rule** is exactly the honesty the package now applies to the placeholder `fsve_score` (D14) — and PDE says what the package should do: declare the substrate and band anything it cannot measure.

**Standalone status** (`../FRAMEWORK-TASKS.md`): ✔ S1 (explicit), ✔ S3 (annexes), ✔ S4 (migration table, certification record, red team), ✔ S7 (the strongest schema set in the library: register, ScoreTensor, JSON heatmap with semver rules), ~ S2/S8 (lineage references to PROTOCOL v3.3 / LUDIC v4.0 / RESEARCH v2.0, all since superseded — D65).

---

## 2. MPTE v1.2 — `MPTE-v1.2.md`

**Identity.** Architects Salmon & ALBEDO; "Sovereign Meta-Diagnostic Instrument"; a **consolidation** of MPTE v1.0 (a 4,172-line spec, not supplied) and v1.1 (a 605-line patch) — the Fusion Note documents two defects the fusion itself caught (an "Amplification Score" name collision, and certification-suspension wording that bypassed Governance Rule GL-4). **Mandatory dependency: PDE v0.5**; governed by "Protocol v3.2"; optional FSVE v4.3, CAL v1.1. Self-application done by the instrument's author only; **independent validation pending** (§10.9).

**What it is.** A *meta*-diagnostic: it never scans artifacts, only PDE's findings, definitions and governance. **12 meta-domains** (Definition Fracture, Taxonomy Drift, Scope Collision, Intent–Form Mismatch, Meta-Loophole, Recursive Blind Spot, Semantic Slippage, Governance Misfit, Temporal Rot, Instrument–Artifact Mismatch, Interaction Latency, Self-Reference Hazard) × **3 meta-variants** (Structural, Governance, Temporal). A 9-layer **Branching Engine** turns each PDE finding into **collisions** (atomic contradictions of six types) and **fractures** (patterns of collisions), recursive to `max_meta_depth = 2`, branching capped at **MBF = 8**. Meta-severity is monotone (never lowered). **Cross-Domain Amplification** uses a discrete Amplification Score (0–4) and a Systemic Amplification Index. MPTE may **recommend** but not execute certification suspension (GL-4).

| Part | Line |
|---|---|
| Fusion Note · red-team changelog (F-001…20, SAR, MF) | 21 · 39 |
| §0 purpose/design principles · §1 definitions · §2 meta-domains · §3 meta-variants + compatibility matrix | 83 · 161 · 258 · 461 |
| §4 input/output schema · §5 branching engine · §6 collision & fracture engines | 539 · 695 · 846 |
| §7 meta-severity · §8 cross-domain amplification · §9 integration with PDE and Protocol v3.2, routing | 988 · 1065 · 1199 |
| §10 self-application · §11 limitations · §12 integrity record, CCF falsification conditions | 1315 · 1426 · 1529 |
| §13 changelog v0.1→v1.2 · §M reconciliation table · integrity record | 1593 · 1654 · 1727 |

**Relevance.** MPTE's job — find *definition collisions and taxonomy drift in a diagnostic system's own tables* — is the right lens for the package's own known fault **D6** (`cal_gate.py` check ids do not match the CAL spec) and for the discrepancies this library keeps finding between frameworks (D31, D38, D48: tag vocabularies). A future "audit the check catalogue" mode could run MPTE-style collision/fracture detection over the package's own check tables.

**Standalone status:** ✗ S1/S2/S3 (PDE v0.5 mandatory; Protocol v3.2 module registry), ✔ S4, ✔ S7 (meta-finding, collision and fracture schemas), ✗ S8 (D54, D55, D62, D63).

---

## 3. PCE v0.1 — `PCE-v0.1.md`

**Identity.** Architects Salmon & ALBEDO; **M-NASCENT, first specification, red team not yet applied**; governed by SBUP v1.1.0; "Workshop 4 (Temper)"; mandatory pre-engagement **SAR v0.2**; fires after ITF v0.1; consumes PDE v0.6. Extracted from a conversation with another model (its integrity record says so).

**What it is.** A framework for the **low-frequency, high-consequence failure paths** ("pellucid zone") that frequency-driven instruments miss, argued from Bayesian prediction error (Friston), fault-tree analysis with a **latent incubation period** added, long-tail risk, and an "asymmetric density advantage" (an AI holds the whole failure corpus). Five instruments: **PDI** (find low-frequency/high-consequence candidates), **LICM** (multi-step cascades whose latent period exceeds the monitoring window), **ADM** (mine historical failures for structural analogies), **FFND** (**fight-or-flight node** detection: where data runs out and the system hallucinates, collapses, defaults or refuses), **GAF** (force the finding to surface with a paper trail). Output: a *Pellucid Cascade Report*. ECR bands HIGH / MODERATE / LOW / FRAGILE with degradation caps.

| Part | Line |
|---|---|
| What PCE is · theoretical foundation · scope | 22 · 52 · 161 |
| Pre-engagement gate (SAR FTT-1/2/7/10, attestation) · intake (4 layers) | 188 · 230 |
| Instruments 1–5 (PDI, LICM, ADM, FFND, GAF) | 259 |
| Execution sequence · stack position · relationships | 424 · 476 · 495 |
| ECR · what PCE is not · open items v0.2 · integrity record | 507 · 524 · 550 · 578 |

**Relevance.** **FFND's four default behaviours — hallucination, structural collapse, fallback to priors, refusal without explanation — are a ready taxonomy of LLM failure modes** for the plugin's failure codes. LICM's "compound effect of individually minor steps" matches PDE §19 and PLIMSOLL's Aggregate-Load.

**Standalone status:** ✗ S1 (SAR v0.2 mandatory; ITF; PDE v0.6; SBUP), ✗ S2/S3, ~ S4 (integrity record, but "Red team applied: NO"), ✗ S7 (no register schema), ✗ S8 (D60, D61).

---

## 4. OCTOPUS v1.3 — `OCTOPUS-v1.3.md`

**Identity.** Architect Salmon; 2026-08-28; "philosophy layer and an optional instrument that can be loaded inside any workshop"; no dependency list. v1.3 records two self-application passes, a **LEGAL v3.1 cross-check** (15 methods) and a **Bedrock Protocol Stack cross-check** (one shape only, so itself UNDER-TESTED).

**What it is.** A red-team method modelled on octopus escape: **find the seam, not the wall.** A *seam* is any joint where two parts of a document meet (definition→obligation, clause→clause, threshold→trigger, annex→main text). Five stages — **Boundary Mapping, Seam Testing (the Squeeze), Shape-Shifting, Escape Path, Re-Seal Test** — over six **shapes** (Vendor, Regulator, Integrator, Customer, Foreign Actor, Insurer). Rules: never the same shape twice in a row; **≥2 shapes must break a seam to escalate to S3+**; a seam tested under fewer than six shapes without a logged justification is **UNDER-TESTED**, not cleared; document verdicts SEALED / PARTIALLY SEALED / NOT SEALED / **COVERAGE INSUFFICIENT**.

| Part | Line |
|---|---|
| §0 purpose · §1 metaphor (with honest note on what is and isn't documented octopus behaviour) | 13 · 25 |
| §2 DNA: Seam, Squeeze, Shape, Escape Path, Re-Seal Test, **Seam Finding Record §2.6**, **Coverage Requirement §2.7** | 39 |
| §3 five stages · §4 AION pipeline integration · **§5 verdict + decision rule** | 144 · 292 · 311 |
| §6 protocol notes · §7 worked example · §8 version log | 334 · 347 · 365 |
| §9 self-application, LEGAL cross-check, Bias Register, Bedrock cross-check · §10 handoff | 375 · 504 |

**Relevance.** The **Seam Finding Record** and the *coverage* rule (don't let "we ran 5 of 6 lenses" masquerade as "ran all 6") are directly reusable for the package's own results: every gate/finding should record which lenses ran. The six **shapes** are adversarial personas comparable to POLY-ENGINEER's roles. **Standalone status:** ✔ S1, ✔ S2, ✔ S3, ✔ S4, ~ S7 (record template only), ~ S8 (D56, D64) — **best standalone of the five**.

---

## 5. PLIMSOLL v1.1.0 — `PLIMSOLL-v1.1.0.md`

**Identity.** Author AionSystem / Sheldon K. Salmon; "Standalone specification, plain markdown"; **supersedes PROPORTION v1.0.0** after a red team (Appendix A maps all 18 findings). **Self-disposition: OPEN QUESTION (rung 1), severity S1 Catastrophic** — the framework applies its own rules to itself and concludes it cannot clear itself.

**What it is.** A **build standard and hostile verification gate for review artifacts**, built on one rule: *a disposition may be neither stronger nor weaker than the evidence permits* (ceiling **and** floor), with **rigor derived from consequence severity, not chosen**. Key mechanics: a **disposition ladder** (rung 1 OPEN QUESTION … rung 5 CONFIRMED) capped by an **evidence ladder** (ASSERTED → CITED → VERIFIED → DERIVED → DEMONSTRATED → REPRODUCED → REPRODUCED-AT-SCALE → FORMALLY-PROVEN); **severity S1–S4 with bright-line tests** (S1 Catastrophic … S4 Negligible); **three-role separation** (builder / verifier / certifier — the verifier never "clears"); **three-axis independence** (lineage, selection, frame — AI reviewers must differ in model family *and* developing organization); **blind-first derivation** before reading the prior role's reasoning; **16 verifier checks** (BREAK / FLAG / PASS); an **Aggregate-Load formula** for silent accumulation; a **stopping rule** for time-critical decisions; certification **expiry and revocation**; **nine review-failure codes R-01…R-09** (+ R-05.1–.4 formation domains) and a separate **F-code** register for defects in the framework itself.

| Part | Line |
|---|---|
| §0 the nine review failures · §1 definitions (inputs, object class, **severity bright lines §1.4**, independence §1.5, adjudication §1.6–1.7) | 26 · 44 |
| §2 ceiling/floor/risk matrix/reconciliation · §3 evidence-class ladder | 144 · 196 |
| §4 build standard (gates A–H, hazard-ID method, time-criticality, reviewer-state attempt-and-report, **Aggregate-Load §4.8**) | 235 |
| **§5 verifier/certifier gates** (16 checks, fallbacks, solo operation) · §6 output schemas · §7 artifact contract | 397 · 492 · 619 |
| §8 self-application · §9 lifecycle (expiry, revocation, retirement) · §10 one-line test | 651 · 707 · 768 |
| §11 formation-failure domains · §12 glossary, **R-codes**, **F-codes** | 781 · 847 |
| Self-disposition · Appendix A change log · Appendix B constants register | 946 · 962 · 995 |

**Relevance — very high for the risk/failure-code goal.** The **R-codes (R-01…R-09)** are a ready-made *code scheme for review failures*, and the **severity bright lines** are the only severity definition in the library with testable boundaries. The **ceiling/floor rule** matches the package's honesty rules (a bypass is "NOT evidence the code is clean"); the **three-role separation** maps onto gate (builder) / council (verifier) / human (certifier) — and PLIMSOLL §1.5 says reviewers chosen by the builder are not independent, which is precisely the **D2 "council weighting"** disclosure. Appendix B registers every constant as an *uncalibrated design choice* — the model the library's other specs should follow (D43).

**Standalone status:** ✔ S1, ✔ S2, ✔ S3, ✔ S4, ✔ S7 (verifier and certification report schemas), ~ S8 (D56–D59, D66).

---

## 6. How this maps onto the code in `src/`

| Package element | Spec | Fidelity |
|---|---|---|
| `pde_types.PDEFinding` / `FindingsRegister` | PDE §5.4, §5.7, Appendix A | **partial** — field names and enums match; `substrate`, `GAUNTLET`, `MIGRATION_OMISSION`, `scan_mode`, schema versions absent (D53) |
| `pde_types._compute_finding_hash` | PDE §5.6 | **matches** the field order; adds `errors="surrogatepass"` (package fix, not in spec) |
| `pde_types.CONFIDENCE_FLOOR = 0.65` | PDE §4.1.1 | matches |
| `pde_types.compute_pdes` (weights 1.0/0.6/0.3/0.1, `tanh`) | PDE §4.1, §13 | **differs** — spec: base 0.90/0.75/0.50/0.20 × confidence, iterative compounding, mean over domains (D53) |
| `build_register` certification thresholds (PDES < 0.30 / 0.60; CRITICAL blocks) | PDE §8.2 (Phase-2 resolution rate ≥ 0.90 / 0.70 …) | **differs** (D53); the "CRITICAL blocks" policy is consistent in spirit |
| `forge_audit` bypass → HUMAN_REVIEW | PLIMSOLL ceiling rule, PDE §S | consistent in spirit |
| `fsve_score.py` (placeholder) | PDE §S field-behaviour table; RESEARCH formula | candidate replacements (Q28, Q31) |

Per the owner's direction **no code changes follow from this** until the specs are signed off (`../FRAMEWORK-TASKS.md`).

## 7. Discrepancies and gaps found while reading batch 7

| # | Finding | Where |
|---|---|---|
| D53 | **`pde_types.py` implements PDE v0.5 "from descriptions" and diverges from v0.6.** Package `compute_pdes`: severity weights 1.0/0.6/0.3/0.1 and `tanh(raw/divisor)`; spec §4.1: base 0.90/0.75/0.50/0.20 × confidence, iterative compounding `c + (1−c)·b·conf`, PDES = mean of domain scores. Package certification uses PDES < 0.30/0.60; spec certification comes from the Phase-2 adjusted resolution rate (≥ 0.90 CLEAN, ≥ 0.70 CONDITIONAL, …). Package also lacks `substrate`, `scan_mode`, GAUNTLET, `MIGRATION_OMISSION`, `heatmap_schema_version`, `score_tensor_schema_version`, and declares itself "PDE v0.5". | `src/abzu_evidence/pde_types.py` 279–302 vs PDE 247–282, 796–803, 1019–1089 |
| D54 | **MPTE's mandatory dependency is retired and its input schema no longer matches PDE.** MPTE v1.2 (Aug 2026) requires **PDE v0.5**; PDE v0.6 (July 2026) retires v0.5. MPTE §4.1 expects `finding_summary`, `scan_metadata`, `channel ∈ {Presence, Absence}`, `possible_cause` optional; PDE v0.6 has `finding`, `register_metadata`, `channel` incl. `BOTH`, `possible_cause` an enum with `MIGRATION_OMISSION`. Under PDE's LLM-SESSION substrate every `finding_hash` reads `HASH: UNAVAILABLE`, so MPTE §4.2.1 would raise `MPTE-IV-01 HASH_INTEGRITY_FAILURE (CRITICAL)` on every finding. | MPTE 12, 548–580 vs PDE 107, 408–442 |
| D55 | **MPTE's module registry and optional dependencies are stale.** It binds "Protocol v3.2" modules (EMT v1.3, EVC v1.2, MCP v1.3 …); PDE v0.6 is under PROTOCOL v3.3 with EMT v2.0; BP v1.0 defines EMT v2.1, EVC v2.0. Optional deps **FSVE v4.3** (shelved by SB §0.4) and **CAL v1.1** (supplied CAL is v0.2/v0.3). | MPTE 14–15, 662–666 vs PDE 8, BP 317, 334 |
| D56 | **Severity S1–S4 means opposite things.** OCTOPUS: "the standard AION S1–S4 scale — **S4 Catastrophic**, S3 Structural, S2 Operational, S1 Cosmetic"; ADP: S3 Structural / S4 Catastrophic. ASRF (via PKPF) and PLIMSOLL: **S1 Catastrophic** (S1/S2 severe), S2 Critical, S3 Marginal, S4 Negligible. PDE/MPTE use CRITICAL/HIGH/MEDIUM/LOW. A finding labelled "S3" is "structural, exploitable" in two frameworks and "marginal, recoverable" in two others. (Sharpens D40.) | OCTOPUS 54–60; ADP 48 vs PLIMSOLL 77–84; PKPF 488 |
| D57 | **PROPORTION lineage unclear.** PLIMSOLL "supersedes PROPORTION v1.0.0" (renamed after a red team); ASRF/PKPF and WHY PROTOCOL cite **PROPORTION v1.2.2** — a *higher* version than the one retired, and PKPF §4.10 maps ASRF's severity scale from "PROPORTION's consequence-severity axis". | PLIMSOLL 5, 942 vs PKPF 488, 1309; WHY 434 |
| D58 | **Three different "independent verifier" standards.** BP VSP: a fresh-context *session* of the build model suffices. PDE §11: "a new session, a different operator, or a scripted harness". PLIMSOLL §1.5: for S1/S2 an AI reviewer must differ in **model family AND developing organization**, be selected by a party other than the builder, and pass a frame probe — a fresh context of the same model explicitly does not count. | BP 484; PDE 962 vs PLIMSOLL 101–118 |
| D59 | **Evidence/disposition ladders again differ.** PLIMSOLL: 8 evidence classes + 5 rungs; SB/SG: tags with rungs 0–5; RESEARCH: tag registry with penalties; TEF: source tags. No mapping between them. (Extends D38, D48.) | PLIMSOLL 198–231; SB; RESEARCH 200 |
| D60 | **PCE v0.1 has unfilled and inconsistent parts.** Header `Date: [CURRENT DATE]` was never filled; FFND "Requires … System's data boundary (**Intake Layer 4**)" but Intake Layer 4 is the *Temporal Window Declaration* (the data boundary is mapped inside FFND Step 1); the closing "ECF TAG SUMMARY [D]×24 [R]×8 [S]×3 [?]×2" is not verifiable against the text; red team not yet run. | PCE 5, 448 vs 252; 594 |
| D61 | **FTT numbering collision.** PCE cites "SAR v0.2 FTT-1 (Friction Budget), FTT-2 (Negative Space), FTT-7 (Foundation Check), FTT-10 (Honest Error)"; PRAXIS v0.7 defines FTT-1 **Lovelace Axiom**, FTT-2 **Machine's Eye View**, FTT-7 **Reader Check**. Two checklists share the "FTT-n" ids with different meanings (SAR unsupplied). | PCE 192–213 vs PRAXIS 296, 318, 487 |
| D62 | **MPTE breaks its own rules in places.** NS-A1 forbids scanning artifacts, yet §10 runs MPTE on "MPTE v1.0 Specification" (an artifact); §10.5 records a `fracture_set` per meta-finding but §4.3/§4.4 define no such field; domain codes (`IA`, `SH`) do not match failure-class prefixes (`IAM-`, `SRH-`). | MPTE 1437, 1332, 1373 vs 604–680, 610–623, 421, 453 |
| D63 | **MPTE reports an ellipsised "SHA-256" as the artifact hash.** §10.1: `SHA-256: 7f2c…e91a [Self-reported]` — not a computed digest, and its prefix equals the example `meta_finding_id` hash prefix `7f2c4e91`. PDE §S forbids exactly this ("never model-generated"). | MPTE 1332, 635 vs PDE 107 |
| D64 | **OCTOPUS carries stale cross-check targets and a residual defect.** v1.3 cross-checks against "Bedrock Red-Team Protocol v0.2" and "CRP v2.0" (supplied: v3.1/v3.1) and **LEGAL v3.1** (unsupplied); its Handoff Block still says "all sealed" after v1.3 retired per-seam SEALED (S-016). | OCTOPUS 371, 454, 511–513 vs 136, 330 |
| D65 | **PDE v0.6's lineage is superseded.** It was built "under PROTOCOL v3.3 with LUDIC v4.0 and RESEARCH v2.0"; supplied are LUDIC v5.1, RESEARCH v3.1 and BP v1.0 (which supersedes PROTOCOL v3.3, D49). Annexes A–B bind the old versions (CORE v3.3, LUDIC v4.0). | PDE 8, 1276–1296 |
| D66 | **PLIMSOLL contradicts its own F-31.** F-31 ("drafting residue: stated counts … drift") is "defended" by "No counts stated", yet the text states counts throughout (nine review-failure classes, sixteen checks, four formation domains, three roles). | PLIMSOLL 931 vs 22, 421, 783, 399 |

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks--diagnostics)

</div>
