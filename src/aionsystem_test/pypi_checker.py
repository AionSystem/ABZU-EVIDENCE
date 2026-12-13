"""
pypi_checker.py — PyPI freshness gate with temporal decay and counterfactual resilience.

Version: 1.4.0
Frameworks applied:
  CAL v0.3:
    FTT-CAL-07 — Global State Invariant: module-level mutable cache now protected by
      threading.Lock. Invariant: _cache is only mutated while _cache_lock is held.
      Invariant name: CACHE_ISOLATION_INVARIANT.
    FTT-ECI-01 — Error detection: all network failures return a typed FreshnessResult
      rather than silently returning None.
    FTT-CAL-05 — Assertion contract: is_fresh() precondition declared below.

  FA v4.0:
    FTT-11 (Speech Act): get_freshness() is ASSERTIVE — it reports a fact about the
      world (the package's last release date) bounded by network reachability.
    FTT-13 (Computability): IO-bound operation. Terminates iff the network call
      returns within `timeout` seconds. Lipschitz bound: one network call per package
      per cache_ttl window.
    FTT-14 (Abstraction Bargain): This module abstracts the PyPI JSON API into a
      FreshnessResult value. The bargain: callers trade direct network access for a
      cached, typed result. The price: results may be up to cache_ttl seconds stale.

  FSVE v4.3:
    Fragility axis (F_x): if the PyPI API is unreachable, FreshnessResult.fragile = True.
      The consuming layer (magnify) maps fragile=True to a declared fragility mode
      (STRICT / CONDITIONAL / PERMISSIVE) rather than silently allowing through.
    Temporal decay: freshness_score() returns a float in [0, 1] — not a binary.
      Score = 1.0 at age = 0, decays linearly to 0.0 at age = max_package_age_days.
      This feeds FSVE's T_m (Temporal Momentum) axis in the manifest ScoreTensor.
"""

import logging
import threading
import time
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

import requests

from ._validation import require

logger = logging.getLogger(__name__)

PYPI_JSON_URL = "https://pypi.org/pypi/{}/json"

# ── CACHE_ISOLATION_INVARIANT: _cache is only mutated while _cache_lock is held ──
_cache: dict[str, dict] = {}
_cache_lock = threading.Lock()


@dataclass(frozen=True)
class FreshnessResult:
    """
    Typed result from the PyPI freshness gate.

    Fields:
      package_name  : the queried package name
      last_release  : datetime of latest release, or None if unknown
      age_days      : days since last release, or None
      freshness_score: float in [0,1] — 1.0 = brand new, 0.0 = at or beyond max_age
      fresh         : True iff freshness_score > 0.0
      fragile       : True iff the result was produced without a live network call
                      (cache miss + network failure). FSVE F_x signal.
      error         : error description if fragile=True
    """
    package_name: str
    last_release: Optional[datetime]
    age_days: Optional[int]
    freshness_score: float     # [0, 1] — continuous, not binary
    fresh: bool
    fragile: bool              # FSVE F_x signal
    error: Optional[str] = None


def _fetch_last_release(package_name: str, timeout: int = 5) -> Optional[datetime]:
    """
    Fetch the last release date from PyPI JSON API.

    CAL FTT-CAL-02 (loop invariant): no loops in this function.
    CAL FTT-2 (Machine's Eye): both success and failure paths explicitly handled.
    Returns None on any failure — caller handles fragility.
    """
    url = PYPI_JSON_URL.format(package_name)
    try:
        resp = requests.get(url, timeout=timeout)
        if resp.status_code != 200:
            return None
        data = resp.json()
        latest_version: Optional[str] = data.get("info", {}).get("version")
        if not latest_version:
            return None
        releases: dict = data.get("releases", {})
        version_files = releases.get(latest_version, [])
        if not version_files:
            return None
        upload_time_str: Optional[str] = version_files[0].get("upload_time")
        if not upload_time_str:
            return None
        return datetime.fromisoformat(upload_time_str.replace("Z", "+00:00"))
    except Exception:
        return None


def get_freshness(
    package_name: str,
    max_package_age_days: int = 365,
    cache_ttl: int = 86400,
    timeout: int = 5,
) -> FreshnessResult:
    """
    Return a FreshnessResult for a PyPI package.

    Precondition (CAL FTT-CAL-05):
      package_name is a non-empty string.
      max_package_age_days > 0.
      cache_ttl > 0.

    Postcondition:
      result.freshness_score in [0.0, 1.0]
      if result.fragile: result.fresh is False unless PERMISSIVE mode is set by caller

    FA praxis:
      speech_act: ASSERTIVE — reports package age as fact bounded by network availability
      computability_class: IO-BOUND, terminates in O(1) network calls, bounded by timeout
    """
    require(package_name, "package_name must be non-empty")
    require(max_package_age_days > 0, "max_package_age_days must be positive")
    require(cache_ttl > 0, "cache_ttl must be positive")

    now = time.time()

    # ── Check cache (CACHE_ISOLATION_INVARIANT: acquire lock before read/write) ──
    with _cache_lock:
        cached = _cache.get(package_name)
        if cached and (now - cached["ts"]) < cache_ttl:
            date: Optional[datetime] = cached["date"]
            fragile: bool = cached.get("fragile", False)
            error: Optional[str] = cached.get("error")
        else:
            date = _fetch_last_release(package_name, timeout=timeout)
            fragile = date is None
            error = "PyPI API unreachable or package not found" if fragile else None
            # Survivability: only successful lookups are cached. A transient network
            # failure must not poison the cache for the whole TTL (default 24h).
            if not fragile:
                _cache[package_name] = {"ts": now, "date": date, "fragile": fragile, "error": error}

    if date is None:
        logger.warning("PyPI package %s unreachable or not found; marking fragile", package_name)
        return FreshnessResult(
            package_name=package_name,
            last_release=None,
            age_days=None,
            freshness_score=0.0,
            fresh=False,
            fragile=True,
            error=error,
        )

    # ── Temporal decay model (FSVE v4.3 T_m axis input) ──────────────────────
    # Score degrades linearly from 1.0 (age=0) to 0.0 (age=max_package_age_days)
    # Scores below 0.0 are clamped to 0.0 (package is past declared age ceiling).
    tz = date.tzinfo
    age_days = (datetime.now(tz=tz) - date).days
    raw_score = 1.0 - (age_days / max_package_age_days)
    freshness_score = max(0.0, min(1.0, raw_score))
    fresh = freshness_score > 0.0

    return FreshnessResult(
        package_name=package_name,
        last_release=date,
        age_days=age_days,
        freshness_score=freshness_score,
        fresh=fresh,
        fragile=False,
    )


def is_recent(package_name: str, max_days: int = 365, cache_ttl: int = 86400) -> bool:
    """
    Backwards-compatible binary freshness check for v1.2 call sites.
    Returns True only if freshness_score > 0.0 and not fragile.
    """
    result = get_freshness(package_name, max_package_age_days=max_days, cache_ttl=cache_ttl)
    return result.fresh and not result.fragile
