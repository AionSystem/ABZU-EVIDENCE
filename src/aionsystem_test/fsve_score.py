"""
fsve_score.py — FSVE v4.3 ScoreTensor v1.4

FORGE v2.1 / PDE v0.5 findings resolved:
  Domain 11 (FLAWS): ScoreTensor was declared frozen but had a mutable
    `seal_sha256: Optional[str] = None` field set AFTER construction.
    The immutability claim was false.

  Fix: ScoreTensor is now a plain frozen dataclass where ALL fields —
    including seal_sha256 — are set at construction time via
    build_score_tensor() factory function. The dataclass never has a
    None seal.

  SA finding (systems integrity): ev_weight_rationale added as a declared
    field. The equal-weighting of coverage_fraction and pass_rate is no
    longer a silent assumption — it is a named design choice.

  SA finding (T_m path): _load_previous_ev() now accepts an explicit
    manifest_path: Path parameter. amplify passes config.manifest_dir
    explicitly. Working-directory guessing eliminated.
"""

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal, Optional

from ._validation import require


ValidityStatus = Literal["VALID", "DEGRADED", "SUSPENDED"]
FmiaStatus = Literal["OK", "G17_VOLATILITY_INHIBITION_FIRED"]


@dataclass(frozen=True)
class ScoreTensor:
    """
    FSVE v4.3 MVS Basic ScoreTensor.

    All fields set at construction time — no post-construction mutation.
    seal_sha256 is always a 64-char hex string; it is never None.

    FORGE v2.1 extension: ev_weight_rationale declares the design choice
    behind equal-weighting coverage_fraction and pass_rate for EV.
    """
    fsve_version: str
    mvs_tier: str
    run_timestamp: str
    # Axes
    ev: float
    t_m: float
    f_x: float
    r_s: float
    # Inputs
    coverage_fraction: float
    pass_rate: float
    fragile_packages: int
    total_packages: int
    # Derived
    validity_status: ValidityStatus
    fmia_status: FmiaStatus
    volatility_cap_applied: bool
    # Design declaration (SA finding resolved)
    ev_weight_rationale: str
    # Seal — always present, never None
    seal_sha256: str
    # Disclaimer
    disclaimer: str
    schema_version: str = "1.4"


