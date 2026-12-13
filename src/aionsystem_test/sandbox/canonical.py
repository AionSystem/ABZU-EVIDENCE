"""Canonical serialization (AION_SANDBOX Part 4 section 4.5): same value -> same bytes, on every platform.

Rules: UTF-8, no BOM; keys sorted by code point (equals UTF-8 byte order); no whitespace; only strings,
integers, booleans, null, lists and string-keyed objects (floats are REJECTED: events carry timestamps as
strings and durations as integer milliseconds); no NaN; lone surrogates rejected. Pure stdlib, so the
verifier needs nothing but this file and hashlib."""
import hashlib
import json

from .errors import CanonicalError

MAX_DEPTH = 32


def _check(value, depth: int) -> None:
    if depth > MAX_DEPTH:
        raise CanonicalError("nesting deeper than %d" % MAX_DEPTH)
    if value is None or isinstance(value, (bool, str)):
        if isinstance(value, str):
            try:
                value.encode("utf-8")
            except UnicodeEncodeError as e:
                raise CanonicalError("string is not valid UTF-8 (lone surrogate)") from e
        return
    if isinstance(value, int):
        return
    if isinstance(value, float):
        raise CanonicalError("floats are not allowed in canonical records")
    if isinstance(value, (list, tuple)):
        for v in value:
            _check(v, depth + 1)
        return
    if isinstance(value, dict):
        for k, v in value.items():
            if not isinstance(k, str):
                raise CanonicalError("object keys must be strings")
            _check(k, depth + 1)
            _check(v, depth + 1)
        return
    raise CanonicalError(f"unsupported type {type(value).__name__}")


def canonical_serialize(value) -> bytes:
    _check(value, 0)
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def hash_of(value) -> str:
    return sha256_hex(canonical_serialize(value))
