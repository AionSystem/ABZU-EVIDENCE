"""
sandbox.py - the orchestration layer (AION_SANDBOX Part 2 layer 3, Part 5 lifecycle).

``Runtime`` owns the process lock, the audit chain, the backends, the profile registry and the concurrency
manager (no module-level state, so two runtimes in one process are independent). ``Sandbox`` is one
invocation: admitted -> applying -> running -> destroying -> destroyed, with a fail-closed rollback and an
IDEMPOTENT destroy. Every transition that matters is an event in the audit chain.

Not implemented in v0.1 (deferred, see TASKS.md): periodic orphan sweep timer, WSL/Windows backends,
audit compression, pipe_in/pipe_out channels, graceful-shutdown signal handlers.
"""
import enum
import hashlib
import os
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from .audit import AuditChain, utc_now
from .backends import Applied, ContainerBackend, ProcessBackend, RunOutcome, select_backend
from .canonical import hash_of
from .concurrency import Ceilings, ConcurrencyManager, Priority
from .errors import (ApplyError, AuditError, ChainHalted, InvalidState, ProfileNotFound, ResourcePressure, SandboxDestroyed,
                     SandboxError, ShuttingDown, SpawnError)
from .profile import Profile, bind
from .registry import LoadReport, ProfileRegistry
from .version import __version__

BUILTIN_PROFILES = Path(__file__).resolve().parent / "data" / "profiles"


class State(enum.Enum):
    ADMITTED = "ADMITTED"
    APPLYING = "APPLYING"
    FAILED = "FAILED"
    RUNNING = "RUNNING"
    EXITED = "EXITED"
    KILLED = "KILLED"
    TIMEOUT = "TIMEOUT"
    DESTROYING = "DESTROYING"
    DESTROYED = "DESTROYED"


@dataclass(frozen=True)
class RunResult:
    exit_code: int
    stdout: bytes
    stderr: bytes
    duration_ms: int
    killed_by: Optional[str]


def _pid_alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


