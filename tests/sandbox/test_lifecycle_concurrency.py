"""The lifecycle (real subprocesses through the process backend), the concurrency manager (real threads),
fail-closed behaviour, and the version handshake. No mocks."""
import json
import os
import sys
import threading
import time

import pytest

from aionsystem_test.sandbox import Ceilings, ConcurrencyManager, Priority, Runtime, State
from aionsystem_test.sandbox import errors as E
from aionsystem_test.sandbox.backends import ContainerBackend, ProcessBackend, select_backend, Availability
from aionsystem_test.sandbox.profile import validate
from aionsystem_test.sandbox.version import require_api
from helpers_sbx import prof, runtime

PY = [sys.executable] if False else ["python"]


def events(rt, day=None):
    day = day or rt.audit.clock().strftime("%Y-%m-%d")
    return rt.audit._read_events(day)[0]


def types(rt):
    return [e["type"] for e in events(rt)]


# ── a normal invocation ────────────────────────────────────────────────────────────────────
def test_one_invocation_emits_the_documented_event_sequence_and_the_chain_verifies(tmp_path):
    with runtime(tmp_path, [prof()]) as rt:
        base = len(events(rt))
        with rt.sandbox("test.probe", consumer="t.one") as sb:
            r = sb.run(["python", "-c", "print('hello')"])
        assert r.exit_code == 0 and r.stdout == b"hello\n" and r.killed_by is None
        new = [e["type"] for e in events(rt)][base:]
        assert new == ["sandbox.start", "backend.selected", "policy.violation", "enforcement.applied",
                       "process.spawned", "process.exited", "enforcement.destroyed"]
        assert rt.audit.verify_open(rt.audit.clock().strftime("%Y-%m-%d")).valid
        assert sb.state is State.DESTROYED


def test_the_command_is_hashed_not_stored_and_env_values_never_appear(tmp_path):
    with runtime(tmp_path, [prof()]) as rt:
        with rt.sandbox("test.probe", consumer="t") as sb:
            sb.run(["python", "-c", "print('SECRET-TOKEN-123')"])
        blob = (rt.audit.day_file(rt.audit.clock().strftime("%Y-%m-%d"))).read_text()
        assert "SECRET-TOKEN-123" not in blob and "command_hash" in blob


def test_stdout_hash_is_logged_only_when_the_profile_asks(tmp_path):
    p = prof(name="test.hashed", audit={"log_stdout": True})
    with runtime(tmp_path, [p]) as rt:
        with rt.sandbox("test.hashed", consumer="t") as sb:
            sb.run(["python", "-c", "print(1)"])
        exited = [e for e in events(rt) if e["type"] == "process.exited"][0]
        assert len(exited["payload"]["stdout_hash"]) == 64 and "stderr_hash" not in exited["payload"]


def test_a_timeout_kills_the_process_tree_and_is_audited(tmp_path):
    code = "import subprocess,time;subprocess.Popen(['sleep','60']);time.sleep(60)"
    with runtime(tmp_path, [prof()]) as rt:
        t0 = time.time()
        with rt.sandbox("test.probe", consumer="t") as sb:
            r = sb.run(["python", "-c", code], timeout_seconds=1)
        assert r.killed_by == "timeout" and r.exit_code < 0 and time.time() - t0 < 10
        ts = types(rt)
        assert "process.killed" in ts and "resource.limit_reached" in ts


def test_the_profile_wall_clock_caps_a_longer_caller_timeout(tmp_path):
    p = prof(name="test.short", resource_limits={"max_wall_seconds": 1})
    with runtime(tmp_path, [p]) as rt:
        with rt.sandbox("test.short", consumer="t") as sb:
            r = sb.run(["python", "-c", "import time;time.sleep(30)"], timeout_seconds=500)
        assert r.killed_by == "timeout"


def test_output_is_bounded(tmp_path):
    with runtime(tmp_path, [prof()]) as rt:
        with rt.sandbox("test.probe", consumer="t") as sb:
            r = sb.run(["python", "-c", "import sys;sys.stdout.write('A'*5_000_000)"])
        assert r.exit_code == 0 and len(r.stdout) == 1_048_576


def test_the_environment_is_scrubbed_unless_the_profile_inherits(tmp_path, monkeypatch):
    monkeypatch.setenv("AION_SECRET_CANARY", "leak-me")
    probe = ["python", "-c", "import os;print(os.environ.get('AION_SECRET_CANARY'), os.environ['HOME'])"]
    with runtime(tmp_path, [prof(), prof(name="test.inherit", process_rules={"inherit_env": True})]) as rt:
        with rt.sandbox("test.probe", consumer="t") as sb:
            out = sb.run(probe).stdout.decode()
        assert out.startswith("None ") and "runtime/sessions" in out
        with rt.sandbox("test.inherit", consumer="t") as sb:
            assert sb.run(probe).stdout.decode().startswith("leak-me")


