"""Typed errors of the sandbox subpackage (AION_SANDBOX design Part 3 section 3.5, Part 2 section 2.9).

Every failure is a SandboxError with a stable ``code``. Nothing here is ever swallowed: the audit chain
records the code, and callers see the same code (fail closed, no silent substitution)."""


class SandboxError(Exception):
    """Base class. ``code`` is the stable, documented identifier (the class name)."""

    @property
    def code(self) -> str:
        return type(self).__name__


# profile validation (V-1 .. V-12)
class ProfileError(SandboxError): ...
class UnknownSchema(ProfileError): ...          # V-1
class MissingField(ProfileError): ...           # V-2
class DuplicateProfile(ProfileError): ...       # V-3
class ConsumerMismatch(ProfileError): ...       # V-4
class CapabilityUnavailable(ProfileError): ...  # V-5
class BackendContradiction(ProfileError): ...   # V-6
class PathEscape(ProfileError): ...             # V-7
class NetworkContradiction(ProfileError): ...   # V-8
class ResourceLimitInvalid(ProfileError): ...   # V-9
class ExtendsNotFound(ProfileError): ...        # V-10
class ExtendsCycle(ProfileError): ...           # V-10
class ExtendsDepthExceeded(ProfileError): ...   # V-10
class DenyGrantConflict(ProfileError): ...      # V-11
class AuditBudgetExceeded(ProfileError): ...    # V-12
class ProfileFormatError(ProfileError): ...     # not valid YAML/JSON, anchors/aliases/merge keys, wrong types


# registry / selection / admission
class ProfileNotFound(SandboxError): ...
class BackendUnavailable(SandboxError): ...
class ResourcePressure(SandboxError): ...
class ShuttingDown(SandboxError): ...

# enforcement lifecycle
class ApplyError(SandboxError): ...
class SpawnError(SandboxError): ...
class DestroyError(SandboxError): ...
class SandboxDestroyed(SandboxError): ...
class InvalidState(SandboxError): ...

# audit chain
class AuditError(SandboxError): ...
class EventSchemaError(AuditError): ...
class CanonicalError(AuditError): ...
class ChainHalted(AuditError): ...      # a break was detected; the operator must resolve it (Part 4 section 4.9)
class ChainWriteError(AuditError): ...  # disk full etc. (F-8): the invocation fails closed

# integration
class IncompatibleSandboxVersion(SandboxError): ...
