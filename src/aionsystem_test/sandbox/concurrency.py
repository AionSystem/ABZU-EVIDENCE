"""Concurrency manager (AION_SANDBOX Part 2 section 2.5): ceilings, priority tiers, queue-or-fail.

Per-context isolation is the backends' job; this module only decides WHO may start. It is thread-safe,
has no module-level state, and never infers a priority: the caller declares it."""
import enum
import itertools
import threading
import time
from dataclasses import dataclass
from typing import Optional

from .errors import ResourcePressure, ShuttingDown


class Priority(enum.IntEnum):
    INTERACTIVE = 0     # waits at most interactive_wait_ms
    BATCH = 1           # waits at most batch_wait_ms
    DEFERRED = 2        # queues indefinitely (the caller polls / is cancelled by shutdown)

    @classmethod
    def parse(cls, s) -> "Priority":
        return cls[str(s).upper()] if not isinstance(s, cls) else s


@dataclass(frozen=True)
class Ceilings:
    max_concurrent_sandboxes: int = 8
    max_total_memory_mb: int = 8192
    max_total_cpu_percent: int = 400
    interactive_wait_ms: int = 500
    batch_wait_ms: int = 30000

    def __post_init__(self):
        for k, v in vars(self).items():
            if not isinstance(v, int) or isinstance(v, bool) or v < 1:
                raise ValueError(f"{k} must be a positive integer, got {v!r}")


@dataclass(frozen=True)
class Ticket:
    id: int
    priority: Priority
    memory_mb: int
    cpu_percent: int
    wait_ms: int


class ConcurrencyManager:
    def __init__(self, ceilings: Ceilings = Ceilings(), monotonic=time.monotonic):
        self.c = ceilings
        self._mono = monotonic
        self._cv = threading.Condition()
        self._active: dict = {}
        self._waiting: list = []          # (priority, arrival, memory, cpu)
        self._arrivals = itertools.count(1)
        self._ids = itertools.count(1)
        self._closed = False

    # ── state ──────────────────────────────────────────────────────────────────────────────
    @property
    def active_count(self) -> int:
        with self._cv:
            return len(self._active)

    def _fits(self, memory_mb: int, cpu: int) -> bool:
        return (len(self._active) < self.c.max_concurrent_sandboxes
                and sum(t.memory_mb for t in self._active.values()) + memory_mb <= self.c.max_total_memory_mb
                and sum(t.cpu_percent for t in self._active.values()) + cpu <= self.c.max_total_cpu_percent)

    def _head(self):
        """The waiter allowed to go next: the best-ordered waiter that FITS right now."""
        for w in sorted(self._waiting):
            if self._fits(w[2], w[3]):
                return w
        return None

    # ── acquire / release ──────────────────────────────────────────────────────────────────
    def acquire(self, priority: Priority, memory_mb: int, cpu_percent: int, wait_ms: Optional[int] = None) -> Ticket:
        priority = Priority.parse(priority)
        if memory_mb > self.c.max_total_memory_mb or cpu_percent > self.c.max_total_cpu_percent:
            raise ResourcePressure(f"request ({memory_mb} MB, {cpu_percent}% cpu) can never fit the global ceilings")
        if wait_ms is None:
            wait_ms = {Priority.INTERACTIVE: self.c.interactive_wait_ms, Priority.BATCH: self.c.batch_wait_ms,
                       Priority.DEFERRED: None}[priority]
        start = self._mono()
        entry = (int(priority), next(self._arrivals), memory_mb, cpu_percent)
        with self._cv:
            if self._closed:
                raise ShuttingDown("the sandbox runtime is shutting down")
            self._waiting.append(entry)
            try:
                while True:
                    if self._closed:
                        raise ShuttingDown("the sandbox runtime is shutting down")
                    if self._head() == entry:
                        t = Ticket(next(self._ids), priority, memory_mb, cpu_percent, int((self._mono() - start) * 1000))
                        self._active[t.id] = t
                        return t
                    remaining = None if wait_ms is None else wait_ms / 1000.0 - (self._mono() - start)
                    if remaining is not None and remaining <= 0:
                        raise ResourcePressure(
                            f"{priority.name} request waited {wait_ms} ms; active={len(self._active)}/"
                            f"{self.c.max_concurrent_sandboxes}")
                    self._cv.wait(timeout=remaining)
            finally:
                self._waiting.remove(entry)
                self._cv.notify_all()

    def release(self, ticket: Ticket) -> bool:
        """Idempotent: releasing a released ticket is a no-op and returns False."""
        with self._cv:
            had = self._active.pop(ticket.id, None) is not None
            self._cv.notify_all()
            return had

    def close(self) -> None:
        with self._cv:
            self._closed = True
            self._cv.notify_all()
