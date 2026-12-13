"""
backends.py - enforcement backends behind one interface (AION_SANDBOX Part 2 sections 2.3-2.4).

  container  Docker/Podman. Kernel-enforced: no network, read-only root, capabilities dropped, caps on
             memory/cpu/pids. This is the strong backend. End-to-end behaviour needs a daemon (unverified
             in the cloud session this was written in; the argv and the fail-closed paths are tested).
  process    A plain subprocess with resource limits and a scrubbed environment. SOFTWARE-enforced only:
             it can NOT enforce filesystem grants or a network ban, so it refuses any profile that needs them.

A backend never degrades silently into another: ``supports`` is exact, and a profile no available backend
supports raises BackendUnavailable (fail closed, Part 2 section 2.9). Every backend states, per apply,
which limits it did NOT enforce, so nothing is a silent no-op (the "Container / Unrated" risk, Part 1).
"""
import json
import os
import shutil
import signal
import subprocess
import sys
import threading
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

from .. import container as _container
from .errors import ApplyError, BackendUnavailable, DestroyError, SpawnError
from .profile import Profile

OUTPUT_CAP = 1_048_576          # bytes kept per stream; the rest is drained and discarded


@dataclass(frozen=True)
class Availability:
    available: bool
    reason: str = ""


@dataclass
class Applied:
    sid: str                       # opaque per-context id (container name / process-context id)
    job: str                       # opaque secondary handle (container id / scratch dir)
    backend: str
    profile: Profile
    components: list = field(default_factory=list)
    not_enforced: list = field(default_factory=list)
    workdir: Optional[Path] = None
    pids: list = field(default_factory=list)
    destroyed: bool = False


@dataclass(frozen=True)
class RunOutcome:
    pid: int
    exit_code: int
    stdout: bytes
    stderr: bytes
    duration_ms: int
    killed_by: Optional[str] = None      # None | "timeout"


def _drain(stream, cap: int, out: list) -> None:
    kept = 0
    buf = []
    while True:
        chunk = stream.read(65536)
        if not chunk:
            break
        if kept < cap:
            take = chunk[: cap - kept]
            buf.append(take)
            kept += len(take)
    out.append(b"".join(buf))


def _run_bounded(argv: list, *, env: dict, cwd: Optional[str], timeout: float, stdin: Optional[bytes],
                 new_session: bool) -> RunOutcome:
    t0 = time.monotonic()
    try:
        p = subprocess.Popen(argv, stdin=subprocess.PIPE if stdin is not None else subprocess.DEVNULL,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, cwd=cwd,
                             start_new_session=new_session, shell=False)
    except OSError as e:
        raise SpawnError(f"cannot start process: {e}") from e
    so, se = [], []
    threads = [threading.Thread(target=_drain, args=(p.stdout, OUTPUT_CAP, so), daemon=True),
               threading.Thread(target=_drain, args=(p.stderr, OUTPUT_CAP, se), daemon=True)]
    for t in threads:
        t.start()
    if stdin is not None:
        try:
            p.stdin.write(stdin)
            p.stdin.close()
        except (BrokenPipeError, OSError):
            pass
    killed = None
    try:
        p.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        killed = "timeout"
        try:
            os.killpg(p.pid, signal.SIGKILL) if new_session else p.kill()
        except (ProcessLookupError, PermissionError):
            p.kill()
        p.wait()
    for t in threads:
        t.join(timeout=5)
    return RunOutcome(pid=p.pid, exit_code=p.returncode, stdout=(so or [b""])[0], stderr=(se or [b""])[0],
                      duration_ms=int((time.monotonic() - t0) * 1000), killed_by=killed)


# ── process backend ────────────────────────────────────────────────────────────────────────
_WRAPPER = r"""
import json, os, resource, sys
lim = json.loads(sys.argv[1])
def cap(res, soft):
    try:
        resource.setrlimit(res, (soft, soft))
    except (ValueError, OSError):
        pass
cap(resource.RLIMIT_AS, lim["memory_bytes"])
cap(resource.RLIMIT_NOFILE, lim["open_files"])
cap(resource.RLIMIT_FSIZE, lim["file_bytes"])
cap(resource.RLIMIT_CPU, lim["cpu_seconds"])
cap(resource.RLIMIT_CORE, 0)
os.execvpe(sys.argv[2], sys.argv[2:], os.environ)
"""


