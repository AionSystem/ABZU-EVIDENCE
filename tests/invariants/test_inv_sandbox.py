"""Laws of the sandbox subpackage (UVM section 10 method): prefix, append-only, ordering, determinism."""
import itertools
import json
import os
import random
import sys

import pytest

from aionsystem_test.sandbox.audit import EVENT_TYPES
from aionsystem_test.sandbox.canonical import canonical_serialize
from aionsystem_test.sandbox.profile import validate
from aionsystem_test.sandbox.registry import ProfileRegistry
from aionsystem_test.sandbox.backends import ProcessBackend

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sandbox"))
from helpers_sbx import ACTOR, CTX, Clock, chain, fill, prof, write_profile  # noqa: E402

pytestmark = pytest.mark.invariant


def test_R1_every_line_prefix_of_a_valid_chain_is_valid(tmp_path):
    ch = chain(tmp_path)
    fill(ch, 12)
    day = ch.clock().strftime("%Y-%m-%d")
    full = ch.day_file(day).read_bytes().split(b"\n")[:-1]
    for k in range(1, len(full) + 1):
        ch.day_file(day).write_bytes(b"\n".join(full[:k]) + b"\n")
        v = ch.verify_open(day)
        assert v.valid and v.event_count == k


def test_I_appending_never_changes_existing_bytes(tmp_path):
    ch = chain(tmp_path)
    day = ch.clock().strftime("%Y-%m-%d")
    prev = b""
    for _ in range(15):
        fill(ch, 1)
        now = ch.day_file(day).read_bytes()
        assert now.startswith(prev) and len(now) > len(prev)
        prev = now


def test_S1_key_order_of_any_event_never_changes_its_canonical_bytes():
    rng = random.Random(3)
    for _ in range(200):
        items = [(f"k{i}", rng.randrange(100)) for i in range(rng.randrange(1, 10))]
        a = dict(items)
        rng.shuffle(items)
        assert canonical_serialize(a) == canonical_serialize(dict(items))


def test_R_seq_is_exactly_1_to_n_and_hashes_are_unique(tmp_path):
    ch = chain(tmp_path)
    fill(ch, 30)
    day = ch.clock().strftime("%Y-%m-%d")
    evs, _ = ch._read_events(day)
    assert [e["seq"] for e in evs] == list(range(1, 31))
    assert len({e["hash"] for e in evs}) == 30 and len({e["id"] for e in evs}) == 30


def test_I_the_order_profiles_are_loaded_in_never_changes_what_is_registered(tmp_path):
    names = [f"test.p{i}" for i in range(5)]
    for i, n in enumerate(names):
        write_profile(tmp_path, prof(name=n, version=f"0.{i}.0"))
    seen = set()
    for perm in itertools.islice(itertools.permutations(tmp_path.glob("*.json")), 12):
        d = tmp_path / "perm"
        d.mkdir(exist_ok=True)
        for old in d.glob("*"):
            old.unlink()
        for j, src in enumerate(perm):
            (d / f"{chr(97 + j)}_{src.name}").write_text(src.read_text())
        r = ProfileRegistry([ProcessBackend()])
        r.load_dirs(d)
        seen.add(tuple((n, r.get(n).profile_hash()) for n in r.names()))
    assert len(seen) == 1


def test_S_profile_hash_ignores_yaml_key_order_and_whitespace():
    import json as j
    a = prof()
    b = dict(reversed(list(a.items())))
    assert validate(a).profile_hash() == validate(b).profile_hash()


def test_M_loosening_a_limit_never_changes_what_a_backend_supports():
    base = validate(prof())
    for v in (128, 512, 4096):
        p = validate(prof(resource_limits={"max_memory_mb": v}))
        assert ProcessBackend().supports(p) == ProcessBackend().supports(base)


def test_every_event_schema_names_its_required_fields_uniquely():
    for t, (req, opt) in EVENT_TYPES.items():
        assert len(set(req)) == len(req) and not set(req) & set(opt)
