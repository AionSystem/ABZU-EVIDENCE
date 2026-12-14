---
title: "abzu-evidence — threat model"
doc_type: threat-model
scope: repo
status: living
version: 0.1.1
updated: 2026-12-14
tags: [threat-model, security, sealed, sandboxed, honest-state, llm-output, supply-chain, manifest]
related: [README.md, TASKS.md, tests/README.md, RELEASING.md, frameworks/verification/README.md]
---

# abzu-evidence — threat model

> **Status: first version, written by the author's tooling and not independently reviewed.** Treat every "guarantee" as "a claim with the listed test behind it". Anything not listed is not guaranteed. This document describes release **0.1.1 (alpha)**; where released 0.1.0 differs it says so.

## 1. In one paragraph

`abzu-evidence` asks an LLM for package names and for test code, then installs packages, runs the generated code, scores it and writes a manifest. The LLM, PyPI and the files under test are **untrusted input**; the Python interpreter, the operating system and the operator's machine are **trusted**. The tool validates and bounds what it reads, screens generated code before running it, can run that code in a locked-down container, and records what it did in a hash-sealed manifest and audit log. **It is not a security boundary** unless container mode is used and verified, and **its seals show accidents and simple edits, not a determined adversary**. Run untrusted projects in a container or a throw-away machine.

## 2. Definitions (these words are used exactly this way elsewhere in the repo)

| Term | Meaning here | What it does **not** mean |
|---|---|---|
| **Sealed (S0)** | The manifest carries `integrity_seal`: SHA-256 over its canonical JSON. A reader can recompute it. | Not a signature, not keyed, no identity, no time attestation. Anyone who can edit the file can recompute the seal. |
| **Sealed (S1)** | An entry in the sandbox audit chain: each event's hash covers the previous event's hash; days are closed with a seal that chains to the previous seal; a copy of each seal goes to a second directory; a broken chain halts the runtime until an operator decides. | Not tamper-proof: someone who can rewrite the chain, the seals **and** the second copy can rewrite history consistently. |
| **Sealed (S2)** | Signed or externally time-anchored (a key, RFC 3161 timestamp, or ledger anchor). | **Not implemented.** Nothing in 0.1.0 may be called S2. |
| **Sandboxed, level L0** | Nothing runs (dry-run). | |
| **Sandboxed, level L1** | Default amplify: throw-away virtual environment, scrubbed environment variables for the test process, working directory and copy paths confined, symlinks copied as links, static screen of generated code. Isolates **dependencies and secrets from the environment**. | **Not isolation of behaviour.** The code still runs as the operator's user with the operator's file and network access. The static screen is a speed bump, not a wall. Call it "isolated venv", never "sandbox". |
| **Sandboxed, level L2** | `--sandbox container`: Docker/Podman, no network, read-only root and source, all capabilities dropped, non-root user, memory/CPU/process caps, fail closed (no runtime means no run). | The command line and the refusal paths are tested; **an end-to-end run has not been verified** (no daemon in the development environment). Shares the host kernel: a kernel or runtime escape is out of scope. |
| **Sandboxed, level L3** | A separate kernel (VM or microVM). | **Not provided.** |
| **NOT_REQUESTED / NOT_ASSESSED** | The operator did not turn a gate on (the default). The manifest says `NOT_REQUESTED` per gate and the FORGE verdict says `NOT_ASSESSED`; nothing was checked. | Never `CONVERGED` or `PROCEED`, and never evidence the code is clean. |
| **STRICT / CONDITIONAL / PERMISSIVE** | `pypi_fragility_mode`: what magnify does with a package whose PyPI lookup failed (could not confirm release date). STRICT skips it; CONDITIONAL installs it and records elevated fragility; PERMISSIVE installs it. | None of them checks that a package is genuine. They are about *reachability*, not *authenticity*. A CONDITIONAL/PERMISSIVE install of an unverified package is recorded in the manifest as a declared bypass. |
| **BYPASSED** | `--skip-compliance` was used; no findings were evaluated. The verdict says so and routes to HUMAN_REVIEW; the process exits **3**. | **Not a pass and not "clean".** |
| **BLOCK** | The merged verdict is BLOCK (a CRITICAL finding with `block_on_critical`, the default). Exit code 1. | |
| **PLACEHOLDER** | Code that stands in for a specified component (FSVE scoring). Its number is not a result of the cited framework. | |

## 3. Assets (what we are protecting)

| # | Asset | Why it matters |
|---|---|---|
| A1 | The operator's machine, files and credentials | Generated code runs on it |
| A2 | The LLM API key | Held in an environment variable |
| A3 | The meaning of a verdict and of the manifest | The product is *claim integrity* |
| A4 | The audit chain and seals | Evidence of what ran |
| A5 | The operator's Python environment | magnify installs packages into it |
| A6 | The specifications in `frameworks/` | Verbatim norms; edits would change what "compliant" means |

## 4. Trust and entry points