class ProcessBackend:
    name = "process"
    strength = "software"
    CAN = frozenset({"filesystem_write_scoped", "process_tree_isolation"})

    def probe(self) -> Availability:
        return Availability(os.name == "posix", "" if os.name == "posix" else "needs a POSIX system for rlimits")

    def supports(self, profile: Profile) -> tuple:
        implied = profile.implied_capabilities()
        unmet = sorted(implied - self.CAN)
        if profile.network_mode in ("loopback_only", "outbound_allowlist"):
            unmet.append("network_" + profile.network_mode)
        if unmet:
            return False, f"process backend cannot enforce {sorted(set(unmet))}"
        return True, ""

    def apply(self, profile: Profile, runtime_root: Path) -> Applied:
        ok, why = self.supports(profile)
        if not ok:
            raise ApplyError(why)
        scratch = Path(runtime_root) / "runtime" / "sessions" / uuid.uuid4().hex
        try:
            scratch.mkdir(parents=True, mode=0o700)
        except OSError as e:
            raise ApplyError(f"cannot create the scratch directory: {e}") from e
        sid = "aionsandbox_p_" + scratch.name
        return Applied(sid=sid, job=str(scratch), backend=self.name, profile=profile, workdir=scratch,
                       components=["resource_limits:memory,open_files,file_size,cpu_seconds", "scrubbed_environment",
                                   "scratch_cwd", "process_group_kill"],
                       not_enforced=["max_processes", "max_cpu_percent", "max_disk_write_mb(total)"])

    def spawn(self, applied: Applied, cmd: list, timeout: float, stdin: Optional[bytes] = None) -> RunOutcome:
        p = applied.profile
        env = dict(os.environ) if p.inherit_env else {"PATH": "/usr/local/bin:/usr/bin:/bin", "LANG": "C.UTF-8"}
        env.update({"HOME": str(applied.workdir), "TMPDIR": str(applied.workdir)})
        lim = {"memory_bytes": p.limits.max_memory_mb * 1024 * 1024, "open_files": p.limits.max_open_files,
               "file_bytes": p.limits.max_disk_write_mb * 1024 * 1024, "cpu_seconds": max(1, int(p.limits.max_wall_seconds))}
        exe = shutil.which(cmd[0], path=env.get("PATH"))
        if exe is None:
            raise SpawnError(f"executable {cmd[0]!r} not found on the sandbox PATH")
        argv = [sys.executable, "-c", _WRAPPER, json.dumps(lim), exe, *cmd[1:]]
        out = _run_bounded(argv, env=env, cwd=str(applied.workdir), timeout=timeout, stdin=stdin, new_session=True)
        applied.pids.append(out.pid)
        return out

    def destroy(self, applied: Applied) -> None:
        for pid in applied.pids:
            try:
                os.killpg(pid, signal.SIGKILL)
            except (ProcessLookupError, PermissionError):
                pass
        if applied.workdir is not None:
            shutil.rmtree(applied.workdir, ignore_errors=True)
            if applied.workdir.exists():
                raise DestroyError(f"scratch directory {applied.workdir} could not be removed")


