"""Profile validation V-1..V-12, extends, loading hostile YAML, and the registry. Real files."""
import json
import pytest

from aionsystem_test.sandbox import errors as E
from aionsystem_test.sandbox.backends import ContainerBackend, ProcessBackend
from aionsystem_test.sandbox.profile import bind, load_file, load_text, resolve_extends, validate
from aionsystem_test.sandbox.registry import ProfileRegistry
from helpers_sbx import prof, write_profile

import aionsystem_test.sandbox as sbx
from pathlib import Path

BUILTIN = Path(sbx.__file__).parent / "data" / "profiles"


def v(**over):
    return validate(prof(**over))


# ── one test per rule ──────────────────────────────────────────────────────────────────────
@pytest.mark.parametrize("over,exc", [
    ({"schema": "2.0"}, E.UnknownSchema),                                                      # V-1
    ({"schema": 1.0}, E.UnknownSchema),
    ({"consumer": ""}, E.MissingField), ({"description": None}, E.MissingField),               # V-2
    ({"required_capabilities": ["syscall_filter"], "backend_preference": "windows"}, E.BackendContradiction),  # V-6
    ({"required_capabilities": ["bogus"]}, E.CapabilityUnavailable),
    ({"filesystem_grants": {"read_only": ["../escape:/x"]}}, E.PathEscape),                   # V-7
    ({"filesystem_grants": {"read_only": ["/a/../b:/x"]}}, E.PathEscape),
    ({"filesystem_grants": {"read_only": ["/a:/x/../y"]}}, E.PathEscape),
    ({"filesystem_grants": {"read_only": ["\x00bad"]}}, E.PathEscape),
    ({"filesystem_grants": {"deny": ["a/../.."]}}, E.PathEscape),
    ({"network": {"mode": "none", "outbound_allowlist": ["a:80"]}}, E.NetworkContradiction),  # V-8
    ({"network": {"mode": "outbound_allowlist"}}, E.NetworkContradiction),
    ({"network": {"mode": "outbound_allowlist", "outbound_allowlist": ["nohostport"]}}, E.NetworkContradiction),
    ({"network": {"mode": "outbound_allowlist", "outbound_allowlist": ["h:99999"]}}, E.NetworkContradiction),
    ({"network": {"mode": "full", "outbound_allowlist": ["h:80"]}}, E.NetworkContradiction),
    ({"network": {"mode": "bogus"}}, E.NetworkContradiction),
    ({"required_capabilities": ["network_denied"], "network": {"mode": "loopback_only"}}, E.NetworkContradiction),  # V-8b
    ({"resource_limits": {"max_memory_mb": 32}}, E.ResourceLimitInvalid),                      # V-9
    ({"resource_limits": {"max_wall_seconds": 0}}, E.ResourceLimitInvalid),
    ({"resource_limits": {"max_processes": -1}}, E.ResourceLimitInvalid),
    ({"resource_limits": {"max_open_files": True}}, E.ResourceLimitInvalid),
    ({"resource_limits": {"max_cpu_percent": "100"}}, E.ResourceLimitInvalid),
    ({"filesystem_grants": {"read_only": ["/a:/x"], "deny": ["/a"]}}, E.DenyGrantConflict),    # V-11
    ({"filesystem_grants": {"read_only": ["/a:/x"], "read_write": ["/b:/x"]}}, E.ProfileFormatError),
    ({"audit": {"level": "verbose"}, "resource_limits": {"max_wall_seconds": 301}}, E.AuditBudgetExceeded),  # V-12
    ({"surprise_field": 1}, E.ProfileFormatError),
    ({"network": {"mode": "full", "typo": 1}}, E.ProfileFormatError),
    ({"name": "NoDots"}, E.ProfileFormatError), ({"version": "1.0"}, E.ProfileFormatError),
    ({"priority_default": "now"}, E.ProfileFormatError), ({"backend_preference": "docker"}, E.ProfileFormatError),
    ({"process_rules": {"inherit_env": "yes"}}, E.ProfileFormatError),
])
def test_invalid_profiles_raise_the_specific_error(over, exc):
    with pytest.raises(exc):
        v(**over)


def test_a_minimal_profile_gets_the_declared_defaults():
    p = validate(prof())
    assert p.limits.max_memory_mb == 1024 and p.limits.max_processes == 16 and p.audit_level == "standard"
    assert not p.read_only and p.priority_default == "batch" and p.inherit_env is False


