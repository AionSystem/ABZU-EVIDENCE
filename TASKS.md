# TASKS.md — Living task list
Status: `[ ]` todo · `[~]` in progress · `[x]` done. Add new work to the right section; move finished items to **Done** with the date.
Companion files: `STRUCTURE.md` (repo map) · `SUMMARIES.md` (what each file does) · `CHANGELOG.md` (history).

## NORTH STAR (owner's direction, 2026-12-13)
`abzu-evidence` is a **universal PyPI package**: any Python developer can point it at their code and get tests built *and* the code tested. It is also meant to become an **LLM plugin** (tool/MCP-style), so everything must be usable programmatically, non-interactively and with machine-readable output. Scope will grow to **risk and failure codes**: code, frameworks and documents are run through it and the test/assurance suite is built up from the result. The owner has **30+ proprietary frameworks** to supply; each will be implemented as code. The owner is building this out over the next month.

Design rules that guide every decision:
1. **Safe by default, configurable by policy** — must be useful to a stranger without our internal conventions.
2. **Frameworks are plugins**: a common `Framework` interface (id, version, `applies_to(artifact)`, `run(artifact) -> FindingsRegister`), a registry, tiers/profiles, and risk/failure-code catalogues as data. CAL, FA, FSVE, PDE, FORGE become the first plugins (today they are hard-wired in `amplify.py`).
3. **Artifacts are not only Python source**: add an artifact abstraction (code file, directory, framework spec, document/markdown).
4. **Library/LLM-friendly API**: stable public API (`abzu_evidence.api`), typed results, pure-JSON stdout, no `input()` in library paths, no cwd side effects, documented exit codes.
5. **Risk & failure codes** = a versioned catalogue (code, name, severity, framework, detection, remediation); findings reference codes; the manifest records which codes were checked.

## TWO-MONTH PLAN (owner's direction, 2026-12-14) — nothing below is started
Owner's intent: build at volume (10,000+ tests) because the more tests exist, and the more kinds of test are thought of, the more grounded the work becomes and the better the proof that it was tested. Real work (games, MMORPG back ends and middleware) will sit on this foundation. Order matters: items earlier in the list unblock later ones.

