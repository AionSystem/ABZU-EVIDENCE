---
title: "aionsystem-test — AI-powered test suite magnifier and amplifier"
doc_type: readme
scope: repo
status: living
version: 1.4.0
updated: 2026-12-13
tags: [readme, python-package, cli, llm, testing, pypi-freshness, compliance-gates, sealed-manifest]
related: [STRUCTURE.md, SUMMARIES.md, TASKS.md, CHANGELOG.md, frameworks/README.md]
---

# aionsystem-test

**AI‑powered test suite magnifier and amplifier**  
Sandboxed safety · Stage‑aware discovery · PyPI freshness gate · Compliance gates (CAL · FA · FSVE · PDE · FORGE) with a sealed manifest

`aionsystem-test` helps you find missing testing tools and generate new tests using a local LLM (Ollama, vLLM, etc.). It focuses on **high‑impact testing stages** (FlagShip, Integrity, Security, Survivability, Cleanliness) while also discovering *diamonds in the rough* – lesser‑known but well‑maintained PyPI packages – thanks to a built‑in freshness check that rejects stale libraries.

## Features

- **Magnify** – scans your existing tests, asks an LLM for missing packages, checks their last release date, and installs them after user confirmation.
- **Amplify** – generates new tests in a temporary virtual environment, runs pytest, and automatically fixes failing tests until they pass a threshold.
- **Sandboxed test generation** – never pollutes your host environment.
- **Dry‑run** – preview every change before applying it.
- **Stage taxonomy** – ensures you first cover the five foundational testing categories.

## Installation

```bash
git clone https://github.com/AionSystem/aionsystem-test
cd aionsystem-test
pip install -e .            # runtime
pip install -e ".[dev]"     # + test tooling
```

## Configuration

All settings can be set via environment variables (CLI flags override them).

| Variable | Default | Description |
|---|---|---|
| `AIONSYSTEM_LLM_URL` | `http://localhost:11434/v1/chat/completions` | OpenAI‑compatible endpoint (Ollama) |
| `AIONSYSTEM_LLM_MODEL` | `qwen2.5-coder:7b` | Model name |
| `AIONSYSTEM_LLM_API_KEY` | (none) | Required for cloud endpoints |
| `AIONSYSTEM_MAX_RETRIES` | `3` | Amplify retry attempts |
| `AIONSYSTEM_PASS_THRESHOLD` | `0.95` | Fraction of tests that must pass |
| `AIONSYSTEM_MAX_PACKAGE_AGE_DAYS` | `365` | Maximum age of a package (days) to be considered fresh |
| `AIONSYSTEM_PYPI_CACHE_TTL` | `86400` | Cache TTL for PyPI metadata (seconds) |
| `AIONSYSTEM_ENABLE_DIAMOND_HUNT` | `true` | Whether to suggest non‑stage packages |
| `AIONSYSTEM_CAL_COMPLIANCE` / `AIONSYSTEM_FA_COMPLIANCE` | `false` | Run the CAL / FA gates on generated tests |
| `AIONSYSTEM_CAL_TIER` / `AIONSYSTEM_FA_TIER` | `HIGH` | `SOVEREIGN` · `HIGH` · `MEDIUM` · `LOW` |
| `AIONSYSTEM_BLOCK_ON_CRITICAL` | `true` | A CRITICAL finding blocks (CGP `BLOCK`); `false` escalates to human review |
| `AIONSYSTEM_PYPI_FRAGILITY_MODE` | `CONDITIONAL` | `STRICT` · `CONDITIONAL` · `PERMISSIVE` handling of unreachable PyPI lookups |
| `AIONSYSTEM_MANIFEST_DIR` | `.` | Where `compliance_manifest.json` is written |
| `AIONSYSTEM_JSON_OUTPUT` | `false` | stdout = pure JSON; human text goes to stderr |

Invalid values (e.g. `AIONSYSTEM_CAL_TIER=ULTRA`) raise `ValueError` immediately.

## Usage

```bash
# Preview missing packages
aionsystem-test magnify --test-dir tests --dry-run

# Install recommended fresh packages
aionsystem-test magnify --test-dir tests

# Preview generated tests
aionsystem-test amplify --target src --test-dir tests --num 150 --dry-run

# Generate and calibrate tests (sandboxed), run the CAL + FA gates, machine-readable result
aionsystem-test amplify --target src --test-dir tests --num 200 --threshold 0.90 \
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

## Documentation map

| Document | Purpose |
|---|---|
| [`STRUCTURE.md`](STRUCTURE.md) | Repo map: facts, tree, import graph, test categories, framework domains |
| [`SUMMARIES.md`](SUMMARIES.md) | What every file is about |
| [`TASKS.md`](TASKS.md) | Living task list and north star |
| [`CHANGELOG.md`](CHANGELOG.md) | Release notes and repo work log |
| [`frameworks/README.md`](frameworks/README.md) | Index of the specification library (verbatim specs plus guides) |
| [`frameworks/FRAMEWORK-TASKS.md`](frameworks/FRAMEWORK-TASKS.md) | Spec work list, standalone audit, discrepancies, owner questions |

Every Markdown guide carries YAML front matter (`title`, `doc_type`, `scope`, `status`, `updated`, `tags`, `related`) so tools and LLMs can filter documents without reading them.