# ── container backend ──────────────────────────────────────────────────────────────────────
class ContainerBackend:
    name = "container"
    strength = "kernel"
    CAN = frozenset({"network_denied", "filesystem_grants_enforced", "filesystem_write_scoped", "process_tree_isolation"})

    def __init__(self, image: str = _container.IMAGE_TAG, runtime: Optional[str] = None):
        self.image = image
        self._runtime = runtime
        self._probed: Optional[Availability] = None

    def probe(self) -> Availability:
        rt = self._runtime or _container.detect_runtime()
        self._runtime = rt
        self._probed = Availability(rt is not None, "" if rt else "no docker/podman with a running daemon")
        return self._probed

    def supports(self, profile: Profile) -> tuple:
        unmet = sorted(profile.implied_capabilities() - self.CAN)
        if unmet:
            return False, f"container backend cannot enforce {unmet}"
        return True, ""

    def limits_for(self, p: Profile) -> "_container.ContainerLimits":
        return _container.ContainerLimits(memory=f"{p.limits.max_memory_mb}m", cpus=max(0.01, p.limits.max_cpu_percent / 100.0),
                                          pids=min(4096, p.limits.max_processes), wall_seconds=min(3600, p.limits.max_wall_seconds))

    def run_argv(self, applied: Applied, cmd: list) -> list:
        p = applied.profile
        lim = self.limits_for(p)
        argv = [self._runtime, "run", "--rm", "--name", applied.sid, "--label", "aionsandbox=1",
                *_container.hardening_flags(lim, "bridge" if p.network_mode == "full" else "none"),
                "--ulimit", f"nofile={p.limits.max_open_files}",
                "-e", "HOME=/tmp", "-e", "PYTHONDONTWRITEBYTECODE=1"]          # nosec B108 - inside the container
        for g, mode in [(g, "ro") for g in p.read_only] + [(g, "rw") for g in p.read_write]:
            for part in (g.host, g.sandbox):
                if not part.startswith("/") or any(c in part for c in ",:\n") or ".." in part.split("/"):
                    raise ApplyError(f"unsafe mount path {part!r}")
            argv += ["-v", f"{g.host}:{g.sandbox}:{mode}"]
        mounted = {g.sandbox for g in p.read_only + p.read_write}
        if "/work" in mounted:
            argv += ["-e", "PYTHONPATH=/work:/work/src"]
        return argv + ["-w", "/work" if "/work" in mounted else "/tmp", self.image, *cmd]   # nosec B108

    def apply(self, profile: Profile, runtime_root: Path) -> Applied:
        ok, why = self.supports(profile)
        if not ok:
            raise ApplyError(why)
        if self._runtime is None:
            self.probe()
        if self._runtime is None:
            raise ApplyError("no container runtime (fail closed)")
        if not _container.ensure_image(self._runtime):
            raise ApplyError(f"image {self.image} is missing and could not be built (fail closed)")
        sid = "aionsandbox_c_" + uuid.uuid4().hex
        return Applied(sid=sid, job=sid, backend=self.name, profile=profile,
                       components=["network", "read_only_root", "cap_drop_all", "no_new_privileges", "memory", "cpus",
                                   "pids", "nofile", "mounts", "non_root_user"],
                       not_enforced=["max_disk_write_mb(rw mounts)"])

    def spawn(self, applied: Applied, cmd: list, timeout: float, stdin: Optional[bytes] = None) -> RunOutcome:
        argv = self.run_argv(applied, cmd)
        out = _run_bounded(argv, env={"PATH": os.environ.get("PATH", "/usr/bin:/bin")}, cwd=None, timeout=timeout,
                           stdin=stdin, new_session=True)
        if out.killed_by:
            subprocess.run([self._runtime, "kill", applied.sid], capture_output=True, timeout=15)
        return out

    def destroy(self, applied: Applied) -> None:
        if self._runtime is None:
            return
        r = subprocess.run([self._runtime, "rm", "-f", applied.sid], capture_output=True, timeout=30)
        if r.returncode != 0 and b"No such container" not in r.stderr and b"no such container" not in r.stderr.lower():
            raise DestroyError(f"could not remove container {applied.sid}: {r.stderr[:200]!r}")

    def sweep_orphans(self, active: set) -> list:
        """Remove leftover sandbox containers (label aionsandbox=1) that are not in *active* (Part 5 section 5.7)."""
        if self._runtime is None:
            return []
        r = subprocess.run([self._runtime, "ps", "-a", "--filter", "label=aionsandbox=1", "--format", "{{.Names}}"],
                           capture_output=True, text=True, timeout=30)
        names = [n for n in r.stdout.split() if n.startswith("aionsandbox_c_") and n not in active]
        for n in names:
            subprocess.run([self._runtime, "rm", "-f", n], capture_output=True, timeout=30)
        return names


def select_backend(profile: Profile, backends: list, availability: dict):
    """Deterministic selection (Part 2 section 2.4): strongest available backend that supports the profile.
    Raises BackendUnavailable, never substitutes a weaker one for a profile that needs the stronger."""
    order = sorted(backends, key=lambda b: 0 if b.strength == "kernel" else 1)
    pref = profile.backend_preference
    reasons = []
    for b in order:
        if pref not in ("auto", b.name):
            reasons.append(f"{b.name}: excluded by backend_preference={pref}")
            continue
        ok, why = b.supports(profile)
        if not ok:
            reasons.append(f"{b.name}: {why}")
            continue
        av = availability.get(b.name)
        if av is None or not av.available:
            reasons.append(f"{b.name}: unavailable ({av.reason if av else 'not probed'})")
            continue
        return b, "; ".join(reasons) or "first backend that supports the profile"
    raise BackendUnavailable(f"no backend satisfies {profile.name}: " + " | ".join(reasons))
