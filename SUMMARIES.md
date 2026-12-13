# SUMMARIES.md — What every file is about
Read STRUCTURE.mf first for the layout, then this file for meaning. Update both when files change.

**Project in one line:** `aionsystem-test` is a CLI that (1) *magnifies* a test suite by finding missing testing packages via a local LLM + a PyPI freshness gate, and (2) *amplifies* it by generating tests in a sandbox venv and auto-fixing failures — while running its own output through framework compliance gates (CAL, FA, FSVE, PDE, FORGE) and sealing a manifest.

## Root
| File | Summary |
|---|---|
| README.md | Install, features, env-var config table, CLI examples. |
| CHANGELOG.md | Release notes. v1.4.0 = FORGE v2.1 + PDE v0.5 red-team findings & fixes; earlier versions preserved. Also holds repo work-log entries. |
| pyproject.toml | setuptools build; name `aionsystem-test` v1.3.0; deps `requests`, `pytest-json-report`; script `aionsystem-test`. |
| requirements.txt | Heavy test tooling: pytest plugins, hypothesis, mutmut, atheris, bandit, chaostoolkit, tox, safety, syrupy, deal, etc. |
| .gitignore / LICENSE | Standard ignore; MIT. |
| STRUCTURE.mf / SUMMARIES.md / TASKS.md | Repo navigation + planning docs (this set). |

