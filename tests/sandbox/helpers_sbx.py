"""Builders for sandbox tests. Real files, real runtimes - no mocks."""
import copy
import json
from datetime import datetime, timedelta, timezone

from aionsystem_test.sandbox import Runtime
from aionsystem_test.sandbox.audit import AuditChain
from aionsystem_test.sandbox.backends import ProcessBackend

CTX = {"sid": "s", "job": "j", "profile": "p", "profile_version": "0.1.0", "backend": "process"}
ACTOR = {"kind": "consumer", "id": "t"}
START = {"profile_required_capabilities": [], "priority": "batch", "consumer_requested": "t"}

BASE = {"name": "test.probe", "version": "0.1.0", "schema": "1.0", "description": "d", "consumer": "test",
        "network": {"mode": "full"}, "resource_limits": {"max_wall_seconds": 20, "max_memory_mb": 1024}}


def prof(**over):
    d = copy.deepcopy(BASE)
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(d.get(k), dict):
            d[k].update(v)
        else:
            d[k] = v
    return d


class Clock:
    """A settable clock (dependency injection, not patching)."""

    def __init__(self, start="2026-12-13T10:00:00+00:00"):
        self.now = datetime.fromisoformat(start)

    def __call__(self):
        self.now += timedelta(milliseconds=7)
        return self.now

    def next_day(self):
        self.now = (self.now + timedelta(days=1)).replace(hour=1)


def chain(tmp_path, clock=None):
    return AuditChain(tmp_path, clock=clock or Clock()).open()


def fill(ch, n=3):
    for _ in range(n):
        ch.append("sandbox.start", ACTOR, CTX, START)


def write_profile(dirpath, d, name=None):
    dirpath.mkdir(parents=True, exist_ok=True)
    f = dirpath / ((name or d["name"]) + ".json")
    f.write_text(json.dumps(d))
    return f


def runtime(tmp_path, profiles=(), **kw):
    pd = tmp_path / "profiles"
    for d in profiles:
        write_profile(pd, d)
    return Runtime(tmp_path / "rt", backends=[ProcessBackend()], profile_dirs=(pd,), include_builtin=False,
                   consumer=kw.pop("consumer", None), **kw)
