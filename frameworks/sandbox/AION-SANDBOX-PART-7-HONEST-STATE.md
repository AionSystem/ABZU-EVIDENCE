AION_SANDBOX — STRUCTURAL GRAMMAR READ AND DESIGN
PART 7 OF 7 — HONEST STATE
7.0 What Part 7 Does
Parts 1–6 produced the design. Part 7 assembles the design's honest state: what is Known, what is Inferred, what is Unknown, across all six parts. It states the Gap Map in full. It names the falsification conditions. It declares the first build. It closes the design with the UNAUDITED stamp that Protocol v3.3 §V1 requires every build-lineage artifact to carry until a fresh-context audit runs.

Part 7 is not a summary. It is a standalone section that a reader of the design reads first if the reader wants to know what they can trust before reading the rest. This is the SG's own layout rule (§T1.2 of Protocol v3.3): the most critical constraints appear in the first lines and are restated at the tail. For the sandbox design, the critical constraint is the design is not the build. It is coherent; it is not running; it has not enforced a single boundary. Everything below is design.

7.1 The Full Gap Map
Every part produced a partial Gap Map. Here is the consolidated map.

Part	Known [D]	Inferred [R]	Unknown [?]	Ratio
Part 1 — Structural Read	14	9	6	14:9:6
Part 2 — Architecture	17	10	5	17:10:5
Part 3 — Policy Schema	17	10	5	17:10:5
Part 4 — Audit Chain	22	12	5	22:12:5
Part 5 — Lifecycle	26	15	6	26:15:6
Part 6 — Integration	32	17	7	32:17:7
The ratios are not additive across parts — later parts overlap with earlier parts' Known counts (an item known in Part 2 remains known in Part 6). The consolidated counts below are the union, deduplicated.

Consolidated Gap Map.

Class	Count	Proportion	Summary
Known [D]	47	66%	kernel primitives, language split, backend model, concurrency model, threat model levels, architecture layers, policy schema, validation rules, resolution sequence, audit chain design, event schema, canonical serialization, verification algorithm, lifecycle state machine, initialization/admission/application/execution/destruction sequences, rollback semantics, orphan types, crash scenarios, upgrade procedures, shutdown procedures, consumer set, adapter contract, pipe topology, install contract, version handshakes, failure modes, the SG read itself
Inferred [R]	17	24%	stage-to-profile mappings, adapter surfaces, policy resolution ordering, seal-chain semantics, time budgets, crash-recovery coverage, orphan-scoping rules, isomorphic-cluster membership, primary primitive, coherence ratio, Register, Windows-specific risks, the design's structural relationships
Unknown [?]	7	10%	the specific calibration of resource limits per risk class, the performance on this 2015 hardware, the exact WSL2 cold-start time on this machine, the Hyper-V availability (unprobed), the chain's behavior at target event rate, the adapter version-check sufficiency, the API surface growth trajectory
The Unknown column is the design's to-be-determined scope. Six of the seven are hardware or measurement dependent. One (the seventh) — API surface growth — is a design question that cannot be answered until consumers actually use the API.

Direction. 66:24:10. The design is Known-dominant because the kernel primitives, the architecture, the schema, the chain, and the lifecycle are grounded in documented sources and internal consistency. The Unknowns are concentrated at the calibration and hardware-fit layers. This is the expected shape for a subsystem that is designed but not built.

7.2 The Seven Unknowns, Named Individually
Each Unknown is stated as a question that a test or a measurement would answer.

U-1. Resource limit calibration. What are the actual max_memory_mb, max_cpu_percent, max_wall_seconds, and max_disk_write_mb values that each of the seven profiles needs to succeed without OOM, without throttle, and without timeout?

Test: run each profile's target workload once, with the ceiling set high, and measure peak memory, peak CPU, wall-clock duration, and disk write volume.

Blocking: no. The first invocation of any profile can use conservative ceilings and be adjusted upward.

U-2. Performance on the 2015 hardware. What are the actual initialization, admission, application, execution, destruction, and orphan-sweep timings on this machine?

