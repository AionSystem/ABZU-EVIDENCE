"""Red team the sandbox subpackage: hostile profiles, hostile event content, filesystem tricks against the
audit chain, hostile bindings and commands. Real files and processes; no mocks."""
import copy
import json
import os
import random
import subprocess
import sys

import pytest

from aionsystem_test.sandbox import errors as E
from aionsystem_test.sandbox.audit import AuditChain
from aionsystem_test.sandbox.profile import bind, load_text, validate
from aionsystem_test.sandbox.errors import SandboxError

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sandbox"))
from helpers_sbx import ACTOR, BASE, CTX, START, Clock, chain, fill, prof, runtime  # noqa: E402

pytestmark = pytest.mark.redteam


# ── profile fuzzing: totality (UVM T1) ─────────────────────────────────────────────────────
JUNK = [None, True, False, 0, -1, 10**30, 1.5, float("nan"), "", " ", "a" * 10000, "\x00", "../x", "${y}", [], [1], ["a"],
        {}, {"a": 1}, [[]], "none", "full", "9999999999999999999", -0.0, "\u202e", b"x" if False else "bytes"]


def mutate(rng, d):
    d = copy.deepcopy(d)
    for _ in range(rng.randrange(1, 4)):
        path = []
        cur = d
        while isinstance(cur, dict) and cur and rng.random() < 0.7:
            k = rng.choice(list(cur))
            path.append(k)
            if isinstance(cur[k], dict):
                cur = cur[k]
            else:
                break
        tgt = d
        for k in path[:-1]:
            tgt = tgt[k]
        if path:
            if rng.random() < 0.15:
                tgt.pop(path[-1], None)
            else:
                tgt[path[-1]] = rng.choice(JUNK)
        else:
            d[rng.choice(["x", "network", "resource_limits", "filesystem_grants", "audit", "process_rules"])] = rng.choice(JUNK)
    return d


def test_validate_only_ever_raises_typed_errors_on_mutated_profiles():
    rng = random.Random(31)
    rich = prof(filesystem_grants={"read_only": ["/a:/x"], "read_write": ["/b:/y"], "deny": ["/c"]},
                audit={"level": "standard", "log_command": True}, required_capabilities=["network_denied"],
                network={"mode": "none"}, process_rules={"deny_exec": ["x"], "inherit_env": False})
    ok = bad = 0
    for _ in range(3000):
        m = mutate(rng, rich)
        try:
            validate(m)
            ok += 1
        except E.ProfileError:
            bad += 1
        except RecursionError:
            pytest.fail("recursion on a mutated profile")
    assert bad > 1000                                       # the mutations really are hitting the rules


@pytest.mark.parametrize("text", ["a: " + "[" * 5000, "a: " + "{" * 5000, "- " * 10000, "x: !!python/object/apply:os.system ['id']\n",
                                  "x: !!python/name:os.system\n", "name: " + "a" * 400_000])
def test_hostile_yaml_text_is_never_executed_and_never_crashes(text):
    with pytest.raises(E.ProfileFormatError):
        load_text(text)


# ── audit chain vs the filesystem ──────────────────────────────────────────────────────────
def test_a_symlinked_day_file_cannot_redirect_appends_to_another_file(tmp_path):
    victim = tmp_path / "victim.txt"
    victim.write_text("precious\n")
    ch = chain(tmp_path)
    day = ch.clock().strftime("%Y-%m-%d")
    os.symlink(victim, ch.day_file(day))
    with pytest.raises((E.ChainWriteError, E.AuditError)):
        fill(ch, 1)
    assert victim.read_text() == "precious\n"


def test_a_symlink_planted_at_the_seal_path_cannot_overwrite_a_victim(tmp_path):
    clock = Clock()
    ch = chain(tmp_path, clock)
    fill(ch, 2)
    day = clock().strftime("%Y-%m-%d")
    victim = tmp_path / "victim.txt"
    victim.write_text("precious\n")
    os.symlink(victim, ch.seals / f"{day}.seal.json.tmp")           # the old, predictable temp name
    os.symlink(victim, ch.secondary / f"{day}.seal.json.tmp")
    ch.rotate(day)
    assert victim.read_text() == "precious\n" and ch.verify(day).valid


def test_a_dangling_genesis_symlink_is_not_followed(tmp_path):
    victim = tmp_path / "victim.txt"
    g = tmp_path / "audit" / "genesis"
    g.mkdir(parents=True)
    os.symlink(victim, g / "GENESIS.json")
    try:
        AuditChain(tmp_path).open()
    except Exception:
        pass
    assert not victim.exists()


