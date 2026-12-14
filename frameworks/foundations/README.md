<!--
---
title: "frameworks/foundations — grammars other specs are built on"
doc_type: readme
scope: domain
domain: foundations
status: living
updated: 2026-12-13
tags: [foundations, structural-grammar, tags, evidence-rungs, collapse-test]
related: [../README.md, ../FRAMEWORK-TASKS.md]
---
-->
<div align="center">

<img src="../../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS / FOUNDATIONS

### Grammars and ground frameworks other specs are built on

<br/>

[![DOMAIN FOUNDATIONS](https://img.shields.io/badge/DOMAIN-FOUNDATIONS-6b3fa0?style=flat-square&labelColor=0d1117)](../README.md) ![SPECS 1_VERBATIM](https://img.shields.io/badge/SPECS-1__VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) [![DISCREPANCIES D67–D70](https://img.shields.io/badge/DISCREPANCIES-D67–D70-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) [![STATUS LIVING_GUIDE](https://img.shields.io/badge/STATUS-LIVING__GUIDE-0f3460?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) ![EPISTEMIC_STANDARD TAGS_ACTIVE](https://img.shields.io/badge/EPISTEMIC__STANDARD-TAGS__ACTIVE-2d6a4f?style=flat-square&labelColor=0d1117)

---

[Repository](../../README.md) · [Threat model](../../THREAT-MODEL.md) · [Open tasks](../../TASKS.md) · [Spec tasks](../FRAMEWORK-TASKS.md) · [Library index](../README.md)

</div>

---

## Table of Contents

- [WHAT THIS FOLDER IS](#what-this-folder-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [STRUCTURAL GRAMMAR v1.0 — `STRUCTURAL-GRAMMAR-v1.0.md`](#structural-grammar-v10--structural-grammar-v10md)
- [Discrepancies and gaps found while reading (this folder)](#discrepancies-and-gaps-found-while-reading-this-folder)

---

## WHAT THIS FOLDER IS

The Structural Grammar v1.0: tag system with evidence rungs, six plan primitives, 26 read markers, Collapse Test and Invariant-Testing. It stages the purpose metric that Scoring Bedrock builds on (D67).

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
| `STRUCTURAL-GRAMMAR-v1.0.md` | [![SPEC STRUCTURAL-GRAMMAR-v1.0](https://img.shields.io/badge/SPEC-STRUCTURAL--GRAMMAR--v1.0-16213e?style=flat-square&labelColor=0d1117)](STRUCTURAL-GRAMMAR-v1.0.md) |

---

| File | Framework | Version | Date | Status (own header) | Lines |
|---|---|---|---|---|---|
| [`STRUCTURAL-GRAMMAR-v1.0.md`](STRUCTURAL-GRAMMAR-v1.0.md) | THE STRUCTURAL GRAMMAR ("SG") | v1.0 (frozen baseline) | created 2026-10-05, revised 2026-10-10 | "declared finite project", **UNAUDITED** (fresh-context audit not met) | 3,906 |

> **Reading depth.** Read **in full**: Part 0 and the whole Core (lines 1–1,395), E1 Combination, E2 Read closure, E3 Comparison, E4 Recovery, E5 Epistemic protocols (to the end of Mechanism 7), E7 Limits and candidates (§XXIX–§XXX) and E9 Staged material (§XXXIII). **Not read line-by-line:** E6 *Systems tested* (§XXVI–§XXVIII, lines 2,885–3,265, the 70 KB evidence base) and E8 *Revision record* (§XXXI–§XXXII, lines 3,445–3,810) — I read their headings and the counts the file itself reports about them. The SG itself says E6 and E8 are evidence/record, "do not load to learn the grammar".

## STRUCTURAL GRAMMAR v1.0 — `STRUCTURAL-GRAMMAR-v1.0.md`

**Identity.** Author Sheldon K. Salmon (AionSystem). **This is the "Structural Grammar" that Build Protocol, Scoring Bedrock, RESEARCH, LUDIC, CRP and the Red-Team Protocol all cite** (as "SG v0.3.1" or "revised_v2"). Frozen at v1.0 on 2026-10-10; the Core is "frozen — after v1.0 the file changes only by errata or by the admission procedure with a version bump".

**What it is.** "An attempt at a *ground structural grammar*": a small fixed set of structural elements, rules for combining them, and a read procedure, so very different systems (a door, a calendar, a genome, a contract) can be described, compared and tested in the same terms. It says plainly it is **not** a periodic table yet (L-6: no ordering principle, no predictions filled in, no independent readers). Contents: a **5-tag system `[D] [R] [S] [?] [M]` with evidence rungs 5→0** and a **Source Deception Risk** rating (the origin of the tags BP, SB, RESEARCH and LUDIC reuse); a **foundation cascade**; **substrate** (History/Relation axioms, 4 base types, shapes); **agency** (6 modes, 5 faces); **six plan primitives** (**Container, Transform, Bound, Connect, Recurse, Synchronization**) each with a paired risk (Unrated, Unfalsifiable, Exempt, Coupled, Open, Desynchronization) and a universal risk (Misapplied); standalone axes **Rate, Cost, Depth**; **26 read markers**; 8 composition rules; **5 named compositions** (incl. the *Justification Chain* = Agrippa's trilemma: regress / arbitrary stop / circularity, declared vs silent stop); 16 read-rule properties; 4 derived reads (**primary element**, coherence ratio, self-consuming→reinforcing, **Gap Map**); 7 test protocols (Soft Test, ATP, **Collapse Test**, Null-Alternative, Predictive, Cross-test, Self-test); 7 epistemic mechanisms (incl. **Invariant-Testing**: HOLDS / PARTIAL / FAILS / UNDETERMINED); **39 systems read**; 110 findings dispositioned; honest limits L-1…L-9.

| Part | Content | Line |
|---|---|---|
| Header counts · citation ledger (`✓V`) · contents | | 1 · 36 · 39 |
| **Part 0** purpose, how to load, quick/full read, load map, six limits | | 90 |
| **Core:** Preamble **tags + rungs + SDR + retraction** | | 165 |
| Table of layers · §I Foundation · §II Substrate · §III Agency | | 254 · 303 · 382 · 523 |
| **§IV Plan primitives** · §V Risk primitives · §VI Axes · §VII Formula arguments · §VIII Read kinds · §X Register · §XI Principles | | 652 · 767 · 813 · 872 · 890 · 925 · 953 |
| §XX System-level properties (readable scope, **Evidentiary Density Standard**) · §XXIII counts · §XXIV formula · **§XXV read rules (26 markers)** | | 968 · 1099 · 1152 · 1343 |
| E1: §XII composition rules (8) · §XIII named compositions (5, incl. **Justification Chain**) | | 1410 · 1556 |
| E2: §XIV read-rule properties · §XV tags · **§XVI derived reads (primary element, Gap Map)** · §XVII matrix ops | | 1872 · 2149 · 2159 · 2240 |
| E3: §IX comparison, Greimas square · §XVIII structural limit · §XIX relationships (supersession, isomorphic cluster) | | 2263 · 2327 · 2356 |
| E4: §XXI recovery states · **E5: §XXII test protocols (Collapse Test = Test 3) and epistemic mechanisms (Invariant-Testing = Mechanism 7)** | | 2398 · 2425 |
| E6: §XXVI family of 29 systems · §XXVII 39 systems tested · §XXVIII collapses | *not read line-by-line* | 2893 · 2931 · 3231 |
| E7: §XXIX parked candidates and rejections · **§XXX the honest state (limits L-1…L-9)** | | 3274 · 3350 |
| E8: §XXXI revision record · §XXXII corpus expansion queue | *headings only* | 3453 · 3689 |
| **E9: §XXXIII the purpose metric — STAGED, NOT APPLIED** | | 3819 |

**Relevance to this package.** (1) It is the **source vocabulary** for the library's other frameworks — the tag system (`BP §T3.1 EMT`, `SB`, `RESEARCH`, `LUDIC` all copy it), the **primary element via Collapse Test** (RT §4.7, CRP §5.4, LUDIC §1.2 cite "SG §XVI.1"), the **Gap Map** (RESEARCH §4.3), and **Invariant-Testing** (a ready test shape for "does the property a spec says is preserved actually survive each transformation?" — directly relevant to property-based tests and the package's `--json-output`/manifest invariants). (2) **Source Deception Risk** and the retraction rule are the model for a per-source reliability field in the document-review path. (3) The **paired risks** (Unrated ≠ Safe, Unfalsifiable, Exempt, Coupled, Open, Desynchronization) are a compact risk-code scheme. (4) The SG's own refusal to overclaim ("v1.0 is unaudited; where this file and an independent check disagree, the check wins") is the standard the package's honesty rules follow.

**Standalone status** (`../FRAMEWORK-TASKS.md`): ✔ S1/S2/S3 (nothing required but the grammar itself; ADVERSARIA, the author's earlier framework, is the unsupplied source of its epistemic mechanisms), ✔ S4 (revision record, honest limits), ~ S7 (counts and formula are prose, no schema), ✗ S8 as a **foundation** (D67–D70: the frameworks built on it cite elements it declares staged or that it does not contain).

## Discrepancies and gaps found while reading (this folder)

| # | Finding | Where |
|---|---|---|
| D67 | **The SG stages the purpose metric that everything else treats as inherited.** SG v1.0 §XXXIII: "It is not part of the grammar … Not yet applied to the SG. Do not merge without a decision on each item" (CS-86…110), and §XXIX lists it as "staged". Scoring Bedrock v0.6 (dated the day *before* the freeze) grounds its purpose tuple `(T, R, τ, mode, c, μ, λ)` and Direction in "SG purpose metric (CS-88 through CS-101)" and claims "no new grammar; every element traces to an SG primitive"; BP §F.1 repeats it. Per the SG's own §XX.6, seven of those findings are below its density minimum. (Sharpens D17.) | SG 5, 30, 3348, 3821, 3878 vs SB 5, 38, 167, 595–597; BP 179 |
| D68 | **Three labels for one framework, and the counts don't match.** BP/RT/CRP/LUDIC/RESEARCH cite **SG v0.3.1** ("twenty-seven read markers, three read kinds" — BP §F.1); SB cites **"revised_v2, post-purpose-metric"**; the supplied file is **v1.0** with **26 markers, 2 read kinds, 18 primitives, 6 plan primitives** (incl. Synchronization). UAIRF v1.1 cites "SG v1.0". (Sharpens D36.) | SG 5, 14–17; BP 175; SB 5 |
| D69 | **Scoring Bedrock's SG cross-references don't resolve in SG v1.0.** SB cites "§XIII.5" for the purpose tuple and termination modes (SG §XIII.5 is the **Justification Chain**); "Container-Describe (§XIII, CS-12)" (SG v1.0 *queues* Container sub-modes Categorize/Describe for v1.1 — not admitted); a "Named Composition: Aggregate" (SG §XIII has five compositions, none called Aggregate); "Collapse Test procedure (§XII)" (SG: the Collapse Test is §XXII Part A Test 3; §XII is composition rules); "tag discipline (SG §T3.1)" (SG's is the Preamble; §T3.1 is BP's numbering). | SB 542, 551–552, 572, 592–602 vs SG 1556–1616, 2554, 3332, 165 |
| D70 | **The SG's own tag rule and its citation practice disagree.** Preamble: "all external literature or facts recalled from model memory" is `[S]`, and an unchecked citation is `[S]`; yet the file keeps `[D] Rung 5/4` on citation-grounded entries ("citation-grounded [D]: the author's attribution … not yet verified here"). BP §T3.1 and PDE §1 take the strict reading ("model memory is never [D]"). About 45 citations are still unverified (L-7). | SG 175, 183, 3439 vs BP 321–323 |

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks--foundations)

</div>
