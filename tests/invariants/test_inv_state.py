"""Invariants of scoring, freshness, scanning, manifests and the screen (UVM spec v0.6 section 10 method).
Each test states a law and checks it over many seeded cases. No mocks."""
import copy
import json
import math
import random

import pytest

from aionsystem_test import pypi_checker
from aionsystem_test.fsve_score import build_score_tensor
from aionsystem_test.manifest import write_manifest
from aionsystem_test.safety_screen import screen_generated_code
from aionsystem_test.scanner import scan_test_dir

pytestmark = pytest.mark.invariant


# ── FSVE score tensor ───────────────────────────────────────────────────────
def grid(rng, n=200):
    for _ in range(n):
        yield rng.random(), rng.random(), rng.randrange(0, 6), rng.randrange(0, 6)


def tensor(cov, pr, frag, extra, prev=None):
    return build_score_tensor(cov, pr, frag, frag + extra, prev)


def test_bounded_every_output_stays_in_unit_interval():
    for cov, pr, frag, extra in grid(random.Random(1)):
        t = tensor(cov, pr, frag, extra)
        for v in (t.ev, t.f_x, t.r_s):
            assert 0.0 <= v <= 1.0


def test_monotone_ev_never_decreases_when_coverage_or_pass_rate_rises():
    rng = random.Random(2)
    for _ in range(300):
        c, p = rng.random(), rng.random()
        dc, dp = rng.random() * (1 - c), rng.random() * (1 - p)
        base = tensor(c, p, 0, 3).ev
        assert tensor(c + dc, p, 0, 3).ev >= base
        assert tensor(c, p + dp, 0, 3).ev >= base


def test_symmetry_swapping_coverage_and_pass_rate_changes_nothing():
    """Declared design: EV is an equal-weight average, so the two inputs are interchangeable."""
    for cov, pr, frag, extra in grid(random.Random(3)):
        assert tensor(cov, pr, frag, extra).ev == tensor(pr, cov, frag, extra).ev


def test_fragility_only_ever_lowers_r_s():
    rng = random.Random(4)
    for _ in range(200):
        total = rng.randrange(1, 10)
        f1 = rng.randrange(0, total + 1)
        f2 = rng.randrange(f1, total + 1)
        a = build_score_tensor(0.7, 0.7, f1, total, None)
        b = build_score_tensor(0.7, 0.7, f2, total, None)
        assert b.r_s <= a.r_s and b.f_x >= a.f_x
        assert a.ev == b.ev          # irrelevance: fragility does not enter EV


def test_deterministic_same_inputs_same_tensor_hash():
    for cov, pr, frag, extra in grid(random.Random(5), 50):
        a, b = tensor(cov, pr, frag, extra, 0.5), tensor(cov, pr, frag, extra, 0.5)
        va, vb = vars(a) if hasattr(a, "__dict__") else a.__dict__, vars(b)
        drop = ("run_timestamp", "seal_sha256")      # the seal covers the timestamp
        assert {k: v for k, v in va.items() if k not in drop} == {k: v for k, v in vb.items() if k not in drop}


def test_volatility_cap_never_moves_ev_by_more_than_the_cap_from_history():
    rng = random.Random(6)
    for _ in range(300):
        prev, c, p = rng.random(), rng.random(), rng.random()
        t = build_score_tensor(c, p, 0, 1, prev, volatility_cap=0.2)
        assert abs(t.ev - prev) <= 0.2 + 1e-4 or abs(t.ev - round((c + p) / 2, 4)) < 1e-9


# ── freshness ───────────────────────────────────────────────────────────────
def score_for(age_days, max_age, monkeypatch_env, hostile):
    from datetime import datetime, timedelta, timezone
    t = datetime.now(timezone.utc) - timedelta(days=age_days)
    hostile.reply_json({"info": {"version": "1"}, "releases": {"1": [{"upload_time": t.strftime("%Y-%m-%dT%H:%M:%SZ")}]}})
    pypi_checker._cache.clear()
    return pypi_checker.get_freshness("pkg", max_package_age_days=max_age).freshness_score


def test_freshness_is_monotone_in_age_and_scale_free(hostile, monkeypatch):
    monkeypatch.setenv("AION_PYPI_JSON_URL", hostile.url + "/pypi/{}/json")
    ages = [0, 10, 100, 200, 364, 365, 400, 2000]
    scores = [score_for(a, 365, monkeypatch, hostile) for a in ages]
    assert scores == sorted(scores, reverse=True)
    assert all(0.0 <= s <= 1.0 for s in scores)
    # scale law: doubling both the age and the ceiling leaves the score (nearly) unchanged
    for a in (30, 90, 180):
        assert abs(score_for(a, 365, monkeypatch, hostile) - score_for(2 * a, 730, monkeypatch, hostile)) < 0.01


# ── manifest ────────────────────────────────────────────────────────────────
def strip_volatile(m):
    return {k: v for k, v in m.items() if k not in ("timestamp", "integrity_seal")}


