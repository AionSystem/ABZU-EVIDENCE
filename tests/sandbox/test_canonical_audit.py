"""Canonical serialization and the audit chain: append, verify, seal, tamper evidence, breaks. Real files."""
import json
import threading

import pytest

from aionsystem_test.sandbox.audit import AuditChain, EVENT_TYPES, fmt_ts
from aionsystem_test.sandbox.canonical import canonical_serialize, hash_of
from aionsystem_test.sandbox.errors import (CanonicalError, ChainHalted, ChainWriteError, EventSchemaError, AuditError)
from helpers_sbx import ACTOR, CTX, START, Clock, chain, fill


# ── canonical ──────────────────────────────────────────────────────────────────────────────
def test_key_order_does_not_matter():
    assert canonical_serialize({"b": 1, "a": 2}) == canonical_serialize({"a": 2, "b": 1}) == b'{"a":2,"b":1}'


@pytest.mark.parametrize("bad", [1.5, float("nan"), {"a": 1.0}, [1, [2.5]], {1: 2}, object(), {"s": "\ud800"}, b"x"])
def test_unsupported_values_are_rejected(bad):
    with pytest.raises(CanonicalError):
        canonical_serialize(bad)


def test_depth_is_bounded():
    v = []
    for _ in range(100):
        v = [v]
    with pytest.raises(CanonicalError):
        canonical_serialize(v)


def test_non_ascii_is_utf8_not_escaped():
    assert canonical_serialize("é") == b'"\xc3\xa9"'


def test_timestamp_format_is_millisecond_truncated_utc():
    from datetime import datetime, timezone
    assert fmt_ts(datetime(2026, 1, 2, 3, 4, 5, 999999, tzinfo=timezone.utc)) == "2026-01-02T03:04:05.999Z"
    assert fmt_ts(datetime(2026, 1, 2, 3, 4, 5, 0, tzinfo=timezone.utc)) == "2026-01-02T03:04:05.000Z"


# ── append / verify ────────────────────────────────────────────────────────────────────────
def test_events_chain_from_genesis_and_verify(tmp_path):
    ch = chain(tmp_path)
    fill(ch, 5)
    day = ch.clock().strftime("%Y-%m-%d")
    evs, _ = ch._read_events(day)
    assert [e["seq"] for e in evs] == [1, 2, 3, 4, 5]
    assert evs[0]["prev_hash"] == ch.genesis_hash()
    assert all(evs[i]["prev_hash"] == evs[i - 1]["hash"] for i in range(1, 5))
    assert ch.verify_open(day).valid


def test_every_event_type_has_a_schema_and_rejects_wrong_payloads(tmp_path):
    ch = chain(tmp_path)
    assert len(EVENT_TYPES) >= 16
    for t, (req, opt) in EVENT_TYPES.items():
        with pytest.raises(EventSchemaError):
            ch.append(t, ACTOR, CTX, {})
        with pytest.raises(EventSchemaError):
            ch.append(t, ACTOR, CTX, {**{k: 1 for k in req}, "surprise": 1})


@pytest.mark.parametrize("actor,ctx", [({"kind": "root", "id": "x"}, CTX), ({"kind": "consumer"}, CTX),
                                       (ACTOR, {"sid": "s"}), (ACTOR, {**CTX, "backend": 5}), ("a", CTX), (ACTOR, None)])
def test_bad_actor_or_context_is_rejected(tmp_path, actor, ctx):
    with pytest.raises(EventSchemaError):
        chain(tmp_path).append("sandbox.start", actor, ctx, START)


def test_floats_and_oversized_strings_never_reach_the_chain(tmp_path):
    ch = chain(tmp_path)
    with pytest.raises(EventSchemaError):
        ch.append("sandbox.start", ACTOR, CTX, {**START, "priority": "x" * 5000})
    with pytest.raises(EventSchemaError):
        ch.append("sandbox.start", ACTOR, CTX, {**START, "priority": 1.5})
    with pytest.raises(EventSchemaError):
        ch.append("sandbox.start", ACTOR, CTX, START, notes="n" * 600)
    assert ch._days() == []                                # nothing was written