def test_events_with_hostile_text_round_trip_and_verify(tmp_path):
    ch = chain(tmp_path)
    nasty = "\x00\x1b[2J\u202e\u2028'\";\n\r\\ \U0001f600 </script>"
    ch.append("sandbox.start", ACTOR, CTX, {**START, "consumer_requested": nasty}, notes=nasty[:100])
    day = ch.clock().strftime("%Y-%m-%d")
    ev, _ = ch._read_events(day)
    assert ev[0]["payload"]["consumer_requested"] == nasty and ch.verify_open(day).valid
    raw = ch.day_file(day).read_bytes()
    assert raw.count(b"\n") == 1                              # a newline in a string cannot fake a second event


def test_an_attacker_cannot_forge_a_line_by_putting_json_inside_a_field(tmp_path):
    ch = chain(tmp_path)
    forged = json.dumps({"seq": 2, "type": "x", "hash": "0" * 64})
    ch.append("sandbox.start", ACTOR, CTX, {**START, "consumer_requested": forged + "\n" + forged})
    day = ch.clock().strftime("%Y-%m-%d")
    assert len(ch.day_file(day).read_text().splitlines()) == 1 and ch.verify_open(day).valid


def test_cli_errors_are_escaped(tmp_path):
    r = subprocess.run([sys.executable, "-m", "aionsystem_test.sandbox", "--root", str(tmp_path), "profile", "validate",
                        "bad\x1b[31mname.yml"], capture_output=True, text=True, timeout=60)
    assert r.returncode in (1, 2) and "\x1b" not in r.stdout + r.stderr and "Traceback" not in r.stderr


def test_cli_audit_verify_exit_codes(tmp_path):
    ch = chain(tmp_path)
    fill(ch, 2)
    day = ch.clock().strftime("%Y-%m-%d")
    run = lambda *a: subprocess.run([sys.executable, "-m", "aionsystem_test.sandbox", "--root", str(tmp_path), *a],
                                    capture_output=True, text=True, timeout=60)
    assert run("audit", "verify-open", day).returncode == 0
    assert run("audit", "rotate", day).returncode == 0
    assert run("audit", "verify", day).returncode == 0
    f = ch.day_file(day)
    f.write_text(f.read_text().replace('"priority":"batch"', '"priority":"evil"', 1))
    r = run("audit", "verify", day)
    assert r.returncode == 1 and "INVALID" in r.stdout
    assert run("audit", "verify", "not-a-date").returncode in (1, 2)


# ── bindings and commands ──────────────────────────────────────────────────────────────────
@pytest.mark.parametrize("bad", ["/a/../etc", "/a:/etc", "/a,b", "rel", "/a\nb", "/a\x00b", "", "//..//x"])
def test_hostile_bindings_cannot_smuggle_extra_mounts_or_escape(bad):
    p = validate(prof(network={"mode": "none"}, filesystem_grants={"read_only": ["${work}:/work"]}))
    with pytest.raises(SandboxError):
        bind(p, {"work": bad})


def test_container_mount_strings_are_validated_again_at_argv_time(tmp_path):
    from aionsystem_test.sandbox.backends import Applied, ContainerBackend
    from aionsystem_test.sandbox.profile import Grant
    from dataclasses import replace
    p = validate(prof(network={"mode": "none"}, filesystem_grants={"read_only": ["/ok:/work"]}))
    b = ContainerBackend(runtime="docker")
    evil = replace(p, read_only=(Grant("/a:/etc:rw", "/work"),))
    with pytest.raises(E.ApplyError):
        b.run_argv(Applied("aionsandbox_c_x", "x", "container", evil), ["true"])
    ok = b.run_argv(Applied("aionsandbox_c_x", "x", "container", p), ["true"])
    assert "--network" in ok and ok[ok.index("--network") + 1] == "none" and "/ok:/work:ro" in ok
    assert "--privileged" not in ok and "--cap-drop" in ok and ok[-1] == "true"


def test_a_full_network_profile_is_a_declared_exception_with_bridge_networking(tmp_path):
    from aionsystem_test.sandbox.backends import Applied, ContainerBackend
    p = validate(prof(network={"mode": "full"}))
    argv = ContainerBackend(runtime="docker").run_argv(Applied("aionsandbox_c_x", "x", "container", p), ["true"])
    assert argv[argv.index("--network") + 1] == "bridge"


def test_sandboxed_code_cannot_see_the_audit_chain_through_its_working_directory(tmp_path):
    with runtime(tmp_path, [prof()]) as rt:
        with rt.sandbox("test.probe", consumer="t") as sb:
            r = sb.run(["python", "-c", "import os;print(sorted(os.listdir('.')))"])
        assert r.stdout.strip() == b"[]"                      # the scratch dir is empty; the chain lives elsewhere
