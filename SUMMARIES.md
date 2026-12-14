---
title: "SUMMARIES — what every file is about"
doc_type: summaries
scope: repo
status: living
version: 0.1.1
updated: 2026-12-13
tags: [summaries, navigation, file-guide, abzu-evidence, python-package, frameworks-library]
related: [STRUCTURE.md, README.md, TASKS.md, CHANGELOG.md, frameworks/README.md]
maintained_by: "hand / Claude — update with STRUCTURE.md whenever files change"
---

# SUMMARIES — what every file is about

> Read [`STRUCTURE.md`](STRUCTURE.md) first for the layout, then this file for meaning. Update both when files change.

**Project in one line:** `abzu-evidence` is a CLI/library that (1) **magnifies** a test suite by finding missing testing packages through a local LLM plus a PyPI freshness gate, and (2) **amplifies** it by generating tests in a sandbox, running them, and sealing the result in a compliance manifest. Its longer-term aim (see [`TASKS.md`](TASKS.md)) is a universal PyPI package and LLM plugin that can also run *risk and failure-code* reviews over code, frameworks and documents.

## Contents

1. [Root files](#1-root-files)
2. [Package: `src/abzu_evidence`](#2-package-srcabzu_evidence)
3. [Tests](#3-tests)
4. [Frameworks library](#4-frameworks-library)
5. [Current health](#5-current-health)

## 1. Root files

| File | Summary |
|---|---|
| `README.md` | Install, features, env-var configuration table, CLI examples. |
| `STRUCTURE.md` | Repo map: facts, tree, import graph, test categories, framework domains. |
| `SUMMARIES.md` | This file. |
| `TASKS.md` | Living task list and north star (universal package, LLM plugin, framework platform). |
| `CHANGELOG.md` | Release notes (v1.4.0 / v1.3.0 / v1.2.0, the pre-publication lineage) plus the repo work log, including every framework batch. |
| `pyproject.toml` | setuptools build; `abzu-evidence` v0.1.1; deps `requests`, `pytest-json-report`; console script; dev/mutation extras; coverage config (floor 85%). |
| `pytest.ini` / `tox.ini` | Markers, asyncio auto mode, 30 s timeout, `--strict-markers`; tox matrix py310–312. |
| `requirements.txt` | Test/dev tool stack (pytest plugins, hypothesis, mutmut, atheris, bandit, syrupy, deal, …). |
| `.github/workflows/ci.yml` | pytest on Python 3.10–3.13 (not yet confirmed on GitHub). |
| `.gitignore`, `LICENSE`, `NOTICE`, `LICENSE-DOCS.md`, `TRADEMARK.md`, `PYPI_README.md`, `MANIFEST.in`, `RELEASING.md` | Ignore rules; Apache-2.0 code, CC BY 4.0 docs, name policy, PyPI long description, sdist rules, release steps. |

## 2. Package: `src/abzu_evidence`

| File | Summary |
|---|---|
| `_validation.py` | `require(cond, msg)` → raises `ValueError` (replaces `assert`, which `python -O` strips). |
| `_text.py` | `strip_code_fence()` — removes one outer markdown fence; shared by magnify and amplify. |
| `__init__.py` | `__version__` (0.1.1) and framework versions (CAL 0.3, FA 4.0, FSVE 4.3, POLY 2.2). |
| `cli.py` | `main()`: argparse for `magnify` / `amplify`; flags `--dry-run`, `--num`, `--threshold`, `--skip-compliance`, `--json-output`; builds overrides via `dataclasses.replace`; prints FORGE summary. |
| `config.py` | Frozen `Config` (validates Literal fields on construction) dataclass read from `ABZU_*` env vars: LLM url/model/key, retries, pass threshold, package age, PyPI TTL, diamond hunt, CAL/FA tiers, fragility mode, FORGE/PDE settings, `manifest_dir`, `json_output`. |
| `magnify.py` | `magnify()`: scan tests → stage coverage → LLM suggests packages → PyPI freshness filter (prints freshness_score/age) → confirm → pip install; writes manifest. Returns `MagnifyResult`. |
| `safety_screen.py` | `screen_generated_code()`: static AST screen of LLM-written Python (denied imports/calls/paths, dynamic access); amplify refuses flagged code before executing it. Not a security boundary. |
| `pkg_provenance.py` | `assess()`: risk (LOW / ELEVATED / HIGH) and flags for a suggested package from first-upload age, release count and edit distance to popular names. Heuristic, not proof. |
| `run_provenance.py` | `build_run_context()`: endpoint (no secrets), model requested and reported, sampling settings, environment, config digest and the spec pins for the manifest. |
| `container.py` | Optional OS-level sandbox: `build_run_argv` (no network, read-only, cap-drop ALL, non-root, memory/cpu/pids caps, from UVM spec 18.6), `detect_runtime`, `ensure_image`, `run_pytest_in_container`. `sandbox_mode="container"` fails CLOSED if no runtime. End-to-end run unverified here (no daemon). |
| `sandbox/` | Subpackage port of AION_SANDBOX: `profile.py`, `registry.py`, `backends.py`, `concurrency.py`, `audit.py`, `canonical.py`, `sandbox.py`, `adapter_amplify.py`, `version.py`, `errors.py`, `__main__.py`. See `frameworks/sandbox/README.md`. |
| `amplify.py` | `amplify()`: LLM generates tests, `_clean_code`, temp venv, pytest with JSON report, fix loop until pass threshold; runs CAL+FA gates, FORGE merge, FSVE ScoreTensor, writes manifest. Returns `AmplifyResult`. |
| `stages.py` | `TESTING_STAGES` (FlagShip, Integrity, Security, Survivability, Cleanliness) as `StageSpec`; `coverage_by_stage()` → `CoverageReport`; `get_all_stage_tools()`. Schema v1.1. |
| `scanner.py` | `scan_test_dir()`: rglob + AST parse of test files, collects imports, counts parse errors → `ScanResult` with coverage report. |
| `pypi_checker.py` | `get_freshness()` / `is_recent()`: PyPI JSON API, per-package locks + bounded TTL cache (failures never cached), temporal decay score, typed `FreshnessResult` with a specific failure reason (never raises; `fragile` on failure). |
| `llm.py` | `call_llm()`: OpenAI-compatible POST; every failure path returns `LLMResult(success=False, error=…)`. |
| `cal_gate.py` | `run_cal_gate()`: AST checks (loop invariants, assertion contracts, global state, error detection, complexity annotations, machine's-eye) → `FindingsRegister` of `PDEFinding`, capped/deduped. |
| `fa_gate.py` | `run_fa_gate()`: checks public functions for speech-act (FTT-11), computability (FTT-13), abstraction-bargain (FTT-14) praxis metadata; computes FQI. |
| `pde_types.py` | `PDEFinding`, `FindingsRegister`, `build_finding`, `build_register`, `compute_pdes`; SHA hash of findings; confidence floor 0.65 → LOW_CONFIDENCE. |
| `forge_audit.py` | `merge_gate_registers()` + `_synthesize_inter_domain()`: dedupe CAL/FA findings by region bucket, add INTER_DOMAIN findings, Dual Convergence Gate verdict, bypass audit trail for `--skip-compliance`. `ForgeAuditResult`. |
| `fsve_score.py` | Frozen `ScoreTensor` (EV from coverage + pass rate, declared weight rationale, SHA seal); `build_score_tensor`, `load_previous_ev(manifest_path)`, `compute_score_tensor`. |
| `manifest.py` | `write_manifest()`: atomically writes sealed `compliance_manifest.json`, rotates prior to `.prev`, includes forge audit + `compliance_bypass_record`. |

## 3. Tests

| Area | Summary |
|---|---|
| `helpers.py` | Wrappers over `pde_types.build_finding/build_register` accepting simplified kwargs (`finding`, `region`) with valid defaults. |
| `conftest.py`, `helpers.py` | Fixture factories (incl. `amplify_env`), hypothesis profiles, builder wrappers, fuzz-corpus driver. (Root `pytest.ini` holds markers/timeouts; coverage floor 85% is in `pyproject.toml`.) |
| `unit/` | Per-module tests: cal_gate, cli, config, fa_gate, forge_audit, fsve_score, llm, manifest, pde_types, pypi_checker, scanner, stages. |
| `integration/` | Real end-to-end: gate pipeline, magnify (HTTP mocked), amplify (LLM + sandbox stubbed), manifest pipeline. |
| `contract/` | Invalid Config literals, fixture contracts, actionable error messages, schema versions, seal tamper detection. |
| `property/` | Hypothesis invariants for cal, forge, fsve, pde, stages, plus impossible-state ("negative space") checks. |
| `mutation/` | `mutmut.ini` + tests targeting mutation survivors. |
| `security/` | Atheris fuzz harnesses (cal/fa gates, llm, pde_types; run under pytest via a deterministic corpus, or standalone with atheris), bandit static scan with adversarial control, unicode edge cases. |
| `invariants/` | Law-based tests over seeded programs: renaming/relocation/padding/comment irrelevance, monotonicity, determinism of gates, FSVE, freshness, manifest, scanner, screen. |
| `oracle/` | Differential tests against `oracle.py`, a separately structured reference (character scanner, tokenizer screen, own seal recomputation). |
| `sandbox/` | Sandbox subpackage tests: canonical + audit chain (tamper, seal, break, resolve), profile rules, registry, lifecycle with real subprocesses, concurrency with real threads. |
| `redteam/` | Adversarial tests (always real): hostile LLM and PyPI over loopback HTTP, hostile source/filesystems, poisoned manifests, sandbox escape and secret-leak checks. |
| `survivability/` | Chaos/failure injection for LLM, manifest, PyPI; async/thread resilience. |
| `cleanliness/` | Coverage gate (runs the suite under coverage; per-module floors), pip-audit dependency scan, benchmark baseline save/compare; `tox.ini` (py310–312). |
| `isolation/` | `deal` contract liveness, memory ceiling, module global-state audit. |
| `frameworks/` | Doc guards: every spec file is indexed in the READMEs, relative links resolve, and the line anchors quoted in `frameworks/coding/README.md` still point at the right headings. |
| `observability/` | Idempotency (freezegun), log structure, cross-version manifest compat. |
| `performance/` | pytest-benchmark for cal_gate and scanner. |
| `regression/` | Syrupy snapshots (committed in `__snapshots__/`) of the real EV rationale/status and FORGE verdict text. Update with `--snapshot-update`. |

## 4. Frameworks library

The specs are the **source of truth for why the code checks what it checks**. Each is stored verbatim; each folder `README.md` is the guide (what it is, line-anchored map, how it maps to `src/`, standalone audit, discrepancies). Index and conventions: [`frameworks/README.md`](frameworks/README.md). Work list, owner questions Q1–Q40: [`frameworks/FRAMEWORK-TASKS.md`](frameworks/FRAMEWORK-TASKS.md).

### 4.1 Coding — `frameworks/coding/` ([guide](frameworks/coding/README.md))

| Spec | What it is |
|---|---|
| `PRAXIS-v0.7.md` | Root pre-build reasoning layer: 14 FTT checks (fullest text), naive path, PL-theory lens, build + delta. |
| `CAL-v0.2.md` | Superseded, kept because it alone holds the full text of FTT-CAL-01..10, FTT-ECI-01..10 and the 20-row Lens map. |
| `CAL-v0.3.md` | CODE-AS-LANGUAGE — 59-check, three-layer code governance. |
| `FUNCTIONAL-ARCHITECTURE-v4.0.md` | FA — function taxonomy, 20 principles, FQI, 19 anti-patterns, Pre-Check. |
| `POLY-ENGINEER-v2.2.md` | Orchestrator applying CAL + FA as tiered gates; writes the sealed manifest. |

### 4.2 Scoring — `frameworks/scoring/` ([guide](frameworks/scoring/README.md))

| Spec | What it is |
|---|---|
| `SCORING-BEDROCK-v0.6.md` | "A score is a subject on a scale under a purpose"; 3 checks, Score schema, 9 consequence classes. Replaces FSVE. |
| `USR-v1.0.md` | Six-dimension rubric for grading reasoning quality. |
| `FSVE-v4.4.md`, `FSVE-EXTENSIONS-v2.0.md` | **Shelved** epistemic scoring engine and its add-ons; reference only. |

### 4.3 Math — `frameworks/math/` ([guide](frameworks/math/README.md))

| Spec | What it is |
|---|---|
| `RMF-v0.6.md` | Auditable continued-fraction identity discovery: append-only sealed registry, survivor expiry, ERQS, 21 falsifiable claims. |

### 4.4 Foundations — `frameworks/foundations/` ([guide](frameworks/foundations/README.md))

| Spec | What it is |
|---|---|
| `STRUCTURAL-GRAMMAR-v1.0.md` | Ground vocabulary other specs cite: tags + rungs, 6 plan primitives, 26 read markers, Collapse Test, Invariant-Testing. Stages the purpose metric Scoring Bedrock relies on (D67). |

### 4.5 Diagnostics — `frameworks/diagnostics/` ([guide](frameworks/diagnostics/README.md))

| Spec | What it is |
|---|---|
| `PDE-v0.6.md` | 12 domains × 5 variants × 2 channels; Findings Register; substrate-honest scoring; Diff-Scan. Authoritative spec behind `pde_types.py` (the code diverges, D53). |
| `MPTE-v1.2.md` | Meta-diagnostic of PDE's own output (definition and taxonomy faults). |
| `PCE-v0.1.md` | Low-frequency failure paths; fight-or-flight nodes. |
| `OCTOPUS-v1.3.md` | Seam-finding red team: five stages, six shapes. |
| `PLIMSOLL-v1.1.0.md` | Evidence ceiling/floor, severity bright lines, R-codes, three-role independence. |

### 4.6 Review — `frameworks/review/` ([guide](frameworks/review/README.md))

| Spec | What it is |
|---|---|
| `TEF-v0.3.md` | Source-tagging of claims; fracture detector. |
| `PKPF-v0.6.md` | Review-coverage tracking; Harvest Block. |
| `BEDROCK-RED-TEAM-PROTOCOL-v3.1.md` | Six-check minimum-depth review block with Check Disposition line. |
| `ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md` | Seven-check adversarial review; EU AI Act demonstration. |
| `RESEARCH-v3.1.md` | Evidence engine with a countable confidence formula. |
| `WHY-PROTOCOL-v0.4.md` | Recursive "Why" descent: five floors + NO_FLOOR. |
| `LEGAL-v3.1.md` | 15 legal-doctrine attack methods; Claim-ID consolidation. |
| `UAIRF-v1.1.md` | What must hold, where, why — then try to break it (read in part). |
| `KEYSTONE-DESCENT-v1.6.pdf` | Least-supported-assumption descent; terminal states T0–T5 (PDF, CC BY 4.0). |

### 4.7 Governance — `frameworks/governance/` ([guide](frameworks/governance/README.md))

| Spec | What it is |
|---|---|
| `SBUP-v1.1.0.md` | Build/update process: inventory, anti-compression, handoff, depth tiers, exit gate, approval before execution. |
| `BUILD-PROTOCOL-v1.0.md` | Session governance: purpose + τ per document, 3-round cap, verifier separation. |

### 4.9 Sandbox — `frameworks/sandbox/` ([guide](frameworks/sandbox/README.md))

| Spec | What it is |
|---|---|
| `AION-SANDBOX-PART-1-STRUCTURAL-READ.md` | Structural Grammar read of the sandbox. |
| `AION-SANDBOX-PART-2-ARCHITECTURE.md` | Four layers, backends, concurrency, audit engine, fail-closed. |
| `AION-SANDBOX-PART-3-POLICY-SCHEMA.md` | Profile schema, seven profiles, rules V-1..V-12. |
| `AION-SANDBOX-PART-4-AUDIT-CHAIN.md` | Hash-chained audit log, seals, verification, recovery. |
| `AION-SANDBOX-PART-5-LIFECYCLE.md` | State machine, rollback, orphans, crashes. |
| `AION-SANDBOX-PART-6-INTEGRATION.md` | Adapters, pipes, version handshake, failure modes. |
| `AION-SANDBOX-PART-7-HONEST-STATE.md` | Gap map, unknowns, first build, integrity record. |
| `AION-SANDBOX-TREE.md` | Proposed repository tree. |

### 4.11 Constitution — `frameworks/constitution/` ([guide](frameworks/constitution/README.md))

| Spec | What it is |
|---|---|
| `CONSTITUTION-v3.0-CORE.pdf` | Volume I: the Nine Laws, subjects, enforcement, falsification, amendment, succession, compliance floor. |
| `CONSTITUTION-v3.0-RATIONALE-NOTES.pdf` | Volume II: rationale for the clauses. |
| `CONSTITUTION-v3.0-PROVENANCE-LEDGER.pdf` | Volume III: version history, hash chain, attribution. |
| `CONSTITUTIONAL-ENGINE-v2.2.py` | Reference implementation of v2.2 (not v3.0); self-test shows 4 FAIL. |

### 4.12 Testing — `frameworks/testing/` ([guide](frameworks/testing/README.md))

| Spec | What it is |
|---|---|
| `TESTING-FRAMEWORK-v0.5.md` | Draft taxonomy of what a test is: 47 candidate axes from assessment of people, software-testing standards and AI evaluation, red team R1-R40, an executable `UnifiedSpec` skeleton (three-way status BLOCKED / BYPASSED / NOT_ASSESSED / WARN / CLEAN), and a mapping of this package's five stages (section 10.4). Owner-edited in place; v0.4 is frozen elsewhere. |

The guard test `tests/frameworks/test_testing_framework.py` runs the spec's Python block.

### 4.10 Verification — `frameworks/verification/` ([guide](frameworks/verification/README.md))

| Spec | What it is |
|---|---|
| `UNIVERSAL-VM-SPEC-v0.6.md` | The UVM spec: invariants, tool totality, second oracle, threat model. |
| `UVM-v0.4.py` | Reference implementation and self-test. |
| `UVM-MUTATION-CHECK.py` | 23 injected bugs; checks that the self-test can fail. |

### 4.8 Prompts — `frameworks/prompts/` ([guide](frameworks/prompts/README.md))

| Spec | What it is |
|---|---|
| `BEDROCK-PROMPTING-PROTOCOL-v1.0.md` | Six LLM failure modes + 7-line directive block (candidate plugin system prompt). |
| `CURRENT-RIDER-PROTOCOL-v3.1.md` | Identity-framed delivery of those directives; A/B test not yet run. |
| `LUDIC-v5.1.md` | Divergent-idea pipeline: expand, prune, refract, tag, harvest. |
| `DUAL-HELIX-v2.0.md` | VELA · TOPOS · VELA-C prose-transformation prompt. |

## 5. Current health

As of **2026-12-13**: package imports cleanly; **2399 tests pass, 3 skipped, 0 failed** (2297 real, 153 mocked; 432 red-team, 869 invariant, 22 oracle); coverage ≈ 95% (gate 85%); bandit `B101` baseline 0. Not yet verified: CI on GitHub, a real `mutmut` kill rate. The tests exercise the real package (the earlier mock-only suites were rewritten). See [`TASKS.md`](TASKS.md).
