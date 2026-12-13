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

# frameworks/foundations — grammars and ground frameworks other specs are built on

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