def build_score_tensor(
    coverage_fraction: float,
    pass_rate: float,
    fragile_packages: int,
    total_packages: int,
    previous_ev: Optional[float],
    volatility_cap: float = 0.20,
) -> ScoreTensor:
    """
    Build a sealed, immutable ScoreTensor in a single construction call.

    All fields — including seal_sha256 — are computed here before the
    dataclass is instantiated. No post-construction mutation is possible.

    Precondition (CAL FTT-CAL-05):
      coverage_fraction in [0.0, 1.0]
      pass_rate in [0.0, 1.0]
      fragile_packages >= 0 and <= total_packages
      volatility_cap in (0, 1]

    Postcondition:
      result.seal_sha256 is a 64-char hex string (never None).
      result.ev in [0.0, 1.0].

    FA praxis:
      speech_act: ASSERTIVE — computes and returns a fact about the run.
      computability_class: FINITE — O(1) arithmetic + O(1) SHA-256.
      abstraction_bargain: callers receive a sealed, immutable tensor.
        The price: to update any field, a new tensor must be built.
    """
    require(0.0 <= coverage_fraction <= 1.0, f"coverage_fraction must be in [0, 1], got {coverage_fraction}")
    require(0.0 <= pass_rate <= 1.0, f"pass_rate must be in [0, 1], got {pass_rate}")
    require(fragile_packages >= 0, f"fragile_packages must be >= 0, got {fragile_packages}")
    require(total_packages >= fragile_packages,
            f"total_packages ({total_packages}) must be >= fragile_packages ({fragile_packages})")
    require(0.0 < volatility_cap <= 1.0, f"volatility_cap must be in (0, 1], got {volatility_cap}")

    # Red-team R-F1: previous_ev normally comes from a manifest file on disk, i.e. attacker-writable
    # input. NaN / inf / out-of-range values would otherwise steer the volatility cap and could
    # INFLATE EV (previous_ev=99 pulled a computed 0.8 up to 1.0). Invalid history is ignored.
    if previous_ev is not None and not (
        isinstance(previous_ev, (int, float)) and not isinstance(previous_ev, bool)
        and 0.0 <= previous_ev <= 1.0
    ):
        previous_ev = None

    # EV: equal-weight average — design choice declared
    ev_weight_rationale = (
        "EV = (coverage_fraction + pass_rate) / 2.0. "
        "Equal weighting is a design choice made under data scarcity: "
        "no empirical calibration data exists to justify differential weights. "
        "This choice is [R] Reasoned — it will be revisited when FCL data "
        "is available. Per FSVE Principle 3 (Scores Are Claims), this "
        "assumption is declared, not hidden."
    )
    ev = round((coverage_fraction + pass_rate) / 2.0, 4)

    # Fragility axis
    f_x = round(fragile_packages / total_packages, 4) if total_packages > 0 else 0.0
    r_s = round(1.0 - f_x, 4)

    # Temporal momentum
    t_m = round(ev - previous_ev, 4) if previous_ev is not None else 0.0

    # FMIA-G17 Volatility Inhibition
    fmia_status: FmiaStatus = "OK"
    volatility_cap_applied = False
    if previous_ev is not None and abs(t_m) > volatility_cap:
        fmia_status = "G17_VOLATILITY_INHIBITION_FIRED"
        direction = 1.0 if t_m > 0 else -1.0
        ev = round(max(0.0, min(1.0, previous_ev + direction * volatility_cap)), 4)
        volatility_cap_applied = True

    # Validity
    if ev >= 0.70:
        validity_status: ValidityStatus = "VALID"
    elif ev >= 0.40:
        validity_status = "DEGRADED"
    else:
        validity_status = "SUSPENDED"

    ts = datetime.now(tz=timezone.utc).isoformat()
    disclaimer = (
        "MVS Basic ScoreTensor — 4 of 13 FSVE v4.3 axes. "
        "Do not treat as equivalent to a full FSVE run."
    )

    # Build payload for seal — all fields included
    payload = {
        "fsve_version": "4.3", "mvs_tier": "BASIC", "run_timestamp": ts,
        "ev": ev, "t_m": t_m, "f_x": f_x, "r_s": r_s,
        "coverage_fraction": coverage_fraction, "pass_rate": pass_rate,
        "fragile_packages": fragile_packages, "total_packages": total_packages,
        "validity_status": validity_status, "fmia_status": fmia_status,
        "volatility_cap_applied": volatility_cap_applied,
        "ev_weight_rationale": ev_weight_rationale, "disclaimer": disclaimer,
    }
    canonical = json.dumps(payload, sort_keys=True)
    seal = hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    return ScoreTensor(
        fsve_version="4.3",
        mvs_tier="BASIC",
        run_timestamp=ts,
        ev=ev, t_m=t_m, f_x=f_x, r_s=r_s,
        coverage_fraction=coverage_fraction,
        pass_rate=pass_rate,
        fragile_packages=fragile_packages,
        total_packages=total_packages,
        validity_status=validity_status,
        fmia_status=fmia_status,
        volatility_cap_applied=volatility_cap_applied,
        ev_weight_rationale=ev_weight_rationale,
        seal_sha256=seal,
        disclaimer=disclaimer,
    )


def load_previous_ev(manifest_path: Path) -> Optional[float]:
    """
    Load previous run's EV from a compliance_manifest.json at an explicit path.

    v1.4 fix: accepts explicit path rather than guessing cwd. This resolves
    the T_m silent failure when amplify is called from a different working
    directory than where the manifest was written.

    Returns None if manifest is absent, malformed, or fsve_score is missing.

    FA praxis:
      speech_act: ASSERTIVE — reads and returns a fact from the filesystem.
      computability_class: IO-BOUND, terminates in O(1) file read.
      abstraction_bargain: callers receive Optional[float]; they do not
        need to parse the manifest schema.
    """
    if not manifest_path.exists():
        return None
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        fsve = data.get("fsve_score")
        if isinstance(fsve, dict):
            ev = fsve.get("ev")
            if isinstance(ev, (int, float)) and not isinstance(ev, bool) and 0.0 <= ev <= 1.0:
                return float(ev)
    except Exception:
        pass
    return None


# Keep old name for any v1.3 call sites — delegates to new implementation
def compute_score_tensor(
    coverage_fraction: float,
    pass_rate: float,
    fragile_packages: int,
    total_packages: int,
    previous_ev: Optional[float],
    volatility_cap: float = 0.20,
) -> ScoreTensor:
    """Backwards-compatible alias for build_score_tensor()."""
    return build_score_tensor(
        coverage_fraction, pass_rate, fragile_packages,
        total_packages, previous_ev, volatility_cap,
    )
