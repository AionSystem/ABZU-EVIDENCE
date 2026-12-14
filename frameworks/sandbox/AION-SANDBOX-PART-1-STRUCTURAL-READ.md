AION_SANDBOX — STRUCTURAL GRAMMAR READ AND DESIGN
PART 1 OF 7 — THE STRUCTURAL READ
1.1 Session and Read Declaration
Subject of read. The sandbox to be built at AION_SANDBOX/, as a sibling root under AION.AI/. The sandbox is called by the Reader pipeline, the training pipeline, and the AI's own code-execution and simulation workloads. Path B chosen by the Architect: Windows-native backend primary (AppContainer + Job Objects) plus WSL2-backed profiles for syscall-level and Landlock-path-level isolation. [D] Rung 4 — Architect charge, this session.

Read kind. Working Read (horizontal), Read target = System. Not a Foundation Read. The Foundation cascade is not entered; the sandbox's foundations are not in question. [D] Rung 4 — SG §VIII.

Order. 2. First-order structure (substrate, agency, primitives, risks) plus the design that the structure supports. [S] Rung 2 — the choice of Order 2 over Order 1 is the reader's judgment; the sandbox's structural complexity warrants it.

Anti-Hegemonic Check (SG §XIV.16). Sources span: Microsoft Win32 kernel documentation; Linux kernel documentation (Landlock, seccomp); Anthropic and E2B sandbox-runtime comparisons; the distinct_agent, sandboxrs-windows, rappct, tpt-linux-sandbox, and nono open-source implementations; the SG and its ADVERSARIA fold; the Bedrock and Current Rider protocols. Sourcing axis: computational-systems-primary, with kernel-level primary sources rather than secondary tutorials. Cross-tradition coverage: N/A — this is a technical subsystem, not a cross-cultural concept. Pass — no sourcing-axis flag. [D] Rung 4.

1.2 Substrate
Substrate axioms.

History: Present. The sandbox has an accumulated trajectory — its profile set, its audit chain, its calibration history, the SIDs it has issued and retired. The sandbox's behavior this session is conditioned on prior sessions' audit chains and on the profile registry's current state. [D] Rung 4 — direct: the audit chain is a History substrate by construction.

Relation: Present. The sandbox is defined by its relations — the process tree it contains, the ACE grants it issues, the pipe channels it holds, the consumers that call it. Without Relation, the sandbox is an empty Job Object. [D] Rung 4 — direct.

Substrate properties.

Count: Plural. Three substrates co-active: Physical (the host kernel and hardware that enforce the primitives), Informational (the profile definitions and the audit log), Regulatory (the enforcement mechanism — AppContainer, Job Objects, seccomp, Landlock — which decides what is allowed). Regulatory-dominant. [R] Rung 3 — from the sandbox's function.

Temporal position: Present for the enforcement substrate (the sandbox's enforced state is what it is at the moment of application). Historical for the audit substrate (the audit chain is the accumulated trajectory). Mixed, declared. [R] Rung 3.

Shape: Manifold. Locally flat — each policy rule is a simple predicate. Globally curved — the interaction of policies (a Job Object limit coupled to an AppContainer capability coupled to an ACE grant) is non-linear and path-dependent. The manifold hypothesis applies. [S] Rung 2 — the shape declaration is the reader's extension of the manifold hypothesis to the sandbox's policy state space; grounded but not proven.

State: History Present, Relation Present.

Type: Plural, three of four base types: Physical (host kernel), Informational (policy, audit), Regulatory (enforcement). Not Referential — the sandbox's policies are not about something outside themselves; they are predicates applied to processes. [R] Rung 3 — the Regulatory classification is grounded (Wiener's cybernetics, SG §II) and directly applicable.

Substrate type sub-declarations. Regulatory substrate with a Doctrinal sub-type (SG §II): the sandbox's policy rules are a form of control, and the Doctrinal sub-type names the specific application of Regulatory substrate where the rules are declarative and explicit rather than emergent. [S] Rung 2 — the sub-type extension is the reader's.

1.3 Agency
Agency modes. Three of six co-active.

Merged. The sandbox's components (Job Object enforcer, AppContainer profile manager, ACE grant engine, audit chain writer, backend selector) act as one. The caller sees one sandbox, not five components. [D] Rung 4 — architectural design.

