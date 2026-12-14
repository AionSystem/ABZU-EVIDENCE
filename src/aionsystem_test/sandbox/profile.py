"""
profile.py - declarative sandbox profiles and their validation (AION_SANDBOX Part 3).

A profile is a TEMPLATE; every invocation resolves it into a fresh context. Format: YAML 1.2 subset
(single document, NO anchors, NO aliases, NO merge keys) or the same structure as JSON. Twelve rules
(V-1..V-12) reject structurally invalid profiles at LOAD time. The schema validates structure, not
intent (Part 3 section 3.10): it enforces what is declared, not what was meant.

Additions found while porting (documented discrepancies): unknown top-level keys are rejected (a typo
like ``filesytem_grants`` would otherwise silently under-enforce); a ``network_denied`` capability
together with a non-``none`` network mode is a contradiction (V-8b; the design's own ai.code_execution
profile has it); duplicate sandbox paths are rejected; any ``..`` segment is a PathEscape.
"""
import posixpath
import re
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Mapping, Optional

from .canonical import hash_of
from .errors import (AuditBudgetExceeded, BackendContradiction, CapabilityUnavailable, ConsumerMismatch,
                     DenyGrantConflict, ExtendsCycle, ExtendsDepthExceeded, ExtendsNotFound, MissingField,
                     NetworkContradiction, PathEscape, ProfileFormatError, ResourceLimitInvalid, UnknownSchema)
from .version import SUPPORTED_SCHEMAS

KNOWN_CAPABILITIES = frozenset({"syscall_filter", "path_rules", "network_denied", "filesystem_write_scoped",
                                "registry_read", "registry_write_scoped", "process_tree_isolation"})
BACKEND_PREFERENCES = frozenset({"auto", "windows", "wsl", "container", "process"})
NETWORK_MODES = frozenset({"none", "loopback_only", "outbound_allowlist", "full"})
AUDIT_LEVELS = frozenset({"minimal", "standard", "verbose"})
PRIORITIES = frozenset({"interactive", "batch", "deferred"})
MAX_EXTENDS_DEPTH = 3
SEMVER = re.compile(r"\d+\.\d+\.\d+")
NAME = re.compile(r"[a-z][a-z0-9_]*(\.[a-z0-9_]+)+")
PLACEHOLDER = re.compile(r"\$\{([a-z_][a-z0-9_]*)\}")

TOP_KEYS = frozenset({"name", "version", "schema", "description", "consumer", "extends", "required_capabilities",
                      "backend_preference", "resource_limits", "filesystem_grants", "network", "registry_grants",
                      "wsl_rules", "process_rules", "audit", "priority_default", "created", "author", "notes"})
SECTION_KEYS = {
    "resource_limits": {"max_memory_mb", "max_cpu_percent", "max_processes", "max_wall_seconds", "max_disk_write_mb", "max_open_files"},
    "filesystem_grants": {"read_only", "read_write", "deny"},
    "network": {"mode", "outbound_allowlist", "loopback_exempt"},
    "registry_grants": {"read_only", "read_write"},
    "wsl_rules": {"landlock_abi_min", "seccomp_profile"},
    "process_rules": {"deny_exec", "inherit_env", "allow_child_processes"},
    "audit": {"level", "log_command", "log_stdout", "log_stderr"},
}
REQUIRED = ("name", "version", "schema", "description", "consumer")


@dataclass(frozen=True)
class ResourceLimits:
    max_memory_mb: int = 2048
    max_cpu_percent: int = 100
    max_processes: int = 16
    max_wall_seconds: int = 300
    max_disk_write_mb: int = 512
    max_open_files: int = 256


@dataclass(frozen=True)
class Grant:
    host: str
    sandbox: str = ""


