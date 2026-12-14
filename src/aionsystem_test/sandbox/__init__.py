"""aionsystem_test.sandbox - a Python port of the AION_SANDBOX design, scoped to this repository.

Declarative profiles (V-1..V-12), a fail-closed lifecycle, two backends (container = kernel-enforced,
process = software-only), a concurrency manager with priority tiers, and a tamper-evident hash-chained
audit log. See frameworks/sandbox/README.md for the design, the deviations, and the discrepancies."""
from .audit import AuditChain, Verdict
from .concurrency import Ceilings, ConcurrencyManager, Priority
from .errors import *            # noqa: F401,F403 - the typed errors are the public failure vocabulary
from .profile import Profile, load_text, validate
from .sandbox import Runtime, RunResult, Sandbox, State
from .version import SANDBOX_API_VERSION, __version__, require_api

__all__ = ["AuditChain", "Verdict", "Ceilings", "ConcurrencyManager", "Priority", "Profile", "load_text", "validate",
           "Runtime", "RunResult", "Sandbox", "State", "SANDBOX_API_VERSION", "__version__", "require_api"]
