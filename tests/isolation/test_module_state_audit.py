"""Isolation: no hidden module-level mutable state in the package (beyond the declared PyPI cache)."""
import ast
import dataclasses
import gc
from pathlib import Path

import pytest

import abzu_evidence
from abzu_evidence import pypi_checker
from abzu_evidence.cal_gate import run_cal_gate
from abzu_evidence.config import Config
from abzu_evidence.stages import TESTING_STAGES

PKG = Path(abzu_evidence.__file__).parent
MUTABLE_CALLS = {"dict", "list", "set", "defaultdict", "OrderedDict", "deque", "Counter"}
# Declared, lock-protected module state. Anything new must be added here consciously.
ALLOWED = {("pypi_checker.py", "_cache"), ("pypi_checker.py", "_key_locks"), ("pypi_checker.py", "_info_cache")}


def module_level_mutables():
    found = []
    for py in sorted(PKG.glob("*.py")):
        tree = ast.parse(py.read_text())
        for node in tree.body:
            targets, value = [], None
            if isinstance(node, ast.Assign):
                targets, value = node.targets, node.value
            elif isinstance(node, ast.AnnAssign) and node.value is not None:
                targets, value = [node.target], node.value
            if value is None:
                continue
            mutable = isinstance(value, (ast.Dict, ast.List, ast.Set, ast.ListComp, ast.DictComp, ast.SetComp)) or (
                isinstance(value, ast.Call) and getattr(value.func, "id", getattr(value.func, "attr", "")) in MUTABLE_CALLS)
            if mutable:
                # ALL_CAPS (optionally _-prefixed) names are lookup-table constants by convention.
                found.extend((py.name, t.id) for t in targets
                             if isinstance(t, ast.Name) and not t.id.lstrip("_").isupper())
    return found


def test_only_declared_module_level_mutable_state():
    assert set(module_level_mutables()) - ALLOWED == set()


def test_pypi_cache_is_guarded_by_a_lock():
    import threading
    assert isinstance(pypi_checker._cache_lock, type(threading.Lock()))


def test_pypi_cache_reset_between_tests_is_possible():
    with pypi_checker._cache_lock:
        pypi_checker._cache["leak-check"] = {}
        pypi_checker._cache.clear()
        assert pypi_checker._cache == {}


def test_stage_specs_are_immutable():
    for spec in TESTING_STAGES.values():
        assert isinstance(spec.tools, frozenset)
        with pytest.raises(dataclasses.FrozenInstanceError):
            spec.tools = frozenset()


def test_cal_gate_has_no_shared_finding_accumulator():
    bad = "def f():\n    try:\n        pass\n    except:\n        pass\n"
    first = run_cal_gate(bad)
    clean = run_cal_gate("x = 1\n")
    again = run_cal_gate(bad)
    assert first.total_findings == again.total_findings > 0
    assert clean.total_findings == 0


def test_config_is_frozen_so_cannot_carry_state():
    with pytest.raises(dataclasses.FrozenInstanceError):
        Config().max_retries = 99


def test_freezegun_does_not_leak_into_unfrozen_tests():
    import datetime as dt
    from freezegun import freeze_time
    with freeze_time("2001-01-01"):
        assert dt.datetime.now().year == 2001
    assert dt.datetime.now().year >= 2025


def test_tmp_path_is_isolated_per_test(tmp_path):
    assert list(tmp_path.iterdir()) == []
    (tmp_path / "f.txt").write_text("x")


def test_gc_collect_leaves_cache_intact():
    with pypi_checker._cache_lock:
        pypi_checker._cache["k"] = {"v": 1}
    gc.collect()
    with pypi_checker._cache_lock:
        assert pypi_checker._cache["k"] == {"v": 1}
        pypi_checker._cache.clear()