@dataclass(frozen=True)
class Profile:
    name: str
    version: str
    schema: str
    description: str
    consumer: str
    extends: Optional[str] = None
    required_capabilities: tuple = ()
    backend_preference: str = "auto"
    limits: ResourceLimits = field(default_factory=ResourceLimits)
    read_only: tuple = ()
    read_write: tuple = ()
    deny: tuple = ()
    network_mode: str = "none"
    outbound_allowlist: tuple = ()
    loopback_exempt: bool = False
    registry_grants: tuple = ()          # non-empty only matters to backends that support it (none of ours do)
    wsl_rules: tuple = ()
    deny_exec: tuple = ()
    inherit_env: bool = False
    allow_child_processes: bool = True
    audit_level: str = "standard"
    log_command: bool = False
    log_stdout: bool = False
    log_stderr: bool = False
    priority_default: str = "batch"

    def to_dict(self) -> dict:
        """Canonical, hash-stable form (no floats, tuples as lists)."""
        g = lambda xs: [{"host": x.host, "sandbox": x.sandbox} for x in xs]
        return {
            "name": self.name, "version": self.version, "schema": self.schema, "description": self.description,
            "consumer": self.consumer, "extends": self.extends,
            "required_capabilities": list(self.required_capabilities), "backend_preference": self.backend_preference,
            "resource_limits": dict(vars(self.limits)),
            "filesystem_grants": {"read_only": g(self.read_only), "read_write": g(self.read_write), "deny": list(self.deny)},
            "network": {"mode": self.network_mode, "outbound_allowlist": list(self.outbound_allowlist),
                        "loopback_exempt": self.loopback_exempt},
            "registry_grants": list(self.registry_grants), "wsl_rules": list(self.wsl_rules),
            "process_rules": {"deny_exec": list(self.deny_exec), "inherit_env": self.inherit_env,
                              "allow_child_processes": self.allow_child_processes},
            "audit": {"level": self.audit_level, "log_command": self.log_command, "log_stdout": self.log_stdout,
                      "log_stderr": self.log_stderr},
            "priority_default": self.priority_default,
        }

    def profile_hash(self) -> str:
        return hash_of(self.to_dict())

    def implied_capabilities(self) -> frozenset:
        """What the profile REQUIRES whether or not it declared it. A boundary that is not enforced is not a boundary."""
        caps = set(self.required_capabilities)
        if self.network_mode == "none":
            caps.add("network_denied")
        if self.read_only or self.read_write or self.deny:
            caps.add("filesystem_grants_enforced")
        if self.registry_grants:
            caps.add("registry_read")
        if self.wsl_rules:
            caps.add("syscall_filter")
        if not self.allow_child_processes:
            caps.add("process_tree_isolation")
        if self.network_mode in ("loopback_only", "outbound_allowlist"):
            caps.add("network_" + self.network_mode)
        return frozenset(caps)

    def placeholders(self) -> frozenset:
        names = set()
        for g in self.read_only + self.read_write:
            names.update(PLACEHOLDER.findall(g.host))
        for d in self.deny:
            names.update(PLACEHOLDER.findall(d))
        return frozenset(names)


# ── loading ────────────────────────────────────────────────────────────────────────────────
MAX_PROFILE_BYTES = 256 * 1024


def _in(value, allowed) -> bool:
    """Membership that is safe for unhashable junk (lists, dicts) arriving from a hostile file."""
    return isinstance(value, str) and value in allowed


def load_text(text: str, fmt: str = "yaml") -> dict:
    """Parse a profile document. YAML anchors, aliases, merge keys and multi-document streams are refused."""
    if not isinstance(text, str) or len(text.encode("utf-8", "replace")) > MAX_PROFILE_BYTES:
        raise ProfileFormatError("a profile must be text of at most 256 KiB")
    try:
        return _load_text(text, fmt)
    except (RecursionError, MemoryError) as e:
        raise ProfileFormatError(f"profile nesting or size is beyond the safe limit ({type(e).__name__})") from e


