# TASKS.md — Living task list
Status: `[ ]` todo · `[~]` in progress · `[x]` done. Add new work at the bottom of the right section; move to Done with date.

## P0 — Repo is currently broken
- [x] (2026-12-13) **Fix import mismatch:** `amplify.py`, `magnify.py`, `manifest.py` import `.forge_audit` but file is `forge_audits.py`. Rename file to `forge_audit.py` (matches docs/tests) — then verify `import aionsystem_test.amplify`.
- [x] (2026-12-13) **Fix test import paths:** `tests/conftest.py` and tests use `from src.xxx import …`; package is `aionsystem_test`. Switch to `from aionsystem_test.xxx import …` (+ `pip install -e .`). Also `conftest.py` imports `ForgeAuditResult`/`LLMResult` from `pde_types`, where they don't live.
- [x] (2026-12-13) Get `pytest tests/` collecting. Fixed: unescaped docstring quote in test_fa_gate.py, `deal.inv` misuse (2 files), `register_profile` import, missing `atheris` install.
- [ ] **Baseline: 450 collected → 326 pass, 110 fail, 13 skip.** Triage the 110 failures (tests vs code). Do in parts:
  - [ ] Part A: test_pde_types.py (~38 fails; likely `build_finding`/`build_register` signature drift)
  - [ ] Part B: test_forge_audit.py (~19 fails)
  - [ ] Part C: config / llm / pypi_checker / scanner / fsve / fa_gate / cal_gate unit fails
  - [ ] Part D: regression, integration, property, isolation, performance fails
  - [ ] Part E: tooling-dependent (bandit, safety, coverage gate) — may need env/tool setup, not code fixes

## P1 — Consistency
- [ ] Reconcile versions: code/pyproject = 1.3.0, CHANGELOG = 1.4.0; module docstrings say 1.4. Pick one, bump `__init__.py`, `pyproject.toml`.
- [ ] Declare test deps properly (`pyproject` dev extras vs `requirements.txt`; tests need hypothesis, responses, freezegun, syrupy, deal, etc.).
- [ ] Remove stray `# FILE: /workspace/...` header lines in tests/config files; move `pytest.ini`/`.coveragerc` to repo root so they apply (`source = src` path check).
- [ ] README: code fence for install block is broken (config table is inside it).
- [ ] Audit whether tests exercise real package code or only local mock helpers (e.g. regression, observability tests define their own functions).

## P2 — Coverage gaps
- [ ] Direct tests for `cli.py`, `magnify.py`, `amplify.py` (currently only indirect/integration).
- [ ] CI workflow (GitHub Actions): lint, pytest, coverage ≥85, bandit.

## P3 — Ideas / future (add here as we plan features)
- [ ] _(to be filled as we decide what to build)_

## Done
- [x] 2026-12-13 — P0 import + collection fixes (see CHANGELOG).
- [x] 2026-12-13 — Read full repo; created STRUCTURE.mf, SUMMARIES.md, TASKS.md; logged in CHANGELOG.md.
