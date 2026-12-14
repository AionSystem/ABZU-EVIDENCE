"""
manifest.py — Compliance manifest v1.4

FORGE v2.1 / PDE v0.5 findings resolved:
  CL axis (audit trail): --skip-compliance left no audit trace in the manifest.
    Now handled by forge_audit.ForgeAuditResult.skip_compliance_audit_trail —
    the ForgeAuditResult always carries a bypass record when skip_compliance=True.
    write_manifest() surfaces this in the manifest under 'compliance_bypass_record'.

  EL axis (temporal binding): manifest seal now covers the forge_audit block.
    The temporal binding between gate execution and manifest write is enforced
    by having amplify/magnify pass the ForgeAuditResult directly.

  PDE §5.6 (append semantics): manifest writer now rotates the previous
    manifest to compliance_manifest.json.prev before writing.
    Previous manifest is preserved, not silently overwritten.

  SA finding (T_m path): manifest_dir is now an explicit parameter taken
    from config.manifest_dir, not cwd.
"""

import hashlib
import json
import logging
import os
import shutil
import threading
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

from . import __version__
from ._validation import require
from .fsve_score import ScoreTensor
from .forge_audit import ForgeAuditResult

logger = logging.getLogger(__name__)


def _serialise(obj: Any) -> Any:
    if isinstance(obj, (str, int, float, bool)) or obj is None:
        return obj
    if isinstance(obj, dict):
        return {k: _serialise(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple, frozenset, set)):
        return [_serialise(i) for i in obj]
    if hasattr(obj, "__dataclass_fields__"):
        return _serialise(asdict(obj))
    return str(obj)


# What each cited framework is actually implemented as (threat model gap K5): the version numbers in
# `frameworks_applied` name the SPECIFICATIONS the gates are modelled on, not full implementations.
IMPLEMENTED_SCOPE = {
    "CAL": "6 heuristic AST checks of the 59 in CAL v0.3",
    "FA": "3 docstring/keyword checks of Functional Architecture v4.0",
    "FSVE": "PLACEHOLDER: EV from coverage and pass rate; not FSVE v4.4",
    "POLY_ENGINEER": "tier handling only",
    "FORGE": "merge of the CAL and FA registers into one verdict",
    "PDE": "finding types and score from the v0.5 description; diverges from PDE v0.6 (D53)",
}

# Per-gate states. A gate that was not requested or not applicable must never read as a pass.
GATE_STATES = ("ENFORCED", "NOT_REQUESTED", "BYPASSED", "NOT_APPLICABLE", "NOT_RUN", "PLACEHOLDER")


def gate_status_for(role: str, cal_requested: bool, fa_requested: bool, skip_compliance: bool,
                    forge_result=None, fsve_tensor=None) -> dict:
    """
    The honest state of every gate for this run:
      ENFORCED       the gate ran and its findings are in the manifest
      NOT_REQUESTED  the operator did not ask for it (default); nothing was checked
      BYPASSED       the operator asked to skip compliance; nothing was checked, and says so
      NOT_APPLICABLE the run has no code to gate (magnify)
      NOT_RUN        it was requested but did not produce a result
      PLACEHOLDER    code stands in for the specified component (FSVE)
    """
    if role == "magnify":
        return {"CAL": "NOT_APPLICABLE", "FA": "NOT_APPLICABLE", "FORGE": "NOT_APPLICABLE",
                "FSVE": "NOT_APPLICABLE"}

    def one(requested, register_present):
        if skip_compliance:
            return "BYPASSED"
        if register_present:
            return "ENFORCED"
        return "NOT_RUN" if requested else "NOT_REQUESTED"

    cal = getattr(forge_result, "cal_register", None) is not None
    fa = getattr(forge_result, "fa_register", None) is not None
    if forge_result is None:
        forge = "BYPASSED" if skip_compliance else "NOT_RUN"
    elif forge_result.dcg_status == "BYPASSED":
        forge = "BYPASSED"
    elif forge_result.dcg_status in ("NOT_ASSESSED", "NOT_APPLICABLE"):
        forge = "NOT_REQUESTED" if forge_result.dcg_status == "NOT_ASSESSED" else "NOT_APPLICABLE"
    else:
        forge = "ENFORCED"
    return {"CAL": one(cal_requested, cal), "FA": one(fa_requested, fa), "FORGE": forge,
            "FSVE": "PLACEHOLDER" if fsve_tensor is not None else "NOT_RUN"}


def needs_human_review(forge_result) -> bool:
    """True when the verdict is not a clean pass: a bypassed gate or an escalation to a human (exit code 3)."""
    return forge_result is not None and (forge_result.dcg_status == "BYPASSED"
                                         or forge_result.cgp_action == "HUMAN_REVIEW")


