<!--
---
title: "frameworks/prompts — prompt and directive frameworks"
doc_type: readme
scope: domain
domain: prompts
status: living
updated: 2026-12-13
tags: [prompts, llm, directives, bedrock-prompting, current-rider, ludic, dual-helix]
related: [../README.md, ../FRAMEWORK-TASKS.md]
---
-->
<div align="center">

<img src="../../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS / PROMPTS

### Prompt and prose-transformation frameworks

<br/>

[![DOMAIN PROMPTS](https://img.shields.io/badge/DOMAIN-PROMPTS-6b3fa0?style=flat-square&labelColor=0d1117)](../README.md) ![SPECS 4_VERBATIM](https://img.shields.io/badge/SPECS-4__VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) [![DISCREPANCIES see review D32–D52](https://img.shields.io/badge/DISCREPANCIES-see_review_D32–D52-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) [![STATUS LIVING_GUIDE](https://img.shields.io/badge/STATUS-LIVING__GUIDE-0f3460?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) ![EPISTEMIC_STANDARD TAGS_ACTIVE](https://img.shields.io/badge/EPISTEMIC__STANDARD-TAGS__ACTIVE-2d6a4f?style=flat-square&labelColor=0d1117)

---

[Repository](../../README.md) · [Threat model](../../THREAT-MODEL.md) · [Open tasks](../../TASKS.md) · [Spec tasks](../FRAMEWORK-TASKS.md) · [Library index](../README.md)

</div>

---

## Table of Contents

- [WHAT THIS FOLDER IS](#what-this-folder-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [DUAL-HELIX v2.0](#dual-helix-v20)
- [BEDROCK PROMPTING PROTOCOL v1.0 — `BEDROCK-PROMPTING-PROTOCOL-v1.0.md`](#bedrock-prompting-protocol-v10--bedrock-prompting-protocol-v10md)
- [CURRENT RIDER PROTOCOL v3.1 — `CURRENT-RIDER-PROTOCOL-v3.1.md`](#current-rider-protocol-v31--current-rider-protocol-v31md)
- [LUDIC v5.1 — `LUDIC-v5.1.md`](#ludic-v51--ludic-v51md)

---

## WHAT THIS FOLDER IS

Prompt and directive frameworks: DUAL-HELIX, the Bedrock Prompting Protocol (candidate LLM-plugin system prompt), Current Rider (identity-framed delivery, A/B test not yet run) and LUDIC (divergent-idea pipeline).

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
| `BEDROCK-PROMPTING-PROTOCOL-v1.0.md` | [![SPEC BEDROCK-PROMPTING-PROTOCOL-v1.0](https://img.shields.io/badge/SPEC-BEDROCK--PROMPTING--PROTOCOL--v1.0-16213e?style=flat-square&labelColor=0d1117)](BEDROCK-PROMPTING-PROTOCOL-v1.0.md) |
| `CURRENT-RIDER-PROTOCOL-v3.1.md` | [![SPEC CURRENT-RIDER-PROTOCOL-v3.1](https://img.shields.io/badge/SPEC-CURRENT--RIDER--PROTOCOL--v3.1-16213e?style=flat-square&labelColor=0d1117)](CURRENT-RIDER-PROTOCOL-v3.1.md) |
| `DUAL-HELIX-v2.0.md` | [![SPEC DUAL-HELIX-v2.0](https://img.shields.io/badge/SPEC-DUAL--HELIX--v2.0-16213e?style=flat-square&labelColor=0d1117)](DUAL-HELIX-v2.0.md) |
| `LUDIC-v5.1.md` | [![SPEC LUDIC-v5.1](https://img.shields.io/badge/SPEC-LUDIC--v5.1-16213e?style=flat-square&labelColor=0d1117)](LUDIC-v5.1.md) |

---

| File | Framework | Version | Lines |
|---|---|---|---|
| [`DUAL-HELIX-v2.0.md`](DUAL-HELIX-v2.0.md) | DUAL-HELIX ("upgraded prompt wrapper — VELA · TOPOS · VELA-C") | v2.0 (March 2026) | 92 |
| [`BEDROCK-PROMPTING-PROTOCOL-v1.0.md`](BEDROCK-PROMPTING-PROTOCOL-v1.0.md) | BEDROCK PROMPTING PROTOCOL — verified-only guide to prompting Claude against its own failure modes | v1.0 (2026-08-28) | 131 |
| [`CURRENT-RIDER-PROTOCOL-v3.1.md`](CURRENT-RIDER-PROTOCOL-v3.1.md) | CURRENT RIDER PROTOCOL — identity-first delivery layer for the Bedrock directives | v3.1 (stopped, round 3 of 3) | 462 |
| [`LUDIC-v5.1.md`](LUDIC-v5.1.md) | LUDIC — COGNITIVE PLAYGROUND (divergent-idea pipeline) | v5.1 (stopped, round 3 of 3) | 654 |

## DUAL-HELIX v2.0

**Identity.** Architect Sheldon K. Salmon (AI Reliability Architect) · co-architect Claude (Anthropic) · supersedes Dual-Helix v1.2 · March 2026. *This is not a code framework* — it is a **prompt template** for turning an input into "pellucid, high-density prose" while preserving its core essence.

**What it is.** A fixed prompt in which two "strands" — **VELA** (token-to-user) and **VELA-C** (session-to-repository) — are held in the right relationship by a **base-pair layer, TOPOS** ("persistent shape"), and a **helix prompt** activates the whole structure. The v2.0 change is that TOPOS runs **first and last**: a shape is named before the work and a *deformation check* confirms it survived compression.

| Part | Content | Line |
|---|---|---|
| Architecture diagram | VELA ↕ TOPOS base pairs ↕ VELA-C, prompt on top | 16 |
| **The prompt** | Input → *TOPOS Base Pair Activation* (persistent shape, containment surface, steering geometry) → Task → Preliminary Extraction (sharpest paradox) → Analogize Spatially (≤ 120 words, outsider observer) → Structure Rigorously (3–5 diagnostic tells, each with a falsifying external test) → Condense Stringently → **Deformation Check** → Output format → fixed closing line ("Perfection is so boring — let's evolve [theme] into dragon lairs.") | 30 |
| What changed from v1.2 | v1.2 had two strands and a shared threshold; v2.0 adds the base-pair layer, helix role for the prompt, and the deformation check | 64 |
| Usage note | `[R]` TOPOS step is mandatory and not cosmetic; `[S]` every AION framework processed through it carries a TOPOS shape declaration as its first epistemic act | 78 |

**Relevance to this project.** It is a reusable **LLM prompt component** (the plugin direction): a deterministic, step-ordered prompt with a self-check. It is a candidate for the "prose transformation / summarisation" side of the tool and for how framework documents are condensed — not for code analysis.

**Standalone status (see `../FRAMEWORK-TASKS.md`).** ✗ S2/S5 — **VELA, VELA-C, TOPOS, "the veils", "the bin / shared bin mechanics" are used but never defined** in this document; they presumably have their own specs (not supplied). ✗ S6/S7 — no dependency header, and no machine-readable form of the prompt's steps. Also note the output is required to end with a fixed whimsical sentence, which would have to be optional for general (non-AION) use.

## BEDROCK PROMPTING PROTOCOL v1.0 — `BEDROCK-PROMPTING-PROTOCOL-v1.0.md`

> **Reading depth.** Read **in full** (131 lines).

**Identity.** Written in the **first person from the model's point of view** ("I predict likely next tokens"); v1.0, 2026-08-28; five-version changelog (v0.1 → v1.0, each a red-team pass). Its epistemic status is stated: drawn from published research on LLM behaviour and from observable behaviour in conversation; "no scores, percentages, or certainty tags anywhere".

**What it is.** Six *known failure modes* of an LLM, each with **What / Why / Counter-prompt / Test**, plus a paste-ready 7-line **core directive block**: (1) confident fabrication · (2) frame absorption · (3) no cross-session memory · (4) sycophancy under rapport · (5) can't verify what isn't tool-checkable · (6) tool output isn't automatically ground truth. Four citations (Sharma 2023, Sclar 2023, OpenAI 2025, Lewis 2020); findings 3 and 6 are deliberately uncited. The seven directives (line 113) are the "directive source" that CRP, the Red-Team Protocol and BP all point back to.

| Part | Line |
|---|---|
| Epistemic status | 15 |
| Findings 1–6 | 25 · 40 · 55 · 69 · 84 · 96 |
| Core directive block (paste-ready) | 111 |
| Sources | 123 |

**Relevance to this package — high.** The directive block is directly usable as the **system-prompt content of the LLM plugin and of `llm.py` test-generation calls**: "state a claim and its basis separately", "use tools for anything checkable", "treat 'I don't know' as a complete answer", "when citing a tool result, name what kind of source it is". Its **tests** ("pick any figure, ask where it came from") are runnable as evaluation cases. Nothing in `src/` implements it yet.

**Standalone status.** ✔ S1–S3 (no framework dependency; not an AION framework in form), ✔ S4 (changelog), ✗ S7 (prose, no schema), ~ S8 (D39: "no certainty tags anywhere" vs BP's HIGH/MODERATE/LOW bands).

## CURRENT RIDER PROTOCOL v3.1 — `CURRENT-RIDER-PROTOCOL-v3.1.md`

> **Reading depth.** Read **in full** (462 lines).

**Identity.** "An identity-first delivery layer, bound by the Bedrock Prompting Protocol"; **v3.1, final under the current purpose, stopped at round 3 of BP v1.0's 3-round cap**; `UNAUDITED`. Standing frameworks referenced: BP v1.0, SG v0.3.1, SB v0.6, RESEARCH v3.1.

**What it is.** A test of whether **identity-framing a directive block** ("You are the analyst who finds what kills a document") produces substantively different output from the plain Bedrock directive list — and, where it does, a wrapper that delivers six checkable behaviours (basis-before-claim, source-tier, "I don't know", hold ground, no false continuity, verify-before-assert) *without* a persona narrative. Its own conclusion is that the identity wrapper may be **decorative** and that this is untested (§8, §10).

| Part | Content | Line |
|---|---|---|
| §P Purpose / τ / invariant / reflexivity (declared, **not proven** until the test runs) | | 10 |
| §0 Two sources and the inheritance boundary | directive content from Bedrock Prompting, structural fixes from the Red-Team Protocol | 35 |
| §1 Subject · §2 Scale (behavioral / borderline / narrative, ±1 tier) · §3 Output purpose | | 83 · 94 · 115 |
| §4 Bedrock directive mapping (6 of 7 inherited; plain-language directive not) | | 132 |
| §5 Scope boundary = primary element (Collapse Test: Bound) | licensed vs not licensed (badge-making, persona continuity, simulated memory) | 147 |
| §6 Five principles | identity before instruction, pattern resonance, positive restatement, hybrid braking, continuous reinforcement | 180 |
| §7 **Paste-ready block** (self-tiered Behavioral) | | 222 |
| §8 **Falsifiability test** (run once with the CRP block, once with the plain Bedrock block; diff substance; runner declared) | | 276 |
| §9 Handoff, **EVIDENCE_ROW**, enforcement · §10 Limits · §11 Migration · §12 Integrity · §13 Status | | 311 · 357 · 370 · 395 · 434 |

**Relevance to this package.** §8's A/B protocol (framed prompt vs plain prompt, diff for substance) is exactly the **evaluation harness the LLM plugin needs** for any prompt it ships; `EVIDENCE_ROW` is a ready per-run record shape (compare `compliance_manifest.json`). The block itself is a candidate plugin system prompt — but only after the test is run, per the protocol's own §10.

**Standalone status.** ✗ S1/S2 (BP, SG, SB, RESEARCH are needed to read §0, §5.4, §P.4; RESEARCH is not supplied), ✔ S4, ~ S7 (EVIDENCE_ROW is a field list), ✗ S8 (D39 `confidence 50` in §13, D35 "Standalone: YES").

## LUDIC v5.1 — `LUDIC-v5.1.md`

> **Reading depth.** Read **in full** (654 lines).

**Identity.** "LUDIC v5.1 — COGNITIVE PLAYGROUND"; **round 3 of 3 under BP v1.0, STOPPED**, `UNAUDITED`; Architect Sheldon K. Salmon, built by Claude. Companions detected at init: BP, SG, SB, RESEARCH, CRP — only the annexes for companions actually present activate (solo is a valid configuration).

**What it is.** A divergent-thinking pipeline: it expands a charge into **four concept-vectors** (literal / inverted / alien / fusion — EXP), **prunes** them for scaffoldability and cohesion (PRU: KILL / FRAGILE / GROUNDED / GROUNDED+NOVEL, with a "Graveyard" of killed vectors), **refracts** the survivor through micro / macro / abstract lenses (KAL), applies a **resonance/tether** test so abstractions map to a real system or to consistent axioms (RES), tags it by distance from reality (**IMA: Anchor / Leap / Warp / Dream**), optionally runs a five-lens **viability gauntlet** (REF), and emits a **Harvest Block**. A routing step (ROUT) picks one of four trajectories — **ZERO** (direct reply, no pipeline), **ALPHA** (standard), **OMEGA** (full, with REF), **SIGMA** (triage a bundled charge). Law 6 (never display an unmeasured value) and the six behavioural defaults are never suspended, even in "play" mode.

| Part | Content | Line |
|---|---|---|
| Build State · §P purpose, τ (trajectory-scoped), invariant, reflexivity | | 1 · 16 |
| §0 cross-framework inheritance · §1 subject, primary element (Transform) | | 63 · 75 |
| §2 state/tone/scale (Anchor…Dream, boundary-specific tolerance) · §3 handshake & companion detection | | 99 · 131 |
| §4 suspension window and non-suspendable floor · §5 ROUT trajectories · §6 EMT-Session bands (FLOW/FOCUS/FRICTION) | | 145 · 187 · 216 |
| §7 EXP · §8 PRU (feasibility classes, Unbounded Floor, dominance, Graveyard) · §9 KAL · §10 RES | | 252 · 268 · 310 · 323 |
| §11 IMA tags and tether rule · §12 REF five-lens gauntlet · §13 **Harvest Block**, `LUDIC_EVIDENCE_ROW`, applicable classes | | 334 · 371 · 413 |
| §14 exit and **Translation Gate** (Warp/Dream → Leap/Anchor only via research) · §15-A BP annex · §15-B RESEARCH annex | | 472 · 491 · 500 |
| §16 migration v5.0 → v5.1 · §17 integrity · §18 status · §19 reflexive-tag table · Appendix A | | 515 · 555 · 598 · 616 · 646 |

**Relevance to this package — moderate.** It is the library's **idea-generation** framework. The generate → prune → record-the-graveyard shape maps onto the LLM-plugin's **test generation** (`amplify`): produce several divergent test strategies, kill ones that fail a feasibility test, keep a log of killed candidates and why. Its **Harvest Block** and `LUDIC_EVIDENCE_ROW` are further per-run record shapes (D42). Nothing in `src/` implements it.

**Standalone status** (`../FRAMEWORK-TASKS.md`): ✔ S1 in solo mode (handshake declares `standalone: true`; PRU kernel "self-contained"), ~ S2 (RES, REF and the floor lean on SG/SB/CRP concepts named but not defined), ✔ S3 (annexes optional), ✔ S4, ✔ S7 (Harvest Block and evidence row are explicit YAML), ✗ S8 (D43, D47, D48; "Standalone: YES" overstated, D35).

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks--prompts)

</div>