| Input | Trusted? | How it is handled |
|---|---|---|
| LLM answer (package names) | untrusted | plain PEP 508 names only, 100 characters, de-duplicated, capped, `pip install -- name`, rejected names reported |
| LLM answer (test code) | untrusted | static screen before any run; refused and never executed if flagged; run without the operator's environment variables; run in L1 or L2 |
| LLM answer (fix rounds) | untrusted | same screen on every round |
| PyPI JSON | untrusted | status and shape checks; any malformed answer is "fragile", never "fresh"; failures are not cached |
| Project files (source, tests) | untrusted | scanner reads only; unparseable files are counted, not fatal; symlinks not followed on copy |
| Environment variables, CLI flags | operator-controlled but validated | ranges and enums enforced at construction; failures are typed errors, never a traceback |
| Previous manifest on disk | untrusted | `previous_ev` must be finite and in [0, 1] or it is ignored |
| Sandbox profiles (JSON/YAML) | operator-controlled, treated as hostile | single document, no anchors/aliases/merge keys, size and nesting bounded, unknown keys rejected |
| Audit chain files | untrusted at read | every line re-hashed; torn tail trimmed and the chain halted; writes never follow symlinks |

## 5. What the project guarantees (G) and the tests behind each

| # | Guarantee | Tests (paths exist; a test checks) |
|---|---|---|
| G1 | An LLM-supplied string never reaches a URL or a `pip` argument unless it is a plain package name | `tests/redteam/test_rt_pypi_magnify.py`, `tests/redteam/test_rt_install_argv.py` |
| G2 | Generated code that reaches for network, processes, files outside its area, `eval`, or sensitive paths is refused **before** it is executed | `tests/redteam/test_rt_amplify_sandbox.py` |
| G3 | The test process does not receive the operator's environment variables (API keys, tokens) | `tests/redteam/test_rt_amplify_sandbox.py` |
| G4 | An absolute or `..` directory cannot make amplify write outside its working area; symlinks are not followed when copying | `tests/redteam/test_rt_amplify_sandbox.py` |
| G5 | The LLM API key is redacted from error text; non-string LLM content is rejected | `tests/redteam/test_rt_llm.py` |
| G6 | Every CLI failure is a typed error with a documented exit code and escaped, ASCII output, never a traceback | `tests/redteam/test_rt_cli_totality.py`, `tests/unit/test_cli_errors.py` |
| G7 | A poisoned previous manifest or garbage on disk cannot inflate a score | `tests/redteam/test_rt_scanner_gates_state.py` |
| G8 | Container mode starts only with the full hardening flag set and fails closed when no runtime exists | `tests/redteam/test_rt_container.py` |
| G9 | The audit chain detects any single-line edit, reorder, deletion or duplication inside a day, halts on a break, and never writes through a symlink | `tests/sandbox/test_canonical_audit.py`, `tests/redteam/test_rt_sandbox.py`, `tests/oracle/test_diff_chain.py` |
| G10 | A bypassed gate is reported as BYPASSED with a stated reason and exit code 3; an un-requested gate is NOT_REQUESTED, never CONVERGED | `tests/integration/test_exit_contract.py`, `tests/unit/test_forge_audit.py`, `tests/contract/test_seal_tamper_detection.py` |
| G11 | The manifest seal changes when any content field changes | `tests/contract/test_seal_tamper_detection.py`, `tests/invariants/test_inv_state.py` |
| G12 | The manifest records the model requested and reported, sampling settings, environment, a digest of the non-secret configuration and the SHA-256 of the specification file each gate cites; no secret is recorded | `tests/redteam/test_rt_package_provenance.py`, `tests/redteam/test_rt_install_argv.py` |
| G13 | Magnify withholds HIGH-risk package names by default, and every relaxed control (unverified install, provenance override or off, diamond hunt) is a declared bypass in the manifest | `tests/redteam/test_rt_package_provenance.py` |

## 6. What it does **not** guarantee (N)

| # | Not guaranteed | What to do |
|---|---|---|
| N1 | **Behaviour isolation in the default mode.** L1 is not a sandbox. | Use `--sandbox container` on untrusted projects, or a throw-away machine. |
| N2 | **The container end to end.** Verified only up to the `docker run` command line and the fail-closed paths. | Run the skipped container test on a machine with Docker/Podman before relying on it. |
| N3 | **Authenticity.** Seals S0/S1 are unkeyed hashes. Anyone who can edit the files can recompute them. | Store manifests where only trusted people can write; wait for S2 (signing/anchoring) before making any evidentiary claim. |
| N4 | **Time.** Timestamps are the local clock; nothing attests them. | External time anchoring is planned (`TASKS.md` T19). |
| N5 | **That a package is genuine.** Magnify checks the shape of a name, release age, project age, release count and closeness to a curated list of popular names, and withholds HIGH-risk names by default. A patient attacker can age a look-alike, publish many releases, or pick a name far from the list; download counts and maintainer history are not used. LOW means "no red flag seen". | Review names before confirming installs. |
| N6 | **That generated tests catch bugs.** The pass rate is a hygiene metric the same LLM can game. | Measure mutation score before and after (planned, T5). |
| N7 | **Resource exhaustion.** Generated code can loop or allocate until its timeout; only the container caps CPU, memory and processes. | Container mode; keep timeouts low. |
| N8 | **A static screen is complete.** Obfuscation can evade it. | Treat it as defence in depth. |
| N9 | **Compliance with any framework.** The gates implement operational subsets (README gate table); FSVE is a placeholder. | Read the table; do not cite a gate as full conformance. |
| N10 | **Tail deletion of an unsealed day.** A bare hash chain cannot see its last lines removed; a sealed day can. | Seal days promptly (`python -m abzu_evidence.sandbox audit rotate DATE`). |
| N11 | **Supply chain of the tool itself.** The dependencies (`requests`, `pytest-json-report`), Python, and PyPI are trusted. | Pin versions; verify hashes. |
| N12 | **Confidentiality of prompts and code.** The source and the prompt go to the configured LLM endpoint. | Use a local model for sensitive code. |

