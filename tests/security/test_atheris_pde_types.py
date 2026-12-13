"""Fuzz harnesses for the real PDE builders.

Run under real atheris:  python tests/security/test_atheris_pde_types.py
"""
import math
import os
import sys

import atheris

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from aionsystem_test import pde_types as p
from helpers import build_finding, build_register, run_fuzz_corpus

SEVS = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]


def fuzz_build_finding_strings(data: atheris.FuzzedDataProvider):
    text = data.ConsumeUnicode(200)
    region = data.ConsumeUnicode(50)
    evidence = data.ConsumeUnicode(100)
    if not text.strip():
        try:
            build_finding(finding=text)
        except AssertionError:
            return
        raise AssertionError("blank finding text must be rejected")
    f = build_finding(finding=text, region=region, evidence=evidence, severity=data.PickValueInList(SEVS))
    assert len(f.finding_hash) == 64 and f.finding == text


def fuzz_confidence_floats(data: atheris.FuzzedDataProvider):
    c = data.ConsumeFloat()
    if math.isnan(c) or not (0.0 <= c <= 1.0):
        try:
            build_finding(finding_confidence=c)
        except AssertionError:
            return
        raise AssertionError(f"confidence {c!r} must be rejected")
    f = build_finding(finding_confidence=c)
    assert f.confidence_flag == ("ADEQUATE" if c >= p.CONFIDENCE_FLOOR else "LOW_CONFIDENCE")


def fuzz_register_many_findings(data: atheris.FuzzedDataProvider):
    n = data.ConsumeIntInRange(0, 120)
    fs = [build_finding(severity=data.PickValueInList(SEVS), finding_confidence=data.ConsumeProbability(),
                        domain=data.PickValueInList(["FLAWS", "GAPS", "OVERSIGHTS"])) for _ in range(n)]
    r = build_register(fs, scan_profile=data.PickValueInList(["QUICK", "FULL", "DEEP"]))
    assert r.total_findings == n and 0.0 <= r.pdes <= 1.0 and len(r.findings_register_hash) == 64


def fuzz_compute_pdes(data: atheris.FuzzedDataProvider):
    fs = [build_finding(severity=data.PickValueInList(SEVS), finding_confidence=data.ConsumeProbability())
          for _ in range(data.ConsumeIntInRange(0, 60))]
    pdes, _, gap = p.compute_pdes(fs, data.ConsumeIntInRange(1, 12))
    assert 0.0 <= pdes <= 1.0 and 0.0 <= gap <= 1.0 and not math.isnan(pdes)


def test_fuzz_build_finding_strings():
    assert run_fuzz_corpus(fuzz_build_finding_strings) > 100


def test_fuzz_confidence_floats():
    assert run_fuzz_corpus(fuzz_confidence_floats) > 100


def test_fuzz_register_many_findings():
    assert run_fuzz_corpus(fuzz_register_many_findings, n=60) > 50


def test_fuzz_compute_pdes():
    assert run_fuzz_corpus(fuzz_compute_pdes, n=100) > 50


def test_extreme_floats_are_rejected():
    import pytest
    for c in (float("nan"), float("inf"), float("-inf"), 1e308, -1e-308 * 1e10):
        with pytest.raises(AssertionError):
            build_finding(finding_confidence=c)


if __name__ == "__main__":
    atheris.Setup(sys.argv, fuzz_build_finding_strings)
    atheris.Fuzz()
