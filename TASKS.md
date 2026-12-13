# TASKS.md — Living task list
Status: `[ ]` todo · `[~]` in progress · `[x]` done. Add new work at the bottom of the right section; move to Done with date.

## NORTH STAR (owner's direction, 2026-12-13)
`aionsystem-test` is meant to be a **universal PyPI package**: any Python developer can point it at their code and get tests built *and* the code tested. It is also intended to become an **LLM plugin** (tool/MCP-style), so everything must be usable programmatically, non-interactively and with machine-readable output. Scope will grow to cover **risk and failure codes**: code, frameworks and documents can be run through it and the test/assurance suite is built up from the result. The owner has **30+ proprietary frameworks** to supply; each will be implemented as code. Owner is spending the next month building this out.

Design consequences (guide every decision below):
1. **Safe by default, configurable by policy** — a universal tool must not need our internal conventions to be useful to a stranger.
2. **Frameworks are plugins**, not hard-wired modules: a common `Framework` interface (id, version, `applies_to(artifact)`, `run(artifact) -> FindingsRegister`), a registry, tiers/profiles, and risk/failure-code catalogues as data. CAL, FA, FSVE, PDE, FORGE become the first plugins (today they are hard-wired in `amplify.py`).
3. **Artifacts are not only Python source**: add an artifact abstraction (code file, directory, framework spec, document/markdown) so the same pipeline can audit documents and frameworks.
4. **Library/LLM-friendly API**: stable public API (`aionsystem_test.api`), typed results, JSON output on stdout only, human text on stderr, no `input()` prompts in library paths, no cwd side effects, exit codes documented.
5. **Risk & failure codes** = a versioned catalogue (code, name, severity, framework, detection method, remediation) that findings reference; the manifest records which codes were checked.

## DECISIONS (answers to the three open questions, derived from the north star)
- [ ] **D1 — CRITICAL findings block by default** (CGP action BLOCK/HUMAN_REVIEW regardless of PDES), with a policy setting so other teams can relax it. Fixes xfail `test_build_register_forge_cgp_action_block_on_critical`.
- [ ] **D2 — Merged verdict states council weighting and bypass explicitly** (never "CONVERGING" for a bypassed run). Fixes xfail `test_merge_polymath_council_weighting_declared_in_verdict`.
- [ ] **D3 — Replace validation `assert`s with real exceptions** (ValueError/TypeError) in the public API; asserts vanish under `python -O` and a public package can't rely on them. Update tests that expect AssertionError.
Status: recommended; implement on owner's go-ahead (next step).