## 7. Attack scenarios

| Scenario | Attacker tries | Defence | Residual risk |
|---|---|---|---|
| Hallucinated or squatted package | Get a hostile package installed | G1 (name shape), user confirmation, STRICT mode | **High until provenance checks exist (N5):** a registered look-alike is fresh and well-formed |
| Option injection through a package name | `--index-url=…`, `-r file`, `git+https://…` | G1 | None known |
| Malicious generated test | Read secrets, delete files, open sockets, spawn shells | G2, G3 in L1; G8 in L2 | L1 residual per N1/N8; L2 per N2 |
| Prompt injection from project text | Make the LLM write hostile tests or ignore findings | G2; comment text is never evidence to the gates | The LLM may still write weak tests (N6) |
| Path escape | Write outside the sandbox through `../`, absolute paths or symlinks | G4 | None known for the paths tested |
| Poisoned manifest history | Inflate EV via a planted manifest | G7 | A forged manifest is still believed as *history* only for `previous_ev` bounds (N3) |
| Forged evidence | Edit the manifest and recompute the seal | S0 does not prevent it | **Full** until S2 |
| Rewrite of the audit chain | Edit events, seals and the second copy | G9 stops partial edits | Full if all three are rewritten (N3) |
| Terminal / log injection | Put escape sequences or fake lines in errors | G6 | None known |
| Hostile profile file | YAML bombs, anchors, merge keys, giant nesting | Profile loader limits (`tests/redteam/test_rt_sandbox.py`) | None known |
| Silent downgrade | Ask for a container, get a venv | G8: no fallback, the run is refused | None known |
| Secret in the manifest | LLM key or file content recorded | Keys redacted from errors (G5); events record hashes, not commands (audit chain) | The manifest records finding text, which may quote code |

## 8. Known gaps (each is also a task in `TASKS.md`)

| # | Gap | Task |
|---|---|---|
| K1 | ~~`BYPASSED` and `HUMAN_REVIEW` exit 0~~ **Fixed (0.1.1):** they exit 3; test `tests/integration/test_exit_contract.py` | T2 |
| K2 | ~~The manifest does not distinguish ENFORCED / NOT_REQUESTED / BYPASSED per gate~~ **Fixed (0.1.1):** manifest schema 1.5 carries `gate_status`; with no gate requested FORGE reported `CONVERGED / PROCEED` (found while fixing this) and now reports `NOT_ASSESSED` | T2 |
| K3 | ~~CONDITIONAL/PERMISSIVE installs are not recorded as bypasses~~ **Fixed (0.1.1):** `declared_bypasses` | T4 |
| K4 | ~~The seal does not pin the model, sampling settings, resolved package versions, PyPI fetch time or the specification hashes~~ **Fixed (0.1.1):** `run_context`, `package_provenance`, spec pins. **Still not pinned:** a model digest (the OpenAI-compatible API provides none) and the versions of packages magnify installs after the run | T3 |
| K5 | `frameworks_applied` names specification versions that overstate what is implemented. **Mitigated (0.1.1):** the manifest now also carries `implemented_scope` stating what each gate really is; `frameworks_applied` itself is unchanged for compatibility | T3, T6 |
| K6 | No S2 seal (signing / external time) | T3, T19 |
| K7 | The container end-to-end test has never run | `TASKS.md` sandbox v0.2 |
| K8 | No mutation-score measurement of generated tests | T5 |
| K9 | The default venv mode is called "isolated venv" in docs, but the CLI flag text and some older docs still say "sandboxed" | T3 |

## 9. Reporting a problem

Open an issue on https://github.com/AionSystem/ABZU-EVIDENCE/issues with the command, the exit code and the output. A traceback or exit code 70 is a bug and a valid report. For a vulnerability, do not post a working exploit publicly; use GitHub's private vulnerability reporting for the repository (the owner must enable it under Settings, Security), or contact the maintainer privately through the author address on the PyPI project page.
