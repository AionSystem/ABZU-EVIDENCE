"""Profile registry (AION_SANDBOX Part 3 sections 3.5-3.8): load a directory, validate, register.

One bad profile never halts the others (Part 5 I-5: profiles are independent artifacts), but every
rejection is recorded with its stable error code, and a rejected profile is simply not usable."""
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional

from .errors import (CapabilityUnavailable, DuplicateProfile, ProfileError, ProfileNotFound, SandboxError)
from .profile import Profile, load_file, resolve_extends, validate


@dataclass
class LoadReport:
    loaded: list = field(default_factory=list)
    rejected: dict = field(default_factory=dict)     # file stem -> error code
    superseded: list = field(default_factory=list)   # (name, old, new)


def _vkey(v: str) -> tuple:
    return tuple(int(x) for x in v.split("."))


class ProfileRegistry:
    def __init__(self, backends: list, consumer: Optional[str] = None, allow_verbose_long: bool = False,
                 on_event: Optional[Callable] = None):
        self._backends = backends
        self._consumer = consumer
        self._allow_verbose_long = allow_verbose_long
        self._on_event = on_event or (lambda *a, **k: None)
        self._profiles: dict = {}

    def names(self) -> list:
        return sorted(self._profiles)

    def get(self, name: str) -> Profile:
        try:
            return self._profiles[name]
        except KeyError:
            raise ProfileNotFound(f"profile {name!r} is not registered (registered: {self.names()})") from None

    def _check_capabilities(self, p: Profile) -> None:
        """V-5: some backend must be able to enforce everything the profile requires (availability is checked at admission)."""
        reasons = []
        for b in self._backends:
            ok, why = b.supports(p)
            if ok:
                return
            reasons.append(why)
        raise CapabilityUnavailable(f"{p.name}: no backend can enforce it: " + " | ".join(reasons))

    def load_dirs(self, *dirs) -> LoadReport:
        rep = LoadReport()
        raws: dict = {}                 # name -> (raw, stem)
        files = sorted(f for d in dirs if Path(d).is_dir() for f in Path(d).iterdir()
                       if f.suffix in (".yml", ".yaml", ".json"))
        loaded_raw = []
        for f in files:
            try:
                raw = load_file(f)
            except (ProfileError, OSError, UnicodeDecodeError) as e:
                rep.rejected[f.stem] = getattr(e, "code", type(e).__name__)
                self._on_event("profile.rejected", {"profile_name": f.stem, "profile_version": "", "failed_rule": "load",
                                                    "error_code": rep.rejected[f.stem]})
                continue
            loaded_raw.append((f.stem, raw))
            if isinstance(raw.get("name"), str):
                raws.setdefault(raw["name"], raw)
        for stem, raw in loaded_raw:
            name = raw.get("name", stem)
            try:
                merged = resolve_extends(raw, raws) if raw.get("extends") is not None else dict(raw)
                p = validate(merged, adapter_consumer=self._consumer, allow_verbose_long=self._allow_verbose_long)
                self._check_capabilities(p)
                old = self._profiles.get(p.name)
                if old is not None:
                    if _vkey(p.version) <= _vkey(old.version):
                        raise DuplicateProfile(f"{p.name} {p.version} is not newer than the loaded {old.version}")
                    rep.superseded.append((p.name, old.version, p.version))
                    self._on_event("profile.superseded", {"profile_name": p.name, "from_version": old.version, "to_version": p.version})
                self._profiles[p.name] = p
                rep.loaded.append(p.name)
                self._on_event("profile.loaded", {"profile_name": p.name, "profile_version": p.version,
                                                  "profile_hash": p.profile_hash(), "validation_rules_passed": 12})
            except SandboxError as e:
                rep.rejected[stem] = e.code
                self._on_event("profile.rejected", {"profile_name": str(name)[:200], "profile_version": str(raw.get("version", ""))[:50],
                                                    "failed_rule": e.code, "error_code": e.code})
        return rep