## P0 — Repo is currently broken
- [x] (2026-12-13) **Fix import mismatch:** `amplify.py`, `magnify.py`, `manifest.py` import `.forge_audit` but file is `forge_audits.py`. Rename file to `forge_audit.py` (matches docs/tests) — then verify `import aionsystem_test.amplify`.
- [x] (2026-12-13) **Fix test import paths:** `tests/conftest.py` and tests use `from src.xxx import …`; package is `aionsystem_test`. Switch to `from aionsystem_test.xxx import …` (+ `pip install -e .`). Also `conftest.py` imports `ForgeAuditResult`/`LLMResult` from `pde_types`, where they don't live.
- [x] (2026-12-13) Get `pytest tests/` collecting. Fixed: unescaped docstring quote in test_fa_gate.py, `deal.inv` misuse (2 files), `register_profile` import, missing `atheris` install.
- [ ] **Baseline: 450 collected → 326 pass, 110 fail, 13 skip. After Parts A+B: 369 pass, 65 fail. **FINAL after F6: 584 pass, 0 fail, 1 skip, 2 xfail (the 2 xfails are the open design questions below).** Triage the 110 failures (tests vs code). Do in parts:
  - [x] Part A (2026-12-13): test_pde_types.py — tests used a simplified API; added `tests/helpers.py` wrappers (`build_finding`/`build_register`) that fill defaults and delegate to the real functions. `build_finding` now rejects empty `finding_text`.
  - [x] Part B (2026-12-13): test_forge_audit.py — `ForgeAuditResult` is now `frozen=True`; tests fixed (inter-domain needs distinct `forge_role`; `dcg_score`→`ev_proxy`; verdict lives on `merged_register`).
  - [~] Part C (2026-12-13): config / fa_gate / cal_gate fixed (tests were wrong: docstrings contained the keywords they tested for, `dry_run` isn't a Config field, empty-source is a documented precondition). **Remaining 9 unit fails are in tests that don't import the package at all — see Part F.**
  - [ ] Part D: regression, integration, property, isolation, performance fails
  - [ ] Part E: tooling-dependent (bandit, safety, coverage gate) — may need env/tool setup, not code fixes

## P1 — Consistency
- [ ] Reconcile versions: code/pyproject = 1.3.0, CHANGELOG = 1.4.0; module docstrings say 1.4. Pick one, bump `__init__.py`, `pyproject.toml`.
- [ ] Declare test deps properly (`pyproject` dev extras vs `requirements.txt`; tests need hypothesis, responses, freezegun, syrupy, deal, etc.).
- [ ] Remove stray `# FILE: /workspace/...` header lines in tests/config files; move `pytest.ini`/`.coveragerc` to repo root so they apply (`source = src` path check).
- [ ] README: code fence for install block is broken (config table is inside it).
- [ ] Audit whether tests exercise real package code or only local mock helpers (e.g. regression, observability tests define their own functions).

## P1.4 — MAJOR FINDING: 45 of 50 test files never import `aionsystem_test`
They define local mock copies of the code (e.g. `class ScoreTensor`, `def call_llm` inside the test file) and test those, so they pass/fail independent of the real package. Only unit tests for cal_gate, config, fa_gate, forge_audit, pde_types test real code. Rewire them to the real modules, one directory per step:
- [x] Part F1 (2026-12-13): unit/ — fsve_score, llm, pypi_checker, scanner, stages, manifest now test the real modules. unit/ is 199 pass + 2 xfail, all real code. (llm retry tests removed: call_llm has no retries; scanner `recursive` flag tests removed: scan is always recursive.)
- [x] Part F2 (2026-12-13): contract/ (5) now test real code (63 pass). Code changes this part: `Config.__post_init__` now enforces Literal fields (TypeError/ValueError) + pass_threshold range; `schema_version="1.4"` added to PDEFinding, FindingsRegister, ScoreTensor, ForgeAuditResult and the manifest dict (ScanResult stays 1.3). conftest fixtures converted to factory fixtures (they were invalid pytest fixtures). Fixed unit test that expected non-existent forge tiers.
- [x] Part F3 (2026-12-13): property/ (6 files, 38 tests) now exercise real code; no src changes. Replaced invalid properties (e.g. 'finding_hash deterministic across build_finding calls' — it embeds a random UUID — now tested on `_compute_finding_hash`; cross-module 'VALID never with CRITICAL' reframed to what the code actually guarantees).
- [x] Part F4 (2026-12-13): integration/ — 4 files, 41 tests on real code (test_amplify_gate_manifest merged into test_amplify_integration; magnify tested with HTTP-level mocks for LLM+PyPI; amplify with only LLM/sandbox-subprocess stubbed). No src changes. Found (not fixed, see P2.5): magnify `lstrip("```json")` is a char-set strip; `_clean_code` drops the trailing newline; amplify hardcodes `total_packages=0` for the tensor and writes `last_amplified_attempt.py` into cwd.
- [x] Part F5 (2026-12-13): survivability/ (4), observability/ (3), isolation/ (3), mutation/ (1) now exercise real code; conftest gained shared `amplify_env` fixture. **Source changes:** (1) `write_manifest` is now atomic (temp file + `os.replace`; failed writes keep the old manifest, no temp left); (2) failed PyPI lookups are no longer cached (a blip used to mark a package fragile for 24h); (3) stdlib logging added to cal_gate (warning per CRITICAL finding / syntax error), manifest (info on write / dry run), llm (error on any failure, no traceback), pypi_checker (warning on fragile) + `NullHandler` on the package logger (silent unless the host app configures logging); (4) `load_previous_ev` rejects boolean `ev`. Mutation tests are now boundary/constant-pinning tests on the real functions.
- [x] Part F6 (2026-12-13): regression/ (syrupy snapshots of the real verdict + rationale text, `__snapshots__/` committed), performance/ (real gates; old tests called `benchmark` twice per test), security/ (atheris harnesses on real code driven by a deterministic corpus under pytest and runnable under real atheris; bandit run as `python -m bandit` with JSON parsing + adversarial control; unicode tests on real code), cleanliness/ (coverage gate on the real package from `[tool.coverage]` in pyproject; pip-audit replaces `safety`, which now needs an account/API; real pytest-benchmark baseline save/compare). **Source changes:** gates now catch `ValueError`/`RecursionError`/`MemoryError` from `ast.parse` (fuzzing found a crash on lone surrogates); PDE hash functions encode with `surrogatepass`. Config: coverage settings moved to pyproject; stray `tests/pytest.ini` and `tests/.coveragerc` removed (root `pytest.ini` is canonical); `pip-audit` added to requirements.
Rule: delete a test only if it tests nothing real; otherwise point it at the real function and fix expectations against real behaviour.

## P1.45 — Part F complete: every test file now exercises real code
Open follow-ups from Part F are listed in P1.5 / P2 / P2.5 below.

## P1.5 — Open design questions (found in Parts A/B, tests are xfail until decided)
- [ ] A lone CRITICAL finding yields `forge_cgp_action == "PROCEED"` (CGP derives from PDES only; PDES≈0.13). Should CRITICAL force BLOCK / HUMAN_REVIEW? (`test_build_register_forge_cgp_action_block_on_critical`)
- [ ] Merged FORGE verdict string doesn't declare polymath/council weighting. Add it? (`test_merge_polymath_council_weighting_declared_in_verdict`)

## P2 — Coverage gaps
- [ ] Direct tests for `cli.py`, `magnify.py`, `amplify.py` (currently only indirect/integration).
- [ ] CI workflow (GitHub Actions): lint, pytest, coverage ≥85, bandit.

## P2.5 — Small code smells found while testing (not fixed)
- [ ] `magnify`: `raw.strip().lstrip("```json").lstrip("```").rstrip("```")` strips a *character set*, not a prefix; could eat leading chars of a name like `jsonschema` if the LLM output is not a JSON array. Use proper fence removal (like amplify `_clean_code`).
- [ ] `amplify._clean_code` strips the trailing newline, so committed `test_amplified.py` lacks one.
- [ ] `amplify` passes `fragile_packages=0, total_packages=0` to the tensor, so F_x is always 0 for amplify runs.
- [ ] `amplify` writes `last_amplified_attempt.py` to the current directory (side effect outside `test_dir`).

- [ ] `get_freshness` holds `_cache_lock` during the network call, so one slow PyPI lookup blocks all other lookups (correct but serialising). Consider per-key locks.
- [ ] PyPI errors don't distinguish timeout vs 404 vs bad JSON (all "unreachable or not found").
- [ ] `_cache` in pypi_checker is unbounded across distinct package names.
- [ ] `tests/mutation/mutmut.ini` is the legacy mutmut format; mutmut 3 reads `[tool.mutmut]` from pyproject.toml/setup.cfg. Run mutmut and record a real kill rate.

- [ ] `assert` is used for input validation across the package (bandit B101: 25 sites in config, llm, pypi_checker, pde_types, fsve_score, manifest, scanner, magnify, amplify, cal_gate, fa_gate). Under `python -O` all of it disappears. Decide: raise ValueError/TypeError instead (tests currently expect AssertionError in several places).
- [ ] A bypassed run's `merged_register.forge_council_verdict` reads "CONVERGING" (snapshot `test_verdict_bypassed_run`) although `dcg_status == "BYPASSED"`; the register text should say bypassed.
- [x] (2026-12-13) cli.py tests added (`tests/unit/test_cli.py`, 27 tests, cli 97%); overall coverage 94%; `fail_under` raised to 85 and `cli` given a 90% floor. **Bugs found & fixed in cli.py:** `--cal-tier`/`--fa-tier` defaulted to HIGH and `--pypi-fragility-mode` to CONDITIONAL, silently overriding `AIONSYSTEM_*` env vars (defaults now None so env is honoured); `_to_json_safe` turned nested `None` into `{}` (now `null`).
- [ ] `--json-output` prints JSON mixed with progress/summary text on stdout, so it is not machine-parseable as a whole (tests extract the JSON block). Send human output to stderr when `--json-output` is set.

## P3 — Ideas / future (add here as we plan features)
- [ ] _(to be filled as we decide what to build)_

## Done
- [x] 2026-12-13 — P0 import + collection fixes (see CHANGELOG).
- [x] 2026-12-13 — Read full repo; created STRUCTURE.mf, SUMMARIES.md, TASKS.md; logged in CHANGELOG.md.
