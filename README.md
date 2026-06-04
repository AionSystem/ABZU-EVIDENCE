# aionsystem-test

**AI‑powered test suite magnifier and amplifier**  
Sandboxed safety · Stage‑aware discovery · PyPI freshness gate

`aionsystem-test` helps you find missing testing tools and generate new tests using a local LLM (Ollama, vLLM, etc.). It focuses on **high‑impact testing stages** (FlagShip, Integrity, Security, Survivability, Cleanliness) while also discovering *diamonds in the rough* – lesser‑known but well‑maintained PyPI packages – thanks to a built‑in freshness check that rejects stale libraries.

## Features

- **Magnify** – scans your existing tests, asks an LLM for missing packages, checks their last release date, and installs them after user confirmation.
- **Amplify** – generates new tests in a temporary virtual environment, runs pytest, and automatically fixes failing tests until they pass a threshold.
- **Sandboxed test generation** – never pollutes your host environment.
- **Dry‑run** – preview every change before applying it.
- **Stage taxonomy** – ensures you first cover the five foundational testing categories.

## Installation

```bash
git clone https://github.com/AionSystem/aionsystem-test
cd aionsystem-test
pip install -e .
Configuration
All settings can be set via environment variables.

Variable	Default	Description
AIONSYSTEM_LLM_URL	http://localhost:11434/v1/chat/completions	OpenAI‑compatible endpoint (Ollama)
AIONSYSTEM_LLM_MODEL	qwen2.5-coder:7b	Model name
AIONSYSTEM_LLM_API_KEY	(none)	Required for cloud endpoints
AIONSYSTEM_MAX_RETRIES	3	Amplify retry attempts
AIONSYSTEM_PASS_THRESHOLD	0.95	Fraction of tests that must pass
AIONSYSTEM_MAX_PACKAGE_AGE_DAYS	365	Maximum age of a package (days) to be considered fresh
AIONSYSTEM_PYPI_CACHE_TTL	86400	Cache TTL for PyPI metadata (seconds)
AIONSYSTEM_ENABLE_DIAMOND_HUNT	true	Whether to suggest non‑stage packages
Usage
bash
# Preview missing packages
aionsystem-test magnify --test-dir tests --dry-run

# Install recommended fresh packages
aionsystem-test magnify --test-dir tests

# Preview generated tests
aionsystem-test amplify --target src --test-dir tests --num 150 --dry-run

# Generate and calibrate tests (sandboxed)
aionsystem-test amplify --target src --test-dir tests --num 200 --threshold 0.90
