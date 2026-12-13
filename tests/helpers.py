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
