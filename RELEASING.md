# Releasing abzu-evidence to PyPI

**Facts that shape the process**

- PyPI's website cannot take file uploads. Files reach PyPI only from a tool (`twine`) with an API token, or from a GitHub Actions workflow using **Trusted Publishing**. The PyPI **Publishing** page only *registers* who may publish.
- A **pending publisher does not reserve the name.** The name is yours only after the first successful publish, so do not wait.
- GitHub Actions is **free for public repositories**. The repository is public, so the workflow in `.github/workflows/publish.yml` costs nothing. (If you would rather not use Actions at all, use Option B.)
- A release is **immutable**: its files and license can never be replaced, only yanked.
- The workflow file must exist on the default branch (`MASTER`) of the repository that you register. Merge the pull request that adds it first.

## Checklist before the first upload

1. **License.** Code: Apache-2.0 (`LICENSE`, `NOTICE`). Docs and specs: CC BY 4.0 (`LICENSE-DOCS.md`). Name: `TRADEMARK.md`. (Owner's decision, 2026-12-14; not legal advice.)
2. **Merge to `MASTER`** the pull request containing version `0.1.0`, `publish.yml` and these files.
3. **Name check:** `pip download abzu-evidence --no-deps` should say no matching distribution.
4. **PyPI account:** two-factor authentication on, email verified.

## Option A: Trusted Publishing (no token stored anywhere)

### A1. PyPI website (pypi.org)

1. Log in -> your username (top right) -> **Your projects**... for a *new* project go to **Account settings -> Publishing**.
2. Under **Add a new pending publisher**, choose the **GitHub** tab and fill in exactly:

   | Field | Value |
   |---|---|
   | PyPI Project Name | `abzu-evidence` |
   | Owner | `AionSystem` |
   | Repository name | `ABZU-EVIDENCE` |
   | Workflow name | `publish.yml` |
   | Environment name | `pypi` |

3. Click **Add**. It now shows under "Pending publishers".

### A2. GitHub website (github.com/AionSystem/ABZU-EVIDENCE)

1. **Settings -> Actions -> General**: Actions permissions = *Allow all actions and reusable workflows* (or allow `actions/*` and `pypa/gh-action-pypi-publish`).
2. **Settings -> Environments -> New environment**, name exactly `pypi`. Optional but recommended: tick **Required reviewers** and add yourself, so nothing publishes without your click.
3. Make sure the default branch `MASTER` contains `.github/workflows/publish.yml` (merge the PR).
4. **Releases -> Draft a new release**: tag `v0.1.0` (create on `MASTER`), title `0.1.0`, tick *Set as a pre-release* (alpha), **Publish release**.
5. **Actions** tab -> the `publish` run: `build` runs, then `publish` waits for your approval (if you added a reviewer) and uploads.
6. When it is green the project exists: `https://pypi.org/project/abzu-evidence/`. The pending publisher becomes a normal trusted publisher.

### If it fails

- *"invalid-publisher" / "token not matching"*: one of the five fields differs from the workflow run. Compare owner, repository (case matters for display, not matching), workflow file name, environment name.
- *Workflow does not start*: Actions disabled, or `publish.yml` is not on the default branch.
- *File already exists*: you cannot re-upload a version; bump the version.

## Option B: upload from your own computer (no Actions)

```bash
git clone https://github.com/AionSystem/ABZU-EVIDENCE && cd ABZU-EVIDENCE
python -m pip install build twine
python -m build
python -m twine check dist/*
python -m twine upload dist/*     # username: __token__   password: <your PyPI API token>
```

Create the token at pypi.org -> Account settings -> **API tokens** -> scope "Entire account" for the very first upload (the project does not exist yet); afterwards replace it with a token scoped to `abzu-evidence`. Never paste a token into a chat, a commit or an issue.

## After the first upload

- Bump the version in `pyproject.toml` **and** `src/abzu_evidence/__init__.py` (a test checks they match), add a CHANGELOG entry, tag `vX.Y.Z`, publish a release.
- Test the installed package in a clean virtual environment: `pip install abzu-evidence` then `abzu-evidence --help`.