def test_a_memory_limit_is_really_enforced(tmp_path):
    p = prof(name="test.mem", resource_limits={"max_memory_mb": 128})
    with runtime(tmp_path, [p]) as rt:
        with rt.sandbox("test.mem", consumer="t") as sb:
            r = sb.run(["python", "-c", "x = bytearray(600*1024*1024); print('allocated')"])
        assert r.exit_code != 0 and b"allocated" not in r.stdout


def test_a_shell_metacharacter_is_an_ordinary_argument_not_a_command(tmp_path):
    canary = tmp_path / "PWNED"
    with runtime(tmp_path, [prof()]) as rt:
        with rt.sandbox("test.probe", consumer="t") as sb:
            r = sb.run(["python", "-c", "import sys;print(sys.argv[1])", f"; touch {canary} #"])
        assert not canary.exists() and b"touch" in r.stdout


@pytest.mark.parametrize("cmd", [[], [""], "python -c 1", ["python", 1], ["python\x00", "-c"], None, [["python"]]])
def test_malformed_commands_are_refused_before_spawning(tmp_path, cmd):
    with runtime(tmp_path, [prof()]) as rt:
        with rt.sandbox("test.probe", consumer="t") as sb:
            before = len(events(rt))
            with pytest.raises(E.SpawnError):
                sb.run(cmd)
            assert "process.spawned" not in [e["type"] for e in events(rt)][before:]


def test_unknown_executable_is_a_typed_failure(tmp_path):
    with runtime(tmp_path, [prof()]) as rt:
        with rt.sandbox("test.probe", consumer="t") as sb:
            with pytest.raises(E.SpawnError):
                sb.run(["definitely-not-a-program-xyz"])
        assert "enforcement.failed" in types(rt)


# ── destroy ────────────────────────────────────────────────────────────────────────────────
def test_destroy_is_idempotent_and_a_destroyed_sandbox_is_unusable(tmp_path):
    with runtime(tmp_path, [prof()]) as rt:
        sb = rt.sandbox("test.probe", consumer="t")
        sb.__enter__()
        scratch = sb._applied.workdir
        assert scratch.exists()
        sb.destroy()
        sb.destroy()
        sb.__exit__(None, None, None)
        assert not scratch.exists() and sb.state is State.DESTROYED
        assert types(rt).count("enforcement.destroyed") == 1
        with pytest.raises(E.SandboxDestroyed):
            sb.run(["python", "-c", "1"])
        assert rt.concurrency.active_count == 0


def test_an_exception_in_the_with_block_still_destroys_and_says_crash(tmp_path):
    with runtime(tmp_path, [prof()]) as rt:
        with pytest.raises(RuntimeError):
            with rt.sandbox("test.probe", consumer="t"):
                raise RuntimeError("consumer bug")
        d = [e for e in events(rt) if e["type"] == "enforcement.destroyed"][0]
        assert d["payload"]["reason"] == "crash" and rt.concurrency.active_count == 0


def test_closing_the_runtime_destroys_live_sandboxes(tmp_path):
    rt = runtime(tmp_path, [prof()]).start()
    sb = rt.sandbox("test.probe", consumer="t")
    sb.__enter__()
    scratch = sb._applied.workdir
    rt.close()
    assert sb.state is State.DESTROYED and not scratch.exists()


# ── fail closed ────────────────────────────────────────────────────────────────────────────
def test_a_profile_that_needs_a_boundary_the_backends_lack_is_never_run_weaker(tmp_path):
    needs_net_ban = prof(name="test.strict", network={"mode": "none"})        # implies network_denied
    with runtime(tmp_path, []) as rt:
        # bypass the load-time check to exercise the admission-time check (Part 5 A-2)
        p = validate(needs_net_ban)
        rt.registry._profiles[p.name] = p
        with pytest.raises(E.BackendUnavailable):
            rt.sandbox("test.strict", consumer="t").__enter__()
        assert "enforcement.failed" in types(rt) and rt.concurrency.active_count == 0


def test_a_profile_no_backend_supports_is_rejected_at_load_not_run(tmp_path):
    with runtime(tmp_path, [prof(name="test.strict", network={"mode": "none"})]) as rt:
        assert rt.load_report.rejected == {"test.strict": "CapabilityUnavailable"}
        with pytest.raises(E.ProfileNotFound):
            rt.sandbox("test.strict", consumer="t")


