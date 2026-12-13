AION_SANDBOX — STRUCTURAL GRAMMAR READ AND DESIGN
PART 2 OF 7 — ARCHITECTURE
2.0 What Part 2 Does
Part 1 produced the structural read. Part 2 produces the architecture that the read supports. Architecture here means: the layered component model, the language split, the backend abstraction, the profile registry, the concurrency manager, the audit engine, and the integration-adapter surface. It does not produce the policy schema (Part 3), the audit event format (Part 4), the lifecycle procedures (Part 5), the integration contract (Part 6), or the honest state (Part 7). Each has its own part.

Bound (Separating) is the load-bearing primitive (§1.4). Every architectural decision in this part is tested against one question: does it strengthen, weaken, or leave unchanged the boundary? A decision that weakens the boundary is rejected, not negotiated.

2.1 The Four Layers
The sandbox is four layers stacked. Each layer has one job. A layer may not perform the job of a layer above or below it.

Layer 1 — Kernel. The host OS kernel. AppContainer, Job Objects, WSL2 (Landlock, seccomp, namespaces, cgroups). Not written by this project. Declared as a dependency, not as a component. [D] Rung 4.

Layer 2 — Core. The Rust binary. It is the only code that calls the kernel primitives. It exposes a small, stable interface to Layer 3. Its job: apply the enforcement, or fail. No policy decisions. No file parsing. No orchestration. If it cannot apply the enforcement, it returns an error and does nothing. [R] Rung 3 — architectural, from the fail-closed rule.

Layer 3 — Orchestration. The Python package. It is the only code that reads profiles, resolves backend selection, manages concurrent sandboxes, writes the audit chain, and exposes the consumer-facing API. Its job: decide what to enforce, invoke the core, record what happened. No kernel calls. No raw FFI. [R] Rung 3.

Layer 4 — Adapters. One thin module per consumer (Reader, training, AI). Each adapter translates the consumer's request into an orchestration call. Its job: map a consumer's language to the sandbox's language. No enforcement. No policy decisions. [R] Rung 3.

The four layers are strict: Layer N may only call Layer N−1. No layer skips. No layer reaches up. This is the Sandbox's own Bound at the architectural level — a Separating boundary between each layer. [D] Rung 4.

text
┌───────────────────────────────────────────────────────────┐
│  Layer 4 — Adapters    Reader │ Training │ AI             │
├───────────────────────────────────────────────────────────┤
│  Layer 3 — Orchestration    Python package                 │
│    • profile registry   • concurrency manager              │
│    • backend selection  • audit chain writer               │
│    • consumer API       • lifecycle manager                │
├───────────────────────────────────────────────────────────┤
│  Layer 2 — Core    Rust binary (aionsandbox-core)          │
│    • backend trait   • enforcement appliers                │
│    • error model     • FFI (Win32, libc)                   │
├───────────────────────────────────────────────────────────┤
│  Layer 1 — Kernel    AppContainer · Job Objects            │
│                      WSL2 (Landlock · seccomp · …)         │
└───────────────────────────────────────────────────────────┘
2.2 The Language Split — Reinforced
The split from the SG question (§2 of that block, folded from the approved direction):

Rust core (aionsandbox-core) — the enforcement binary. Responsibilities:

Call Win32 FFI: CreateJobObjectW, SetInformationJobObject, AssignProcessToJobObject, CreateAppContainerProfile, DeriveAppContainerSidFromAppContainerName, SetEntriesInAcl, CreateProcessAsUserInSandbox.

Call WSL2 backends through wsl.exe execution wrappers: unshare, landlock_restrict_self via a Rust-side landlock crate, seccomp via a precompiled BPF policy.

Emit an error if any call fails. Emit a structured error that Layer 3 can record in the audit chain.

No profile parsing. No file reading. No logging. No network. No RPC server.

Python orchestration (aionsandbox) — the policy and lifecycle layer. Responsibilities:

Load and validate profiles (YAML).

Select the backend per profile (§2.4).

Manage the concurrency ceiling and queue (§2.5).

Write the audit chain (§2.6).

Expose the consumer API (§2.7).

Emit adapters (§2.8).

No kernel calls. No FFI. No direct process spawning that bypasses the core.

Interface between them. Two options; the design chooses one and declares the alternative.

Option A — PyO3 bindings. The Rust core compiles into a Python extension module (aionsandbox_core.so / .pyd). Python imports it, calls functions. No subprocess. Lowest latency. Requires Rust toolchain at build time.

Option B — Subprocess CLI. The Rust core compiles to a standalone binary (aionsandbox-core.exe). Python invokes it via subprocess. The interface is JSON on stdin/stdout. No Rust toolchain required at Python runtime. Highest portability.

