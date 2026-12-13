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
**Owner direction (2026-12-13): do NOT turn frameworks into code yet.** First update/straighten the specs; every framework must be **standalone** (no required dependency on other frameworks). CAL needs a **v0.4**; FSVE must be **rebuilt from scratch** (the current `fsve_score.py` is a placeholder built from changelog text). The spec work list, the standalone acceptance checklist (S1–S8), the audit of the supplied specs and the owner-decision list (Q1–Q9) live in [`frameworks/FRAMEWORK-TASKS.md`](frameworks/FRAMEWORK-TASKS.md). Code items below wait for signed-off specs.
**Supplied so far (2026-12-13):** `coding/`: PRAXIS v0.7, CAL v0.2, CAL v0.3, FUNCTIONAL-ARCHITECTURE v4.0, POLY-ENGINEER v2.2 · `governance/`: SBUP v1.1.0 (supersedes VUP/SBD) · `prompts/`: DUAL-HELIX v2.0. **Batch 8: Structural Grammar v1.0 (foundation; D67 purpose-metric dependency, Q36/Q37), LEGAL v3.1, UAIRF v1.1 (read in part), Keystone Descent v1.6; D67–D78, Q36–Q40.** **Batch 7: PDE v0.6 (authoritative spec for `pde_types.py` — package diverges, D53/Q31), MPTE v1.2, PCE v0.1, OCTOPUS v1.3, PLIMSOLL v1.1.0 (severity bright lines, R-codes, three-role gate); D53–D66, Q31–Q35.** **Batch 6: LUDIC v5.1, RESEARCH v3.1 (countable confidence formula — candidate basis for the package score, Q28), WHY PROTOCOL v0.4 (floors as failure root-cause taxonomy, Q29); D43–D52, Q27–Q30.** **Batch 5: BUILD PROTOCOL v1.0, BEDROCK PROMPTING PROTOCOL v1.0, CURRENT RIDER v3.1, BEDROCK RED-TEAM v3.1, ADVOCATUS DIABOLI v0.9 — the Bedrock prompt directives are the first ready-made LLM-plugin system-prompt content; D32–D42, Q22–Q26 in `frameworks/FRAMEWORK-TASKS.md`.** **Batch 4 (`review/`): TEF v0.3 and PKPF v0.6 — document-review frameworks (claim source-tagging; review-coverage tracking), the first material for the "documents and frameworks" review path. Needs ASRF v0.5 + TEF Research Ledger (unsupplied). D20–D31, Q19–Q21 in `frameworks/FRAMEWORK-TASKS.md`.** **Batch 3 (`scoring/`, `math/`): SCORING BEDROCK v0.6 (replaces the now-shelved FSVE — FSVE v4.4 + EXTENSIONS v2.0 kept as reference), USR v1.0, RMF v0.6. `fsve_score.py` is a placeholder that does NOT implement FSVE v4.4 (D14); its fate follows Scoring Bedrock (no code until the specs are signed off).** Next uploads go into new domain subfolders; update `frameworks/README.md` index + the folder README (a test enforces this).
**Rulings needed from the owner on discrepancies** (details in `frameworks/coding/README.md` §5):
- [x] D1/D8: source text for FTT-1..14, CAL-01..10, ECI-01..10 and the Lens map **now supplied** (PRAXIS v0.7, CAL v0.2). New findings D10–D13 (CAL v0.3 silently dropped four v0.2 constraint lines; CAL v0.2's FTT copies are condensed vs PRAXIS; trigger-wording drift; cited-version drift) — see `frameworks/coding/README.md` §5 and `frameworks/FRAMEWORK-TASKS.md`.
- [ ] D2/D3: which tier table is authoritative? CAL v0.2 and v0.3 agree with each other; **POLY-ENGINEER §3.2 is the outlier** (HIGH and MEDIUM differ). CAL §10 also contradicts itself on "all 20 CAL checks".
- [ ] D4: FA's Pre-Check has 13 FTT blocks (no FTT-5) but POLY-ENGINEER counts 14 — is FTT-5 (Turing Check) intentionally excluded at function level?
- [ ] D6: **re-map `cal_gate.py` check ids to the spec** (e.g. loop-invariant → FTT-4, precondition → FTT-6, bare-except → FTT-2/SECH, complexity annotation → FTT-CAL-07) so findings cite real spec checks; update tests/snapshots accordingly.
- [ ] D7 / Q10: decide scope of POLY-ENGINEER roles/personas (`--role`, registry, 11 personas) for this package. Owner said "drop the Pioneer framework" — no such framework exists in the repo; asked whether POLY-ENGINEER was meant (nothing removed).
- [ ] Implement FA: FQI scoring, metadata-schema validation, anti-pattern scan (currently only FTT-11/13/14 keyword checks).
- [ ] Implement the tier→BLOCK/WARN/LOG_ONLY mapping from the specs (currently decided by FORGE DCG).
- [ ] Provide the Pre-Check v1.2 as a deployable prompt block for `amplify`/LLM-plugin use.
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
