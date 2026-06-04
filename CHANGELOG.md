# aionsystem-test — CHANGELOG

## v1.3.0 — June 4, 2026

**Frameworks applied:** CAL v0.3 · FA v4.0 · FSVE v4.3 · POLY-ENGINEER v2.2

### Red Team Findings Applied (Source: Four-Framework Super Red Team)

---

#### CAL v0.3 Findings & Resolutions

| Finding | Location | FTT | Severity | Resolution |
|---|---|---|---|---|
| `scan_test_dir` AST walk has no loop invariant | `scanner.py` | FTT-CAL-02 | HIGH | IMPORT_ACCUMULATION_INVARIANT declared; loop documented |
| `scan_test_dir` has no complexity annotation | `scanner.py` | FTT-APD-01 | MEDIUM | O(F·N) annotation added to docstring |
| `_cache` module-level mutable dict is not thread-safe | `pypi_checker.py` | FTT-CAL-07 | HIGH | Replaced with `threading.Lock()`-protected cache; CACHE_ISOLATION_INVARIANT named |
| `call_llm` lets `raise_for_status()` propagate uncaught | `llm.py` | FTT-2 | HIGH | All 6 error paths handled; typed `LLMResult` returned |
| `magnify` uses `bare except Exception as e: pass` equivalent in JSON parse | `magnify.py` | FTT-ECI-01 | CRITICAL | `json.JSONDecodeError` caught explicitly; fallback documented |
| `run_pytest_in_sandbox` parses pass/fail from stdout string matching | `amplify.py` | FTT-CAL-05 | HIGH | Replaced with `--json-report` structured output; `_parse_pytest_json()` handles all paths |
| `amplify` venv creation has no rollback on partial failure | `amplify.py` | FTT-ECI-05 | HIGH | Failure caught and reported in `AmplifyResult.smoke_issues`; early return |
| `TESTING_STAGES` is a plain dict with no schema version | `stages.py` | FTT-APD-23 | MEDIUM | `StageSpec` dataclass with `STAGE_SCHEMA_VERSION`; frozenset for O(1) lookup |
| `calibration loop` has no named invariant | `amplify.py` | FTT-CAL-02 | HIGH | CALIBRATION_LOOP_INVARIANT declared; Minsky certification added |

---

#### FA v4.0 Findings & Resolutions

| Finding | Location | FTT | Severity | Resolution |
|---|---|---|---|---|
| `call_llm` illocutionary force undeclared | `llm.py` | FTT-11 | HIGH | Declared DIRECTIVE in module docstring and `call_llm` docstring |
| `magnify()` implicit promise with no declared failure consequence | `magnify.py` | FTT-12 | HIGH | `MagnifyResult.install_failures` list; per-package failure tracking |
| `amplify()` implicit promise with no declared failure consequence | `amplify.py` | FTT-12 | HIGH | `AmplifyResult.commit_blocked_by`; fallback file on threshold miss |
| `run_pytest_in_sandbox` binding: venv path early-bound before tests exist | `amplify.py` | FTT-14 | MEDIUM | Abstraction bargain declared in docstring; binding timing documented |
| `pypi_checker.is_recent()` computability class undeclared | `pypi_checker.py` | FTT-13 | HIGH | IO-BOUND + Lipschitz bound declared; timeout parameter added |
| Generated test functions carry no FA praxis metadata | `amplify.py` prompt | FTT-11/13/14 | HIGH | Generation prompt now requires speech_act, computability_class, abstraction_bargain in all generated docstrings |

**New module:** `fa_gate.py` — FA v4.0 compliance gate. Checks FTT-11, FTT-13, FTT-14 on generated code before commit.

**New module:** `cal_gate.py` — CAL v0.3 compliance gate. Checks 6 SOVEREIGN-critical FTTs via AST heuristics.

---

#### FSVE v4.3 Findings & Resolutions

