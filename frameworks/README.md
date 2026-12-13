# frameworks/ — the AION framework library

This folder holds the **source specifications** that `aionsystem-test` is being built to implement and enforce.
Each framework is stored **verbatim, exactly as authored** (never edited or summarised in place), grouped by domain in a subfolder.
This README is the entry point for people **and AI agents**: read it first to find out what each framework does, how the frameworks relate, and which file to open.

> **Authorship:** Sheldon K. Salmon (architect) & ALBEDO (instrument). The specifications are the owner's; the code in `src/` is an implementation that tracks them.

## Layout

```
frameworks/
├── README.md                  ← you are here (index of all frameworks)
├── FRAMEWORK-TASKS.md         ← work list for the specs themselves: standalone rule, audit, what to build/update (CAL v0.4, FSVE rebuild, …)
└── coding/                    ← frameworks that govern how code and functions are designed, written and checked
    ├── README.md              ← detailed guide to the coding frameworks (what each checks, tiers, how they connect, mapping to this repo)
    ├── CAL-v0.3.md            ← Code-As-Language: 59-check code governance
    ├── FUNCTIONAL-ARCHITECTURE-v4.0.md   ← "FA": function design, FQI scoring, anti-patterns
    └── POLY-ENGINEER-v2.2.md  ← orchestrator that applies CAL + FA as compliance gates
```

More domain folders will be added as further frameworks are supplied (see *Not yet supplied* below).

## Index

| Framework | Version | Date | Status (per its own header) | One-line purpose | Domain | File |
|---|---|---|---|---|---|---|
| **CAL** — CODE-AS-LANGUAGE | v0.3 | 2026-05-04 | M-NASCENT, fully fused | Three-layer governance of code: conceptual honesty (PRAXIS, 14 checks) → algorithmic soundness (APD, 25 checks) → implementation integrity (CAL 10 + ECI 10 checks). **59 checks**, 11 source texts, 28 principles. | coding | [`coding/CAL-v0.3.md`](coding/CAL-v0.3.md) |
| **FA** — FUNCTIONAL-ARCHITECTURE | v4.0 | 2026-04-16 | M-NASCENT, active build | A universal vocabulary and scoring system for **functions**: 5-axis taxonomy, 20 design principles, Function Quality Index (FQI), 19 anti-patterns, 15 testing patterns, metadata schema, and a pre-write checklist ("PRAXIS Function Pre-Check v1.2"). | coding | [`coding/FUNCTIONAL-ARCHITECTURE-v4.0.md`](coding/FUNCTIONAL-ARCHITECTURE-v4.0.md) |
| **POLY-ENGINEER** | v2.2 | 2026-06-03 | SPECIFICATION COMPLETE – FROZEN | Orchestrator that runs engineering personas ("roles") and enforces **CAL** and **FA** as optional compliance gates by criticality tier, producing a sealed `compliance_manifest.json`. | coding | [`coding/POLY-ENGINEER-v2.2.md`](coding/POLY-ENGINEER-v2.2.md) |

### How the three relate (stack order)

```
PRAXIS (conceptual design, FTT-1..14)         ┐
  → APD  (algorithmic soundness, 25 checks)   ├─ CAL v0.3  — "is the code principled?"
  → FUNCTIONAL-ARCHITECTURE (function level)  ┤   FA v4.0  — "is each function well designed, honest and measurable?"
  → CAL implementation + ECI (10 + 10)        ┘
  → SECH (error codes / handling)  [not yet supplied]

POLY-ENGINEER v2.2 sits on top: it asks an LLM persona to produce an artifact, then runs the CAL and FA rule-bases
(per tier SOVEREIGN / HIGH / MEDIUM / LOW) and writes the compliance manifest.
```

Where each lives in this repository's code is documented in [`coding/README.md`](coding/README.md#6-how-this-maps-onto-the-code-in-src).

## The standalone rule

Every framework must work **on its own** — no required dependency on another framework, everything it uses defined inside the document, integrations optional. The acceptance checklist (S1–S8), the audit of the three supplied specs against it, and the list of frameworks to build or update (CAL v0.4, FSVE rebuild, FA, POLY-ENGINEER, and the not-yet-supplied ones) are in [`FRAMEWORK-TASKS.md`](FRAMEWORK-TASKS.md). *Today none of the three supplied specs passes it* — they are the **starting material**, not the finished standard.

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

These are named as dependencies or integrations in the supplied specs. They are needed for a complete implementation; the owner has said more frameworks are coming.

| Framework | Referenced by | Why it matters |
|---|---|---|
| **PRAXIS v0.7** (and v0.5/v0.6) | CAL, FA | Source of FTT-1..14 and the stage architecture. CAL v0.3 only *lists* these by reference to CAL v0.2. |
| **CAL v0.2** | CAL v0.3 | Holds the full specifications (trigger, check text, output format) of FTT-1..14, FTT-CAL-01..10, FTT-ECI-01..10 and §4–§8 stage architecture, which v0.3 incorporates **by reference only**. |
| **SECH v0.1** | CAL, FA | Structured error codes, syndrome completeness, error-propagation audits (the "error code" side of the planned risk/failure-code catalogue). |
| **SBUP v1.1.0**, **VUP v1.0**, **EVC v1.0** | CAL, FA, POLY | Build/update governance and epistemic verification of claims. |
| **FSVE v4.3**, **FORGE v2.1**, **PDE v0.5** | POLY, `src/` | Already partly implemented in this repo (`fsve_score.py`, `forge_audit.py`, `pde_types.py`) from their changelog descriptions, but their specs have not been supplied. |
| **ALBEDO-CORE v4.4**, **FÓRMIO v2.0** | POLY | Dependencies of POLY-ENGINEER. |
| **ANCHOR / GRAFT**, **VERITAS**, **PHYSICS-AS-UI** | FA §12 | Downstream consumers of FQI scores. |