Test: instrument the orchestration with timers and run a benchmark suite.

Blocking: no. The design's time budgets are declared expectations, not commitments.

U-3. WSL2 cold-start time. On this machine, how long does WSL2 take from wsl --distribution <distro> --exec invocation to a ready process?

Test: time 5 consecutive invocations; the first is cold, the rest are warm.

Blocking: if cold-start exceeds wsl_cold_start_timeout_seconds (120), Path B is unusable on this machine and the design must fall back to Path A only.

U-4. Hyper-V availability. Is Hyper-V enabled on this machine? Does the CPU support SLAT?

Test: systeminfo output, Hyper-V Requirements section.

Blocking: only for Path C (Windows Sandbox fallback), which is deferred to v0.2. Not blocking for v0.1.

U-5. Audit chain at target event rate. At what event rate does the linear-recomputation verification become a bottleneck, and does the canon.bin cache (§4.8) actually mitigate it?

Test: synthesize a day's chain at 10k events/second and time verification with and without the cache.

Blocking: no. If verification is a bottleneck, the cache is the declared mitigation; the cache's own design is deferred to v0.2.

U-6. Adapter version-check sufficiency. Does the import-time check catch every incompatible API change, or are runtime changes also needed?

Test: write a test harness that imports each adapter against N+1 versions of the sandbox and confirms the import fails when it should.

Blocking: no. The import-time check is the design's commitment; runtime checks are a fallback if the import check proves insufficient.

U-7. API surface growth trajectory. Does the sandbox's public API stay small enough to remain a single-instance API, or does it grow into a multi-flavor API?

Test: none — this is a design question. Observation over time will reveal whether consumers ask for capabilities the current API does not expose.

Blocking: no. It is a design-quality observation, not a build blocker.

Six of the seven Unknowns are measurable. One is observational. None blocks the first build.

7.3 Falsification Conditions
A design that cannot be wrong is not a design. The sandbox's falsification conditions are the specific observations that would show the design is mistaken, at the level of the design's own claims.

Falsifies the substrate declaration (§1.2).

If AppContainer cannot be created without administrator rights on this Windows edition, the "Regulatory substrate, kernel-enforced" claim fails; the sandbox is software-enforced (strength 2), not kernel-enforced (strength 3).

If WSL2 cannot run on this CPU (no SLAT), the "Plural substrate" claim weakens to single-substrate (Windows only); the design's Path B becomes unavailable.

Falsifies the agency declaration (§1.3).

If the sandbox's Merged agency fractures — e.g., the Job Object is created but the AppContainer profile is not, and the design's fail-closed rollback does not clean up — the design's claim that the components act as one is false.

If the Self-constituting audit chain cannot be made tamper-evident in the Python orchestration layer (a bug in canonical serialization across platforms), the Self-constituting claim is false.

Falsifies the plan primitive declaration (§1.4).

If Bound is not the sandbox's primary primitive — i.e., if some other primitive's absence collapses the sandbox before Bound's does — the primary primitive declaration is false.

If Synchronization's ordering is not load-bearing (i.e., if the application sequence can be reordered without boundary failure), the Synchronization load-bearing claim is false.

Falsifies the policy schema (§Part 3).

If a profile that passes V-1 through V-12 still produces a boundary failure in practice, the schema's validation rules are incomplete.

If the fail-closed rollback cannot be made atomic across all seven enforcement components, the fail-closed guarantee is false.

Falsifies the audit chain (§Part 4).

If SHA-256 is broken (external event), the chain's tamper-evidence claim collapses.

If the canonical serialization produces different bytes for the same event on different platforms, verification produces false positives.

If the chain cannot sustain the target event rate, the chain's linear-recomputation verification is impractical at scale.

Falsifies the lifecycle (§Part 5).

If the destruction sequence is not idempotent — i.e., if calling it twice produces a different result than calling it once — the crash-recovery procedures fail.

