"""
pypi_checker.py — PyPI freshness gate with temporal decay and counterfactual resilience.

Version: 0.1.1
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
import os
import re
import threading
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional

import requests

from ._validation import require

logger = logging.getLogger(__name__)

PYPI_JSON_URL = "https://pypi.org/pypi/{}/json"

# PEP 508 distribution-name grammar, bounded. Red-team R-M1: package names arrive from an LLM and
# end up in a URL and in a ``pip install`` argv, so anything that is not a plain name
# (options like ``--index-url``, paths, URLs, ``name==1``, whitespace, control chars) is refused.
_PACKAGE_NAME_RE = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9._-]{0,98}[A-Za-z0-9])?")


def is_valid_package_name(name: object) -> bool:
    """True iff *name* is a plain PEP 508 distribution name of at most 100 characters."""
    return isinstance(name, str) and _PACKAGE_NAME_RE.fullmatch(name) is not None

# Provenance side channel (task T4): the same PyPI answer that gives the last release date also gives the
# FIRST upload and the number of releases. `_fetch_release` stores them here so a package costs one request.
_info_cache: dict = {}
_info_lock = threading.Lock()


def get_provenance_info(package_name: str) -> Optional[dict]:
    """{first_release, release_count, fetched_at} recorded by the last successful lookup, or None."""
    with _info_lock:
        return _info_cache.get(package_name)


def _record_info(package_name: str, data: dict) -> None:
    firsts, count = [], 0
    for files in (data.get("releases") or {}).values():
        if not isinstance(files, list) or not files:
            continue
        count += 1
        for f in files:
            try:
                firsts.append(datetime.fromisoformat(f["upload_time"].replace("Z", "+00:00")))
            except Exception:
                continue
    if not firsts:
        return
    first = min(f if f.tzinfo else f.replace(tzinfo=timezone.utc) for f in firsts)
    with _info_lock:
        _info_cache[package_name] = {"first_release": first, "release_count": count,
                                     "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
        while len(_info_cache) > 4096:
            _info_cache.pop(next(iter(_info_cache)))


# ── CACHE_ISOLATION_INVARIANT: _cache is only mutated while _cache_lock is held ──
_cache: dict[str, dict] = {}
_cache_lock = threading.Lock()
_key_locks: dict[str, threading.Lock] = {}   # per-package fetch locks; the dict itself is guarded by _cache_lock
MAX_CACHE_ENTRIES = 1024                      # bound memory across many distinct package names


def _evict_if_needed() -> None:
    """Drop the oldest entries beyond MAX_CACHE_ENTRIES. Caller must hold _cache_lock."""
    while len(_cache) > MAX_CACHE_ENTRIES:
        oldest = min(_cache, key=lambda k: _cache[k]["ts"])
        del _cache[oldest]
        _key_locks.pop(oldest, None)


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


def _fetch_release(package_name: str, timeout: int = 5) -> tuple:
    """
    Fetch the last release date from the PyPI JSON API.

    Returns ``(datetime, None)`` on success or ``(None, reason)`` on failure, where *reason*
    distinguishes timeout / network error / HTTP status / malformed response.

    CAL FTT-2 (Machine's Eye): every path is handled; nothing raises.
    """
    url = os.environ.get("ABZU_PYPI_JSON_URL", PYPI_JSON_URL).format(package_name)
    try:
        resp = requests.get(url, timeout=timeout)
    except requests.exceptions.Timeout:
        return None, f"timeout after {timeout}s contacting PyPI"
    except requests.exceptions.RequestException as e:
        return None, f"network error contacting PyPI: {type(e).__name__}"
    except Exception as e:  # pragma: no cover - defensive
        return None, f"unexpected error contacting PyPI: {type(e).__name__}"
    if resp.status_code == 404:
        return None, f"package '{package_name}' not found on PyPI (HTTP 404)"
    if resp.status_code != 200:
        return None, f"PyPI returned HTTP {resp.status_code}"
    try:
        data = resp.json()
        latest_version = data["info"]["version"]
        upload = data["releases"][latest_version][0]["upload_time"]
        last = datetime.fromisoformat(upload.replace("Z", "+00:00"))
        _record_info(package_name, data)
        return last, None
    except Exception:
        return None, "malformed PyPI response (no usable release date)"


def _fetch_last_release(package_name: str, timeout: int = 5) -> Optional[datetime]:
    """Backwards-compatible wrapper: the release date, or None on any failure."""
    return _fetch_release(package_name, timeout)[0]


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
    require(is_valid_package_name(package_name), f"invalid package name: {package_name!r}")
    require(max_package_age_days > 0, "max_package_age_days must be positive")
    require(cache_ttl > 0, "cache_ttl must be positive")

    now = time.time()

    # ── Cache lookup (CACHE_ISOLATION_INVARIANT: _cache only touched under _cache_lock) ──
    def lookup():
        entry = _cache.get(package_name)
        return entry if entry and (time.time() - entry["ts"]) < cache_ttl else None

    with _cache_lock:
        cached = lookup()
        key_lock = _key_locks.setdefault(package_name, threading.Lock())

    if cached is None:
        # Per-package lock: concurrent callers for the SAME package wait for one fetch,
        # while lookups of OTHER packages proceed in parallel (the network call is not
        # made while holding the global cache lock).
        with key_lock:
            with _cache_lock:
                cached = lookup()
            if cached is None:
                fetched, reason = _fetch_release(package_name, timeout=timeout)
                if fetched is not None:
                    cached = {"ts": time.time(), "date": fetched, "fragile": False, "error": None}
                    with _cache_lock:
                        _cache[package_name] = cached
                        _evict_if_needed()
                else:
                    # Survivability: failures are never cached; the next call retries the network.
                    cached = {"ts": time.time(), "date": None, "fragile": True, "error": reason}

    date: Optional[datetime] = cached["date"]
    error: Optional[str] = cached["error"]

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