### A. Test taxonomy framework (first: it tells us what we are not testing)
- [~] **A1 Test taxonomy spec**: draft **filed** as `frameworks/testing/TESTING-FRAMEWORK-v0.5.md` (owner's file: 47 candidate axes, red team R1-R40, `UnifiedSpec` skeleton, stage mapping) with a guard test that executes its Python block. The owner is writing the next version; the work list is in `frameworks/FRAMEWORK-TASKS.md` §3.1 (TESTING FRAMEWORK → v0.6). The catalogue must give each test kind an id, definition, what it can and cannot prove, an example and how coverage of it is measured, with epistemic tags.
- [ ] **A2 Coverage-of-kinds report**: a command that tallies which taxonomy kinds a project has tests for and which are empty, so a gap is visible rather than assumed. Honest rule: an empty kind is reported as "not covered", never silently skipped.
- [ ] **A3 Test count means distinct checks.** Keep two numbers: collected cases (including parametrized) and distinct behaviours checked. Do not quote a count as strength; pair it with mutation score (T5) and kind coverage (A2).
- [ ] **A4 Volume plan to 10k+**: grow by taxonomy kind and by module, not by copying. Every new batch must kill a mutant or pin a recorded finding; generated tests are accepted only if they add mutation score.
- [ ] **A5 Rename `covered` to `tool_present`** in `stages.py` / `coverage_by_stage` (finding S2, D114, confirmed: `covered = len(installed_in_stage) > 0` only means a tool is importable). Needs a stage schema bump (1.1 to 1.2) and manifest/regression-snapshot updates; until a stage's check actually runs its evidence status is `NOT_ASSESSED`.
- [ ] **A6 Stages as named profiles** (Q47): after the taxonomy data file exists, each of the five stages (FlagShip, Integrity, Security, Survivability, Cleanliness) becomes a profile of axis values and `stages.py` references the profile id. Cleanliness needs new quality values (reproducibility, supply-chain integrity) first.
- [ ] **A7 Instrument vs subject role**: add the role to the report so a run says whether an artifact was the thing tested or the thing used to test (generated tests are instruments; Integrity/mutation testing makes the test suite the subject).
- [ ] **A8 Port the spec's validation rules into the package** (`abzu_evidence`, a `taxonomy` module) once the data file is stable, each rule with red-team, invariant and mutation-check coverage; three-way status maps onto the existing `gate_status` and exit code 3.
- [ ] **A9 Resolve open source checks**: ISTQB v4 types, SWEBOK V4.0 objectives, ISO/IEC 25010:2023 primary copy, ISO/IEC/IEEE 29148 for documents, textbook sources for axes 19-22 (spec §8).

### B. Shared report and universal scoring core (spec before code)
- [ ] **B1 One report schema** (JSON, versioned): score, inputs, spec version, method, uncertainty mass, ceiling, what was not checked, declared bypasses, seal. Every tool (abzu-evidence, certus, sandbox, calibration) emits it so scores can be tallied. Base it on `certus-report-v1.2.json` from the CERTUS repo.
- [ ] **B2 Universal core spec** (one page first): claim, evidence (source, reliability, age, corroboration), weighted combination, uncertainty mass, epistemic ceiling, calibration record, seal. Domain adapters carry everything domain-specific. Adapters planned: crisis reports (CERTUS), test evidence (abzu-evidence), game telemetry and cheat reports.
- [ ] **B3 Numeric determinism rules** in the spec (IEEE-754 doubles or fixed-point, fixed operation order, canonical rounding) so Python and Rust give identical numbers.
- [ ] **B4 Golden test vectors**: published inputs with exact expected outputs; any implementation must match all of them. These are the main proof of "anyone gets the same numbers".
- [ ] **B5 Python reference implementation** of the core, then run two real domains through it before any Rust is written (the abstraction must hold for both).
- [ ] **B6 FSVE rebuild** inside the core: math check, red-team, golden vectors. Replace `fsve_score.py` placeholder only when this passes.
- [ ] **B7 Balance and calibration framework** (owner is writing it): calibration log, predicted vs observed outcomes, published error rates, so a score has a measured meaning, not only a reproducible one.

### C. CERTUS engine review (repo `AionSystem/CERTUS-ENGINE`, read-only here)
Findings from the 2026-12-14 read; fix before reuse:
- [ ] **C1** Smoke test check fails: `scoreWithNLP` returns an object with no `dci` when the report has no reporter id (20 of 21 pass, README says 21 pass).
- [ ] **C2** `test/certus-engine.test.js` loads a file that does not exist (`certus-engine-v3_2_1-merged.js`) and crashes against v3.2.2; the smoke test file is named `.test.js.js`.
- [ ] **C3** Version sprawl: v3.2.0 and v3.2.1 are byte-identical and v3.2.1 still labels itself 3.2.1; `README.md` equals `CERTUS.md`; README table of contents still says v3.2.1; schema targets 3.2.1. Keep one canonical engine file.
- [ ] **C4** License files: `LICENSE` (1 KB, probably not the full text) and `Apache License` both exist; make it one correct Apache-2.0 file.
- [ ] **C5** Mine CERTUS for the universal core (B2): which parts are domain-specific (decay curves, infrastructure multipliers, clusters) and which are general.

### D. Multi-language and engine integration (after B5 passes)
- [ ] **D1 Rust core** implementing the spec, verified against every golden vector from B4.
- [ ] **D2 Python bindings** (PyO3 + maturin) published on PyPI; the pure-Python reference stays as the oracle.
- [ ] **D3 C ABI** for the C frontend, Godot (GDExtension) and Unity (native plugin).
- [ ] **D4 Game back-end test kit**: server-authoritative state validation, cheat-report scoring, economy invariants, desync and replay tests, load tests, using the taxonomy (A1) as the checklist.

### E. Carried-over hardening that supports the volume work
- [ ] T5 mutation score of generated tests (needed by A4) · T13 `verify` command and T14 calibration record · T19 external time anchor · signed seals (S2) · container sandbox end-to-end run on a machine with Docker.
- [ ] Owner: token hygiene, private vulnerability reporting, yank 0.1.0, confirm the CI badge turns green on the renamed repo.

## AFTER THE FIRST RELEASE (2026-12-14)
- [x] `abzu-evidence 0.1.0` published (alpha). README, honest state and gate table updated (T6, T8 done in the README; T6 table can still be extended per spec section).
- [x] **0.1.1 packaging cleanup (done and published):** declare the license as an SPDX string (`license = "Apache-2.0"` plus `license-files`, needs `setuptools>=77`) and drop the deprecated license classifier; setuptools warns it will stop working after 2027-02-18.
- [ ] **Token hygiene (owner):** delete the account-wide PyPI tokens (the first-upload one and the old STP one); create project-scoped tokens or use Trusted Publishing (`RELEASING.md`); two-factor on.
- [ ] Merge the first-release PR so `.github/workflows/publish.yml` is on `MASTER` before relying on Trusted Publishing.

## PROPOSED FROM THE QWEN REVIEW (2026-12-14) — awaiting owner confirmation
Each item says whether I **verified it in this repo** (V), could only **read it as a claim** (C), or **disagree** (X). Nothing below is started except T1.

### Verified in the repo (V) — do first
- [x] **T1 Badge numbers.** README badge URLs rendered 891 tests / 35 specs while the alt text said otherwise (my earlier text replacement missed the `__` escaped form). Fixed; new guard test `test_readme_badge_numbers_match_their_alt_text_and_the_real_spec_count`.
- [x] **T2 (done 2026-12-14, ships after 0.1.0) Exit-code and verdict contract: exit 3, manifest schema 1.5 `gate_status`, FORGE `NOT_ASSESSED`.** A BYPASSED or HUMAN_REVIEW result is `action_taken="WARN"` and the CLI exits 0, so a CI that does not parse the JSON sees green. Add distinct exit code(s) (UVM table: 3 = needs review / unproven), and a manifest three-state per gate: ENFORCED / NOT_REQUESTED / BYPASSED.
- [x] **T3 (done 2026-12-14 for 0.1.1: manifest `run_context` = model requested and reported, sampling, environment, config digest, spec pins with SHA-256 and honest EXACT / DIFFERENT_VERSION / NOT_SUPPLIED; still not pinned: a model digest (no API provides one) and post-run installed package versions) (definitions done: `THREAT-MODEL.md`, 2026-12-14; pinning model/package/spec hashes into the seal still open) Define "sealed", "sandboxed", "CONDITIONAL" in `THREAT-MODEL.md`.** The manifest seal is an unkeyed SHA-256 in a JSON file (a log, not a seal); sandboxed means venv unless `--sandbox container` is verified. Pin into the seal: model id/digest, sampling params, resolved package versions, PyPI fetch times, spec file hashes.
- [x] **T4 (done 2026-12-14 for 0.1.1) Magnify provenance (slopsquatting): project age, release count, look-alike distance to a curated popular list; HIGH withheld by default; `--provenance-policy`; declared bypasses in the manifest; diamond hunt now off by default. Not done: download floor and maintainer history (no allowed stable source).** Original item: **Magnify provenance (slopsquatting).** Freshness is not authenticity: a newly registered squat is maximally fresh. Add first-release age, download floor, edit distance to popular names, record CONDITIONAL/PERMISSIVE resolutions as bypasses in the manifest; consider default `enable_diamond_hunt=false` until then.
- [ ] **T5 Amplify measures a gameable number.** The LLM writes and fixes tests until a pass rate is met. Add: count of assertions, reject tests with no assertion/skip/xfail, and a **mutation-score delta before/after** on a real target (mutmut or `tools/mutation_check.py` generalised). Pass rate stays a hygiene metric.
- [ ] **T6 Per-gate implementation matrix** (gate | spec version | implemented scope | placeholder/bypass surface) in README. Today README says frameworks are "not implemented as code" while CAL/FA/FORGE gates run.
- [ ] **T7 Snapshots must not carry verdict semantics.** `tests/regression` snapshots contain BLOCK/PASS text; assert verdict enums with hard assertions outside snapshots (check that tests/unit/test_policy.py already pins them, then say so).
- [ ] **T8 README wording:** "ensures you first cover" -> "prioritises"; tagline vs "missing packages"; define FlagShip, FORGE, POLY-ENGINEER at first use.
- [x] **T9 UAIRF defects confirmed in the filed spec:** D96 (§7.8 "one of three" vs §16.9) and D97 (severity / HARD-GATE undefined; §2 has no severity). Logged in `frameworks/review/README.md`.

### Claims I could not verify (C) — need the artifact
- [x] **T10 STP findings, reproduced (2026-12-14) from `AionSystem/SOVEREIGN-TRACE-PROTOCOL` @ 21ff70f** (scratch copy; PyPI queried):
  - **Leap-year witness: CONFIRMED by execution.** `stamp(..., 2028-07-24)` returns `Day Out of Time`, and 2028-07-25 also does; 2027-07-24 and 2029-07-24 correctly return `Day 28, Cosmic Moon 13/13`. The guard `delta >= 364` is reachable in every leap year. Needs FROZEN-5.0 (first affected date 2028-07-24; no existing stamp is affected).
  - **License contradiction: CONFIRMED.** pyproject and PyPI say `Apache-2.0 OR GPL-3.0-or-later`; README and `LICENSE_*.md` say CC BY-ND 4.0 (.md) + AGPL v3 (.py) + commercial. Resolve before importing.
  - **PyPI: Qwen was stale.** `stp-protocol 4.0.0` IS on PyPI and its `sovereign_trace_stamp.py` is byte-identical to the repo's; `sovereign-trace` (old name) is still 2.0.0.
  - **Broken console scripts: CONFIRMED.** I built the wheel and installed it in a clean venv: `stp` / `sovereign-trace` crash with `ModuleNotFoundError: sovereign_trace_stamp` because the module is installed as `sovereign_trace.sovereign_trace_stamp`. `from sovereign_trace import stamp, verify` works. Six of the repo's test files cannot import from a clean checkout for the same reason.
  - **New: the documented file-integrity procedure fails on the unmodified file.** The file says hash it and compare with `_FROZEN_FILE_SHA256`. The file's SHA-256 is `a5e8da56...`, the declared value is `8962b37c...`. The declared value IS reproducible if `_FROZEN_FILE_SHA256`'s own value is first replaced with `SET_AT_RELEASE_TIME` (I checked). The procedure text should say so.
  - **Test status after a path workaround (`PYTHONPATH=sovereign_trace:.`):** 720 passed, 11 failed, 2 errors; the failures may come from the module being imported under two names (not diagnosed). README claims 82 checks passing.
  - Test-count (87 vs 82), stale candidates and the anchor timestamp: **not re-checked yet**.
- [x] **T11 (partly) Constitution v3.0 filed and checked** (`frameworks/constitution/`): F1 -> D98, F2 -> D99, F3 -> D100, F4 -> D101 confirmed in the text; F5 not confirmed. Engine checks D102-D106. Still open: the canonical text hash (Q45), and the AMEND-43..68 list. Original item: F1-F5 (v2.2 floor pin, placeholder hash links, authorization credential, bootstrap panels). Not supplied to me; file the three volumes verbatim, then verify.
- [ ] **T12 External facts** quoted by the chat (hallucination rates, DO-254/ISO 26262/DNV/FDA/EU dates, tool names). Treat as leads; verify each before it goes into any document.

### Agree in principle (build order)
- [ ] **T13 `verify` command.** `abzu-evidence verify dossier.json`: re-check seal, spec hashes, re-run the deterministic subset. Before any new gate.
- [ ] **T14 Calibration record** of the instrument: seeded defects injected vs caught, false-pass rate, verdict reproduction across reruns (extend `tools/mutation_check.py`). Publish the numbers with their limits.
- [ ] **T15 Kernel before gates.** One producer tag on every manifest field (mechanical / LLM-inferred / human-judged); one severity model and a definition of "consequential" (closes D40/D56/D77/D97); a framework maturity registry SPEC_STORED -> SCHEMA_ENCODED -> LINT_ACTIVE -> GATE_ENFORCED -> CALIBRATED recorded in the manifest.
- [ ] **T16 Library schema-agreement pass** across the 42 filed files (status vocabularies, severity, record templates).
- [ ] **T17 Calibration suites from specs:** UAIRF §23 (60 scenarios) and Constitution §32 become fixtures with expected distinctions.
- [ ] **T18 One behavior-lane spike** (endpoint adapter -> battery with oracles taken from spec clauses or signed gold items -> sealed dossier). Decision needed first (see X1).
- [ ] **T19 External time anchor** (RFC 3161 TSA or chain anchor) before any "court-grade time" claim.

### Disagree or caution (X)
- **X1 The pivot.** I agree the evidence layer is the defensible product. I do **not** agree to rewrite magnify/amplify or to start several lanes at once: choose ONE wedge (suggest: the behavior-lane spike T18 plus `verify` T13 plus the calibration record T14), and treat everything else as parked.
- **X2 Semiconductor / cocotb** is a plausible later wedge, not a task now.
- **X3 "Take it to court" / Daubert.** I cannot assess admissibility; a lawyer must. Until then do not write court-grade or regulator-ready claims in the README.
- **X4 The chat's praise and comparisons** ("strongest artifact", "ahead of Anthropic and OpenAI") are not evidence. Use the checkable findings, ignore the rest.
- **X5 Scope.** I have added a lot in two days (sandbox port, 42 filed specs). No new framework or subsystem until T2, T3, T13 are done and one external application exists.

## PLAN: building STP into abzu-evidence (proposed, nothing implemented)
1. **Do not vendor yet.** The license is contradictory (above). Depend on it as an optional extra `pip install abzu-evidence[seal]` -> `stp-protocol==4.0.0` (zero dependencies), imported as `from sovereign_trace import stamp, stamp_batch, verify`, never through its console scripts.
2. **A `SealProvider` interface in the manifest**, default `sha256-canonical` (today's unkeyed seal), optional `stp-frozen-4.0`. The manifest records `seal_scheme`, STP version, and the SHA-256 of the installed `sovereign_trace_stamp.py` (hash of the file with the sentinel replaced, per the finding above), so a reader knows what sealed it.
3. **What STP adds and what it does not.** It adds a frozen, zero-dependency format, triple-time labels, the Genesis anchor and `stamp_batch` (one timestamp for a whole gate run). It does not add authenticity or time attestation (its own docs say so): SHA-256 plus a local clock is tamper-evidence only. External time (RFC 3161 or a chain anchor) stays task T19.
4. **Check the version separately.** `verify()` binds the module's version, not the stamp's `version` field, so the dossier must compare the version itself.
5. **Calendar defect first.** Pin to the 4.0.0 file but treat Dreamspell strings as unattested until FROZEN-5.0 exists; add the 2028-07-24 case as a known-defect test in our suite, not a patch.
6. **Then** `verify dossier.json` (T13) re-checks both seal schemes.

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
- [ ] For each framework the owner supplies: write a short spec (what it checks, findings, risk/failure codes), implement as a plugin with tests, update STRUCTURE.md/SUMMARIES.md.
- [ ] Define the `Framework` interface + registry; port CAL, FA, FSVE, PDE, FORGE onto it (behaviour-preserving, covered by the existing suite).
- [ ] Artifact abstraction (code / directory / spec / document) and a `scan` command that runs registered frameworks over an artifact without LLM generation.
- [ ] Risk & failure-code catalogue (data files + loader + validation) and manifest section listing codes checked.
- [ ] Public API module `abzu_evidence.api` + docs for LLM-plugin use (tool schema, JSON contract, exit codes).
- [ ] Remove `input()` prompt from `magnify` library path (add `assume_yes`/non-interactive mode) for plugin/CI use.

### Quality follow-ups
- [ ] **Sandbox v0.2:** run the container end-to-end test and a real `amplify --sandbox container` on a machine with Docker/Podman; periodic orphan sweep timer; zstd compression of sealed days; pipe_in/pipe_out channels; graceful shutdown signals; decide Q41-Q43; Windows/WSL backends only if the Reader pipeline arrives.
- [ ] **Red team round 2 (open):** (a) real OS-level isolation for `amplify` (container / no-network namespace) — the static `safety_screen` is not a boundary; (b) key the manifest seal (HMAC) so it resists an adversary, not only accidents; (c) add the `Ctrl`-level allow-list for `magnify`'s `input()` prompt; (d) convert the remaining mock-only suites (`test_cli`, `test_chaos_llm`, `test_chaos_pypi`, `test_amplify_integration`) to real loopback-server tests where practical — `pytest -m mocked` lists them; (e) run the container end-to-end test on a machine WITH Docker/Podman (it is skipped in the cloud session) and a real end-to-end `amplify` run (venv + pip + pytest) in CI as a `slow` real test; (f) typosquat/slopsquat check: a hallucinated name that happens to exist and is fresh still passes the freshness gate.
- [ ] Run `mutmut` (config now in `pyproject.toml` `[tool.mutmut]`, extra `.[mutation]`) and record a real kill rate; add tests for survivors.
- [ ] `CI`: workflow added (`.github/workflows/ci.yml`, py3.10–3.13); verify it passes on GitHub after first push.
- [ ] Expand the stage taxonomy (`stages.py`) beyond the five stages/10 tools as new frameworks land.
- [ ] Hypothesis/atheris: run the atheris harnesses under real libFuzzer for longer sessions (they currently run on a fixed corpus in CI).

## DONE (2026-12-13 session)
**P0 — repo was broken, now green** — renamed `forge_audits.py`→`forge_audit.py`; tests import `abzu_evidence.*`; collection errors fixed. Baseline at start: 326 pass / 110 fail, with 45 of 50 test files testing local mock copies instead of the package.
**Part F — every test now exercises real code** (unit, contract, property, integration, survivability, observability, isolation, mutation, regression, performance, security, cleanliness). Shared helpers: `tests/helpers.py`, `tests/conftest.py` (`amplify_env` fixture).
**Decisions implemented**
- D1: CRITICAL findings block by default; `block_on_critical` policy (`Config`, `ABZU_BLOCK_ON_CRITICAL`, `merge_gate_registers`, `build_register`); relaxed → `HUMAN_REVIEW`.
- D2: merged FORGE verdict declares council weighting; bypassed runs say BYPASSED / "NOT evidence the code is clean" / `HUMAN_REVIEW`.
- D3: validation uses `ValueError` via `_validation.require` — no `assert` left in the package (test + bandit B101 baseline 0; verified under `python -O`).
**Bugs/robustness fixed** — `Config` validates Literal fields; `schema_version` on all public result types; atomic manifest write; failed PyPI lookups not cached, with distinct failure reasons, per-package locks and a bounded cache; gates tolerate lone surrogates/null bytes/deep nesting (found by fuzzing); PDE hashes accept surrogates; `load_previous_ev` rejects booleans; CLI no longer lets argparse defaults override `ABZU_*` env vars; nested `None` serialises as `null`; `--json-output` = pure JSON on stdout (human text → stderr); `magnify` fence parsing no longer strips a character set; `amplify` commits files ending in a newline, computes F_x from failed sandbox installs, writes its fallback file into `manifest_dir` (not cwd).
**Logging** — stdlib logging in cal_gate, manifest, llm, pypi_checker; `NullHandler` on the package logger.
**Housekeeping** — version reconciled to **1.4.0** (pre-publication; the first PyPI release restarts at 0.1.0) (`__init__`, `pyproject`, manifest `engine_version`); dev extras declared in `pyproject.toml`; coverage config in `pyproject.toml` (floor 85%, actual 95%); README rewritten (fixed broken code fence, new env vars, exit codes, dev workflow); stray `# FILE:` headers removed; `tox.ini` moved to repo root; `pip-audit` replaces `safety`; `.gitignore` fixed.
**State:** 651 passed, 1 skipped, 0 failed; branch `claude/gracious-brahmagupta-a58w52`.
