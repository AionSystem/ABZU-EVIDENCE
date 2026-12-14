AION_SANDBOX — STRUCTURAL GRAMMAR READ AND DESIGN
PART 6 OF 7 — INTEGRATION
6.0 What Part 6 Does
Parts 2–5 declared the sandbox as a self-contained system. Part 6 declares the seams — the interfaces between the sandbox and the three consumers that call it: the Reader, the training pipeline, and the AI. Each seam is a contract: what the consumer promises the sandbox, what the sandbox promises the consumer, and what happens when either side breaks the promise.

The SG classifies this part's content as Connect (§IV): the sandbox is joined to its consumers. The Connect dimensions apply:

Type: Typed. The sandbox's Connect to each consumer has a distinct type — the Reader's adapter is typed differently from the training adapter's is typed differently from the AI adapter's.

Arity: Binary per invocation. Each Sandbox object connects one consumer to one sandbox context. The consumer can open many sandboxes; each is a binary Connect.

Cancellation: Plain. No adjoint cancellation. The sandbox does not consume the consumer, and the consumer does not consume the sandbox. They terminate independently.

The integration is also where the sandbox's Bound primitive crosses its architectural edge. Inside the sandbox, Bound is filesystem and network. At the seam, Bound is the interface: only what the contract declares crosses the boundary. This is the sandbox's final expression of Bound — the API surface is the last boundary. [R] Rung 3.

6.1 The Three Consumers
Three consumers in v0.1. Each has a distinct relationship to the sandbox.

Reader. The Reader Pipeline spec (v0.1) declares eight stages. Of these, four invoke the sandbox:

Stage 0 — Truck Arrival. Validates model containers. Runs untrusted input through format parsers. Needs the strongest filesystem boundary (read-only, no write, deny list on the quarantine directory) and the smallest process tree.

Stage 1 — Reservoir Dump. Runs model forward passes and reservoir simulation. Needs large memory, high CPU, long wall-clock. Needs read-only access to model, corpus, Ember; write to harvests.

Stage 2 — Special Groups. Runs eight readers on a harvested trajectory. Needs large memory, high CPU, longer wall-clock than Stage 1. Read from harvests; write to group_reads and structural_maps.

Stage 5 — Surgical Removal. Modifies a model copy. Needs write access to a refined_models directory; must never touch the original. Verbose audit.

The Reader's other four stages (3, 4, 6, 7) do not invoke the sandbox: Stage 3 is report generation (pure computation over in-context data), Stage 4 is client decision (human-in-the-loop, no code execution), Stage 6 is reservoir library update (internal state, no untrusted code), and Stage 7 is two-model assembly (integration of already-built artifacts). [D] Rung 4 — from the Reader Pipeline spec.