def test_verbose_long_is_allowed_only_with_the_operator_override():
    d = prof(audit={"level": "verbose"}, resource_limits={"max_wall_seconds": 600})
    with pytest.raises(E.AuditBudgetExceeded):
        validate(d)
    assert validate(d, allow_verbose_long=True).audit_level == "verbose"


def test_consumer_must_match_the_adapter():
    validate(prof(), adapter_consumer="test")
    with pytest.raises(E.ConsumerMismatch):
        validate(prof(), adapter_consumer="training")


def test_default_network_none_implies_capabilities_the_profile_never_declared():
    p = validate(prof(network={"mode": "none"}, filesystem_grants={"read_only": ["/a:/x"]}))
    assert {"network_denied", "filesystem_grants_enforced"} <= p.implied_capabilities()


# ── discrepancies in the design's own profiles, pinned ─────────────────────────────────────
def test_design_profile_6_contradicts_itself_and_is_now_rejected():
    """AION_SANDBOX Part 3 profile 6: capability network_denied together with network.mode loopback_only."""
    with pytest.raises(E.NetworkContradiction):
        v(required_capabilities=["network_denied"], network={"mode": "loopback_only", "loopback_exempt": True})


def test_design_profile_5_uses_a_path_that_escapes_the_root_and_is_now_rejected():
    """Part 3 profile 5 reads "../AION_DATA/..." which V-7 forbids ('must not escape the sandbox root with ..')."""
    with pytest.raises(E.PathEscape):
        v(filesystem_grants={"read_only": ["../AION_DATA/03_PAIRING/EXTRACTED_PAIRS:/in/pairs"]})


# ── extends ────────────────────────────────────────────────────────────────────────────────
def test_extends_overrides_sections_key_by_key_and_replaces_lists():
    base = prof(name="test.base", required_capabilities=["filesystem_write_scoped"], resource_limits={"max_wall_seconds": 60})
    kid = {"name": "test.kid", "version": "0.2.0", "schema": "1.0", "description": "kid", "consumer": "test",
           "extends": "test.base", "resource_limits": {"max_memory_mb": 128}, "required_capabilities": []}
    merged = resolve_extends(kid, {"test.base": base})
    p = validate(merged)
    assert p.name == "test.kid" and p.limits.max_memory_mb == 128 and p.limits.max_wall_seconds == 60
    assert p.required_capabilities == ()                    # lists REPLACE, they do not merge


def test_extends_errors():
    def mk(name, ext):
        return {"name": name, "version": "0.1.0", "schema": "1.0", "description": "d", "consumer": "test", "extends": ext}
    with pytest.raises(E.ExtendsNotFound):
        resolve_extends(mk("test.a", "test.zz"), {})
    a, b = mk("test.a", "test.b"), mk("test.b", "test.a")
    with pytest.raises(E.ExtendsCycle):
        resolve_extends(a, {"test.a": a, "test.b": b})
    chain = {f"test.c{i}": mk(f"test.c{i}", f"test.c{i + 1}") for i in range(6)}
    with pytest.raises(E.ExtendsDepthExceeded):
        resolve_extends(chain["test.c0"], chain)


def test_identity_fields_are_never_inherited():
    base = prof(name="test.base")
    kid = {"extends": "test.base", "name": "test.kid", "schema": "1.0", "consumer": "test", "version": "0.1.0"}
    with pytest.raises(E.MissingField):                     # description missing in the child
        validate(resolve_extends(kid, {"test.base": base}))


# ── YAML hostility ─────────────────────────────────────────────────────────────────────────
GOOD_YAML = 'name: test.y\nversion: 0.1.0\nschema: "1.0"\ndescription: d\nconsumer: test\nnetwork: {mode: full}\n'


def test_good_yaml_loads():
    assert validate(load_text(GOOD_YAML)).name == "test.y"


@pytest.mark.parametrize("text", [
    GOOD_YAML + "x: &a 1\ny: *a\n",                       # anchors and aliases
    GOOD_YAML + "base: &b {a: 1}\nm:\n  <<: *b\n",         # merge key
    GOOD_YAML + "---\nname: other\n",                      # second document
    "- a\n- b\n", "just a string\n", "", "{unclosed: [",
    "a: &x [*x]\n",                                        # recursive alias
    "&a [&b [&c [*a, *a], *b], *a]\n",
])
def test_hostile_yaml_is_refused_with_a_typed_error(text):
    with pytest.raises(E.ProfileFormatError):
        load_text(text)


def test_a_billion_laughs_document_is_refused_before_expansion():
    bomb = "a: &a [x,x,x,x,x,x,x,x,x]\nb: &b [*a,*a,*a,*a,*a,*a,*a,*a,*a]\nc: &c [*b,*b,*b,*b,*b,*b,*b,*b,*b]\nd: [*c,*c,*c,*c,*c,*c,*c,*c,*c]\n"
    with pytest.raises(E.ProfileFormatError):
        load_text(bomb)