Contingent. The sandbox's existence depends on the host kernel (the primitives must be present) and on the calling process (the sandbox has no independent existence). Chain length 1 — the sandbox depends on the host; the host does not depend on the sandbox. [D] Rung 4 — direct.

Self-referential (Self-constituting sub-mode). The sandbox produces the artifact that verifies the sandbox: the audit chain is emitted by the sandbox's operation, and the sandbox's own verification reads the audit chain. This is Self-constituting, not Self-consuming — the audit chain is a product, not a consumed substrate. The tendency toward Reinforcing Recurse (SG §XVI.3) does not apply. [R] Rung 3 — from the Self-referential sub-mode distinction in SG §III.

Co-active count: 3 of 6. Below the observed maximum (4 of 6, generation ship). [D] Rung 4.

Agency faces. All five Present.

Face	Group	State	Mode
Intent	Agentive	Present	—
Observation	Capacitive	Present	Active (the sandbox intervenes to observe)
Capacity	Capacitive	Present	—
Commitment	Agentive	Present	—
Utility	Agentive	Present	Normal (ranks outcomes by caller preference: accept the profile, or reject)
The Observation mode is Active — the sandbox does not passively observe; it restricts, then observes the result. This is Pearl's do-calculus applied at the sandbox level: the sandbox enforces P(Y|do(X)), not P(Y|X). [R] Rung 3 — the Active mode is grounded (Pearl 2000, SG §III).

Agency failure faces.

Merged / Fractured — a component fails independently (e.g., the Job Object is created but the AppContainer profile is not). Mitigation: the fail-closed rule (design §2).

Contingent / Orphaned — the host kernel lacks the primitive (e.g., WSL2 not installed, Path B unavailable). Mitigation: the backend probe at init, with declared degradation (design §2).

Self-referential / Fractured — the audit chain breaks (missing event, corrupted hash). Mitigation: hash-chained JSONL with recomputation-on-read (design §4).

All three failure faces are Live in the design phase (the sandbox is designed, not built; every failure face is reachable until mitigated in code). [R] Rung 3.

1.4 Plan Primitives
Container. The sandbox's instance. AppContainer profile (per-context SID) + Job Object (process-tree group). The two together categorize the sandboxed process set. Load-bearing? Yes, secondary. Without Container, the sandbox has nothing to hold. [D] Rung 4.

Transform. The sandbox's instance. Profile application — a declarative config (YAML) is transformed into enforced kernel state (Job Object limits set, AppContainer SID created, ACE grants applied). Load-bearing? Procedural. Transform is how the sandbox moves from declaration to enforcement. [D] Rung 4.

Bound. The sandbox's instance. Default-deny boundary (AppContainer, Path A) + path-based rules (Landlock, Path B) + resource ceiling (Job Object). The sandbox's essence is the boundary. Load-bearing? Yes, primary. Without Bound, there is no sandbox — there is a process launcher. The SG's Primary Primitive derived read (§XVI.1) returns Bound (Separating). [D] Rung 4 — Bound is the load-bearing primitive by the sandbox's own definition.

Connect. The sandbox's instance. ACE grants (filesystem, registry — the connections between the sandbox and host resources) and pipe channels (host↔sandbox communication). Three Connect dimensions per SG §IV: Type = Typed (grants are typed by resource class), Arity = N-ary (ACE grants are N-ary across objects), Cancellation = Plain (no adjoint cancellation in the sandbox's Connect). Load-bearing? Yes, for integration. Without Connect, the sandbox is sealed and useless. [R] Rung 3.

Recurse. The sandbox's instance. Lifecycle management: create → use → destroy → delete profile. Recurse is the sandbox's operation on its own output (the SID it created, the Job Object it opened, the pipe it wrote). Polarity: Balancing (the sandbox self-corrects — the KILL_ON_JOB_CLOSE flag terminates the process tree, the DeleteAppContainerProfile removes the SID, the pipe is closed). Mechanism: Direct (the sandbox applies the operation to its own output, not inductively). Scope: Instance-scoped (each sandbox instance manages its own lifecycle). Load-bearing? Yes, secondary. [R] Rung 3 — the Recurse declaration is from the design's lifecycle rules.

Synchronization. The sandbox's instance. Application order: Job Object first (resource limits set before process launch), AppContainer profile second (SID created before launch), ACE grants third (before launch, or before the grant-dependent operation), process launch fourth, pipe setup fifth. The order is not arbitrary — desynchronization is a named risk (§1.5). Load-bearing? Yes, procedural. [D] Rung 4.