def _load_text(text: str, fmt: str) -> dict:
    if fmt == "json":
        import json
        try:
            data = json.loads(text)
        except ValueError as e:
            raise ProfileFormatError(f"not valid JSON: {e}") from e
    else:
        try:
            import yaml
        except ImportError as e:  # pragma: no cover - environment dependent
            raise ProfileFormatError("PyYAML is required for .yml profiles (pip install pyyaml) or use .json") from e
        try:
            for ev in yaml.parse(text, Loader=yaml.SafeLoader):
                if isinstance(ev, yaml.AliasEvent) or getattr(ev, "anchor", None) is not None:
                    raise ProfileFormatError("YAML anchors and aliases are not allowed in profiles")
                if isinstance(ev, yaml.ScalarEvent) and ev.tag == "tag:yaml.org,2002:merge" or \
                        (isinstance(ev, yaml.ScalarEvent) and ev.value == "<<" and ev.implicit[0]):
                    raise ProfileFormatError("YAML merge keys (<<) are not allowed in profiles")
            docs = list(yaml.load_all(text, Loader=yaml.SafeLoader))
        except yaml.YAMLError as e:
            raise ProfileFormatError(f"not valid YAML: {str(e)[:200]}") from e
        if len(docs) != 1:
            raise ProfileFormatError("a profile must be a single YAML document")
        data = docs[0]
    if not isinstance(data, dict):
        raise ProfileFormatError("a profile must be a mapping")
    return data


def load_file(path) -> dict:
    p = Path(path)
    if p.stat().st_size > 256 * 1024:
        raise ProfileFormatError("profile file larger than 256 KiB")
    fmt = "json" if p.suffix == ".json" else "yaml"
    return load_text(p.read_text(encoding="utf-8"), fmt)


# ── extends ────────────────────────────────────────────────────────────────────────────────
def resolve_extends(raw: Mapping, by_name: Mapping) -> dict:
    """Resolve ``extends`` (V-10). Scalars and lists REPLACE; section mappings override key by key."""
    chain, cur, seen = [], raw, {raw.get("name")}
    while cur.get("extends") is not None:
        base_name = cur["extends"]
        if len(chain) >= MAX_EXTENDS_DEPTH:
            raise ExtendsDepthExceeded(f"{raw.get('name')}: extends chain deeper than {MAX_EXTENDS_DEPTH}")
        if base_name in seen:
            raise ExtendsCycle(f"{raw.get('name')}: extends cycle through {base_name!r}")
        if base_name not in by_name:
            raise ExtendsNotFound(f"{raw.get('name')}: base profile {base_name!r} is not loaded")
        seen.add(base_name)
        cur = by_name[base_name]
        chain.append(cur)
    merged: dict = {}
    for layer in list(reversed(chain)) + [raw]:      # farthest base first, extending profile last
        for k, v in layer.items():
            if k in SECTION_KEYS and isinstance(v, dict) and isinstance(merged.get(k), dict):
                merged[k] = {**merged[k], **v}
            else:
                merged[k] = v
    merged["extends"] = raw.get("extends")
    for k in REQUIRED:                              # identity is never inherited
        if k in raw:
            merged[k] = raw[k]
        else:
            merged.pop(k, None)
    return merged