def test_concurrent_appends_keep_one_valid_chain(tmp_path):
    ch = chain(tmp_path)
    ts = [threading.Thread(target=lambda: fill(ch, 25)) for _ in range(8)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    day = ch.clock().strftime("%Y-%m-%d")
    v = ch.verify_open(day)
    assert v.valid and v.event_count == 200


# ── tamper evidence: every mutation of a stored file is detected ───────────────────────────
def lines(ch, day):
    return ch.day_file(day).read_text().splitlines()


def put(ch, day, ls):
    ch.day_file(day).write_text("\n".join(ls) + "\n")


@pytest.mark.parametrize("edit", ["payload", "ts", "actor", "type", "id", "notes_added", "seq_swap", "delete_middle", "reorder", "duplicate"])
def test_any_edit_of_a_stored_day_is_detected(tmp_path, edit):
    ch = chain(tmp_path)
    fill(ch, 6)
    day = ch.clock().strftime("%Y-%m-%d")
    ls = lines(ch, day)
    evs = [json.loads(x) for x in ls]
    if edit == "payload":
        evs[2]["payload"]["priority"] = "interactive"
    elif edit == "ts":
        evs[2]["ts"] = "2000-01-01T00:00:00.000Z"
    elif edit == "actor":
        evs[2]["actor"]["id"] = "evil"
    elif edit == "type":
        evs[2]["type"] = "process.exited"
    elif edit == "id":
        evs[2]["id"] = "00000000-0000-4000-8000-000000000000"
    elif edit == "notes_added":
        evs[2]["notes"] = "hello"
    elif edit == "seq_swap":
        evs[2]["seq"], evs[3]["seq"] = evs[3]["seq"], evs[2]["seq"]
    elif edit == "delete_middle":
        del evs[2]
    elif edit == "reorder":
        evs[2], evs[3] = evs[3], evs[2]
    elif edit == "duplicate":
        evs.insert(3, evs[2])
    put(ch, day, [json.dumps(e, sort_keys=True, separators=(",", ":")) for e in evs])
    assert not ch.verify_open(day).valid


def test_a_sealed_day_detects_tampering_through_the_seal_too(tmp_path):
    clock = Clock()
    ch = chain(tmp_path, clock)
    fill(ch, 4)
    day = clock().strftime("%Y-%m-%d")
    ch.rotate(day)
    assert ch.verify(day).valid and ch.verify_secondary(day)
    evs = [json.loads(x) for x in lines(ch, day)]
    evs.pop()                                              # drop the LAST event: chain links still hold, the seal does not
    put(ch, day, [json.dumps(e, sort_keys=True, separators=(",", ":")) for e in evs])
    assert ch.verify_open(day).valid                       # a bare chain cannot see tail deletion...
    v = ch.verify(day)                                     # ...the seal can
    assert not v.valid and v.reason == "event_count_mismatch"


def test_a_tampered_seal_is_detected_and_the_secondary_copy_disagrees(tmp_path):
    clock = Clock()
    ch = chain(tmp_path, clock)
    fill(ch, 3)
    day = clock().strftime("%Y-%m-%d")
    ch.rotate(day)
    sp = ch.seals / f"{day}.seal.json"
    seal = json.loads(sp.read_text())
    seal["event_count"] = 99
    sp.write_text(json.dumps(seal))
    assert ch.verify(day).reason == "seal_hash_mismatch"
    assert not ch.verify_secondary(day)


def test_a_sealed_day_refuses_further_appends(tmp_path):
    clock = Clock()
    ch = chain(tmp_path, clock)
    fill(ch, 2)
    ch.rotate(clock().strftime("%Y-%m-%d"))
    with pytest.raises(ChainWriteError):
        fill(ch, 1)


def test_days_chain_across_midnight_and_seals_chain_to_the_previous_seal(tmp_path):
    clock = Clock()
    ch = chain(tmp_path, clock)
    fill(ch, 3)
    d1 = clock().strftime("%Y-%m-%d")
    s1 = ch.rotate(d1)
    clock.next_day()
    fill(ch, 3)
    d2 = clock().strftime("%Y-%m-%d")
    e1, _ = ch._read_events(d1)
    e2, _ = ch._read_events(d2)
    assert e2[0]["prev_hash"] == e1[-1]["hash"] and e2[0]["prev_day_hash"] == s1["seal_hash"]
    s2 = ch.rotate(d2)
    assert s2["prev_day_seal_hash"] == s1["seal_hash"] and s2["first_event_prev_hash"] == e1[-1]["hash"]
    assert ch.verify(d1).valid and ch.verify(d2).valid


def test_a_day_without_events_does_not_break_the_seal_chain(tmp_path):
    """Design discrepancy fixed: seals chain to the most recent EARLIER seal, not the previous calendar day."""
    clock = Clock()
    ch = chain(tmp_path, clock)
    fill(ch, 2)
    d1 = clock().strftime("%Y-%m-%d")
    ch.rotate(d1)
    clock.next_day()
    clock.next_day()                                       # a quiet day with no events in between
    fill(ch, 2)
    d3 = clock().strftime("%Y-%m-%d")
    ch.rotate(d3)
    assert ch.verify(d1).valid and ch.verify(d3).valid


def test_an_unsealed_day_is_incomplete_for_verify_but_checkable_with_verify_open(tmp_path):
    ch = chain(tmp_path)
    fill(ch, 2)
    day = ch.clock().strftime("%Y-%m-%d")
    assert ch.verify(day).status == "INCOMPLETE" and ch.verify_open(day).valid


def test_unsealable_days_are_refused(tmp_path):
    ch = chain(tmp_path)
    fill(ch, 3)
    day = ch.clock().strftime("%Y-%m-%d")
    ls = lines(ch, day)
    e = json.loads(ls[1])
    e["payload"]["priority"] = "x"
    ls[1] = json.dumps(e, sort_keys=True, separators=(",", ":"))
    put(ch, day, ls)
    with pytest.raises(AuditError):
        ch.rotate(day)
    with pytest.raises(AuditError):
        ch.rotate("2000-01-01")


# ── breaks: halt, record, resolve ──────────────────────────────────────────────────────────
def test_a_broken_chain_halts_the_next_startup(tmp_path):
    clock = Clock()
    ch = chain(tmp_path, clock)
    fill(ch, 4)
    day = clock().strftime("%Y-%m-%d")
    ls = lines(ch, day)
    e = json.loads(ls[2])
    e["payload"]["priority"] = "x"
    ls[2] = json.dumps(e, sort_keys=True, separators=(",", ":"))
    put(ch, day, ls)
    with pytest.raises(ChainHalted):
        AuditChain(tmp_path, clock=clock).open()
    again = AuditChain(tmp_path, clock=clock)
    with pytest.raises(ChainHalted):
        again.open()                                        # still halted until an operator decides
    assert (again.breaks / "HALT").exists()


def test_a_torn_tail_is_trimmed_to_the_last_valid_line_and_halts(tmp_path):
    clock = Clock()
    ch = chain(tmp_path, clock)
    fill(ch, 4)
    day = clock().strftime("%Y-%m-%d")
    with open(ch.day_file(day), "ab") as f:
        f.write(b'{"id":"torn","ts":"2026')                # a crash mid-write
    with pytest.raises(ChainHalted):
        AuditChain(tmp_path, clock=clock).open()
    again = AuditChain(tmp_path, clock=clock)
    assert again.verify_open(day).valid                     # the torn line is gone, 4 valid events remain
    assert again.verify_open(day).event_count == 4


def test_declare_resumes_and_records_the_decision_in_the_chain(tmp_path):
    clock = Clock()
    ch = chain(tmp_path, clock)
    fill(ch, 4)
    day = clock().strftime("%Y-%m-%d")
    ls = lines(ch, day)
    e = json.loads(ls[1])
    e["payload"]["priority"] = "x"
    ls[1] = json.dumps(e, sort_keys=True, separators=(",", ":"))
    put(ch, day, ls)
    c2 = AuditChain(tmp_path, clock=clock)
    with pytest.raises(ChainHalted):
        c2.open()
    c2._opened = True
    with pytest.raises(AuditError):
        c2.resolve_break("whatever", "op")
    out = c2.resolve_break("declare", "alice", "known disk fault")
    assert out["decision"] == "declare" and not c2.halted()
    v = c2.verify_open(day)
    assert not v.valid                                       # the break is still a fact...
    assert c2._mark_declared(day, v).declared                # ...but it is now a declared one
    last = [json.loads(x) for x in lines(c2, day)][-1]
    assert last["type"] == "chain.break_detected" and "alice" in last["notes"]


def test_halt_decision_changes_nothing(tmp_path):
    clock = Clock()
    ch = chain(tmp_path, clock)
    fill(ch, 3)
    day = clock().strftime("%Y-%m-%d")
    ls = lines(ch, day)
    e = json.loads(ls[1])
    e["payload"]["priority"] = "x"
    ls[1] = json.dumps(e, sort_keys=True, separators=(",", ":"))
    put(ch, day, ls)
    c2 = AuditChain(tmp_path, clock=clock)
    with pytest.raises(ChainHalted):
        c2.open()
    c2._opened = True
    c2.resolve_break("halt", "op")
    assert c2.halted()
    with pytest.raises(ChainHalted):
        c2.append("sandbox.start", ACTOR, CTX, START)


def test_fork_starts_a_fresh_chain_from_a_new_genesis(tmp_path):
    clock = Clock()
    ch = chain(tmp_path, clock)
    fill(ch, 3)
    day = clock().strftime("%Y-%m-%d")
    ls = lines(ch, day)
    e = json.loads(ls[1])
    e["payload"]["priority"] = "x"
    ls[1] = json.dumps(e, sort_keys=True, separators=(",", ":"))
    put(ch, day, ls)
    c2 = AuditChain(tmp_path, clock=clock)
    with pytest.raises(ChainHalted):
        c2.open()
    c2._opened = True
    c2.resolve_break("fork", "alice")
    assert (c2.breaks / f"{day}.jsonl.broken").exists()
    assert c2.verify_open(day).valid and c2.verify_open(day).event_count == 1
    fill(c2, 2)
    assert c2.verify_open(day).valid
    reopened = AuditChain(tmp_path, clock=clock).open()
    assert reopened.verify_open(day).valid


def test_the_genesis_is_written_once_and_never_replaced(tmp_path):
    ch = chain(tmp_path)
    g1 = (ch.genesis_dir / "GENESIS.json").read_bytes()
    chain(tmp_path)
    assert (ch.genesis_dir / "GENESIS.json").read_bytes() == g1
