<!--
---
title: "frameworks/review — document-review frameworks"
doc_type: readme
scope: domain
domain: review
status: living
updated: 2026-12-13
tags: [review, document-review, red-team, tef, pkpf, legal, uairf, research, why-protocol, keystone-descent]
related: [../README.md, ../FRAMEWORK-TASKS.md]
---
-->
<div align="center">

<img src="../../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS / REVIEW

### Document-review frameworks

<br/>

[![DOMAIN REVIEW](https://img.shields.io/badge/DOMAIN-REVIEW-6b3fa0?style=flat-square&labelColor=0d1117)](../README.md) ![SPECS 9_VERBATIM](https://img.shields.io/badge/SPECS-9__VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) [![DISCREPANCIES D20–D52, D71–D78](https://img.shields.io/badge/DISCREPANCIES-D20–D52,_D71–D78-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) [![STATUS LIVING_GUIDE](https://img.shields.io/badge/STATUS-LIVING__GUIDE-0f3460?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) ![EPISTEMIC_STANDARD TAGS_ACTIVE](https://img.shields.io/badge/EPISTEMIC__STANDARD-TAGS__ACTIVE-2d6a4f?style=flat-square&labelColor=0d1117)

---

[Repository](../../README.md) · [Threat model](../../THREAT-MODEL.md) · [Open tasks](../../TASKS.md) · [Spec tasks](../FRAMEWORK-TASKS.md) · [Library index](../README.md)

</div>

---

## Table of Contents

- [WHAT THIS FOLDER IS](#what-this-folder-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [1. TEF v0.3 — `TEF-v0.3.md`](#1-tef-v03--tef-v03md)
- [2. PKPF v0.6 — `PKPF-v0.6.md`](#2-pkpf-v06--pkpf-v06md)
- [3. How this maps onto the code in `src/`](#3-how-this-maps-onto-the-code-in-src)
- [4. Discrepancies and gaps found while reading (this folder)](#4-discrepancies-and-gaps-found-while-reading-this-folder)
- [5. Batch 5 additions — two more review protocols](#5-batch-5-additions--two-more-review-protocols)
- [6. Discrepancies and gaps found while reading batch 5 (also covers `governance/` and `prompts/`)](#6-discrepancies-and-gaps-found-while-reading-batch-5-also-covers-governance-and-prompts)
- [7. Batch 6 additions — RESEARCH and WHY PROTOCOL](#7-batch-6-additions--research-and-why-protocol)
- [8. Discrepancies and gaps found while reading batch 6](#8-discrepancies-and-gaps-found-while-reading-batch-6)
- [9. Batch 8 additions — LEGAL, UAIRF, Keystone Descent](#9-batch-8-additions--legal-uairf-keystone-descent)
- [10. Discrepancies and gaps found while reading batch 8](#10-discrepancies-and-gaps-found-while-reading-batch-8)

---

## WHAT THIS FOLDER IS

Document-review frameworks: TEF, PKPF, the Bedrock Red-Team Protocol, Advocatus Diaboli, RESEARCH, WHY PROTOCOL, LEGAL, UAIRF and Keystone Descent (PDF). They feed the planned documents-and-frameworks review path. Includes the cross-protocol discrepancy tables D20–D52 and D71–D78.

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
| `ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md` | [![SPEC ADVOCATUS-DIABOLI-PROTOCOL-v0.9](https://img.shields.io/badge/SPEC-ADVOCATUS--DIABOLI--PROTOCOL--v0.9-16213e?style=flat-square&labelColor=0d1117)](ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md) |
| `BEDROCK-RED-TEAM-PROTOCOL-v3.1.md` | [![SPEC BEDROCK-RED-TEAM-PROTOCOL-v3.1](https://img.shields.io/badge/SPEC-BEDROCK--RED--TEAM--PROTOCOL--v3.1-16213e?style=flat-square&labelColor=0d1117)](BEDROCK-RED-TEAM-PROTOCOL-v3.1.md) |
| `KEYSTONE-DESCENT-v1.6.pdf` | [![SPEC KEYSTONE-DESCENT-v1.6](https://img.shields.io/badge/SPEC-KEYSTONE--DESCENT--v1.6-16213e?style=flat-square&labelColor=0d1117)](KEYSTONE-DESCENT-v1.6.pdf) |
| `LEGAL-v3.1.md` | [![SPEC LEGAL-v3.1](https://img.shields.io/badge/SPEC-LEGAL--v3.1-16213e?style=flat-square&labelColor=0d1117)](LEGAL-v3.1.md) |
| `PKPF-v0.6.md` | [![SPEC PKPF-v0.6](https://img.shields.io/badge/SPEC-PKPF--v0.6-16213e?style=flat-square&labelColor=0d1117)](PKPF-v0.6.md) |
| `RESEARCH-v3.1.md` | [![SPEC RESEARCH-v3.1](https://img.shields.io/badge/SPEC-RESEARCH--v3.1-16213e?style=flat-square&labelColor=0d1117)](RESEARCH-v3.1.md) |
| `TEF-v0.3.md` | [![SPEC TEF-v0.3](https://img.shields.io/badge/SPEC-TEF--v0.3-16213e?style=flat-square&labelColor=0d1117)](TEF-v0.3.md) |
| `UAIRF-v1.1.md` | [![SPEC UAIRF-v1.1](https://img.shields.io/badge/SPEC-UAIRF--v1.1-16213e?style=flat-square&labelColor=0d1117)](UAIRF-v1.1.md) |
| `WHY-PROTOCOL-v0.4.md` | [![SPEC WHY-PROTOCOL-v0.4](https://img.shields.io/badge/SPEC-WHY--PROTOCOL--v0.4-16213e?style=flat-square&labelColor=0d1117)](WHY-PROTOCOL-v0.4.md) |

---

Frameworks for reviewing **documents** (specifications, regulations, contracts, policy papers, other frameworks) rather than code. They matter to this package because the north star includes running *documents and frameworks* — not only source code — through the same risk/failure-code pipeline.

| File | Framework | Version | Date | Status (own header) | Lines |
|---|---|---|---|---|---|
| [`TEF-v0.3.md`](TEF-v0.3.md) | THE EVIDENTIAL FRAMEWORK ("TEF") | v0.3 (supersedes v0.2) | 2026-09 (ledger dated 2026-09-18) | DRAFT — v0.3 standalone build, single-lineage, UNAUDITED | 748 |
| [`PKPF-v0.6.md`](PKPF-v0.6.md) | PLANKTON'S KRABBY PATTY FORMULA ("PKPF") | v0.6 (supersedes v0.5) | — (undated) | DRAFT — v0.6 fused build, single-lineage, UNAUDITED | 1,709 |
| [`BEDROCK-RED-TEAM-PROTOCOL-v3.1.md`](BEDROCK-RED-TEAM-PROTOCOL-v3.1.md) | BEDROCK RED-TEAM PROTOCOL | v3.1 (stopped, round 3 of 3) | (undated) | UNAUDITED | 452 |
| [`ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md`](ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md) | ADVOCATUS DIABOLI PROTOCOL (ADP) | v0.9 (2026-08-31) | 2026-08-31 | red-team method; self-tested plus one independent run | 502 |
| [`RESEARCH-v3.1.md`](RESEARCH-v3.1.md) | RESEARCH — THE EMPIRICAL GROUNDING ENGINE | v3.1 | (undated) | ACTIVE · UNAUDITED | 614 |
| [`WHY-PROTOCOL-v0.4.md`](WHY-PROTOCOL-v0.4.md) | WHY PROTOCOL — recursive descent interrogative | v0.4 | 2026-09-11 | UNAUDITED | 660 |
| [`LEGAL-v3.1.md`](LEGAL-v3.1.md) | LEGAL — Legal Epistemic Adversarial Review (15 attack methods) | v3.1 | — | M-NASCENT | 948 |
| [`UAIRF-v1.1.md`](UAIRF-v1.1.md) | UNIVERSAL ADVERSARIAL INVARIANT REVIEW FRAMEWORK | v1.1 | 2026 | working baseline, not validated | 2,821 |
| [`KEYSTONE-DESCENT-v1.6.pdf`](KEYSTONE-DESCENT-v1.6.pdf) | KEYSTONE DESCENT (public edition, PDF) | v1.6 | 2026-12-05 | working draft, unvalidated, CC BY 4.0 | 12 pp |

> **Reading depth.** Files in sections 1–7 were read **in full** (batch 8's UAIRF only in part — see §9), line by line, before this README was written. Line numbers below are for the stored (verbatim, never edited) copies.

**How the two fit together.** TEF answers *"where does each claim in this document come from?"* (source-tagging, per claim). PKPF answers *"which review lenses have we run, which haven't we, and what did they find?"* (coverage tracking, per document class). TEF is a lens; PKPF is the bookkeeping that decides which lenses to run next. They do not reference each other.

---

## 1. TEF v0.3 — `TEF-v0.3.md`

**Identity.** Author Sheldon K. Salmon, built with Claude. *Grounding document:* the **TEF Research Ledger (CES-01…CES-21, 2026-09-18)** — not supplied. v0.3 fixes defects in v0.2 that the ledger found (Appendix A, D1–D7).

**What it is.** A source-classification method for document review. Every claim gets an **apparent tag** (how it reads) and an **actual tag** (what it structurally is). A mismatch is a **fracture**. It deliberately does **not** judge truth, rank tags by strength, or recommend edits (Purpose & Claims, lines 27–54).

| Part | Content | Line |
|---|---|---|
| Prologue — what changed | Quechua evidentials are *not* obligatory (absence implies direct); `-mi` = "best possible grounds"; three secondary markers were misglossed | 10 |
| §1 Components (5) | Tag Set · Provenance Requirement · Fracture Detector · [K] Sub-Taxonomy · Cross-Tradition Precedent | 56 |
| §2 Tag set | `[D]` direct · `[R-doc]` / `[R-ext]` inference · `[Q-2nd]` / `[Q-3rd]` / `[Q-folk]` reportative · `[S]` strategic assertion · `[K]` common knowledge · `[?]` unknown · `[M]` meta; apparent-vs-actual tagging convention | 65 |
| §3 Provenance requirement | what each tag must carry to be valid (named source, locator, assumption declaration, external anchor, …); substates `[Q-unbacked]`, `[Q-orphan]`, `[Q-ambig]`; the hadith "reception-verb" idea | 121 |
| §4 Fracture detector | four fractures: reportative-as-`[D]`, strategic-as-`[D]`, external-inference-as-internal, `[K]`-as-`[D]`; **no ranking** rule | 160 |
| §5 `[K]` sub-taxonomy | six sub-types (`rhet, inst, trad, jur, tech, def`) with a Vincent-of-Lérins three-axis test | 203 |
| §6 Quechua mapping (corrected) · §7 Cross-tradition precedent (7 traditions) | mnemonic and grounding | 280 · 326 |
| §8 How to run | one document in; evidential map (5 parts) out; 5-step sequence | 385 |
| §9–§11 Worked examples | EU AI Act paper · ISA guidance · hadith method applied to the Research Ledger | 416 · 463 · 512 |
| §12 Does / doesn't · §13 Limitations (15) and open items (16) · §14 Version history · §15 Migration table · §16 Naming | | 550 · 585 · 650 · 655 · 681 |
| Appendices A–D | Defect register · Expansion register · Open precedent axes · CES cross-reference | 686 · 697 · 713 · 724 |

**Why it matters for the package.** It is a ready-made **machine-friendly classification of claim provenance**. Concrete uses: tag the claims in a docstring/README/spec an LLM is asked to implement; flag `[Q-3rd]` ("studies show"), `[S]`-as-`[D]` and `[K]`-as-`[D]` in documents run through the future document-review path; reuse "fracture = apparent ≠ actual" as a finding shape in the risk/failure-code catalogue. **Note** TEF is explicitly judgment-based (Limitation 1) — it gives no algorithm — so any automation would be heuristic and must say so.

**Standalone status** (see `../FRAMEWORK-TASKS.md`): ✔ S1 (declares no framework dependency), ~ S2 (every claim about its own grounding cites **CES-01…21 from the unsupplied Research Ledger** — Appendix D maps them but the ledger text is not inside TEF), ✔ S4 (version history, migration table, defect register), ✔ S3 (no optional integrations required), ~ S7 (no machine-readable tag/fracture schema; "output format" is open item 12), ✗ S8 (internal inconsistencies D20–D24 below).

---

## 2. PKPF v0.6 — `PKPF-v0.6.md`

**Identity.** Author Sheldon K. Salmon, built with Claude over multiple conversations. *Method applied:* "Risk in the Risk in the Risk". *Companion document:* **ANOMALY STRATIFICATION & RESPONSE FRAMEWORK (ASRF) v0.5** — not supplied; coupled at §4.10 and reviewed live as Worked Example 3. Its header declares **no Dependencies line**.

**What it is.** A "dual-mode review-coverage framework for recursive risk decomposition in document analysis". Instead of re-running every lens from scratch on each document ("Plankton never accumulates"), it *records* which review modalities were tried on which document class, *computes* the complement (what hasn't been tried), and *detects anomalies* (documents no known modality fits). Nothing it produces is verification — "findings still require the Bite" (a human read-through).

| Part | Content | Line |
|---|---|---|
| Prologue (what changed v0.3 → v0.6) | v0.6 = third live run: PKPF applied to its own companion ASRF | 1 |
| §1 Components (7) | Patty (the document) · Grill (available lenses) · Bite · Formula · Complement · Dead Batch · Live Grill | 54 |
| §2 Mode selection | four YES/NO criteria S1–S4 → first-match-wins → COMPLEMENT / REPERTOIRE / BOTH (default BOTH when ambiguous); `MODE:` declaration line | 73 |
| §3 Trajectory **COMPLEMENT** | coverage table; rank = coverage × fusion potential ÷ cost; **Dead Batch log**; Live Grill queue | 124 |
| §4 Trajectory **REPERTOIRE** | receptor table with confidence bands LOW/MEDIUM/HIGH; **anomaly test** MATCH / WEAK MATCH / ANOMALY; repertoire expansion; binding log; **§4.8 signal-caveat detection (two-pass)**; **§4.9 genre-scope test** (ordered four checks after Swales 1990, dual-response when genre is mixed); **§4.10 ASRF coupling**; **§4.11 five candidate modalities** (boundary-definition, undefined-judgment-term, data-provenance, enforcement-mechanism, adversarial-craft) | 222 |
| §5 Fusion | modality / trajectory / cross-document fusion, fusion-pair ranking, **Symmetry Audit Rule** (§5.5), cross-document comparison with N-class scaling (§5.6), batch mode (§5.7), Domain Friction dual-response (§5.8) | 548 |
| §6 Worked examples | EU AI Act paper · ISA guidance · **ASRF v0.4** (self-referential) · 2- and 3-class comparison | 730 |
| §7 **Harvest Block** | the single output schema (`HARVEST BLOCK:` with ~14 fields) | 1482 |
| §8 Limitations & open items | 8.1 limitations (incl. new v0.6 ones) · 8.2 open for v0.7 · 8.3 answered · 8.4 carried | 1556 |
| §9 Migration (v0.5→v0.6) · §10 Version history · §11 Naming · §12 Grounding index · Protocol Integrity Record | | 1637 · 1661 · 1671 · 1684 · 1700 |

**Why it matters for the package.** It is the closest thing in the library to a **test-selection learner**: its Dead Batch / Repertoire / Coverage tables are the same idea as a ledger of *which checks have found something on which kind of code*, and its **Harvest Block** is a ready template for a per-run result object. Concretely reusable: the *genre filter* (don't run a check that cannot apply to this artifact type), *signal-caveat* (a document naming an open question and declining to pursue it is a finding), the *Symmetry Audit* (does the artifact obey the standard it imposes — e.g. do CAL's own checks pass CAL?), and the rule that results are **"REVIEW-PASS ARTIFACT — findings logged, not verified"** (compare the package's own HUMAN_REVIEW/BYPASSED honesty rules).

**Standalone status** (see `../FRAMEWORK-TASKS.md`): ✗ S1 (companion ASRF v0.5 is needed for the severity-conditional verifier rule in §4.10; the body also relies on unsupplied "4LRR / Risk in the Risk", LUDIC, "Ember reservoir", PROPORTION, OCTOPUS, AA, PDE, "Do No Harm"/"Constitution stack" — none declared as dependencies, D29), ✗ S2 (as above), ✗ S3 (§4.10 is not optional), ✔ S4 (migration table, version history, integrity record, disclosed omission), ✔ S7 (Harvest Block is an explicit schema), ✗ S8 (D25–D30). It is also 203 KB, mostly worked-example history — a standalone v0.7 should split the **normative core** (§1–§5, §7) from the **evidence record** (§6, §10).

---

## 3. How this maps onto the code in `src/`

| Package element | Related framework idea | Fidelity |
|---|---|---|
| `Finding` / `register` (PDE) | TEF fracture shape; PKPF Harvest Block | none — PDE types predate both |
| `manifest` `compliance_manifest.json` | PKPF Harvest Block (`status: REVIEW-PASS ARTIFACT`) | conceptual only |
| `cli --json-output` | TEF "evidential map" output | none (TEF leaves format open, item 12) |
| `scanner` / gates | PKPF genre filter, coverage table | none |

Per the owner's direction **no code changes follow from this**; the specs are still being collected (`../FRAMEWORK-TASKS.md`).

## 4. Discrepancies and gaps found while reading (this folder)

| # | Finding | Where |
|---|---|---|
| D20 | TEF header says every v0.2 section is "dispositioned in **§17 (Migration Table)**"; the migration table is **§15** (there is no §17). | TEF 7 vs 655 |
| D21 | TEF claims "Nothing silently dropped", but the migration table lists v0.2 "§10 Cross-Document Pattern — CARRIED / Minor revision" and **v0.3 has no cross-document-pattern section** (its §10 is Worked Example 2). The only trace is the §15 row itself. | TEF 8, 670, 679 |
| D22 | TEF says "**Eight** tags" (§1, §2) but the §2 table has **ten** rows (`D, R-doc, R-ext, Q-2nd, Q-3rd, Q-folk, S, K, ?, M`) — and four further tags/substates used elsewhere (`Q-unbacked`, `Q-orphan`, `Q-ambig`, `R-ext-ungrounded`) are not in the table. | TEF 28, 57, 66–78, 125, 149–158 |
| D23 | TEF is built on the **TEF Research Ledger (CES-01…21)** which is not in the document; claims such as "-cha is an allomorph of -chá" rest on it (S2). The ledger's own §11 reading describes it as second-hand in places. | TEF 9, 724–748 |
| D24 | TEF Worked Example 2 contains an editing artefact: "Claim 5: *Ninhursag's healing methodology…* (Not applicable — this is from a different document.)" followed by a replacement Claim 5. | TEF 497–501 |
| D25 | PKPF §2.2's last rule says "**COMPLEMENT — otherwise**", but all three worked examples (S2 true, S1/S3/S4 false) record "default rule (§2.5) fired → **BOTH**". Walking §2.2 literally gives COMPLEMENT; BOTH is justified only by §2.5's "ambiguous → BOTH". | PKPF 91, 106, 753, 940, 1288 |
| D26 | PKPF's confidence bands (HIGH = 7+ bindings, MEDIUM = 3–6) are contradicted in use: statutory-text/timing/linkage are "promoted to MEDIUM" after **one** binding to make the EU-AI-Act anomaly test a MATCH, while the same receptors appear as LOW in §4.2; severity calibration is HIGH at "2+" (v0.4 table) and "3+" (v0.6) bindings. | PKPF 240–262, 761–770, 533 |
| D27 | PKPF §4.8 Pass 2 is described as "passed **both** clauses" and "the **two-clause** test", but the operational cut it applies has **three** clauses (a)(b)(c). | PKPF 384–388 |
| D28 | PKPF counts drift: §3.4 says "**Six** receptors logged LIVE" above a table of **seven** rows; the Harvest Block says "6 LIVE entries" but also "7 receptor bindings"; the ISA class is called "International regulatory guidance" in §6.3.2 and "ISA environmental regulatory guidance" elsewhere. | PKPF 210–219, 950, 1395, 1429 |
| D29 | PKPF names only ASRF as a companion, yet depends on unsupplied/undeclared frameworks: 4LRR ("Risk in the Risk in the Risk" method), LUDIC, "Ember reservoir", PROPORTION, OCTOPUS, AA, PDE, "Do No Harm", "Constitution stack". | PKPF 5–7, 207, 261, 345, 488, 587, 612 |
| D30 | PKPF §4.7 says a single review "cannot rewrite the repertoire it depends on" (one-way, stable), yet §4.4 and every worked example add receptors **during** the pass. Only §4.10's severity rule gates this. | PKPF 344–345 vs 293, 925 |
| D31 | TEF v0.3 says it **replaces the flat `[D]/[R]/[S]/[?]/[M]` tag system** "used in prior documents", but every other supplied spec (CAL, PRAXIS — which call them "ECF tags" — and the others that quote `[D]/[R]/[S]/[?]`) still uses the flat tags. No re-tagging plan exists, and TEF's `[S]` ("author's position") differs from the flat `[S]` of CAL/PRAXIS ("strategic"). | TEF 54 vs CAL v0.3 1235, PRAXIS v0.7 1130 ("ECF tags") |

---

## 5. Batch 5 additions — two more review protocols

### 5a. BEDROCK RED-TEAM PROTOCOL v3.1 — `BEDROCK-RED-TEAM-PROTOCOL-v3.1.md`

**Identity.** Round 3 of 3 under BP v1.0, `UNAUDITED`, status `STOPPED at v3.1`. Built by Claude at Architect charge.

**What it is.** A directive block that forces a **specific minimum depth** when a fresh AI is just told "review this": six checks — **(1) traceability, (2) self-consistency, (3) purpose-fit, (4) empirical grounding, (5) source tier, (6) extrapolation vs established** — each with What / Why / Evidenced precedent / Counter-prompt / Test / Failure mode. Invariant (§P.3): every check is *applied* (with findings or the declared no-findings state) or *explicitly skipped with a reason*; **silent skipping fails**; no whole-output certainty score. Output ends with a `Check Disposition` line (`findings-present | no-findings | skipped` per check) and one `EVIDENCE_ROW`. It "raises the floor, not the ceiling" of the default review.

| Part | Line |
|---|---|
| §P purpose · τ · invariant · reflexivity | 15 |
| §0 cross-framework **inheritance rule** (inherit a framework's *fixes*, not just its structure) | 40 |
| §1 subject · §2 scale (HIGH/MEDIUM/LOW, ±1 tier) · §3 output purpose | 55 · 65 · 88 |
| §4 the six checks · §4.7 Collapse Test (primary element = Transform) | 110 · 191 |
| §5 how they run (one operation, six object classes; conflicts both emitted) | 226 |
| §6 four unevidenced candidates (steelman, unstated assumptions, severity weighting, absence check) — tagged `[?]` | 243 |
| §7 grounded references (Bai 2022, Perez 2022) | 254 |
| §8 **paste-ready directive block** | 273 |
| §9 handoff + evidence rows · §10 limits · §11 migration · §12 integrity · STOP | 324 · 359 · 370 · 395 · 433 |

**Relevance to this package.** Its **disposition-line invariant** (declare applied / no-findings / skipped-with-reason; never skip silently) is the same rule the package applies to bypassed gates, and `Check Disposition` + `EVIDENCE_ROW` is a ready **result shape** for the document-review path. The six counter-prompts are directly usable as LLM-plugin review prompts.

### 5b. ADVOCATUS DIABOLI PROTOCOL v0.9 — `ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md`

**Identity.** Written in the model's voice; v0.9 dated 2026-08-31; bound by Bedrock Prompting Protocol v1.0 and "Current Rider Protocol v2.0" (the supplied CRP is v3.1 — **D41**). It describes itself as an *analogy*: the historical mechanics (the Promotor Fidei, Lambertini, the 1983 reform, with the primary text read) are sourced; applying them to modern document review is the document's own claim.

**What it is.** Seven checks, each from the canonization process: **(1) full-dossier objection duty** (every section flagged or checked-clean — no sampling), **(2) hard gate, not advisory log**, **(3) natural-explanation-first**, **(4) motive-adversarial duty**, **(5) interrogatory pre-design**, **(6) extraordinary-claim admissibility gate** (Lambertini's seven sub-questions), **(7) independent counter-expert requirement**. Plus a phased **operating sequence** (Phase 0 scope intake → Phase 5 report), a **Tier-1 (tooling) / Tier-2 (human) split**, a fixed **Output format**, a worked example, an honest **meta-check** (a secondary source overstated the 1983 reform; corrected from the primary text), five **open findings**, and **two demonstrations**: a self-test (v0.7–v0.8, including a falsifiability diff against a plain-skeptic pass) and an independent run on EU AI Act Arts 51–56 as amended by Reg. (EU) 2026/1744 (7 findings).

| Part | Line |
|---|---|
| Epistemic status · Purpose & scope · Definitions | 20 · 32 · 42 |
| **The seven checks** | 55 |
| Operating sequence (Phases 0–5) · Tier-split · Output format | 118 · 141 · 162 |
| Worked example (illustrative) · meta-check | 197 · 244 |
| Open findings (5) | 256 |
| Independent demonstration (EU AI Act Arts 51–56) | 274 |
| Self-test demonstration (Stage 1) · Grounded references · **Directive block (paste-ready)** | 420 · 436 · 458 |

**Its own honest finding about itself (line 266):** most of what ADP catches, careful generic skepticism also catches; the **non-redundant contribution is check 6's structured admissibility gate**, and the plain pass found something ADP has no check for — **selective disclosure** — left as an unadded eighth-check candidate.

**Relevance to this package.** ADP's **check 1** (list every section as flagged / checked-clean) is mechanical — a natural **Tier-1 tool** in the document-review path — and its output template (`Sections reviewed / Findings / Extraordinary claims / Expert corroboration / Interrogatories`) is a ready finding report. The Tier-1/Tier-2 split is the same human-in-the-loop line the package draws with `HUMAN_REVIEW`. Check 7 (who selected the verifier?) is what the package's own D2 "council weighting" disclosure is about.

**Standalone status of 5a and 5b** (`../FRAMEWORK-TASKS.md`): Red-Team Protocol — ✗ S1/S2 (SG v0.3.1, SB v0.6, **RESEARCH v3.1**, BP v1.0 inherited by name), though it says "Standalone: YES" (D35); ✔ S4, ~ S7, ✗ S8 (D32, D33, D34). ADP — ✔ S1 in the strict sense (it names no AION framework except the two Bedrock protocols it is "bound by", and one of those is stale), ✔ S2 for its method (all seven checks fully defined), ✔ S4 (changelog, open findings, honest limits), ✔ S7 (Output format), ✗ S5 (S1/S2 severity levels undefined — D40), ~ S8 (D40, D41, D42).

## 6. Discrepancies and gaps found while reading batch 5 (also covers `governance/` and `prompts/`)

| # | Finding | Where |
|---|---|---|
| D32 | **τ reachability contradicts BP.** BP requires a τ that "can be run by someone other than the author" and gives as its own τ "a fresh AI … can run one complete build cycle" (cross-party). The Red-Team Protocol's "RT2-BR-01 fix" makes τ "**reachable by the protocol author**" ("the block exists and is self-contained") and its Cross-Framework rule presents that as a *fix* to inherit; CRP §P.2 then makes the falsifiability test part of its τ. Three documents under the same BP, two opposite τ doctrines. | BP 50, 99 vs RT 21–26, 47; CRP 16–17 |
| D33 | **Red-Team Protocol contradicts itself on round-2 outcomes.** Build State: "12 from round 2 — **9 applied, 3 closed by declared rule**"; §11: "All 12 round-2 findings **applied**. No findings deferred"; §12: "all applied". | RT 11, 393, 415 |
| D34 | **Rounds 2–3 were red-teamed inside the build lineage.** BP's own Build State says "Round 2 requires fresh-context red team (§V1)" and §V1 says the building session never certifies. RT §P.4: "v3.1 was red-teamed in round 2 **of the same build cycle**". Both RT and CRP then claim round 3 of 3. Their `UNAUDITED` status is honest, but the cap was reached without the fresh-context pass BP's state block required. | BP 62, 484 vs RT 38; CRP 402 |
| D35 | **"Standalone: YES" overstated.** BP, RT and CRP all declare "Standalone: YES — … available/standing frameworks", yet RT §0/§P.4 and CRP §P.4 inherit the **reflexivity rule from RESEARCH v3.1 §0**, which is not supplied; SG, SB and RESEARCH are needed to read RT §4.7 and CRP §5.4. | BP 620; RT 34, 401; CRP 27, 401 |
| D36 | **SG version drift.** BP, RT and CRP cite **SG v0.3.1**; Scoring Bedrock v0.6 cites its grounding as "STRUCTURAL GRAMMAR (**revised_v2**, post-purpose-metric)". Two version labels for one unsupplied framework (see D17). | BP 181, 632; CRP 6 vs SB 5 |
| D37 | **BP undefined terms and counts.** `CTG-as-Law-6` (CORE set) and `PEAP` are used but not defined in v1.0; BPRT-05 speaks of "40+ modules" but §M's table has 39 rows. | BP 233, 384, 29, 533–571 |
| D38 | **Third and fourth tag vocabularies.** BP's **EMT** defines `[D][R][S][?][M]` again (`[D]` = "directly readable from a source in context; model memory never `[D]`") and defines **EVC v2.0** as a section, whereas CAL cites **EVC v1.0** as a separate framework ("epistemic verification of claims"). With TEF's ten tags (D31) the library has no single tag set. | BP 317–335; CAL-v0.3 10, 1410; TEF 65–78 |
| D39 | **Certainty-number rules disagree.** Bedrock Prompting: "No scores, percentages, or certainty tags anywhere below". BP allows HIGH/MODERATE/LOW **confidence bands** (EHG) and a session-integrity band; RT/CRP forbid a "whole-output certainty score… or summary tag". CRP §13 then prints "**confidence 50**" in its own status table. | BPP 19; BP 360–361, 476; RT 29; CRP 453–454 |
| D40 | **Severity vocabularies and direction collide.** ADP uses **S3 (Structural) / S4 (Catastrophic)**, S4 highest, S1/S2 undefined; ASRF/PKPF use S1–S4 where **S1/S2 are the severe tiers** (PKPF §4.10: "S1 and S2 … mandate the full AEM evaluation"; S2 Critical, S3 Marginal); RT, CRP and BP use HIGH/MEDIUM/LOW. A finding "S3" means different things in different frameworks. | ADP 48 vs PKPF 488, 1360; RT 79–82 |
| D41 | **ADP binds to a stale CRP.** ADP v0.9 says "Bound by … Current Rider Protocol **v2.0**"; the supplied CRP is **v3.1**. | ADP 5 vs CRP 1–4 |
| D42 | **Four review frameworks, no shared finding schema.** Red-Team Protocol (`Check Disposition` + `EVIDENCE_ROW`), ADP (Output format), PKPF (Harvest Block) and TEF (evidential map) each define a different result shape for overlapping jobs (RT check 1 traceability ≈ TEF source-tagging ≈ ADP check 1 coverage). The package's own finding/register schema (PDE) matches none. | RT 303–306, 349–357; ADP 162–191; PKPF 1482; TEF 385–400 |

---

## 7. Batch 6 additions — RESEARCH and WHY PROTOCOL

> **Duplicate noted.** The batch also contained `SCORING_BEDROCK_v0.6.md`. It is **byte-identical** to the already-filed [`../scoring/SCORING-BEDROCK-v0.6.md`](../scoring/SCORING-BEDROCK-v0.6.md) (786 lines), so nothing new was stored.

| File | Framework | Version | Status (own header) | Lines |
|---|---|---|---|---|
| [`RESEARCH-v3.1.md`](RESEARCH-v3.1.md) | RESEARCH — THE EMPIRICAL GROUNDING ENGINE | v3.1 (supersedes v2.0) | ACTIVE · STANDALONE · UNAUDITED | 614 |
| [`WHY-PROTOCOL-v0.4.md`](WHY-PROTOCOL-v0.4.md) | WHY PROTOCOL — The Recursive Descent Interrogative | v0.4 (supersedes v0.3) | ACTIVE · STANDALONE-WITH-DECLARED-DEPENDENCY · UNAUDITED | 660 |

> **Reading depth.** Both read **in full**.

### 7a. RESEARCH v3.1 — `RESEARCH-v3.1.md`

**Identity.** Architect Sheldon K. Salmon; built by Claude under BP v1.0; `RESEARCH_ARTIFACT_SCHEMA_v3.1`; **this is the "RESEARCH v3.1" that the Red-Team Protocol, Current Rider and LUDIC cite for the reflexivity rule** (so the earlier "not supplied" entry for it is now closed).

**What it is.** A three-phase engine that turns an unverified concept into a **citable research artifact with a countable confidence number**: **Phase 1 prior-art scan** (functional / structural / domain axes, ≥2-of-3 match, a *LOW DENSITY GATE* when nothing is found) → **Phase 2 adversarial falsification** (primary + secondary risk, domain-specific fatal conditions, `[FALSIFIED]` flag) → **Phase 3 epistemic gap map** (3–15 atomic claims tagged `[D] [R] [S] [?] [?R] [SPEC]`, counted as known / inferred / unknown). **Confidence = ceiling − 20×SPEC − 10×? − 5×?R, floored at 0**, with ceiling 60/70/90/100 depending on INTERNAL vs EXTERNAL (retrieval tools present) and LOW DENSITY, and the **arithmetic line printed with every score**. Evidence goes to a **Citation Evidence Stream** (URL, ≤50-word verbatim snippet, optional SHA-256); `[D]` is impossible without a CES entry; an **epistemic decay audit** degrades `[D]→[?]` when a source changes; no downstream consumer may raise a claim above its ceiling.

| Part | Line |
|---|---|
| §P purpose · τ · invariant · §0 reflexivity rule | 10 · 29 |
| §1 subject · §2 scale (objective, 0–ceiling) · §3 purpose of the score | 42 · 60 · 93 |
| §4 three-phase engine (4.1 prior art, 4.2 falsification, 4.3 gap map) | 120 |
| §5 tag registry and penalties · §6 **confidence formula**, boundary conditions, verification level, applicable classes | 200 · 223 |
| §7 the artifact (full YAML projection of SB §5.1) · §7.1 BYPASS schema | 263 · 374 |
| §8 ledger, CES, storage tiers, decay protocol, handoff, constraint block, GTL/MEASURE feeds | 391 |
| §9 INTERNAL / EXTERNAL modes, query adapter, ingestion · §10 triggers | 452 · 505 |
| §11 migration (v2.0 → v3.1) · §12 falsifiability declarations · §13 integrity · §14 Annex A companion binding · §15 citations | 521 · 548 · 558 · 580 · 608 |

**Relevance to this package — high.** It is the first framework in the library whose score is **fully computable from countable items** (no judge, no hidden weights), exactly the property `fsve_score.py` lacks (D14, D43-note). Directly reusable ideas: **mode = tools present or not** (the LLM plugin knows whether it can run code/search), **ceilings that cap what a run without evidence may claim**, **arithmetic displayed with every number**, **evidence stream with hashes**, **expiry/decay of a verified claim** (compare `pypi_checker` freshness), and **ceiling propagation** (a downstream consumer cannot upgrade a claim). A candidate replacement design for the `ScoreTensor` placeholder — decision for the owner (Q28).

**Standalone status.** ✔ S3 (companions only via Annex A), ✔ S4, ✔ S7 (strongest schema in the library), ~ S1 (declares SG/SB/BP "not dependencies" but §7 is "a complete projection of SB §5.1"), ✗ S2 (SB §5.1 and SG primitives are needed to read §2–§7), ✗ S8 (D43–D46).

### 7b. WHY PROTOCOL v0.4 — `WHY-PROTOCOL-v0.4.md`

**Identity.** Architect Sheldon K. Salmon; "Meta-interrogative instrument"; v0.4 folds in **three self-authored passes** (an ADP v0.9 adversarial pass, a reflective critique, and the instrument run on itself); `UNAUDITED`; header says `STANDALONE-WITH-DECLARED-DEPENDENCY` on **CORE v3.3** (EMT tags).

**What it is.** A method for the "Why?" question. Every other interrogative maps the surface; "Why" is a **recursive descent operator** that must stop at a **floor**, not at fatigue. Five floors — **Axiomatic** (law of physics/logic), **Historical** (named precedent), **Mandate** (specific external rule), **Cognitive** (bias / sincere belief-drift, added in v0.4 because the Challenger paradigm case did not fit Incentive), **Incentive** (named self-interest) — plus **NO_FLOOR** (3+ levels, answers getting vaguer; a hard gate). Core device: **the Split** — ask *Efficient Cause* (what pushed it into being) and *Final Cause* (what it was for) separately and check whether they agree (`AGREES / DISAGREES / INDETERMINATE / CROSS-TYPE`), **per party** when interests diverge (Multi-Party Split). A **minimum-depth guard** forbids declaring a floor on the first candidate answer. FULL and LITE record formats; four Adversarial Whys (Teleological, Mechanistic, Epistemic, and a proposal-grade Convergence).

| Part | Line |
|---|---|
| Red-team / self-critique / gap-hunt records (WT-01…21, two full Descent Records as evidence) | 13 · 19 · 25 |
| §0 purpose · §1 definitions · §2 interrogative topology | 99 · 115 · 145 |
| §3 **The Split** (+ Multi-Party Split, CROSS-TYPE, INDETERMINATE) | 169 |
| §4 Adversarial Whys (4.1–4.4) | 212 |
| §5 **Descent Protocol** (5 steps, FULL / LITE records) | 270 |
| §6 **Stopping rule — the five floors and NO_FLOOR** | 324 |
| §7 infinite regress · §8 integration · §9 self-application | 409 · 423 · 442 |
| §10 NBP entries (WHY-NBP-01…10) · §11 limitations · §12 history · §13 migration | 462 · 493 · 515 · 526 |
| §14 **paste-ready directive block** · §15 audit charge · ground-truth ledger · integrity record | 548 · 589 · 619 · 629 |

**Relevance to this package — high for the risk/failure-code goal.** The five floors plus NO_FLOOR are a ready-made **root-cause taxonomy for a failure code** ("this failure bottoms out at an Axiomatic / Historical / Mandate / Cognitive / Incentive cause, or has no floor"). The **Split** (does the *mechanism* match the *purpose*) is a test-oracle idea for code: does what the function does agree with what its docstring/spec says it is for — and CROSS-TYPE / INDETERMINATE are honest "can't compare" outcomes. `NO_FLOOR` as a hard gate that must propagate to the caller under automated invocation matches the package's `HUMAN_REVIEW`/bypass handling.

**Standalone status.** ✗ S1 (CORE v3.3 declared; integrates AA v0.1, ITF v0.1, PDE v0.6, EPE v0.4, OCTOPUS v1.3, PROPORTION v1.2.2, none supplied), ✔ S2 for the descent method itself (all floors, records and tests are defined in-document), ✔ S4, ✔ S7 (Descent Record formats), ✗ S8 (D49–D51; the header/integrity labels disagree).

## 8. Discrepancies and gaps found while reading batch 6

| # | Finding | Where |
|---|---|---|
| D43 | **"SB-fixed" is claimed for values SB never registers.** SB §0.5 defines *SB-fixed* as "declared by SB" and registered in its §15 Default Registry; §15 lists ten defaults (valid-until 1 year, class-4 threshold, …) and **none** of: ≥2-of-3 axes, 3–15 claims, 20/10/5 penalties, 15-claim bound, the 40/35/25/15-word Harvest ceilings. RESEARCH and LUDIC label them "SB-fixed" with their own rationale — under SB's own rule they are *declared-design-choice* values. (RESEARCH also quietly overrides SB's 1-year valid-until default with 7 days.) | RESEARCH 136, 181–187, 230, 334–347; LUDIC 431–437 vs SB 59–72, 769–783 |
| D44 | **RESEARCH's "complete projection of SB §5.1" is not.** SB's `Verification-level` is `practitioner / specialist / specialist-plus-attestation / specialist-plus-authority` per consequence class; RESEARCH uses `self-verified / independent-verified`. SB check fields allow `pass / fail / contested / self-assessed`; RESEARCH's allow only `pass / fail`. | RESEARCH 264, 358; §6.4 vs SB 395–403, 483–498 |
| D45 | **Cited module versions don't match the module's own spec.** RESEARCH calls **CIG v2.0**; BP defines **CIG v1.0**. WHY PROTOCOL cites **EMT v2.0**; BP defines **EMT v2.1**. | RESEARCH 503, 540 vs BP 265; WHY 8, 599 vs BP 317 |
| D46 | **RESEARCH still feeds a shelved framework.** §8.5: "divide by 100 for FSVE ratio" — SB §0.4 shelves FSVE (see D15). | RESEARCH 433 vs SB 55 |
| D47 | **LUDIC's migration table disagrees with its own body.** It says §18 STATUS is "MERGED into §17" but §18 is present; it says v4.0's red-team records were "MOVED to Appendix A" but Appendix A holds only a one-line summary and points to "the v4.0 document" (not supplied) — while §17 claims "Silent omissions: ZERO". | LUDIC 543–544, 598, 646–653, 596 |
| D48 | **Six tag vocabularies and a module-name collision.** Library now has: flat `[D][R][S][?][M]` (CAL/PRAXIS "ECF"), TEF's ten, BP's EMT, RESEARCH's registry (adds `[?R]`, `[SPEC]`, with penalties), LUDIC's IMA (`Anchor/Leap/Warp/Dream`), and SG tags + rungs (cited by SB). LUDIC also names its session-state module **EMT-SESSION v2.0** while BP's **EMT** is the tagging module. (Extends D31, D38.) | RESEARCH 200–216; LUDIC 216, 334; BP 317 |
| D49 | **WHY PROTOCOL's standalone label and dependency name conflict.** Header: `STANDALONE-WITH-DECLARED-DEPENDENCY`; integrity record: `Standalone: NO`. It depends on **CORE v3.3**, whereas BP says it supersedes **PROTOCOL v3.3 (October 2026)** — the WHY versions are dated September 2026, i.e. before the document they depend on. Either CORE ≠ PROTOCOL or the dates are wrong. | WHY 5, 8, 638 vs BP 4 |
| D50 | **WHY PROTOCOL's version history is not monotonic.** v0.1 is dated 2026-09-**12**, v0.2–v0.4 all 2026-09-**11**. | WHY 519–522 |
| D51 | **NO_FLOOR threshold stated three ways.** "three or more levels down" (§6.6 definition), "descent exceeded 3 levels" (record template stopping reason), "No NO_FLOOR before depth 3" (paste block). 3 vs >3. | WHY 384, 397, 583 |
| D52 | **PDE version drift.** RMF v0.6 depends on **PDE v0.5**; WHY PROTOCOL (and ASRF per PKPF) cite **PDE v0.6**; the package's `pde_types.py` was written from descriptions of an unsupplied PDE. | RMF 11; WHY 8, 429; PKPF 1309 |

**D32 root cause.** The author-reachable τ doctrine that contradicts BP originates in **RESEARCH v3.1** (§P.2 "reachable within a single cycle"; §0 "reachable by the protocol's author"; §13 "τ — reachable by protocol author"), which the Red-Team Protocol, CRP and LUDIC then inherit as a "fix" (RT §0, CRP §0.3, LUDIC §P.2). BP §B.1 asks the opposite.

---

## 9. Batch 8 additions — LEGAL, UAIRF, Keystone Descent

| File | Framework | Version | Date | Status (own header) | Size |
|---|---|---|---|---|---|
| [`LEGAL-v3.1.md`](LEGAL-v3.1.md) | LEGAL — Legal Epistemic Adversarial Review | v3.1 (supersedes v3.0) | — | M-NASCENT · PROVISIONAL | 948 lines |
| [`UAIRF-v1.1.md`](UAIRF-v1.1.md) | UNIVERSAL ADVERSARIAL INVARIANT REVIEW FRAMEWORK | v1.1 (supersedes v0.1–v1.0) | 2026 | "working baseline ready for external use, not independently validated" | 2,821 lines |
| [`KEYSTONE-DESCENT-v1.6.pdf`](KEYSTONE-DESCENT-v1.6.pdf) | KEYSTONE DESCENT (public edition) | v1.6 | 2026-12-05 | "Working draft. Unvalidated", CC BY 4.0, Zenodo DOI | 12 pages (PDF) |

> **Reading depth.** **LEGAL** and **Keystone Descent** were read **in full** (Keystone as a 12-page PDF rendered to images, so no line numbers — page numbers are used). **UAIRF** was read **partially**: the header, development basis and §0 (lines 1–140), and §24–§26, the revision log and the compact activation prompt (lines 2,487–2,821). Its §1–§23 (about 2,350 lines: the property types, review contract, evidence rules, the §7 record, the §12 registers, §16 result statuses, §23 calibration tests) were read **by heading only**; the file says what they contain and I did not audit them.

### 9a. LEGAL v3.1 — `LEGAL-v3.1.md`

**Identity.** Architect Sheldon K. Salmon; supersedes v3.0; "Workshop 7 (Gauntlet), Sequential Slot 2" (after SAR, before ANTI-FORGE). This is the **LEGAL v3.1 whose 15-method register OCTOPUS v1.3 §9.2 ran against itself**.

**What it is.** A document red-team that treats the document as **a witness under oath**. **Fifteen attack methods**, each a legal doctrine with a target, a test, an output and a severity map: Cross-Examination (CX), Daubert (DAU), Impeachment by prior inconsistent statement (IMP), Hearsay (HR), Burden of Proof (BOP), Materiality (MAT), Bias (BIAS), Integration/operative-text supremacy (PAR), Rule of Completeness (ROC), Spoliation/adverse inference (SPOL), Causal inference (RIA), Void for vagueness (VAG), Chain of custody (COC), Constructive notice (CN), Unclean hands (UH). Mechanics: **Phase 0 Claim Registration** (every material claim gets a Claim ID; findings are filed against Claim IDs and **consolidated to the maximum severity, never summed** — Principle 6), a **Claim Lifecycle** (a claim ruled WITHDRAWN/EXCLUDED/INADMISSIBLE/NOT MET/ADVERSE/UNSUPPORTED/UNTRACEABLE/CONSTRUCTIVELY NOTICED/UNCLEAN HANDS is DEAD and is not re-attacked), a 15-step sequence in 4 phases, a **Verdict Format (LVF)** and **Verdict Decision Rule** (ADMISSIBLE / CONDITIONALLY ADMISSIBLE / INADMISSIBLE with stipulated thresholds), and a **reflexive-application** principle (LEGAL may not assert a Self-EV score it has not itself passed Daubert on). Self-application result: **CONDITIONALLY ADMISSIBLE**, Self-EV UNTESTED.

| Part | Line |
|---|---|
| §0 what it is · §1 principles 1–8 · §1.1 two-axis tags `[Type:Status]` | 17 · 39 · 69 |
| **§2 the fifteen methods** | 98 |
| **§3 attack sequence, Claim Registration, Claim Lifecycle** | 608 |
| **§4 verdict format and decision rule** · §5 why only three methods reach S4 | 670 · 737 |
| §6 Workshop 7 integration · §7 relationship to other frameworks · §8 self-assessment and Bias Register · §9 validation plan · §10 handoff | 747 · 763 · 779 · 833 · 848 |
| §11–§13 changelogs v1.0→v3.1 | 897 · 918 · 933 |

**Relevance.** The **Claim-ID consolidation** (one claim, many methods, report the *maximum* severity) is the same de-duplication the package's `forge_audit.merge_gate_registers` performs on CAL/FA findings — LEGAL names the principle and its reason (stacking inflates severity). The **DEAD-claim rule** (don't re-attack what is already refuted) and the **Verdict Decision Rule** shape (`n` S3 findings or any S4 → INADMISSIBLE) mirror the package's block-on-critical policy. **Chain of custody** (can a reported number be traced back to source data?) is exactly the question the placeholder `fsve_score` fails.

**Standalone status:** ✗ S1 (inherits "all FSVE Foundational Principles" — FSVE is shelved; pipeline position depends on FORGE, SAR, ANTI-FORGE, PROTOCOL v3.3), ~ S2 (methods fully defined inside), ✗ S3, ✔ S4, ✔ S7 (LVF template), ✗ S8 (D74–D77).

### 9b. UAIRF v1.1 — `UAIRF-v1.1.md`

**Identity.** Author Sheldon K. Salmon, "prepared with AI assistance"; supersedes v0.1–v1.0 (retired; "do not combine their operational instructions"). **"SG is not required to run this framework" (§24.2)** — it is standalone by declaration; it was developed *with reference to* the SG. Applied (versions v0.3–v0.9) to **WHY PROTOCOL v0.4 and Bedrock Red-Team Protocol v3.1** (both in this library), MASS Regulatory Bridge, an introductory topology text, NICE NG28, the UCC PEB report, a comparative-contracts text and two Supreme Court stay orders — all by the same AI collaborator, so it states that this is development evidence, not independent validation (§25.3).

**What it is.** A **reusable architecture for adversarially reviewing a document or system against what *must hold***: establish what is required, where/when, and why — *then* try to show where it does not hold. It keeps seven questions apart (what is required / claimed / implemented / observed / follows / unknown), classifies each discovered property (invariant, transition, consistency, progress, goal, **framing principle, quantitative-model claim, procedural safeguard, proof-supported claim, posed exercise, interpretation-layer property**), records each in an **Operational Property Record (§7)**, evaluates with declared **test oracles (§8)**, tracks **evidence, provenance and claim status (§9)**, challenges by **adversarial methods (§11)**, keeps ~20 **registers** (§12: defect effect, claim origin, gap status, term-conflict, research agenda, cross-reference-as-recommendation, repeated structure, internal authority hierarchy …), reports **result statuses (§16)**, aggregates (§17), separates **findings from root causes (§18)**, and ends with a **stopping rule (§26.1)**, a **revision log** and a **compact AI activation prompt**. It states it is *not* validated, *not* independently audited and *not* complete — "the addition rate has not visibly turned downward".

| Part | Line |
|---|---|
| Header · development basis · evidence carried forward | 1 · 14 · 28 |
| §0 purpose, what "universal"/"adversarial" do **not** mean, what is *not* an invariant | 47 |
| §1 meaning of invariant and related properties · §2 review contract · §3 permissions/untrusted material · §4 readability/access | 135 · 393 · 514 · 551 |
| §5 discovery · §6 candidate qualification · **§7 operational property record** · §8 evaluation rules/oracles · §9 evidence and claim status · §10 baseline/transformation · **§11 adversarial methods** | 605 · 719 · 776 · 1046 · 1142 · 1286 · 1330 |
| §12 schema and classification registers · §13 reporting/calculation integrity · §14 vacuity · §15 test/counterexample record · **§16 result status** · §17 aggregation · §18 findings vs root causes · §19 requirement quality · §20 repair/retest/retraction · §21 reviewer commitments · §22 report format · §23 calibration tests | 1386 · 1785 · 1837 · 1861 · 1950 · 2098 · 2190 · 2204 · 2244 · 2295 · 2336 · 2405 |
| §24 relationship to SG, self-application record · §25 evidence and limits · **§26 stopping, revision log, lineage** · compact prompt · governing summary | 2487 · 2534 · 2600 · 2811 · 2815 |

**Relevance — very high for the package.** It is the closest thing in the library to a **specification of what a test should do**: "what must hold, where and when, and why — then try to show where it does not". The **Operational Property Record**, the **result statuses** (rescoped / supported violation / undetermined), the rule that a successful test is "evidence about the cases tested", and **§26.6** ("'no silent drops' is not supported unless a lineage method is declared — hashes, diff, itemised list") are directly applicable to the package's own manifest and to this repository's migration-table audits. The **compact AI activation prompt** (line 2,811) is a ready, though very long, LLM-plugin review prompt.

**Standalone status:** ✔ S1 (SG optional), ✔ S2, ✔ S3, ✔ S4 (revision log, deferred list — its arithmetic checks out: 20 resolved = 5 folded + 7 absorbed + 8 declined), ✔ S7 (record templates §7, §22), ~ S8 (D73).

### 9c. KEYSTONE DESCENT v1.6 — `KEYSTONE-DESCENT-v1.6.pdf`

**Identity.** Public edition, v1.6, 2026-12-05, Sheldon K. Salmon, **CC BY 4.0**, Zenodo DOI (earlier v0.8: 10.5281/zenodo.24783413). "This file is the method only. It is derived from a separate master file that holds the author's working notes" (not supplied). Status box: *Working draft. Unvalidated: its test runs were done by AI models … not reviewed by a person independent of the author. Treat its output as questions to check, not findings.*

**What it is.** "Somewhere in [an answer] is one stone that, if pulled, brings the whole thing down." Take any claim **A0**, find the **keystone K** (the assumption it cannot survive losing that is *least supported by the material*, via a **removal test**), then restate K as a claim and repeat, until a **terminal state**: **T0** no keystone · **T1** checkable (a named check settles it) · **T2** unknown (declared or undeclared) · **T3** accepted ground · **T4** circular · **T5** depth cap (default 5). T3/T4/T5 are the three ends of the **Agrippan trilemma**. 11-step procedure (state A0 as one claim, list candidates, removal test, select K with a tie rule, **sense check** for term ambiguity, terminal check, descend, depth cap, **synthesis check** forward from the floor, **invariant check**, record); a **record template**; verdict vocabulary (*stands / stands conditionally on [K] and [n] parked passes / does not stand / not independently supported / untested*); **seven invariants I1–I7** (same question every level, strictly downward, negatable, one terminal state, weakest-link ceiling, blast radius grows downward, **nothing dropped** — counts must reconcile); two properties not yet established (scale, reproducibility); and a long, honest **known-failure-modes** list. Worked example is hypothetical and its count arithmetic reconciles (3 keystones + 2 parked + 1 discarded = 6 surfaced).

| Part | Page |
|---|---|
| Cover · document information, status · contents | 1 · 2 |
| §1 the picture · §2 purpose · §3 definitions | 3 |
| §4 the core questions · §5 procedure (steps 1–11, fan-out mode) | 4–6 |
| §6 terminal states T0–T5 · §7 record template | 6–7 |
| §8 invariants I1–I7 | 8–9 |
| §9 known failure modes (manufactured keystone, restatement drift, selection bias, runner-dependent boundaries, run on itself only by AI runners …) | 9–11 |
| §10 illustrative example · §11 related methods | 11–12 |

**Relevance.** A compact, auditable **root-cause/assumption-tracing protocol** with a built-in **"nothing dropped" invariant (I7)** and explicit *terminal states* — the same job as WHY PROTOCOL's floors (D71) and the same Agrippa terminal modes as SG's Justification Chain. Its **record template is machine-friendly** (fixed field names) and its verdict vocabulary ("stands conditionally on …", "untested") is the model for how the package should phrase a result that rests on open assumptions.

**Standalone status:** ✔ S1, ✔ S2, ✔ S3, ~ S4 (version and date stated; no changelog in the public edition), ✔ S7 (record template), ✔ S8 (no internal inconsistency found; failure modes are disclosed rather than hidden). Licence note: the only supplied spec that declares a licence (CC BY 4.0).

## 10. Discrepancies and gaps found while reading batch 8

| # | Finding | Where |
|---|---|---|
| D71 | **Two descent protocols, two stopping vocabularies, no mapping.** WHY PROTOCOL: five floors (Axiomatic, Historical, Mandate, Cognitive, Incentive) + `NO_FLOOR` at 3+ levels, typical depth ≤ 7, pick by floor type, one-more-why guard. Keystone Descent: terminal states T0–T5 (checkable, unknown, accepted ground, circular, cap), depth cap 5, pick the *least-supported* assumption by the removal test, sense-check, synthesis-check. Both are "recursive descent to a stopping point"; KD's T3/T4/T5 map to the Agrippa modes the SG formalises, WHY's floors do not. | WHY 324–407 vs Keystone pp. 4–7 |
| D72 | **Lifecycle doctrines now number four.** BP: 3-round cap, new question for more. SG: "declared finite project", freeze, errata only. UAIRF: v0.1→v1.1 with its own stopping rule and author-directed overrides, "addition rate has not visibly turned downward". LEGAL/PDE/MPTE/PKPF: open-ended versions with "UNAUDITED" notices. A repository policy for when a framework is "done" is needed (Q26). | BP 123; SG 3425; UAIRF 2570, 2612 |
| D73 | **UAIRF's own SG dependency is to a different SG than its siblings'.** UAIRF cites **SG v1.0** and says SG is optional; BP, RT, CRP, LUDIC, RESEARCH cite SG v0.3.1 and treat it as a standing framework. (Sharpens D36/D68.) | UAIRF 2491–2505 vs BP 181 |
| D74 | **LEGAL's self-application verdict contradicts its own decision rule and severity cap.** §8/§13: the run "returned CONDITIONALLY ADMISSIBLE — **one S4 finding** (the Verdict Decision Rule fails Daubert reflexively) and four S2 findings". But the Verdict Decision Rule makes CONDITIONALLY ADMISSIBLE require **no S4**, and §5 says Daubert (Method 2) **caps at S3** — only BOP, MAT and PAR can reach S4. | LEGAL 829, 938 vs 730–731, 164, 739 |
| D75 | **LEGAL miscounts its own non-DEAD methods.** §3 names five (VAG, MAT, IMP, BIAS, ROC); §8 says "Five methods (IMP, MAT, BIAS, PAR-adjacent ROC)" — four names, one mislabelled; the handoff says Method 12 is the **sole** exception to "do not re-attack a DEAD claim" (but VAG never kills a claim, so it is not an exception to that rule at all). | LEGAL 622–628, 808, 884–885 |
| D76 | **LEGAL depends on shelved and unsupplied frameworks.** "Inherits all FSVE Foundational Principles" and a **Self-EV** score (FSVE term; FSVE shelved by SB §0.4); pipeline slot after FORGE certification, SAR, before ANTI-FORGE; "PROTOCOL v3.3". Its header says M-NASCENT, its handoff says "SEALED. READY FOR VALIDATION" (OCTOPUS retired "SEALED" as a per-seam term for exactly this ambiguity). | LEGAL 31, 41, 749–759, 892 vs OCTOPUS 136 |
| D77 | **The severity scale divides the library 3 : 2 on direction.** LEGAL (S2 operational weakness, S3 structural, S4 = undermines the Unified Thesis), OCTOPUS and ADP: **S4 worst**. ASRF and PLIMSOLL: **S1 worst**. PDE/MPTE: words. (Extends D40, D56 — now five frameworks.) | LEGAL 127–133, 261–265, 296–300; OCTOPUS 54–60; PLIMSOLL 77–84 |
| D78 | **Nine document-review frameworks, one job.** TEF, PKPF, Bedrock Red-Team, ADP, WHY, OCTOPUS, **LEGAL, UAIRF, Keystone** (plus PLIMSOLL as the gate) overlap heavily (e.g. LEGAL Hearsay/Chain-of-Custody ≈ RT traceability ≈ TEF source tags; LEGAL Claim IDs ≈ UAIRF property records ≈ PKPF Harvest findings) and each defines its own result shape (extends D42). |  — |
| D96 | **UAIRF §7.8 says a proof-check is 'one of three statuses' (valid as written, valid as re-derived, declared incomplete), but §16.9 declares more and §7.8's own earlier text allows 'defective'.** Followed literally, a reviewer cannot record a defective proof. (Found by an outside review of the pasted spec; verified against the filed file.) | UAIRF 757, 967 | open: one-sentence repair in §7.8 |
| D97 | **UAIRF severity is undefined at its enforcement boundary.** §8.8 requires `FINDING SEVERITY: HIGH / MEDIUM / LOW / HARD-GATE` and §21 item 22 makes hard-gate trigger mandatory escalation, but nothing defines what makes a finding hard-gate or HIGH vs MEDIUM vs LOW; §12.10 `SEVERITY ALIGNMENT` points to §2, and §2 (lines 393-470) contains no severity scheme. Same family as D40/D56/D77. | UAIRF 1131, 1501, 2320 vs 393-470 | open: define once, kernel-wide (see TASKS.md) |

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks--review)

</div>
