<!--
---
title: "frameworks/verification — the UVM verification methodology"
doc_type: readme
scope: domain
domain: verification
status: living
updated: 2026-12-13
tags: [verification, invariants, mutation-testing, differential-testing, fuzzing, threat-model, second-oracle, tool-totality]
related: [../README.md, ../FRAMEWORK-TASKS.md, ../sandbox/README.md, ../../tests/README.md, ../../tools/mutation_check.py]
---
-->
<div align="center">

<img src="../../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS / VERIFICATION

### The UVM verification methodology

<br/>

[![DOMAIN VERIFICATION](https://img.shields.io/badge/DOMAIN-VERIFICATION-6b3fa0?style=flat-square&labelColor=0d1117)](../README.md) ![SPECS 3_VERBATIM](https://img.shields.io/badge/SPECS-3__VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) [![DISCREPANCIES D93–D95](https://img.shields.io/badge/DISCREPANCIES-D93–D95-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) [![STATUS LIVING_GUIDE](https://img.shields.io/badge/STATUS-LIVING__GUIDE-0f3460?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) ![EPISTEMIC_STANDARD TAGS_ACTIVE](https://img.shields.io/badge/EPISTEMIC__STANDARD-TAGS__ACTIVE-2d6a4f?style=flat-square&labelColor=0d1117)

---

[Repository](../../README.md) · [Threat model](../../THREAT-MODEL.md) · [Open tasks](../../TASKS.md) · [Spec tasks](../FRAMEWORK-TASKS.md) · [Library index](../README.md)

</div>

---

## Table of Contents

- [WHAT THIS FOLDER IS](#what-this-folder-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [1. Line-anchored map of the spec](#1-line-anchored-map-of-the-spec)
- [2. Standalone audit (S1-S8)](#2-standalone-audit-s1-s8)
- [3. Discrepancies](#3-discrepancies)

---

## WHAT THIS FOLDER IS

The owner's **Universal Bytecode VM** spec, its reference implementation and its mutation check. The VM itself is a toy (16 bytes, 16 cells, 8-bit values); what matters here is the **method** the spec uses to make its own verifier trustworthy, and this repository borrows that method for `abzu-evidence`:

| UVM section | Idea | Where it lives in this repo |
|---|---|---|
| §10 Invariants (S symmetries, I irrelevance, R run shape, C consistency) | laws that hold for every input, checked on thousands of generated cases | `tests/invariants/` |
| §13 `mutation_check.py` | inject one bug at a time and require a test to fail | `tools/mutation_check.py` (29 bugs, all caught) |
| §15 host-side hardening, §16 tool totality T1-T6, fuzz targets | every tool run ends in a verdict or a typed error, never a traceback; bounded work; deterministic; no surprise side effects | `tests/redteam/test_rt_cli_totality.py`, typed errors and exit codes in `cli.py` |
| §17 second oracle D1-D6 | a separately structured implementation cross-checks the first | `tests/oracle/` (provenance disclosed: same author lineage, so common-mode risk is reduced, not removed) |
| §18 threat model, §18.6 OS-level sandbox | say what is NOT guaranteed; run untrusted input in a container | `src/abzu_evidence/container.py`, `sandbox/` |
| §16.1 exit codes (0 ok, 1 negative, 2 typed error, 3 unproven, 70 internal, 130 interrupt) | one table for every command | `cli.py` (3 unused) |

**Verified here (cloud session, 2026-12-13):** `python UVM-v0.4.py selftest --no-c` printed `ALL PASSED` (47 checks reported; the C differential test was skipped); `spec-sync ... --check` printed `spec is in sync`. **Not run:** the mutation check itself (`UVM-MUTATION-CHECK.py`), the C differential test, and everything the spec marks "planned for v0.6" (it is design only).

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
| Learning the method | Spec §10, §13, §16, §17, §18 (map below) |
| Applying it to another tool | The table above, then `tests/README.md` |
| Checking the claims | Run the commands in the verified-here paragraph |
| Owner | [![OPEN QUESTIONS_&_AUDITS](https://img.shields.io/badge/OPEN-QUESTIONS__&__AUDITS-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) |

**The files in this folder (verbatim):**

| File | What it holds |
|---|---|
| [`UNIVERSAL-VM-SPEC-v0.6.md`](UNIVERSAL-VM-SPEC-v0.6.md) | Spec v0.6 (design draft): a 16-byte bytecode VM, its exact analysis, 13 invariants, paired strands, host hardening, tool totality, second oracle, threat model |
| [`UVM-v0.4.py`](UVM-v0.4.py) | Reference implementation of the machine, assembler, validator, exact model checker, `explain`, the C port generator and the self-test (v0.4; v0.6 sections 11 and 15-18 are not yet implemented) |
| [`UVM-MUTATION-CHECK.py`](UVM-MUTATION-CHECK.py) | Injects 23 deliberate bugs into a copy of the VM, one at a time, and reports whether the self-test notices (supplied as `mutation_check_2.py`; it expects `uvm_v0_4.py`) |

---

## 1. Line-anchored map of the spec

| Line | Section |
|---|---|
| 9 | §1 What changed (v0.2 to v0.6) |
| 68 | §2 Machine |
| 75 | §3 Instruction set (generated table) |
| 117 | §5 Totality guarantees (machine, then tools) |
| 168 | §8 Exact analysis over all inputs |
| 211 | §10 Invariants (S1-S2, I1-I5, R1-R4, C1-C2) |
| 240 | §11 Paired strands: a program and its promise (design complete, not implemented) |
| 631 | §12 Conformance and portability (24 vectors) |
| 668 | §13 Verification of the verifier (planned 54 groups, 35 injected bugs) |
| 750 | §15 Host-side hardening (rules W1-W10, limits, error codes) |
| 913 | §16 Tool totality and fuzzing (T1-T6, six fuzz targets) |
| 976 | §17 The second oracle (O1-O7, D1-D6) |
| 1024 | §18 Threat model (G1-G7 guarantees, N1-N10 non-guarantees, 18.6 sandbox recipes) |
| 1106 | §19 Known limits |
| 1121 | §20 Roadmap |

## 2. Standalone audit (S1-S8)

| # | Check | Result |
|---|---|---|
| S1 | Readable without another framework? | ✔ self-contained; it cites no other AION framework |
| S2 | Depends on another framework? | ✔ none |
| S3 | Optional vs required parts declared? | ✔ the oracle and C compiler are optional and a missing oracle is never a pass |
| S4 | Version and status stated? | ✔ line 3: v0.6 is a **design spec**; code is v0.4 |
| S5 | Terminology defined in place? | ✔ |
| S6 | Falsification stated? | ✔ §13 table (what each check catches), §17.6 (what the oracle cannot) |
| S7 | Machine-readable outputs? | ✔ `--json`, generated tables checked by `spec-sync` |
| S8 | Internally consistent? | ~ the arithmetic checks out (24+10+2+6+6+6=54 groups; 23+4+8=35 bugs; 13+8+6=27 invariants); see D93-D95 for the loose ends |

## 3. Discrepancies

| ID | Discrepancy | Where | Status |
|---|---|---|---|
| D93 | **The supplied mutation script is named `mutation_check_2.py` and targets `uvm_v0_4.py`**, while the spec calls it `mutation_check.py` and says it targets `uvm_v0_6.py` (35 bugs). The supplied script holds the 23 v0.4 bugs only. | SPEC 706; MUTATION-CHECK 1-10, 21-76 | filed under neutral names; the 12 v0.6 mutants do not exist yet |
| D94 | **The same spec file was supplied twice** (byte-identical) in two uploads. | n/a | one copy filed |
| D95 | **'24 implemented groups' vs the self-test output.** The spec counts 24 property groups; `selftest` printed 47 `ok` lines when run here. | SPEC 698 | unresolved: the counting unit is not defined |

Open owner question **Q44**: should the oracle for this repository be written by a different author or a fresh AI session that has not seen the package (UVM rule O2)? The current oracle was written by the same lineage and says so in its header.

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks--verification)

</div>
