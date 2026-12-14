<div align="center">

<img src="../assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# TESTS

### Real, mocked, red-team, invariant and oracle tests

<br/>

---

[Repository](../README.md) · [Threat model](../THREAT-MODEL.md) · [Open tasks](../TASKS.md)

</div>

---

## Table of Contents

- [How red-team tests stay real](#how-red-team-tests-stay-real)
- [Findings the red team produced (all fixed, each pinned by a test)](#findings-the-red-team-produced-all-fixed-each-pinned-by-a-test)
- [Known limits (pinned by tests so nobody relies on more)](#known-limits-pinned-by-tests-so-nobody-relies-on-more)
- [Methods borrowed from the UVM verification spec (v0.6)](#methods-borrowed-from-the-uvm-verification-spec-v06)
- [More findings (second round)](#more-findings-second-round)

---

Every test is tagged automatically (in `tests/conftest.py`, rules in `tests/helpers.py`) with exactly one of:

| Marker | Meaning |
|---|---|
| `real` | Real code, real files, real subprocesses, real loopback HTTP. Nothing the test depends on is replaced. Setting env vars or the working directory is not mocking. |
| `mocked` | The test, its class or a fixture it uses replaces behaviour (`monkeypatch.setattr`, `unittest.mock`, `responses`, `freezegun`). Valid for isolating logic, but it proves less. |
| `invariant` | Law-based tests (UVM spec v0.6 section 10): symmetry, irrelevance, monotonicity, determinism, frame conditions, checked over many seeded programs. Always real. |
| `oracle` | Differential tests against `tests/oracle/oracle.py`, a separately structured reference (UVM section 17). Always real. |
| `redteam` | Adversarial tests that attack the package: hostile LLM output, hostile PyPI, hostile files, poisoned state. **Always `real`**: a guard test fails the build if any file in `tests/redteam/` uses a mock. |

```bash
python -m pytest tests -m real            # only tests that exercise real behaviour
python -m pytest tests -m mocked          # only the isolation tests
python -m pytest tests -m redteam         # the attack suite
```

## How red-team tests stay real

`tests/redteam/conftest.py` starts a genuine HTTP server on `127.0.0.1` that the test programs
(`hostile.reply_json`, `reply_raw`, `handler`). The package talks to it over a real socket:
`Config(llm_url=...)` points the LLM client at it, and `ABZU_PYPI_JSON_URL` points the PyPI client at it.
Sandbox tests run a real `pytest` subprocess through `amplify._run_pytest_in_sandbox`.

## Findings the red team produced (all fixed, each pinned by a test)

| Id | Finding | Fix |
|---|---|---|
| R-M1 | LLM-supplied package names went unvalidated into a URL and a `pip install` argv (`--index-url=…`, `git+https://…`, `-r file`). | `is_valid_package_name` (PEP 508, ≤100 chars); `magnify` drops and reports `rejected`; `pip install -- name`. |
| R-A1 | `amplify` executed LLM-written code with no screen. | `safety_screen.screen_generated_code` runs BEFORE any execution; flagged code is refused and never run. |
| R-A2 | Generated tests inherited the host environment (API keys, tokens). | `_sandbox_env`: minimal env for the pytest subprocess. |
| R-A3 | An absolute or `..` `test_dir`/`target_dir` escaped the sandbox; symlinks were followed on copy. | `_sandbox_rel`, `copytree(symlinks=True)`. |
| R-L1 | The LLM API key could be reflected into `LLMResult.error` (logs, manifest). | `_redact`. |
| R-L2 | Non-string `content` (e.g. `5`) returned as `success=True, text=5`. | Type check. |
| R-F1 | A planted manifest with `ev=99` inflated a computed EV from 0.8 to 1.0. | `previous_ev` must be finite and in [0, 1]; invalid history is ignored. |

## Known limits (pinned by tests so nobody relies on more)

- The static screen is not a security boundary: it cannot see infinite loops or memory bombs; those are bounded only by the 120 s subprocess timeout. A real boundary needs an OS-level sandbox (container / no-network namespace).
- The manifest `integrity_seal` is an unkeyed SHA-256: it detects accidents, not an adversary who recomputes it.
- A successful PyPI answer is trusted for `cache_ttl` seconds.

## Methods borrowed from the UVM verification spec (v0.6)

| UVM section | Here |
|---|---|
| 10 Invariants (S1 renaming, S2 relocation, I irrelevance, R run shape, C consistency) | `tests/invariants/`: gates, FSVE, freshness, manifest, scanner, screen |
| 13 Verification of the verifier / `mutation_check.py` | `tools/mutation_check.py`: 39 injected bugs; every survivor is a hole in the tests. `tests/mutation/test_mutation_check_table.py` keeps the table honest |
| 16 Tool totality T1 to T6 | `tests/redteam/test_rt_cli_totality.py`: real subprocess, no traceback, typed errors, ASCII output, determinism across hash seeds, no stray files |
| 17 Second oracle | `tests/oracle/`: independently structured reference. Provenance is disclosed in `oracle.py` (same author lineage, so common-mode risk is reduced, not removed) |
| 18.6 OS-level sandbox | `src/abzu_evidence/container.py` + `src/abzu_evidence/data/Dockerfile.sandbox` (`--sandbox container`, fails closed) |

```bash
python tools/mutation_check.py            # can the tests fail?  (exit 1 if any bug survives)
python tools/mutation_check.py --list
```

## More findings (second round)

| Id | Finding | Fix |
|---|---|---|
| I-1 | `cal_gate` loop-invariant check skipped any loop in the same absolute 20-line bucket as an earlier loop: a documented loop hid an undocumented one next to it, and shifting code changed the verdict (found by invariant S2/I1). | Each loop is judged on its own. |
| T-1 | Config ranges were enforced only in `from_env()`; CLI overrides bypassed them (`--forge-cq nan` accepted). | Ranges enforced in `Config.__post_init__`. |
| T-2 | `magnify --max 0` ended in a raw traceback. | `cli.main` maps failures to typed errors: 2 usage/IO, 70 internal, 130 interrupt. |
| T-3 | `amplify --threshold 5` / `--num -1` accepted silently. | Validated at the top of `amplify()`. |
| T-4 | An unreachable LLM or unparseable answer exited 0 with no output. | Reported on stderr, exit 1; rejected names are listed. |

Mutation check, first run: 24 of 29 injected bugs were caught; the 5 survivors (pip `--` guard, symlink copy, threshold range, forge_cq range, exit code of typed errors) each got a real test.

Mutation check, second run (0.1.1 code): 38 of 39 caught; the survivor (declared bypasses dropped from the manifest) got an end-to-end test that reads the written manifest; all 39 are now caught.

---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [0009-0005-8057-5115](https://orcid.org/0009-0005-8057-5115) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [10.5281/zenodo.25175272](https://doi.org/10.5281/zenodo.25175272) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#tests)

</div>