Training. The training pipeline (sovereign_train_v2.5.py, stages 0–3 COMPLETE; per the Reader Pipeline spec's "The training pipeline relationship" section) has at least one sandbox-touching phase in v0.1: preprocessing. Preprocessing reads raw pairs and writes cleaned pairs — no model access, no network. If later training stages run code generation, verification, or evaluation inside the pipeline, those become additional consumers of the sandbox in future versions. [R] Rung 3 — the charge names preprocessing; the future phases are inferred.

AI. The AI (the two-model assembly's runtime, whichever component executes generated code) has at least two sandbox-touching workloads:

Code execution. Runs AI-generated code for verification. Needs a scratch directory, loopback-only network (for local test servers), verbose audit.

Simulation. Runs numerical simulations. Needs a scratch directory, no network, verbose audit for reproducibility.

If the AI runs other workloads (test suites, benchmarks, tool invocations), those become additional consumers in future versions. [R] Rung 3 — the charge names these two; others are inferred.

Total v0.1 consumers: 7 (4 Reader + 1 training + 2 AI). Total v0.1 profiles: 7 (matching, per §3.4). Each consumer-to-profile mapping is one-to-one in v0.1. Future versions may add consumers and profiles independently. [D] Rung 4.

6.2 The Adapter Contract
Each consumer interacts with the sandbox through a thin adapter (§2.8). The adapter is a Python module in aionsandbox/adapters/<consumer>.py. It exposes a small, consumer-specific surface and hides the sandbox's general API.

The adapter's contract — what the adapter promises the consumer.

A named function per workload. reader.sandbox_for_stage(stage, risk_class) returns a configured Sandbox object. The consumer does not construct Sandbox directly; it asks the adapter for one.

Profile resolution. The adapter maps (stage, risk_class) to a profile name. If the profile does not exist, the adapter raises ProfileNotRegistered before the sandbox is opened. The consumer sees the error at adapter-call time, not at sandbox-run time.

Sensible defaults. The adapter fills in defaults for priority and timeout from the profile. The consumer can override but usually does not.

Version pinning. The adapter declares which sandbox API version it is written against (SANDBOX_API_VERSION = "1.0"). At import time, the adapter verifies the installed sandbox exposes a compatible version; if not, the adapter raises IncompatibleSandboxVersion and refuses to load.

The adapter's contract — what the adapter promises the sandbox.

The consumer's identity. Every call from the adapter passes a consumer="reader.stage_0" string. The sandbox logs this; the audit chain's actor.id uses it.

The profile's declared capabilities. The adapter never constructs a Sandbox with a profile whose required_capabilities the consumer cannot satisfy. If the consumer cannot provide the paths a profile requires, the adapter raises before constructing the sandbox.

Clean exit. The adapter uses with Sandbox(...) as s: — the context manager ensures the destruction sequence runs on both normal and exceptional exit. The adapter does not hold Sandbox references beyond the with block.

No sandbox internals. The adapter does not access Sandbox internals (.sid, ._job, etc.). The adapter uses only the public API (§2.7).

What the adapter is not. The adapter is not a policy layer. It does not decide which paths to grant; the profile does. It does not compute resource limits; the profile does. It does not implement retry logic; if a sandbox invocation fails, the adapter propagates the failure to the consumer, and the consumer decides whether to retry. Adapters are mapping functions, not decision functions. [D] Rung 4.

What the adapter is not responsible for. The adapter does not:

Verify the consumer's inputs.

Sanitize paths before they enter the sandbox.

Enforce resource limits (the kernel does that).

Write audit events (the sandbox does that).

This is the design's separation-of-concerns stance: the adapter is the smallest possible translation layer. Anything the adapter could do instead of the sandbox is a coupling risk. [R] Rung 3.

6.3 Pipe-Based Communication
The sandbox and its consumers communicate over pipes (anonymous pipes on Windows, pipe() or pipe2() on WSL). The reason: AppContainer blocks loopback by default (§2.5), so a TCP-based sandbox API would require a CheckNetIsolation LoopbackExempt machine-wide change just to allow the host to talk to its own sandbox. Pipes avoid this entirely. [D] Rung 4.

Pipe topology per invocation. Three pipes:

stdin pipe — host → sandbox. Used to feed input to the sandboxed process (a file path, a small JSON payload, a command argument list if the process is an interpreter).

stdout pipe — sandbox → host. Used for the process's stdout.

stderr pipe — sandbox → host. Used for the process's stderr.

Plus an optional control pipe for the sandbox's own event stream (used only in verbose audit profiles, for real-time streaming of audit events to the host). The control pipe is a fourth pipe, separate from the process's stderr, so audit events are not interleaved with the sandboxed process's diagnostic output. [R] Rung 3.

Pipe semantics.

Bidirectional? No. Each pipe is unidirectional. This eliminates a class of bugs where the sandbox and host race on a shared pipe's read/write state.

Blocking? Yes, by default. Reads block until data is available; writes block until the buffer has space. Non-blocking mode is available for advanced consumers but is opt-in.

Buffered? Yes, by the OS. Pipe buffers are OS-managed; the sandbox does not add its own buffering layer.

Text or binary? Binary at the pipe level; text encoding is the consumer's choice. The sandbox does not transcode. [D] Rung 4.

Large payloads. For payloads that exceed the OS pipe buffer (typically 64 KB on Windows, 64 KB on Linux), the consumer writes in chunks and the sandboxed process reads in chunks, or the consumer writes to a temporary file whose path is granted in the profile's filesystem grants and passes the path over stdin. The file-path-over-pipe pattern is preferred for large payloads because pipes with buffers are known to deadlock if both sides write before reading; files do not have this problem. [R] Rung 3.

The Reader Stage 1 → Stage 2 interface. This is the sandbox's most demanding pipe use case: Stage 1 produces a harvest trajectory (potentially many GB); Stage 2 reads it. The two stages run in separate sandboxes (per §2.5, the isolation grain is per-context). The trajectory is not passed over a pipe; it is written by Stage 1 to 02_READER/data/harvests/<accession-hash>/ (granted read-write in Stage 1's profile) and read by Stage 2 from the same path (granted read-only in Stage 2's profile). The pipe between the two stages carries only the path string. This is the file-as-interface pattern: the sandbox boundary is respected because each stage has its own sandbox, and the file is a shared artifact outside both sandboxes. [D] Rung 4.

Why not shared memory? Shared memory would be faster for large payloads, but AppContainer-secured processes and host processes cannot share memory without an explicit shared-memory grant, which is a stronger privilege than the design wants to grant by default. Files are the compromise: durable, auditable (their hash can be logged), and subject to the same filesystem grants the profile already declares. [R] Rung 3.

Pipe failure modes.

Consumer closed the pipe early. The sandboxed process receives SIGPIPE (WSL) or an error on write (Windows). If the process does not handle it, it exits. The orchestration logs process.exited with a nonzero code.

Sandboxed process closed the pipe early. The consumer's read blocks until the sandbox's destruction sequence runs (which closes the pipe). The orchestration logs process.exited when the process actually exits, not when the pipe closes.

Pipe buffer deadlock. Both sides write before reading, each blocks on the other's read. Detection: the wall-clock limit fires. Mitigation: prefer file-as-interface for large payloads.

Pipe content corruption. The OS guarantees pipe integrity for the buffer; no corruption within a single write-read pair. Cross-message corruption is possible if the consumer does not respect message framing. The sandbox does not frame messages; the consumer must define its own framing (length-prefix, newline-delimited, etc.). [R] Rung 3.

6.4 The Install Contract
The sandbox lives at AION_READER/../AION_SANDBOX/ (a sibling root under AION.AI/). It is installed once; consumers use it. The install contract answers the question: what does each party need to have installed for the sandbox to work?

Sandbox needs (the sandbox's own installation).

Windows 10 (any edition) — the OS.

Python 3.11+ — for the orchestration layer.

The aionsandbox-core binary (Rust) — either PyO3 wheel or standalone .exe.

Rust toolchain (build-time only) — required if PyO3 wheels are not pre-built; not required at runtime if the wheel is used.

Administrator privileges — NOT required for normal operation. Required only for:

Initial AppContainer profile creation (one-time per user, if the profile does not yet exist).

CheckNetIsolation LoopbackExempt (only if a profile declares loopback_exempt: true).

Windows Firewall rule management (only if a profile declares outbound_allowlist).

WSL2 — optional, required only for profiles that declare syscall_filter or path_rules.

Hyper-V — optional, not used by v0.1 (Path C deferred).

Consumer needs.

Python 3.11+ (same as sandbox).

The aionsandbox Python package on their PYTHONPATH — installed via pip install -e AION_SANDBOX/ or pip install AION_SANDBOX/.

The aionsandbox.adapters.<consumer> module on their PYTHONPATH — installed the same way.

No kernel-level privileges. Consumers do not need admin rights to open a sandbox.

What the consumer does not need.

The consumer does not install the Rust toolchain.

The consumer does not install WSL2 (only the sandbox needs it).

The consumer does not have write access to the sandbox's audit chain (only the orchestration process does).

The consumer does not have access to the sandbox's profile registry (the orchestration loads profiles; the consumer names a profile through the adapter).

The consumer does not know the sandbox's internal paths (the adapter hides them).

What the sandbox does not need from the consumer.

The sandbox does not need the consumer to declare its workload's file paths (the profile does).

The sandbox does not need the consumer to manage cleanup (the destruction sequence does).

The sandbox does not need the consumer to verify enforcement (the audit chain does).

The sandbox does not need the consumer to handle backend selection (the orchestration does).

The install boundary. The sandbox is a library that the consumer imports. It is not a service, not a daemon, not a CLI that the consumer shells out to. The library pattern means the sandbox runs in the consumer's process (for PyO3 mode) or spawns a subprocess per invocation (for CLI mode). Either way, there is no long-lived sandbox daemon that the consumer depends on. This is the sovereign default: no daemons, no services, no network dependencies. [D] Rung 4.

What if the consumer is not Python? The sandbox's Python package is the primary interface. If a non-Python consumer needs to call the sandbox, it can invoke the aionsandbox-core CLI directly (subprocess mode). The CLI exposes a subset of the API: aionsandbox-core run --profile <name> --command <cmd> .... The CLI is not the primary interface; it is the fallback for non-Python consumers. [R] Rung 3.

6.5 Version Handshake
Three versions matter at the seam. Each is checked at a different time.

Sandbox API version. Declared in aionsandbox/__init__.py as __version__. The adapter declares its required version as SANDBOX_API_VERSION = "1.0". Compatibility rule: the adapter's required version must match the sandbox's __version__ on the major component; minor and patch versions are compatible in the forward direction (adapter requires 1.0; sandbox provides 1.1 — compatible; sandbox provides 2.0 — incompatible). This is standard semantic versioning for library APIs. [D] Rung 4.

Profile schema version. Declared in each profile as schema: "1.0". The orchestration declares its supported schema versions as a set ({"1.0"} in v0.1). A profile declaring a schema not in the orchestration's set is rejected at load time (V-1). The schema version is independent of the sandbox API version: a sandbox API 1.1 may support schema 1.0 and 1.1; a sandbox API 2.0 may support only schema 2.0. The mapping is declared in the sandbox's COMPATIBILITY.md. [R] Rung 3.

Core API version. Declared in aionsandbox-core as a core_api: "1.0" constant. The orchestration declares its required core API. Mismatch → the orchestration refuses to start (fail-closed). The core API version is the most restrictive: it changes only when the core's function signature changes, which is rare. [R] Rung 3.

The handshake at three times.

Import time (adapter). The consumer imports the adapter. The adapter checks aionsandbox.__version__ against SANDBOX_API_VERSION. Mismatch → IncompatibleSandboxVersion raised at import.

Initialization time (orchestration). The orchestration loads. It checks aionsandbox_core.core_api against its required version. Mismatch → the orchestration refuses to start.

Profile load time (registry). The orchestration scans profiles/. Each profile is validated against the supported schema set. Mismatch → the profile is rejected; the orchestration logs profile.rejected and continues.

The handshake's purpose. It makes the seams' compatibility explicit and checkable. Without it, a version mismatch produces a runtime error deep inside the enforcement sequence, which is hard to diagnose. With it, the mismatch fails at the earliest possible point: import, init, or load. This is the sandbox's expression of fail-closed applied to integration — a mismatch that cannot be resolved by the sandbox halts the sandbox's use of that specific consumer, rather than degrading silently. [R] Rung 3.

6.6 Cross-Pipeline Bridges
The Reader and the training pipeline are siblings under AION.AI/. The Reader's Stage 5 Path B invokes the training pipeline (§"Stage 5 Path B" of the Reader Pipeline spec). This is an inter-pipeline bridge — outside the sandbox's direct responsibility, but relevant because both pipelines use the sandbox.

The bridge's shape. When the Reader needs to build a domain model (Stage 5 Path B):

The Reader assembles the corpus and the base selection.

The Reader constructs a training.build_request (a structured payload: corpus paths, base model, curriculum, output paths).

The Reader invokes the training pipeline via a bridge script (AION_READER/TOOLS/bridges/reader_to_data.py in the proposed tree). The script calls into the training pipeline's entry point (sovereign_train_v2.5.py).

The training pipeline runs, using the sandbox for its preprocessing phase.

The training pipeline returns a trained model path.

The Reader resumes, using the trained model as the input to a Stage 1 + Stage 2 read.

Where the sandbox fits. The bridge itself does not use the sandbox. The Reader's calls (to build the request, to write the corpus) and the training pipeline's calls (to preprocess) each use the sandbox separately. The bridge is the caller; the sandbox is the enforcement. The bridge does not cross the sandbox boundary. [R] Rung 3.

Why the sandbox does not mediate the bridge. The bridge passes structured data (paths, config). Mediating that data through a sandbox would add enforcement where it is not needed: the bridge is trusted code (part of the AION_READER tree), and the paths it passes are already validated by the Reader's own logic. The sandbox's role is to enforce boundaries around untrusted inputs. The bridge is trusted. [R] Rung 3.

What the sandbox does mediate in the bridge scenario. When the training pipeline runs its preprocessing phase, its preprocessing code runs inside a sandbox (the training.phase_preprocess profile). When the Reader runs Stage 5, its surgery code runs inside a sandbox (the reader.stage_5_surgery profile). Each is a per-consumer boundary. The bridge itself is not sandboxed. [D] Rung 4.

Cross-pipeline version concerns. If the Reader and the training pipeline use different sandbox API versions, both can coexist (the sandbox API is per-install, not per-consumer). If the two pipelines use different profile schema versions, the orchestration must support both — or the operator must upgrade one pipeline's profiles. This is a real operational concern, not a design concern. The design's stance: the sandbox API is stable, the profile schema is stable within a major version, and cross-version compatibility is the operator's responsibility. [S] Rung 2.

6.7 Failure Modes of Integration
Integration adds failure modes not present in the sandbox alone. Sixteen named here. Each has a detection method and a mitigation.

F-1. Adapter version mismatch. The consumer's adapter requires sandbox API 1.0; the installed sandbox is 2.0.

Detection: import-time check.

Mitigation: upgrade the adapter to match the sandbox, or downgrade the sandbox. The error message names both versions.

Fail-closed: yes. The adapter refuses to import.

F-2. Profile not registered. The adapter names a profile that the profile registry does not contain.

Detection: adapter-time check.

Mitigation: the profile must be present in AION_SANDBOX/profiles/. The error names the missing profile; the operator adds it.

Fail-closed: yes. The sandbox is not opened.

F-3. Profile schema mismatch. The profile declares schema: "2.0"; the orchestration supports {"1.0"}.

Detection: load-time check (V-1).

Mitigation: upgrade the orchestration to support the schema, or downgrade the profile.

Fail-closed: yes. The profile is rejected at load.

F-4. Backend unavailable. The profile requires syscall_filter; WSL2 is not installed.

Detection: admission-time check (§5.3, A-2).

Mitigation: install WSL2, or use a profile that does not require syscall filtering.

Fail-closed: yes. The request fails with BackendUnavailable.

F-5. Consumer lacks path access. The consumer's workload references a host path that is not granted in the profile.

Detection: runtime. The sandboxed process's open() fails with EACCES (WSL) or ERROR_ACCESS_DENIED (Windows).

Mitigation: the profile must grant the path. The error is logged as policy.violation.

Fail-closed: the process exits with an error; the sandbox's destruction sequence runs normally.

F-6. Pipe deadlock. Both sides write before reading; each blocks on the other.

Detection: the wall-clock limit fires.

Mitigation: prefer file-as-interface for large payloads; the pipe carries only the path.

Fail-closed: the wall-clock kill terminates the sandbox; the audit chain records process.killed { reason: "timeout" }.

F-7. Consumer imports sandbox internals. The consumer accesses sandbox._sid or similar.

Detection: none in production (Python does not enforce privacy). Detected at code review.

Mitigation: code review; linters that flag underscore-prefixed attribute access on the sandbox object.

Fail-closed: no — an internals access does not fail the sandbox; it fails silently, potentially causing misbehavior. This is an accepted risk.

F-8. Audit chain write failure. The disk is full; the audit chain cannot be appended.

Detection: the append raises IOError.

Mitigation: the orchestration fails the invocation, releases the admission ticket, and refuses further invocations until disk space is restored. This is fail-closed applied to the audit chain.

Fail-closed: yes.

F-9. Rust core unavailable. The PyO3 module fails to import, or the CLI binary is missing.

Detection: import time.

Mitigation: reinstall the core. The orchestration refuses to start.

Fail-closed: yes.

F-10. Concurrent invocation limit exceeded. The Reader, training, and AI all request sandboxes at the same time; the concurrency ceiling is reached.

Detection: admission-time check.

Mitigation: the highest-priority request is admitted; lower-priority requests queue or fail. The consumer's priority declaration determines the outcome.

Fail-closed: depends on the priority's wait budget.

F-11. Cross-consumer profile confusion. A profile named reader.stage_0_intake is loaded by the training adapter.

Detection: V-4 (consumer match).

Mitigation: the profile's consumer field must match the adapter. The error names both.

Fail-closed: yes. The profile is rejected at load.

F-12. Sandbox API change breaks the adapter. A sandbox minor update adds a required parameter to Sandbox.run.

Detection: the adapter's signature does not match; the call raises TypeError.

Mitigation: the adapter must declare its required API version (§6.5), so a breaking change is caught at import. If the change is truly additive (new optional parameter), the adapter is unaffected.

Fail-closed: the adapter raises at import if the change is breaking.

F-13. Audit chain break detected during operation. Verification finds a mid-chain break while the sandbox is running.

Detection: periodic verification or on-demand verification.

Mitigation: the sandbox halts per §4.9; the operator chooses halt, declare, or fork.

Fail-closed: yes. The sandbox refuses new requests.

F-14. Orphan cleanup removes a foreign object. A firewall rule from another tool has a name that matches the sandbox's prefix; the sweep removes it.

Detection: post-sweep notification to the operator (logged as orphan.swept with details).

Mitigation: the sandbox's naming prefix is sufficiently distinctive (aionsandbox_ plus a UUID). The residual risk is accepted.

Fail-closed: no. The sweep removes what it sees. This is an accepted risk.

F-15. WSL2 cold start exceeds timeout. The WSL2 VM does not start within wsl_cold_start_timeout_seconds.

Detection: timeout fires.

Mitigation: the backend reports Unavailable { reason: "cold_start_timeout" }; profiles requiring Path B fail. The operator investigates why WSL2 is slow (antivirus, disk pressure, RAM pressure).

Fail-closed: yes.

F-16. Cross-pipeline bridge version mismatch. The Reader's bridge expects training pipeline v2.5; the training pipeline is v2.4.

Detection: the bridge's version handshake (if implemented) or the training pipeline's own version check.

Mitigation: the bridge declares the version it needs; the operator upgrades the training pipeline or the bridge.

Fail-closed: the bridge refuses to call the training pipeline. The Reader's Stage 5 Path B fails with a clear error.

Sixteen failure modes. Each has a detection method and a mitigation. Four are fully fail-closed (F-1, F-2, F-3, F-4, F-8, F-9, F-11, F-13, F-15, F-16 — ten, actually). Four are partially fail-closed (F-5, F-6, F-10, F-12). Two are non-fail-closed (F-7, F-14). [R] Rung 3 — the classification is the design's; the fail-closed count is a count.

6.8 The Full Integration Picture
text
┌──────────────────────────────────────────────────────────────────┐
│                      AION.AI/ (root)                              │
│                                                                   │
│   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐          │
│   │ AION_READER/ │   │ AION_DATA/   │   │ AION_SANDBOX/│          │
│   │              │   │              │   │              │          │
│   │ Stage 0 ─────┼───┼──────────────┼───┼─▶ profile ──▶│          │
│   │ Stage 1 ─────┼───┼──────────────┼───┼─▶ profile ──▶│          │
│   │ Stage 2 ─────┼───┼──────────────┼───┼─▶ profile ──▶│  Core    │
│   │ Stage 5 ─────┼───┼──────────────┼───┼─▶ profile ──▶│  ────────│
│   │              │   │              │   │              │  Windows │
│   │ (bridge) ────┼───┼──▶ Training ─┼───┼─▶ profile ──▶│  Backend │
│   │              │   │   preprocess │   │              │  ────────│
│   └──────────────┘   └──────────────┘   │              │  WSL2    │
│                                          │              │  Backend │
│   ┌──────────────┐                       │              │          │
│   │ AI runtime   │                       │  Audit chain │          │
│   │ Code exec ───┼───────────────────────┼─▶ profile ──▶│          │
│   │ Simulation ──┼───────────────────────┼─▶ profile ──▶│          │
│   └──────────────┘                       │              │          │
│                                          └──────────────┘          │
│                                                                   │
│   Cross-pipeline bridge:                                          │
│   AION_READER/TOOLS/bridges/reader_to_data.py                     │
│   (not sandboxed — trusted inter-pipeline call)                   │
└──────────────────────────────────────────────────────────────────┘
The sandbox sits at the right. Consumers on the left (Reader, training, AI) call into it through adapters. The sandbox's core enforces through one of two backends. The audit chain records every invocation. The bridge between Reader and training is separate from the sandbox.

The integration's structural shape. The sandbox is a leaf in the AION.AI dependency graph — nothing depends on the sandbox except its consumers; the sandbox depends on the kernel (Windows, optionally WSL2) and the Rust toolchain (build-time only). This is the SG's Bound at the architectural level: the sandbox is bounded by its API on the upper edge and by the kernel on the lower edge. Nothing crosses except what the API permits and what the kernel enforces. [R] Rung 3.

6.9 Honest State — Integration
What is designed (Known):

The three consumers and their workloads (7 total in v0.1).

The adapter contract (what adapters promise and are promised).

The pipe topology and semantics.

The install contract (what the sandbox needs, what consumers need).

The three version handshakes (API, schema, core).

The cross-pipeline bridge pattern.

Sixteen integration failure modes with detection and mitigation.

What is inferred (Inferred):

The mapping from each consumer stage to its profile (§3.4 provides 7 profiles; the mapping is one-to-one in v0.1).

The adapter's specific API surface per consumer.

The cross-pipeline bridge's actual handshake (design assumes version checking; the training pipeline's own versioning is not fully specified).

The install procedure for PyO3 wheels on the target hardware.

What is unknown (Unknown):

Whether the adapter's import-time version check is sufficient (or whether a runtime check is also needed).

Whether the file-as-interface pattern for large payloads (Reader Stage 1 → Stage 2) works at the scale of the Reader's actual harvests (which the Reader Pipeline spec estimates at hundreds of GB for the placeholder parameters).

Whether the pipe-based IPC is sufficient for the AI's simulation workloads (which may need higher throughput than pipes provide).

Whether the cross-pipeline bridge will work reliably at the boundary between two pipelines with independent versioning.

Whether the sandbox's API surface will stay small enough to remain a single-instance API, or whether it will grow into a multi-flavor API that complicates adapters.

Gap Map (revised).

Class	Count	Items
Known [D]	32	+ the three consumers, the adapter contract, the pipe topology, the install contract, the version handshakes, the bridge pattern, the failure-mode list
Inferred [R]	17	+ the stage-to-profile mapping, the specific adapter surfaces
Unknown [?]	7	+ adapter version-check sufficiency, large-payload file-as-interface scaling, pipe throughput for AI simulation, cross-pipeline bridge reliability, API surface growth
Ratio: 32:17:7. Directional. The integration layer is grounded in the sandbox's own design and the consumers' declared stages; the unknowns are operational and hardware-dependent.

Coherence ratio (revised). Plan primitives used in Part 6: Bound (the seam as boundary), Connect (adapters, pipes, bridges), Container (consumer identity), Transform (profile resolution per consumer), Recurse (per-consumer lifecycle), Synchronization (version handshake). Six of six. Formative / Containing = 3/3 = 1.0. Unchanged across Parts 2–6.

Primary primitive (revised). Bound remains primary. Part 6 reinforces it: the adapter is a Bound, the pipe is a Bound, the install contract is a Bound, the version handshake is a Bound. Every seam in the integration is the sandbox's Bound primitive applied at a different scale. The sandbox's identity is not "a thing that isolates" — it is "a thing whose every edge is a boundary." [R] Rung 3.

6.10 Stance
This part asserts:

Three consumers (Reader, training, AI) with seven workloads in v0.1.

Adapters as thin mapping functions, not decision functions.

Pipe-based communication with the file-as-interface pattern for large payloads.

Install contract with no daemon, no service, no network dependency.

Three version handshakes (API, schema, core) at three times (import, init, load).

Cross-pipeline bridges are trusted code, not sandboxed.

Sixteen integration failure modes with detection and mitigation.

This part does not assert:

That the pipe-based IPC is sufficient for every consumer's throughput needs.

That the version handshakes catch every version mismatch.

That the sixteen failure modes are exhaustive.

That the adapter as "thin mapping function" is the right abstraction — it is the design's choice; a richer adapter (with retry, with backoff) is conceivable but rejected on coupling grounds.

That the cross-pipeline bridge will survive the training pipeline's own evolution without version drift.

What would falsify this part:

If pipe throughput for the AI's simulation workloads is insufficient, the pipe topology must be replaced by a shared-memory or file-based mechanism for those workloads. The consumer's profile would then declare a different communication mechanism, and the adapter would need to handle it.

If the version handshake is insufficient (a version mismatch produces a runtime error not caught at import), a runtime check must be added — likely as a per-call check, at the cost of a small overhead.

If the file-as-interface pattern for Reader Stage 1 → Stage 2 fails at the harvest scale (files > 100 GB), a streaming interface must be designed.

If the cross-pipeline bridge cannot reliably handle version drift, the bridge needs an explicit handshake protocol on top of its current shape.

What this part cannot determine from here:

The actual throughput characteristics of pipes on the target hardware.

The actual frequency of version-mismatch errors in practice.

The actual failure modes that appear when the sandbox runs against real workloads.

Whether the AI's simulation workloads will need something other than pipes.

END OF PART 6.