<!--
---
title: "frameworks/testing — what a test is: taxonomy and Python spec"
doc_type: readme
scope: domain
domain: testing
status: living
updated: 2026-12-14
tags: [testing, taxonomy, spec, psychometrics, software-testing, ai-evaluation, documents, stages]
related: [../README.md, ../FRAMEWORK-TASKS.md, ../../TASKS.md, ../../src/abzu_evidence/stages.py]
---
-->
<div align="center">

<img src="../../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS / TESTING

### A taxonomy of what a test is, with an executable spec
### So that no kind or style of test is left out by accident: every test gets one value on every applicable axis, and an empty axis is reported as not assessed.

<br/>

[![DOMAIN TESTING](https://img.shields.io/badge/DOMAIN-TESTING-6b3fa0?style=flat-square&labelColor=0d1117)](../README.md) ![SPECS 1_VERBATIM](https://img.shields.io/badge/SPECS-1__VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) ![STATUS DRAFT](https://img.shields.io/badge/STATUS-DRAFT-0f3460?style=flat-square&labelColor=0d1117)

---

[Repository](../../README.md) · [Threat model](../../THREAT-MODEL.md) · [Open tasks](../../TASKS.md) · [Spec tasks](../FRAMEWORK-TASKS.md) · [Library index](../README.md)

</div>

---

## Table of Contents

- [WHAT THIS FOLDER IS](#what-this-folder-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [1. Line-anchored map](#1-line-anchored-map)
- [2. How the spec maps onto this repository](#2-how-the-spec-maps-onto-this-repository)
- [3. Open items carried into the task lists](#3-open-items-carried-into-the-task-lists)
- [4. Discrepancies](#4-discrepancies)

---

## WHAT THIS FOLDER IS

The owner's **Testing Framework v0.5** (draft): a faceted taxonomy of tests (47 candidate axes drawn from assessment of people, software-testing standards and AI evaluation), a red-team log (R1-R40), a Python spec skeleton (`UnifiedSpec` with validation rules and a three-way status), and a first mapping of this package's five stages onto the axes (section 10.4). It is the foundation for the plan item "Test taxonomy framework" in [`../../TASKS.md`](../../TASKS.md) (A1-A4).

**Status of the spec itself:** DRAFT, owner-edited in place (v0.4 is frozen elsewhere and was not supplied). Its own tags are `[S]` sourced, `[K]` general knowledge, `[P]` proposed.

---

## AI NAVIGATION INSTRUCTIONS

**If you are an AI reading this README:**

1. **Start at the library index**: [`../README.md`](../README.md), then return here.
2. **The spec file is verbatim.** Do not edit it. Corrections go in a new version file and in the discrepancy table below.
3. **Tag collision.** This spec's `[S]` means *sourced*; the rest of the library's `[S]` means *judgment* (Structural Grammar). Read the tag in the context of the file it appears in (D109).
4. **A stage is not an axis.** The five stages (FlagShip, Integrity, Security, Survivability, Cleanliness) are named presets of axis values, not a 48th axis (finding S1 in the spec).
5. **An empty axis is `NOT_ASSESSED`, never clean.** This matches the package's own rule that a bypassed or unassessed gate is not a clean pass.

---

## CHOOSE YOUR PATH

| Who you are | Go here |
|---|---|
| New to the folder | Read **WHAT THIS FOLDER IS**, then section 1 of the spec |
| Engineer building the taxonomy into code | Spec sections 7 (Python skeleton) and 10 (integration), then [`../../src/abzu_evidence/stages.py`](../../src/abzu_evidence/stages.py) |
| Owner / reviewer | Open items below, then the tasks in [`../../TASKS.md`](../../TASKS.md) (A1-A5) |

**The specification in this folder (verbatim):**

| Spec | Version | Updated | Status | Summary | Domain | File |
|---|---|---|---|---|---|---|
| **Testing Framework** | v0.5 | 2026-12-14 | DRAFT | Unified axes for tests of people, software, AI systems and documents; red team R1-R40; `UnifiedSpec`; stage mapping | testing | [`TESTING-FRAMEWORK-v0.5.md`](TESTING-FRAMEWORK-v0.5.md) |

---

## 1. Line-anchored map

| Topic | Where |
|---|---|
| Core idea and unifying definition | `TESTING-FRAMEWORK-v0.5.md` §1 (line 20) |
| Unified axes table (1-18) | §5 (line 105); axes 19-32 §5.3; axes 33-47 §5.4; core vs optional §5.5 |
| Red-team findings R1-R40 | §6 (line 206) |
| Python spec skeleton | §7 (line 273), example run §7.1 (line 874) |
| Open questions | §8 (line 885) |
| Integration with this package and the five stages | §10 (line 941), stages §10.4 (line 966) |

---

## 2. How the spec maps onto this repository

| Spec idea | Package reality |
|---|---|
| Three-way result (BLOCKED / BYPASSED / NOT_ASSESSED / WARN / CLEAN) | Manifest `gate_status` and exit code 3; `declared_bypasses` already exists in manifest schema 1.5 |
| Stage = named profile | `TESTING_STAGES` in `src/abzu_evidence/stages.py` (schema 1.1), currently a package-only list |
| `covered` overstates (S2) | Confirmed: `covered = len(installed_in_stage) > 0`, i.e. a tool is importable, nothing was checked |
| Seal / `manifest_hash()` | Same limits as the manifest seal (S0, unkeyed SHA-256); see [`../../THREAT-MODEL.md`](../../THREAT-MODEL.md) |

**Guard test:** `tests/frameworks/test_testing_framework.py` extracts the spec's Python block, executes it, and checks the behaviours listed in section 7.1.

---

## 3. Open items carried into the task lists

1. Stages as named profiles in a taxonomy data file (JSON, standard library only) versus a package-only list: recommendation recorded as **Q47** in [`../FRAMEWORK-TASKS.md`](../FRAMEWORK-TASKS.md).
2. Rename `covered` to `tool_present` in `stages.py` (needs a stage schema bump, 1.1 to 1.2): task **A5** in [`../../TASKS.md`](../../TASKS.md).
3. Instrument versus subject role (mutation testing tests the tests), the Cleanliness gap (reproducibility, supply-chain exposure), a DOCUMENT quality list (ISO/IEC/IEEE 29148 unverified) and renumbering all axes from one data file: spec section 8, items 1-9.

---

## 4. Discrepancies

| ID | Finding | Where |
|---|---|---|
| D109 | **Tag collision.** The spec uses `[S]` for *sourced*; the library's tag set `[D] [R] [S] [?] [M]` uses `[S]` for *judgment*. A claim tagged `[S]` means opposite things in different files. | spec header, `../foundations/STRUCTURAL-GRAMMAR-v1.0.md` |
| D110 | **Section 8 numbering.** Items 1-9 are followed by a second list numbered 2-10 under the same heading; the second list repeats the numbers and is easy to mis-cite. | spec §8 (lines 885-910) |
| D111 | **The spec's own front matter says its `doc_type` is a guess.** The library uses `readme`, `index`, `structure`, `summaries`, `threat-model`; `framework` is not in that set. Spec files in this library are otherwise stored without front matter. | spec lines 1-11 |
| D112 | **§10.2 item 1 was right.** The package README's Usage section still listed exit codes 0/1/2 while Honest State listed 0/1/2/3/70/130. Fixed in the README (2026-12-14). | package `README.md` |
| D113 | **§10.2 item 2 was right at the time.** README said 2297 real + 153 mocked (2450) against 2402 collected. Re-counted: 2316 real + 153 mocked = 2469 collected at the time (2331 + 153 = 2484 after the guard tests for this folder); red-team (432) is an overlapping tag. README updated. | package `README.md` |
| D114 | **S2 confirmed in code.** `stages.py` sets `covered = len(installed_in_stage) > 0`; the manifest key `covered` is a tool-presence flag. Fix needs a schema bump. | `src/abzu_evidence/stages.py:140` |
| D115 | **Spec section 7.1 behaviours reproduce.** The skeleton imports and its expected behaviours (person without construct, dynamic without oracle, regression without change relation, no evidence = NOT_ASSESSED, declared bypass = BYPASSED, document executed = error, stable hash) were run and held. No defect found in the executable part. | `tests/frameworks/test_testing_framework.py` |

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks--testing)

</div>