def test_container_profile_with_no_daemon_fails_closed_and_runs_nothing(tmp_path):
    canary = tmp_path / "CANARY"
    from aionsystem_test.sandbox.errors import SandboxError
    rt = Runtime(tmp_path / "rt", backends=[ContainerBackend(), ProcessBackend()]).start()
    try:
        if rt.availability["container"].available:
            pytest.skip("a container runtime exists here")
        with pytest.raises(E.BackendUnavailable):
            with rt.sandbox("amplify.generated_tests", consumer="t", bindings={"work": str(tmp_path), "report": str(tmp_path)}):
                canary.write_text("ran")
        assert not canary.exists()
    finally:
        rt.close()


def test_an_audit_write_failure_after_apply_rolls_back(tmp_path):
    """If the chain cannot record 'enforcement.applied', the sandbox must not be left running."""
    with runtime(tmp_path, [prof()]) as rt:
        day = rt.audit.clock().strftime("%Y-%m-%d")
        sealed = rt.audit.seals / f"{day}.seal.json"
        sealed.write_text("{}")                              # a sealed day refuses appends -> ChainWriteError
        with pytest.raises(E.SandboxError):
            rt.sandbox("test.probe", consumer="t").__enter__()
        assert rt.concurrency.active_count == 0
        assert list((rt.root / "runtime" / "sessions").glob("*")) == []


def test_a_halted_chain_prevents_the_runtime_from_starting(tmp_path):
    rt = runtime(tmp_path, [prof()]).start()
    rt.close()
    ch = rt.audit
    day = ch.clock().strftime("%Y-%m-%d")
    path = ch.day_file(day)
    ls = path.read_text().splitlines()
    e = json.loads(ls[1])
    e["payload"]["profile_name"] = "tampered"
    ls[1] = json.dumps(e, sort_keys=True, separators=(",", ":"))
    path.write_text("\n".join(ls) + "\n")
    with pytest.raises(E.ChainHalted):
        runtime(tmp_path, [prof()]).start()


# ── orchestration lock and orphan sweep ────────────────────────────────────────────────────
def test_a_second_live_runtime_is_refused_and_a_stale_lock_is_reclaimed(tmp_path):
    rt = runtime(tmp_path, [prof()]).start()
    lock = rt._lock_path
    try:
        lock.write_text(str(os.getppid()))                   # a different, live process owns it
        with pytest.raises(E.AuditError):
            runtime(tmp_path, [prof()]).start()
    finally:
        rt._lock_held = False
        lock.unlink(missing_ok=True)
    lock.write_text("999999999")                             # a dead process
    rt2 = runtime(tmp_path, [prof()]).start()
    assert lock.read_text() == str(os.getpid())
    rt2.close()
    assert not lock.exists()


def test_the_startup_sweep_removes_leftover_scratch_directories(tmp_path):
    leftover = tmp_path / "rt" / "runtime" / "sessions" / "deadbeef"
    leftover.mkdir(parents=True)
    (leftover / "f").write_text("x")
    with runtime(tmp_path, [prof()]) as rt:
        assert not leftover.exists()


# ── concurrency ────────────────────────────────────────────────────────────────────────────
def mgr(**kw):
    return ConcurrencyManager(Ceilings(**kw))


def test_the_active_ceiling_queues_then_admits_on_release():
    m = mgr(max_concurrent_sandboxes=1, batch_wait_ms=2000)
    t1 = m.acquire(Priority.BATCH, 64, 10)
    got = []
    th = threading.Thread(target=lambda: got.append(m.acquire(Priority.BATCH, 64, 10)))
    th.start()
    time.sleep(0.2)
    assert not got
    m.release(t1)
    th.join(3)
    assert got and got[0].wait_ms >= 100


def test_interactive_requests_fail_fast_and_deferred_ones_wait_until_shutdown():
    m = mgr(max_concurrent_sandboxes=1, interactive_wait_ms=100)
    m.acquire(Priority.BATCH, 64, 10)
    t0 = time.time()
    with pytest.raises(E.ResourcePressure):
        m.acquire(Priority.INTERACTIVE, 64, 10)
    assert time.time() - t0 < 1.5
    out = []
    th = threading.Thread(target=lambda: out.append(_catch(lambda: m.acquire(Priority.DEFERRED, 64, 10))))
    th.start()
    time.sleep(0.3)
    assert th.is_alive()                                     # deferred waits indefinitely...
    m.close()
    th.join(3)
    assert isinstance(out[0], E.ShuttingDown)                # ...until the runtime shuts down


def _catch(fn):
    try:
        return fn()
    except Exception as e:                                   # noqa: BLE001
        return e


