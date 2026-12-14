---
title: "STRUCTURE — abzu-evidence repository map"
doc_type: structure
scope: repo
status: living
version: 0.1.1
updated: 2026-12-13
branch: claude/gracious-brahmagupta-a58w52
tags: [repo-map, navigation, structure, abzu-evidence, python-package, frameworks-library]
related: [README.md, SUMMARIES.md, TASKS.md, CHANGELOG.md, frameworks/README.md]
maintained_by: "hand / Claude — update whenever files are added, moved or removed"
---

# STRUCTURE — `abzu-evidence` repository map

> **Read this first** for the layout, then [`SUMMARIES.md`](SUMMARIES.md) for what each file *means*.
> Companions: [`TASKS.md`](TASKS.md) (work plan) · [`CHANGELOG.md`](CHANGELOG.md) (history) · [`frameworks/README.md`](frameworks/README.md) (spec library index).

## Contents

1. [Project facts](#1-project-facts)
2. [Directory tree](#2-directory-tree)
3. [Package import graph](#3-package-import-graph)
4. [Tests by category](#4-tests-by-category)
5. [Frameworks library by domain](#5-frameworks-library-by-domain)
6. [Known issues](#6-known-issues)

## 1. Project facts

| Field | Value |
|---|---|
| Project | `abzu-evidence` |
| Import package | `abzu_evidence` (src layout: `src/abzu_evidence`) |
| Declared version | `0.1.1` (`pyproject.toml`, `__init__.py`, manifest `engine_version`) |
| Python | `>=3.10` (CI: 3.10–3.13) |
| Entry point | `abzu-evidence` → `abzu_evidence.cli:main` |
| Licence | Apache-2.0 (code) · CC BY 4.0 (docs and specs) |
| Spec versions referenced by the code | CAL 0.3 · FA 4.0 · FSVE 4.3 (placeholder) · POLY-ENGINEER 2.2 · PDE 0.5 · FORGE 2.1 |

## 2. Directory tree

Comments are one-line purposes. Framework files are **verbatim, never edited**; guides live in each folder's `README.md`.

```text
  .gitignore
  LICENSE
  README.md                     # user-facing docs: features, install, env config, CLI usage
  CHANGELOG.md                  # release history (v1.4.0 / v1.3.0 / v1.2.0, the pre-publication lineage) + repo work log
  pyproject.toml                # build + metadata + console script
  pytest.ini                    # markers, asyncio auto, timeout 30, --strict-markers (coverage config lives in pyproject.toml)
  tox.ini                       # py310-312, extras=dev
  .github/workflows/ci.yml      # pytest on py3.10-3.13
  requirements.txt              # test/dev tool stack (pytest, hypothesis, mutmut, atheris, bandit...)
  STRUCTURE.md                  # this file (repo map)
  SUMMARIES.md                  # per-file summaries
  TASKS.md                      # living task list / roadmap

  frameworks/                   # SOURCE SPECIFICATIONS (verbatim, never edited) + READMEs for people/AI
    README.md                   # index of all frameworks, vocabulary, conventions, not-yet-supplied list
    FRAMEWORK-TASKS.md          # SPEC work list: standalone rule S1-S8, audit, CAL v0.4, FSVE rebuild, FA/POLY updates, owner questions Q1-Q40
    coding/                     # frameworks that govern code/function design
      README.md                 # what each coding framework does, checks catalogue, tiers, discrepancies D1-D13, mapping to src/, line-anchored reading guide
      PRAXIS-v0.7.md            # PRAXIS v0.7: root pre-build layer, FTT-1..14 (fullest text), Stage 3 dimension map
      CAL-v0.2.md               # CAL v0.2: only file with full text of FTT-CAL-01..10, FTT-ECI-01..10, 20-row Lens map
      CAL-v0.3.md               # CODE-AS-LANGUAGE v0.3 (59 FTT checks; 34 only by reference)
      FUNCTIONAL-ARCHITECTURE-v4.0.md   # FA v4.0 (function taxonomy, FQI, anti-patterns, Pre-Check)
      POLY-ENGINEER-v2.2.md     # orchestrator applying CAL+FA as compliance gates
    scoring/                    # scoring / validity / assessment frameworks
      README.md                 # SB vs FSVE comparison, per-file guides, mapping to src/, discrepancies D14-D19
      SCORING-BEDROCK-v0.6.md   # replaces FSVE: subject/scale/purpose, 3 checks, Score object schema, 9 consequence classes
      USR-v1.0.md               # reasoning-quality assessment rubric (6 dimensions)
      FSVE-v4.4.md              # SHELVED epistemic state-machine engine (13 axes)
      FSVE-EXTENSIONS-v2.0.md   # SHELVED companion to FSVE v4.2
    math/
      README.md
      RMF-v0.6.md               # Ramanujan-McCulloch Framework (continued-fraction identity discovery)
    foundations/                # grammars other specs are built on
      README.md                 # SG guide, reading depth, discrepancies D67-D70
      STRUCTURAL-GRAMMAR-v1.0.md  # SG: tags+rungs, 6 plan primitives, 26 read markers, Collapse Test, Invariant-Testing
    diagnostics/                # risk, failure and review-gate frameworks (PDE = schema behind pde_types.py)
      README.md                 # guides, mapping to src/, discrepancies D53-D66
      PDE-v0.6.md               # Pellucid Diagnostic Engine: 12 domains x 5 variants x 2 channels, substrate-honest scoring
      MPTE-v1.2.md              # Meta-PDE Taxonomy Extension: faults in PDE's own output
      PCE-v0.1.md               # Pellucid Cascade Engine: low-frequency failure paths, fight-or-flight nodes
      OCTOPUS-v1.3.md           # seam-finding red team: five stages, six shapes
      PLIMSOLL-v1.1.0.md        # disposition ceiling/floor, severity bright lines, R-codes, three-role gate
    review/                     # document-review frameworks (not code)
      README.md                 # guides for all review specs, mapping to src/, discrepancies D20-D31, D32-D42, D43-D52, D71-D78
      TEF-v0.3.md               # Evidential Framework: claim source-tagging, fracture detector
      PKPF-v0.6.md              # Plankton's Krabby Patty Formula: review-coverage tracking, Harvest Block
      BEDROCK-RED-TEAM-PROTOCOL-v3.1.md   # six-check minimum-depth review block
      ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md  # seven-check adversarial review, EU AI Act demonstration
      RESEARCH-v3.1.md          # empirical grounding engine: countable confidence formula, evidence stream
      WHY-PROTOCOL-v0.4.md      # recursive descent: five floors + NO_FLOOR, Efficient vs Final cause split
      LEGAL-v3.1.md             # 15 legal-doctrine attack methods, Claim-ID consolidation
      UAIRF-v1.1.md             # what must hold, where, why; property records, result statuses
      KEYSTONE-DESCENT-v1.6.pdf # least-supported-assumption descent, terminal states T0-T5 (PDF)
    governance/                 # how artifacts are built/versioned/signed off
      README.md
      SBUP-v1.1.0.md            # Sovereign Build & Update Protocol (supersedes VUP v1.0, SBD v1.0)
      BUILD-PROTOCOL-v1.0.md    # session governance: purpose + tau, 3-round cap (supersedes PROTOCOL v3.3)
    prompts/                    # prompt / prose-transformation frameworks
      README.md
      LUDIC-v5.1.md             # divergent-idea pipeline (expand, prune, refract, tag, harvest)
      DUAL-HELIX-v2.0.md        # VELA/TOPOS/VELA-C prompt wrapper
      BEDROCK-PROMPTING-PROTOCOL-v1.0.md  # six LLM failure modes + 7-line directive block
      CURRENT-RIDER-PROTOCOL-v3.1.md      # identity-framed delivery of the Bedrock directives
    sandbox/                    # AION_SANDBOX design, ported to src/abzu_evidence/sandbox/
      README.md
      AION-SANDBOX-PART-1-STRUCTURAL-READ.md
      AION-SANDBOX-PART-2-ARCHITECTURE.md
      AION-SANDBOX-PART-3-POLICY-SCHEMA.md
      AION-SANDBOX-PART-4-AUDIT-CHAIN.md
      AION-SANDBOX-PART-5-LIFECYCLE.md
      AION-SANDBOX-PART-6-INTEGRATION.md
      AION-SANDBOX-PART-7-HONEST-STATE.md
      AION-SANDBOX-TREE.md
    constitution/               # THE CONSTITUTION v3.0 (3 PDFs) + Constitutional Engine v2.2
      README.md
      CONSTITUTION-v3.0-CORE.pdf
      CONSTITUTION-v3.0-RATIONALE-NOTES.pdf
      CONSTITUTION-v3.0-PROVENANCE-LEDGER.pdf
      CONSTITUTIONAL-ENGINE-v2.2.py
    verification/               # UVM verification methodology (invariants, mutation check, tool totality, oracle)
      README.md
      UNIVERSAL-VM-SPEC-v0.6.md
      UVM-v0.4.py
      UVM-MUTATION-CHECK.py

  src/abzu_evidence/          # the package (17 modules)
    __init__.py                 # version + framework version constants; NullHandler on package logger
    _validation.py              # require() -> ValueError (no asserts in the package)
    _text.py                    # strip_code_fence()
    cli.py                      # argparse CLI: magnify / amplify subcommands
    config.py                   # frozen Config dataclass, env-var driven
    magnify.py                  # scan tests -> ask LLM for missing tools -> PyPI freshness -> install
    amplify.py                  # LLM test generation in sandbox venv, pytest loop, gates, manifest
    stages.py                   # 5-stage testing taxonomy + coverage analysis
    scanner.py                  # AST scan of test dir for imports/coverage
    pypi_checker.py             # PyPI last-release lookup, freshness decay, cached
    llm.py                      # OpenAI-compatible LLM call -> typed LLMResult
    cal_gate.py                 # CAL v0.3 compliance gate (AST checks)
    fa_gate.py                  # FA v4.0 compliance gate (praxis metadata checks)
    pde_types.py                # PDE v0.5 finding / register types + PDES score
    forge_audit.py              # FORGE v2.1 cross-gate merge, dedupe, verdict
    fsve_score.py               # FSVE v4.3 sealed ScoreTensor
    manifest.py                 # sealed compliance_manifest.json writer
    safety_screen.py            # static AST screen for LLM-generated code, run before execution
    pkg_provenance.py           # is a suggested package plausibly the real one? (age of project, release count, look-alike names)
    run_provenance.py           # model, sampling, environment, config digest and spec pins recorded in the manifest
    data/spec_pins.json         # SHA-256 of the filed specification each gate cites (regenerate: tools/pin_specs.py)
    container.py                # optional Docker/Podman sandbox: hardened argv, fail-closed, no network
    sandbox/                    # subpackage: profiles V-1..V-12, registry, backends (container/process), concurrency,
                                #   hash-chained audit.py, canonical.py, lifecycle in sandbox.py, adapter_amplify.py, __main__ CLI

  tools/pin_specs.py            # regenerate / check data/spec_pins.json
  tools/mutation_check.py       # 39 injected bugs; exit 1 if any survives

  tests/                        # 79 test files in 18 categories
    helpers.py                  # build_finding/build_register wrappers with test defaults
    conftest.py                 # shared fixtures + hypothesis profiles (imports `src.*`)
    conftest_data.py            # shared sample test sources
    regression/__snapshots__/   # syrupy snapshots
    frameworks/                 # guards: every spec indexed in READMEs, links resolve, README line anchors accurate
    unit/                       # per-module tests + cli, policy, pypi robustness, text helpers (15 files)
    integration/                # gate pipeline, amplify, magnify, manifest pipeline (4)
    contract/                   # config literals, fixtures, error msgs, schema versions, seal tamper (5)
    property/                   # hypothesis property tests (6)
    mutation/                   # mutmut.ini + mutation target tests (1)
    security/                   # atheris fuzz, bandit, unicode edge cases (5)
    survivability/              # chaos tests: llm, manifest, pypi; async resilience (4)
    sandbox/                    # sandbox subpackage: audit chain, profiles, registry, lifecycle, concurrency (real files and processes)
    redteam/                    # adversarial tests: hostile LLM/PyPI/files/state/CLI/container, always real
    invariants/                 # law-based tests: symmetry, irrelevance, monotonicity, determinism (UVM method)
    oracle/                     # differential tests against an independently structured reference (oracle.py)
    loopback.py                 # programmable REAL http server on 127.0.0.1 used by redteam/ and invariants/
    cleanliness/                # coverage gate, safety scan, benchmark baseline, tox.ini (3)
    isolation/                  # deal contracts, memory ceiling, module-state audit (3)
    observability/              # idempotency, log structure, cross-version compat (3)
    performance/                # pytest-benchmark: cal_gate, scanner (2)
    regression/                 # syrupy snapshots: EV rationale, forge verdict (2)
```

## 3. Package import graph

Intra-package imports only, from source.

| Module | Imports |
|---|---|
| `cli` | `amplify`, `config`, `magnify` |
| `amplify` | `forge_audit`, `fsve_score`, `manifest`, `llm`, `scanner`, `cal_gate`, `fa_gate`, `config` |
| `magnify` | `config`, `forge_audit`, `llm`, `manifest`, `pypi_checker`, `scanner`, `stages` |
| `manifest` | `forge_audit`, `fsve_score` |
| `forge_audit` | `pde_types` |
| `cal_gate` | `config`, `pde_types` |
| `fa_gate` | `config`, `pde_types` |

```mermaid
flowchart LR
  cli --> amplify & magnify & config
  amplify --> container & safety_screen & cal_gate & fa_gate & forge_audit & fsve_score & manifest & llm & scanner
  magnify --> forge_audit & llm & manifest & pypi_checker & scanner & stages
  manifest --> forge_audit & fsve_score
  cal_gate & fa_gate & forge_audit --> pde_types
```

## 4. Tests by category

79 test files in 18 categories; 2399 tests pass (3 skipped; 2297 real, 153 mocked; 432 red-team, 869 invariant, 22 oracle) as of 2026-12-13. Shared helpers: `tests/helpers.py`, `tests/conftest.py`, `tests/conftest_data.py`.

| Category | What it proves |
|---|---|
| `unit/` | per-module behaviour, CLI, policy, PyPI robustness, text helpers |
| `integration/` | gate pipeline, amplify, magnify, manifest pipeline |
| `contract/` | config literals, fixture contracts, error messages, schema versions, seal tamper detection |
| `property/` | Hypothesis invariants (cal, forge, fsve, pde, stages) |
| `mutation/` | `mutmut` config + mutation-target tests |
| `security/` | atheris fuzz harnesses (deterministic corpus), bandit, unicode edge cases |
| `survivability/` | chaos / failure injection (llm, manifest, pypi), async resilience |
| `invariants/` | laws that must hold for every program (renaming, relocation, padding, comments, monotonicity) over seeded cases |
| `oracle/` | package vs an independently structured second implementation (names, fences, excerpts, screen, seal) |
| `redteam/` | adversarial attacks on the package over real sockets, files and subprocesses (see `tests/README.md`) |
| `cleanliness/` | coverage gate, dependency audit, benchmark baseline, `tox.ini` |
| `isolation/` | `deal` contracts, memory ceiling, module-state audit |
| `observability/` | idempotency, log structure, cross-version manifest compatibility |
| `performance/` | `pytest-benchmark` for `cal_gate`, `scanner` |
| `regression/` | `syrupy` snapshots (EV rationale, FORGE verdict) |
| `frameworks/` | doc guards: every spec indexed, links resolve, README line anchors accurate, discrepancy ids unique, front matter present |

## 5. Frameworks library by domain

| Domain | Folder | Specs | Guide |
|---|---|---|---|
| Coding | `frameworks/coding/` | PRAXIS v0.7 · CAL v0.2, v0.3 · FA v4.0 · POLY-ENGINEER v2.2 | [README](frameworks/coding/README.md) |
| Scoring | `frameworks/scoring/` | Scoring Bedrock v0.6 · USR v1.0 · FSVE v4.4 (shelved) · FSVE-EXTENSIONS v2.0 (shelved) | [README](frameworks/scoring/README.md) |
| Math | `frameworks/math/` | RMF v0.6 | [README](frameworks/math/README.md) |
| Foundations | `frameworks/foundations/` | Structural Grammar v1.0 | [README](frameworks/foundations/README.md) |
| Diagnostics | `frameworks/diagnostics/` | PDE v0.6 · MPTE v1.2 · PCE v0.1 · OCTOPUS v1.3 · PLIMSOLL v1.1.0 | [README](frameworks/diagnostics/README.md) |
| Review | `frameworks/review/` | TEF v0.3 · PKPF v0.6 · Bedrock Red-Team v3.1 · ADP v0.9 · RESEARCH v3.1 · WHY v0.4 · LEGAL v3.1 · UAIRF v1.1 · Keystone Descent v1.6 (PDF) | [README](frameworks/review/README.md) |
| Governance | `frameworks/governance/` | SBUP v1.1.0 · Build Protocol v1.0 | [README](frameworks/governance/README.md) |
| Sandbox | `frameworks/sandbox/` | AION_SANDBOX Parts 1-7 + tree (design 0.1.0, ported) | [README](frameworks/sandbox/README.md) |
| Constitution | `frameworks/constitution/` | Constitution v3.0 Core · Rationale Notes · Provenance Ledger · Engine v2.2 | [README](frameworks/constitution/README.md) |
| Verification | `frameworks/verification/` | UVM spec v0.6 · UVM v0.4 code · UVM mutation check | [README](frameworks/verification/README.md) |
| Testing | `frameworks/testing/` | `TESTING-FRAMEWORK-v0.5.md` (draft): taxonomy of tests, red team R1-R40, `UnifiedSpec` skeleton, stage mapping | [README](frameworks/testing/README.md) |
| Prompts | `frameworks/prompts/` | DUAL-HELIX v2.0 · Bedrock Prompting v1.0 · Current Rider v3.1 · LUDIC v5.1 | [README](frameworks/prompts/README.md) |

Spec work list, standalone audit, discrepancies and owner questions: [`frameworks/FRAMEWORK-TASKS.md`](frameworks/FRAMEWORK-TASKS.md).

## 6. Known issues

None open in the package. Planned work is tracked in [`TASKS.md`](TASKS.md) (NEXT). Spec-level discrepancies are tracked as `D1…D115` in the folder READMEs and owner questions as `Q1…Q49` in `frameworks/FRAMEWORK-TASKS.md`.
