# Releasing abzu-evidence

First upload locks the name `abzu-evidence` on PyPI. Release versions are **immutable**: a published file (and the license it declares) can be yanked but never replaced, so check the license below before the first upload.

## Before you upload (checklist)

1. **License.** `pyproject.toml` and `LICENSE` say MIT. Your other AionSystem repositories use CC BY-ND (text) and AGPL v3 (code). Whatever the first release says, that release stays under it for good. Change both files first if MIT is not what you want.
2. **Name.** `pip download abzu-evidence` must say "no matching distribution" (checked free on 2026-12-14). Trademark and domain checks are yours.
3. **Local build.** `python -m pip install build twine && python -m build && python -m twine check dist/*`
4. **Clean-environment test.** `python -m venv /tmp/v && /tmp/v/bin/pip install dist/*.whl && /tmp/v/bin/abzu-evidence --help`

## Option A: Trusted Publishing (no token; recommended)

1. On PyPI: Account settings -> Publishing -> **Add a new pending publisher**: project `abzu-evidence`, owner `AionSystem`, repository `ABZU-EVIDENCE`, workflow `publish.yml`, environment `pypi`. (A pending publisher creates the project on first publish, so it locks the name.)
2. On GitHub: Settings -> Environments -> create `pypi` (optionally require your approval).
3. Create a GitHub release for tag `v0.1.0`. The workflow builds, checks and uploads.

## Option B: upload from your own machine with an API token

```bash
python -m build
python -m twine check dist/*
python -m twine upload dist/*        # username: __token__, password: your PyPI token
```

Create the token on PyPI (scope: entire account for the first upload, then restrict it to the project). Never paste a token into a chat, a commit or an issue.

## After the first upload

- Bump the version in `pyproject.toml` and `src/abzu_evidence/__init__.py` (a test checks they match) and add a CHANGELOG entry.
- Tag `vX.Y.Z` and publish a release for each new version.
