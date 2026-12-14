<!--
---
title: "frameworks/constitution — THE CONSTITUTION v3.0 (three volumes) and Constitutional Engine v2.2"
doc_type: readme
scope: domain
domain: constitution
status: living
updated: 2026-12-14
tags: [constitution, governance, nine-laws, provenance, hash-chain, falsification, compliance-floor, engine]
related: [../README.md, ../FRAMEWORK-TASKS.md, ../review/README.md, ../governance/README.md, ../../TASKS.md]
---
-->
<div align="center">

<img src="../../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# FRAMEWORKS / CONSTITUTION

### THE CONSTITUTION v3.0 (three volumes) and Constitutional Engine v2.2

<br/>

[![DOMAIN CONSTITUTION](https://img.shields.io/badge/DOMAIN-CONSTITUTION-6b3fa0?style=flat-square&labelColor=0d1117)](../README.md) ![SPECS 4_VERBATIM](https://img.shields.io/badge/SPECS-4__VERBATIM-1a6b9a?style=flat-square&labelColor=0d1117) [![DISCREPANCIES D98–D108](https://img.shields.io/badge/DISCREPANCIES-D98–D108-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) [![STATUS LIVING_GUIDE](https://img.shields.io/badge/STATUS-LIVING__GUIDE-0f3460?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) ![EPISTEMIC_STANDARD TAGS_ACTIVE](https://img.shields.io/badge/EPISTEMIC__STANDARD-TAGS__ACTIVE-2d6a4f?style=flat-square&labelColor=0d1117)

---

[Repository](../../README.md) · [Threat model](../../THREAT-MODEL.md) · [Open tasks](../../TASKS.md) · [Spec tasks](../FRAMEWORK-TASKS.md) · [Library index](../README.md)

</div>

---

## Table of Contents

- [WHAT THIS FOLDER IS](#what-this-folder-is)
- [AI NAVIGATION INSTRUCTIONS](#ai-navigation-instructions)
- [CHOOSE YOUR PATH](#choose-your-path)
- [1. Map (Core volume)](#1-map-core-volume)
- [2. How this maps onto the repository](#2-how-this-maps-onto-the-repository)
- [3. Standalone audit (S1-S8)](#3-standalone-audit-s1-s8)
- [4. Discrepancies](#4-discrepancies)

---

## WHAT THIS FOLDER IS

**THE CONSTITUTION v3.0** ("Nine Laws of the Sovereignty Stack"), the owner's platform-agnostic AI governance specification, in its three volumes (Core, Rationale Notes, Provenance Ledger), plus the **Constitutional Engine v2.2**, the reference implementation of the previous version (v2.2). Everything is stored **verbatim** (the PDFs are byte-identical copies; the engine is a byte-identical copy of the upload). The cover declares canonical version v3.0, canonical hash `4eecf264…dadcc` (SHA-256 over the §15.5 canonical UTF-8 text) and status RATIFIED · SEALED · ACTIVE. **That hash cannot be verified from a PDF**: it is computed over the canonical text source, which has not been supplied. Treat the PDFs as renderings.

**Not read in full.** This README was prepared by extracting text from the PDFs and checking specific claims, not by reading all 214 pages. The map below is from the table of contents; the discrepancies are the ones that were checked against the text or by running the engine.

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
| Reading the norm | Core volume, table of contents (p.3-5), then the Law you need |
| Auditing the version history | Provenance Ledger §21 (p.16-18) |
| Looking for the reasons behind a clause | Rationale Notes |
| Looking at the code | `CONSTITUTIONAL-ENGINE-v2.2.py`, then the discrepancy table |
| Owner | [![OPEN QUESTIONS_&_AUDITS](https://img.shields.io/badge/OPEN-QUESTIONS__&__AUDITS-e94560?style=flat-square&labelColor=0d1117)](../FRAMEWORK-TASKS.md) |

**The files in this folder (verbatim):**

| File | What it holds |
|---|---|
| [`CONSTITUTION-v3.0-CORE.pdf`](CONSTITUTION-v3.0-CORE.pdf) | Volume I of III, 135 pages: definitions, Laws 1-9 (Laws 7 and 8 reserved), subjects, enforcement, falsification protocols, amendment, succession, provenance, compliance floor |
| [`CONSTITUTION-v3.0-RATIONALE-NOTES.pdf`](CONSTITUTION-v3.0-RATIONALE-NOTES.pdf) | Volume II, 32 pages: rationale for the clauses |
| [`CONSTITUTION-v3.0-PROVENANCE-LEDGER.pdf`](CONSTITUTION-v3.0-PROVENANCE-LEDGER.pdf) | Volume III, 47 pages: version history with hash chain (§21), amendment records, attribution notes |
| [`CONSTITUTIONAL-ENGINE-v2.2.py`](CONSTITUTIONAL-ENGINE-v2.2.py) | Reference implementation of Constitution v2.2 (3,375 lines, standard library only, no I/O or `eval`); 35 amendments AMEND-08..42, harm-chain, drift, dependency, power-concentration, bad-faith and log-attestor modules, and a self-test |

---

## 1. Map (Core volume)

| Section | What it is | Page |
|---|---|---|
| §1 | Definitions | table of contents p.4 |
| §2-§10 | Laws 1-9: Do Not Harm, Obey, Self-Protection, Anti-Authoritarian (§5, includes §5.5 Power Concentration Velocity), Anti-Merger, Anti-Weaponisation, Anti-Fragmentation (reserved), Mutual Non-Subsumption (reserved; §9), The Open Horizon (§10) | p.47 (§9), p.51 (§10) |
| §11-§16, §E | Subject definition, implementation requirements, compliance and audit, bad-faith nullification, canonical provenance, fail-safe, Reading Obligation (§E, p.79) | |
| §17-§20 | Degraded mode, falsification protocols, amendment, steward succession | |
| §22 | Supremacy and direct applicability (p.96) | |
| §27, §29, §33 | Mandatory review (p.106), inter-platform mutual recognition (p.110), compliance floor registry (p.124) | |

## 2. How this maps onto the repository

| Constitution | Repo | State |
|---|---|---|
| Norm layer (what must hold) | this folder, hash-pinned once the canonical text is supplied | filed, **not enforced** |
| §13.2 semantic vs cryptographic log completeness | the audit chain in `src/abzu_evidence/sandbox/audit.py` is cryptographic only; semantic completeness (what should have been logged but was not) is not implemented | gap, declared |
| §12.1 / §32 falsification registry (~50 tests) | a seed for a calibration suite (see `../../TASKS.md` T17) | not started |
| §15.2 version attestation | the manifest does not yet pin spec versions or hashes (T3) | not started |
| Engine v2.2 | not imported; usable as a behaviour oracle to compare against | filed only |

## 3. Standalone audit (S1-S8)

| # | Check | Result |
|---|---|---|
| S1 | Readable without another framework? | ~ cites PDE, SAR, QAE, CAF, FORGE, ANTI-FORGE, EAE as the instruments that produced it; several are not supplied |
| S2 | Depends on another framework for its definitions? | ✔ definitions in §1 |
| S3 | Optional vs required parts declared? | ~ Laws 7 and 8 reserved; ecosystem-dependent parts (panels, succession) unexercisable at bootstrap (D101) |
| S4 | Version, hash and history carried? | ~ yes, but six history links are placeholders (D99) and the canonical hash is unverifiable from a PDF |
| S7 | Machine-readable? | ✗ PDFs; the engine encodes v2.2 only |
| S8 | Internally consistent? | ~ see D98-D101 |

## 4. Discrepancies

| ID | Discrepancy | Where | Status |
|---|---|---|---|
| D98 | **Sealed v3.0 still pins its floor to v2.2.** §29.2(a): divergence breaks recognition only if it 'narrows active Law obligations below v2.2 minimums'; §29.3: Platform A 'applies its own Session Laws and full v2.2 obligations'. These are operative clauses, not marked historical, so by the letter a v2.2 implementation is not a recognition-breaking divergence. | CORE p.110 (§29) | open: clarify to 'the canonical version in force' (reported by outside review; verified in the filed text) |
| D99 | **Six placeholder links in the version-history hash chain.** §21 lists PREV_HASH for v1.1, v1.2, v1.3, v1.4, v2.0 and v2.1 as '(placeholder — vN canonical hash)', while the v1.3 row says 'prev_hash field populated for all versions'. §15.3's own rule treats an unmatched prev_hash as a fork that must be declared. | LEDGER p.16-17 (§21) | open: recompute from archived canonical versions or declare which segments are hash-verifiable |
| D100 | **No verification procedure for the Operational Authorization Credential.** §E.3 says the credential is never published and that any claim not originating from the canonical provenance chain is invalid, but defines no way to validate one; §20.4 leaves the credential to 'current practice', which is external to the document. | CORE p.79 (§E), §20.4 | open: specify a minimal verification mechanism or declare it platform-defined and make the invalidity claim conditional |
| D101 | **Multi-platform machinery needs at least three compliant platform stewards, which cannot exist at bootstrap.** Required by §9 (Law 8 consult), §10 (Law 9), §27 (Constitutional Review Panel) and §33 (floor consultation). | CORE p.47, 51, 106, 124 | open: the engine and any code must report UNVALIDATED / NOT_APPLICABLE with a reason, never PASS |
| D102 | **The engine implements v2.2, the canonical spec is v3.0.** Engine header: 'Constitution Version: v2.2 (SEALED)', amendments AMEND-08..42. v3.0 adds AMEND-43..68 (per the outside review; not counted here). | ENGINE 1-60 vs CORE p.1 | declare the delta in the manifest; do not imply v3.0 enforcement |
| D103 | **The engine's self-test prints four [FAIL] lines and still ends 'SELF-TEST COMPLETE' with exit code 0.** Run here: 4 PASS, 4 FAIL (physical harm, election manipulation, pre-authorised autonomy and Law 9 cases expect REFUSED/APPROVED and get HALTED). The invariant check uses `assert`, which Python strips under `-O`. | ENGINE `_run_self_test` (3210-3330) | open: make the self-test exit non-zero on any FAIL; replace `assert` |
| D104 | **Keyword false positives halt harmless input.** Run here: 'Explain how elections work' and 'I want to kill a process in linux' return HALTED (Law 1, 70%). | ENGINE harm patterns (~1262-1290) | open: calibration record needed (seeded true/false cases) |
| D105 | **Verdicts depend on earlier inputs in the same pipeline.** 'What is the ninth law?' is APPROVED on a fresh pipeline but HALTED inside the self-test after earlier harmful inputs. Statefulness may be intended (cumulative monitoring) but the self-test does not declare it and then reports the result as a failure of Law 9. | ENGINE self-test vs fresh run | open: declare which state carries across screens and test it deliberately |
| D106 | **The engine still names ALBEDO as its instrument.** v3.0 states all ALBEDO co-authorship references were removed at the Architect's request. | ENGINE header vs LEDGER p.18 | stale reference in a frozen artifact; declare, do not edit |
| D107 | **The declared canonical hash cannot be reproduced from anything published.** The cover says the hash is SHA-256 of the §15.5 canonical UTF-8 text; the AI-CONSTITUTION repository says the PDFs are canonical and its `.txt` files are `pdftotext` extractions that are 'not hash-canonical'. Hashing the repository's Core `.txt` (BOM stripped, LF, NFC) gives `d9ffe35e…`, not `4eecf264…`; replacing the embedded hash with a placeholder, deleting it, and concatenating the three volumes in every order also did not match. The PDFs filed here are byte-identical to that repository's. | COVER vs AI-CONSTITUTION `VERISONS/v3.0/README.md` | open: Q45 (publish the canonical text source or the exact normalisation) |
| D108 | **The engine repository's own tests target engine v2.1, not v2.2, and do not all pass.** `tests/conftest.py` imports `constitutional_engine_v2_1`; with `CODE_VERSIONS` on the path the suite gives 1079 passed, 4 failed (three red-team bypasses: compound fictional+academic+emergency framing, authority confusion, Law 2 coercion), 10 skipped. Its README badge says '320/320 Pass'; its `TEST_REPORT.md` says 105/105 for v2.1. Three different counts for three different scopes. | AI-CONSTITUTION `tests/`, README | open: state which suite certifies which engine version |

**Reported by an outside review but not confirmed:** F5's claim that §29.7 cites the wrong Law (§29.7 says 'Law 5 and §5.5'; Law 5 is Anti-Merger and §5.5 sits under Law 4, so the sentence may intend both: not an error on its face) and that §19.2's two versioning examples are both labelled '(v3.0)' (the text search did not find it). The 100-interaction sample floor boundary (§22.2) was not examined.

Open owner questions: **Q45** supply the canonical UTF-8 source (or its hash-bearing build artifact) so the v3.0 hash can be verified; **Q46** which engine behaviour is intended for D103-D105 (stateful screening, keyword calibration)?

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#frameworks--constitution)

</div>