def test_json_profiles_work_without_yaml_and_oversized_files_are_refused(tmp_path):
    f = write_profile(tmp_path, prof())
    assert validate(load_file(f)).name == "test.probe"
    big = tmp_path / "big.json"
    big.write_text(json.dumps({"x": "a" * 300_000}))
    with pytest.raises(E.ProfileFormatError):
        load_file(big)


# ── placeholders ───────────────────────────────────────────────────────────────────────────
def test_bind_substitutes_only_absolute_clean_paths():
    p = validate(prof(network={"mode": "none"}, filesystem_grants={"read_only": ["${work}:/work"], "read_write": ["${out}:/out"]}))
    b = bind(p, {"work": "/tmp/w", "out": "/tmp/o"})
    assert b.read_only[0].host == "/tmp/w" and b.read_write[0].host == "/tmp/o"
    for bad in ["rel", "/a/../b", "/a:b", "/a,b", "/a\nb", ""]:
        with pytest.raises(E.PathEscape):
            bind(p, {"work": bad, "out": "/tmp/o"})
    with pytest.raises(E.ProfileFormatError):
        bind(p, {"work": "/tmp/w"})
    with pytest.raises(E.ProfileFormatError):
        bind(p, {"work": "/w", "out": "/o", "extra": "/e"})


def test_profile_hash_is_stable_and_sensitive():
    a, b = validate(prof()), validate(prof())
    assert a.profile_hash() == b.profile_hash()
    assert validate(prof(description="changed")).profile_hash() != a.profile_hash()
    assert validate(prof(network={"mode": "none"})).profile_hash() != a.profile_hash()


# ── registry ───────────────────────────────────────────────────────────────────────────────
def reg(**kw):
    return ProfileRegistry([ContainerBackend(runtime="docker"), ProcessBackend()], **kw)


def test_builtin_profiles_load_and_are_valid():
    r = reg(consumer="amplify")
    rep = r.load_dirs(BUILTIN)
    assert rep.rejected == {} and set(rep.loaded) == {"amplify.generated_tests", "amplify.local_probe"}


def test_one_bad_profile_does_not_stop_the_others_and_is_recorded_with_its_code(tmp_path):
    write_profile(tmp_path, prof(name="test.good"))
    write_profile(tmp_path, prof(name="test.badnet", network={"mode": "none", "outbound_allowlist": ["a:1"]}))
    (tmp_path / "junk.yml").write_text("&a [*a]\n")
    events = []
    r = reg(on_event=lambda t, p: events.append((t, p)))
    rep = r.load_dirs(tmp_path)
    assert rep.loaded == ["test.good"]
    assert rep.rejected == {"test.badnet": "NetworkContradiction", "junk": "ProfileFormatError"}
    assert {t for t, _ in events} == {"profile.loaded", "profile.rejected"}


def test_duplicates_and_supersession(tmp_path):
    d1, d2 = tmp_path / "a", tmp_path / "b"
    write_profile(d1, prof(name="test.dup", version="0.1.0"))
    write_profile(d2, prof(name="test.dup", version="0.2.0"))
    r = reg()
    rep = r.load_dirs(d1, d2)
    assert rep.superseded == [("test.dup", "0.1.0", "0.2.0")] and r.get("test.dup").version == "0.2.0"
    r2 = reg()
    write_profile(d2, prof(name="test.dup", version="0.1.0"))
    rep2 = r2.load_dirs(d1, d2)
    assert rep2.rejected and "DuplicateProfile" in rep2.rejected.values()


def test_consumer_filter_rejects_foreign_profiles(tmp_path):
    write_profile(tmp_path, prof(name="reader.x_y", consumer="reader"))
    rep = reg(consumer="training").load_dirs(tmp_path)
    assert rep.rejected == {"reader.x_y": "ConsumerMismatch"}


def test_a_profile_no_backend_can_enforce_is_rejected_at_load_time(tmp_path):
    write_profile(tmp_path, prof(name="test.syscalls", required_capabilities=["syscall_filter"], network={"mode": "none"}))
    rep = ProfileRegistry([ProcessBackend()]).load_dirs(tmp_path)
    assert rep.rejected == {"test.syscalls": "CapabilityUnavailable"}


def test_unknown_profile_name_is_a_typed_error():
    with pytest.raises(E.ProfileNotFound):
        reg().get("nope.nothing")
