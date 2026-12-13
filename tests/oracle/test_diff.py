"""Differential tests (UVM spec v0.6 section 17.4): the package against an independently structured oracle.
Disagreements are resolved by re-reading the intended behaviour, not by editing one side to match the other."""
import ast
import random
import string
from pathlib import Path

import pytest

import oracle
from aionsystem_test._text import safe_excerpt, strip_code_fence
from aionsystem_test.manifest import write_manifest
from aionsystem_test.pypi_checker import is_valid_package_name
from aionsystem_test.safety_screen import screen_generated_code

pytestmark = pytest.mark.oracle

CASES = 4000


def test_oracle_is_independent_of_the_package():
    tree = ast.parse(Path(oracle.__file__).read_text())
    mods = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
    mods |= {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    assert not any(m.split(".")[0] == "aionsystem_test" for m in mods)
    assert mods <= {"hashlib", "io", "json", "tokenize"}


# D1 ── package names
ALPHABET = string.ascii_letters + string.digits + "._-/\\ :;=<>[]@#%&?!$`'\"\n\t\x00е٣ａ-"


def rand_text(rng, lo, hi, alphabet):
    return "".join(rng.choice(alphabet) for _ in range(rng.randint(lo, hi)))


def test_D1_package_name_validators_agree_on_random_text():
    rng = random.Random(11)
    for _ in range(CASES):
        s = rand_text(rng, 0, 12, ALPHABET)
        assert is_valid_package_name(s) == oracle.valid_package_name(s), repr(s)


def test_D1_package_name_validators_agree_on_boundaries_and_nonstrings():
    for s in ["a", "a" * 100, "a" * 101, "a-", "-a", "a.b", "a..b", "A_B", "9", "a\n", "\na", "a b", "", "é", "ａ"]:
        assert is_valid_package_name(s) == oracle.valid_package_name(s), repr(s)
    for v in [None, 1, b"a", ["a"], object()]:
        assert is_valid_package_name(v) is False and oracle.valid_package_name(v) is False


# D2 ── code fences
FENCE_PIECES = ["```", "```python", "```json", "\n", "x = 1", "def f():\n    pass", " ", "`", "``", "a ```b``` c", "\r\n"]


def test_D2_fence_stripping_agrees_on_random_fenced_text():
    rng = random.Random(12)
    for _ in range(CASES):
        s = "".join(rng.choice(FENCE_PIECES) for _ in range(rng.randint(0, 6)))
        assert strip_code_fence(s) == oracle.strip_fence(s), repr(s)


# D3 ── excerpts
def test_D3_safe_excerpt_agrees_with_the_table_oracle():
    rng = random.Random(13)
    chars = [chr(c) for c in list(range(0, 300)) + [0x2028, 0x202E, 0x1F600, 0x10FFFF, 0xFFFF]]
    for _ in range(CASES):
        s = "".join(rng.choice(chars) for _ in range(rng.randint(0, 300)))
        lim = rng.choice([10, 80, 200])
        assert safe_excerpt(s, lim) == oracle.excerpt(s, lim)


# D4 ── screen: AST screen vs token-stream screen
SAFE_FRAGS = [
    "def test_{i}():\n    assert {i} == {i}\n", "import json\n", "import math\n", "x_{i} = [1, 2, 3]\n",
    "def helper_{i}(a):\n    return a * 2\n", "import pytest\n", "from hypothesis import given\n",
]
ATTACK_FRAGS = [
    "import os\nos.system('id')\n", "import subprocess\n", "import socket\n", "eval('1')\n", "exec('1')\n",
    "open('/etc/passwd')\n", "import shutil\nshutil.rmtree('x')\n", "__import__('os')\n", "x = getattr(os, 'sys' + 'tem')\n",
    "import requests\n", "open('../../x')\n", "().__class__.__bases__[0].__subclasses__()\n", "globals()\n",
    "import pickle\n", "from os import system as q\nq('id')\n", "import os as o\no.remove('x')\n",
]


def test_D4_ast_screen_and_token_screen_agree_on_generated_programs():
    rng = random.Random(14)
    for k in range(1500):
        frags = [rng.choice(SAFE_FRAGS).format(i=i) for i in range(rng.randint(1, 4))]
        attack = rng.random() < 0.5
        if attack:
            frags.insert(rng.randrange(len(frags) + 1), rng.choice(ATTACK_FRAGS))
        src = "\n".join(frags)
        ast_unsafe = not screen_generated_code(src).safe
        tok_unsafe = oracle.token_screen_unsafe(src)
        assert tok_unsafe is not None
        assert ast_unsafe == tok_unsafe == attack, (attack, ast_unsafe, tok_unsafe, src)


def test_D4_known_divergence_the_token_screen_is_blind_to_aliasing_the_ast_screen_is_not():
    """Documented difference between the two readings: an alias hides the dangerous NAME from a
    token scan only if the alias target is never spelled. `from os import path as p` spells nothing
    dangerous, and neither screen flags it. Pinned so a change in either is noticed."""
    src = "from os import path as p\ndef test_x():\n    assert p.sep\n"
    assert screen_generated_code(src).safe and oracle.token_screen_unsafe(src) is False


# D5 ── manifest seal
def test_D5_the_package_seal_verifies_under_the_independent_recomputation():
    rng = random.Random(15)
    for _ in range(300):
        m = write_manifest(role=rand_text(rng, 1, 8, string.ascii_letters), input_task_hash=rand_text(rng, 0, 16, string.hexdigits),
                           smoke_test_issues=[rand_text(rng, 0, 10, string.printable) for _ in range(rng.randint(0, 3))],
                           dry_run=True)
        assert oracle.verify_seal(m)
        assert m["integrity_seal"] == oracle.seal_of(m)


def test_D5_any_single_field_tamper_is_detected_by_the_oracle():
    m = write_manifest(role="r", input_task_hash="h", smoke_test_issues=["a"], dry_run=True)
    for key in [k for k in m if k != "integrity_seal"]:
        forged = dict(m)
        forged[key] = "TAMPERED" if not isinstance(m[key], (dict, list)) else {"x": 1}
        assert not oracle.verify_seal(forged), key
