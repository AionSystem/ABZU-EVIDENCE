"""
audit.py - the hash-chained audit chain (AION_SANDBOX Part 4), ported to pure Python.

Append-only JSONL, one file per UTC day; every event's hash covers the previous event's hash; daily seals
chain across days; verification is a linear scan; a break halts the chain until an operator decides
(halt | declare | fork). Tamper-EVIDENT, not tamper-proof (Part 4 sections 4.6 and 4.10): an actor who can
rewrite chain, seals AND the secondary copy can rewrite history consistently.

Deviations from the design text, each a discrepancy found while porting (see frameworks/sandbox README):
  - the seal carries ``first_event_prev_hash`` (the design's verifier used it but never stored it);
  - ``verify_open`` checks an UNSEALED day (the design's verify() needs a seal, yet startup and crash
    recovery must check the open day);
  - the hash covers EVERY field except ``hash`` (the design hashed eight named fields, which left the
    optional ``notes`` / ``prev_day_hash`` editable without detection);
  - a seal chains to the MOST RECENT EARLIER seal, not the previous calendar day (days without events exist).
Compression (zstd) is deferred: the zstandard package is not a dependency.
"""
import hashlib
import json
import os
import platform
import threading
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Optional

from .canonical import canonical_serialize, hash_of, sha256_hex
from .errors import (AuditError, CanonicalError, ChainHalted, ChainWriteError, EventSchemaError)
from .version import AUDIT_SCHEMA, GENESIS_SCHEMA, SEAL_SCHEMA, __version__

ZERO_HASH = "0" * 64
ACTOR_KINDS = frozenset({"sandbox", "orchestrator", "consumer", "operator", "system"})
BACKENDS = frozenset({"container", "process", "windows", "wsl", "none"})
MAX_STR = 1024

# type -> (required payload keys, optional payload keys). Sixteen v0.1 types plus the three reserved in the tree.
EVENT_TYPES = {
    "sandbox.start": (("profile_required_capabilities", "priority", "consumer_requested"), ("event_note", "from_version", "to_version", "graceful")),
    "backend.selected": (("backend", "reason", "available_backends"), ()),
    "enforcement.applied": (("applied_components", "applied_order"), ("not_enforced",)),
    "enforcement.failed": (("failed_component", "error_code", "error_message", "rollback_performed"), ()),
    "enforcement.destroyed": (("reason", "duration_ms"), ()),
    "process.spawned": (("pid", "command_hash"), ()),
    "process.exited": (("pid", "exit_code", "duration_ms"), ("stdout_hash", "stderr_hash")),
    "process.killed": (("pid", "signal", "reason"), ()),
    "resource.limit_reached": (("limit_name", "current_value", "ceiling", "action"), ()),
    "concurrency.admitted": (("active_count", "ceiling", "wait_ms"), ()),
    "concurrency.rejected": (("active_count", "ceiling", "priority", "reason"), ()),
    "policy.violation": (("attempted_action", "profile_rule", "denied_by"), ()),
    "profile.loaded": (("profile_name", "profile_version", "profile_hash", "validation_rules_passed"), ()),
    "profile.rejected": (("profile_name", "profile_version", "failed_rule", "error_code"), ()),
    "chain.rotated": (("sealed_date", "seal_hash", "event_count"), ()),
    "chain.break_detected": (("break_at_seq", "expected_prev_hash", "found_prev_hash", "detected_by"), ()),
    "profile.superseded": (("profile_name", "from_version", "to_version"), ()),
    "orphan.swept": (("orphan_type", "count", "sample_ids"), ()),
    "wsl.cold_start_measured": (("duration_ms",), ()),
}


_NOFOLLOW = getattr(os, "O_NOFOLLOW", 0)


def _atomic_write(path: Path, text: str) -> None:
    """Write via a unique temp file created O_EXCL|O_NOFOLLOW, then rename over *path*.
    A pre-planted symlink at the temp name or at *path* can never redirect the write to another file."""
    tmp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | _NOFOLLOW, 0o644)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except FileNotFoundError:
            pass
        raise


def utc_now() -> datetime:
    return datetime.now(tz=timezone.utc)