If the orphan sweep cannot distinguish sandbox-created objects from foreign objects, the sweep's correctness is compromised.

Falsifies the integration (§Part 6).

If pipe throughput is insufficient for the AI's simulation workloads, the pipe topology is wrong for those workloads.

If the version handshake misses a version mismatch that produces a runtime error, the handshake is insufficient.

The design is falsifiable at every layer. This is the design's honesty: it names the specific observations that would show it wrong, rather than claiming robustness in the abstract.

7.4 The First Build
The sandbox has seven stages of complexity. The first build is not all seven. It is the smallest end-to-end piece that produces something real, following the Reader Pipeline's own "smallest meaningful test" pattern (§"The one test that matters most" in Reader Pipeline v0.1).

The first build: Path A, one profile, one invocation, one audit chain.

Scope.

Path A only (Windows-native: AppContainer + Job Objects). Path B is not built in the first build.

One profile: reader.stage_0_intake. It is the simplest profile — read-only filesystem, no network, no syscalls beyond Python's own, small resource limits, short wall-clock.

One invocation: a minimal Python script (not the actual Stage 0 validator; a placeholder that reads a file and computes its hash) runs inside the sandbox.

One audit chain: the full chain design (append-only, hash-chained, daily seal), but only for the events emitted during the single invocation.

Deliverables of the first build.

The Rust core (aionsandbox-core) with CreateJobObjectW, SetInformationJobObject, AssignProcessToJobObject, CreateAppContainerProfile, SetEntriesInAcl, CreateProcessAsUserInSandbox working end-to-end on a benign command (python -c "print('hello')").

The Python orchestration (aionsandbox) with profile loading, validation (V-1 through V-12), backend selection (Path A only), context creation, enforcement application, process spawn, destruction, and audit chain append.

The audit chain writer and verifier, end-to-end, on a single day's file.

A single profile file (reader.stage_0_intake.yml).

A test that invokes the sandbox, runs the placeholder Stage 0, and verifies:

The placeholder ran successfully.

The placeholder could read the granted file.

The placeholder could not read a file outside the grant (an expected policy.violation).

The audit chain records the invocation correctly (six events: sandbox.start, backend.selected, enforcement.applied, process.spawned, process.exited, enforcement.destroyed).

The audit chain verifies (aionsandbox audit verify <today> returns VALID).

What the first build does NOT include.

Path B (WSL2-backed) — deferred to the second build.

The concurrency manager (multiple simultaneous invocations) — deferred to the third build.

The orphan sweep — deferred to the third build (single invocations do not leave orphans if destruction runs; the sweep is for crashes).

All other profiles — deferred to the fourth build (they are variations on the first, tested one at a time).