Design choice: Option A primary, Option B fallback. PyO3 is the primary path because it eliminates the subprocess round-trip and keeps the enforcement and orchestration in one address space (the boundary is enforced by the kernel, not by an IPC channel). Option B is available if the Rust toolchain is unavailable — the core still runs as a subprocess, the enforcement is identical, and only the latency differs. The choice is declared in the sandbox's build configuration, not per invocation. [S] Rung 2 — the choice is the architect's; the fallback is declared, not silently degraded.

What this buys. The core fails at compile time if the FFI is misused. The Python layer evolves with the consumer requirements. The interpreter is not in the enforcement path. If the Python layer has a bug, the boundary still holds — the core either applied the enforcement or it did not. The audit chain records which. [R] Rung 3.

What it costs. A Rust build step. A vendored dependency (rappct or sandboxrs-windows) that must be tracked for upstream CVEs. A split debugging surface (a Rust core error and a Python orchestration error look different). All three are accepted costs. [R] Rung 3.

2.3 Backend Abstraction
The core exposes a backend trait — one interface, two implementations.

text
trait SandboxBackend {
    fn probe(&self) -> BackendAvailability;
    fn apply(&self, profile: &ResolvedProfile) -> Result<AppliedSandbox, ApplyError>;
    fn spawn(&self, applied: &AppliedSandbox, cmd: &Command) -> Result<Child, SpawnError>;
    fn destroy(&self, applied: AppliedSandbox) -> Result<(), DestroyError>;
}
Two implementations:

WindowsBackend (Path A). Uses AppContainer + Job Objects. Always available on Windows 10. The probe returns Available unconditionally — the primitives are kernel features since Windows 8. [D] Rung 4.

WslBackend (Path B). Uses WSL2's Linux kernel primitives. The probe returns Available | Unavailable { reason } | Degraded { available_layers }. Checks:

WSL2 installed (wsl --status).

Kernel version inside WSL (Landlock requires 5.13+; the WSL2 kernel is currently 5.15+, satisfies).

Landlock ABI exposed (/sys/kernel/security/lsm contains landlock).

seccomp available (present on all WSL2 kernels).

If any check fails, the backend reports Unavailable and the orchestration refuses to apply any profile that requires it. If some checks pass, the backend reports Degraded with the specific missing layers and the orchestration refuses only the profiles that require the missing layers. [D] Rung 4 — the probe design is grounded in the WSL2 kernel's documented capabilities.

No third backend in v0.1. Windows Sandbox (Path C) is not implemented as a backend. It is documented as a manual forensic fallback: if a catastrophic-risk read requires a separate-kernel boundary, the operator runs Windows Sandbox manually, outside the sandbox's automated path. This keeps the sandbox's automated surface small. Path C as a backend is deferred to v0.2. [S] Rung 2 — the deferral is the design's choice.

2.4 Backend Selection Logic
The orchestration selects the backend per profile. The rule is deterministic and declared.

text
def select_backend(profile, available_backends):
    required = profile.required_capabilities   # e.g. ["syscall_filter", "path_rules"]
    if not required:
        return WindowsBackend   # default: fastest, always available
    for backend in [WindowsBackend, WslBackend]:
        if backend.supports(required) and available_backends[backend] == Available:
            return backend
    # no backend satisfies
    raise BackendUnavailable(required, available_backends)
If the profile requires no syscall filtering and no path-based rules, the Windows backend is used. This is the default for all Reader stages except forensic risk class.

If the profile requires syscall filtering or path-based rules, the WSL backend is used if available.

If the required capabilities cannot be satisfied by any available backend, the orchestration raises BackendUnavailable. It does not silently substitute a weaker backend. [D] Rung 4 — the fail-closed rule (§2.9).

Where the requirement comes from. Profiles declare required_capabilities explicitly. A profile that does not declare the field defaults to [] (no special requirements; Windows backend). A profile that declares a capability that cannot be satisfied is not a profile — it is a design error, and the orchestration rejects it at load time, not at invocation time. [R] Rung 3.

2.5 Concurrency Manager
The sandbox must support Reader, training, and AI invoking it simultaneously. The concurrency manager enforces per-context isolation, resource ceilings, and queue-or-fail policy.

Per-context isolation. Each invocation creates a fresh AppContainer SID (Path A) or a fresh WSL2 sub-namespace (Path B). No SID is reused. No namespace is shared. The isolation grain is PER_CONTEXT (§1.4 of the SG question). [D] Rung 4.

Resource ceiling. Three configurable limits, enforced globally:

max_concurrent_sandboxes — integer. Default: 8. [S] Rung 2 — the default is the design's; the field is the design's commitment.