def fmt_ts(dt: datetime) -> str:
    """ISO 8601 UTC, ALWAYS three millisecond digits, truncated (not rounded), suffix Z."""
    dt = dt.astimezone(timezone.utc)
    return dt.strftime("%Y-%m-%dT%H:%M:%S.") + "%03dZ" % (dt.microsecond // 1000)


@dataclass(frozen=True)
class Verdict:
    status: str                       # VALID | INVALID | INCOMPLETE
    reason: str = ""
    first_break_seq: Optional[int] = None
    declared: bool = False            # the break was acknowledged by an operator (resolve_break declare)
    event_count: int = 0

    @property
    def valid(self) -> bool:
        return self.status == "VALID"


def _validate_event_fields(etype, actor, context, payload, notes) -> None:
    if etype not in EVENT_TYPES:
        raise EventSchemaError(f"unknown event type {etype!r}")
    if not (isinstance(actor, dict) and set(actor) == {"kind", "id"} and actor["kind"] in ACTOR_KINDS
            and isinstance(actor["id"], str)):
        raise EventSchemaError("actor must be {kind: one of %s, id: str}" % sorted(ACTOR_KINDS))
    need = {"sid", "job", "profile", "profile_version", "backend"}
    if not (isinstance(context, dict) and set(context) == need and all(isinstance(v, str) for v in context.values())):
        raise EventSchemaError("context must have exactly the string keys %s" % sorted(need))
    required, optional = EVENT_TYPES[etype]
    if not isinstance(payload, dict):
        raise EventSchemaError("payload must be an object")
    missing = [k for k in required if k not in payload]
    extra = [k for k in payload if k not in required and k not in optional]
    if missing or extra:
        raise EventSchemaError(f"{etype}: payload missing {missing} / unexpected {extra}")
    if notes is not None and (not isinstance(notes, str) or len(notes) > 512):
        raise EventSchemaError("notes must be a string of at most 512 characters")

    def walk(v):
        if isinstance(v, str) and len(v) > MAX_STR:
            raise EventSchemaError("string longer than %d characters (events record structure, not content)" % MAX_STR)
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, (list, tuple)):
            for x in v:
                walk(x)
    walk(payload)


def _body(event: dict) -> dict:
    return {k: v for k, v in event.items() if k != "hash"}


def event_hash(event: dict) -> str:
    return hash_of(_body(event))