def write_manifest(
    role: str,
    input_task_hash: str,
    forge_result: Optional[ForgeAuditResult] = None,
    fsve_tensor: Optional[ScoreTensor] = None,
    smoke_test_issues: Optional[list] = None,
    manifest_dir: str = ".",
    dry_run: bool = False,
    gate_status: Optional[dict] = None,
    provenance: Optional[dict] = None,
    declared_bypasses: Optional[list] = None,
    run_context: Optional[dict] = None,
) -> dict:
    """
    Build and write the compliance manifest.

    v1.4 changes:
      - Accepts ForgeAuditResult (unified cross-gate output) instead of
        separate cal_audit + fa_audit.
      - Rotates previous manifest to .prev before writing (PDE §5.6 fix).
      - compliance_bypass_record populated when skip_compliance was active.
      - manifest_dir is explicit (SA T_m path fix).

    Precondition: role is non-empty.
    Postcondition (if not dry_run): manifest exists at manifest_dir/compliance_manifest.json
      and previous manifest (if any) exists at manifest_dir/compliance_manifest.json.prev.

    FA praxis:
      speech_act: COMMISSIVE — commits to writing the manifest file.
      computability_class: FINITE — O(F) serialisation where F = findings count.
      abstraction_bargain: callers receive the manifest dict; they do not
        need to manage file rotation or hash computation.
    """
    require(role, "role must be non-empty")

    timestamp = datetime.now(tz=timezone.utc).isoformat()

    # Extract gate sub-results from ForgeAuditResult
    cal_audit_data = None
    fa_audit_data = None
    forge_verdict_data = None
    compliance_bypass = None

    if forge_result is not None:
        if forge_result.skip_compliance_audit_trail:
            compliance_bypass = forge_result.skip_compliance_audit_trail
        if forge_result.cal_register:
            cal_audit_data = _serialise(forge_result.cal_register)
        if forge_result.fa_register:
            fa_audit_data = _serialise(forge_result.fa_register)
        forge_verdict_data = {
            "dcg_status": forge_result.dcg_status,
            "cq_adjusted_threshold": forge_result.cq_adjusted_threshold,
            "ev_proxy": forge_result.ev_proxy,
            "cgp_action": forge_result.cgp_action,
            "action_taken": forge_result.action_taken,
            "inter_domain_findings_count": len(forge_result.inter_domain_findings),
            "cq_score": forge_result.cq_score,
            "uq_score": forge_result.uq_score,
            "forge_version": forge_result.forge_version,
            "pde_version": forge_result.pde_version,
            "merged_register_pdes": forge_result.merged_register.pdes,
            "merged_register_cert": forge_result.merged_register.certification,
            "merged_register_hash": forge_result.merged_register.findings_register_hash,
        }

    manifest: dict = {
        "schema_version": "1.5",
        "engine_version": __version__,
        "frameworks_applied": {
            "CAL": "v0.3", "FA": "v4.0", "FSVE": "v4.3",
            "POLY_ENGINEER": "v2.2", "FORGE": "v2.1", "PDE": "v0.5",
        },
        "implemented_scope": IMPLEMENTED_SCOPE,
        "gate_status": gate_status if gate_status is not None else {"UNSPECIFIED": "NOT_RUN"},
        "needs_human_review": needs_human_review(forge_result),
        "run_context": run_context if run_context is not None else {"_not_recorded": True},
        "package_provenance": provenance or {},
        "declared_bypasses": declared_bypasses or [],
        "role": role,
        "input_task_hash": input_task_hash,
        "timestamp": timestamp,
        "cal_audit": cal_audit_data,
        "fa_audit": fa_audit_data,
        "forge_verdict": forge_verdict_data,
        "fsve_score": _serialise(fsve_tensor) if fsve_tensor else None,
        "smoke_test_issues": smoke_test_issues or [],
        "compliance_bypass_record": compliance_bypass,
    }

    # Integrity seal
    canonical = json.dumps(manifest, sort_keys=True, default=str)
    seal = hashlib.sha256(canonical.encode()).hexdigest()
    manifest["integrity_seal"] = seal

    if not dry_run:
        out_dir = Path(manifest_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "compliance_manifest.json"

        # PDE §5.6 rotation: preserve previous manifest
        if out_path.exists():
            prev_path = out_dir / "compliance_manifest.json.prev"
            shutil.copy2(out_path, prev_path)

        # Atomic write: temp file in the same directory, then os.replace().
        # A failure mid-write (e.g. ENOSPC) leaves the previous manifest intact.
        tmp_path = out_dir / f".compliance_manifest.json.{os.getpid()}.{threading.get_ident()}.tmp"
        try:
            tmp_path.write_text(json.dumps(manifest, indent=2, default=str), encoding="utf-8")
            os.replace(tmp_path, out_path)
            logger.info("Manifest written to %s", out_path)
        except BaseException:
            tmp_path.unlink(missing_ok=True)
            raise

    if dry_run:
        logger.info("Dry run: manifest not written")
    return manifest