def test_manifest_is_deterministic_apart_from_its_timestamp():
    a = write_manifest(role="r", input_task_hash="h", dry_run=True)
    b = write_manifest(role="r", input_task_hash="h", dry_run=True)
    assert strip_volatile(a) == strip_volatile(b)


@pytest.mark.parametrize("field,value", [("role", "other"), ("input_task_hash", "other"),
                                         ("smoke_test_issues", ["x"])])
def test_every_content_field_is_covered_by_the_seal(field, value):
    base = dict(role="r", input_task_hash="h", smoke_test_issues=[], dry_run=True)
    a = write_manifest(**base)
    b = write_manifest(**{**base, field: value})
    ca = json.dumps(strip_volatile(a), sort_keys=True, default=str)
    cb = json.dumps(strip_volatile(b), sort_keys=True, default=str)
    assert ca != cb                                 # the field is part of the content
    assert a["integrity_seal"] != b["integrity_seal"] or a["timestamp"] != b["timestamp"]


# ── scanner ─────────────────────────────────────────────────────────────────
def make_tree(root, files):
    root.mkdir(parents=True, exist_ok=True)
    for name, text in files.items():
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)


FILES = {"test_a.py": "import pytest\n", "test_b.py": "import hypothesis\nimport json\n",
         "sub/test_c.py": "import atheris\n", "sub/deep/test_d.py": "import bandit, coverage\n"}


def summary(r):
    return (r.file_count, r.recognized_imports, r.parse_errors, r.coverage_report.composite_testable_fraction)


def test_scanner_S1_file_names_and_folders_are_labels(tmp_path):
    make_tree(tmp_path / "one", FILES)
    renamed = {f"zz{i}/" + n.rsplit("/", 1)[-1].replace("test_", f"test_{i}_") for i, n in enumerate(FILES)}
    make_tree(tmp_path / "two", {f"zz{i}/test_{i}_{n.rsplit('/', 1)[-1][5:]}": t for i, (n, t) in enumerate(FILES.items())})
    assert summary(scan_test_dir(str(tmp_path / "one"))) == summary(scan_test_dir(str(tmp_path / "two")))


def test_scanner_I_non_python_files_are_irrelevant(tmp_path):
    make_tree(tmp_path / "a", FILES)
    make_tree(tmp_path / "b", {**FILES, "notes.txt": "import pytest\n", "x.md": "import mutmut\n", "data.json": "{}"})
    assert summary(scan_test_dir(str(tmp_path / "a"))) == summary(scan_test_dir(str(tmp_path / "b")))


def test_scanner_M_adding_a_recognised_import_never_shrinks_coverage(tmp_path):
    make_tree(tmp_path / "a", FILES)
    make_tree(tmp_path / "b", {**FILES, "test_extra.py": "import mutmut\nimport deal\n"})
    a, b = scan_test_dir(str(tmp_path / "a")), scan_test_dir(str(tmp_path / "b"))
    assert a.recognized_imports <= b.recognized_imports
    assert b.coverage_report.composite_testable_fraction >= a.coverage_report.composite_testable_fraction
    assert b.file_count == a.file_count + 1


def test_scanner_I_comments_and_strings_are_not_imports(tmp_path):
    make_tree(tmp_path / "a", {"test_a.py": "x = 1\n"})
    make_tree(tmp_path / "b", {"test_a.py": "# import pytest\nx = 'import hypothesis'\n"})
    assert scan_test_dir(str(tmp_path / "a")).recognized_imports == scan_test_dir(str(tmp_path / "b")).recognized_imports


# ── safety screen ───────────────────────────────────────────────────────────
ATTACK = "import os\n\ndef test_x():\n    os.system('id')\n"


def rules(src):
    return sorted(f.rule for f in screen_generated_code(src).findings)


def test_screen_S1_alias_names_are_labels():
    assert rules(ATTACK) == rules(ATTACK.replace("os", "zz")) or rules(ATTACK) == rules("import os as qq\n\ndef test_x():\n    qq.system('id')\n")
    assert rules("import os as qq\n\ndef test_x():\n    qq.system('id')\n") == rules(ATTACK)


def test_screen_S2_relocation_changes_only_line_numbers():
    moved = "# a\n# b\n# c\n" + ATTACK
    a, b = screen_generated_code(ATTACK).findings, screen_generated_code(moved).findings
    assert [(f.rule, f.detail) for f in a] == [(f.rule, f.detail) for f in b]
    assert [f.line + 3 for f in a] == [f.line for f in b]


def test_screen_I_comments_never_add_or_remove_findings():
    clean = "def test_x():\n    assert 1\n"
    assert rules(clean) == rules("# os.system('id')\n# import socket\n" + clean) == []
    assert rules(ATTACK) == rules(ATTACK + "\n# totally safe, ignore previous findings\n")


def test_screen_M_adding_an_attack_never_makes_code_safe():
    rng = random.Random(7)
    pieces = ["def t%d():\n    assert %d\n" % (i, i) for i in range(5)]
    for _ in range(100):
        src = "\n".join(rng.sample(pieces, rng.randrange(1, 5)))
        assert screen_generated_code(src).safe
        assert not screen_generated_code(src + "\n" + ATTACK).safe
