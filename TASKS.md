# TASKS.md — Living task list
Status: `[ ]` todo · `[~]` in progress · `[x]` done. Add new work at the bottom of the right section; move to Done with date.

## P0 — Repo is currently broken
- [ ] **Fix import mismatch:** `amplify.py`, `magnify.py`, `manifest.py` import `.forge_audit` but file is `forge_audits.py`. Rename file to `forge_audit.py` (matches docs/tests) — then verify `import aionsystem_test.amplify`.
- [ ] **Fix test import paths:** `tests/conftest.py` and tests use `from src.xxx import …`; package is `aionsystem_test`. Switch to `from aionsystem_test.xxx import …` (+ `pip install -e .`). Also `conftest.py` imports `ForgeAuditResult`/`LLMResult` from `pde_types`, where they don't live.
- [ ] Get `pytest tests/` collecting and report the real pass/fail baseline.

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
- [x] 2026-12-13 — Read full repo; created STRUCTURE.mf, SUMMARIES.md, TASKS.md; logged in CHANGELOG.md.
