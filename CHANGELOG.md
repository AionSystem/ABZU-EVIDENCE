# aionsystem-test — CHANGELOG

## Unreleased — 2026-12-13 (repo documentation pass)

- **Testing framework filed (2026-12-14):** `frameworks/testing/` holds the owner's Testing Framework v0.5 draft verbatim (`TESTING-FRAMEWORK-v0.5.md`) with a domain README (map, repo mapping, discrepancies D109-D115, open items). New guard test executes the spec's Python block and checks its documented behaviours. Framework count 47 specs in 12 domains. Owner questions Q47-Q49. Plan items A1, A5-A9 in `TASKS.md`; build item in `frameworks/FRAMEWORK-TASKS.md`.
- **README fixes from the spec's review (2026-12-14):** Usage now lists the real exit codes (0/1/2/3/70/130); test counts re-measured (2469 collected: 2316 real, 153 mocked; red-team is an overlapping tag).
- Added `STRUCTURE.mf` (repo map, import graph, known issues), `SUMMARIES.md` (per-file summaries) and `TASKS.md` (living task list).
- Audit findings recorded in TASKS.md (no code changed): `forge_audit` import vs `forge_audits.py` filename, tests importing `src.*`, version drift 1.3.0 vs 1.4.0.
- **P0 fixes:** renamed `forge_audits.py` → `forge_audit.py` (package now imports); tests now import `aionsystem_test.*` instead of `src.*`; fixed `conftest.py` imports (`ForgeAuditResult` from `forge_audit`, `LLMResult` from `llm`, `register_profile` via `settings`); escaped broken docstring quote in `test_fa_gate.py`; replaced misused `deal.inv` (function/method) with `deal.post` / class-level `deal.inv`; added root `pytest.ini`.
- **Parts A+B:** added `tests/helpers.py`; `ForgeAuditResult` is now frozen; `build_finding` rejects empty text; fixed test_pde_types / test_forge_audit expectations; 2 tests xfail pending design decisions. Result: 369 pass / 65 fail.
- **Part C (partial):** fixed test_cal_gate / test_config / test_fa_gate expectations (no src changes). Discovered 45/50 test files test local mock copies, not the package — new Parts F1–F6 in TASKS.md.
- **Part F1:** rewrote unit tests for fsve_score, llm, pypi_checker, scanner, stages, manifest to import the real modules (they previously tested local copies). tests/unit is now 100% real: 199 pass, 2 xfail. Overall 395 pass / 47 fail.
- **Part F2:** contract tests rewired to real code. Source changes: `Config` validates Literal fields in `__post_init__`; `schema_version` field added to PDEFinding/FindingsRegister/ScoreTensor/ForgeAuditResult and manifest (seal now covers it). conftest fixtures are factories. Real tamper tests added for manifest seal.
- **Part F3:** property tests (cal, forge, fsve, negative-space, pde, stages) rewired to real code with real invariants. Overall 423 pass / 40 fail.
- **Part F4:** integration tests rewritten against real gates/forge/manifest/magnify/amplify (41 pass). Overall 435 pass / 33 fail. Code smells logged in TASKS.md P2.5.
- **Part F5:** survivability/observability/isolation/mutation rewritten on real code. Source: atomic manifest write; failed PyPI lookups not cached; stdlib logging + NullHandler; `load_previous_ev` rejects bool. Overall 512 pass / 29 fail.
- **Part F6 (Part F complete):** regression/performance/security/cleanliness on real code. Source: gates tolerate lone surrogates / null bytes / deep nesting (found by fuzzing); PDE hashes use `surrogatepass`. Tooling: coverage config in pyproject (floor 80%), `pip-audit` replaces `safety`, bandit via `python -m bandit`. **Suite: 584 passed, 0 failed, 1 skipped, 2 expected failures** (was 326 pass / 110 fail at start; 45 of 50 files tested local mocks).
- **CLI tests + fixes:** 27 tests for `cli.main()`; fixed env vars being overridden by argparse defaults and nested `None` serialised as `{}`. Coverage 94% overall; gate floor raised to 85%, cli floor 90%.
- **Final cleanup (2026-12-13):** D1–D3 implemented (CRITICAL blocks by default w/ policy; verdict declares council weighting + bypass; `ValueError` instead of `assert`). pypi_checker: distinct failure reasons, per-package locks, bounded cache. cli: `--json-output` pure JSON on stdout. magnify/amplify fixes (fence parsing, trailing newline, F_x, fallback location). Version 1.4.0 everywhere. README rewritten; CI workflow, root `tox.ini`, mutmut config, dev extras. **651 passed, 0 failed, coverage 95%.** (683 with the frameworks guards.)
- **frameworks/ library (2026-12-13):** added `frameworks/` with `coding/` subfolder holding CAL v0.3, FUNCTIONAL-ARCHITECTURE v4.0 and POLY-ENGINEER v2.2 verbatim, plus `frameworks/README.md` (index) and `frameworks/coding/README.md` (check catalogues, tiers, discrepancies D1–D9, mapping to src, line-anchored reading guide). `tests/frameworks` (32 tests) keeps the index and anchors honest. No source changes.
- **Framework task file (2026-12-13):** added `frameworks/FRAMEWORK-TASKS.md` — the standalone rule (S1–S8), audit of the three supplied specs, build/update list (CAL v0.4, FSVE rebuild from scratch, FA, POLY-ENGINEER, NS frameworks), cross-cutting items, workflow and owner questions Q1–Q9. Records the owner's direction: specs first, no code yet; all frameworks standalone. Guards added to `tests/frameworks` (34 tests).
- **Frameworks batch 2 (2026-12-13):** filed PRAXIS v0.7 and CAL v0.2 (`coding/`), SBUP v1.1.0 (`governance/`), DUAL-HELIX v2.0 (`prompts/`) verbatim; READMEs for each; coding README gains §2A PRAXIS and §2B CAL v0.2 and discrepancies D10–D13 (CAL v0.3 silently dropped four v0.2 constraint lines; v0.2's FTT text is condensed vs PRAXIS; trigger-wording drift; cited-version drift); D1/D8 resolved by supply. FRAMEWORK-TASKS: audits of the four new specs, FSVE listed as a math-framework placeholder (rebuild from scratch, not reviewed), updated NS table, new questions Q10–Q13 (incl. unknown "Pioneer" framework — nothing removed). 86 doc-guard tests. No source changes.
- **0.1.1 (published to PyPI 2026-12-14):** collects everything since 0.1.0. **Fixes the published misleading verdict** (no gate requested read as `CONVERGED / PROCEED`). Added: exit code 3; manifest schema 1.5 with `gate_status`, `implemented_scope`, `needs_human_review`, `run_context` (model requested/reported, sampling, environment, config digest, spec pins), `package_provenance`, `declared_bypasses`; magnify provenance scoring that withholds HIGH-risk package names by default (`--provenance-policy`); diamond hunt off by default; `tools/pin_specs.py`; 10 more mutation-check bugs (39 total); THREAT-MODEL.md; license declared as an SPDX expression (`Apache-2.0` plus `license-files`; needs setuptools>=77) instead of the deprecated table and classifier. Behaviour change to note: `ABZU_ENABLE_DIAMOND_HUNT` now defaults to false, and HIGH-risk packages are no longer installed unless `--provenance-policy WARN`.
- **Exit-code and gate-status contract (2026-12-14, unreleased):** new exit code **3** = not a clean pass (a gate was BYPASSED or the verdict is HUMAN_REVIEW); the manifest (schema **1.5**) carries per-gate `gate_status` (ENFORCED / NOT_REQUESTED / BYPASSED / NOT_APPLICABLE / NOT_RUN / PLACEHOLDER), `implemented_scope` and `needs_human_review`, all covered by the seal. **Bug fixed:** with no gate requested (the default) FORGE returned `CONVERGED / EV_proxy 1.0 / PROCEED / ALLOW`, a clean-looking verdict from zero checks; it now returns `NOT_ASSESSED` (or `NOT_APPLICABLE` for magnify, which also stops recording itself as BYPASSED). Threat-model gaps K1, K2 closed and K5 mitigated. Released 0.1.0 does not have this; it ships in the next release.
- **Threat model (2026-12-14):** new `THREAT-MODEL.md` defines sealed (S0 manifest hash, S1 audit chain, S2 not implemented), sandboxed (L0-L3; the default venv is L1 and must be called an isolated venv, only a verified container is L2), STRICT/CONDITIONAL/PERMISSIVE and BYPASSED; lists assets, trust boundaries, 11 guarantees each tied to a test file, 12 non-guarantees, an attack-scenario table, and 9 known gaps tied to `TASKS.md`. Guard test `tests/frameworks/test_threat_model.py` checks the terms, that every cited test path exists and that the ids stay contiguous.
- **Published (2026-12-14):** `abzu-evidence` **0.1.0** is on PyPI (https://pypi.org/project/abzu-evidence/0.1.0/); verified by installing it in a clean environment. README rewritten for the published package: PyPI install, PyPI badge, a table of what each gate actually implements (CAL 6 of 59 checks, FA 3 checks, PDE v0.5-based, FORGE merge, FSVE placeholder, unkeyed seal), precise wording for 'isolation', 'Magnify' freshness and the pass-rate metric, exit-code limits in the honest-state table.
- **Licenses chosen (2026-12-14, owner's decision):** code **Apache-2.0** (`LICENSE`, `NOTICE`), specifications and documentation **CC BY 4.0** (`LICENSE-DOCS.md`), the name protected by a policy rather than the license (`TRADEMARK.md`). Replaces MIT from the earlier first-upload entry. Not legal advice. `RELEASING.md` rewritten with the exact PyPI Publishing fields and GitHub settings; repository is public so GitHub Actions is free for the publish workflow. The session was re-attached to the repository under its new name.
- **First-upload preparation (2026-12-14):** version restarts at **0.1.0** (alpha; 1.4.0 was the pre-publication internal line, whose entries below stay as history). Added `PYPI_README.md` (plain Markdown for PyPI, honest-state), clean plain-text `LICENSE` (it was wrapped in a Markdown code fence), classifiers and keywords, `MANIFEST.in`, a Trusted-Publishing workflow `.github/workflows/publish.yml`, `RELEASING.md`. The Dockerfile moved into the package (`src/abzu_evidence/data/`) so the wheel can build the sandbox image; built-in sandbox profiles are now JSON (they were silently not loading without PyYAML). Wheel and sdist build, pass `twine check`, and install and run in a clean virtual environment.
- **Renamed to ABZU-EVIDENCE (2026-12-14):** PyPI distribution `aionsystem-test` -> `abzu-evidence`, import package `aionsystem_test` -> `abzu_evidence`, command `aionsystem-test` -> `abzu-evidence`, environment variables `AIONSYSTEM_*` -> `ABZU_*` and `AION_PYPI_JSON_URL` -> `ABZU_PYPI_JSON_URL`. No compatibility alias (nothing was published under the old name). `AION` framework and design names (AION_SANDBOX, the filed specs, the author contact) are unchanged. Older entries below keep the old name. Guard: `tests/frameworks/test_naming.py`. The GitHub repository rename is done by the owner in settings; until then the old URL is still the live one.
- **STP and AI-CONSTITUTION repositories read (2026-12-14):** reproduced the sovereign-trace findings by running the code (Dreamspell leap-year defect on 2028-07-24/25, broken `stp` console script in the 4.0.0 wheel, contradictory licenses, documented file-hash procedure fails on the unmodified file) and corrected the earlier PyPI claim (`stp-protocol 4.0.0` exists). Constitution: D107 (declared hash not reproducible from any published artifact), D108 (engine repo's tests target v2.1 and 4 fail). Integration plan for STP written in `TASKS.md`.
- **Constitution filed (2026-12-14):** `frameworks/constitution/` holds THE CONSTITUTION v3.0 (Core, Rationale Notes, Provenance Ledger PDFs) and Constitutional Engine v2.2 verbatim, with a README (map, audit, discrepancies D98-D106, questions Q45-Q46). Checked against the text: the v2.2 floor pin in §29, six placeholder history hashes, the unverifiable authorization credential, the three-platform bootstrap gap. Ran the engine in a scrubbed environment: its self-test prints 4 FAIL yet exits 0; harmless inputs ('how elections work', 'kill a process') are halted. README badges fixed and guarded by a test; UAIRF defects D96-D97 logged.
- **Sandbox subpackage + frameworks filed (2026-12-13):** new `aionsystem_test.sandbox` (Python port of the owner's AION_SANDBOX design): profile schema with rules V-1..V-12 (+V-8b), registry, `ContainerBackend` (kernel-enforced, fail closed) and `ProcessBackend` (software-only, honest `not_enforced` list), concurrency manager with priority tiers, hash-chained audit log (seals, rotation, break/halt/declare/fork, second-medium copy), idempotent lifecycle with rollback, `python -m aionsystem_test.sandbox` operator CLI, `amplify --sandbox container` now routed through it. Filed verbatim: `frameworks/sandbox/` (Parts 1-7 + tree; 14 discrepancies D79-D92) and `frameworks/verification/` (UVM spec v0.6, code v0.4, mutation check; D93-D95); owner questions Q41-Q44. Red-team findings fixed in the new code: `extends` merge order, unhashable junk crashing validation, YAML nesting RecursionError, symlinked audit files (O_NOFOLLOW + atomic writes), CLI traceback on a missing file.
- **Invariants, oracle, mutation check, tool totality, container (2026-12-13):** methods taken from the owner's UVM v0.6 spec. New `tests/invariants/` (861 law-based tests: renaming, relocation, padding, comment irrelevance, monotonicity, determinism), `tests/oracle/` (differential tests against an independently structured reference), `tools/mutation_check.py` (29 injected bugs; 5 first-run survivors each got a real test), CLI tool-totality tests (real subprocess). Fixed: **I-1** `cal_gate` hid loops sharing a 20-line bucket (position-dependent false negatives), **T-1** Config ranges enforced at construction, **T-2..T-4** CLI never ends in a traceback (exit 2/70/130), validates threshold/num_tests, and no longer fails silently. New `container.py` + `docker/Dockerfile.sandbox` + `--sandbox container` (spec 18.6 flags, fails closed; end-to-end run unverified here). See `tests/README.md`.
- **Red team + real/mocked split (2026-12-13):** every test is now auto-marked `real` or `mocked` (`pytest -m real`); new `tests/redteam/` (228 tests, always real: genuine loopback HTTP server, real files, real pytest subprocess) attacks the package. Seven findings fixed: R-M1 unvalidated LLM package names reached the PyPI URL and `pip install` argv (new `is_valid_package_name`, `rejected` on `MagnifyResult`, `pip install --`); R-A1 LLM-written code ran unscreened (new `safety_screen.py`, refusal before execution); R-A2 generated tests inherited host secrets (`_sandbox_env`); R-A3 absolute/`..` dirs escaped the sandbox and symlinks were followed (`_sandbox_rel`, `symlinks=True`); R-L1 API key could be echoed into errors (`_redact`); R-L2 non-string LLM content returned as success; R-F1 a planted manifest `ev=99` inflated EV 0.8→1.0 (history must be finite and in [0,1]). Known limits pinned by tests (screen is not a security boundary; seal is unkeyed). `AION_PYPI_JSON_URL` env var added for index mirrors/tests. See `tests/README.md`.
- **README style pass (2026-12-13):** root, `frameworks/` and all eight domain READMEs restyled in the owner's AION-BRAIN layout: badge banner, tagline, WHAT THIS IS, AI NAVIGATION INSTRUCTIONS, CHOOSE YOUR PATH, footer badges and sign-off. Existing bodies unchanged; badges carry no personal data.
- **Docs restyle (2026-12-13):** `STRUCTURE.mf` renamed to **`STRUCTURE.md`** and rewritten as a proper Markdown document (project-facts table, directory tree, import graph with Mermaid, test-category table, framework domains); `SUMMARIES.md` rewritten with a contents list, per-domain framework tables and a corrected health section (the old text still described the pre-fix, mock-only state); every README (root, `frameworks/`, all eight domain folders) now carries YAML front matter with `title`, `doc_type`, `scope`, `status`, `updated`, `tags`, `related`; new guard test `tests/frameworks/test_doc_style.py`. No spec file or code changed.
- **Frameworks batch 8 (2026-12-13):** new `foundations/` domain with the **Structural Grammar v1.0** (the framework BP/SB/RESEARCH/LUDIC/CRP/RT cite as "SG v0.3.1"), plus LEGAL v3.1, UAIRF v1.1 and Keystone Descent v1.6 (PDF) in `review/`. Reading depth disclosed: SG read in full except its evidence/record extensions E6/E8 (headings only); UAIRF read in part (§0, §24–§26, activation prompt; §1–§23 by heading); LEGAL and Keystone in full. Key finding: SG v1.0 declares the purpose metric Scoring Bedrock grounds itself on as *staged, not grammar* (D67), and SB's SG cross-references (§XIII.5, §XII, CS-12 Describe, "Aggregate") do not resolve in v1.0 (D69). Discrepancies D67–D78, questions Q36–Q40; doc guards 224.
- **Frameworks batch 7 (2026-12-13):** new `diagnostics/` domain: PDE v0.6, MPTE v1.2, PCE v0.1, OCTOPUS v1.3, PLIMSOLL v1.1.0 filed verbatim, all read in full. **PDE v0.6 is the real spec behind `pde_types.py`**; compared against the code — field names, enums, 0.65 floor and the `finding_hash` canonical order match, but the PDES formula, certification path and several fields do not (D53). READMEs with line-anchored guides, standalone audits, discrepancies D53–D66 (MPTE bound to retired PDE v0.5 and unusable on LLM-SESSION registers; severity S1–S4 means opposite things in OCTOPUS/ADP vs PLIMSOLL/ASRF; three independence standards; PROPORTION version chain; FTT id collision; PCE placeholders), questions Q31–Q35; doc guards 205.
- **Frameworks batch 6 (2026-12-13):** filed LUDIC v5.1 (`prompts/`), RESEARCH v3.1 and WHY PROTOCOL v0.4 (`review/`) verbatim, all read in full; SCORING BEDROCK v0.6 was re-supplied and is byte-identical to the filed copy (not duplicated). READMEs, audits, discrepancies D43–D52 ("SB-fixed" values SB never registers; RESEARCH's "complete SB §5.1 projection" uses different verification levels; CIG/EMT version mismatches vs BP; FSVE still referenced; LUDIC migration vs body; six tag vocabularies; WHY PROTOCOL standalone/date conflicts), questions Q27–Q30; RESEARCH identified as the origin of the author-reachable τ doctrine (D32); doc guards 179.
- **Frameworks batch 5 (2026-12-13):** filed Build Protocol v1.0 (`governance/`), Bedrock Prompting Protocol v1.0 and Current Rider Protocol v3.1 (`prompts/`), Bedrock Red-Team Protocol v3.1 and Advocatus Diaboli Protocol v0.9 (`review/`) verbatim, all read in full; READMEs with line-anchored guides, standalone audits, discrepancies D32–D42 (τ doctrine contradicts BP; Red-Team Protocol says 9 applied + 3 closed vs all 12 applied; "Standalone: YES" overstated; four severity vocabularies; four review result shapes), questions Q22–Q26, RESEARCH v3.1 / SG / PROTOCOL v3.3 logged as unsupplied; doc guards extended (163).
- **Frameworks batch 4 (2026-12-13):** filed `review/`: TEF v0.3 (Evidential Framework) and PKPF v0.6 (Plankton's Krabby Patty Formula) verbatim, both read in full; README with line-anchored guides, mapping to `src/`, standalone audits and discrepancies D20–D31 (e.g. PKPF §2.2 default rule contradicts its own worked examples; TEF cites a §17 migration table that is §15; TEF's migration table lists a section v0.3 does not contain); owner questions Q19–Q21; ASRF v0.5 and the TEF Research Ledger recorded as needed-but-unsupplied; doc-guard tests extended (139).
- **Frameworks batch 3 (2026-12-13):** filed the math & scoring folder verbatim — `scoring/`: SCORING BEDROCK v0.6, USR v1.0, FSVE v4.4, FSVE-EXTENSIONS v2.0; `math/`: RMF v0.6 — with READMEs, standalone audits, SB-vs-FSVE comparison, mapping to `src/`, discrepancies D14–D19 (package `fsve_score.py` is not an FSVE v4.4 implementation; SB shelving FSVE leaves SBUP/CAL/POLY/RMF depending on it; FSVE↔RMF circular dependency/version drift). FRAMEWORK-TASKS: FSVE entry replaced by the Scoring Bedrock plan; Q14–Q18. Reading depth disclosed in the READMEs (SB, USR, RMF full; FSVE v4.4 / EXTENSIONS partly surveyed). 123 doc guards. No source changes.
- Test baseline (initial): 450 collected, 326 pass, 110 fail, 13 skip. Failures triaged in TASKS.md.
- Convention: every change to the repo adds an entry here and updates STRUCTURE.md / SUMMARIES.md / TASKS.md as needed.

---

## v1.4.0 — June 5, 2026

**Frameworks applied (new this version):** FORGE v2.1 · PDE v0.5
**Frameworks carried forward:** CAL v0.3 · FA v0.4 · FSVE v4.3 · POLY-ENGINEER v2.2

---

### FORGE v2.1 Red Team — Council Findings & Resolutions

**SA (Systems Architect) — X, C, H axes**

| Finding | Location | Severity | Resolution |
|---|---|---|---|
| `CalFinding` had no `finding_confidence` field; confidence floor unenforceable | `cal_gate.py` | HIGH | All findings now carry `finding_confidence` per FORGE RAB calibration; confidence below 0.65 flagged `LOW_CONFIDENCE` |
| `ScoreTensor` declared frozen but `seal_sha256` was `None` at construction — seal set post-construction, immutability claim was false | `fsve_score.py` | HIGH | `build_score_tensor()` computes seal before dataclass instantiation; `seal_sha256` is never None; `frozen=True` now honest |
| `_load_previous_ev()` guessed cwd for manifest path; T_m silently undefined when invoked from different directory | `amplify.py` | HIGH | `load_previous_ev(manifest_path: Path)` takes explicit path; `amplify` passes `config.manifest_dir` explicitly |
| EV equal-weighting of `coverage_fraction` and `pass_rate` was a silent assumption — undeclared design choice | `fsve_score.py` | MEDIUM | `ScoreTensor.ev_weight_rationale` field added; design choice explicitly declared and tagged `[R]` |

**EL (Epistemic Logician) — E, A, M axes**

| Finding | Location | Severity | Resolution |
|---|---|---|---|
| `checks_passed = checks_run - min(checks_failed, checks_run)` — formula ambiguous when `checks_failed > checks_run` | `cal_gate.py` | MEDIUM | Formula replaced by `len(unique_ftt_ids_without_findings)`; unambiguous |
| FSVE EV equal-weighting undeclared (see SA above) | `fsve_score.py` | MEDIUM | Resolved via `ev_weight_rationale` field |
| Manifest seal covered gate outputs but no temporal binding between gate execution and manifest write | `manifest.py` | MEDIUM | `write_manifest()` now accepts `ForgeAuditResult` directly; single construction path from gate output to sealed manifest |

**CP (Cognitive Psychologist) — U, L axes**

| Finding | Location | Severity | Resolution |
|---|---|---|---|
| No structured machine-readable stdout for CI/CD; diagnostics buried in `compliance_manifest.json` | `cli.py` | HIGH | `--json-output` flag writes full `AmplifyResult`/`MagnifyResult` as JSON to stdout |
| `magnify` used scan result with `parse_errors > 0` silently for LLM prompt | `magnify.py` | MEDIUM | `scan.parse_errors > 0` now printed with ⚠️ before LLM prompt is sent |

**CL (Constitutional Lawyer) — Y, C axes**

| Finding | Location | Severity | Resolution |
|---|---|---|---|
| `--skip-compliance` left no audit trail in manifest; bypass invisible | `amplify.py`, `manifest.py` | HIGH | `forge_audit.merge_gate_registers()` produces `ForgeAuditResult.skip_compliance_audit_trail` when `skip_compliance=True`; written to manifest under `compliance_bypass_record` |

**DT (Design Thinker) — D, U axes**

| Finding | Location | Severity | Resolution |
|---|---|---|---|
| `freshness_score` (continuous decay signal) computed but never surfaced; only binary fresh/stale shown | `magnify.py` | MEDIUM | `magnify` now prints `freshness_score` and `age_days` for all fresh packages |
| `Config` mutable post-construction; `cli.py` mutated it directly violating declared abstraction bargain | `config.py`, `cli.py` | HIGH | `Config` is now `frozen=True`; `cli.py` uses `dataclasses.replace()` for all overrides |

---

### PDE v0.5 Red Team — Domain Findings & Resolutions

**Domain 1 — GAPS (Absence)**

| Finding | Severity | Resolution |
|---|---|---|
| No `finding_confidence` on gate findings | HIGH | All `PDEFinding` instances carry `finding_confidence` + `confidence_flag`; see `pde_types.py` |
| No cross-gate finding synthesis; same code region reported independently by CAL and FA | HIGH | `forge_audit._synthesize_inter_domain()` produces `INTER_DOMAIN` findings for shared regions; severity elevated |

**Domain 2 — VULNERABILITIES (Presence)**

| Finding | Severity | Resolution |
|---|---|---|
| `_load_previous_ev()` read manifest without path canonicalization; tampered manifest could inject false `previous_ev` manipulating FMIA-G17 | HIGH | Explicit `manifest_path: Path` parameter; `ScoreTensor` is now fully sealed at construction — any replay of a previous seal is detectable |
| `_check_global_state()` invisible to `dict()` / `list()` call patterns | MEDIUM | `_is_mutable_constructor()` helper added; detects `dict()`, `list()`, `defaultdict()`, `OrderedDict()` |

**Domain 5 — WEAKNESSES (Presence)**

| Finding | Severity | Resolution |
|---|---|---|
| `run_cal_gate` had no max findings cap; 1000-loop file → 1000 findings (PDE RT-05-042 compounding inflation) | HIGH | `max_findings_per_check` cap (default 10); deduplication by `(ftt_id, lineno_bucket)` |

**Domain 7 — FAILURES (Presence)**

| Finding | Severity | Resolution |
|---|---|---|
| `_clean_code()` split on first ` ``` `; files with inner fences (docstring examples) truncated | HIGH | `_clean_code()` strips only outermost fence pair; inner fences preserved |
| `Config` not `frozen=True` despite docstring claiming immutability | HIGH | `Config` is now `frozen=True`; resolved |

**Domain 9 — SHORTCOMINGS (Presence)**

| Finding | Severity | Resolution |
|---|---|---|
| No structured stdout for CI/CD (PDE: tool's own outputs not observable without file read) | HIGH | `--json-output` flag added |
| FA findings had no `falsification_test` | MEDIUM | All `PDEFinding` instances carry `falsification_test` and `falsification_difficulty` |

**Domain 10 — BREACHES (Presence)**

| Finding | Severity | Resolution |
|---|---|---|
| `--skip-compliance` left no audit trace in manifest | CRITICAL | `compliance_bypass_record` field written unconditionally when bypass active |
| `write_manifest()` overwrote previous manifest silently (PDE §5.6 append semantics) | HIGH | Previous manifest rotated to `compliance_manifest.json.prev` before every write |

**Domain 11 — FLAWS (Presence)**

| Finding | Severity | Resolution |
|---|---|---|
| `ScoreTensor.seal_sha256 = None` at construction — `frozen=True` claim false | CRITICAL | `build_score_tensor()` factory computes all fields including seal before instantiation |
| `CoverageReport.by_stage` is a mutable `dict` inside a `frozen=True` dataclass | MEDIUM | Typing unchanged; documented as known limitation in `stages.py` docstring; mitigation: `by_stage` is only populated via `build_register()` and never mutated post-construction in the codebase |

---

### New Files

| File | Purpose |
|---|---|
| `pde_types.py` | PDE v0.5 §5.4 canonical `PDEFinding`, `FindingsRegister`, `build_finding()`, `build_register()`, `compute_pdes()` |
| `forge_audit.py` | FORGE v2.1 §7 Dual Convergence Gate, cross-gate deduplication, inter-domain synthesis, `ForgeAuditResult` |

### Modified Files

| File | Key Changes |
|---|---|
| `config.py` | `frozen=True`; added `forge_cq`, `forge_uq`, `forge_council_tier`, `pde_scan_profile`, `pde_confidence_floor`, `pde_max_findings_per_check`, `json_output`, `manifest_dir` |
| `cal_gate.py` | Returns `FindingsRegister`; per-FTT confidence; dedup cap; dict()/list() pattern detection |
| `fa_gate.py` | Returns `FindingsRegister`; per-FTT confidence; private-exclusion declared in verdict; `falsification_test` on all findings |
| `fsve_score.py` | `build_score_tensor()` factory (immutable at construction); `ev_weight_rationale`; `load_previous_ev(Path)` explicit path |
| `manifest.py` | Accepts `ForgeAuditResult`; `.prev` rotation; `compliance_bypass_record` field |
| `amplify.py` | `merge_gate_registers()` integration; `load_previous_ev` with explicit path; `_clean_code()` fix |
| `magnify.py` | `freshness_score` surfaced; `ForgeAuditResult` to manifest |
| `cli.py` | `frozen=True` config via `dataclasses.replace()`; `--json-output`; FORGE verdict display |

### Backwards Compatibility

All v1.3 CLI invocations work unchanged. The following are **breaking** at the Python API level only (not CLI):
- `run_cal_gate()` and `run_fa_gate()` now return `FindingsRegister` (was `CalAuditResult`/`FaAuditResult`).
- `write_manifest()` signature changed: `cal_audit` + `fa_audit` params replaced by `forge_result: ForgeAuditResult`.
- `compute_score_tensor()` still works as a backwards-compatible alias for `build_score_tensor()`.

---

## v1.3.0 — June 4, 2026 (preserved)
CAL v0.3 · FA v4.0 · FSVE v4.3 · POLY-ENGINEER v2.2 applied.

## v1.2.0 — June 3, 2026 (preserved)
Stage taxonomy, PyPI freshness gate, sandboxed amplify, dry-run.