class Runtime:
    def __init__(self, root, *, backends: Optional[list] = None, ceilings: Ceilings = Ceilings(),
                 profile_dirs: tuple = (), include_builtin: bool = True, consumer: Optional[str] = None,
                 allow_verbose_long: bool = False, clock=utc_now):
        self.root = Path(root)
        self.backends = backends if backends is not None else [ContainerBackend(), ProcessBackend()]
        self.audit = AuditChain(self.root, clock=clock)
        self.concurrency = ConcurrencyManager(ceilings)
        self._profile_dirs = tuple(([BUILTIN_PROFILES] if include_builtin else []) + [Path(d) for d in profile_dirs])
        self._consumer = consumer
        self._allow_verbose_long = allow_verbose_long
        self.registry: Optional[ProfileRegistry] = None
        self.availability: dict = {}
        self.load_report: Optional[LoadReport] = None
        self._lock_path = self.root / "runtime" / "orchestration.lock"
        self._lock_held = False
        self._active: dict = {}
        self._active_lock = threading.Lock()
        self.started = False

    # ── initialization (Part 5 I-1..I-9) ───────────────────────────────────────────────────
    def start(self) -> "Runtime":
        self._acquire_lock()                                                        # I-1
        try:
            (self.root / "runtime" / "sessions").mkdir(parents=True, exist_ok=True)  # I-2
            self.audit.open()                                                       # I-3, I-7 (halts on a broken chain)
            self.availability = {b.name: b.probe() for b in self.backends}          # I-4
            self.registry = ProfileRegistry(self.backends, consumer=self._consumer,
                                            allow_verbose_long=self._allow_verbose_long, on_event=self._profile_event)
            self.load_report = self.registry.load_dirs(*self._profile_dirs)         # I-5
            self.sweep_orphans()                                                    # I-8
            self._event("sandbox.start", {"kind": "orchestrator", "id": "runtime"}, self._ctx(None, None, None, "none"),
                        {"profile_required_capabilities": [], "priority": "none", "consumer_requested": "orchestration_init"})
            self.started = True                                                     # I-9
            return self
        except BaseException:
            self._release_lock()
            raise

    def _acquire_lock(self) -> None:
        self._lock_path.parent.mkdir(parents=True, exist_ok=True)
        for _ in range(2):
            try:
                fd = os.open(self._lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
            except FileExistsError:
                try:
                    pid = int(self._lock_path.read_text().strip() or "0")
                except (ValueError, OSError):
                    pid = 0
                if pid and pid != os.getpid() and _pid_alive(pid):
                    raise AuditError(f"another orchestration process (pid {pid}) holds the lock; two writers would interleave the chain")
                try:
                    self._lock_path.unlink()          # stale lock of a dead process: reclaim (orphan type 8)
                except FileNotFoundError:
                    pass
                continue
            with os.fdopen(fd, "w") as f:
                f.write(str(os.getpid()))
            self._lock_held = True
            return
        raise AuditError("could not acquire the orchestration lock")

    def _release_lock(self) -> None:
        if self._lock_held:
            try:
                self._lock_path.unlink()
            except FileNotFoundError:
                pass
            self._lock_held = False

    def sweep_orphans(self) -> int:
        """Remove leftover sandbox objects that no live Sandbox owns (Part 5 section 5.7). Returns the count."""
        n = 0
        with self._active_lock:
            active = {sb._applied.sid for sb in self._active.values() if sb._applied}
        for b in self.backends:
            fn = getattr(b, "sweep_orphans", None)
            if fn is not None and self.availability.get(b.name) and self.availability[b.name].available:
                swept = fn(active)
                if swept:
                    n += len(swept)
                    self._event("orphan.swept", {"kind": "system", "id": "sweep"}, self._ctx(None, None, None, b.name),
                                {"orphan_type": "container", "count": len(swept), "sample_ids": swept[:5]})
        sessions = self.root / "runtime" / "sessions"
        if sessions.is_dir():
            for d in sessions.iterdir():
                if d.is_dir() and ("aionsandbox_p_" + d.name) not in active:
                    import shutil
                    shutil.rmtree(d, ignore_errors=True)
                    n += 1
        return n

    # ── events ─────────────────────────────────────────────────────────────────────────────
    @staticmethod
    def _ctx(sid, job, profile: Optional[Profile], backend: str) -> dict:
        return {"sid": sid or "", "job": job or "", "profile": profile.name if profile else "",
                "profile_version": profile.version if profile else "", "backend": backend}

    def _event(self, etype, actor, context, payload, notes=None):
        return self.audit.append(etype, actor, context, payload, notes)

    def _profile_event(self, etype: str, payload: dict) -> None:
        self._event(etype, {"kind": "orchestrator", "id": "registry"}, self._ctx(None, None, None, "none"), payload)

    # ── API ────────────────────────────────────────────────────────────────────────────────
    def sandbox(self, profile_name: str, *, priority=None, consumer: str = "unknown", bindings: Optional[dict] = None) -> "Sandbox":
        if not self.started:
            raise InvalidState("runtime is not started")
        p = self.registry.get(profile_name)
        if p.placeholders():
            p = bind(p, bindings or {})
        elif bindings:
            raise ProfileNotFound(f"{profile_name} has no placeholders but bindings were given")
        pr = Priority.parse(priority if priority is not None else p.priority_default)
        return Sandbox(self, p, pr, consumer)

    def close(self) -> None:
        self.concurrency.close()
        with self._active_lock:
            live = list(self._active.values())
        for sb in live:
            sb.destroy(reason="operator")
        self._release_lock()
        self.started = False

    def __enter__(self):
        return self.start()

    def __exit__(self, *exc):
        self.close()
        return False


class Sandbox:
    """One invocation. Use as a context manager; destroy is idempotent and always runs on exit."""

    def __init__(self, rt: Runtime, profile: Profile, priority: Priority, consumer: str):
        self._rt = rt
        self.profile = profile
        self.priority = priority
        self.consumer = consumer
        self.state: Optional[State] = None
        self._ticket = None
        self._applied: Optional[Applied] = None
        self._t0 = 0.0
        self._lock = threading.Lock()
        self._backend = None

    # ── lifecycle ──────────────────────────────────────────────────────────────────────────
    def _ev(self, etype, payload, kind="sandbox", notes=None):
        a = self._applied
        ctx = Runtime._ctx(a.sid if a else "", a.job if a else "", self.profile, a.backend if a else "none")
        actor = {"kind": kind, "id": self.consumer if kind == "consumer" else (a.sid if a else "runtime")}
        return self._rt._event(etype, actor, ctx, payload, notes)

    def __enter__(self) -> "Sandbox":
        rt, p = self._rt, self.profile
        self._ev("sandbox.start", {"profile_required_capabilities": sorted(p.implied_capabilities()),
                                   "priority": self.priority.name.lower(), "consumer_requested": self.consumer}, kind="consumer")
        try:
            self._backend, reason = select_backend(p, rt.backends, rt.availability)                       # A-2
        except SandboxError as e:
            self._ev("enforcement.failed", {"failed_component": "backend_selection", "error_code": e.code,
                                            "error_message": str(e)[:400], "rollback_performed": False}, kind="orchestrator")
            self.state = State.FAILED
            raise
        self._ev("backend.selected", {"backend": self._backend.name, "reason": reason[:400],
                                      "available_backends": sorted(n for n, a in rt.availability.items() if a.available)},
                 kind="orchestrator")
        try:                                                                                              # A-3
            self._ticket = rt.concurrency.acquire(self.priority, p.limits.max_memory_mb, p.limits.max_cpu_percent)
        except (ResourcePressure, ShuttingDown) as e:
            self._ev("concurrency.rejected", {"active_count": rt.concurrency.active_count,
                                              "ceiling": rt.concurrency.c.max_concurrent_sandboxes,
                                              "priority": self.priority.name.lower(), "reason": str(e)[:300]}, kind="orchestrator")
            self.state = State.FAILED
            raise
        self.state = State.ADMITTED
        if self._ticket.wait_ms > 0:
            self._ev("concurrency.admitted", {"active_count": rt.concurrency.active_count,
                                              "ceiling": rt.concurrency.c.max_concurrent_sandboxes,
                                              "wait_ms": self._ticket.wait_ms}, kind="orchestrator")
        self.state = State.APPLYING                                                                       # E-1..E-7
        self._t0 = time.monotonic()
        try:
            self._applied = self._backend.apply(p, rt.root)
            if p.network_mode == "full":                                                                  # E-4: declared exception
                self._ev("policy.violation", {"attempted_action": "network.mode=full", "profile_rule": "network.mode",
                                              "denied_by": "profile_declaration"})
            self._ev("enforcement.applied", {"applied_components": self._applied.components,
                                             "applied_order": list(range(1, len(self._applied.components) + 1)),
                                             **({"not_enforced": self._applied.not_enforced} if self._applied.not_enforced else {})})
        except BaseException as e:
            rolled = self._rollback()
            code = e.code if isinstance(e, SandboxError) else type(e).__name__
            try:
                self._ev("enforcement.failed", {"failed_component": "apply", "error_code": code,
                                                "error_message": str(e)[:400], "rollback_performed": rolled}, kind="orchestrator")
            finally:
                rt.concurrency.release(self._ticket)
            self.state = State.FAILED
            raise ApplyError(f"{self.profile.name}: {e}") from e
        with rt._active_lock:
            rt._active[id(self)] = self
        self.state = State.RUNNING
        return self

    def _rollback(self) -> bool:
        a = self._applied
        if a is None:
            return True
        try:
            self._backend.destroy(a)
            a.destroyed = True
            return True
        except Exception:                                       # noqa: BLE001 - rollback must not mask the cause
            return False

    def run(self, cmd: list, stdin: Optional[bytes] = None, timeout_seconds: Optional[float] = None) -> RunResult:
        if self.state is State.DESTROYED:
            raise SandboxDestroyed("this sandbox has been destroyed")
        if self.state not in (State.RUNNING, State.EXITED, State.KILLED, State.TIMEOUT):
            raise InvalidState(f"run() needs an applied sandbox, state is {self.state}")
        if not (isinstance(cmd, list) and cmd and all(isinstance(c, str) and c and "\x00" not in c for c in cmd)):
            raise SpawnError("cmd must be a non-empty list of non-empty strings (no shell, no NUL)")     # P-1
        chash = hash_of(cmd)                                                                              # P-3
        limit = float(self.profile.limits.max_wall_seconds)
        timeout = min(limit, float(timeout_seconds)) if timeout_seconds else limit
        try:
            out: RunOutcome = self._backend.spawn(self._applied, cmd, timeout, stdin)                     # P-4
        except SandboxError as e:
            self._ev("enforcement.failed", {"failed_component": "spawn", "error_code": e.code,
                                            "error_message": str(e)[:400], "rollback_performed": False})
            raise
        self._ev("process.spawned", {"pid": out.pid, "command_hash": chash})                              # P-5
        if out.killed_by:
            self._ev("process.killed", {"pid": out.pid, "signal": "SIGKILL", "reason": out.killed_by})
            self._ev("resource.limit_reached", {"limit_name": "max_wall_seconds", "current_value": out.duration_ms // 1000,
                                                "ceiling": int(timeout), "action": "killed"})
        exited = {"pid": out.pid, "exit_code": out.exit_code, "duration_ms": out.duration_ms}
        if self.profile.log_stdout:
            exited["stdout_hash"] = hashlib.sha256(out.stdout).hexdigest()
        if self.profile.log_stderr:
            exited["stderr_hash"] = hashlib.sha256(out.stderr).hexdigest()
        self._ev("process.exited", exited)                                                                # P-8
        self.state = State.TIMEOUT if out.killed_by else (State.EXITED if out.exit_code == 0 else State.KILLED if out.exit_code < 0 else State.EXITED)
        return RunResult(out.exit_code, out.stdout, out.stderr, out.duration_ms, out.killed_by)

    def destroy(self, reason: str = "normal") -> None:
        """D-1..D-7. Idempotent: a second call is a no-op."""
        with self._lock:
            if self.state in (State.DESTROYED, State.FAILED, None) or self.state is State.DESTROYING:
                return
            self.state = State.DESTROYING
            rt = self._rt
            err = None
            try:
                self._backend.destroy(self._applied)                                                      # D-1, D-2
                self._applied.destroyed = True
            except Exception as e:                                                                         # noqa: BLE001
                err = e
            with rt._active_lock:
                rt._active.pop(id(self), None)
            rt.concurrency.release(self._ticket)                                                          # D-3
            try:
                self._ev("enforcement.destroyed", {"reason": reason, "duration_ms": int((time.monotonic() - self._t0) * 1000)})  # D-4
            finally:
                self.state = State.DESTROYED                                                              # D-5
            if err is not None:
                raise err

    def __exit__(self, exc_type, exc, tb):
        self.destroy(reason="crash" if exc_type else "normal")
        return False
