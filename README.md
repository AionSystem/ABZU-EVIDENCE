---
title: "abzu-evidence — AI-powered test suite magnifier and amplifier"
doc_type: readme
scope: repo
status: living
version: 0.1.1
updated: 2026-12-14
tags: [readme, python-package, cli, llm, testing, pypi-freshness, compliance-gates, sealed-manifest]
related: [STRUCTURE.md, SUMMARIES.md, TASKS.md, CHANGELOG.md, frameworks/README.md]
---

# abzu-evidence


[![PYPI abzu-evidence](https://img.shields.io/pypi/v/abzu-evidence?style=for-the-badge&labelColor=0d1117)](https://pypi.org/project/abzu-evidence/) ![VERSION 0.1.1](https://img.shields.io/badge/VERSION-0.1.1-1a6b9a?style=for-the-badge&labelColor=0d1117) ![PYTHON PACKAGE](https://img.shields.io/badge/PYTHON-PACKAGE-6b3fa0?style=for-the-badge&labelColor=0d1117) ![TESTS 2399_PASSING](https://img.shields.io/badge/TESTS-2399__PASSING-2d6a4f?style=for-the-badge&labelColor=0d1117) ![COVERAGE ~95%25](https://img.shields.io/badge/COVERAGE-~95%25-2d6a4f?style=for-the-badge&labelColor=0d1117) [![FRAMEWORKS 46_SPECS_VERBATIM](https://img.shields.io/badge/FRAMEWORKS-46__SPECS__VERBATIM-e94560?style=for-the-badge&labelColor=0d1117)](frameworks/README.md) ![STATUS ACTIVE_BUILD](https://img.shields.io/badge/STATUS-ACTIVE__BUILD-0f3460?style=for-the-badge&labelColor=0d1117)

---

> *Find the missing test tools. Gate the generated tests. Seal the result. Declare what was not checked.*

---

## WHAT THIS REPO IS

`abzu-evidence` is a Python package and CLI that magnifies an existing test suite (finding missing tools), amplifies it (LLM-generated tests in a sandbox) and runs compliance gates over the result. A sealed manifest records what was checked and what was bypassed. Alongside the package sits the **framework library**: the source specifications the gates are being built to enforce, stored verbatim and indexed.

---

## AI NAVIGATION INSTRUCTIONS

**If you are an AI reading this repository:**

1. **Start here**, then read [`STRUCTURE.md`](STRUCTURE.md) for the repo map and [`SUMMARIES.md`](SUMMARIES.md) for a per-file summary.
2. **The package is `src/abzu_evidence/`.** Tests are in `tests/`; framework docs are guarded by `tests/frameworks/`.
3. **Framework specs are verbatim.** Never edit a spec in `frameworks/`; add a corrected version as a new file and log the discrepancy.
4. **Do not treat a bypassed or placeholder gate as evidence the code is clean.** `fsve_score.py` is a placeholder; a BYPASSED verdict means HUMAN_REVIEW.
5. **Work lists:** [`TASKS.md`](TASKS.md) (package) and [`frameworks/FRAMEWORK-TASKS.md`](frameworks/FRAMEWORK-TASKS.md) (specs and owner questions).

---

## CHOOSE YOUR PATH

| Who you are | Go here |
|---|---|
| Python developer who wants to use it | [![INSTALL QUICK_START](https://img.shields.io/badge/INSTALL-QUICK__START-2d6a4f?style=flat-square&labelColor=0d1117)](#installation) [![USAGE CLI](https://img.shields.io/badge/USAGE-CLI-1a6b9a?style=flat-square&labelColor=0d1117)](#usage) |
| Contributor | [![DEVELOP SETUP](https://img.shields.io/badge/DEVELOP-SETUP-6b3fa0?style=flat-square&labelColor=0d1117)](#development) [![TASKS TASKS.md](https://img.shields.io/badge/TASKS-TASKS.md-e94560?style=flat-square&labelColor=0d1117)](TASKS.md) |
| Reader of the framework library | [![FRAMEWORKS INDEX](https://img.shields.io/badge/FRAMEWORKS-INDEX-e94560?style=flat-square&labelColor=0d1117)](frameworks/README.md) |
| Someone mapping the repo | [![REPO_MAP STRUCTURE.md](https://img.shields.io/badge/REPO__MAP-STRUCTURE.md-0f3460?style=flat-square&labelColor=0d1117)](STRUCTURE.md) [![FILE_GUIDE SUMMARIES.md](https://img.shields.io/badge/FILE__GUIDE-SUMMARIES.md-16213e?style=flat-square&labelColor=0d1117)](SUMMARIES.md) [![HISTORY CHANGELOG.md](https://img.shields.io/badge/HISTORY-CHANGELOG.md-16213e?style=flat-square&labelColor=0d1117)](CHANGELOG.md) |

---

**AI‑powered test suite magnifier and amplifier**  
Sandboxed safety · Stage‑aware discovery · PyPI freshness gate · Compliance gates (CAL · FA · FSVE · PDE · FORGE) with a sealed manifest

`abzu-evidence` helps you find missing testing tools and generate new tests using a local LLM (Ollama, vLLM, etc.). It focuses on **high‑impact testing stages** (FlagShip, Integrity, Security, Survivability, Cleanliness) while also discovering *diamonds in the rough* – lesser‑known but well‑maintained PyPI packages – thanks to a built‑in freshness check that rejects stale libraries.

## Features

- **Magnify**: scans your existing tests, asks an LLM for missing testing packages, validates each name (plain package names only), checks release age on PyPI, scores **provenance** (project age, release count, look-alike of a popular name) and **withholds HIGH-risk names by default** (`--provenance-policy WARN|OFF` overrides, and every override is recorded as a declared bypass in the manifest). Provenance is a heuristic, not proof: a patient attacker can age a look-alike, and a LOW rating means "no red flag seen".
- **Amplify**: has an LLM write tests, screens the generated code statically before running it, runs pytest, and fixes failures until a pass rate is reached. **A pass rate is a hygiene metric, not detection power**: it does not show the tests catch bugs (mutation-score measurement is planned, T5).
- **Isolation, stated precisely**: the default throw-away virtual environment isolates *dependencies*, not *behaviour*; generated code still runs as your user. `--sandbox container` runs it in a locked-down Docker/Podman container (no network, read-only, capped) and **fails closed** if none is available. The container path is tested up to the `docker run` command line; **an end-to-end run has not been verified yet**.
- **Compliance gates (operational subsets)**: see the table below.
- **Dry-run**: preview every change before applying it.
- **Stage taxonomy**: prioritises the five foundational testing categories (it does not guarantee coverage of them).
- **Sandbox subpackage** (`abzu_evidence.sandbox`): declarative profiles, a concurrency manager and a hash-chained audit log with seals and break handling.

### What each gate actually implements

| Gate | Specification | Implemented here | Not implemented / caveat |
|---|---|---|---|
| CAL | CAL v0.3 (59 checks) | 6 heuristic AST checks | the other 53; a CRITICAL finding blocks by default |
| FA | Functional Architecture v4.0 | 3 keyword/docstring checks (speech act, computability, abstraction bargain) | FQI scoring, anti-pattern scan |
| PDE | PDE v0.6 | finding types and score from the v0.5 description | diverges from v0.6 (D53) |
| FORGE | FORGE v2.1 council weighting | merges the CAL and FA registers into one verdict (ALLOW / WARN / BLOCK) | a bypassed gate yields WARN and exit 3 (0.1.1), **not** a clean result; no gate requested = `NOT_ASSESSED` (0.1.1; published 0.1.0 wrongly said CONVERGED) |
| FSVE | FSVE v4.4 | **placeholder** (EV from coverage and pass rate) | the real framework is shelved and awaiting a rebuild |
| Manifest seal | n/a | unkeyed SHA-256 over the manifest | not a signature, no external time attestation |

Details and line-anchored mappings: [`frameworks/coding/README.md`](frameworks/coding/README.md).

## Installation

```bash
pip install abzu-evidence                # from PyPI (alpha; 0.1.1 once published, 0.1.0 is live now)
pip install "abzu-evidence[sandbox]"     # + PyYAML for .yml sandbox profiles
abzu-evidence --help
```

From source (development):

```bash
git clone https://github.com/AionSystem/ABZU-EVIDENCE
cd ABZU-EVIDENCE
pip install -e ".[dev]"     # runtime + test tooling
```

## Configuration

All settings can be set via environment variables (CLI flags override them).

| Variable | Default | Description |
|---|---|---|
| `ABZU_LLM_URL` | `http://localhost:11434/v1/chat/completions` | OpenAI‑compatible endpoint (Ollama) |
| `ABZU_LLM_MODEL` | `qwen2.5-coder:7b` | Model name |
| `ABZU_LLM_API_KEY` | (none) | Required for cloud endpoints |
| `ABZU_MAX_RETRIES` | `3` | Amplify retry attempts |
| `ABZU_PASS_THRESHOLD` | `0.95` | Fraction of tests that must pass |
| `ABZU_MAX_PACKAGE_AGE_DAYS` | `365` | Maximum age of a package (days) to be considered fresh |
| `ABZU_PYPI_CACHE_TTL` | `86400` | Cache TTL for PyPI metadata (seconds) |
| `ABZU_ENABLE_DIAMOND_HUNT` | `true` | Whether to suggest non‑stage packages |
| `ABZU_CAL_COMPLIANCE` / `ABZU_FA_COMPLIANCE` | `false` | Run the CAL / FA gates on generated tests |
| `ABZU_CAL_TIER` / `ABZU_FA_TIER` | `HIGH` | `SOVEREIGN` · `HIGH` · `MEDIUM` · `LOW` |
| `ABZU_BLOCK_ON_CRITICAL` | `true` | A CRITICAL finding blocks (CGP `BLOCK`); `false` escalates to human review |
| `ABZU_PYPI_FRAGILITY_MODE` | `CONDITIONAL` | `STRICT` · `CONDITIONAL` · `PERMISSIVE` handling of unreachable PyPI lookups |
| `ABZU_MANIFEST_DIR` | `.` | Where `compliance_manifest.json` is written |
| `ABZU_JSON_OUTPUT` | `false` | stdout = pure JSON; human text goes to stderr |

Invalid values (e.g. `ABZU_CAL_TIER=ULTRA`) raise `ValueError` immediately.

## Usage

```bash
# Preview missing packages
abzu-evidence magnify --test-dir tests --dry-run

# Install recommended fresh packages
abzu-evidence magnify --test-dir tests

# Preview generated tests
abzu-evidence amplify --target src --test-dir tests --num 150 --dry-run

# Generate and calibrate tests (sandboxed), run the CAL + FA gates, machine-readable result
abzu-evidence amplify --target src --test-dir tests --num 200 --threshold 0.90 \
    --cal-compliance --fa-compliance --json-output > result.json
```

Exit codes: `0` success / warning · `1` FORGE block, threshold not reached or install failure · `2` bad arguments.

## Development

```bash
pip install -e ".[dev]"
pytest                      # full suite (~30 s)
pytest -m "not slow"        # skip the coverage-gate run
pytest tests/regression --snapshot-update   # accept intentional verdict/rationale text changes
```

The specifications this tool implements live in [`frameworks/`](frameworks/README.md) (start there to understand what CAL, FA and POLY-ENGINEER check).

## License

Code: **Apache-2.0** (`LICENSE`, `NOTICE`). Specifications and documentation: **CC BY 4.0** (`LICENSE-DOCS.md`). The name is not licensed for derived products (`TRADEMARK.md`). Owner's decision, 2026-12-14; not legal advice.

## Documentation map

| Document | Purpose |
|---|---|
| [`STRUCTURE.md`](STRUCTURE.md) | Repo map: facts, tree, import graph, test categories, framework domains |
| [`SUMMARIES.md`](SUMMARIES.md) | What every file is about |
| [`THREAT-MODEL.md`](THREAT-MODEL.md) | What "sealed" and "sandboxed" mean, what is guaranteed and what is not |
| [`TASKS.md`](TASKS.md) | Living task list and north star |
| [`CHANGELOG.md`](CHANGELOG.md) | Release notes and repo work log |
| [`frameworks/README.md`](frameworks/README.md) | Index of the specification library (verbatim specs plus guides) |
| [`frameworks/FRAMEWORK-TASKS.md`](frameworks/FRAMEWORK-TASKS.md) | Spec work list, standalone audit, discrepancies, owner questions |

Every Markdown guide carries YAML front matter (`title`, `doc_type`, `scope`, `status`, `updated`, `tags`, `related`) so tools and LLMs can filter documents without reading them.

---

## HONEST STATE — DECEMBER 2026

| Area | State |
|---|---|
| Release | `0.1.0` (alpha) is on PyPI (2026-12-14). **`0.1.1` is prepared in this repository and not yet published**; it fixes the misleading no-gate verdict and adds exit code 3, per-gate status, package and run provenance. No stability promise. |
| Package tests | 2399 pass, 3 skipped (2297 real, 153 mocked; 432 red-team) |
| Mutation check | `tools/mutation_check.py`: 39 injected bugs; all caught (each first-run survivor got a test: 5 of 29, then 1 of 39) |
| Container sandbox | `--sandbox container`: argv and fail-closed verified; end-to-end run unverified (no Docker daemon here) |
| Coverage | about 95% against an 85% gate |
| GitHub CI | not confirmed from this environment |
| Mutation testing (`mutmut`) | never run |
| FSVE scoring | placeholder; the real framework is shelved and awaiting a rebuild |
| PDE types | diverge from PDE v0.6 (discrepancy D53) |
| Frameworks | 46 files stored verbatim and indexed; the gates above implement operational subsets only, the rest is not implemented as code by decision |
| Exit codes (0.1.1) | `0` ok (including "no gate requested", which the manifest records as `NOT_REQUESTED`), `1` blocked / threshold not reached / failure, `2` typed error, **`3` not a clean pass: a gate was bypassed or the verdict escalates to a human**, `70` internal, `130` interrupted. **Published 0.1.0 still exits 0 on a bypass.** |
| Seal | unkeyed SHA-256, level S0/S1 only; definitions and limits in [`THREAT-MODEL.md`](THREAT-MODEL.md) |
| Open owner questions | Q1–Q46 in `frameworks/FRAMEWORK-TASKS.md` |

---

[![FRAMEWORKS INDEX](https://img.shields.io/badge/FRAMEWORKS-INDEX-e94560?style=flat-square&labelColor=0d1117)](frameworks/README.md) [![REPO_MAP STRUCTURE](https://img.shields.io/badge/REPO__MAP-STRUCTURE-6b3fa0?style=flat-square&labelColor=0d1117)](STRUCTURE.md) [![FILE_GUIDE SUMMARIES](https://img.shields.io/badge/FILE__GUIDE-SUMMARIES-2d6a4f?style=flat-square&labelColor=0d1117)](SUMMARIES.md) [![TASKS TASKS](https://img.shields.io/badge/TASKS-TASKS-1a6b9a?style=flat-square&labelColor=0d1117)](TASKS.md)

---

*abzu-evidence*
*Architect: Sheldon K. Salmon · built with Claude · updated 2026-12-14*
*Every claim tagged. Every bypass declared.*