## frameworks/ (specifications — read these to understand *why* the code checks what it checks)
| File | Summary |
|---|---|
| `frameworks/README.md` | Index of all frameworks, how they relate, shared vocabulary, how to add one, and the list of referenced-but-not-yet-supplied frameworks. |
| `frameworks/FRAMEWORK-TASKS.md` | Work list for the *specifications*: the standalone rule (S1–S8), an audit of CAL/FA/POLY against it (all currently fail), what to build or update (**CAL v0.4**, **FSVE rebuild from scratch**, FA, POLY-ENGINEER, the not-yet-supplied frameworks), cross-cutting items (risk/failure-code catalogue, check catalogue, standalone linter), the per-framework workflow, and the owner decisions Q1–Q9. Frameworks are not turned into code until their specs are signed off. |
| `frameworks/coding/README.md` | Detailed guide to the coding frameworks: structure, full check catalogues (FTT-1..14, APD-01..25, CAL-01..10, ECI-01..10), tier matrices, FA principles/FQI/anti-patterns, POLY-ENGINEER flags and manifest, **discrepancies D1–D13**, mapping to `src/`, and where-to-look-for-what with line numbers. |
| `frameworks/scoring/README.md` + 4 specs | **SCORING BEDROCK v0.6** (replaces FSVE; "a score is a subject placed on a scale, under a purpose"; complete `Score` schema; 9 consequence classes), **USR v1.0** (reasoning-quality rubric), **FSVE v4.4** and **FSVE-EXTENSIONS v2.0** (shelved reference). README has the SB-vs-FSVE comparison, mapping to `src/` and discrepancies D14–D19. |
| `frameworks/foundations/STRUCTURAL-GRAMMAR-v1.0.md`, `review/LEGAL-v3.1.md`, `review/UAIRF-v1.1.md`, `review/KEYSTONE-DESCENT-v1.6.pdf` | **Batch 8.** SG: the ground vocabulary the AION specs cite (tags + rungs, plan primitives, Collapse Test, Invariant-Testing) — and it stages the purpose metric Scoring Bedrock depends on (D67). LEGAL: 15 legal attack methods with Claim-ID consolidation. UAIRF: what must hold / where / why, then try to break it (read in part). Keystone Descent: least-supported-assumption descent with terminal states T0–T5 (PDF). Discrepancies D67–D78. |
| `frameworks/diagnostics/` — `PDE-v0.6.md`, `MPTE-v1.2.md`, `PCE-v0.1.md`, `OCTOPUS-v1.3.md`, `PLIMSOLL-v1.1.0.md` | **Batch 7 (risk/failure/review-gate set).** PDE: the authoritative spec behind `pde_types.py` (12 domains × 5 variants × 2 channels, Findings Register, substrate-honest scoring, Diff-Scan) — package diverges from it (D53). MPTE: meta-diagnostic of PDE's own output. PCE: low-frequency failure paths, fight-or-flight nodes. OCTOPUS: seam-finding red team. PLIMSOLL: evidence ceiling/floor, bright-line severity, R-codes R-01…R-09, three-role independence. Discrepancies D53–D66. |
| `frameworks/prompts/LUDIC-v5.1.md`, `review/RESEARCH-v3.1.md`, `review/WHY-PROTOCOL-v0.4.md` | **Batch 6.** LUDIC: divergent-idea pipeline (4 vectors, prune, refract, tether, tag Anchor/Leap/Warp/Dream, Harvest Block). RESEARCH: three-phase evidence engine with a countable confidence formula and displayed arithmetic (candidate basis for the package score). WHY PROTOCOL: recursive descent to five floors + NO_FLOOR, Efficient vs Final cause Split (candidate root-cause taxonomy for failure codes). `SCORING_BEDROCK_v0.6` re-supplied — byte-identical to the filed copy. Discrepancies D43–D52. |
| `frameworks/governance/BUILD-PROTOCOL-v1.0.md`, `prompts/BEDROCK-PROMPTING-PROTOCOL-v1.0.md`, `prompts/CURRENT-RIDER-PROTOCOL-v3.1.md`, `review/BEDROCK-RED-TEAM-PROTOCOL-v3.1.md`, `review/ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md` | **Batch 5 (AION build/prompt/review protocols).** Build Protocol: purpose + τ per document, 3-round cap, Build State, verifier separation. Bedrock Prompting: six LLM failure modes + 7-line directive block (candidate LLM-plugin system prompt). Current Rider: identity-framed delivery of those directives, with an A/B test not yet run. Red-Team Protocol: six-check minimum review with a Check Disposition line. ADP: seven-check adversarial review with Tier-1/Tier-2 split and an EU AI Act demonstration. Discrepancies D32–D42. |
| `frameworks/review/README.md`, `TEF-v0.3.md`, `PKPF-v0.6.md` | **TEF v0.3** — tags every claim in a document with its apparent vs actual source (`[D] [R-doc] [R-ext] [Q-2nd] [Q-3rd] [Q-folk] [S] [K] [?] [M]`); mismatches are fractures; grounded in seven evidential traditions. **PKPF v0.6** — review-coverage framework: tracks which review lenses were tried per document class, computes the untried complement, detects anomalies, emits a Harvest Block. Both are document-review (not code) and UNAUDITED; discrepancies D20–D31. |
| `frameworks/math/README.md`, `RMF-v0.6.md` | **RMF v0.6** — auditable continued-fraction identity discovery with an append-only sealed JSONL registry, survivor expiry, ERQS score and 21 falsifiable NBP claims. Verbatim + guide. |
| `frameworks/coding/PRAXIS-v0.7.md` | PRAXIS v0.7 — root pre-build reasoning layer: 14 FTT checks (fullest definitions), naive path, PL-theory lens (14 dimensions), build + delta, v0.8 roadmap. Verbatim. |
| `frameworks/coding/CAL-v0.2.md` | CAL v0.2 — superseded, kept because it alone holds the full text of FTT-CAL-01..10, FTT-ECI-01..10 and the 20-row Lens map. Verbatim. |
| `frameworks/governance/README.md`, `SBUP-v1.1.0.md` | SBUP v1.1.0 — build/update process framework (Pre-Action Inventory, Anti-Compression Gate, context handoff, depth tiers, exit gate, approval-before-execution); supersedes VUP and SBD. Verbatim + guide. |
| `frameworks/prompts/README.md`, `DUAL-HELIX-v2.0.md` | DUAL-HELIX v2.0 — prose-transformation prompt (VELA · TOPOS · VELA-C) with deformation check; not a code framework. Verbatim + guide. |
| `frameworks/coding/CAL-v0.3.md` | CODE-AS-LANGUAGE v0.3 — 59-check, three-layer (PRAXIS → APD → CAL/ECI) code governance. Verbatim. |
| `frameworks/coding/FUNCTIONAL-ARCHITECTURE-v4.0.md` | FA v4.0 — function taxonomy, 20 principles, FQI scoring, metadata schema, 19 anti-patterns, 15 testing patterns, Pre-Check v1.2. Verbatim. |
| `frameworks/coding/POLY-ENGINEER-v2.2.md` | POLY-ENGINEER v2.2 — orchestrator that applies CAL + FA as tiered compliance gates and writes a sealed manifest. Verbatim. |

