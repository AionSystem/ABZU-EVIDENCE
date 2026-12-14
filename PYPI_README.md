# abzu-evidence

**Status: alpha (0.1.1). The name is reserved; the tool is early and changing.** Read "What works and what does not" before relying on any result.

`abzu-evidence` is a Python package and command-line tool that treats the output of AI-assisted testing as **claims that carry their own evidence**: what was checked, what was bypassed, and what was never run is written into a sealed manifest instead of being left implicit.

## What it does today

- **Magnify**: scans your test suite, asks an LLM (any OpenAI-compatible endpoint, for example a local Ollama) for missing testing packages, validates each name, checks it against PyPI (release age, first upload, release count, look-alike of a popular name), withholds **HIGH-risk** names by default, and installs only after you confirm. Every relaxed control is recorded in the manifest as a declared bypass.
- **Amplify**: has the LLM write tests, screens the generated code statically before running it, runs pytest in a throw-away virtual environment (or, with `--sandbox container`, in a locked-down Docker/Podman container that fails closed), and loops until a pass rate is reached.
- **Compliance gates** (CAL, FA, PDE, FORGE) over the generated tests, with typed findings and a verdict.
- **A sealed manifest** recording the run: an integrity hash, per-gate status (ENFORCED / NOT_REQUESTED / BYPASSED / ...), declared bypasses, package provenance, the model and sampling settings, the environment, and the SHA-256 of the specification file each gate cites.
- **A sandbox subpackage** (`abzu_evidence.sandbox`): declarative profiles, a concurrency manager, and a hash-chained audit log with seals and break handling.

## Install

```bash
pip install abzu-evidence            # runtime
pip install "abzu-evidence[sandbox]" # .yml user profiles (needs PyYAML; the built-in profiles are JSON)
abzu-evidence magnify --test-dir tests --dry-run
```

Configuration is by environment variables with the prefix `ABZU_` (for example `ABZU_LLM_URL`, `ABZU_LLM_MODEL`).

## What works and what does not (honest state)

- The gates implement an **operational subset** of the specifications they cite; they are not full implementations. The FSVE score is a **placeholder**.
- The manifest seal is an **unkeyed SHA-256**: it detects accidents, not an adversary who can recompute it. It is not a signature and carries no external time attestation.
- The static screen of generated code is **not a security boundary**. Real isolation needs the container mode, whose end-to-end run has **not yet been verified on a machine with Docker**.
- A bypassed or placeholder gate is **not evidence that code is clean**.
- Exit codes: `0` ok (including "no gate was requested", which the manifest records as `NOT_REQUESTED`), `1` blocked, threshold not reached or failure, `2` typed error, **`3` not a clean pass (a gate was bypassed or the verdict needs a human)**, `70` internal error, `130` interrupted.
- The package-provenance check is a heuristic: it cannot prove a package is genuine.

## License

Code: Apache-2.0. Specifications and documentation: CC BY 4.0. The name is not licensed for derived products. Details: https://github.com/AionSystem/ABZU-EVIDENCE/blob/MASTER/LICENSE-DOCS.md

## Links

- Source, specifications and the full honest-state table: https://github.com/AionSystem/ABZU-EVIDENCE
- Issues: https://github.com/AionSystem/ABZU-EVIDENCE/issues
