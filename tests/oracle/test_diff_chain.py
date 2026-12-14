"""Differential test of the audit chain: the package's verifier vs a hand-written, independent one,
on random chains and on thousands of random corruptions. They must agree on every single case."""
import json
import random

import pytest

import oracle
from aionsystem_test.sandbox.audit import AuditChain
from aionsystem_test.sandbox.canonical import canonical_serialize
from aionsystem_test.sandbox.audit import EVENT_TYPES

pytestmark = pytest.mark.oracle

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sandbox"))
from helpers_sbx import ACTOR, CTX, Clock


def random_payload(rng, etype):
    req, opt = EVENT_TYPES[etype]
    mk = lambda: rng.choice([rng.randrange(0, 10**6), "s" + "".join(rng.choice("abcé中\"\\\n\t") for _ in range(rng.randrange(0, 12))),
                             True, None, [1, "x", None], {"k": rng.randrange(5)}])
    return {k: mk() for k in req}


def build(tmp_path, rng, n):
    ch = AuditChain(tmp_path, clock=Clock()).open()
    types = list(EVENT_TYPES)
    for _ in range(n):
        t = rng.choice(types)
        ch.append(t, ACTOR, CTX, random_payload(rng, t), notes=rng.choice([None, "note ü"]))
    day = ch.clock().strftime("%Y-%m-%d")
    return ch, day


def test_canonical_bytes_agree_between_the_package_and_the_oracle():
    rng = random.Random(21)
    pool = ["", "a", "é", "中文", "\x00", "\x1f", "\"", "\\", "\n\r\t\b\f", " ", "\U0001f600", "\x7f"]
    for _ in range(3000):
        v = {rng.choice(pool) + str(i): rng.choice([None, True, False, rng.randrange(-10**9, 10**9), rng.choice(pool),
                                                    [rng.choice(pool), rng.randrange(9)], {"z": rng.choice(pool)}])
             for i in range(rng.randrange(0, 6))}
        assert canonical_serialize(v).decode("utf-8") == oracle.canon(v)


@pytest.mark.parametrize("seed", range(8))
def test_valid_chains_verify_in_both(tmp_path, seed):
    rng = random.Random(seed)
    ch, day = build(tmp_path, rng, rng.randrange(1, 40))
    text = ch.day_file(day).read_text()
    first = oracle.genesis_hash_of((ch.genesis_dir / "GENESIS.json").read_text())
    assert ch.verify_open(day).valid and oracle.verify_chain_text(text, first)


@pytest.mark.parametrize("seed", range(4))
def test_both_verifiers_agree_on_random_corruptions(tmp_path, seed):
    rng = random.Random(100 + seed)
    ch, day = build(tmp_path, rng, 25)
    path = ch.day_file(day)
    good = path.read_bytes()
    first = oracle.genesis_hash_of((ch.genesis_dir / "GENESIS.json").read_text())
    disagreements, detected = [], 0
    for trial in range(250):
        data = bytearray(good)
        kind = rng.choice(["flip", "flip", "delete_line", "swap_lines", "dup_line", "truncate", "insert_byte"])
        lines = good.split(b"\n")[:-1]
        if kind == "flip":
            data[rng.randrange(len(data))] ^= 1 << rng.randrange(8)
        elif kind == "delete_line":
            del lines[rng.randrange(len(lines))]
            data = bytearray(b"\n".join(lines) + b"\n")
        elif kind == "swap_lines":
            i, j = rng.sample(range(len(lines)), 2)
            lines[i], lines[j] = lines[j], lines[i]
            data = bytearray(b"\n".join(lines) + b"\n")
        elif kind == "dup_line":
            i = rng.randrange(len(lines))
            lines.insert(i, lines[i])
            data = bytearray(b"\n".join(lines) + b"\n")
        elif kind == "truncate":
            data = data[: rng.randrange(1, len(data))]
        else:
            data.insert(rng.randrange(len(data)), rng.randrange(256))
        path.write_bytes(bytes(data))
        ch._tail.clear()
        pkg = ch.verify_open(day).valid
        try:
            text = bytes(data).decode("utf-8")
            orc = oracle.verify_chain_text(text, first)
        except UnicodeDecodeError:
            orc = False
        if pkg != orc:
            disagreements.append((trial, kind, pkg, orc))
        detected += (not pkg)
    path.write_bytes(good)
    assert disagreements == []
    assert detected > 150                                   # the corruptions really are being caught