## src/aionsystem_test
| File | Summary |
|---|---|
| `_validation.py` | `require(cond, msg)` → raises `ValueError` (replaces `assert`, which `python -O` strips). |
| `_text.py` | `strip_code_fence()` — removes one outer markdown fence; shared by magnify and amplify. |
| `__init__.py` | `__version__` (1.3.0) and framework versions (CAL 0.3, FA 4.0, FSVE 4.3, POLY 2.2). |
| `cli.py` | `main()`: argparse for `magnify` / `amplify`; flags `--dry-run`, `--num`, `--threshold`, `--skip-compliance`, `--json-output`; builds overrides via `dataclasses.replace`; prints FORGE summary. |
| `config.py` | Frozen `Config` (validates Literal fields on construction) dataclass read from `AIONSYSTEM_*` env vars: LLM url/model/key, retries, pass threshold, package age, PyPI TTL, diamond hunt, CAL/FA tiers, fragility mode, FORGE/PDE settings, `manifest_dir`, `json_output`. |
| `magnify.py` | `magnify()`: scan tests → stage coverage → LLM suggests packages → PyPI freshness filter (prints freshness_score/age) → confirm → pip install; writes manifest. Returns `MagnifyResult`. |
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

## tests/
| Area | Summary |
|---|---|
| `helpers.py` | Wrappers over `pde_types.build_finding/build_register` accepting simplified kwargs (`finding`, `region`) with valid defaults. |
| `conftest.py`, `helpers.py` | Fixture factories (incl. `amplify_env`), hypothesis profiles, builder wrappers, fuzz-corpus driver. (Root `pytest.ini` holds markers/timeouts; coverage floor 80% is in `pyproject.toml`.) |
| `unit/` | Per-module tests: cal_gate, cli, config, fa_gate, forge_audit, fsve_score, llm, manifest, pde_types, pypi_checker, scanner, stages. |
| `integration/` | Real end-to-end: gate pipeline, magnify (HTTP mocked), amplify (LLM + sandbox stubbed), manifest pipeline. |
| `contract/` | Invalid Config literals, fixture contracts, actionable error messages, schema versions, seal tamper detection. |
| `property/` | Hypothesis invariants for cal, forge, fsve, pde, stages, plus impossible-state ("negative space") checks. |
| `mutation/` | `mutmut.ini` + tests targeting mutation survivors. |
| `security/` | Atheris fuzz harnesses (cal/fa gates, llm, pde_types; run under pytest via a deterministic corpus, or standalone with atheris), bandit static scan with adversarial control, unicode edge cases. |
| `survivability/` | Chaos/failure injection for LLM, manifest, PyPI; async/thread resilience. |
| `cleanliness/` | Coverage gate (runs the suite under coverage; per-module floors), pip-audit dependency scan, benchmark baseline save/compare; `tox.ini` (py310–312). |
| `isolation/` | `deal` contract liveness, memory ceiling, module global-state audit. |
| `frameworks/` | Doc guards: every spec file is indexed in the READMEs, relative links resolve, and the line anchors quoted in `frameworks/coding/README.md` still point at the right headings. |
| `observability/` | Idempotency (freezegun), log structure, cross-version manifest compat. |
| `performance/` | pytest-benchmark for cal_gate and scanner. |
| `regression/` | Syrupy snapshots (committed in `__snapshots__/`) of the real EV rationale/status and FORGE verdict text. Update with `--snapshot-update`. |

## History: tests were mock-only (fixed)
Originally 45 of 50 test files defined their own local copies of the code under test and never import `aionsystem_test` (Part F rewired ALL of them; every test file now imports the package in other directories remain mock-only). Passing results there prove nothing about the package until rewired (TASKS.md Part F).

## Current health (2026-12-13)
Package fails to import (`forge_audit` vs `forge_audit.py`); tests import `src.*` paths that don't match the package layout; several tests look self-contained/mock-based rather than exercising real code. See TASKS.md.
