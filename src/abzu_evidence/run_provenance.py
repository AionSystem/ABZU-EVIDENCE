"""
run_provenance.py - what a run needs to be re-checkable (threat model gap K4).

A manifest that says "these gates passed" is only evidence if a reader can tell WHICH model, settings,
environment and specification text produced it. This module collects those facts. Everything here is
declared, not attested: the endpoint's `model` field is whatever the endpoint says, the environment is
what the interpreter reports, and the specification pins are hashes of the files shipped with the
source tree. Nothing secret is recorded (no API key, no URL path or query, no environment variables).
"""
import hashlib
import importlib.metadata as md
import json
import platform
import sys
from pathlib import Path
from typing import Iterable, Optional
from urllib.parse import urlsplit

from . import __version__
from .llm import LLM_MAX_TOKENS, LLM_TEMPERATURE

SPEC_PINS_FILE = Path(__file__).resolve().parent / "data" / "spec_pins.json"
_SECRET_FIELDS = frozenset({"llm_api_key"})


def _version_of(dist: str) -> Optional[str]:
    try:
        return md.version(dist)
    except md.PackageNotFoundError:
        return None


def endpoint_label(url: str) -> str:
    """scheme://host:port only. No credentials, path or query (they can carry tokens)."""
    try:
        u = urlsplit(url)
        host = u.hostname or ""
        port = f":{u.port}" if u.port else ""
        return f"{u.scheme}://{host}{port}" if host else "unparseable"
    except ValueError:
        return "unparseable"


def config_digest(config) -> str:
    """SHA-256 over the non-secret configuration, so two runs can be compared without recording secrets."""
    fields = {k: v for k, v in vars(config).items() if k not in _SECRET_FIELDS}
    return hashlib.sha256(json.dumps(fields, sort_keys=True, default=str).encode()).hexdigest()


def load_spec_pins() -> dict:
    try:
        return json.loads(SPEC_PINS_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"_error": "spec pin table missing or unreadable"}


def build_run_context(config, models_reported: Iterable[str] = ()) -> dict:
    """The provenance block for the manifest. Pure apart from reading installed package metadata."""
    return {
        "llm": {
            "endpoint": endpoint_label(config.llm_url),
            "model_requested": config.llm_model,
            "models_reported": sorted(set(m for m in models_reported if m)),
            "temperature": LLM_TEMPERATURE,
            "max_tokens": LLM_MAX_TOKENS,
            "digest_available": False,       # the OpenAI-compatible API gives no model digest
        },
        "environment": {
            "python": platform.python_version(),
            "implementation": platform.python_implementation(),
            "platform": f"{platform.system()} {platform.machine()}",
            "abzu_evidence": __version__,
            "requests": _version_of("requests"),
            "pytest_json_report": _version_of("pytest-json-report"),
            "executable_is_venv": sys.prefix != getattr(sys, "base_prefix", sys.prefix),
        },
        "config_digest": config_digest(config),
        "spec_pins": load_spec_pins(),
    }