class AuditChain:
    """The chain at ``root/audit``. One instance per orchestration process (the process lock enforces it)."""

    def __init__(self, root, clock: Callable[[], datetime] = utc_now):
        self.base = Path(root) / "audit"
        self.chain = self.base / "chain"
        self.seals = self.base / "seals"
        self.genesis_dir = self.base / "genesis"
        self.breaks = self.base / "breaks"
        self.secondary = self.base / "seals_secondary"
        self.clock = clock
        self._lock = threading.RLock()
        self._tail: dict = {}          # date -> (last_seq, last_hash)
        self._opened = False

    # ── setup ──────────────────────────────────────────────────────────────────────────────
    def open(self) -> "AuditChain":
        with self._lock:
            for d in (self.chain, self.seals, self.genesis_dir, self.breaks, self.secondary):
                d.mkdir(parents=True, exist_ok=True)
            self._ensure_genesis()
            self._opened = True
            self.check_halt()
            self._startup_verify()
            return self

    def _genesis_path(self) -> Path:
        cur = self.genesis_dir / "CURRENT"
        name = cur.read_text(encoding="utf-8").strip() if cur.exists() else "GENESIS.json"
        return self.genesis_dir / name

    def _ensure_genesis(self) -> None:
        path = self.genesis_dir / "GENESIS.json"
        if not path.exists():
            host = sha256_hex(f"{platform.node()}|{uuid.getnode()}".encode())
            rec = {"schema": GENESIS_SCHEMA, "created": fmt_ts(self.clock()), "host_fingerprint": host,
                   "sandbox_version": __version__, "prev_hash": ZERO_HASH}
            data = json.dumps(rec, sort_keys=True, indent=2).encode()
            try:                                     # one-shot: O_EXCL, an existing genesis is never replaced
                fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
            except FileExistsError:
                return
            with os.fdopen(fd, "wb") as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())

    def genesis_hash(self) -> str:
        rec = json.loads(self._genesis_path().read_text(encoding="utf-8"))
        return hash_of(rec)

    # ── halting ────────────────────────────────────────────────────────────────────────────
    def halted(self) -> bool:
        return (self.breaks / "HALT").exists()

    def check_halt(self) -> None:
        if self.halted():
            raise ChainHalted("the audit chain has an unresolved break; run `resolve_break` (halt | declare | fork)")

    # ── paths and tails ────────────────────────────────────────────────────────────────────
    def day_file(self, date: str) -> Path:
        return self.chain / f"{date}.jsonl"

    def _days(self) -> list:
        return sorted(p.name[:-6] for p in self.chain.glob("*.jsonl"))

    def _earlier_seal(self, date: str) -> Optional[dict]:
        cands = sorted(p for p in self.seals.glob("*.seal.json") if p.name[:-10] < date)
        return json.loads(cands[-1].read_text(encoding="utf-8")) if cands else None

    def _read_events(self, date: str) -> tuple:
        """-> (events, truncated_tail: bool). A malformed LAST line is a truncation; a malformed earlier line raises."""
        path = self.day_file(date)
        if not path.exists():
            return [], False
        raw = path.read_bytes().split(b"\n")
        if raw and raw[-1] == b"":
            raw.pop()
        events, truncated = [], False
        for i, line in enumerate(raw):
            try:
                ev = json.loads(line.decode("utf-8"))
                if not isinstance(ev, dict):
                    raise ValueError("not an object")
                events.append(ev)
            except (ValueError, UnicodeDecodeError):
                if i == len(raw) - 1:
                    truncated = True
                else:
                    raise AuditError(f"{date}: malformed event on line {i + 1} (mid-chain)")
        return events, truncated

    def _expected_first_prev(self, date: str) -> str:
        """prev_hash that the first event of *date* must carry: last event of the nearest earlier day, or genesis."""
        earlier = [d for d in self._days() if d < date]
        for d in reversed(earlier):
            events, _ = self._read_events(d)
            if events:
                return events[-1]["hash"]
        return self.genesis_hash()

    def _state(self, date: str) -> tuple:
        if date not in self._tail:
            events, truncated = self._read_events(date)
            if truncated:
                raise ChainHalted(f"{date}: truncated tail; run startup verification and resolve the break")
            if events:
                self._tail[date] = (events[-1]["seq"], events[-1]["hash"])
            else:
                self._tail[date] = (0, self._expected_first_prev(date))
        return self._tail[date]

    # ── append ─────────────────────────────────────────────────────────────────────────────
    def append(self, etype: str, actor: dict, context: dict, payload: dict, notes: Optional[str] = None) -> dict:
        with self._lock:
            if not self._opened:
                raise AuditError("chain is not open")
            self.check_halt()
            _validate_event_fields(etype, actor, context, payload, notes)
            now = self.clock()
            date = now.astimezone(timezone.utc).strftime("%Y-%m-%d")
            if (self.seals / f"{date}.seal.json").exists():
                raise ChainWriteError(f"{date} is already sealed; a sealed day is never appended to")
            seq, prev = self._state(date)
            ev = {"id": str(uuid.uuid4()), "ts": fmt_ts(now), "seq": seq + 1, "type": etype, "actor": actor,
                  "context": context, "payload": payload, "prev_hash": prev}
            if seq == 0:
                earlier = self._earlier_seal(date)
                if earlier is not None:
                    ev["prev_day_hash"] = earlier["seal_hash"]
            if notes is not None:
                ev["notes"] = notes
            try:
                ev["hash"] = event_hash(ev)
                line = canonical_serialize(ev) + b"\n"
            except CanonicalError as e:
                raise EventSchemaError(f"{etype}: {e}") from e
            try:
                fd = os.open(self.day_file(date), os.O_APPEND | os.O_CREAT | os.O_WRONLY | _NOFOLLOW, 0o644)   # never through a symlink
                try:
                    os.write(fd, line)
                    os.fsync(fd)
                finally:
                    os.close(fd)
            except OSError as e:
                raise ChainWriteError(f"cannot append to the audit chain: {e}") from e
            self._tail[date] = (ev["seq"], ev["hash"])
            return ev

    # ── verification ───────────────────────────────────────────────────────────────────────
    def verify_open(self, date: str) -> Verdict:
        """Chain-only verification of a day (sealed or not): hashes, links, contiguous seq."""
        try:
            events, truncated = self._read_events(date)
        except AuditError as e:
            return Verdict("INVALID", reason=f"malformed_event: {e}")
        if not events and not truncated:
            return Verdict("INCOMPLETE", reason="no_events")
        expected = self._expected_first_prev(date)
        for i, ev in enumerate(events):
            if not isinstance(ev, dict) or "hash" not in ev or "seq" not in ev or "prev_hash" not in ev:
                return Verdict("INVALID", reason="malformed_event", first_break_seq=i + 1, event_count=len(events))
            if ev["seq"] != i + 1:
                return Verdict("INVALID", reason="seq_gap", first_break_seq=ev.get("seq"), event_count=len(events))
            try:
                recomputed = event_hash(ev)
            except CanonicalError:
                return Verdict("INVALID", reason="event_not_canonical", first_break_seq=ev["seq"], event_count=len(events))
            if recomputed != ev["hash"]:
                return Verdict("INVALID", reason="event_hash_mismatch", first_break_seq=ev["seq"], event_count=len(events))
            if ev["prev_hash"] != expected:
                return Verdict("INVALID", reason="prev_hash_mismatch", first_break_seq=ev["seq"], event_count=len(events))
            expected = ev["hash"]
        if truncated:
            return Verdict("INVALID", reason="truncated_tail", first_break_seq=len(events) + 1, event_count=len(events))
        return Verdict("VALID", event_count=len(events))

    def verify(self, date: str) -> Verdict:
        """Seven-step verification of a SEALED day (Part 4 section 4.8, with the deviations in the module docstring)."""
        sp = self.seals / f"{date}.seal.json"
        if not sp.exists():
            return Verdict("INCOMPLETE", reason="unsealed")
        try:
            seal = json.loads(sp.read_text(encoding="utf-8"))
        except ValueError:
            return Verdict("INVALID", reason="seal_unreadable")
        body = {k: v for k, v in seal.items() if k != "seal_hash"}
        if hash_of(body) != seal.get("seal_hash"):
            return Verdict("INVALID", reason="seal_hash_mismatch")
        prev = self._earlier_seal(date)
        if (prev["seal_hash"] if prev else None) != seal.get("prev_day_seal_hash"):
            return Verdict("INVALID", reason="seal_chain_broken")
        v = self.verify_open(date)
        if not v.valid:
            return self._mark_declared(date, v)
        events, _ = self._read_events(date)
        if len(events) != seal["event_count"]:
            return Verdict("INVALID", reason="event_count_mismatch")
        if events[0]["prev_hash"] != seal["first_event_prev_hash"]:
            return Verdict("INVALID", reason="first_prev_hash_mismatch", first_break_seq=1)
        if events[-1]["hash"] != seal["last_event_hash"]:
            return Verdict("INVALID", reason="last_hash_mismatch", first_break_seq=seal["last_event_seq"])
        concat = b"".join(canonical_serialize(_body(e)) for e in events)
        if sha256_hex(concat) != seal["file_hash"]:
            return Verdict("INVALID", reason="file_hash_mismatch")
        return Verdict("VALID", event_count=len(events))

    def _mark_declared(self, date: str, v: Verdict) -> Verdict:
        for p in self.breaks.glob(f"{date}-*-resolved.json"):
            rec = json.loads(p.read_text(encoding="utf-8"))
            if rec.get("decision") in ("declare", "fork") and rec.get("break_at_seq") == v.first_break_seq:
                return Verdict(v.status, v.reason, v.first_break_seq, declared=True, event_count=v.event_count)
        return v

    # ── sealing ────────────────────────────────────────────────────────────────────────────
    def rotate(self, date: str) -> dict:
        """Seal *date*. Refuses to seal a day that does not verify (Part 4 section 4.7)."""
        with self._lock:
            sp = self.seals / f"{date}.seal.json"
            if sp.exists():
                raise AuditError(f"{date} is already sealed")
            v = self.verify_open(date)
            if not v.valid:
                raise AuditError(f"{date} is unsealable: {v.reason}")
            events, _ = self._read_events(date)
            prev = self._earlier_seal(date)
            seal = {
                "schema": SEAL_SCHEMA, "date": date, "event_count": len(events),
                "first_event_seq": 1, "last_event_seq": len(events),
                "first_event_hash": events[0]["hash"], "last_event_hash": events[-1]["hash"],
                "first_event_prev_hash": events[0]["prev_hash"],
                "file_hash": sha256_hex(b"".join(canonical_serialize(_body(e)) for e in events)),
                "prev_day_seal_hash": prev["seal_hash"] if prev else None,
                "sealed_at": fmt_ts(self.clock()),
            }
            seal["seal_hash"] = hash_of(seal)
            for target in (sp, self.secondary / sp.name):
                _atomic_write(target, json.dumps(seal, sort_keys=True, indent=2))
            return seal

    def verify_secondary(self, date: str) -> bool:
        """The second-medium copy of the seal must equal the primary (Part 4 section 4.10)."""
        a, b = self.seals / f"{date}.seal.json", self.secondary / f"{date}.seal.json"
        return a.exists() and b.exists() and a.read_bytes() == b.read_bytes()

    # ── breaks ─────────────────────────────────────────────────────────────────────────────
    def record_break(self, date: str, seq: int, expected: str, found: str, detected_by: str) -> Path:
        rec = {"date": date, "break_at_seq": seq, "expected_prev_hash": expected, "found_prev_hash": found,
               "detected_by": detected_by, "detected_at": fmt_ts(self.clock())}
        p = self.breaks / f"{date}-{seq}.json"
        _atomic_write(p, json.dumps(rec, sort_keys=True, indent=2))
        _atomic_write(self.breaks / "HALT", p.name)
        return p

    def _startup_verify(self) -> None:
        """Verify the last sealed day and the open day; a failure halts (fail closed, Part 4 section 4.8)."""
        problems = []
        sealed = sorted(p.name[:-10] for p in self.seals.glob("*.seal.json"))
        if sealed:
            v = self.verify(sealed[-1])
            if not v.valid and not v.declared:
                problems.append((sealed[-1], v))
        for date in self._days()[-2:]:
            if date in sealed:
                continue
            v = self.verify_open(date)
            if v.status == "INVALID" and not self._mark_declared(date, v).declared:
                problems.append((date, v))
        if problems:
            date, v = problems[0]
            if v.reason == "truncated_tail":     # keep every valid line, drop the torn tail (Part 5 crash 3)
                events, _ = self._read_events(date)
                _atomic_write(self.day_file(date), b"".join(canonical_serialize(e) + b"\n" for e in events).decode("utf-8"))
                self._tail.pop(date, None)
            self.record_break(date, v.first_break_seq or 0, "", "", v.reason)
            raise ChainHalted(f"{date}: {v.reason} (seq {v.first_break_seq}); the chain is halted")

    def resolve_break(self, decision: str, operator: str, note: str = "") -> dict:
        if decision not in ("halt", "declare", "fork"):
            raise AuditError("decision must be halt, declare or fork")
        if not self.halted():
            raise AuditError("there is no unresolved break")
        name = (self.breaks / "HALT").read_text(encoding="utf-8").strip()
        rec = json.loads((self.breaks / name).read_text(encoding="utf-8"))
        out = {**rec, "decision": decision, "operator": operator, "note": note[:512], "resolved_at": fmt_ts(self.clock())}
        if decision == "halt":
            return out
        if decision == "fork":
            n = len(list(self.genesis_dir.glob("GENESIS*.json")))
            sealed = sorted(p.name[:-10] for p in self.seals.glob("*.seal.json"))
            last_good = json.loads((self.seals / f"{sealed[-1]}.seal.json").read_text())["seal_hash"] if sealed else ZERO_HASH
            rec_g = {"schema": GENESIS_SCHEMA, "created": fmt_ts(self.clock()), "sandbox_version": __version__,
                     "prev_hash": ZERO_HASH, "prev_genesis_hash": last_good, "fork_of": name}
            gname = f"GENESIS.fork{n}.json"
            _atomic_write(self.genesis_dir / gname, json.dumps(rec_g, sort_keys=True, indent=2))
            _atomic_write(self.genesis_dir / "CURRENT", gname)
            broken = self.day_file(rec["date"])
            if broken.exists():
                os.replace(broken, self.breaks / f"{rec['date']}.jsonl.broken")
            self._tail.clear()
        _atomic_write(self.breaks / f"{rec['date']}-{rec['break_at_seq']}-resolved.json",
                      json.dumps(out, sort_keys=True, indent=2))
        (self.breaks / "HALT").unlink()
        self.append("chain.break_detected",
                    {"kind": "operator", "id": operator}, {"sid": "", "job": "", "profile": "", "profile_version": "", "backend": "none"},
                    {"break_at_seq": rec["break_at_seq"], "expected_prev_hash": rec["expected_prev_hash"],
                     "found_prev_hash": rec["found_prev_hash"], "detected_by": rec["detected_by"]},
                    notes=f"{decision} by {operator}"[:512])
        return out
