<!--
---
title: "frameworks/coding — code-governance frameworks"
doc_type: readme
scope: domain
domain: coding
status: living
updated: 2026-12-13
tags: [coding, code-governance, praxis, cal, functional-architecture, poly-engineer, ftt-checks, tiers]
related: [../README.md, ../FRAMEWORK-TASKS.md]
---
-->
<div align="center">

<img src="../../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS / CODING

### Frameworks for designing, writing and checking code

<br/>

[![DOMAIN CODING](https://img.shields.io/badge/DOMAIN-CODING-6b3fa0?style=flat-square&labelColor=0d1117)](../README.md) ![SPECS 5_VERBATIM](https://img.shields.io/badge/SPECS-5__VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) [![DISCREPANCIES D1–D13](https://img.shields.io/badge/DISCREPANCIES-D1–D13-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) [![STATUS LIVING_GUIDE](https://img.shields.io/badge/STATUS-LIVING__GUIDE-0f3460?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) ![EPISTEMIC_STANDARD TAGS_ACTIVE](https://img.shields.io/badge/EPISTEMIC__STANDARD-TAGS__ACTIVE-2d6a4f?style=flat-square&labelColor=0d1117)

---

[Repository](../../README.md) · [Threat model](../../THREAT-MODEL.md) · [Open tasks](../../TASKS.md) · [Spec tasks](../FRAMEWORK-TASKS.md) · [Library index](../README.md)

</div>

---

## Table of Contents

- [WHAT THIS FOLDER IS](#what-this-folder-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [1. The big picture](#1-the-big-picture)
- [2. CAL — CODE-AS-LANGUAGE v0.3](#2-cal--code-as-language-v03)
- [2A. PRAXIS v0.7](#2a-praxis-v07)
- [2B. CAL v0.2 — the source of the full check text](#2b-cal-v02--the-source-of-the-full-check-text)
- [3. FA — FUNCTIONAL-ARCHITECTURE v4.0](#3-fa--functional-architecture-v40)
- [4. POLY-ENGINEER v2.2](#4-poly-engineer-v22)
- [5. Discrepancies and gaps found while reading](#5-discrepancies-and-gaps-found-while-reading)
- [6. How this maps onto the code in `src/`](#6-how-this-maps-onto-the-code-in-src)
- [7. Reading guide: where to look for what](#7-reading-guide-where-to-look-for-what)

---

## WHAT THIS FOLDER IS

Code-governance frameworks: PRAXIS (root pre-build reasoning), CAL (59 principled-code checks), FA (function design and scoring) and POLY-ENGINEER (the orchestrator). They are the source of the checks `cal_gate.py` and `fa_gate.py` approximate. Specs are stored verbatim; this guide holds the map, the check catalogues and discrepancies D1–D13.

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
| `CAL-v0.2.md` | [![SPEC CAL-v0.2](https://img.shields.io/badge/SPEC-CAL--v0.2-16213e?style=flat-square&labelColor=0d1117)](CAL-v0.2.md) |
| `CAL-v0.3.md` | [![SPEC CAL-v0.3](https://img.shields.io/badge/SPEC-CAL--v0.3-16213e?style=flat-square&labelColor=0d1117)](CAL-v0.3.md) |
| `FUNCTIONAL-ARCHITECTURE-v4.0.md` | [![SPEC FUNCTIONAL-ARCHITECTURE-v4.0](https://img.shields.io/badge/SPEC-FUNCTIONAL--ARCHITECTURE--v4.0-16213e?style=flat-square&labelColor=0d1117)](FUNCTIONAL-ARCHITECTURE-v4.0.md) |
| `POLY-ENGINEER-v2.2.md` | [![SPEC POLY-ENGINEER-v2.2](https://img.shields.io/badge/SPEC-POLY--ENGINEER--v2.2-16213e?style=flat-square&labelColor=0d1117)](POLY-ENGINEER-v2.2.md) |
| `PRAXIS-v0.7.md` | [![SPEC PRAXIS-v0.7](https://img.shields.io/badge/SPEC-PRAXIS--v0.7-16213e?style=flat-square&labelColor=0d1117)](PRAXIS-v0.7.md) |

---

Five specifications live here, stored **verbatim** (do not edit them; commentary belongs in this README).
Line numbers quoted below refer to those files, so an AI agent or person can jump straight to the relevant section.

| File | Framework | Version | Lines |
|---|---|---|---|
| [`PRAXIS-v0.7.md`](PRAXIS-v0.7.md) | PRAXIS — PL Theory Activation Layer | v0.7 (2026-04-16) | 1,281 |
| [`CAL-v0.2.md`](CAL-v0.2.md) | CODE-AS-LANGUAGE ("CAL") | v0.2 (2026-05-04) — superseded by v0.3, kept: it holds the full text of 34 checks | 1,315 |
| [`CAL-v0.3.md`](CAL-v0.3.md) | CODE-AS-LANGUAGE ("CAL") | v0.3 (2026-05-04) | 1,440 |
| [`FUNCTIONAL-ARCHITECTURE-v4.0.md`](FUNCTIONAL-ARCHITECTURE-v4.0.md) | FUNCTIONAL-ARCHITECTURE ("FA") | v4.0 (2026-04-16) | 1,281 |
| [`POLY-ENGINEER-v2.2.md`](POLY-ENGINEER-v2.2.md) | POLY-ENGINEER | v2.2 (2026-06-03) | 247 |

**Contents:** 1 [Big picture](#1-the-big-picture) · 2 [CAL v0.3](#2-cal--code-as-language-v03) · 2A [PRAXIS v0.7](#2a-praxis-v07) · 2B [CAL v0.2](#2b-cal-v02-the-source-of-the-full-check-text) · 3 [FA](#3-fa--functional-architecture-v40) · 4 [POLY-ENGINEER](#4-poly-engineer-v22) · 5 [Discrepancies](#5-discrepancies-and-gaps-found-while-reading) · 6 [Mapping to `src/`](#6-how-this-maps-onto-the-code-in-src) · 7 [Reading guide](#7-reading-guide-where-to-look-for-what)

---

## 1. The big picture

All three frameworks come from the same idea: **code generation always makes silent design decisions** (algorithm, error handling, naming, termination, precision…); a governed process forces those decisions to be *named, justified and checkable* before and while code is written. Each framework operates at a different level:

| Level | Framework | Question it asks | Unit it governs |
|---|---|---|---|
| Conceptual design | **PRAXIS** FTT-1..14 (the root source; embedded in CAL & FA) | Is the problem understood? Is this calculation or judgment? Is the domain really systematic? | A build / a function design |
| Algorithmic | CAL **APD** layer (FTT-APD-01..25) | Is the algorithm well chosen, analysed, proven, and honest about complexity? | An algorithm |
| Function | **FA** (FQI, anti-patterns, metadata) | Is each function pure/effectful on purpose, honestly named, contract-bound, certifiable and measurable? | A function |
| Implementation integrity | CAL layers C+D (FTT-CAL, FTT-ECI) | Does the code carry correctness contracts, tolerances, and integrity/error-control against a hostile environment? | A module / data store |
| Enforcement | **POLY-ENGINEER** | Did the generated artifact pass the rules for its criticality tier? | A generated artifact (+ manifest) |

CAL's own stated stack order: **PRAXIS → APD → FUNCTIONAL-ARCHITECTURE → CAL (implementation) → SECH** (CAL §13, line 1375).

Shared ideas you will see everywhere: tiers (SOVEREIGN/HIGH/MEDIUM/LOW), Hoare triples (pre/postconditions), loop invariants with **Minsky certification**, speech-act force of function names, commitment accountability, the **abstraction bargain**, and a **"naive path vs evolved build" delta** (show what the unprincipled default would have done and what was changed and why).

---

## 2. CAL — CODE-AS-LANGUAGE v0.3

**Identity.** Architect Sheldon K. Salmon, instrument ALBEDO · 2026-05-04 · status *M-NASCENT, fully fused, eleven sources integrated* · supersedes CAL v0.2 · depends on FUNCTIONAL-ARCHITECTURE v4.0, SECH v0.1, SBUP v1.1.0, EVC v1.0 · "applies to every Python script, engine, tool, and configuration file in the AION Constitutional Stack". It is explicitly *"not a public product"* but the blueprint for the planned **CAL engine** — "the ninth core engine that will enforce these 59 checks at compile time" (§13).

**What it is.** A three-layer governance architecture for code: *conceptual honesty before design, algorithmic soundness before implementation, implementation integrity within code* (§0). Before any code is written, **59 checks** fire in sequence (Layer A → B → C → D), then a *naive path* is declared, a *lens* is applied, and the *evolved build* is produced with a *delta*.

**Structure** (line numbers in `CAL-v0.3.md`):

| § | Content | Line |
|---|---|---|
| §0 Core Thesis · §1 Problem | Why silent defaults are dangerous | 56 · 69 |
| §2 Source Summaries | 11 source texts → the ideas each contributes, tagged `[D]/[R]/[S]` and mapped to checks | 82 |
| §3 FTT Pre-Layer | The 59 checks in four layers | 570 |
| §4 PRAXIS Stage Architecture · §5 CAL Intake · §6 Naive Path · §7 Lens · §8 Evolved Build + Delta | The design-time procedure | 1137–1178 |
| §9 Principles P-1..P-28 | Fused principles | 1180 |
| §10 Constraints (tier matrix) | Which checks are mandatory per tier | 1210 |
| §11 Display Format · §12 Activation Protocol | Output layout; auto-activates on build verbs / SBUP code artifact | 1239 · 1331 |
| §13 What This Is Not · §14 Theoretical Foundation · §15 History · §16 SBUP Exit Gate | | 1362–1441 |

### 2.1 The 11 sources and what each contributes

| # | Source | Contributes |
|---|---|---|
| 1 | *Hitchhiker's Guide to the Programming Contests* (~2004) | FTT-CAL-01..10 (DP compression, invariants, EPS policy, boundary semantics…) |
| 2 | *Error Control Coding* (Lin & Costello, 1983) | FTT-ECI-01..10 (redundancy, syndromes, burst errors, escalation) |
| 3 | *Faster Than Thought* (Bowden, 1953) | FTT-1..5 (Lovelace axiom, machine's-eye view, cycle structure, impossibility, Turing check) |
| 4 | *SICP* (Abelson & Sussman) | FTT-6..8 (interface contract, reader principle, metalinguistic option) |
| 5 | Hoare (1969) | Hoare triples, loop invariants (FTT-4, FTT-6) |
| 6 | McCarthy (1960) | Partial-function domains, conditional ordering, eval/apply |
| 7 | Weizenbaum (1976) | FTT-5, FTT-9 (delegation boundary, delusional attribution) |
| 8 | Winograd & Flores (1986) | FTT-7, FTT-10, FTT-11, FTT-12 (breakdown, speech acts, commitment accountability) |
| 9 | Minsky (1967) | FTT-4, FTT-8, FTT-13, FTT-14 (halting limit, computability boundary, abstraction bargain) |
| 10 | *Algorithms, 4th ed.* (Sedgewick & Wayne) | FTT-APD-01..11 |
| 11 | *Algorithm Design* (Kleinberg & Tardos) | FTT-APD-12..25 |

### 2.2 Layer A — PRAXIS conceptual design (FTT-1..14)  *(full text NOT in this file — see §5)*

| Id | Name | Fires when | Requires |
|---|---|---|---|
| FTT-1 | Lovelace Axiom | always | Name what the code must know in advance / cannot determine |
| FTT-2 | Machine's Eye View | branching, input, external data, conditional termination | Every path handled; conditional ordering examined |
| FTT-3 | Cycle Structure | any iteration/recursion | Classify SINGLE / CYCLE-OF-CYCLES / VARYING / RECURSIVE / MUTUAL-RECURSIVE |
| FTT-4 | Impossibility Check | conditional-exit loops, recursion | Named invariant, partial-function domain, Minsky status CERTIFIED / UNCERTIFIABLE |
| FTT-5 | Turing Check | always | Pattern-completion risk, delegation appropriateness, delusional-attribution risk |
| FTT-6 | Subroutine Interface Contract | any function/method | Contract, Hoare triple, side-effect axiom, grounding type per postcondition |
| FTT-7 | Reader Check | always | Name the audience; intent vs implementation; user vs implementer domain |
| FTT-8 | Metalinguistic Option | rule-heavy/config-heavy domains, hidden interpreters | Would a language be more honest than a program? Four-phase U structure |
| FTT-9 | Delegation Boundary | consequential decisions about people | Calculation vs judgment; readiness-to-hand; does not block build |
| FTT-10 | Breakdown Domain Check | user-facing output / errors | User's domain of action, breakdown space, design-cycle declaration |
| FTT-11 | Speech Act Check | any function or API | Force (ASSERTIVE/DIRECTIVE/COMMISSIVE/DECLARATION/EXPRESSIVE), conditions of satisfaction, silent-failure risks |
| FTT-12 | Commitment Accountability | system acts as intermediary | Who committed, background assumptions, recoverable grounding chain |
| FTT-13 | Computability Boundary | algorithms / loops | Memory bound, effective-procedure two-tier test, termination certification |
| FTT-14 | Abstraction Bargain Declaration | any new system design | What was abstracted away, invisible failure modes, specification primacy |

### 2.3 Layer B — APD, Algorithmic Performance & Design (FTT-APD-01..25) — new in v0.3

Each check in the file has *Source · quote · Check · When it fires · Output format* (lines 606–1108). All 25:

| Id | Name | In one line |
|---|---|---|
| APD-01 | Performance Certification | Declare cost model; doubling-ratio test; observed vs predicted curves |
| APD-02 | Performance Assurance Gate | State guarantee type: worst-case / amortized / randomized |
| APD-03 | Module Integrity | ADT interface, private representation, `check_invariant()` |
| APD-04 | Constant-Factor Audit | Instrument inner-loop count vs tilde prediction (default 2× threshold) |
| APD-05 | Structural Integrity | Tree/heap/trie invariants + recursive verifier, asserted after mutation |
| APD-06 | Resource Bounding | Proven amortized resizing (double when full, halve at ¼) |
| APD-07 | Hash Quality Gate | Chi-square test + collision fallback; DoS resistance |
| APD-08 | Stability Contract | Sorts declare STABLE/UNSTABLE |
| APD-09 | Reduction Registry | Record canonical algorithm reduced to, cost, reversibility |
| APD-10 | Tractability Declaration | Complexity class, worst-case time, coping strategy for NP-hard problems |
| APD-11 | Lazy Operation Protocol | Validity check before consuming deferred work; tombstone GC |
| APD-12 | Polynomial-Time Mandate | Tractability gate (SOVEREIGN/HIGH) |
| APD-13 | Asymptotic Characterization | O/Ω/Θ bounds with traceable derivation |
| APD-14 | Problem Formulation Report | Formal inputs, outputs, constraints, objective |
| APD-15 | Greedy Justification Clause | Exchange-argument proof or citation (trusted catalog: earliest-deadline-first, Kruskal, Huffman, Dijkstra) |
| APD-16 | Recurrence Verification Rule | Divide-and-conquer recurrence worksheet / Master Theorem case |
| APD-17 | DP Validation Checklist | Subproblem space, recurrence, order respects dependencies, answer location |
| APD-18 | Flow-Cut Certification | Min-cut witness equal to max flow |
| APD-19 | Hardness Declaration | NP-hard ⇒ approximation, parameterized, or restricted-instance proof |
| APD-20 | Approximation Ratio Clause | Proven ratio against OPT / LP / dual bound |
| APD-21 | Randomization Justification | Las Vegas vs Monte Carlo; randomness source not attacker-controllable; failure probability |
| APD-22 | Local Optimality Bound | Neighbourhood, local-optimum quality bound, escape mechanism |
| APD-23 | Proof-First Mandate | Correctness proof required; SOVEREIGN: absent ⇒ **BLOCK** deployment |
| APD-24 | Data Structure Dossier | ADTs, concrete structures, per-operation bounds, justification |
| APD-25 | Reduction Ledger | Every reduction recorded (direction, exact/approximate, cost, circularity check) |

### 2.4 Layers C and D — implementation integrity  *(full text NOT in this file — see §5)*

Named in §3 (lines 1109–1135) and defined by the source summaries (§2, lines 82–187):

| Id | Name | Gist |
|---|---|---|
| CAL-01 | State Compression Justification | Flattened DP must justify compression and be tested vs the full version |
| CAL-02 | Binary Search Invariant Declaration | `@invariant` on every binary search |
| CAL-03 | Pre-processing Justification | State query frequency and time/memory trade-off |
| CAL-04 | Model-to-Implementation Traceability | Document reductions to known algorithms |
| CAL-05 | EPS Policy | Declare/justify float tolerance; bare `==` on floats is an offence |
| CAL-06 | Array Boundary Semantics | `@range` inclusive/exclusive on every range/grid |
| CAL-07 | Complexity Annotation | `@complexity` time & space, cross-checked against loops |
| CAL-08 | Specification-to-Automaton Discipline | Link declarative rules to automaton states |
| CAL-09 | Iterative Convergence Bound | Max iteration bound for convergence loops |
| CAL-10 | Mathematical Type Discipline | Complete algebraic operations, consistent equality/precision |
| ECI-01 | Redundancy Mandate | Integrity block (hash/parity/ECC) on critical data; declare code rate |
| ECI-02 | Minimum Integrity Distance | Declare d_min; verify medium's BER within design threshold |
| ECI-03 | Syndrome Gatekeeper | Cheap integrity check on every read; failure escalates |
| ECI-04 | Nearest Valid State Recovery | Pick nearest valid state; ties ⇒ quarantine as ambiguous |
| ECI-05 | Burst Span Guarantee | Check-symbol length covers expected contiguous damage |
| ECI-06 | Unbroken Custody of Data | Systematic encoding — raw data always extractable without decoding |
| ECI-07 | Perfect Code Preference | Perfect/near-perfect codes for small critical metadata |
| ECI-08 | Structured Correction Pipeline | Syndrome → locator → search → correct; log corrections per block |
| ECI-09 | Burst Trap Correction Mode | Trap-window repair for localized defects |
| ECI-10 | Escalation Cascade | FEC → replica/parity reconstruction; documented and tested |

### 2.5 Tier matrix (CAL §10, lines 1210–1229)

| Tier | APD checks required | CAL / ECI checks required | Notes |
|---|---|---|---|
| SOVEREIGN | all 25 | all (all 59 fire); ECI for named threats mandatory | **APD-23 Proof-First non-negotiable** |
| HIGH | all 25 | all CAL + ECI-01, 03, 05, 06 | |
| MEDIUM | 02, 05, 10, 12, 13, 23 | CAL-02, 05, 06, 07 + ECI-01, 03 | |
| LOW | 12, 13 | CAL-05, 07 + ECI-01 | |

PRAXIS FTT-1, 5, 7 always fire; the rest fire when triggered. The naive path is always `[R]`; the Delta is never optional; ECF tags `[D] [R] [S] [?]` appear inline.

### 2.6 Principles (§9, line 1180)

P-1..P-16 (carried from v0.2) cover declared correctness, justified state compression, explicit precision, architected integrity, every-read-is-a-gate, quarantined ambiguity, raw-data survival, measured degradation, hostile environment, bounded convergence, no charity for the machine, design for the reader, every function is a speech act, transmitted commitments, specification primacy, and no assumed termination. P-17..P-28 (new) cover measured performance, named bounds, encapsulation, inner-loop honesty, structural invariants, non-arbitrary resizing, guilty-until-proven hash functions, declared tractability, **correctness is proved not tested**, justified greed, DP recurrence-as-specification, and ledgered reductions.

### 2.7 Procedure (§5–§8, §12)

`Intake` (language, domain, criticality, environmental threats, expected BER, code context) → `Naive Path (CODE) [R]` (what idiomatic habit would silently do) → `Lens` (relevance-filtered dimensions) → `Evolved Build` with inline ECF tags → `Delta` (per decision: naive X, evolved Y, source check id, criterion ALGORITHMIC/CORRECTNESS/INTEGRITY; plus net gain / net cost). Activates on build verbs or SBUP code artifacts; does **not** activate on pure specs, explanation, or debugging. `CAL: HOLD` suspends it.

---

## 2A. PRAXIS v0.7

**Identity.** Sheldon K. Salmon & ALBEDO · 2026-04-16 · supersedes v0.6 · classification *pre-build instrument / code-generation framework* · register BUILD · stack *PUF v1.5 | SS v1.0 | AION Constitutional Stack* (PUF and SS are not supplied). Cumulative source stack: Bowden/FTT (1953), Abelson & Sussman/SICP (1996), Hoare (1969), McCarthy (1960), Weizenbaum (1976), Winograd & Flores (1986), Minsky (1967) — plus **Sebesta, *Concepts of Programming Languages*** as the evaluation spine of Stage 3.

**What it is.** The root framework from which CAL and FA take their "FTT" checks. Before an AI writes code it must run a **pre-build reasoning layer**: fourteen foundational checks (FTT-1..14), then declare the **naive path** (what statistical completion would have silently produced), apply a **lens** of programming-language-theory dimensions, build, and show the **delta**. *"The naive path is not wrong. It is uninspected."* It is explicitly **not** a linter or correctness prover; it is a reasoning layer, FTT-5 and FTT-9..14 are explicitly **non-blocking** (they *name and flag*); the loop-invariant and recursive-domain requirements of FTT-4 are mandatory.

**Why it matters here.** It is the **fuller, authoritative** text of FTT-1..14 — more detailed than the copies in CAL v0.2 (see D11) — and the only place with the Stage 3 dimension map, the Systematic-Domain and Computability-Class output formats, the Display Format, and the v0.8 roadmap (domain profiles, inverse mode).

| Section | Content | Line |
|---|---|---|
| Header + "Change from v0.6" | what v0.7 adds (Minsky source, FTT-13, FTT-14, upgrades to FTT-4/8) | 1–13 |
| SOURCE SUMMARIES | 7 sources, 41 foundational ideas (identical ideas to CAL §2 Sources 3–9) | 17 |
| CORE THESIS · THE PROBLEM IT SOLVES | version-by-version narrative v0.2→v0.7 | 252 · 272 |
| STAGE 0 — FTT Pre-Layer | FTT-1 … FTT-14 (each: source, quote, check, version additions, *when it fires*, output block) | 290 |
| STAGE 1 Intake · STAGE 2 Naive Path · STAGE 3 Lens · STAGE 4 Build + Delta | | 863 · 881 · 906 · 1022 |
| DISPLAY FORMAT · ACTIVATION PROTOCOL · CONSTRAINTS · WHAT THIS IS NOT | | 1045 · 1086 · 1102 · 1134 |
| THEORETICAL FOUNDATION · OPEN DEVELOPMENT (v0.8) · DELTAs | | 1146 · 1196 · 1210/1241 |

**FTT definitions (line of each definition).** FTT-1 Lovelace 296 · FTT-2 Machine's Eye 318 · FTT-3 Cycle Structure 341 · FTT-4 Impossibility 369 · FTT-5 Turing Test 410 · FTT-6 Subroutine Contract 445 · FTT-7 Reader 487 · FTT-8 Metalinguistic 525 · FTT-9 Delegation 560 · FTT-10 Breakdown Domain 598 · FTT-11 Speech Act 645 · FTT-12 Commitment Accountability 702 · FTT-13 Computability 763 · FTT-14 Abstraction Bargain 813. (Summary table of triggers: §2.2.)

**Stage 3 — the dimension map (14 dimensions, line 910).** Evaluation Weight · Type Discipline · Binding Time · Scope Model · Parameter Passing · Control Structure · Abstraction Level + Barrier + Ontological Clarity · Exception Strategy · Functional Honesty (HOF pattern naming) · State Cost Declaration · Concurrency Model · Semantic Precision · **Systematic Domain Classification** (always on builds that formalise a human domain; systematic vs background-dependent vs MIXED, output block at line 931) · **Computability Class Declaration** (FINITE-STATE APPROPRIATE / TURING-COMPLETE APPROPRIATE / OVERCLAIMS / UNDERDECLARED, block at line 976). Each dimension outputs: *default assumption → principled choice → rationale → tradeoff named → ECF tag*. The first dimensions apply Sebesta's criteria: **R**eadability, **W**ritability, **Re**liability, **C**ost.

**Constraints worth knowing (line 1102):** FTT-1, 5, 7 always fire; FTT-10 mandates a *design-cycle declaration*; FTT-11 is conditional on FTT-6; FTT-12 fires automatically when FTT-9 flags judgment-adjacent territory; **a termination claim without a named invariant carries `[?]` — "non-negotiable"**; FTT-4's loop invariant is mandatory when loops exist; relevance filter applies; naive path is always `[R]`; delta is never optional; tradeoffs always named.

**v0.8 candidates (line 1196)** — relevant to the package roadmap: Dijkstra weakest-precondition layer; Brooks conceptual integrity; NATO 1968/69 reports; Minsky Ch. 4 (Kleene/regular languages) and Ch. 10; **calibration data** (run on 10+ real builds and measure each check's hit-rate); **domain profiles** (which checks to weight for systems / web / embedded / human-consequential / expert-ML / reliability-dominant code); **inverse mode** (run PRAXIS *backward* over existing code to see which choices are implicit — i.e. a static analyser); the **coordinator pattern** (explicit request/promise/completion state machine).

---

## 2B. CAL v0.2 — the source of the full check text

**Identity.** Same authors and date as v0.3 (2026-05-04), supersedes CAL v0.1, *nine sources, 34 checks* (14 PRAXIS + 10 CAL + 10 ECI), 16 principles. Same stated dependencies (FA v4.0, SECH v0.1, SBUP v1.1.0, EVC v1.0). **Superseded by v0.3 — but it is the only file that contains the complete text of FTT-CAL-01..10 and FTT-ECI-01..10**, which v0.3 "incorporates by reference". That makes it the key input for CAL v0.4 (see `../FRAMEWORK-TASKS.md`).

| § | Content | Line |
|---|---|---|
| Changelog v0.1→v0.2 · §0 Thesis · §1 Problem | | 12 · 24 · 31 |
| §2 Source Summaries (9 sources) | shorter than v0.3's Sources 1–2 | 42 |
| §3 FTT Pre-Layer — **Layer A**: FTT-1..14 (source, quote, check, when-fires, output block) | condensed versions of the PRAXIS definitions | 343 / 346 |
| **Layer B — FTT-CAL-01..10** (complete) | | 673 |
| **Layer C — FTT-ECI-01..10** (complete) | | 841 |
| §4 PRAXIS Stage Architecture · §5 CAL Intake · §6 CAL Naive Path | | 1003 · 1042 · 1052 |
| **§7 CAL Lens — Dimension Map (20 rows: dimension, source check, decision question, when it fires)** | not in v0.3 | 1062 |
| §8 Delta · §9 Principles P-1..P-16 · §10 Constraints · §11 Display · §12 Activation · §13 What This Is Not · §14 Foundation · §15 History · §16 Exit gate | | 1087 · 1099 · 1117 · 1152 · 1218 · 1247 · 1260 · 1289 · 1293 |

**What v0.3 changed relative to v0.2** (verified by reading both): adds Sources 10–11 and the 25 APD checks (Layer B in v0.3) and principles P-17..P-28; **renames the layers** (v0.2 "Layer B/C" = v0.3 "Layer C/D"); stack order gains APD (`PRAXIS → APD → FA → CAL → SECH`; v0.2 had `PRAXIS → FA → CAL → SECH`); expands the Source 1–2 summaries; and **loses** the v0.2 constraint lines listed in D10 and the v0.2 Dimension Map.

**Tier constraints in v0.2 (line 1117):** SOVEREIGN all 34 · HIGH all CAL + ECI-01,03,05,06 · MEDIUM CAL-02,05,06,07 + ECI-01,03 · LOW CAL-05,07 + ECI-01 — identical to v0.3's CAL/ECI rows, so **POLY-ENGINEER is the outlier** in D2.

**File hygiene.** The supplied file has a `.md.txt` extension and no title line (line 1 is the subtitle; the name "CODE-AS-LANGUAGE v0.2" only appears in the display format and exit gate).

---

## 3. FA — FUNCTIONAL-ARCHITECTURE v4.0

**Identity.** Architects Sheldon K. Salmon & ALBEDO · 2026-04-16 · supersedes v3.0 · status M-NASCENT · VUP-compliant (version header, preservation declaration, exit gate). Grounded in programming-language theory and PRAXIS v0.7. (POLY-ENGINEER and CAL refer to it as "FA v4.0".)

**What it is.** A universal language for **discussing, designing, assessing and implementing functions**, the atomic unit of behaviour. It supplies vocabulary (taxonomy), principles, a quantitative score (FQI), a machine-readable metadata schema, anti-patterns for review, testing patterns, and a pre-write checklist that can be pasted into an AI's system prompt (§12 "AI Codegen Context").

| § | Content | Line |
|---|---|---|
| §0 Purpose · §1 Definition (referential transparency) | | 67 · 92 |
| §2 Taxonomy — five axes | purpose, purity, structure, binding mode, epistemic claim | 114 |
| §3 Principles P-1..P-20 | | 243 |
| §4 Composition patterns | pipeline, partial application, currying, memoization, debounce, middleware, observer, continuation, accumulate/fold | 272 |
| §5 Function Quality Index v2.0 | weights, sub-factors, bands | 290 |
| §6 Metadata schema v4.0 (YAML) | | 397 |
| §7 Anti-patterns AP-1..AP-19 | | 572 |
| §8 Testing patterns (15) | | 600 |
| §9 Side-effect taxonomy (tiers 0–7) · §10 Binding-time reference · §11 Language calibration notes | | 624 · 645 · 680 |
| §12 Framework integration · §13 Summary | | 747 · 763 |
| §14 PRAXIS Function Design Protocol → **Pre-Check v1.2** | the pre-write checklist | 789 (check at 803) |
| §15 The Metalinguistic Question | | 1152 |

### 3.1 The five taxonomy axes (§2)

1. **Purpose** — Query (ASSERTIVE), Command (DIRECTIVE), Transformation (ASSERTIVE), Validation (ASSERTIVE), Factory (DECLARATION), Handler (received DIRECTIVE), Orchestrator (COMMISSIVE). *Force-naming rule:* `get/find/is…` signal assertive, `save/send/delete…` directive, `create/build…` declaration, `process/run…` commissive; mismatch is AP-15.
2. **Purity** — pure/referentially transparent · deterministic with side effects · idempotent · effectful · non-deterministic.
3. **Structure** — simple, conditional, tail/general/mutual recursive (Minsky-certified domain + bound required), higher-order (name the HOF pattern: map/filter/reduce/accumulate/for-each), async (commissive), generator, curried, closures by reference vs value.
4. **Binding mode** — by value, by reference, value-result, by name, object reference, closure capture by reference/value.
5. **Epistemic claim** — Computation · Heuristic · **Judgment-Adjacent** (Weizenbaum flag, human oversight, disclosure). Sub-classified as SYSTEMATIC / BACKGROUND-DEPENDENT / PARTIAL-[sub-domain] (partial systematization is AP-17).

### 3.2 Principles (§3)

P-1 Single Responsibility · P-2 Meaningful Naming · P-3 Explicit Inputs/Outputs · P-4 Small Size · P-5 Avoid Flag Arguments · P-6 Fail Fast · P-7 Command-Query Separation · P-8 Referential Transparency · P-9 Closure Discipline · P-10 Aliasing Awareness · P-11 Knowledge Explicitness · P-12 Machine's Eye Discipline · P-13 Contract Formalization (+ Minsky status) · P-14 Ontological Name Discipline · P-15 Calculation/Judgment Boundary · P-16 Domain Discipline (+ design cycle) · P-17 Speech Act Alignment · P-18 Commitment Accountability · **P-19 Computability Boundary** · **P-20 Abstraction Bargain Declaration** (last two new in v4.0).

### 3.3 Function Quality Index (§5)

`FQI = Purity×0.18 + Clarity×0.18 + Simplicity×0.18 + Testability×0.13 + Documentation×0.08 + BindingClarity×0.13 + ContractCompleteness×0.12`

| FQI | Rating | Action |
|---|---|---|
| ≥ 0.85 | EXCELLENT | model function |
| 0.70–0.84 | GOOD | minor improvements |
| 0.50–0.69 | ADEQUATE | refactor on next touch |
| 0.30–0.49 | POOR | high-priority refactor |
| < 0.30 | CRITICAL | do not extend; rewrite |

Sub-factors cap or scale axes: **A** loop invariant (unnamed ⇒ UNCERTIFIABLE, Simplicity cap **0.4**) · **B** recursive domain (undeclared cap 0.6) · **C** speech-act force (mismatch cap 0.5, silent failure cap 0.3) · **D** grounding type (omitted ×0.85) · **E** systematic domain boundary (undeclared cap 0.6; pretense ⇒ 0.0) · **F** computability class (memory bound undeclared ×0.9; overclaim ⇒ 0.0) · **G** abstraction bargain (undeclared cap 0.7). Side-effect classes cap Purity (none 1.0 → non-deterministic 0.1; lowest class wins).

### 3.4 Anti-patterns (§7) and testing patterns (§8)

AP-1 God Function · AP-2 Magic Numbers · AP-3 Long Parameter List · AP-4 Output Arguments · AP-5 Side Effects in Getters · AP-6 Catching and Swallowing · AP-7 Closure Capture Trap · AP-8 Aliasing Mutation in a Query · AP-9 Dynamic Dispatch Confusion · AP-10 Unnamed Loop Invariant · AP-11 Undeclared Recursive Domain · AP-12 Breakdown Domain Violation · AP-13 Judgment Laundering · AP-14 Abstraction Pretense · AP-15 Force Mismatch · AP-16 Commitment Concealment · AP-17 Systematization Pretense · AP-18 Uncertified Termination Claim · AP-19 Abstraction Bargain Concealment. (Highest consequence: AP-12, 13, 15, 17, 18, 19; highest frequency: AP-10, 11 — §12 FORGE row.)

Testing patterns: Arrange-Act-Assert, Given-When-Then, Property-Based, Mocking, Snapshot, Referential-Transparency Verification, Binding-Mode Testing, Loop-Invariant Verification, Domain-Boundary Testing, Breakdown-Space Coverage, Calculation/Judgment Audit, Speech-Act Verification, Commitment-Accountability Audit, **Computability-Boundary Testing**, **Abstraction-Bargain Audit**.

### 3.5 The Pre-Check (§14, line 803)

A fill-in checklist run before writing any non-trivial function: header (function, language, domain, epistemic class, systematic domain) then blocks **FTT-1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14**, ending in `CLEAR — proceed` or `FLAGS — do not build until resolved`. A *relevance filter* (line 1130) says when each block fires or may be skipped. It is "designed to be deployable as a standalone prompt block" — the intended bridge to LLM use.

---

## 4. POLY-ENGINEER v2.2

**Identity.** Sheldon K. Salmon & ALBEDO · 2026-06-03 · **SPECIFICATION COMPLETE – FROZEN** · supersedes v2.1 · depends on ALBEDO-CORE v4.4, SBUP v1.1.0, CAL v0.3 (spec), FA v4.0 (spec), FÓRMIO v2.0.

**What it is.** A *meta-framework / sovereign engineering orchestrator*: "one engine, eleven personas" — it runs a chosen engineering **role** (persona) on a task and, in v2.2, can enforce **CAL** and **FA** as optional compliance layers. Compliance is **specification-driven**: rule-bases (`cal_rules.json`, `fa_rules.json`) act as checklists the generating LLM must satisfy, with a lightweight "Quick PDE+EAE" smoke test as safety net. Real static analysers are deferred to a future "sovereign platform" (§8). v2.0/v2.1 features it carries (not detailed in this file): role registry, versioning, input validation, smoke test, manifest, dry-run, recursion guard, sandboxing, dependency lock, output stability, input hash, read-only fallback, role deprecation, schema versioning, safe mode.

### 4.1 Invocation (§2, line 32)

```
Run POLY-ENGINEER --role <role-name> [--role-version <semver>] [--dry-run] [--safe-mode] [--update-deps]
  [--cal-compliance] [--fa-compliance] [--cal-tier SOVEREIGN|HIGH|MEDIUM|LOW] [--fa-tier SOVEREIGN|HIGH|MEDIUM|LOW]
  [--skip-compliance] [--dry-run-compliance] on "<task description>"
Built-ins: --list-roles [--format json|markdown]   --register
```

### 4.2 Enforcement by tier

| Tier | CAL (§3.2, line 75) | Action | FA (§4.2, line 132) | Action |
|---|---|---|---|---|
| SOVEREIGN | all 59 FTT checks | **BLOCK** | full Pre-Check (14 FTTs) + FQI ≥ 0.85 + all metadata | **BLOCK** |
| HIGH | all PRAXIS(14), APD-01..11, APD-12-13, APD-23, APD-24; CAL-02,05,06,07; ECI-01,03,05,06 | **BLOCK** | Pre-Check (14 FTTs) + FQI ≥ 0.70 + core metadata | **BLOCK** |
| MEDIUM | PRAXIS(14), APD-12-13, APD-23; CAL-05,07; ECI-01,03 | **WARN** (output allowed, manifest flags) | FTT-1,2,4,6,9,10,11,13,14 + FQI ≥ 0.50 | **WARN** |
| LOW | APD-12-13; CAL-05,07; ECI-01 | **LOG_ONLY** | FTT-1,4,6,13 | **LOG_ONLY** |

`--skip-compliance` bypasses everything but "logs a warning"; `--dry-run-compliance` prints a report without writing outputs (§7, line 210).

### 4.3 Outputs

`compliance_manifest.json` with an **integrity seal** (SHA-256 over all fields) containing `engine_version, role, role_version, input_task_hash, timestamp, integrity_seal, output_files, cal_audit, fa_audit, smoke_test_issues` (§6, line 192). `cal_audit` = `{tier, checks_passed, checks_failed, failed_checks[{ftt_id, description, severity, remediation}], overall_status, action_taken}`; `fa_audit` additionally carries `fqi_score`, `fqi_rating`, `praxis_checks_passed/failed`. The spec's SHA-256 seal for the document itself is a placeholder (§10).

---

## 5. Discrepancies and gaps found while reading

These are recorded, **not** fixed in the spec files, because the specs are the owner's. D1–D4 and D7–D9 will be resolved by the new versions planned in [`../FRAMEWORK-TASKS.md`](../FRAMEWORK-TASKS.md) (CAL v0.4, FA update, POLY-ENGINEER v2.3), which must also satisfy the **standalone rule** (no required dependency on other frameworks) — that rule is the root cause of D1 and the reason CAL v0.4 must restate everything it currently takes "by reference". D6 is a code issue and waits for those new specs.

| # | Finding | Where |
|---|---|---|
| D1 | **RESOLVED BY SUPPLY (2026-12-13):** CAL v0.3 only *lists* FTT-1..14, FTT-CAL-01..10, FTT-ECI-01..10 and §4–§8 and "incorporates them by reference". The full text is now in the repo: FTT-1..14 in [`PRAXIS-v0.7.md`](PRAXIS-v0.7.md) (fullest) and `CAL-v0.2.md`; CAL-01..10 / ECI-01..10 / the 20-row Lens map only in `CAL-v0.2.md`. CAL v0.4 must still **inline** them (standalone rule). | CAL v0.3 lines 573–604, 1109–1138 |
| D2 | **Tier tables disagree between CAL §10 and POLY-ENGINEER §3.2.** HIGH: CAL = *all 25 APD* and *all CAL checks* + ECI-01,03,05,06; POLY = APD-01..11, 12-13, 23, 24 and only CAL-02,05,06,07 + same ECI. MEDIUM: CAL requires APD-02,05,10,12,13,23 and CAL-02,05,06,07; POLY lists only APD-12-13, 23 and CAL-05,07. SOVEREIGN and LOW agree. **CAL v0.2 and v0.3 agree with each other, so POLY-ENGINEER is the outlier.** | CAL v0.3 1210–1229, CAL v0.2 1117–1134 vs POLY 75–80 |
| D3 | **CAL §10 contradicts itself:** it states "all 20 CAL checks" are mandatory, then lists subsets per tier. *Inherited from v0.2* (line 1120 vs 1128–1134). | CAL v0.3 1215 vs 1223–1229 |
| D4 | **FA's Pre-Check has 13 blocks, not 14.** It omits FTT-5 (Turing Check), yet POLY-ENGINEER calls it "the full PRAXIS Pre-Check (14 FTTs)" and counts `praxis_checks_passed + failed = 14`. | FA 803–1110 vs POLY 102, 107, 134 |
| D5 | **Naming:** the supplied file is `FUNCTIONAL-ARCHITECTURE`; the other specs call it "FA v4.0". This repo's code and docs use "FA". | — |
| D6 | **ID mismatch between this repo's code and the spec.** `cal_gate.py` uses ids that mean something different in CAL v0.3 (table in §6.2). `fa_gate.py` ids (FTT-11/13/14) match. | `src/abzu_evidence/cal_gate.py` |
| D7 | POLY-ENGINEER describes `--role`, `--list-roles`, `--register`, `--safe-mode`, `--update-deps`, `--role-version` and eleven personas; none of these exist in the repo (the CLI only has `magnify` / `amplify` plus the compliance flags). The spec itself defers real analysers to a future sovereign platform. | POLY 32–53, 229 |
| D8 | **RESOLVED BY SUPPLY:** CAL v0.3 §7 refers to the "Dimension Map from v0.2 §7" (twenty implementation dimensions); it is in `CAL-v0.2.md` line 1062. v0.4 must inline it. | CAL v0.3 1165 |
| D9 | POLY-ENGINEER §10 integrity seal is a placeholder hash ("actual hash computed at release"). | POLY 243 |
| D10 | **CAL v0.3 silently drops four constraint lines that CAL v0.2 §10 has** — "FTT-4 Minsky certification status is mandatory for all loops", "FTT-14 fires on any new system design", "FTT-ECI-03 fires on every read path (no data consumed without verification)", "FTT-ECI-06 is non-negotiable for any archival or training data" — while v0.3 states all v0.2 content is preserved. This is exactly the silent compression SBUP §4.3 forbids. v0.3 also drops v0.2's §7 Dimension Map. | CAL v0.2 1142–1148 vs CAL v0.3 1210–1237 |
| D11 | **CAL v0.2's FTT-1..14 are condensed copies of PRAXIS v0.7** although v0.2 claims PRAXIS content is "preserved without compression": e.g. FTT-11 lacks the *conversation-structure* block, FTT-12 lacks the three named accountability failures and the *Weizenbaum connection* field, FTT-4 lacks the "if not reachable" / "if invariant cannot be named: FLAG" lines, FTT-13 lacks the unbounded-memory model choice and the general-non-termination-claim field, FTT-12's trigger text differs. PRAXIS is the authority. | CAL v0.2 343–672 vs PRAXIS 290–861 |
| D12 | **Two sources of FTT text, two trigger wordings.** CAL v0.3 says FTT-12 fires "when the system acts as an intermediary"; v0.2/PRAXIS say "on any system that produces outputs used for consequential decisions" (+ more conditions in PRAXIS). | CAL v0.3 line 598 vs CAL v0.2 586 / PRAXIS 726 |
| D13 | **Version drift in cited frameworks:** SBUP cites FSVE **v4.0**; CAL, POLY and the package say **v4.3**. PRAXIS names **PUF v1.5** and **SS v1.0**; SBUP names **ADA v2.0**, **STP**, **FCL**, **SAR** — none supplied. | SBUP 10 · CAL 10 · PRAXIS 9 |

---

## 6. How this maps onto the code in `src/`

### 6.1 What exists

| Spec concept | Implemented in | Fidelity |
|---|---|---|
| `--cal-compliance`, `--fa-compliance`, `--cal-tier`, `--fa-tier`, `--skip-compliance`, `--dry-run-compliance` | `cli.py`, `config.py` | Flags and tiers exist ✔ |
| CAL gate (AST static check) | `cal_gate.py` | **6 heuristic checks** out of 59 (see 6.2) |
| FA gate | `fa_gate.py` | Checks only **FTT-11, FTT-13, FTT-14** by keyword in docstrings; **no FQI computation**, no metadata-schema validation, no anti-pattern scan |
| `compliance_manifest.json` with integrity seal, `cal_audit`/`fa_audit`, bypass record | `manifest.py` | Seal ✔, bypass record ✔; `cal_audit`/`fa_audit` are PDE registers, not the spec's `{tier, checks_passed, failed_checks…}` shape; no `role_version`, `output_files` |
| Tier → BLOCK / WARN / LOG_ONLY | `forge_audit.py` (FORGE verdict) | Block/warn is decided by the FORGE DCG, **not** by the tier tables in POLY §3.2/§4.2 |
| Naive path vs evolved build + delta | — | Not implemented |
| Pre-Check as prompt block | — | Not implemented (`amplify` uses a plain prompt) |
| Roles/personas, role registry | — | Not implemented |

### 6.2 `cal_gate.py` id mapping (finding D6)

| Check in code | Id used in code | What that id means in CAL v0.3 | Closest spec check for the behaviour |
|---|---|---|---|
| Loop without invariant comment | `FTT-CAL-02` | Binary Search Invariant Declaration | **FTT-4** (+ CAL-02 only for binary search) |
| Function without precondition/assert | `FTT-CAL-05` | EPS Policy (float tolerance) | **FTT-6** Subroutine Contract |
| Module-level mutable state | `FTT-CAL-07` | Complexity Annotation | none direct (SICP "State Cost Declaration" dimension) |
| Bare `except` / `except Exception: pass` | `FTT-ECI-01` | Redundancy Mandate (integrity block) | FTT-2 / FTT-10 / **SECH** (error handling) |
| Missing complexity annotation | `FTT-APD-01` | Performance Certification | **FTT-CAL-07** Complexity Annotation / APD-13 |
| Unhandled paths | `FTT-2` | Machine's Eye View | FTT-2 ✔ |

### 6.3 Everything else in `src/` that is *not* from these specs

`fsve_score.py` (FSVE v4.3), `forge_audit.py` (FORGE v2.1), `pde_types.py` (PDE v0.5) implement frameworks whose specifications have **not yet been supplied** — they were built from changelog descriptions. They should be re-checked against the real specs when those arrive. `stages.py`/`scanner.py`/`magnify.py` are package features unrelated to the frameworks.

---

## 7. Reading guide: where to look for what

| If you need… | Open |
|---|---|
| The exact check text/format for an algorithmic (APD) check | `CAL-v0.3.md` lines 606–1108 |
| The full definition of FTT-1..14 (fullest) | `PRAXIS-v0.7.md` lines 290–861 |
| The full definition of FTT-CAL-01..10 and FTT-ECI-01..10 | `CAL-v0.2.md` lines 673–1002 |
| The 20-row implementation Dimension Map | `CAL-v0.2.md` line 1062 |
| The PRAXIS Stage 3 dimension map / Systematic Domain / Computability Class formats | `PRAXIS-v0.7.md` lines 906–1020 |
| How artifacts are built/versioned/signed off (PAI, anti-compression, handoff) | [`../governance/SBUP-v1.1.0.md`](../governance/SBUP-v1.1.0.md) |
| The tier requirements | CAL 1210–1229 and POLY 75–80, 132–137 (and see D2) |
| What a CAL check's source book is | CAL §2, lines 82–568 |
| The pre-write checklist to paste into an LLM prompt | `FUNCTIONAL-ARCHITECTURE-v4.0.md` line 803 |
| FQI weights / caps / bands | FA §5, line 290 |
| The function metadata schema (YAML) | FA §6, line 397 |
| Anti-patterns for review | FA §7, line 572 |
| How to score side effects | FA §9, line 624 |
| Language-specific purity caveats (JS, Python, Java, C/C++, Haskell, Ruby) | FA §11, line 680 |
| CLI flags and manifest shape of the orchestrator | `POLY-ENGINEER-v2.2.md` lines 32–53, 192–209 |
| Whether the repo implements something | §6 above, then `STRUCTURE.md` / `SUMMARIES.md` at the repo root |

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks--coding)

</div>