# ── validation ─────────────────────────────────────────────────────────────────────────────
def _is_int(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def _split_grant(s: str, where: str) -> Grant:
    if not isinstance(s, str) or not s or any(ord(c) < 32 for c in s):
        raise PathEscape(f"{where}: a path must be a non-empty string without control characters")
    host, sbx = s, ""
    if ":" in s:
        h, _, rest = s.rpartition(":")
        if rest.startswith("/"):
            host, sbx = h, rest
    if not host:
        raise PathEscape(f"{where}: empty host path")
    for part in (host, sbx):
        if ".." in part.replace("\\", "/").split("/"):
            raise PathEscape(f"{where}: {s!r} contains a '..' segment")
    if sbx and posixpath.normpath(sbx) != sbx.rstrip("/") and sbx != "/":
        raise PathEscape(f"{where}: sandbox path {sbx!r} is not normalised")
    return Grant(host=host, sandbox=sbx)


def _norm_host(h: str) -> str:
    return posixpath.normpath(h.replace("\\", "/"))


def _section(raw: Mapping, key: str) -> dict:
    v = raw.get(key, {})
    if v is None:
        v = {}
    if not isinstance(v, dict):
        raise ProfileFormatError(f"{key} must be a mapping")
    extra = set(v) - SECTION_KEYS[key]
    if extra:
        raise ProfileFormatError(f"{key}: unknown field(s) {sorted(extra)}")
    return v


def _strlist(v, where: str) -> tuple:
    if v is None:
        return ()
    if not isinstance(v, (list, tuple)) or not all(isinstance(x, str) for x in v):
        raise ProfileFormatError(f"{where} must be a list of strings")
    return tuple(v)


def _bool(v, where: str, default: bool) -> bool:
    if v is None:
        return default
    if not isinstance(v, bool):
        raise ProfileFormatError(f"{where} must be true or false")
    return v


def validate(raw: Mapping, *, adapter_consumer: Optional[str] = None, allow_verbose_long: bool = False) -> Profile:
    """Validate a fully-resolved mapping and return a Profile. Raises a specific ProfileError (V-1..V-12)."""
    if not isinstance(raw, Mapping):
        raise ProfileFormatError("a profile must be a mapping")
    unknown = set(raw) - TOP_KEYS
    if unknown:
        raise ProfileFormatError(f"unknown top-level field(s) {sorted(unknown)}")
    missing = [k for k in REQUIRED if k not in raw or raw[k] in (None, "")]
    if missing:
        raise MissingField(f"missing required field(s) {missing}")                                      # V-2
    if not _in(raw["schema"], SUPPORTED_SCHEMAS):
        raise UnknownSchema(f"schema {raw['schema']!r} is not supported (supported: {sorted(SUPPORTED_SCHEMAS)})")  # V-1
    for k in ("name", "version", "description", "consumer"):
        if not isinstance(raw[k], str):
            raise ProfileFormatError(f"{k} must be a string")
    if not NAME.fullmatch(raw["name"]):
        raise ProfileFormatError("name must look like <consumer>.<stage>_<purpose> (lowercase, dot separated)")
    if not SEMVER.fullmatch(raw["version"]):
        raise ProfileFormatError("version must be MAJOR.MINOR.PATCH")
    if adapter_consumer is not None and raw["consumer"] != adapter_consumer:
        raise ConsumerMismatch(f"profile consumer {raw['consumer']!r} != adapter {adapter_consumer!r}")  # V-4
    if raw.get("extends") is not None and not isinstance(raw["extends"], str):
        raise ProfileFormatError("extends must be a profile name")

    caps = _strlist(raw.get("required_capabilities"), "required_capabilities")
    bad = [c for c in caps if c not in KNOWN_CAPABILITIES]
    if bad:
        raise CapabilityUnavailable(f"unknown capability string(s) {bad}")
    pref = raw.get("backend_preference", "auto")
    if not _in(pref, BACKEND_PREFERENCES):
        raise ProfileFormatError(f"backend_preference must be one of {sorted(BACKEND_PREFERENCES)}")
    if pref == "windows" and {"syscall_filter", "path_rules"} & set(caps):
        raise BackendContradiction("backend_preference windows cannot satisfy syscall_filter / path_rules")  # V-6

    rl = _section(raw, "resource_limits")
    defaults = vars(ResourceLimits())
    vals = {}
    for k, dv in defaults.items():
        v = rl.get(k, dv)
        if not _is_int(v) or v < 1:
            raise ResourceLimitInvalid(f"{k} must be a positive integer, got {v!r}")                    # V-9
        vals[k] = v
    if vals["max_memory_mb"] < 64:
        raise ResourceLimitInvalid("max_memory_mb must be >= 64")
    limits = ResourceLimits(**vals)

    fg = _section(raw, "filesystem_grants")
    ro = tuple(_split_grant(s, "read_only") for s in _strlist(fg.get("read_only"), "read_only"))
    rw = tuple(_split_grant(s, "read_write") for s in _strlist(fg.get("read_write"), "read_write"))
    deny = tuple(_split_grant(s, "deny").host for s in _strlist(fg.get("deny"), "deny"))
    sandbox_paths = [g.sandbox for g in ro + rw if g.sandbox]
    if len(sandbox_paths) != len(set(sandbox_paths)):
        raise ProfileFormatError("two grants map to the same sandbox path")
    granted = {_norm_host(g.host) for g in ro + rw}
    if any(_norm_host(d) in granted for d in deny):
        raise DenyGrantConflict("a path is both granted and denied")                                    # V-11

    net = _section(raw, "network")
    mode = net.get("mode", "none")
    if not _in(mode, NETWORK_MODES):
        raise NetworkContradiction(f"network.mode must be one of {sorted(NETWORK_MODES)}")
    allow = _strlist(net.get("outbound_allowlist"), "outbound_allowlist")
    for ep in allow:
        host, _, port = ep.rpartition(":")
        if not host or not port.isdigit() or not 1 <= int(port) <= 65535:
            raise NetworkContradiction(f"outbound_allowlist entry {ep!r} must be host:port")
    if mode == "none" and allow:
        raise NetworkContradiction("network.mode none with a non-empty outbound_allowlist")              # V-8
    if mode == "outbound_allowlist" and not allow:
        raise NetworkContradiction("network.mode outbound_allowlist needs a non-empty outbound_allowlist")
    if mode in ("loopback_only", "full") and allow:
        raise NetworkContradiction(f"network.mode {mode} with an outbound_allowlist")
    if "network_denied" in caps and mode != "none":
        raise NetworkContradiction("capability network_denied contradicts network.mode " + mode)         # V-8b
    loop = _bool(net.get("loopback_exempt"), "loopback_exempt", False)

    pr = _section(raw, "process_rules")
    au = _section(raw, "audit")
    level = au.get("level", "standard")
    if not _in(level, AUDIT_LEVELS):
        raise ProfileFormatError(f"audit.level must be one of {sorted(AUDIT_LEVELS)}")
    if level == "verbose" and limits.max_wall_seconds > 300 and not allow_verbose_long:
        raise AuditBudgetExceeded("verbose audit with max_wall_seconds > 300 needs an operator override")  # V-12
    prio = raw.get("priority_default", "batch")
    if not _in(prio, PRIORITIES):
        raise ProfileFormatError(f"priority_default must be one of {sorted(PRIORITIES)}")

    rg = _section(raw, "registry_grants")
    reg = _strlist(rg.get("read_only"), "registry read_only") + _strlist(rg.get("read_write"), "registry read_write")
    wr = _section(raw, "wsl_rules")
    return Profile(
        name=raw["name"], version=raw["version"], schema=raw["schema"], description=raw["description"],
        consumer=raw["consumer"], extends=raw.get("extends"), required_capabilities=caps, backend_preference=pref,
        limits=limits, read_only=ro, read_write=rw, deny=deny, network_mode=mode, outbound_allowlist=allow,
        loopback_exempt=loop, registry_grants=reg, wsl_rules=tuple(sorted(wr)),
        deny_exec=_strlist(pr.get("deny_exec"), "deny_exec"),
        inherit_env=_bool(pr.get("inherit_env"), "inherit_env", False),
        allow_child_processes=_bool(pr.get("allow_child_processes"), "allow_child_processes", True),
        audit_level=level, log_command=_bool(au.get("log_command"), "log_command", False),
        log_stdout=_bool(au.get("log_stdout"), "log_stdout", False),
        log_stderr=_bool(au.get("log_stderr"), "log_stderr", False), priority_default=prio,
    )


def bind(profile: Profile, bindings: Mapping) -> Profile:
    """Substitute ``${name}`` host-path placeholders with ABSOLUTE paths supplied by the caller at invocation."""
    need = profile.placeholders()
    if set(bindings) != set(need):
        raise ProfileFormatError(f"bindings {sorted(bindings)} do not match placeholders {sorted(need)}")
    for k, v in bindings.items():
        if not (isinstance(v, str) and v.startswith("/") and ".." not in v.split("/")
                and not any(ord(c) < 32 or c in ",:" for c in v)):
            raise PathEscape(f"binding {k!r} must be an absolute path without '..', ':', ',' or control characters")
    sub = lambda s: PLACEHOLDER.sub(lambda m: bindings[m.group(1)], s)
    return replace(profile,
                   read_only=tuple(Grant(sub(g.host), g.sandbox) for g in profile.read_only),
                   read_write=tuple(Grant(sub(g.host), g.sandbox) for g in profile.read_write),
                   deny=tuple(sub(d) for d in profile.deny))
