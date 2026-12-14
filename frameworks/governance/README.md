<!--
---
title: "frameworks/governance — build, update and session governance"
doc_type: readme
scope: domain
domain: governance
status: living
updated: 2026-12-13
tags: [governance, sbup, build-protocol, lifecycle, verifier-separation]
related: [../README.md, ../FRAMEWORK-TASKS.md]
---
-->
<div align="center">

<img src="../../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS / GOVERNANCE

### How artifacts are built, updated and signed off

<br/>

[![DOMAIN GOVERNANCE](https://img.shields.io/badge/DOMAIN-GOVERNANCE-6b3fa0?style=flat-square&labelColor=0d1117)](../README.md) ![SPECS 2_VERBATIM](https://img.shields.io/badge/SPECS-2__VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) [![DISCREPANCIES see review D32–D42](https://img.shields.io/badge/DISCREPANCIES-see_review_D32–D42-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) [![STATUS LIVING_GUIDE](https://img.shields.io/badge/STATUS-LIVING__GUIDE-0f3460?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) ![EPISTEMIC_STANDARD TAGS_ACTIVE](https://img.shields.io/badge/EPISTEMIC__STANDARD-TAGS__ACTIVE-2d6a4f?style=flat-square&labelColor=0d1117)

---

[Repository](../../README.md) · [Threat model](../../THREAT-MODEL.md) · [Open tasks](../../TASKS.md) · [Spec tasks](../FRAMEWORK-TASKS.md) · [Library index](../README.md)

</div>

---

## Table of Contents

- [WHAT THIS FOLDER IS](#what-this-folder-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [SBUP v1.1.0](#sbup-v110)
- [BUILD PROTOCOL v1.0 — `BUILD-PROTOCOL-v1.0.md`](#build-protocol-v10--build-protocol-v10md)

---

## WHAT THIS FOLDER IS

SBUP v1.1.0 (build and update process) and Build Protocol v1.0 (purpose and termination per document, a three-round cap, verifier separation). Their honesty rules mirror the package's bypass and HUMAN_REVIEW handling.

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
| `BUILD-PROTOCOL-v1.0.md` | [![SPEC BUILD-PROTOCOL-v1.0](https://img.shields.io/badge/SPEC-BUILD--PROTOCOL--v1.0-16213e?style=flat-square&labelColor=0d1117)](BUILD-PROTOCOL-v1.0.md) |
| `SBUP-v1.1.0.md` | [![SPEC SBUP-v1.1.0](https://img.shields.io/badge/SPEC-SBUP--v1.1.0-16213e?style=flat-square&labelColor=0d1117)](SBUP-v1.1.0.md) |

---

| File | Framework | Version | Lines |
|---|---|---|---|
| [`SBUP-v1.1.0.md`](SBUP-v1.1.0.md) | SOVEREIGN BUILD & UPDATE PROTOCOL ("SBUP") | v1.1.0 (2026-05-02) | 263 |
| [`BUILD-PROTOCOL-v1.0.md`](BUILD-PROTOCOL-v1.0.md) | BUILD PROTOCOL (session governance; supersedes PROTOCOL v3.3) | v1.0 (after Oct 2026) | 646 |

## SBUP v1.1.0

**Identity.** Architect Sheldon K. Salmon · instrument ALBEDO ("SYNARA Session Architecture") · status ACTIVE · **supersedes SBUP v1.0.1, SBD v1.0 and VUP v1.0** (so the "VUP" that FA v4.0 cites is now folded into SBUP) · *Dependencies: FORGE v2.1, FSVE v4.0, ADA v2.0, PRAXIS v0.7* · applies to every AION framework, spec, protocol, constitution **and code artifact** (`.py .bat .sh .js .yml .json .toml .cfg`).

**What it is.** A *process* framework — not a code analyser. It governs how an AI instrument (and the human architect) **construct and version** artifacts so that nothing is silently shortened or changed. Core mandate: *no artifact exits a session unless it is architecturally complete at its intended depth; compression is a breach unless declared; and writing code without the architect's sign-off on the Pre-Action Inventory is a breach.*

| § | Content | Line |
|---|---|---|
| Changelog v1.0.1 → v1.1.0 | scope widened to code; Principle 7; upgraded PAI for code | 15 |
| §0 Purpose · §1 Principles 1–7 | structural completeness, compression = breach, context window is a hard resource, architect's intent governs depth, updates preserve all content, self-applying, **approval before execution** | 29 · 42 |
| §2 The Unified Gates | **Gate 1 PAI** (Pre-Action / Code Change Inventory) · **Gate 2 ACG** (Anti-Compression Gate, fires at 25 % capacity and pre-exit; > 20 % compressed ⇒ `DEGRADED`) · **Gate 3 CHP** (Context Handoff Protocol at < 15 % context: ALSO-SBUP handoff object + journal entry) · §2.4 abrupt-termination recovery | 54 |
| §3 Depth tiers | T1 LIGHTWEIGHT · T2 STANDARD · T3 FULL-SPEC · T4 SOVEREIGN (adds PRAXIS FTTs, FSVE ScoreTensor, FORGE badge, STP seal, verification path); §3.1 calibration & FCL logging; §3.2 human sign-off for SOVEREIGN | 114 |
| §4 Version Update Protocol | changelog governance, section/function inventory, silent-compression prohibition, update triggers | 139 |
| §5 Build & update sequence | 8 steps; §5.1 task-ordering heuristic | 163 |
| §6 Exit Gate | checklist → `CLEAN` / `DEGRADED` / `HANDOFF` | 189 |
| §7 Integration · §8 Self-application · §9 History · §10 Self exit gate | | 209 · 220 · 233 · 243 |

**Why it matters for this project.**
- Its rules are exactly what the frameworks claim to follow (preservation declarations, changelogs, exit gates) — and the audit in `../coding/README.md` §5 shows where claims and reality diverge (e.g. CAL v0.3 dropping lines it says it preserved, **D10**).
- **Principle 7 (approval before execution)** and the Pre-Action Inventory are directly relevant to the LLM-plugin goal: they describe a human-in-the-loop gate for generated code.
- The *Exit Gate* checklist and `CLEAN/DEGRADED/HANDOFF` statuses are a ready-made output shape for a package-level "framework compliance" report.

**Scope limits stated by SBUP itself (§7).** Single architect + single AI instrument; no multi-architect teams, shared repos or concurrent editing.

**Standalone status (see `../FRAMEWORK-TASKS.md`).** ✗ S1 — depends on FORGE v2.1, FSVE v4.0, ADA v2.0, PRAXIS v0.7; ✗ S2 — T4 requires "STP seal", "FORGE badge", "FCL registry", "SAR audit" which are not defined here; ✗ S5 — written in the first person of one specific AI instrument ("I, ALBEDO"). Integrations are already quarantined in §7 ✔.

**Hygiene notes (not content changes).** §6 and §10 exit-gate blocks lost their code fences in the source file (a stray `text` line at 258). FSVE is cited as **v4.0** here but **v4.3** elsewhere (CAL, the package).

## BUILD PROTOCOL v1.0 — `BUILD-PROTOCOL-v1.0.md`

> **Reading depth.** Read **in full**, line by line (646 lines).

**Identity.** Architect Sheldon K. Salmon; built by Claude at Architect charge; `ACTIVE · STANDALONE · FULL SPECIFICATION · ZERO SILENT OMISSION`; **supersedes PROTOCOL v3.3** (Oct 2026, not supplied) — every v3.3 module is dispositioned in §M. Runtime target "any LLM"; assumes no tools (a Runtime Capability Probe discovers them). Own status: `UNAUDITED`, **round 1 of 3**, IN CYCLE.

**What it is.** The *session* protocol of the AION build: how an AI session opens, ingests, interprets charges, tags claims, builds documents and hands off — plus the one structural change from v3.3: **every document declares a purpose and a τ (testable termination condition), and a build cycle is capped at 3 rounds**; further work needs a *new question* with its own purpose/τ. It is a discipline for prompts, not code.

| Part | Content | Line |
|---|---|---|
| Red-team record BPRT-01…07, §P Purpose/τ of this protocol, Build State | | 10 · 43 |
| §P1 Prime directives P1–P9 | runtime honesty (never display an unmeasured value), structural honesty, calibrated assent, uncomfortable-fact-first, execute-don't-narrate, context-before-generation, architect sovereignty, **purpose+τ**, **advancement requires prior settlement** | 67 |
| §B Build Protocol | purpose/τ rule, advancement rules, **Build State block**, **3-round cap**, new-question rule, commands `BUILD:STATE / BUILD:STOP / QUESTION:NEW`, what it does not do | 88 |
| §F Standing frameworks | SG (structural reading) and SB (scoring) are *available*, not required | 171 |
| Tier 1 Runtime (RCP capability probe, ABP activation sets, INIT) · Tier 2 Intake (CIG, DSP, MAD, ICG, IGA/AID) | EXECUTABLE / APPROXIMATE / DEAD module classes; consolidated clarification block | 214 · 262 |
| Tier 3 Reasoning & output | **EMT** tags `[D][R][S][?][M]`, **EVC v2.0** source discipline, ASD, AMP, ATP, MPP, EHG (HIGH/MODERATE/LOW, no percentages), density L1–L4, axioms | 314 |
| Tier 4 Build discipline (PAI inventory, ACG anti-compression, OLT lineage) · Tier 5 Governance (7 CAR laws, MCP precedence, FMI, CCF, GTL, ABD limits) · Tier 6 Continuity (CHP, SRP, VMP, DELTA, MAP, GAL) | | 376 · 396 · 449 |
| Tier 7 Verification | **VSP**: the building session never certifies; paste-ready AUDIT CHARGE; MEASURE harness and falsification register | 478 |
| §M migration (v3.3 → v1.0) · §C commands · §Z tail restatement · Integrity record | | 531 · 590 · 604 · 613 |

**Relevance to this package.** (1) Its **exit rule** ("every artifact leaves a build session marked `EXIT: UNAUDITED` until a fresh-context audit issues a verdict") is the same honesty the package applies to `--skip-compliance` bypass and `HUMAN_REVIEW`. (2) **CAR Law 6 / P1 (never display an unmeasured value)** matches the package's `fsve_score` placeholder problem (D14): a number with no instrument should be a band or absent. (3) **Build State + 3-round cap + purpose/τ** are directly usable as the lifecycle rule for this repository's own framework work (`../FRAMEWORK-TASKS.md` §4). (4) The **AUDIT CHARGE** is a ready-made prompt for an LLM-plugin "audit" mode.

**Standalone status** (`../FRAMEWORK-TASKS.md`): the integrity record says "Standalone: YES — SG and SB are referenced standing frameworks, not dependencies" — largely true for the session machinery (S1 ~), but ✗ S2 for SG (needed by the READ set and the purpose tuple CS-88…101) and for the retired v3.3 it dispositions. ✔ S4 (full migration table, integrity record), ✔ S3 (SG/SB optional), ~ S7 (state and handoff blocks are fixed text formats, not a schema), ✗ S8 (D37 undefined `CTG`, "40+" vs 39 rows; D32, D34, D35 against the review protocols). Discrepancies D32–D42 are listed in `../review/README.md` §6.

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks--governance)

</div>
