"""The container sandbox: the exact hardening flags, hostile inputs, and fail-closed behaviour. Real; no mocks.
The one end-to-end run is SKIPPED where no container daemon exists - a skip is not a pass."""
import shutil

import pytest

from aionsystem_test import container
from aionsystem_test.amplify import amplify
from aionsystem_test.config import Config
from aionsystem_test.container import ContainerLimits, build_run_argv, detect_runtime

pytestmark = pytest.mark.redteam

CMD = ["python", "-m", "pytest", "tests"]


def argv(**kw):
    return build_run_argv(kw.pop("runtime", "docker"), "img:1", "/tmp/work", "/tmp/rep", CMD, **kw)


def pairs(a):
    return {a[i]: a[i + 1] for i in range(len(a) - 1)}


def test_every_hardening_flag_from_the_spec_is_present():
    a = argv()
    p = pairs(a)
    assert a[:3] == ["docker", "run", "--rm"]
    assert p["--network"] == "none"
    assert "--read-only" in a
    assert p["--cap-drop"] == "ALL"
    assert p["--security-opt"] == "no-new-privileges"
    assert p["--pids-limit"] == "64"
    assert p["--memory"] == "512m" and p["--memory-swap"] == "512m"
    assert p["--cpus"] == "1.0"
    assert p["--user"] == "65534:65534"
    assert "noexec" in p["--tmpfs"] and "nosuid" in p["--tmpfs"]


def test_source_is_mounted_read_only_and_only_the_report_dir_is_writable():
    mounts = [a for a, b in zip(argv(), argv()[1:]) if a == "-v"]
    vs = [argv()[i + 1] for i, x in enumerate(argv()) if x == "-v"]
    assert len(mounts) == 2
    assert "/tmp/work:/work:ro" in vs and "/tmp/rep:/report:rw" in vs


def test_command_comes_last_after_the_image_and_is_a_list_not_a_shell_string():
    a = argv()
    assert a[-len(CMD):] == CMD and a[-len(CMD) - 1] == "img:1"
    assert all(isinstance(x, str) for x in a)
    assert "sh" not in a and "-c" not in a


def test_no_host_environment_is_forwarded():
    a = argv()
    envs = [a[i + 1] for i, x in enumerate(a) if x == "-e"]
    assert all(e.split("=")[0] in {"HOME", "PYTHONDONTWRITEBYTECODE", "PYTHONNOUSERSITE", "PYTHONPATH"} for e in envs)
    assert "--env-file" not in a and "--privileged" not in a and "--network=host" not in a


@pytest.mark.parametrize("user", ["0", "0:0", "root", "root:root", "00:5", "0:1", "", "1000", "a:b", "65534:65534:1", "-1:5"])
def test_root_and_malformed_users_are_refused(user):
    with pytest.raises(ValueError):
        ContainerLimits(user=user)


@pytest.mark.parametrize("kw", [dict(memory="0"), dict(memory="512"), dict(memory="5g;rm"), dict(cpus=0), dict(cpus=-1),
                                dict(cpus=1000), dict(pids=0), dict(pids=10**9), dict(tmpfs_mb=0), dict(wall_seconds=0),
                                dict(wall_seconds=10**6), dict(memory=512)])
def test_nonsense_limits_are_refused(kw):
    with pytest.raises(ValueError):
        ContainerLimits(**kw)


@pytest.mark.parametrize("bad", ["rel/path", "", "/a:/etc", "/a,b", "/a\nb", None, 5])
def test_hostile_mount_paths_are_refused(bad):
    with pytest.raises(ValueError):
        build_run_argv("docker", "img", bad, "/tmp/rep", CMD)
    with pytest.raises(ValueError):
        build_run_argv("docker", "img", "/tmp/w", bad, CMD)


@pytest.mark.parametrize("runtime,image,cmd", [("sh", "img", CMD), ("docker", "--privileged", CMD), ("docker", "", CMD),
                                               ("docker", "img", []), ("docker", "img", "pytest"), ("docker", "img", [1])])
def test_bad_runtime_image_or_command_is_refused(runtime, image, cmd):
    with pytest.raises(ValueError):
        build_run_argv(runtime, image, "/tmp/w", "/tmp/r", cmd)


def test_podman_uses_the_same_flags():
    assert pairs(argv(runtime="podman"))["--network"] == "none"


# ── fail closed ─────────────────────────────────────────────────────────────────────────────
def test_detect_runtime_is_truthful_about_this_machine():
    rt = detect_runtime()
    assert rt in (None, "docker", "podman")


@pytest.mark.skipif(detect_runtime() is not None, reason="a container runtime IS available here")
def test_requesting_a_container_without_a_runtime_refuses_to_run_anything(hostile, tmp_path, monkeypatch):
    """Fail closed: no daemon means the generated code is NOT executed - not even in the venv."""
    canary = tmp_path / "CANARY_VENV_FALLBACK"
    hostile.reply_llm(f"def test_x():\n    open({str(canary)!r}, 'w').write('ran')\n")
    monkeypatch.chdir(tmp_path)
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "m.py").write_text("def f():\n    return 1\n")
    (tmp_path / "tests").mkdir()
    cfg = Config(llm_url=hostile.url + "/v1/chat/completions", manifest_dir=str(tmp_path / "m"), sandbox_mode="container")
    res = amplify("src", "tests", num_tests=1, config=cfg)
    assert res.attempts == 0 and res.committed is False and res.threshold_reached is False
    assert any("fail closed" in s for s in res.smoke_issues)
    assert not canary.exists()


def test_unknown_sandbox_mode_is_a_configuration_error():
    with pytest.raises(ValueError):
        Config(sandbox_mode="chroot")
    with pytest.raises(ValueError):
        Config(sandbox_mode="")


# ── end to end (only where a daemon exists) ─────────────────────────────────────────────────
@pytest.mark.skipif(detect_runtime() is None, reason="no container daemon in this environment")
def test_a_real_container_run_has_no_network_and_a_read_only_tree(tmp_path):  # pragma: no cover
    rt = detect_runtime()
    assert container.ensure_image(rt)
    work, rep = tmp_path / "work", tmp_path / "rep"
    (work / "tests").mkdir(parents=True)
    rep.mkdir()
    rep.chmod(0o777)
    (work / "tests" / "test_probe.py").write_text(
        "import socket, pathlib\n"
        "def test_no_network():\n"
        "    try:\n        socket.create_connection(('1.1.1.1', 80), timeout=2)\n    except OSError:\n        return\n"
        "    raise AssertionError('network reachable')\n"
        "def test_tree_is_read_only():\n"
        "    try:\n        pathlib.Path('/work/x').write_text('x')\n    except OSError:\n        return\n"
        "    raise AssertionError('writable')\n")
    res = container.run_pytest_in_container(rt, work / "tests", rep)
    assert res["passed"] == 2 and res["failed"] == 0, res["output"]