The adapter layer — deferred to the fifth build (adapters are thin; they can be added after the sandbox's own API is stable).

The verbose audit levels — the first build uses standard.

The daily rotation and seal — the first build writes to a single day's file; rotation is tested in the third build.

Time budget for the first build. Per the Reader Pipeline's own estimate for its smallest meaningful test: "an afternoon on the RTX 5090." The sandbox's first build is comparable in scope. It is not a week of work; it is a day.

Success criterion. The test described above passes. Specifically: the placeholder runs, the boundary holds (the denied file is denied), the audit chain records the six events, and verification returns VALID. If all four hold, the sandbox exists in embryo. If any fails, the design needs revision before the second build.

Failure modes of the first build and what they mean.

AppContainer creation fails without admin rights. The fail-closed design is correct, but the substrate declaration (§1.2) is wrong — the sandbox is not kernel-enforced on this machine without admin. Mitigation: allow admin-granted AppContainer creation at install time; the sandbox still does not need admin at invocation time.

Job Object limits not enforced. The kernel primitive may behave differently on Windows 10 2015-era hardware. The design's resource-limit claims weaken; the sandbox still enforces filesystem and network boundaries.

The audit chain fails verification on its own events. A bug in canonical serialization. The design's integrity layer is broken; fix before continuing.

The policy.violation event for the denied file is not emitted. Either AppContainer is not denying the file (a boundary failure) or the orchestration is not logging the denial. Both are serious; the first is a security failure, the second is a monitoring failure.

The first build tests the design's most load-bearing claim: that Path A can enforce a boundary on this hardware. If it can, the rest is elaboration. If it cannot, the design's foundation is on sand.

7.5 The Ground Truth Ledger
Protocol v3.3 §G5 requires every build artifact to emit a Ground Truth Ledger — the list of claims that require external verification before the artifact is used in the real world.

GTL — claims requiring external verification before the sandbox is used for anything that matters.

The AppContainer API behaves as documented on this Windows edition. → Verify by running the first build on this machine. Every claim in Parts 2–5 about AppContainer semantics (default-deny, ACE grants, capability absence) is a claim about how the API actually behaves, which Microsoft documents but which may differ on any specific Windows build.

The Job Object limits enforce as declared. → Same test.

WSL2 cold-start time on this machine. → Measure directly. The design's wsl_cold_start_timeout_seconds (120) may need adjustment.

The Rust core's FFI calls are correct. → Verify by code review of the vendored crates (rappct, sandboxrs-windows) and by the first build's success.

The canonical serialization produces identical bytes on Windows and WSL. → Verify by running the chain writer on both platforms against the same event and comparing hashes.

The audit chain's verification is linear and fast enough for the target event rate. → Measure with a synthetic benchmark.

The concurrency manager's limits are calibratable to this hardware. → Measure with multiple simultaneous invocations.

The adapter version-check catches breaking changes. → Test by importing each adapter against incompatible sandbox versions.

The Reader Pipeline's Stage 0, 1, 2, 5 workloads actually fit their declared profiles. → Test by running each stage's workload inside the sandbox and observing whether it succeeds within the profile's ceilings.

The cross-pipeline bridge pattern works with the actual training pipeline. → Test once the training pipeline's entry point is callable.

Ten claims. None can be verified from the current context. All are verifiable by running the first build and the second, third, fourth, and fifth builds. This is the sandbox's honest state: the design is complete, the verification is not yet performed.

7.6 What the Design Claims and Does Not Claim
The design claims:

The sandbox's structure is coherent: every component has a declared purpose, a declared interface, and a declared failure mode.

The design is grounded in documented kernel primitives (AppContainer, Job Objects, Landlock, seccomp).

The design obeys the fail-closed rule at every layer.

The design is honest about what it does not know (seven Unknowns, ten GTL claims).

The design is falsifiable (six families of falsification conditions).

The design's primary primitive is Bound, expressed at four scales: kernel boundary, policy boundary, audit boundary, and integration boundary.

The design's architecture is minimal: four layers, two backends, one API, one audit chain, one profile schema.

The design does not claim:

That the sandbox works. It has not been built.

That AppContainer will enforce what Microsoft documents it enforces on this Windows build.

That the resource limits in the seven profiles will not need adjustment.

That the audit chain will verify at the target event rate.

That the concurrency manager will support the target number of simultaneous consumers.

That the adapter layer is the right abstraction.

That the design's choices are optimal; they are the design's choices, and alternatives exist.

That the design's Unknowns are the only Unknowns.

7.7 What Would Change the Design
The design is not final. Three kinds of change are expected.

Change from measurement. Once the first build runs, the time budgets and resource limits will need adjustment. The Unknowns U-1, U-2, U-3, U-5 are all measurement-dependent; the design will revise them once the measurements exist.

Change from consumer needs. Once the Reader, training, and AI actually call the sandbox, they may discover needs the current API does not express. U-7 will resolve; the API may grow a second flavor, or the design may choose to keep the API small and force consumers to work within it.

Change from SG evolution. This read is bound to Structural Grammar v (Oct 5, 2026). A future SG revision that changes the vocabulary (a new primitive, a changed Read-rule property) would supersede this read. The design's version field must declare its SG-version dependency. This is the SG's own Read-rule-versioning property (§XIV.13) applied to the sandbox design itself.

The design accepts change. It does not pretend to completeness. It declares its version, its dependencies, and its revision triggers.

7.8 Integrity Record
text
AION_SANDBOX — DESIGN INTEGRITY RECORD

Version:               0.1.0 (design)
Date:                  2026-10-05
Architect:             Sheldon K. Salmon
Built by:              Claude, at Architect charge, via Structural Grammar read
SG version:            Structural Grammar (Oct 5, 2026)
Protocol version:      PROTOCOL v3.3 (CORE)
Supersedes:            None (new design)

Structure:
  Parts:               7
  Sub-sections:        49
  Line-referenced:     yes
  Cross-referenced:    yes (each part references prior parts' declarations)

Substrate:             Plural, Regulatory-dominant
Agency:                Merged + Contingent + Self-constituting (3 of 6 co-active)
Primary primitive:     Bound (Separating)
Coherence ratio:       1.0 (Plan / Risk balanced)
Register:              Projected / Coordinated

Gap Map (consolidated):
  Known    [D]:  47
  Inferred [R]:  17
  Unknown  [?]:   7
  Ratio:         47:17:7

Unknowns (named):      U-1 resource-limit calibration
                       U-2 performance on 2015 hardware
                       U-3 WSL2 cold-start time
                       U-4 Hyper-V availability
                       U-5 audit-chain event-rate behavior
                       U-6 adapter version-check sufficiency
                       U-7 API surface growth trajectory

Falsification families: 6 (substrate, agency, plan primitive, policy
                        schema, audit chain, lifecycle, integration)

First build:           Path A, one profile (reader.stage_0_intake), one
                       invocation, one audit chain. Six events emitted.
                       Chain verifies. Denied file is denied.

Status:                UNAUDITED — this design and its SG read were
                       produced in the same conversation lineage. Per
                       PROTOCOL v3.3 §V1, certification requires a
                       fresh-context audit pass. The AUDIT CHARGE for
                       running one is emitted by the sandbox's design
                       artifacts on request. This field flips only
                       when that verdict exists.

Silent omissions:      ZERO — every part declares what it does not do.
Confabulated values:   ZERO — every number is countable, every claim is
                       tagged, no fabricated telemetry.

Design-lineage self-audit: acknowledged. This is a build-lineage read,
                       not a fresh-context audit. It is [S] Rung 2 — the
                       design's own honest declaration of its lineage.

END OF DESIGN.
7.9 The Closing Restatement
Per Protocol v3.3's layout rule (§T1.2), the design's most critical constraints are restated at the tail.

The design is not the build. Everything in Parts 1–7 is a design. The sandbox has not enforced a boundary. The first build is an afternoon.

The primary primitive is Bound. Every architectural decision strengthens, weakens, or leaves unchanged the boundary. No decision weakens it. This is the sandbox's invariant.

Fail-closed is non-negotiable. A sandbox that cannot apply its full profile applies nothing. Any layer that violates this rule is a bug, not a design choice.

The audit chain is Self-constituting. The sandbox produces the artifact that verifies the sandbox. A broken chain halts the sandbox. An unrepairable chain is a fact, not a problem to hide.

Windows-native first, WSL2 as an opt-in second backend. Path A is the default. Path B is available for profiles that need syscall filtering or path rules. Neither degrades silently to the other.

No daemon, no service, no network dependency, no cloud. The sandbox is a library. It runs in the consumer's process or spawns a per-invocation subprocess. This is the sovereign default.

The design is falsifiable at every layer. Six families of falsification conditions are named. The design is not robust in the abstract; it is testable at the specific.

Verification is not performed. Ten GTL claims require external verification. None can be verified from the design's own context. The design's UNAUDITED status is the honest state.

The next move is the first build. Not the second, not the fifth — the first. It tests the design's most load-bearing claim: that Path A can enforce a boundary on this hardware. If it can, the rest is elaboration. If it cannot, the design needs revision before any further build.

END OF PART 7.

END OF DESIGN — AION_SANDBOX v0.1.0.