def test_higher_priority_waiters_go_first():
    m = mgr(max_concurrent_sandboxes=1, batch_wait_ms=5000)
    t = m.acquire(Priority.BATCH, 64, 10)
    order = []

    def go(name, prio):
        tk = m.acquire(prio, 64, 10)
        order.append(name)
        time.sleep(0.05)
        m.release(tk)
    a = threading.Thread(target=go, args=("deferred", Priority.DEFERRED))
    a.start()
    time.sleep(0.1)
    b = threading.Thread(target=go, args=("interactive", Priority.INTERACTIVE))
    b.start()
    time.sleep(0.1)
    m.release(t)
    a.join(5)
    b.join(5)
    assert order == ["interactive", "deferred"]


def test_global_memory_and_cpu_ceilings_and_impossible_requests():
    m = mgr(max_total_memory_mb=1000, max_total_cpu_percent=200, batch_wait_ms=100)
    m.acquire(Priority.BATCH, 600, 100)
    with pytest.raises(E.ResourcePressure):
        m.acquire(Priority.BATCH, 600, 100)                  # memory would exceed
    with pytest.raises(E.ResourcePressure):
        m.acquire(Priority.BATCH, 5000, 10)                  # can never fit
    with pytest.raises(E.ResourcePressure):
        m.acquire(Priority.BATCH, 10, 500)


def test_release_is_idempotent_and_counts_are_exact():
    m = mgr()
    ts = [m.acquire(Priority.BATCH, 64, 10) for _ in range(5)]
    assert m.active_count == 5
    assert m.release(ts[0]) is True and m.release(ts[0]) is False
    assert m.active_count == 4


@pytest.mark.parametrize("bad", [0, -1, True, 1.5, "8"])
def test_ceilings_must_be_positive_integers(bad):
    with pytest.raises(ValueError):
        Ceilings(max_concurrent_sandboxes=bad)


def test_many_threads_never_exceed_the_ceiling():
    m = mgr(max_concurrent_sandboxes=3, batch_wait_ms=20000)
    peak, cur, lock = [0], [0], threading.Lock()

    def work():
        tk = m.acquire(Priority.BATCH, 64, 10)
        with lock:
            cur[0] += 1
            peak[0] = max(peak[0], cur[0])
        time.sleep(0.02)
        with lock:
            cur[0] -= 1
        m.release(tk)
    ts = [threading.Thread(target=work) for _ in range(30)]
    [t.start() for t in ts]
    [t.join(30) for t in ts]
    assert peak[0] <= 3 and m.active_count == 0


def test_runtime_serializes_real_invocations_under_a_ceiling(tmp_path):
    from aionsystem_test.sandbox import Ceilings as C
    with runtime(tmp_path, [prof()], ceilings=C(max_concurrent_sandboxes=2, batch_wait_ms=30000)) as rt:
        results = []

        def one():
            with rt.sandbox("test.probe", consumer="t") as sb:
                results.append(sb.run(["python", "-c", "import time;time.sleep(0.2);print(1)"]).exit_code)
        ts = [threading.Thread(target=one) for _ in range(6)]
        [t.start() for t in ts]
        [t.join(60) for t in ts]
        assert results == [0] * 6
        assert rt.audit.verify_open(rt.audit.clock().strftime("%Y-%m-%d")).valid


# ── backend selection and version handshake ────────────────────────────────────────────────
def test_selection_prefers_the_kernel_backend_when_it_is_available_and_supports():
    p = validate(prof(name="test.net", network={"mode": "none"}))
    av = {"container": Availability(True), "process": Availability(True)}
    b, _ = select_backend(p, [ProcessBackend(), ContainerBackend(runtime="docker")], av)
    assert b.name == "container"


def test_selection_never_picks_an_unavailable_or_excluded_backend():
    p = validate(prof(name="test.pref", backend_preference="container"))
    av = {"container": Availability(False, "no daemon"), "process": Availability(True)}
    with pytest.raises(E.BackendUnavailable) as ei:
        select_backend(p, [ContainerBackend(runtime="docker"), ProcessBackend()], av)
    assert "no daemon" in str(ei.value) and "excluded" in str(ei.value)


@pytest.mark.parametrize("required,provided,ok", [("1.0", "1.0", True), ("1.0", "1.3", True), ("1.2", "1.1", False),
                                                  ("1.0", "2.0", False), ("2.0", "1.9", False)])
def test_api_handshake(required, provided, ok):
    if ok:
        require_api(required, provided)
    else:
        with pytest.raises(E.IncompatibleSandboxVersion):
            require_api(required, provided)


@pytest.mark.parametrize("bad", ["", "x", "1", "a.b", None])
def test_malformed_versions_are_refused(bad):
    with pytest.raises(E.IncompatibleSandboxVersion):
        require_api(bad if bad is not None else "None")
