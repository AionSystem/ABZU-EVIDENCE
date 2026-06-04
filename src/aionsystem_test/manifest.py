"""
manifest.py — Compliance manifest generator with SHA-256 integrity seal.

Version: 1.3.0
Implements POLY-ENGINEER v2.2 §6 (Output Manifest).

The manifest is written to `compliance_manifest.json` in the working
directory after every magnify or amplify run (unless --dry-run).

Schema:
  engine_version, role, input_task_hash, timestamp
  cal_audit      — from cal_gate.CalAuditResult (if --cal-compliance)
  fa_audit       — from fa_gate.FaAuditResult (if --fa-compliance)
  fsve_score     — from fsve_score.ScoreTensor (amplify only)
  smoke_test_issues — list of smoke test finding strings
  integrity_seal — SHA-256 of all fields above

FA praxis:
  FTT-11: write_manifest is COMMISSIVE — it makes a commitment to produce
    a file at the declared path. If writing fails, it raises rather than silently skipping.
  FTT-13: FINITE — O(1) JSON serialisation + O(1) SHA-256 hash.
  FTT-14: callers receive a path to the manifest file, not raw JSON.
    The bargain: callers don't need to understand the schema to know a manifest was produced.
"""

import hashlib
import json
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

from .cal_gate import CalAuditResult
from .fa_gate import FaAuditResult
from .fsve_score import ScoreTensor


def _serialise(obj: Any) -> Any:
    """Recursively make obj JSON-serialisable."""
    if isinstance(obj, (str, int, float, bool)) or obj is None:
        return obj
    if isinstance(obj, dict):
        return {k: _serialise(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple, frozenset, set)):
        return [_serialise(i) for i in obj]
    if hasattr(obj, "__dataclass_fields__"):
        return _serialise(asdict(obj))
    return str(obj)


def write_manifest(
    role: str,
    input_task_hash: str,
    cal_audit: Optional[CalAuditResult] = None,
    fa_audit: Optional[FaAuditResult] = None,
    fsve_tensor: Optional[ScoreTensor] = None,
    smoke_test_issues: Optional[list[str]] = None,
    output_dir: str = ".",
    dry_run: bool = False,
) -> dict:
    """
    Build and write the compliance manifest.

    Precondition: role is a non-empty string.
    Postcondition: if not dry_run, manifest file exists at output_dir/compliance_manifest.json.

    Returns the manifest dict regardless of dry_run (for inspection or testing).
    """
    assert role, "role must be non-empty"

    timestamp = datetime.now(tz=timezone.utc).isoformat()

    manifest: dict = {
        "engine_version": "1.3.0",
        "frameworks_applied": {
            "CAL": "v0.3",
            "FA":  "v4.0",
            "FSVE": "v4.3",
            "POLY_ENGINEER": "v2.2",
        },
        "role": role,
        "input_task_hash": input_task_hash,
        "timestamp": timestamp,
        "cal_audit":   _serialise(cal_audit) if cal_audit else None,
        "fa_audit":    _serialise(fa_audit) if fa_audit else None,
        "fsve_score":  _serialise(fsve_tensor) if fsve_tensor else None,
        "smoke_test_issues": smoke_test_issues or [],
    }

    # ── Integrity seal covers all fields above ────────────────────────────────
    canonical = json.dumps(manifest, sort_keys=True, default=str)
    seal = hashlib.sha256(canonical.encode()).hexdigest()
    manifest["integrity_seal"] = seal

    if not dry_run:
        out_path = Path(output_dir) / "compliance_manifest.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(manifest, indent=2, default=str), encoding="utf-8")

    return manifest