| Finding | Severity | Resolution |
|---|---|---|
| No self-scoring — framework claims to improve test suites but carries no epistemic validity declaration | CRITICAL | `fsve_score.py`: `compute_score_tensor()` produces a sealed 4-axis ScoreTensor after every amplify run |
| Binary freshness check has no temporal decay model | HIGH | `pypi_checker.get_freshness()` returns `freshness_score: float` in [0,1], decaying linearly with age |
| PyPI API unavailability causes silent pass-through of all packages | HIGH | `FreshnessResult.fragile` flag; three fragility modes (STRICT / CONDITIONAL / PERMISSIVE) in config |
| No temporal momentum tracking — pass_rate improvement could be artificial | HIGH | T_m (Temporal Momentum) axis; FMIA-G17 Volatility Inhibition cap applied when `|T_m| > volatility_cap` |
| `scan_test_dir` reports stage coverage but not composite_testable_fraction | MEDIUM | `CoverageReport.composite_testable_fraction` added; feeds FSVE CCP §32 in manifest |

---

#### POLY-ENGINEER v2.2 Findings & Resolutions

| Finding | Severity | Resolution |
|---|---|---|
| No `--cal-compliance` or `--fa-compliance` flags | HIGH | Both flags added to CLI and Config; gate logic in `cal_gate.py` / `fa_gate.py` |
| No manifest output — no audit trail for generated code | HIGH | `manifest.py`: `compliance_manifest.json` written after every non-dry-run; SHA-256 seal covers all fields |
| `--dry-run-compliance` not implemented | MEDIUM | Added; compliance gates run in non-blocking mode when set |
| Generated code carries no cal_audit / fa_audit blocks | HIGH | Both blocks appear in manifest when respective flags are set |

---

### New Files

| File | Purpose |
|---|---|
| `cal_gate.py` | CAL v0.3 compliance gate (6 FTT checks via AST heuristics) |
| `fa_gate.py` | FA v4.0 compliance gate (FTT-11, FTT-13, FTT-14) |
| `fsve_score.py` | FSVE v4.3 lightweight ScoreTensor (4-axis: EV, T_m, F_x, R_s) |
| `manifest.py` | Compliance manifest writer with SHA-256 integrity seal |

### Modified Files

| File | Key Changes |
|---|---|
| `config.py` | Added: `cal_compliance`, `fa_compliance`, `cal_tier`, `fa_tier`, `skip_compliance`, `dry_run_compliance`, `pypi_fragility_mode`, `fsve_tm_volatility_cap` |
| `pypi_checker.py` | Thread-safe cache; `FreshnessResult` dataclass; decay model; fragility flag |
| `stages.py` | `StageSpec` dataclass; `CoverageReport` with `composite_testable_fraction`; `STAGE_SCHEMA_VERSION` |
| `scanner.py` | `ScanResult` dataclass; loop invariant declared; parse error tracking; O(F·N) annotation |
| `llm.py` | `LLMResult` dataclass; 6-path Machine's Eye coverage; speech act declared |
| `magnify.py` | `MagnifyResult` dataclass; fragility gate; per-package failure tracking; manifest |
| `amplify.py` | `AmplifyResult` dataclass; `--json-report` parsing; CAL/FA gates; FSVE tensor; manifest |
| `cli.py` | Compliance flags; FSVE summary on amplify; exit code on blocked/failed run |

### Backwards Compatibility

All v1.2 CLI invocations work unchanged. New flags are opt-in. Default `pypi_fragility_mode` is `CONDITIONAL` (matches v1.2 behaviour of allowing fragile packages through, but now declares the fragility in the manifest). To restore exact v1.2 behaviour for PyPI: `--pypi-fragility-mode PERMISSIVE`.

---

## v1.2.0 — June 3, 2026 (preserved)

Stage taxonomy, PyPI freshness check (binary), sandboxed test execution, dry-run, user confirmation.

## v1.1.0 — Initial public release

## v1.0.0 — Internal release