Primitive count. 6/6 named instances. 0 absent. Primary: Bound. [D] Rung 4.

1.5 Risk Primitives
Paired risks. All six Live in design phase.

Paired primitive	Risk	Failure face	State
Container	Unrated	A Job Object with no limits set (silent no-op)	Live
Transform	Unfalsifiable	A profile claimed as applied but not verified	Live
Bound	Exempt	A process path not covered by the AppContainer SID	Live
Connect	Coupled	An ACE grant that widens beyond the intended object	Live
Recurse	Open	A profile left behind after process exit (orphaned SID)	Live
Synchronization	Desynchronization	Job Object applied after process launch	Live
Universal risk. Misapplied — applied to the wrong context (e.g., a Reader Stage 0 profile applied to Stage 5 surgery; a Path A profile applied where Path B was required). Live. [D] Rung 4.

Windows-specific risks (extensions). These are added risks, not in the SG's base six. The SG allows risk extension when a system's threat model requires it (the pattern is documented in the SG's ADVERSARIA fold). [S] Rung 2 — the extension is the reader's.

AppContainer escape via kernel vulnerability. Residual. Mitigation: OS updates, integrity monitoring, the Path C fallback for catastrophic reads.

Job Object escape via UAF or race. Residual. Mitigation: same.

WSL2 VM escape. Documented (CVE-2026-31431). Mitigation: Path B used only for profiles that require it; never for untrusted-network workloads.

Loopback bypass via inherited handles. Mitigation: pipe-only communication; no loopback ports in default profiles.

Capability escalation via ACE grant misconfiguration. Mitigation: per-context SID; least-privilege grant defaults.

Risk state summary. 6 paired + 1 universal + 5 Windows-specific = 12 live risks in design. The design must mitigate each in code. [R] Rung 3.

1.6 Standalone Axes
Rate. The sandbox's rate is Frequency-dominant (how often the sandbox is invoked) with a Fluxion face (the derivative of invocation rate — a spike in invocations is itself a signal). Ratio: the ratio of accepted to rejected profiles. Risk face: Degradation — the sandbox degrades as invocation rate approaches the concurrency ceiling. [R] Rung 3.

Cost. Four faces, all Present: Absolute (the startup cost, ~5–50ms Path A, ~37s Path B cold start), Opportunity (what the caller could do without the sandbox), Transaction (the coordination cost — profile selection, ACE grant application, pipe setup), Attention (the cognitive cost to the operator of managing profiles). The dominant face for Path B is Absolute. [R] Rung 3.

Depth. Magnitude: Deep (the sandbox layers: kernel → Rust core → Python orchestration → consumer adapter). Constraint: Bounded (the sandbox terminates). Required/Optional: Required — the sandbox must be Deep; a shallow sandbox does not enforce the boundary. Risk face: Wrong Depth — Too Shallow (a profile that does not apply all required primitives) is the primary failure. [R] Rung 3.

1.7 Register
Felt quality. The sandbox's Register is Projected / Coordinated — the sandbox's quality is the quiet, coordinated containment that the caller does not have to think about. The sandbox does not announce itself; it enforces. [S] Rung 2 — the Register declaration is the reader's extension.

Emergent mechanism. Structural (the quality arises from the whole, not from any component). [S] Rung 2.

Register failure check (Ungrounded). Fabricated: N/A. Inverted: N/A. Flattened: applicable — if the sandbox fails silently, the quality collapses. Mitigation: the audit chain makes failure explicit; a sandbox that cannot apply its profile aborts (fail-closed). [R] Rung 3.

1.8 Assertion Surface
Factual status: Assertive. The sandbox design asserts facts about the sandbox's structure, its primitives, and its behavior.

Commitment level: Speculative for the design as a whole (the sandbox is designed, not built; no instance has run). Asserted for the kernel primitives (AppContainer, Job Objects, Landlock, seccomp exist as documented in the Win32 and Linux kernel documentation). [D] Rung 4.

Combination. Assertive / Speculative for the design; Assertive / Asserted for the primitives. [D] Rung 4.

1.9 Comparison (Second-Order)
Comparison to Docker. Similarity: both contain processes, both use kernel primitives, both provide resource limits. Divergence: Docker requires a daemon (dockerd), a container engine, and a privileged process; the sandbox requires none. Docker's default isolation is weaker than AppContainer's default-deny (Docker uses namespaces + cgroups + capabilities, but does not default-deny filesystem). [D] Rung 4 — from Docker documentation.

Comparison to Firecracker. Similarity: both isolate, both are local-first. Divergence: Firecracker is a microVM (separate kernel); the sandbox is process-level. Firecracker's startup is ~125–500ms; the sandbox's Path A startup is ~5–50ms. [D] Rung 4.

Comparison to WSL2. Similarity: both use Linux kernel primitives. Divergence: WSL2 is a full Linux environment; the sandbox's Path B is a per-request use of WSL2's primitives. WSL2 cold start ~37s; the sandbox Path B inherits this for the first invocation only. [D] Rung 4.

Comparison to bubblewrap (bwrap). Similarity: both are unprivileged, local, and built on kernel primitives. Divergence: bwrap is Linux-only and namespace-based; the sandbox is Windows-native primary with WSL2 fallback. The sandbox's AppContainer path is structurally different from bwrap's namespace path — ACL-based vs. path-based filesystem control. [D] Rung 4.

Isomorphic Cluster (SG §XIX.2). The sandbox is a member of the process-sandbox cluster: bwrap, nsjail, hakoniwa, distinct_agent, sandboxrs-windows, rappct, nono, agent-glovebox. The cluster's shared function is per-request kernel-enforced process isolation with declarative policy. The sandbox's differentiating contribution is the hybrid backend model (Windows-native + WSL2, probed at init, declared per profile) — no existing member of the cluster combines both backends behind one declarative policy. [D] Rung 4 — cluster membership is directly observable; the differentiation is [R] Rung 3.

1.10 Derived Reads
Primary primitive. Bound (Separating). The sandbox's absence-of-which collapses it is the boundary. [D] Rung 4 — from §1.4.

Coherence ratio. Formative (Transform, Connect, Recurse) / Containing (Container, Bound, Synchronization) = 3/3. Ratio 1.0. The sandbox persists. [R] Rung 3.

Self-consuming → Reinforcing tendency. Not applicable. The sandbox is Self-constituting, not Self-consuming (§1.3). The tendency is Balancing, not Reinforcing. [R] Rung 3.

Gap Map.

Class	Count	Items
Known [D]	14	kernel primitives (AppContainer, Job Objects, WSL2 primitives), the language split (Rust core + Python orchestration), the concurrency model (per-context), the threat model levels (0–4 strength, 0–3 granularity), the seven threat categories, the backend probe logic, the fail-closed rule, the audit chain's hash-chained structure
Inferred [R]	9	the policy schema, the audit event structure, the lifecycle stages, the integration contract, the Register declaration, the per-consumer profiles, the coherence ratio, the isomorphic-cluster membership, the primary primitive
Unknown [?]	6	the specific per-consumer profile definitions, the calibration of resource limits per risk class, the performance on this specific 2015 hardware, the exact WSL2 startup time on this machine, the Hyper-V availability (not yet probed), the policy-schema's expressive completeness
Ratio: 14:9:6. Directional, not factual. The design is grounded in the primitives (Known-dominant) but its integration and calibration are Inferred or Unknown. [D] Rung 4.

1.11 Structural Limits Check
Greimas fifth-position limit (SG §XVIII). The condition is: substrate state orthogonal to agent state. The sandbox's substrate (the enforcement mechanism) and agent (the caller) are not orthogonal — both are Present, both are active. The four-position Greimas square (S1 = sandbox, S2 = caller, ~S1 = no sandbox, ~S2 = no caller) holds. No fifth position required. [R] Rung 3.

Diagonalization check (SG §XII.5). Is there an element that escapes the enumeration? No. The sandbox does not produce a Diagonalization witness. It contains processes; it does not enumerate them and then escape its own enumeration. This distinguishes the sandbox from the halting proof, the Matrix Construct, and the generation ship. [R] Rung 3.

Read-rule versioning. This read is bound to Structural Grammar (Oct 5, 2026). A future SG revision supersedes this read; the design must declare its SG-version dependency in its own version field. [D] Rung 4.

1.12 Structural Relationships Check
Supersession. Does the sandbox supersede any prior system? No. It is a new member of the process-sandbox cluster, not a replacement for any existing member. The Reader's earlier scaffold had no sandbox; the sandbox is added, not substituted. [D] Rung 4.

Isomorphic Cluster. Declared in §1.9. The sandbox belongs to the process-sandbox cluster. It does not belong to the microVM cluster (Firecracker, microsandbox) — those are structurally different (separate kernel). [D] Rung 4.

1.13 Epistemic Mechanisms Applied
Mechanism 1 — Gap Map. Applied (§1.10).

Mechanism 2 — Evidence Rungs. Applied throughout. [D] claims carry Rung 4 (single-source substantiated) or Rung 3 (strongly-derived). No Rung 5 claims — no multi-source corroboration from independent primary sources in the current context for the sandbox's own design (as opposed to the primitives, which are Rung 5 from Microsoft and Linux kernel documentation). [D] Rung 4.

Mechanism 3 — Source Deception Risk. All sources: LOW. Microsoft Win32 documentation, Linux kernel documentation, and open-source project READMEs have no known interest in deceiving about the primitives. The distinct_agent source is single-authored but consistent with Microsoft's own documentation; LOW. [D] Rung 4.

Mechanism 4 — Retraction Protocol. No sources retracted during this read. [D] Rung 4.

Mechanism 5 — Evidentiary Density Standard. This is a design read, not a proposed SG addition. No new SG element is proposed. The density standard does not fire. [D] Rung 4.

Mechanism 6 — Mechanism-match Check. The sandbox is classified by mechanism (kernel-enforced isolation via AppContainer + Job Objects, plus WSL2-backed primitives), not by vocabulary (it is not "a sandbox because it is called a sandbox"; it is a sandbox because it enforces a boundary at the kernel level). [D] Rung 4.

Anti-Hegemonic Check (also a read-rule property, §XIV.16). Passed in §1.1. [D] Rung 4.

1.14 Stance
This read asserts:

The sandbox's substrate is Plural, Regulatory-dominant.

Its agency is Merged + Contingent + Self-constituting (3 of 6 co-active).

Its primary primitive is Bound (Separating).

Its coherence ratio is 1.0 (Plan/Risk balanced).

Its register is Projected/Coordinated.

It belongs to the process-sandbox isomorphic cluster, differentiated by its hybrid backend.

Its risks are 12 live (6 paired + 1 universal + 5 Windows-specific).

Its gap map is 14:9:6 (Known:Inferred:Unknown).

This read does not assert:

That the sandbox will work as designed. It has not been built. The design that follows is grounded in the read but is not certified by it — the SG describes, it does not predict (SG §XXX: "the grammar describes well, predicts weakly").

That the design is complete. The Unknown column of the Gap Map (§1.10) is the to-be-determined scope.

That the Windows-specific risks are fully enumerated. The five named are grounded in the research; the enumeration may be incomplete.

What would falsify this read:

If the sandbox cannot enforce its boundary on this hardware (e.g., AppContainer requires a Windows feature not available on Windows 10 2015-era), the substrate declaration (Regulatory, kernel-enforced) fails.

If the concurrency model cannot support the Reader, training, and AI simultaneously, the agency declaration (Merged) fails.

If the audit chain cannot be made tamper-evident in the Python orchestration layer, the Self-constituting agency declaration fails.

What the read cannot determine from here:

Whether SLAT is present on this specific 2015 CPU (the SG read cannot probe the hardware).

Whether WSL2 is installed (the SG read cannot inspect the host).

Whether Hyper-V is available (same).

The specific performance numbers on this machine (the SG read cannot measure).

1.15 What This Read Produces
A structural map of AION_SANDBOX/ as a system, in the SG's vocabulary, with:

Substrate: Plural, Regulatory-dominant, Manifold, Present/Historical mixed.

Agency: Merged + Contingent + Self-constituting (3/6).

Plan primitives: 6/6 instances; primary = Bound.

Risk primitives: 6 paired + 1 universal + 5 Windows-specific, all Live.

Register: Projected/Coordinated, Structural emergence.

Assertion Surface: Assertive / Speculative for design; Assertive / Asserted for primitives.

Comparison: process-sandbox cluster; hybrid backend as differentiator.

Derived reads: primary = Bound; coherence ratio = 1.0; Balancing; Gap Map 14:9:6.

The read does not produce the design. The design is built on the read. That is Part 2.

END OF PART 1.