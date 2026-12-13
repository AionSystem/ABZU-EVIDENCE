"""Test helpers: thin wrappers over the real PDE builders.

The test suite was written against a simplified call style
(`finding=`, `region=`, minimal kwargs). These wrappers translate that
style into the real `build_finding` / `build_register` signatures and
delegate to them, so the real functions are still what gets exercised.
"""
from aionsystem_test import pde_types as _p


def build_finding(finding=None, region=None, finding_text=None, artifact_region=None, **kw):
    kw.setdefault("domain", "FLAWS")
    kw.setdefault("channel", "STRUCTURAL")
    kw.setdefault("severity", "MEDIUM")
    kw.setdefault("evidence", "test evidence")
    kw.setdefault("falsification_test", "test falsification")
    kw.setdefault("falsification_difficulty", 2)
    kw.setdefault("finding_confidence", 0.8)
    return _p.build_finding(
        finding_text=finding_text if finding_text is not None else (finding if finding is not None else "Test finding."),
        artifact_region=artifact_region if artifact_region is not None else (region if region is not None else "test_region"),
        **kw,
    )


def build_register(findings=(), artifact_id="test", artifact_version="1.0", scan_profile="FULL", **kw):
    return _p.build_register(list(findings), artifact_id, artifact_version, scan_profile, **kw)


def run_fuzz_corpus(harness, n=300, seed=1234, max_len=512):
    """Drive an atheris harness with a deterministic pseudo-random corpus (no libFuzzer needed).

    The harnesses are also runnable under real atheris:  python tests/security/test_atheris_<x>.py
    """
    import random

    import atheris

    rng = random.Random(seed)
    inputs = [b"", b"\x00", b"\xff" * 64, "💥é‮﻿\x00".encode()]
    inputs += [bytes(rng.getrandbits(8) for _ in range(rng.randint(0, max_len))) for _ in range(n)]
    for blob in inputs:
        harness(atheris.FuzzedDataProvider(blob))
    return len(inputs)


# ── real vs mocked classification (used by conftest.pytest_collection_modifyitems) ──────────
# mocked = the test, its class, or any fixture it uses replaces behaviour of the code under test
#          or of the outside world (monkeypatch.setattr, unittest.mock, `responses`, freezegun).
# real   = everything else: real code, real files, real subprocesses, real loopback sockets.
# Setting environment variables or the working directory is NOT mocking.
import inspect
import re

MOCK_RE = re.compile(
    r"monkeypatch\.(setattr|setitem|delattr|delitem)\b|unittest\.mock|\bMagicMock\b|\bAsyncMock\b"
    r"|\bmock\.patch\b|\bpatch\(|\bpatch\.object\b|\bmocker\b|\bresponses\.(activate|add|start)\b"
    r"|\bfreeze_time\b|\bMock\("
)


def _source_of(obj) -> str:
    try:
        return inspect.getsource(obj)
    except (OSError, TypeError):
        return ""


def classify_item(item) -> str:
    """Return 'mocked' or 'real' for a collected test item."""
    chunks = [_source_of(getattr(item, "function", None) or getattr(item, "obj", None))]
    cls = getattr(item, "cls", None)
    if cls is not None:
        chunks.append(_source_of(cls))
    info = getattr(item, "_fixtureinfo", None)
    if info is not None:
        for defs in info.name2fixturedefs.values():
            for d in defs:
                if not (getattr(d.func, "__module__", "") or "").startswith(("_pytest", "pytest")):
                    chunks.append(_source_of(d.func))   # skip pytest's own fixtures (their docstrings mention patching)
    return "mocked" if MOCK_RE.search("\n".join(chunks)) else "real"
