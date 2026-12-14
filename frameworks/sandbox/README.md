<!--
---
title: "frameworks/sandbox — AION_SANDBOX design (Parts 1-7 and tree)"
doc_type: readme
scope: domain
domain: sandbox
status: living
updated: 2026-12-13
tags: [sandbox, container, audit-chain, hash-chain, profiles, fail-closed, structural-grammar, design]
related: [../README.md, ../FRAMEWORK-TASKS.md, ../verification/README.md, ../../src/abzu_evidence/sandbox/__init__.py]
---
-->
<div align="center">

<img src="../../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS / SANDBOX

### AION_SANDBOX design (Parts 1-7 and tree)

<br/>

[![DOMAIN SANDBOX](https://img.shields.io/badge/DOMAIN-SANDBOX-6b3fa0?style=flat-square&labelColor=0d1117)](../README.md) ![SPECS 8_VERBATIM](https://img.shields.io/badge/SPECS-8__VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) [![DISCREPANCIES D79–D92](https://img.shields.io/badge/DISCREPANCIES-D79–D92-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) [![STATUS LIVING_GUIDE](https://img.shields.io/badge/STATUS-LIVING__GUIDE-0f3460?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) ![EPISTEMIC_STANDARD TAGS_ACTIVE](https://img.shields.io/badge/EPISTEMIC__STANDARD-TAGS__ACTIVE-2d6a4f?style=flat-square&labelColor=0d1117)

---

[Repository](../../README.md) · [Threat model](../../THREAT-MODEL.md) · [Open tasks](../../TASKS.md) · [Spec tasks](../FRAMEWORK-TASKS.md) · [Library index](../README.md)

</div>

---

## Table of Contents

- [WHAT THIS FOLDER IS](#what-this-folder-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [1. Line-anchored map](#1-line-anchored-map)
- [2. How the design maps onto this repository](#2-how-the-design-maps-onto-this-repository)
- [3. Standalone audit (S1-S8, see `../FRAMEWORK-TASKS.md`)](#3-standalone-audit-s1-s8-see-framework-tasksmd)
- [4. Discrepancies](#4-discrepancies)

---

## WHAT THIS FOLDER IS

The owner's **AION_SANDBOX** design, read through the Structural Grammar: a seven-part design for a kernel-enforced process sandbox with declarative profiles, a fail-closed lifecycle and a tamper-evident hash-chained audit log, plus the proposed repository tree. It was written for a different system (the Reader, training and AI pipelines on Windows 10 with a Rust core, AppContainer, Job Objects and WSL2). **This repository ports the parts that fit** into `src/abzu_evidence/sandbox/`: profiles and validation, the audit chain, the lifecycle, the concurrency manager and the version handshake, with Docker/Podman as the kernel-enforced backend and a plain-process backend as the software-only one. The specs here are stored **verbatim**; this README holds the map, the port decisions and the discrepancies.

**Status of the design itself:** UNAUDITED and *not built* (Part 7 §7.8). Everything in it is design until verified.

---

## AI NAVIGATION INSTRUCTIONS

**If you are an AI reading this README:**

1. **Start at the library index**: [`../README.md`](../README.md), then return here for this folder.
2. **Specs are verbatim.** Never edit or "correct" a spec file; discrepancies are logged here and in [`../FRAMEWORK-TASKS.md`](../FRAMEWORK-TASKS.md).
3. **Navigate by line anchor.** The map below gives line numbers into each file; load only the part you need.
4. **Tags are active.** Every claim you produce from these specs needs an epistemic tag (`[D] [R] [S] [?] [M]`).
5. **Check the standalone audit** and the discrepancy table before relying on a statement; a spec that says UNAUDITED or "design, not built" bounds how far you may rely on it.

---

## CHOOSE YOUR PATH

| Who you are | Go here |
|---|---|
| New to the design | Part 7 first (honest state), then Part 2 (architecture) |
| Porting a part | The mapping table below, then the matching section of the spec |
| Reviewing the port | The deviation and discrepancy tables below, then `tests/sandbox/` |
| Owner | [![OPEN QUESTIONS_&_AUDITS](https://img.shields.io/badge/OPEN-QUESTIONS__&__AUDITS-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) |

**The files in this folder (verbatim):**

| File | Part | What it holds |
|---|---|---|
| [`AION-SANDBOX-PART-1-STRUCTURAL-READ.md`](AION-SANDBOX-PART-1-STRUCTURAL-READ.md) | Part 1 | Structural read: substrate, agency, six plan primitives, 12 live risks, gap map 14:9:6 |
| [`AION-SANDBOX-PART-2-ARCHITECTURE.md`](AION-SANDBOX-PART-2-ARCHITECTURE.md) | Part 2 | Four layers, Rust core + Python orchestration, backend trait, selection, concurrency, audit engine, fail-closed |
| [`AION-SANDBOX-PART-3-POLICY-SCHEMA.md`](AION-SANDBOX-PART-3-POLICY-SCHEMA.md) | Part 3 | YAML profile schema, seven profiles, validation V-1..V-12, resolution sequence, `extends` |
| [`AION-SANDBOX-PART-4-AUDIT-CHAIN.md`](AION-SANDBOX-PART-4-AUDIT-CHAIN.md) | Part 4 | Hash-chained JSONL audit: 16 events, canonical form, seals, rotation, 7-step verification, breaks |
| [`AION-SANDBOX-PART-5-LIFECYCLE.md`](AION-SANDBOX-PART-5-LIFECYCLE.md) | Part 5 | Nine-state machine, init/admit/apply/run/destroy, orphans, crash recovery, upgrades, shutdown |
| [`AION-SANDBOX-PART-6-INTEGRATION.md`](AION-SANDBOX-PART-6-INTEGRATION.md) | Part 6 | Consumers, adapter contract, pipes, install contract, version handshake, 16 failure modes |
| [`AION-SANDBOX-PART-7-HONEST-STATE.md`](AION-SANDBOX-PART-7-HONEST-STATE.md) | Part 7 | Consolidated gap map 47:17:7, seven Unknowns, falsification, first build, Ground Truth Ledger, integrity record |
| [`AION-SANDBOX-TREE.md`](AION-SANDBOX-TREE.md) | Tree | Proposed repository tree for the sandbox (Rust core, Python package, profiles, schemas, audit, tests) |

---

## 1. Line-anchored map

**Part 1** — `AION-SANDBOX-PART-1-STRUCTURAL-READ.md`

| Line | Section |
|---|---|
| 3 | 1.1 Session |
| 33 | 1.3 Agency |
| 64 | 1.4 Plan Primitives |
| 79 | 1.5 Risk Primitives |
| 137 | 1.10 Derived Reads |

**Part 2** — `AION-SANDBOX-PART-2-ARCHITECTURE.md`

| Line | Section |
|---|---|
| 8 | 2.1 The Four Layers |
| 78 | 2.3 Backend Abstraction |
| 106 | 2.4 Backend Selection |
| 127 | 2.5 Concurrency Manager |
| 239 | 2.9 Fail-Closed |

**Part 3** — `AION-SANDBOX-PART-3-POLICY-SCHEMA.md`

| Line | Section |
|---|---|
| 37 | 3.2 The Complete Schema |
| 189 | 3.4 Concrete Profiles |
| 438 | 3.5 Validation Rules |
| 467 | 3.6 Profile Resolution |
| 502 | 3.7 Profile Inheritance |

**Part 4** — `AION-SANDBOX-PART-4-AUDIT-CHAIN.md`

| Line | Section |
|---|---|
| 59 | 4.3 Event Schema |
| 127 | 4.4 Event Types |
| 174 | 4.5 Canonical Serialization |
| 213 | 4.6 Daily Seals |
| 257 | 4.8 Verification |
| 316 | 4.9 Recovery |

**Part 5** — `AION-SANDBOX-PART-5-LIFECYCLE.md`

| Line | Section |
|---|---|
| 10 | 5.1 State Machine |
| 73 | 5.2 Initialization |
| 129 | 5.4 Enforcement Application |
| 257 | 5.6 Destruction |
| 292 | 5.7 Orphan Cleanup |

**Part 6** — `AION-SANDBOX-PART-6-INTEGRATION.md`

| Line | Section |
|---|---|
| 43 | 6.2 Adapter Contract |
| 80 | 6.3 Pipe Communication |
| 180 | 6.5 Version Handshake |
| 224 | 6.7 Failure Modes |

**Part 7** — `AION-SANDBOX-PART-7-HONEST-STATE.md`

| Line | Section |
|---|---|
| 8 | 7.1 Gap Map |
| 30 | 7.2 Unknowns |
| 77 | 7.3 Falsification |
| 126 | 7.4 The First Build |
| 195 | 7.5 Ground Truth Ledger |
| 268 | 7.8 Integrity Record |

## 2. How the design maps onto this repository

| Design | In this repo | State |
|---|---|---|
| Part 2 four layers (Kernel / Core / Orchestration / Adapters) | kernel = Docker/Podman, core = `backends.py`, orchestration = `sandbox.py`, adapter = `adapter_amplify.py` | ported, Python only (no Rust core, no PyO3) |
| Part 2 §2.3 backend trait, two backends | `ContainerBackend` (kernel-enforced), `ProcessBackend` (software-only); Windows/WSL backends **not** ported | ported; container end-to-end unverified here (no daemon) |
| Part 2 §2.4 selection, no silent substitution | `select_backend`, `BackendUnavailable` | ported + tested |
| Part 2 §2.5 concurrency manager, priorities | `concurrency.py` | ported + threaded tests |
| Part 3 schema, V-1..V-12, `extends`, resolution | `profile.py`, `registry.py` | ported; V-8b, unknown-key rejection, duplicate-path rejection added |
| Part 3 seven profiles | **not shipped** (they target the Reader/AI pipelines); two repo profiles in `sandbox/data/profiles/` | the design's profiles stay here as reference; two of them fail the port's own validation (D81, D83) |
| Part 4 audit chain | `audit.py`, `canonical.py` | ported with the fixes for D79, D80, D84, D89, D90 |
| Part 4 §4.10 second medium | `seals_secondary/` copy, `verify_secondary` | ported (same machine); signing deferred as in the design |
| Part 4 zstd compression | not ported (dependency) | deferred |
| Part 5 lifecycle, rollback, idempotent destroy | `sandbox.py` (`Runtime`, `Sandbox`) | ported; destroy is idempotent (tested) |
| Part 5 orphan sweep | container label sweep + scratch-dir sweep at start | partly ported; periodic timer deferred |
| Part 5 shutdown, upgrade, WSL cold start | not ported | deferred |
| Part 6 adapters, version handshake | `adapter_amplify.py`, `version.py` | ported (API handshake at import) |
| Part 6 pipes, bridges, 16 failure modes | not ported (no pipe channel API; the bridges belong to another system) | deferred |
| Part 7 first build (six events, chain verifies, denied file denied) | `tests/sandbox/test_lifecycle_concurrency.py` | the event sequence and chain verification are tested; 'denied file is denied' needs the container backend (unverified here) |

**Deviations from the design text** (each is also a row in the discrepancy table): seals carry `first_event_prev_hash`; `verify_open` exists; the hash covers every field but `hash`; seals chain to the nearest earlier seal; unknown profile keys are rejected; a capability/network contradiction is rejected (V-8b); `enforcement.applied` carries an optional `not_enforced` list so no unenforced limit is a silent no-op.

## 3. Standalone audit (S1-S8, see `../FRAMEWORK-TASKS.md`)

| # | Check | Result |
|---|---|---|
| S1 | Readable without another framework? | ✔ Structural Grammar vocabulary is cited, but each Part restates what it uses |
| S2 | Depends on another framework for its definitions? | ~ cites SG sections, Protocol v3.3 (§V1, §G5, §T1.2) and the Reader Pipeline spec; the last two are **not supplied** |
| S3 | Optional vs required dependencies declared? | ✔ WSL2 and Hyper-V optional, Rust toolchain build-time only |
| S4 | Carries its own version/integrity record? | ✔ Part 7 §7.8 |
| S5 | Terminology defined in place? | ✔ |
| S6 | Falsification stated? | ✔ per Part and in Part 7 §7.3 (but see D86) |
| S7 | Machine-readable schemas for its outputs? | ✔ profile YAML, event JSON, seal JSON as text; the schema files named in the tree are not supplied |
| S8 | Internally consistent? | ✗ see D79–D92 |

## 4. Discrepancies

| ID | Discrepancy | Where | Status |
|---|---|---|---|
| D79 | **The seal omits a field its verifier uses.** Part 4 §4.8 step 5 reads `seal.first_event_prev_hash`, but the seal record in §4.6 has no such field. | PART-4 213–231 vs 283–287 | Port stores `first_event_prev_hash` in the seal |
| D80 | **`verify(date)` cannot verify an unsealed day.** §4.8 starts by loading the day's seal, yet §4.8 'Cadence' and Part 5 §5.8 (crash 3) verify the current, unsealed day on startup. | PART-4 257–265, 306–310; PART-5 338–342 | Port adds `verify_open` (chain-only) beside `verify` (sealed) |
| D81 | **Profile 6 contradicts itself.** `ai.code_execution` declares capability `network_denied` and `network.mode: loopback_only` with `loopback_exempt: true`. V-8 does not catch it. | PART-3 370–404 | Port rejects it (V-8b) and states the rule |
| D82 | **Profile 1 denies `.` while granting paths under `.`.** V-11 only forbids the same path being granted and denied; whether a parent-path deny is legal (and which wins) is not stated. | PART-3 213–220, 461 | Port keeps V-11 as exact-path equality; parent deny is open (Q41) |
| D83 | **Profile 5 violates V-7.** Its grants start `../AION_DATA/...`, but V-7 says paths 'must not escape the sandbox root with `..`'. V-7 also says paths may be 'absolute or relative to the sandbox root', which does not say what an absolute path outside the root means. | PART-3 357–361, 453 | Port rejects any `..` segment; absolute paths are allowed |
| D84 | **'Length-prefixed' canonical form is not length-prefixed.** §4.5 says the design adopts length-prefixed fields, then specifies sorted-key compact JSON, which has no length prefixes. | PART-4 174–176 vs 177–191 | Port implements the explicit rules (sorted compact JSON) |
| D85 | **The timestamp example contrasts two identical strings.** '2026-10-05T14:32:11.482Z, not 2026-10-05T14:32:11.482Z'. | PART-4 211 | Port fixes the format: always three digits, truncated |
| D86 | **Falsification families: six stated, seven named.** | PART-7 306–307 | Counted seven |
| D87 | **An unmeasured number is used as a fact.** 'WSL2 cold start ~37s' appears in §1.6, §1.9 and §3.10, while Part 5 §5.9 C-6 and Part 7 U-3 say the cold-start time on this machine is Unknown. | PART-1 108,131; PART-3 552 vs PART-5 367, PART-7 45 | Unresolved: measure (U-3) |
| D88 | **Event count per invocation.** Part 5 §5.12 writes 'typical: 5 ... actually 6'; Part 7 §7.4 expects six, but `concurrency.admitted` (E10) is also emitted whenever a request is admitted, which would make seven. | PART-5 447; PART-7 159 | Port emits E10 only when the request waited |
| D89 | **The hash leaves two fields unprotected.** §4.5 hashes eight named fields; the optional `notes` and `prev_day_hash` (§4.3) are not hashed, so they can be edited without detection. | PART-4 105–109, 196–206 | Port hashes every field except `hash` |
| D90 | **Seals chain to 'the previous day'.** A day with no events has no seal, so the next seal's `prev_day_seal_hash` has nothing to point to. | PART-4 213–236, 273–276 | Port chains to the most recent earlier seal |
| D91 | **Fail-closed count is garbled.** §6.7 says 'Four are fully fail-closed' and then lists ten; the 10 + 4 + 2 split is the one that sums to 16. | PART-6 355 | Counted: 10 / 4 / 2 |
| D92 | **A tenth state is used but not drawn.** Part 5 I-7 introduces `[FAILED_INIT]` ('a distinct state not shown in the main diagram'); the state machine says nine states and 'undeclared transitions are bugs'. | PART-5 90 vs 11 | Port halts with `ChainHalted` instead of a state |

Open owner questions: **Q41** is a deny on a parent path (`.`) legal alongside grants beneath it, and which wins (D82)? **Q42** should the design's seven Reader/training/AI profiles be filed as data in this repository once the Reader exists, or stay out? **Q43** is `network.mode: full` with a recorded `policy.violation` the intended way to declare a network exception (Part 5 E-4)? The port follows that reading.

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks--sandbox)

</div>
