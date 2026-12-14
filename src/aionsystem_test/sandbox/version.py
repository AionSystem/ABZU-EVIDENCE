"""Version handshake (AION_SANDBOX Part 6 section 6.5): API, profile schema, core/backend API."""
from .errors import IncompatibleSandboxVersion

__version__ = "0.1.0"
SANDBOX_API_VERSION = "1.0"
SUPPORTED_SCHEMAS = frozenset({"1.0"})
AUDIT_SCHEMA = "audit-1.0"
GENESIS_SCHEMA = "audit-genesis-1.0"
SEAL_SCHEMA = "audit-seal-1.0"
BACKEND_API_VERSION = "1.0"


def _major_minor(v: str) -> tuple:
    parts = str(v).split(".")
    if len(parts) < 2 or not all(p.isdigit() for p in parts[:2]):
        raise IncompatibleSandboxVersion(f"not a MAJOR.MINOR version: {v!r}")
    return int(parts[0]), int(parts[1])


def require_api(required: str, provided: str = SANDBOX_API_VERSION) -> None:
    """Adapter handshake: same MAJOR, and the provider's MINOR is at least the required MINOR."""
    rmaj, rmin = _major_minor(required)
    pmaj, pmin = _major_minor(provided)
    if rmaj != pmaj or pmin < rmin:
        raise IncompatibleSandboxVersion(f"adapter requires sandbox API {required}, installed {provided}")
