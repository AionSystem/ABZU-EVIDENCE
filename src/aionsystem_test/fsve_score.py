"""
fsve_score.py — FSVE v4.3 lightweight ScoreTensor for aionsystem-test runs.

Version: 1.3.0
Applies FSVE v4.3 §0-A (Practitioner Quick Start) at MVS Tier: BASIC.
Computes a 4-axis epistemic state vector for each amplify run.

Axes computed here (subset of full v4.3 13-axis system):

  EV (Epistemic Validity): composite of Coverage and Consistency axes.
    Coverage (C): composite_testable_fraction from CCP / Coverage Cartography.
    Consistency (K): pass_rate from pytest calibration loop.

  T_m (Temporal Momentum): delta between this run's EV and the previous
    run's EV. Large positive delta = suspicious rapid improvement.
    FMIA-G17 (Volatility Inhibition) fires if |T_m| > config.fsve_tm_volatility_cap.

  F_x (Fragility Axis): 1.0 if PyPI gate ran in CONDITIONAL mode (any
    fragile result), 0.5 if STRICT mode with all results fresh, 0.0 if all
    results confirmed fresh with no fragility events.

  R_s (Resilience Score): 1.0 - F_x. A package set with no fragile checks
    scores R_s = 1.0 (highest resilience).

Validity Status:
  EV >= 0.70 → VALID
  EV in [0.40, 0.70) → DEGRADED
  EV < 0.40 → SUSPENDED

FSVE Principle 4 (Invalidatability): this engine CAN produce SUSPENDED.
FSVE Principle 2 (Uncertainty Conserved): fragile PyPI results are never
  silently promoted to fresh. They appear in F_x.

FA praxis:
  FTT-11: compute_score_tensor is ASSERTIVE — it reports a fact about the run.
  FTT-13: FINITE — no loops, O(1) arithmetic.
  FTT-14: callers receive a ScoreTensor dict, not raw floats.
    The bargain: callers trade raw metric access for a sealed, version-tagged snapshot.
    The price: axes are a subset of full FSVE v4.3 — consumers must not treat this
    as equivalent to a complete FSVE run with all 13 axes.
"""

import hashlib
import json
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Literal, Optional


ValidityStatus = Literal["VALID", "DEGRADED", "SUSPENDED"]
FmiaStatus = Literal["OK", "G17_VOLATILITY_INHIBITION_FIRED"]


@dataclass
class ScoreTensor:
    """
    FSVE v4.3 MVS Basic ScoreTensor for an amplify run.
    Immutable after sealing (seal_sha256 set).
    """
    fsve_version: str = "4.3"
    mvs_tier: str = "BASIC"
    run_timestamp: str = ""

    # Axes
    ev: float = 0.0              # Epistemic Validity [0,1]
    t_m: float = 0.0             # Temporal Momentum (signed, bounded by volatility_cap)
    f_x: float = 0.0             # Fragility Axis [0,1]; 1.0 = maximum fragility
    r_s: float = 0.0             # Resilience Score = 1.0 - f_x

    # Inputs
    coverage_fraction: float = 0.0    # composite_testable_fraction from CCP
    pass_rate: float = 0.0            # pytest pass rate
    fragile_packages: int = 0         # count of fragile PyPI results
    total_packages: int = 0           # total packages checked

    # Derived
    validity_status: ValidityStatus = "SUSPENDED"
    fmia_status: FmiaStatus = "OK"
    volatility_cap_applied: bool = False

    # Seal
    seal_sha256: Optional[str] = None

    # Disclaimer
    disclaimer: str = (
        "This is an MVS Basic ScoreTensor — a subset of FSVE v4.3. "
        "It covers 4 of 13 axes. Do not treat as equivalent to a full FSVE run."
    )


def compute_score_tensor(
    coverage_fraction: float,
    pass_rate: float,
    fragile_packages: int,
    total_packages: int,
    previous_ev: Optional[float],
    volatility_cap: float = 0.20,
) -> ScoreTensor:
    """
    Compute a sealed ScoreTensor for one amplify run.

    Precondition (CAL FTT-CAL-05):
      coverage_fraction in [0.0, 1.0]
      pass_rate in [0.0, 1.0]
      fragile_packages >= 0
      total_packages >= fragile_packages
      volatility_cap in (0, 1]

    Postcondition:
      result.ev in [0.0, 1.0]
      result.f_x in [0.0, 1.0]
      result.r_s == 1.0 - result.f_x
      result.seal_sha256 is a 64-character hex string
    """
    assert 0.0 <= coverage_fraction <= 1.0, "coverage_fraction out of range"
    assert 0.0 <= pass_rate <= 1.0, "pass_rate out of range"
    assert fragile_packages >= 0
    assert total_packages >= fragile_packages
    assert 0.0 < volatility_cap <= 1.0

    # ── EV computation: equal-weight average of Coverage and Consistency ──────
    ev = round((coverage_fraction + pass_rate) / 2.0, 4)

    # ── Fragility Axis ────────────────────────────────────────────────────────
    if total_packages == 0:
        f_x = 0.0  # no packages checked = no fragility signal
    else:
        f_x = round(fragile_packages / total_packages, 4)
    r_s = round(1.0 - f_x, 4)

    # ── Temporal Momentum ─────────────────────────────────────────────────────
    if previous_ev is None:
        t_m = 0.0  # first run — no momentum
    else:
        t_m = round(ev - previous_ev, 4)

    # ── FMIA-G17 Volatility Inhibition ────────────────────────────────────────
    fmia_status: FmiaStatus = "OK"
    volatility_cap_applied = False
    if previous_ev is not None and abs(t_m) > volatility_cap:
        fmia_status = "G17_VOLATILITY_INHIBITION_FIRED"
        # Cap EV at previous_ev + volatility_cap (or - for negative momentum)
        direction = 1.0 if t_m > 0 else -1.0
        ev = round(previous_ev + direction * volatility_cap, 4)
        ev = max(0.0, min(1.0, ev))
        volatility_cap_applied = True

    # ── Validity status ───────────────────────────────────────────────────────
    if ev >= 0.70:
        validity_status: ValidityStatus = "VALID"
    elif ev >= 0.40:
        validity_status = "DEGRADED"
    else:
        validity_status = "SUSPENDED"

    ts = datetime.now(tz=timezone.utc).isoformat()

    tensor = ScoreTensor(
        run_timestamp=ts,
        ev=ev,
        t_m=t_m,
        f_x=f_x,
        r_s=r_s,
        coverage_fraction=coverage_fraction,
        pass_rate=pass_rate,
        fragile_packages=fragile_packages,
        total_packages=total_packages,
        validity_status=validity_status,
        fmia_status=fmia_status,
        volatility_cap_applied=volatility_cap_applied,
    )

    # ── Seal ──────────────────────────────────────────────────────────────────
    payload = {k: v for k, v in asdict(tensor).items() if k != "seal_sha256"}
    canonical = json.dumps(payload, sort_keys=True, default=str)
    seal = hashlib.sha256(canonical.encode()).hexdigest()
    tensor.seal_sha256 = seal

    return tensor