max_total_memory_mb — integer. Sum of per-context Job Object memory limits. Default: 8192.

max_total_cpu_percent — integer. Sum of per-context CPU rate caps. Default: 400 (4 cores' worth).

When a limit is reached, the request is queued or rejected based on the caller's declared priority.

Priority tiers.

PRIORITY_INTERACTIVE — AI simulation and code execution. Waits at most interactive_wait_ms (default 500). On timeout, the request fails with ResourcePressure.

PRIORITY_BATCH — Reader intake gate, training preprocessing. Waits at most batch_wait_ms (default 30000). On timeout, the request fails with ResourcePressure.

PRIORITY_DEFERRED — Reader Stage 1 reservoir dump, Stage 2 reads. Queues indefinitely; the caller is responsible for polling.

The consumer declares its priority per request. The sandbox does not infer priority. [D] Rung 4.

Cleanup on crash. If the orchestration process dies, the Rust core receives no destroy call. The Job Object's KILL_ON_JOB_CLOSE flag terminates every sandboxed process when the job handle is closed by the OS. The AppContainer SID remains as an orphan — the sandbox's startup routine sweeps orphaned SIDs created by the local user and older than orphan_age_minutes (default 60). [R] Rung 3 — the pattern is from distinct_agent's cleanup; the specific sweep is the design's.

2.6 Audit Engine
The audit chain is the sandbox's Self-constituting product (§1.3). It is also the sandbox's verification mechanism: the sandbox's correctness is asserted by the chain, and the chain's correctness is verified by recomputation. [R] Rung 3.

Storage. Append-only JSONL. One file per day: AION_SANDBOX/audit/YYYY-MM-DD.jsonl. Rotated at midnight UTC. Compressed (zstd) after 7 days. Retained 90 days hot, indefinitely cold. [S] Rung 2 — retention is the design's; the append-only property is the design's commitment.

Hash chain. Each line contains prev_hash, event, timestamp, and hash. hash = SHA-256(canonical_serialization(prev_hash || event || timestamp)). The first line of the day's file chains to the last line of the previous day's file, or to a genesis hash if the file is the first. Verification is a linear scan recomputing each hash. A break in the chain is a tamper signal. [D] Rung 4 — the pattern is standard; the specific serialization is the design's.

Events logged.

profile.loaded — profile name, hash, required capabilities.

backend.selected — profile, backend chosen, reason.

enforcement.applied — sandbox SID, Job Object handle, profile, backend, caller.

enforcement.failed — profile, backend, error code, error message.

process.spawned — SID, PID, command hash (not the command; only a hash).

process.exited — SID, PID, exit code, duration.

enforcement.destroyed — SID, reason (normal | crash | timeout | operator).

orphan.swept — SID, age, sweep rule.

resource.limit_reached — which limit, current value, ceiling.

policy.violation — attempted action, profile rule, denied.

The event set is v0.1. Additions require a minor version bump. Removals require a major. [S] Rung 2.

What is not logged. The command line is hashed, not stored (avoids leaking secrets). File paths inside the sandbox are hashed, not stored (avoids leaking the sandbox's view). Process output is not logged. This is the design's privacy stance and is declared in the sandbox's README. [R] Rung 3.

2.7 Consumer-Facing API
The orchestration exposes a Python API. It is the only surface consumers see.

python
from aionsandbox import Sandbox, Profile, Priority

# Open a sandbox
sandbox = Sandbox(
    profile=Profile.load("stage_0_intake"),
    priority=Priority.BATCH,
    consumer="reader.stage_0",
)

with sandbox:
    result = sandbox.run(
        cmd=["python", "-m", "reader.stage_0.validate", "--container", path],
        stdin=...,
        stdout=...,
        timeout_seconds=60,
    )
    print(result.exit_code, result.stdout)

# After the with block, the sandbox is destroyed.
The API surface.

Sandbox(profile, priority, consumer) — construct a sandbox context.

sandbox.run(cmd, stdin, stdout, timeout_seconds) — run a command inside the sandbox.

sandbox.run_script(script_path, ...) — convenience for running a Python script inside the sandbox.

sandbox.pipe_in(...) / sandbox.pipe_out(...) — explicit pipe channels (used by the Reader's Stage 1 → Stage 2 interface).

Sandbox.available_backends() — returns a dict of backend → availability, for consumers that want to branch on it.

Sandbox.probe() — triggers a re-probe of the backends; rarely needed.

What the API does not expose. Raw SIDs. Raw Job Object handles. Raw ACE manipulation. Direct Win32 or libc calls. The API is a boundary — its surface is the sandbox's public contract. [D] Rung 4.

2.8 Adapters
One adapter per consumer. Each adapter is thin: it maps the consumer's language to the sandbox API. No adapter contains policy logic.

aionsandbox.adapters.reader — maps the Reader's stages to profiles. reader.sandbox_for_stage(stage, risk_class) returns a configured Sandbox object. Profile names follow the pattern reader.stage_N_<name>.

aionsandbox.adapters.training — maps the training pipeline's stages to profiles. training.sandbox_for_phase(phase) returns a Sandbox.

aionsandbox.adapters.ai — maps the AI's code-execution and simulation requests to profiles. ai.sandbox_for_simulation(simulation_type) returns a Sandbox.

Adapters are added per consumer as the consumers are built. Each adapter is a separate module in aionsandbox/adapters/. [D] Rung 4.

Why adapters. The alternative — letting each consumer construct Sandbox directly — couples every consumer to the sandbox's API evolution. Adapters localize that coupling to one small file per consumer. If the sandbox API changes, the adapter changes; the consumer does not. [R] Rung 3.

2.9 Fail-Closed Enforcement
The sandbox's invariant: if it cannot apply the full profile, it applies nothing. This is the fail-closed rule. It is enforced at every layer. [D] Rung 4.

Layer 2 — Core. If any kernel primitive application returns an error, the core rolls back the entire application (destroys the AppContainer profile, closes the Job Object handle, terminates any spawned processes) and returns ApplyError. The orchestration records the failure and re-raises.

Layer 3 — Orchestration. If the core returns ApplyError, the orchestration does not retry, does not substitute a weaker profile, and does not proceed. The caller sees the error. The audit chain records the failure.

Layer 4 — Adapters. If the orchestration raises, the adapter does not catch and retry with a different profile. It propagates.

Why fail-closed. The alternative — fail-open (proceed without the enforcement) — is the boundary failure mode. A sandbox that proceeds with an incomplete profile is not a sandbox. It is a process launcher with a false sense of security. [D] Rung 4.

Edge case — partial degradation on the WSL backend. If the WSL backend probe reports Degraded (some layers available, others not), the orchestration refuses to apply any profile that requires the missing layer. It does not apply the profile with the available layers only. This is the same fail-closed rule applied to backend capability, not kernel call. [R] Rung 3.

2.10 What Part 2 Does Not Do
Does not specify the policy schema (Part 3).

Does not specify the audit event format (Part 4).

Does not specify the lifecycle procedures (Part 5).

Does not specify the integration contract with the Reader (Part 6).

Does not specify the honest state, the calibration-dependent items, or the first build (Part 7).

Part 2 has produced the architecture — the four layers, the language split, the backend abstraction, the selection logic, the concurrency manager, the audit engine, the API surface, the adapters, and the fail-closed invariant. That is the skeleton. Part 3 fleshes the policy.

2.11 Stance
This part asserts:

The four-layer model (Kernel, Core, Orchestration, Adapters) with strict non-skipping.

Rust core (aionsandbox-core) + Python orchestration (aionsandbox) split, PyO3 primary, subprocess CLI fallback.

Backend trait with two implementations (WindowsBackend, WslBackend), Windows Sandbox deferred to v0.2 as a manual fallback.

Deterministic backend selection by required_capabilities.

Per-context isolation with configurable concurrency ceilings and priority tiers.

Hash-chained JSONL audit with per-day rotation and defined event set.

Consumer API with context-manager semantics.

One adapter per consumer.

Fail-closed enforcement as a non-negotiable invariant.

This part does not assert:

That the Rust core's FFI is correct. The FFI is designed, not written.

That the WSL2 probe reliably detects all kernel features. The probe is designed against documented features; the specific probes will need testing on the target machine.

That the concurrency manager's ceilings are calibrated. The defaults are proposed, not measured.

That the audit event set is complete. It is v0.1; the set grows with consumer requirements.

That the adapter separation is the right abstraction. It is the design's choice; a different decomposition is conceivable.

What would falsify this part:

If PyO3 bindings cannot be built on this machine's Rust toolchain (the interface falls back to subprocess CLI; the architecture holds but the latency claim fails).

If the WSL2 probe cannot distinguish Available from Degraded on this machine (backend selection becomes unreliable).

If the per-context SID creation is too slow to support the concurrency target (the ceiling must be revised or Path B becomes the default).

If the audit chain's linear recomputation becomes a bottleneck at the target event rate (rotation or daily sealing must be added).

What this part cannot determine from here:

Whether this machine's Rust toolchain supports the target crates.

Whether WSL2 is installed and functional.

Whether AppContainer works without admin rights on this machine's Windows edition.

The actual concurrency limits the hardware will sustain.

END OF PART 2.