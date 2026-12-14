<!--
---
title: "frameworks — the AION framework library (index)"
doc_type: index
scope: frameworks
status: living
updated: 2026-12-13
tags: [frameworks, index, specifications, standalone-rule, risk-codes, review, scoring, governance, prompts]
related: [FRAMEWORK-TASKS.md, ../STRUCTURE.md, ../SUMMARIES.md]
---
-->
<div align="center">

<img src="../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS

### The AION framework library

<br/>

![LIBRARY FRAMEWORKS](https://img.shields.io/badge/LIBRARY-FRAMEWORKS-e94560?style=flat-square&labelColor=0d1117) ![DOMAINS 12](https://img.shields.io/badge/DOMAINS-12-6b3fa0?style=flat-square&labelColor=0d1117) ![SPECS VERBATIM](https://img.shields.io/badge/SPECS-VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) [![DISCREPANCIES D1–D108](https://img.shields.io/badge/DISCREPANCIES-D1–D108-e94560?style=flat-square&labelColor=0d1117)](FRAMEWORK-TASKS.md) [![OWNER_QUESTIONS Q1–Q46](https://img.shields.io/badge/OWNER__QUESTIONS-Q1–Q46-0f3460?style=flat-square&labelColor=0d1117)](FRAMEWORK-TASKS.md) ![STANDALONE RULE_ACTIVE](https://img.shields.io/badge/STANDALONE-RULE__ACTIVE-2d6a4f?style=flat-square&labelColor=0d1117)

---

[Repository](../README.md) · [Threat model](../THREAT-MODEL.md) · [Open tasks](../TASKS.md) · [Spec tasks](FRAMEWORK-TASKS.md)

</div>

---

## Table of Contents

- [WHAT THIS LIBRARY IS](#what-this-library-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [Layout](#layout)
- [Index](#index)
- [The standalone rule](#the-standalone-rule)
- [Conventions for adding a framework](#conventions-for-adding-a-framework)
- [Common vocabulary (used across the frameworks)](#common-vocabulary-used-across-the-frameworks)
- [Referenced but not yet supplied](#referenced-but-not-yet-supplied)

---

## WHAT THIS LIBRARY IS

The AION framework library: the specifications `abzu-evidence` is being built to enforce, grouped into twelve domains. Nothing here is edited in place. Each domain has a guide with a line-anchored map, a mapping to `src/`, a standalone audit and a discrepancy table.

---

## AI NAVIGATION INSTRUCTIONS

**If you are an AI reading this library:**

1. **Read this index first**, then the guide for the domain you need; load a spec only by the line anchors the guide gives.
2. **Specs are verbatim.** Corrections are new files, never in-place edits.
3. **Respect the standalone rule** (below): never assume a framework depends on another unless its audit says so.
4. **Tag your claims** `[D] [R] [S] [?] [M]` and respect each spec's own status (UNAUDITED, M-NASCENT, shelved).
5. **Open work** lives in [`FRAMEWORK-TASKS.md`](FRAMEWORK-TASKS.md).

---

## CHOOSE YOUR PATH

| Who you are | Go here |
|---|---|
| Looking for domain guides | [![CODING GUIDE](https://img.shields.io/badge/CODING-GUIDE-16213e?style=flat-square&labelColor=0d1117)](coding/README.md) [![SCORING GUIDE](https://img.shields.io/badge/SCORING-GUIDE-16213e?style=flat-square&labelColor=0d1117)](scoring/README.md) [![MATH GUIDE](https://img.shields.io/badge/MATH-GUIDE-16213e?style=flat-square&labelColor=0d1117)](math/README.md) [![REVIEW GUIDE](https://img.shields.io/badge/REVIEW-GUIDE-16213e?style=flat-square&labelColor=0d1117)](review/README.md) [![DIAGNOSTICS GUIDE](https://img.shields.io/badge/DIAGNOSTICS-GUIDE-16213e?style=flat-square&labelColor=0d1117)](diagnostics/README.md) [![FOUNDATIONS GUIDE](https://img.shields.io/badge/FOUNDATIONS-GUIDE-16213e?style=flat-square&labelColor=0d1117)](foundations/README.md) [![GOVERNANCE GUIDE](https://img.shields.io/badge/GOVERNANCE-GUIDE-16213e?style=flat-square&labelColor=0d1117)](governance/README.md) [![PROMPTS GUIDE](https://img.shields.io/badge/PROMPTS-GUIDE-16213e?style=flat-square&labelColor=0d1117)](prompts/README.md) [![SANDBOX GUIDE](https://img.shields.io/badge/SANDBOX-GUIDE-16213e?style=flat-square&labelColor=0d1117)](sandbox/README.md) [![CONSTITUTION GUIDE](https://img.shields.io/badge/CONSTITUTION-GUIDE-16213e?style=flat-square&labelColor=0d1117)](constitution/README.md) [![VERIFICATION GUIDE](https://img.shields.io/badge/VERIFICATION-GUIDE-16213e?style=flat-square&labelColor=0d1117)](verification/README.md) |
| Auditing or building | [![TASKS FRAMEWORK--TASKS](https://img.shields.io/badge/TASKS-FRAMEWORK----TASKS-e94560?style=flat-square&labelColor=0d1117)](FRAMEWORK-TASKS.md) |
| Mapping the whole repo | [![REPO_MAP STRUCTURE](https://img.shields.io/badge/REPO__MAP-STRUCTURE-6b3fa0?style=flat-square&labelColor=0d1117)](../STRUCTURE.md) [![FILE_GUIDE SUMMARIES](https://img.shields.io/badge/FILE__GUIDE-SUMMARIES-2d6a4f?style=flat-square&labelColor=0d1117)](../SUMMARIES.md) |
| Back to the package | [![REPO README](https://img.shields.io/badge/REPO-README-1a6b9a?style=flat-square&labelColor=0d1117)](../README.md) |

---

This folder holds the **source specifications** that `abzu-evidence` is being built to implement and enforce.
Each framework is stored **verbatim, exactly as authored** (never edited or summarised in place), grouped by domain in a subfolder.
This README is the entry point for people **and AI agents**: read it first to find out what each framework does, how the frameworks relate, and which file to open.

> **Authorship:** Sheldon K. Salmon (architect) & ALBEDO (instrument). The specifications are the owner's; the code in `src/` is an implementation that tracks them.

## Layout

```
frameworks/
├── README.md                  ← you are here (index of all frameworks)
├── FRAMEWORK-TASKS.md         ← work list for the specs themselves: standalone rule, audit, what to build/update (CAL v0.4, FSVE rebuild, …)
├── coding/                    ← frameworks that govern how code and functions are designed, written and checked
│   ├── README.md              ← detailed guide (checks, tiers, discrepancies D1–D13, mapping to src/)
│   ├── PRAXIS-v0.7.md         ← root pre-build reasoning layer (FTT-1..14)
│   ├── CAL-v0.2.md            ← CAL v0.2 — holds the full text of FTT-CAL-01..10 and FTT-ECI-01..10
│   ├── CAL-v0.3.md            ← Code-As-Language: 59-check code governance
│   ├── FUNCTIONAL-ARCHITECTURE-v4.0.md   ← "FA": function design, FQI scoring, anti-patterns
│   └── POLY-ENGINEER-v2.2.md  ← orchestrator that applies CAL + FA as compliance gates
├── scoring/                   ← frameworks about scores, validity and assessment (Scoring Bedrock replaces the shelved FSVE)
│   ├── README.md
│   ├── SCORING-BEDROCK-v0.6.md   ← "a score is a subject on a scale under a purpose"
│   ├── USR-v1.0.md            ← rubric for grading reasoning quality
│   ├── FSVE-v4.4.md           ← SHELVED: epistemic state-machine scoring engine
│   └── FSVE-EXTENSIONS-v2.0.md ← SHELVED: optional add-ons to FSVE v4.2
├── math/                      ← mathematical-discovery frameworks
│   ├── README.md
│   └── RMF-v0.6.md            ← Ramanujan-McCulloch Framework (continued-fraction identity search)
├── review/                    ← frameworks for reviewing documents (not code)
│   ├── README.md
│   ├── TEF-v0.3.md            ← Evidential Framework: source-tagging of claims, fracture detector
│   ├── PKPF-v0.6.md           ← Plankton's Krabby Patty Formula: review-coverage tracking, Harvest Block
│   ├── BEDROCK-RED-TEAM-PROTOCOL-v3.1.md   ← six-check minimum-depth review block
│   ├── ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md  ← seven-check adversarial review from the canonization process
│   ├── RESEARCH-v3.1.md       ← empirical grounding engine: countable confidence formula, evidence stream
│   ├── WHY-PROTOCOL-v0.4.md   ← recursive descent: five floors + NO_FLOOR, Efficient vs Final cause split
│   ├── LEGAL-v3.1.md          ← 15 legal-doctrine attack methods, Claim-ID consolidation, verdict rule
│   ├── UAIRF-v1.1.md          ← what must hold, where, why — then try to break it; property records, result statuses
│   └── KEYSTONE-DESCENT-v1.6.pdf  ← least-supported-assumption descent, terminal states T0–T5 (PDF)
├── diagnostics/               ← risk, failure and review-gate frameworks (PDE is the schema behind pde_types.py)
│   ├── README.md
│   ├── PDE-v0.6.md            ← Pellucid Diagnostic Engine: 12 domains × 5 variants × 2 channels, substrate-honest scoring
│   ├── MPTE-v1.2.md           ← Meta-PDE Taxonomy Extension: definition/taxonomy faults in PDE's own output
│   ├── PCE-v0.1.md            ← Pellucid Cascade Engine: low-frequency failure paths, fight-or-flight nodes
│   ├── OCTOPUS-v1.3.md        ← seam-finding red team: five stages, six shapes
│   └── PLIMSOLL-v1.1.0.md     ← disposition ceiling/floor, severity bright lines, R-codes, three-role gate
├── foundations/               ← grammars other specs are built on
│   ├── README.md
│   └── STRUCTURAL-GRAMMAR-v1.0.md  ← SG: tag system + rungs, 6 plan primitives, 26 read markers, Collapse Test, Invariant-Testing
├── governance/                ← how artifacts are built, versioned and signed off
│   ├── README.md
│   ├── SBUP-v1.1.0.md         ← Sovereign Build & Update Protocol
│   └── BUILD-PROTOCOL-v1.0.md ← session governance: purpose + τ per document, 3-round cap (supersedes PROTOCOL v3.3)
├── prompts/                   ← prompt / prose-transformation frameworks
│   ├── README.md
│   ├── DUAL-HELIX-v2.0.md     ← VELA · TOPOS · VELA-C prompt wrapper
│   ├── BEDROCK-PROMPTING-PROTOCOL-v1.0.md  ← six LLM failure modes + 7-line directive block
│   ├── CURRENT-RIDER-PROTOCOL-v3.1.md      ← identity-framed delivery of the Bedrock directives
│   └── LUDIC-v5.1.md          ← divergent-idea pipeline (expand, prune, refract, tag, harvest)
├── sandbox/                   ← AION_SANDBOX design (kernel-enforced sandbox, profiles, audit chain); ported to src/abzu_evidence/sandbox/
│   ├── README.md              ← map, port decisions, discrepancies D79–D92
│   ├── AION-SANDBOX-PART-1-STRUCTURAL-READ.md ... AION-SANDBOX-PART-7-HONEST-STATE.md   ← the seven design parts
│   └── AION-SANDBOX-TREE.md   ← proposed repository tree
├── constitution/              ← THE CONSTITUTION v3.0 (Core, Rationale Notes, Provenance Ledger PDFs) and Constitutional Engine v2.2
│   ├── README.md              ← map, audit, discrepancies D98–D106
│   ├── CONSTITUTION-v3.0-CORE.pdf  /  -RATIONALE-NOTES.pdf  /  -PROVENANCE-LEDGER.pdf
│   └── CONSTITUTIONAL-ENGINE-v2.2.py
└── verification/              ← the UVM verification methodology (invariants, mutation check, tool totality, second oracle)
    ├── README.md              ← map, what the repo borrows, discrepancies D93–D95
    ├── UNIVERSAL-VM-SPEC-v0.6.md   ← the spec
    ├── UVM-v0.4.py            ← reference implementation + self-test
    └── UVM-MUTATION-CHECK.py  ← 23 injected bugs
└── testing/                   ← what a test is: faceted taxonomy, red team R1-R40, executable Python spec, stage mapping
    ├── README.md              ← map, repo mapping, discrepancies D109–D115
    └── TESTING-FRAMEWORK-v0.5.md  ← the draft spec (verbatim)
```

More domain folders will be added as further frameworks are supplied (see *Not yet supplied* below).

## Index

| Framework | Version | Date | Status (per its own header) | One-line purpose | Domain | File |
|---|---|---|---|---|---|---|
| **PRAXIS** — PL Theory Activation Layer | v0.7 | 2026-04-16 | (header) pre-build instrument, supersedes v0.6 | The **root** pre-build reasoning layer: 14 foundational checks (FTT-1..14), naive-path declaration, a programming-language-theory lens (Sebesta + SICP + Hoare + Winograd/Flores + Minsky), build and delta. Source of the FTT checks CAL and FA embed. | coding | [`coding/PRAXIS-v0.7.md`](coding/PRAXIS-v0.7.md) |
| **CAL** — CODE-AS-LANGUAGE | v0.2 | 2026-05-04 | M-NASCENT (superseded by v0.3) | 34 checks: PRAXIS FTT-1..14 + **full text of FTT-CAL-01..10 and FTT-ECI-01..10** (which v0.3 only references) + the 20-row implementation lens. Kept as the source for rebuilding CAL. | coding | [`coding/CAL-v0.2.md`](coding/CAL-v0.2.md) |
| **CAL** — CODE-AS-LANGUAGE | v0.3 | 2026-05-04 | M-NASCENT, fully fused | Three-layer governance of code: conceptual honesty (PRAXIS, 14 checks) → algorithmic soundness (APD, 25 checks) → implementation integrity (CAL 10 + ECI 10 checks). **59 checks**, 11 source texts, 28 principles. | coding | [`coding/CAL-v0.3.md`](coding/CAL-v0.3.md) |
| **FA** — FUNCTIONAL-ARCHITECTURE | v4.0 | 2026-04-16 | M-NASCENT, active build | A universal vocabulary and scoring system for **functions**: 5-axis taxonomy, 20 design principles, Function Quality Index (FQI), 19 anti-patterns, 15 testing patterns, metadata schema, and a pre-write checklist ("PRAXIS Function Pre-Check v1.2"). | coding | [`coding/FUNCTIONAL-ARCHITECTURE-v4.0.md`](coding/FUNCTIONAL-ARCHITECTURE-v4.0.md) |
| **POLY-ENGINEER** | v2.2 | 2026-06-03 | SPECIFICATION COMPLETE – FROZEN | Orchestrator that runs engineering personas ("roles") and enforces **CAL** and **FA** as optional compliance gates by criticality tier, producing a sealed `compliance_manifest.json`. | coding | [`coding/POLY-ENGINEER-v2.2.md`](coding/POLY-ENGINEER-v2.2.md) |
| **SCORING BEDROCK** ("SB") | v0.6 | 2026-10-09 | DRAFT · UNAUDITED | "A score is a subject placed on a scale, under a purpose": 3 parts, 3 checks, 1 invariant, a complete `Score` object schema, 9 consequence classes. **Declares FSVE shelved and replaces it.** | scoring | [`scoring/SCORING-BEDROCK-v0.6.md`](scoring/SCORING-BEDROCK-v0.6.md) |
| **USR** — Universal Structural-Reasoning Assessment Rubric | v1.0 | — | (none) | Six-dimension (0–10 each) rubric for grading the *quality of a reasoning operation* in open-ended answers, with a pressure modifier, grader-uncertainty metric and calibration method. Not about code. | scoring | [`scoring/USR-v1.0.md`](scoring/USR-v1.0.md) |
| **FSVE** — Foundational Scoring and Validation Engine | v4.4 | — | **shelved** (by SB §0.4) | Epistemic state-machine scoring engine: 13 axes, ScoreTensor, FMIA gates, C-Mode, topology. Kept as reference. | scoring | [`scoring/FSVE-v4.4.md`](scoring/FSVE-v4.4.md) |
| **FSVE-EXTENSIONS** | v2.0 | 2026-05 | **shelved** with FSVE | Opt-in add-ons for FSVE v4.2 (aviation, CARA, Monte Carlo, Kalman, time-budget statuses…). | scoring | [`scoring/FSVE-EXTENSIONS-v2.0.md`](scoring/FSVE-EXTENSIONS-v2.0.md) |
| **RMF** — Ramanujan-McCulloch Framework | v0.6 | 2026-05-21 | M-NASCENT | Constitutional framework for auditable continued-fraction identity discovery (enumeration, PSLQ, MasseySeries, McCulloch-Pitts neural layer, append-only sealed registry). | math | [`math/RMF-v0.6.md`](math/RMF-v0.6.md) |
| **TEF** — The Evidential Framework | v0.3 | 2026-09 | DRAFT · UNAUDITED | Source-tagging for document review: every claim gets an apparent and an actual tag (`[D] [R-doc] [R-ext] [Q-2nd] [Q-3rd] [Q-folk] [S] [K] [?] [M]`); a mismatch is a *fracture*. Judges source structure, not truth. Grounded in seven evidential traditions. | review | [`review/TEF-v0.3.md`](review/TEF-v0.3.md) |
| **PKPF** — Plankton's Krabby Patty Formula | v0.6 | — | DRAFT · UNAUDITED | Dual-mode review-coverage framework: tracks which review lenses were tried per document class (Dead Batch, Repertoire), computes the untried complement, detects anomalies, emits one Harvest Block. Third live run was on its own companion ASRF. | review | [`review/PKPF-v0.6.md`](review/PKPF-v0.6.md) |
| **BUILD PROTOCOL** | v1.0 | after 2026-10 | ACTIVE · STANDALONE (claimed) · UNAUDITED, round 1 of 3 | Session governance for AI builds: every document declares a purpose and a testable τ, 3-round cap, Build State block, prime directives P1–P9, 7 CAR laws, verifier separation (the building session never certifies). Supersedes PROTOCOL v3.3. | governance | [`governance/BUILD-PROTOCOL-v1.0.md`](governance/BUILD-PROTOCOL-v1.0.md) |
| **BEDROCK PROMPTING PROTOCOL** | v1.0 | 2026-08-28 | (changelog v0.1–v1.0) | Six LLM failure modes (fabrication, frame absorption, no memory, sycophancy, can't verify, tool output ≠ truth), each with counter-prompt and test, plus a 7-line paste-ready directive block. | prompts | [`prompts/BEDROCK-PROMPTING-PROTOCOL-v1.0.md`](prompts/BEDROCK-PROMPTING-PROTOCOL-v1.0.md) |
| **CURRENT RIDER PROTOCOL** | v3.1 | — | STOPPED, round 3 of 3 · UNAUDITED | Tests whether identity-framing the Bedrock directives changes output vs the plain directive list; scope boundary, paste-ready block, A/B falsifiability test, EVIDENCE_ROW. | prompts | [`prompts/CURRENT-RIDER-PROTOCOL-v3.1.md`](prompts/CURRENT-RIDER-PROTOCOL-v3.1.md) |
| **BEDROCK RED-TEAM PROTOCOL** | v3.1 | — | STOPPED, round 3 of 3 · UNAUDITED | Six-check minimum-depth review block (traceability, self-consistency, purpose-fit, empirical grounding, source tier, extrapolation) with Check Disposition line; silent skipping fails. | review | [`review/BEDROCK-RED-TEAM-PROTOCOL-v3.1.md`](review/BEDROCK-RED-TEAM-PROTOCOL-v3.1.md) |
| **ADVOCATUS DIABOLI PROTOCOL** | v0.9 | 2026-08-31 | red-team method; self-tested + one independent run | Seven-check adversarial review borrowed from the canonization process (full-dossier objection, hard gate, natural-explanation-first, motive, interrogatories, Lambertini's seven admissibility questions, counter-expert), Tier-1/Tier-2 split, EU AI Act Arts 51–56 demonstration. | review | [`review/ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md`](review/ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md) |
| **RESEARCH** — Empirical Grounding Engine | v3.1 | — | ACTIVE · UNAUDITED | Three-phase engine (prior art, adversarial falsification, gap map) producing a research artifact with a **countable confidence formula** (ceiling − 20·SPEC − 10·? − 5·?R, arithmetic displayed), evidence stream with hashes, decay audit, ceiling propagation. | review | [`review/RESEARCH-v3.1.md`](review/RESEARCH-v3.1.md) |
| **WHY PROTOCOL** | v0.4 | 2026-09-11 | UNAUDITED | Recursive "Why" descent that stops at one of five floors (axiomatic, historical, mandate, cognitive, incentive) or NO_FLOOR; the Split (efficient vs final cause, per party); minimum-depth guard; FULL/LITE records. | review | [`review/WHY-PROTOCOL-v0.4.md`](review/WHY-PROTOCOL-v0.4.md) |
| **LUDIC** — Cognitive Playground | v5.1 | — | STOPPED, round 3 of 3 · UNAUDITED | Divergent-idea pipeline: 4 vectors, prune, refract, tether, tag (Anchor/Leap/Warp/Dream), optional 5-lens gauntlet, Harvest Block; Law 6 never suspended. | prompts | [`prompts/LUDIC-v5.1.md`](prompts/LUDIC-v5.1.md) |
| **PDE** — Pellucid Diagnostic Engine | v0.6 | 2026-07 | UNAUDITED · standalone | 12 domains × 5 variants × presence/absence channels → Findings Register, severity census, ScoreTensor, heatmap; substrate declaration (SCRIPTED / LLM-SESSION / HYBRID) governs every number; Diff-Scan of version transitions. **Authoritative spec behind `pde_types.py`.** | diagnostics | [`diagnostics/PDE-v0.6.md`](diagnostics/PDE-v0.6.md) |
| **MPTE** — Meta-PDE Taxonomy Extension | v1.2 | 2026-08 | pre-production | Meta-diagnostic on PDE's *output*: 12 meta-domains, collisions and fractures, recursive to depth 2, advisory-only governance routing. | diagnostics | [`diagnostics/MPTE-v1.2.md`](diagnostics/MPTE-v1.2.md) |
| **PCE** — Pellucid Cascade Engine | v0.1 | — | M-NASCENT, no red team | Low-frequency / high-consequence failure paths: latent incubation cascades, asymmetric-density mining, fight-or-flight node detection (hallucinate / collapse / default / refuse). | diagnostics | [`diagnostics/PCE-v0.1.md`](diagnostics/PCE-v0.1.md) |
| **OCTOPUS** — Adversarial Boundary & Escape Protocol | v1.3 | 2026-08-28 | ACTIVE | Find the *seam* not the wall: five stages, six adversarial shapes, Seam Finding Record, coverage rule (UNDER-TESTED ≠ cleared), SEALED / PARTIALLY SEALED / NOT SEALED / COVERAGE INSUFFICIENT. | diagnostics | [`diagnostics/OCTOPUS-v1.3.md`](diagnostics/OCTOPUS-v1.3.md) |
| **PLIMSOLL** (formerly PROPORTION) | v1.1.0 | — | self-disposition OPEN QUESTION, S1 | A conclusion may be neither stronger nor weaker than its evidence; rigor derived from consequence severity (bright-line S1–S4); builder / verifier / certifier separation with three-axis independence; R-codes R-01…R-09. | diagnostics | [`diagnostics/PLIMSOLL-v1.1.0.md`](diagnostics/PLIMSOLL-v1.1.0.md) |
| **STRUCTURAL GRAMMAR (SG)** | v1.0 | 2026-10-10 | frozen baseline · UNAUDITED | The ground vocabulary the AION frameworks cite: tags `[D][R][S][?][M]` with rungs 5→0 and Source Deception Risk, 6 plan primitives + paired risks, 26 read markers, Collapse Test, Invariant-Testing, Justification Chain. **Declares the purpose metric Scoring Bedrock relies on as staged, not grammar (D67).** | foundations | [`foundations/STRUCTURAL-GRAMMAR-v1.0.md`](foundations/STRUCTURAL-GRAMMAR-v1.0.md) |
| **THE CONSTITUTION — Core (Vol. I)** | v3.0 | 2026-09-17 | SEALED per cover; hash unverifiable from PDF | Nine Laws of the Sovereignty Stack: definitions, Laws 1-9 (7 and 8 reserved), subjects, falsification protocols, amendment, succession, compliance floor. | constitution | [`constitution/CONSTITUTION-v3.0-CORE.pdf`](constitution/CONSTITUTION-v3.0-CORE.pdf) |
| **THE CONSTITUTION — Rationale Notes (Vol. II)** | v3.0 | 2026-09-17 | companion | Rationale for the clauses. | constitution | [`constitution/CONSTITUTION-v3.0-RATIONALE-NOTES.pdf`](constitution/CONSTITUTION-v3.0-RATIONALE-NOTES.pdf) |
| **THE CONSTITUTION — Provenance Ledger (Vol. III)** | v3.0 | 2026-09-17 | six placeholder hash links (D99) | Version history with hash chain, amendment records, attribution notes. | constitution | [`constitution/CONSTITUTION-v3.0-PROVENANCE-LEDGER.pdf`](constitution/CONSTITUTION-v3.0-PROVENANCE-LEDGER.pdf) |
| **CONSTITUTIONAL ENGINE** | v2.2 | 2026-06-08 | implements Constitution v2.2, not v3.0; self-test shows 4 FAIL (D103) | Reference implementation: screens, harm chain, drift, power concentration, bad-faith registry, hash-chained log attestor. | constitution | [`constitution/CONSTITUTIONAL-ENGINE-v2.2.py`](constitution/CONSTITUTIONAL-ENGINE-v2.2.py) |
| **AION_SANDBOX — Part 1** | design 0.1.0 | 2026-10-05 | UNAUDITED · design, not built | Structural read (substrate, agency, plan primitives, 12 live risks). | sandbox | [`sandbox/AION-SANDBOX-PART-1-STRUCTURAL-READ.md`](sandbox/AION-SANDBOX-PART-1-STRUCTURAL-READ.md) |
| **AION_SANDBOX — Part 2** | design 0.1.0 | 2026-10-05 | UNAUDITED · design, not built | Architecture: four layers, backend trait, concurrency manager, audit engine, fail-closed. | sandbox | [`sandbox/AION-SANDBOX-PART-2-ARCHITECTURE.md`](sandbox/AION-SANDBOX-PART-2-ARCHITECTURE.md) |
| **AION_SANDBOX — Part 3** | design 0.1.0 | 2026-10-05 | UNAUDITED · design, not built | Policy schema: profiles, validation V-1..V-12, resolution, `extends`. | sandbox | [`sandbox/AION-SANDBOX-PART-3-POLICY-SCHEMA.md`](sandbox/AION-SANDBOX-PART-3-POLICY-SCHEMA.md) |
| **AION_SANDBOX — Part 4** | design 0.1.0 | 2026-10-05 | UNAUDITED · design, not built | Audit chain: events, canonical form, seals, verification, recovery. | sandbox | [`sandbox/AION-SANDBOX-PART-4-AUDIT-CHAIN.md`](sandbox/AION-SANDBOX-PART-4-AUDIT-CHAIN.md) |
| **AION_SANDBOX — Part 5** | design 0.1.0 | 2026-10-05 | UNAUDITED · design, not built | Lifecycle: state machine, application and rollback, orphans, crashes. | sandbox | [`sandbox/AION-SANDBOX-PART-5-LIFECYCLE.md`](sandbox/AION-SANDBOX-PART-5-LIFECYCLE.md) |
| **AION_SANDBOX — Part 6** | design 0.1.0 | 2026-10-05 | UNAUDITED · design, not built | Integration: adapters, pipes, version handshake, 16 failure modes. | sandbox | [`sandbox/AION-SANDBOX-PART-6-INTEGRATION.md`](sandbox/AION-SANDBOX-PART-6-INTEGRATION.md) |
| **AION_SANDBOX — Part 7** | design 0.1.0 | 2026-10-05 | UNAUDITED · design, not built | Honest state: gap map, unknowns, falsification, first build. | sandbox | [`sandbox/AION-SANDBOX-PART-7-HONEST-STATE.md`](sandbox/AION-SANDBOX-PART-7-HONEST-STATE.md) |
| **AION_SANDBOX — Tree** | design 0.1.0 | 2026-10-05 | design | Proposed repository tree for the sandbox. | sandbox | [`sandbox/AION-SANDBOX-TREE.md`](sandbox/AION-SANDBOX-TREE.md) |
| **UNIVERSAL BYTECODE VM spec** | v0.6 (design) | — | v0.4 code passes its self-test | A 16-byte VM used to teach and test verification: invariants, exact analysis, mutation check, tool totality, second oracle, threat model. | verification | [`verification/UNIVERSAL-VM-SPEC-v0.6.md`](verification/UNIVERSAL-VM-SPEC-v0.6.md) |
| **UVM reference code + mutation check** | v0.4 | — | self-test ALL PASSED (here, no C) | `UVM-v0.4.py` and `UVM-MUTATION-CHECK.py` (23 injected bugs). | verification | [`verification/UVM-v0.4.py`](verification/UVM-v0.4.py), [`verification/UVM-MUTATION-CHECK.py`](verification/UVM-MUTATION-CHECK.py) |
| **TESTING FRAMEWORK** | v0.5 | 2026-12-14 | DRAFT · owner-edited in place | Faceted taxonomy of tests (47 candidate axes across people, software, AI systems, documents), red team R1-R40, `UnifiedSpec` Python skeleton with three-way status, mapping of the package's five stages. | testing | [`testing/TESTING-FRAMEWORK-v0.5.md`](testing/TESTING-FRAMEWORK-v0.5.md) |
| **LEGAL** — Legal Epistemic Adversarial Review | v3.1 | — | M-NASCENT | 15 legal-doctrine attack methods (cross-examination, Daubert, hearsay, chain of custody, spoliation, …), Claim-ID registration with max-severity consolidation, DEAD-claim lifecycle, verdict decision rule. | review | [`review/LEGAL-v3.1.md`](review/LEGAL-v3.1.md) |
| **UAIRF** — Universal Adversarial Invariant Review Framework | v1.1 | 2026 | working baseline, not validated | Establish what must hold, where, when and why — then try to show where it does not; property records, test oracles, evidence and claim status, ~20 registers, result statuses, stopping rule, compact AI prompt. | review | [`review/UAIRF-v1.1.md`](review/UAIRF-v1.1.md) |
| **KEYSTONE DESCENT** (PDF) | v1.6 | 2026-12-05 | working draft, unvalidated · CC BY 4.0 | Trace a claim's least-supported dependency downward to a terminal state T0–T5 (the Agrippan ends), with invariants I1–I7 including "nothing dropped". | review | [`review/KEYSTONE-DESCENT-v1.6.pdf`](review/KEYSTONE-DESCENT-v1.6.pdf) |
| **SBUP** — Sovereign Build & Update Protocol | v1.1.0 | 2026-05-02 | ACTIVE; supersedes v1.0.1, SBD v1.0, **VUP v1.0** | Process framework: Pre-Action/Code-Change Inventory, Anti-Compression Gate, context handoff, depth tiers T1–T4, changelog governance, exit gate, "approval before execution" for code. | governance | [`governance/SBUP-v1.1.0.md`](governance/SBUP-v1.1.0.md) |
| **DUAL-HELIX** — VELA · TOPOS · VELA-C | v2.0 | 2026-03 | (supersedes v1.2) | A prompt template for turning input into high-density prose using two strands and a persistent-shape base-pair layer, with a deformation check. Not a code framework. | prompts | [`prompts/DUAL-HELIX-v2.0.md`](prompts/DUAL-HELIX-v2.0.md) |

### How the three relate (stack order)

```
PRAXIS v0.7 (conceptual design, FTT-1..14)    ┐
  → APD  (algorithmic soundness, 25 checks)   ├─ CAL v0.3  — "is the code principled?"
  → FUNCTIONAL-ARCHITECTURE (function level)  ┤   FA v4.0  — "is each function well designed, honest and measurable?"
  → CAL implementation + ECI (10 + 10)        ┘
  → SECH (error codes / handling)  [not yet supplied]

POLY-ENGINEER v2.2 sits on top: it asks an LLM persona to produce an artifact, then runs the CAL and FA rule-bases
(per tier SOVEREIGN / HIGH / MEDIUM / LOW) and writes the compliance manifest.
```

Where each lives in this repository's code is documented in [`coding/README.md`](coding/README.md#6-how-this-maps-onto-the-code-in-src).

## The standalone rule

Every framework must work **on its own** — no required dependency on another framework, everything it uses defined inside the document, integrations optional. The acceptance checklist (S1–S8), the audit of the three supplied specs against it, and the list of frameworks to build or update (CAL v0.4, FSVE rebuild, FA, POLY-ENGINEER, and the not-yet-supplied ones) are in [`FRAMEWORK-TASKS.md`](FRAMEWORK-TASKS.md). *Today none of the supplied specs passes it* (PRAXIS v0.7 comes closest) — they are the **starting material**, not the finished standard.

## Conventions for adding a framework

1. Put the file in the right domain subfolder (create one if needed, e.g. `frameworks/risk/`). Name it `NAME-vX.Y.md` (use the framework's own short name and version).
2. **Do not edit the specification.** Fixes, summaries and commentary go in the README of that folder, never in the spec file. A corrected framework is a **new file/version** (`NAME-vX.Y.md`); the old one stays.
3. Add a row to the **Index** table above and a section to the folder's `README.md` covering: identity (version/date/status/dependencies), what it is, how it is structured, what it checks or defines, how it connects to the other frameworks, and what in `src/` implements it.
4. Record any inconsistencies you notice (between frameworks, or between a framework and the code) in the folder README's **Discrepancies** section and in `TASKS.md`.
5. Audit it against the standalone rule and add it to `FRAMEWORK-TASKS.md`.
6. A test (`tests/frameworks/test_framework_docs.py`) fails if a framework file is not listed in its README, so the index cannot silently drift.

## Common vocabulary (used across the frameworks)

| Term | Meaning |
|---|---|
| **FTT** | "Foundational Thinking Test" check ids: `FTT-1..14` (PRAXIS conceptual), `FTT-APD-01..25` (algorithmic), `FTT-CAL-01..10` (implementation), `FTT-ECI-01..10` (error-control integrity). Each has a trigger condition ("when it fires") and a defined output block. |
| **PRAXIS** | The pre-build reasoning layer (v0.7) that CAL and FA both embed; supplies FTT-1..14. *Not yet supplied as its own document.* |
| **Tier** | Criticality level: `SOVEREIGN` (strictest, all checks) · `HIGH` · `MEDIUM` · `LOW`. Controls which checks are mandatory and whether a violation blocks, warns, or only logs. |
| **ECF tags** | Epistemic confidence tags on claims: `[D]` observed/declared, `[R]` derived/reconstructed, `[S]` strategic, `[?]` unverified. |
| **Minsky certification** | A termination claim is `CERTIFIED` only if a loop invariant and a decreasing bound are named; otherwise it is `UNCERTIFIABLE` (carries `[?]` "by theorem" — the halting problem). Testing never certifies termination. |
| **Speech act / illocutionary force** | Every function call is an act with a force: ASSERTIVE, DIRECTIVE, COMMISSIVE, DECLARATION or EXPRESSIVE. A function's name must signal its force; behaviour must match. |
| **Abstraction bargain** | Every model discards physical properties (time, memory, concurrency, precision…); the bargain must be declared, with the failure classes it makes invisible and a *specification-primacy* diagnostic order. |
| **FQI** | Function Quality Index, 0.0–1.0, weighted over 7 axes (see FA). ≥ 0.85 EXCELLENT, ≥ 0.70 GOOD. |
| **SBUP / VUP** | Build/Update protocols the specs are written under (pre-action inventory, exit gates, preservation declarations, "no silent compression"). |

## Referenced but not yet supplied

These are named as dependencies or integrations in the supplied specs. The owner has said more frameworks are coming. (Now supplied and therefore removed from this list: PRAXIS v0.7, CAL v0.2, SBUP v1.1.0 — which also **replaces VUP v1.0 and SBD v1.0** — and, in the third batch, FSVE v4.4 + FSVE-EXTENSIONS v2.0 (shelved, replaced by Scoring Bedrock).)

| Framework | Referenced by | Why it matters |
|---|---|---|
| **STRUCTURAL GRAMMAR (SG)** | SB, (grounding of the whole newer stack) | SB is traced to SG primitives (Bound, Container, Relation, Substrate, purpose tuple, evidence rungs, Collapse Test) — **not supplied**; SB cannot be fully audited or stood alone without it. |
| **FORGE v2.1**, **PDE v0.5**, **EAE v0.3**, **STP v2.0** (sovereign-trace) | POLY, SBUP, RMF, FSVE, `src/` | `forge_audit.py` and `pde_types.py` were built from changelog descriptions; their specs have not been supplied. |
| **PSA v3.2** (Master Grader), **FCL / ADA / SAR v0.2**, **House Constitution v1.3**, **TRIAGE v0.9**, **Fusion Workshop** | USR, FSVE, RMF | Sources/instruments named by the scoring and math specs; not supplied. |
| **SECH v0.1** | CAL, FA | Structured error codes, syndrome completeness — the "error code" side of the planned risk/failure-code catalogue. |
| **EVC v1.0** | CAL | Epistemic verification of claims (the `[D][R][S][?]` tags). |
| **ADA v2.0**, **STP**, **FCL registry**, **SAR audit** | SBUP | Refinement-loop framework, "STP seal", calibration log, audit type — used by SBUP's depth tiers and update triggers. |
| **PUF v1.5**, **SS v1.0** | PRAXIS | The "stack" PRAXIS declares itself part of. |
| **VELA**, **VELA-C**, **TOPOS** | DUAL-HELIX | The strands and base-pair layer the prompt is built on; never defined in DUAL-HELIX itself. |
| **ALBEDO-CORE v4.4**, **FÓRMIO v2.0** | POLY | Dependencies of POLY-ENGINEER. |
| **ANCHOR / GRAFT**, **VERITAS**, **PHYSICS-AS-UI** | FA §12 | Downstream consumers of FQI scores. |
| **Sebesta, *Concepts of Programming Languages*** (a book) | PRAXIS Stage 3 | The evaluation spine (Readability / Writability / Reliability / Cost) — a published text, not an AION spec. |

---

[![REPO README](https://img.shields.io/badge/REPO-README-1a6b9a?style=flat-square&labelColor=0d1117)](../README.md) [![TASKS FRAMEWORK--TASKS](https://img.shields.io/badge/TASKS-FRAMEWORK----TASKS-e94560?style=flat-square&labelColor=0d1117)](FRAMEWORK-TASKS.md) [![REPO_MAP STRUCTURE](https://img.shields.io/badge/REPO__MAP-STRUCTURE-6b3fa0?style=flat-square&labelColor=0d1117)](../STRUCTURE.md)

---

*ABZU-EVIDENCE — frameworks*
*Architect: Sheldon K. Salmon · built with Claude · updated 2026-12-13*
*Stored as authored. Standalone by rule.*

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks)

</div>
