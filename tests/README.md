# tests/ — real tests, mocked tests, red-team tests

Every test is tagged automatically (in `tests/conftest.py`, rules in `tests/helpers.py`) with exactly one of:

| Marker | Meaning |
|---|---|
| `real` | Real code, real files, real subprocesses, real loopback HTTP. Nothing the test depends on is replaced. Setting env vars or the working directory is not mocking. |
| `mocked` | The test, its class or a fixture it uses replaces behaviour (`monkeypatch.setattr`, `unittest.mock`, `responses`, `freezegun`). Valid for isolating logic, but it proves less. |
| `redteam` | Adversarial tests that attack the package: hostile LLM output, hostile PyPI, hostile files, poisoned state. **Always `real`**: a guard test fails the build if any file in `tests/redteam/` uses a mock. |

```bash
python -m pytest tests -m real            # only tests that exercise real behaviour
python -m pytest tests -m mocked          # only the isolation tests
python -m pytest tests -m redteam         # the attack suite
```

## How red-team tests stay real

`tests/redteam/conftest.py` starts a genuine HTTP server on `127.0.0.1` that the test programs
(`hostile.reply_json`, `reply_raw`, `handler`). The package talks to it over a real socket:
`Config(llm_url=...)` points the LLM client at it, and `AION_PYPI_JSON_URL` points the PyPI client at it.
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
