<!--
---
title: "frameworks/math — mathematical-discovery frameworks"
doc_type: readme
scope: domain
domain: math
status: living
updated: 2026-12-13
tags: [math, rmf, continued-fractions, append-only-registry]
related: [../README.md, ../FRAMEWORK-TASKS.md]
---
-->
<div align="center">

<img src="../../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS / MATH

### Mathematical-discovery frameworks

<br/>

[![DOMAIN MATH](https://img.shields.io/badge/DOMAIN-MATH-6b3fa0?style=flat-square&labelColor=0d1117)](../README.md) ![SPECS 1_VERBATIM](https://img.shields.io/badge/SPECS-1__VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) [![DISCREPANCIES see scoring D16](https://img.shields.io/badge/DISCREPANCIES-see_scoring_D16-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) [![STATUS LIVING_GUIDE](https://img.shields.io/badge/STATUS-LIVING__GUIDE-0f3460?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) ![EPISTEMIC_STANDARD TAGS_ACTIVE](https://img.shields.io/badge/EPISTEMIC__STANDARD-TAGS__ACTIVE-2d6a4f?style=flat-square&labelColor=0d1117)

---

[Repository](../../README.md) · [Threat model](../../THREAT-MODEL.md) · [Open tasks](../../TASKS.md) · [Spec tasks](../FRAMEWORK-TASKS.md) · [Library index](../README.md)

</div>

---

## Table of Contents

- [WHAT THIS FOLDER IS](#what-this-folder-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [RMF v0.6](#rmf-v06)

---

## WHAT THIS FOLDER IS

One framework, RMF v0.6, for auditable continued-fraction identity discovery with an append-only sealed registry. Library reference for ledger, expiry and run-score ideas.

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
| `RMF-v0.6.md` | [![SPEC RMF-v0.6](https://img.shields.io/badge/SPEC-RMF--v0.6-16213e?style=flat-square&labelColor=0d1117)](RMF-v0.6.md) |

---

| File | Framework | Version | Date | Status | Lines |
|---|---|---|---|---|---|
| [`RMF-v0.6.md`](RMF-v0.6.md) | RAMANUJAN-MCCULLOCH FRAMEWORK ("RMF") | v0.6 (supersedes v0.5) | 2026-05-21 | M-NASCENT — PDE v0.5 + SAR v0.2 full scan applied (29 findings) | 2,745 |

> **Reading depth.** Read **in full**, line by line.

## RMF v0.6

**Identity.** Architects Sheldon K. Salmon & ALBEDO. *Dependencies: PDE v0.5, EAE v0.3, FSVE v4.0, STP v2.0 (FROZEN-2.0 required), CAL v0.3, SymPy (optional). Governed by SBUP v1.1.0.* The file is named "STANDALONE" in the sense that it is **one physical document with no "see v0.5" references** (its closing note says so) — *not* in the sense of having no framework dependencies.

**What it is.** "A constitutional framework for adaptive mathematical discovery": it turns brute-force searches for **continued-fraction identities** (the *Ramanujan Machine* style — find integer sequences `a_n`, `b_n` whose continued fraction equals a target constant such as π, e, ζ(2), ζ(3), Catalan) into **auditable, verifiable, sealed** processes. Principle: *"A framework does not assert truth. It maps the shape of the tested search space — the survivors, the refuted, and the untestable — and seals every step with cryptographic integrity."* Results are never "PROVEN" — the top status is **SURVIVOR** (tested, not refuted).

| Layer / § | Content | Line |
|---|---|---|
| §1 Purpose · §2 Principles P1–P16 | exhaustion with bounds; negative results first-class; provenance; adaptive convergence; two-phase falsification; caching; FR is a heuristic; PSLQ tolerance; abstract enumerator contract; domain/enumerator orthogonality; neural equivalence; inhibition = rejection; TPE language; **P14 MasseySeries compactness is information**; **P15 survivors age**; **P16 the mathematical adversary is precision-aware** | 80 · 117 |
| §3 Architecture — Domain · Enumeration · McCulloch-Pitts neural · Verification · Constitutional layers | | 226 |
| §4 Enumeration | fixed-depth (numpy chunking), adaptive-depth (bursts), efficient (cached recurrence), **FR-PSLQ** (factorial-reduction filter then integer-relation reconstruction), **MasseySeries** domain type (LFSR `(shift_reg, initials)`), two-phase protocol with hash-collision detection and an algebraic-target guard, resource reporting, caching | 288 |
| §5 McCulloch-Pitts neural logic · §6 fused enumeration via neural nets | neurons as threshold gates, TPEs, nets with/without circles, equivalence theorems, polynomial symmetry detection, GraphML canonicalisation | 650 · 878 |
| §7 Verification | numeric re-evaluation at 2× precision · symbolic stub · Known-Identity DB + **KIC (30 identities, 6 constant families)** · over-enumeration (incl. MasseySeries strategies) · PSLQ · **Anomalous Target Protocol** · **Survivor Certification Expiration (730-day default)** · **External Proof Receipt** | 991 |
| §8 Constitutional layer | **append-only JSONL Conjecture Registry** with hash chain and STP seals; Conjecture Map output with **ERQS** run-quality score; failure-mode taxonomy; FSVE ScoreTensor with **E-axis ceiling 0.95**; Priority Claim Protocol | 1476 |
| §9 Integration (PDE, EAE, FSVE, STP, CAL, House Constitution, SBUP) · §10 self-application roadmap + first-real-run mandate | | 1836 · 2000 |
| §11 **NBP-RMF-01…21** (falsifiable claims, all `[S]`) · §12 FORGE gate + certification record · §13 history · §14 declared limitations 14.1–14.13 · §15 appendices A–D · §16 integrity seal | | 2082 · 2253 · 2317 · 2380 · 2506 · 2694 |

**Relevance to this package.** It is not a code-testing framework, but it is the clearest worked example in the library of ideas the package wants:
- an **append-only, hash-chained, canonically serialised ledger** (JSONL, `json.dumps(sort_keys=True, separators=(',',':'))`, UTF-8) — stricter than the manifest's current serialisation and a model for the planned risk/failure-code ledger;
- **status vocabulary that refuses to overclaim** (`SURVIVOR` vs proven; a **confidence ceiling below 1.0**; mandatory consumer-guidance text) — compare the package's ALLOW/WARN/BLOCK;
- **expiry of certifications** (`SURVIVOR_STALE`) — compare SB's `Valid-until`;
- a **run-quality score (ERQS)** combining coverage, survival, stability — a template for a package-level run score;
- a "first real run before further theory" **empirical-milestone rule** (§10.1) — the architect's own warning against specification without execution.

**Standalone status (see `../FRAMEWORK-TASKS.md`).** ✗ S1 (six framework dependencies — STP/sovereign-trace, FSVE, PDE, EAE, CAL, SBUP — plus the AION House Constitution v1.3), ✗ S3 (STP sealing and FSVE scoring are inside the constitutional layer, not optional), ✔ S2 for its **own history** (explicit "no references to v0.5"), ✔ S4 (own version history; seal procedure; integrity seal still `PROVISIONAL`), ~ S7 (registry and map formats are explicit schemas), ✔ S8. Several features are specified but **not implemented** (symbolic verification stub, `rmf_net_builder`, `rmf_equivalence`, self-application scanner, `rmf_massey_extract`) and the architect's own §10.1 notes **no real enumeration run has ever been made**.

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks--math)

</div>
