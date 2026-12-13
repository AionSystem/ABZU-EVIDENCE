# TASKS.md — Living task list
Status: `[ ]` todo · `[~]` in progress · `[x]` done. Add new work to the right section; move finished items to **Done** with the date.
Companion files: `STRUCTURE.mf` (repo map) · `SUMMARIES.md` (what each file does) · `CHANGELOG.md` (history).

## NORTH STAR (owner's direction, 2026-12-13)
`aionsystem-test` is a **universal PyPI package**: any Python developer can point it at their code and get tests built *and* the code tested. It is also meant to become an **LLM plugin** (tool/MCP-style), so everything must be usable programmatically, non-interactively and with machine-readable output. Scope will grow to **risk and failure codes**: code, frameworks and documents are run through it and the test/assurance suite is built up from the result. The owner has **30+ proprietary frameworks** to supply; each will be implemented as code. The owner is building this out over the next month.

Design rules that guide every decision:
1. **Safe by default, configurable by policy** — must be useful to a stranger without our internal conventions.
2. **Frameworks are plugins**: a common `Framework` interface (id, version, `applies_to(artifact)`, `run(artifact) -> FindingsRegister`), a registry, tiers/profiles, and risk/failure-code catalogues as data. CAL, FA, FSVE, PDE, FORGE become the first plugins (today they are hard-wired in `amplify.py`).
3. **Artifacts are not only Python source**: add an artifact abstraction (code file, directory, framework spec, document/markdown).
4. **Library/LLM-friendly API**: stable public API (`aionsystem_test.api`), typed results, pure-JSON stdout, no `input()` in library paths, no cwd side effects, documented exit codes.
5. **Risk & failure codes** = a versioned catalogue (code, name, severity, framework, detection, remediation); findings reference codes; the manifest records which codes were checked.

## NEXT (open work)
### Framework platform (start here once frameworks are supplied)
- [ ] For each framework the owner supplies: write a short spec (what it checks, findings, risk/failure codes), implement as a plugin with tests, update STRUCTURE.mf/SUMMARIES.md.
- [ ] Define the `Framework` interface + registry; port CAL, FA, FSVE, PDE, FORGE onto it (behaviour-preserving, covered by the existing suite).
- [ ] Artifact abstraction (code / directory / spec / document) and a `scan` command that runs registered frameworks over an artifact without LLM generation.
- [ ] Risk & failure-code catalogue (data files + loader + validation) and manifest section listing codes checked.
- [ ] Public API module `aionsystem_test.api` + docs for LLM-plugin use (tool schema, JSON contract, exit codes).
- [ ] Remove `input()` prompt from `magnify` library path (add `assume_yes`/non-interactive mode) for plugin/CI use.

### Quality follow-ups
- [ ] Run `mutmut` (config now in `pyproject.toml` `[tool.mutmut]`, extra `.[mutation]`) and record a real kill rate; add tests for survivors.
- [ ] `CI`: workflow added (`.github/workflows/ci.yml`, py3.10–3.13); verify it passes on GitHub after first push.
- [ ] Expand the stage taxonomy (`stages.py`) beyond the five stages/10 tools as new frameworks land.
- [ ] Hypothesis/atheris: run the atheris harnesses under real libFuzzer for longer sessions (they currently run on a fixed corpus in CI).

## DONE (2026-12-13 session)
**P0 — repo was broken, now green** — renamed `forge_audits.py`→`forge_audit.py`; tests import `aionsystem_test.*`; collection errors fixed. Baseline at start: 326 pass / 110 fail, with 45 of 50 test files testing local mock copies instead of the package.
**Part F — every test now exercises real code** (unit, contract, property, integration, survivability, observability, isolation, mutation, regression, performance, security, cleanliness). Shared helpers: `tests/helpers.py`, `tests/conftest.py` (`amplify_env` fixture).
**Decisions implemented**
- D1: CRITICAL findings block by default; `block_on_critical` policy (`Config`, `AIONSYSTEM_BLOCK_ON_CRITICAL`, `merge_gate_registers`, `build_register`); relaxed → `HUMAN_REVIEW`.
- D2: merged FORGE verdict declares council weighting; bypassed runs say BYPASSED / "NOT evidence the code is clean" / `HUMAN_REVIEW`.
- D3: validation uses `ValueError` via `_validation.require` — no `assert` left in the package (test + bandit B101 baseline 0; verified under `python -O`).
**Bugs/robustness fixed** — `Config` validates Literal fields; `schema_version` on all public result types; atomic manifest write; failed PyPI lookups not cached, with distinct failure reasons, per-package locks and a bounded cache; gates tolerate lone surrogates/null bytes/deep nesting (found by fuzzing); PDE hashes accept surrogates; `load_previous_ev` rejects booleans; CLI no longer lets argparse defaults override `AIONSYSTEM_*` env vars; nested `None` serialises as `null`; `--json-output` = pure JSON on stdout (human text → stderr); `magnify` fence parsing no longer strips a character set; `amplify` commits files ending in a newline, computes F_x from failed sandbox installs, writes its fallback file into `manifest_dir` (not cwd).
**Logging** — stdlib logging in cal_gate, manifest, llm, pypi_checker; `NullHandler` on the package logger.
**Housekeeping** — version reconciled to **1.4.0** (`__init__`, `pyproject`, manifest `engine_version`); dev extras declared in `pyproject.toml`; coverage config in `pyproject.toml` (floor 85%, actual 95%); README rewritten (fixed broken code fence, new env vars, exit codes, dev workflow); stray `# FILE:` headers removed; `tox.ini` moved to repo root; `pip-audit` replaces `safety`; `.gitignore` fixed.
**State:** 651 passed, 1 skipped, 0 failed; branch `claude/gracious-brahmagupta-a58w52`.
