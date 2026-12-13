"""Fuzz harnesses for the real CAL + FA gates.

Run under real atheris:  python tests/security/test_atheris_cal_gate.py
Under pytest, a deterministic corpus drives the same harnesses.
"""
import os
import sys

import atheris

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from aionsystem_test.cal_gate import run_cal_gate
from aionsystem_test.fa_gate import run_fa_gate
from aionsystem_test.pde_types import FindingsRegister
from helpers import run_fuzz_corpus


def fuzz_arbitrary_source(data: atheris.FuzzedDataProvider):
    """Arbitrary text → both gates return a FindingsRegister; never raise."""
    src = data.ConsumeUnicode(data.remaining_bytes()) or "pass"
    if not src.strip():
        src = "pass"
    for gate in (run_cal_gate, run_fa_gate):
        reg = gate(src)
        assert isinstance(reg, FindingsRegister)
        assert 0.0 <= reg.pdes <= 1.0 and reg.total_findings == len(reg.findings)


def fuzz_deeply_nested(data: atheris.FuzzedDataProvider):
    """Deep nesting must not crash the gate with an unhandled RecursionError."""
    depth = data.ConsumeIntInRange(1, 60)
    kind = data.ConsumeIntInRange(0, 2)
    if kind == 0:
        src = "".join("    " * i + "if True:\n" for i in range(depth)) + "    " * depth + "pass\n"
    elif kind == 1:
        src = "x = " + "(" * depth + "1" + ")" * depth + "\n"
    else:
        src = "".join("    " * i + f"def f{i}():\n" for i in range(depth)) + "    " * depth + "pass\n"
    assert isinstance(run_cal_gate(src), FindingsRegister)


def fuzz_mutated_valid_code(data: atheris.FuzzedDataProvider):
    """Take valid code and splice fuzz bytes into it."""
    base = "def f(x):\n    for i in range(x):\n        pass\n    try:\n        return x\n    except ValueError:\n        raise\n"
    pos = data.ConsumeIntInRange(0, len(base))
    junk = data.ConsumeUnicode(32)
    assert isinstance(run_cal_gate(base[:pos] + junk + base[pos:] or "pass"), FindingsRegister)


def test_fuzz_arbitrary_source():
    assert run_fuzz_corpus(fuzz_arbitrary_source) > 100


def test_fuzz_deeply_nested():
    assert run_fuzz_corpus(fuzz_deeply_nested, n=200) > 100


def test_fuzz_mutated_valid_code():
    assert run_fuzz_corpus(fuzz_mutated_valid_code) > 100


def test_known_pathological_inputs():
    for src in ("\x00", "def f(:\n", "(" * 2000, "if True:\n" * 300, "x=1\r\n\r\n", "﻿pass"):
        assert isinstance(run_cal_gate(src), FindingsRegister)


if __name__ == "__main__":
    atheris.Setup(sys.argv, fuzz_arbitrary_source)
    atheris.Fuzz()
