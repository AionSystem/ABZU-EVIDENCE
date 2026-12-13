AION_SANDBOX — STRUCTURAL GRAMMAR READ AND DESIGN
PART 5 OF 7 — LIFECYCLE
5.0 What Part 5 Does
Parts 2–4 declared the sandbox's static structure: architecture, policy schema, audit chain. Part 5 declares the sandbox's dynamic structure — what happens between the moments when a caller requests a sandbox and when the sandbox has been fully destroyed, with all side effects cleaned up.

Lifecycle is a Recurse primitive (§1.4): the sandbox operates on its own output. The creation produces an AppliedSandbox handle; the handle's lifecycle ends with the handle's destruction; the destruction emits the final audit event. The Recurse is Balancing — the sandbox self-corrects toward a clean state — and Direct — each stage applies the operation to its own output, not inductively (§1.4).

The lifecycle has four phases and seven state transitions. Every transition is logged. Every failed transition is fail-closed.

5.1 The State Machine
The sandbox has nine states. Transitions are declared; undeclared transitions are bugs.

text
         ┌──────────────────────────────────────────────────┐
         │                                                   │
         ▼                                                   │
    [UNINITIALIZED] ──init──▶ [PROBING] ──probe_done──▶ [READY]│
                                                          │  │
                                                          │  │
                                        request ──────────┘  │
                                                          │  │
                                                          ▼  │
                                                     [ADMITTED]
                                                          │
                                                          ▼
                                                     [APPLYING] ──fail──▶ [FAILED]
                                                          │
                                                          ▼
                                                      [RUNNING]
                                                          │
                                            ┌─────────────┼─────────────┐
                                            │             │             │
                                            ▼             ▼             ▼
                                       [EXITED]      [KILLED]      [TIMEOUT]
                                            │             │             │
                                            └─────────────┼─────────────┘
                                                          │
                                                          ▼
                                                     [DESTROYING]
                                                          │
                                                          ▼
                                                      [DESTROYED] ──▶ back to [READY]
States.

UNINITIALIZED — the process has started; the sandbox module has not yet run its initialization.

PROBING — the backend probe is running. No sandbox invocation is admitted.

READY — the sandbox is initialized and accepts requests.

ADMITTED — a request has been admitted by the concurrency manager; a context handle has not yet been created.

APPLYING — enforcement is being applied. This is the risk window (partial application is possible; the fail-closed rollback rule applies).

FAILED — application failed; the context has been rolled back; the audit chain records the failure.

RUNNING — enforcement is fully applied; processes are executing inside the sandbox.

EXITED — the last process exited normally.

KILLED — a process was killed by the sandbox (resource limit, policy violation, or signal).

TIMEOUT — the wall-clock limit was reached.

DESTROYING — the sandbox is being destroyed; rollback of enforcement is in progress.

DESTROYED — the sandbox is fully destroyed; the admission ticket is released; the audit chain records the destruction.

Terminal states per invocation. FAILED, DESTROYED. Every invocation ends in one of these two. No invocation lingers.

Process-level state. The [ADMITTED] and [APPLYING] states are per-invocation. The [UNINITIALIZED], [PROBING], and [READY] states are per-process (the orchestration process). A single orchestration process is in [READY] while individual invocations cycle through [ADMITTED] → [APPLYING] → [RUNNING] → [DESTROYING] → [DESTROYED] independently. [R] Rung 3.

5.2 Phase 1 — Initialization
Triggered by. The orchestration process's first call to any sandbox API. Runs once per process lifetime.

Steps.

I-1. Acquire the process lock. A file lock at AION_SANDBOX/runtime/orchestration.lock. If the lock is held by a live process, the orchestration refuses to initialize (fail-closed — two orchestration processes writing the audit chain would produce interleaved events and break sequence monotonicity). If the lock is held by a dead process (the lock file's PID is not in the process table), the orchestration reclaims the lock and logs orphan.lock_reclaimed. [R] Rung 3.

I-2. Ensure directory structure. Verify that AION_SANDBOX/audit/chain/, audit/seals/, audit/breaks/, audit/genesis/, runtime/, profiles/, policies/seccomp/, and config/ exist. If any is missing, create it with default permissions. This is the sandbox's first act; no enforcement decision depends on it. [S] Rung 2.

I-3. Verify genesis record. If audit/genesis/GENESIS.json exists, load and verify its hash. If the file does not exist, write it (this is the sandbox's first-ever startup). The genesis write is one-shot: the file is created with the O_CREAT | O_EXCL flag; if the file already exists, the write fails and the orchestration uses the existing genesis. [D] Rung 4.

I-4. Probe backends. Call probe() on WindowsBackend and WslBackend. The probes are defined in §2.3. The result is cached for the process lifetime; re-probing requires an explicit Sandbox.probe() call. [D] Rung 4.

I-5. Load profiles. Scan AION_SANDBOX/profiles/, load each .yml file, validate against V-1 through V-12 (§3.5), and register in the profile registry. If any profile fails validation, the orchestration logs profile.rejected and continues — a single invalid profile does not halt the sandbox (the invalid profile is unusable but the rest are). This is the one place where the fail-closed rule does not halt; the reason is that profiles are independent artifacts, and one bad profile is not evidence that the sandbox itself is compromised. [R] Rung 3.

I-6. Initialize concurrency manager. Read config/concurrency.yml, set the ceilings, and open the admission queue. Verify that the current process count is below the ceiling; if above, wait for the previous process's sandboxes to be cleaned up, with a wall-clock timeout of init_cleanup_timeout_seconds (default 60). On timeout, the orchestration fails to start; the operator is instructed to investigate. [R] Rung 3.

I-7. Initialize audit chain. Open the current day's .jsonl file for append. Verify its last event (if any) chains correctly from the previous day's seal (or the genesis record, if this is the first day). If verification fails, the orchestration proceeds to [FAILED_INIT] (a distinct state not shown in the main diagram — the sandbox is running but the audit chain is broken). In this state, the sandbox refuses all new requests until the operator resolves the break per §4.9. [R] Rung 3.

I-8. Sweep orphans. Run the orphan cleanup (§5.7) once. This handles the case where a prior orchestration process crashed without cleanup. [R] Rung 3.

I-9. Transition to READY. Log sandbox.start with {profile_required_capabilities: null, priority: null, consumer_requested: "orchestration_init"}. The orchestration is now ready to accept requests.

Time budget. Initialization is expected to complete in under 5 seconds on the target hardware, excluding orphan sweep (which may take longer if many orphans exist). This is a declared expectation, not a measured value. If initialization exceeds init_warn_seconds (default 30), the orchestration logs a warning but continues. [S] Rung 2 — the specific budget is the design's; the actual time is measurement-dependent.

Failure modes. Any of I-1 through I-8 may fail. Failures during I-1, I-3, or I-7 are fatal — the orchestration refuses to start. Failures during I-2, I-5, or I-6 are non-fatal — the orchestration logs and continues. Failures during I-4 (backend probes) are non-fatal individually; a backend that fails to probe is marked Unknown and profiles that require it are rejected at load time (V-5). [R] Rung 3.

5.3 Phase 2 — Request Admission
Triggered by. A consumer's call to Sandbox(profile, priority, consumer) followed by with sandbox:.

Steps.

A-1. Resolve the profile. Load the profile from the registry. If the profile is not registered, fail with ProfileNotFound. If the profile is registered but its version has been superseded and the caller requested a specific version, resolve to that version from the archive (read-only). [R] Rung 3.

A-2. Select backend. Apply §2.4's rule. If no backend satisfies the profile's required_capabilities, fail with BackendUnavailable. This is checked again at admission time (in addition to load time) because the backend availability may have changed since initialization (e.g., WSL2 was uninstalled between init and admission). [R] Rung 3.

A-3. Request admission. Call the concurrency manager (§2.5) with the priority. The manager either:

Admits — returns an admission ticket immediately. The active count is below the ceiling.

Queues — the request waits in the queue for its priority. If the wait exceeds interactive_wait_ms (500, interactive), batch_wait_ms (30000, batch), or the request is deferred (indefinite), the behavior depends on priority.

Rejects — the priority's wait budget is exceeded, or the queue is full. Fail with ResourcePressure.

On admission or queue-admission, transition to [ADMITTED]. On rejection or queue timeout, remain in [READY] and raise to the caller. [D] Rung 4.

A-4. Allocate context. Create a fresh context handle:

Path A — CreateAppContainerProfile (returns a SID), CreateJobObjectW (returns a handle). Both kernel calls; both may fail. On failure, fail with ContextCreationFailed.

Path B — spawn a WSL session (wsl.exe --distribution <distro> --user <user>) with no network namespace by default. The session returns a session ID and a control pipe. On failure, fail with ContextCreationFailed.

The context allocation is logged as sandbox.start with the profile's required capabilities and the requested priority. Transition to [APPLYING]. [D] Rung 4.

Time budget. Admission + context allocation is expected to complete in under 100 ms on Path A and under 500 ms on Path B (excluding WSL cold-start, which may take significantly longer, see §5.4). [S] Rung 2.

5.4 Phase 3 — Enforcement Application
Triggered by. Successful context allocation.

Steps. The seven-step application sequence from §3.6:

E-1. Job Object limits (Path A) / cgroup limits (Path B).

Path A: SetInformationJobObject with JOBOBJECT_EXTENDED_LIMIT_INFORMATION set to the profile's max_memory_mb, max_cpu_percent, max_processes, and JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE.

Path B: write the cgroup's memory.max, cpu.max, pids.max files. For session mode (WSL), the parent WSL session's cgroup is created via unshare --cgroup and the limits applied.

Failure: EnforcementFailed { component: "resource_limits", error_code, error_message }. Roll back prior steps.

E-2. AppContainer profile (Path A) / no equivalent (Path B).

Path A: CreateAppContainerProfile (already created in A-4). Verify the profile exists by DeriveAppContainerSidFromAppContainerName. Attach the profile's SID to the process token at spawn time (E-5).

Path B: no AppContainer equivalent. The WSL session's filesystem isolation is enforced by Landlock at E-6.

Failure: EnforcementFailed { component: "appcontainer_profile" }.

E-3. ACE grants.

Path A: for each host path in filesystem_grants.read_only and filesystem_grants.read_write, call SetEntriesInAcl and SetNamedSecurityInfo to grant the AppContainer SID the appropriate access rights (GENERIC_READ for read-only, GENERIC_READ | GENERIC_WRITE for read-write). The grants are additive — they do not revoke existing ACLs; the AppContainer's default-deny covers everything not explicitly granted.

Path B: for each host path, apply Landlock rules. Read-only paths become LANDLOCK_ACCESS_FS_READ_FILE | LANDLOCK_ACCESS_FS_READ_DIR | LANDLOCK_ACCESS_FS_EXECUTE rules with LANDLOCK_RULE_PATH_BENEATH. Read-write paths add LANDLOCK_ACCESS_FS_WRITE_FILE | LANDLOCK_ACCESS_FS_REMOVE_FILE | LANDLOCK_ACCESS_FS_REMOVE_DIR | LANDLOCK_ACCESS_FS_MAKE_CHAR | .... Deny paths override.

Failure: EnforcementFailed { component: "filesystem_grants", path, error_code }. Roll back prior steps, including E-1 and E-2.

E-4. Network rules.

Path A: if network.mode == "none", no action (AppContainer default-deny covers it). If loopback_only, call CheckNetIsolation LoopbackExempt -a -n=<package-name> for the AppContainer profile. If outbound_allowlist, add Windows Firewall outbound rules per endpoint, scoped to the AppContainer SID; log each rule's creation. If full, log a policy.violation event with {attempted_action: "network.mode=full", denied_by: "profile_declaration"} — the sandbox does not silently apply full; it records the exception and applies an empty firewall (full network) with the record as evidence.

Path B: if none, no network interfaces in the namespace (the default). If loopback_only, bring up lo but not external interfaces. If outbound_allowlist, install iptables rules in the namespace. If full, no iptables rules.

Failure: EnforcementFailed { component: "network", rule, error_code }. Roll back prior steps, including removing any firewall rules added.

E-5. Registry grants (Path A only).

For each registry key in registry_grants.read_only and read_write, apply ACL grants using SetNamedSecurityInfo with the registry key's security descriptor. Same additive model as E-3.

Path B: no-op (Windows registry not present in WSL).

Failure: EnforcementFailed { component: "registry_grants", key, error_code }. Roll back prior steps.

E-6. WSL rules (Path B only).

Apply the named seccomp profile from policies/seccomp/<profile>.bpf via seccomp(SECCOMP_SET_MODE_FILTER, 0, &prog).

Apply the Landlock ruleset via landlock_create_ruleset, landlock_add_rule (per path grant), and landlock_restrict_self.

Both require prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0) first.

Failure: EnforcementFailed { component: "wsl_rules", subcomponent: "seccomp|landlock", error_code }. Roll back prior steps (destroys the WSL session, removes the AppContainer profile if Path A crossed over — never happens in practice; Path B does not use AppContainer).

E-7. Mark applied.

Write enforcement.applied event with the applied components list and the order.

Transition to [RUNNING].

Rollback on failure. If any of E-1 through E-6 fails, the orchestration executes the reversal sequence in reverse order:

Destroy WSL rules (E-6 rollback) — tear down the seccomp filter and Landlock ruleset (or simply destroy the WSL session, which discards them).

Revoke registry grants (E-5 rollback) — restore the original security descriptors.

Remove network rules (E-4 rollback) — remove firewall rules added by E-4, remove loopback exemption.

Revoke ACE grants (E-3 rollback) — restore the original ACLs on the granted paths.

Delete AppContainer profile (E-2 rollback) — DeleteAppContainerProfile.

Destroy cgroup / Job Object (E-1 rollback) — for Path A, close the job handle; for Path B, cgroup.rmdir.

Then transition to [FAILED], log enforcement.failed with rollback_performed: true, and release the admission ticket. [D] Rung 4 — the rollback sequence is the inverse of the application sequence; the correctness relies on the primitives' documented reversal semantics.

Time budget. Path A: under 200 ms for typical profiles. Path B: under 500 ms for typical profiles, plus WSL cold-start (see §5.9). These are declared expectations, not measured values. [S] Rung 2.

5.5 Phase 4 — Process Spawn and Execution
Triggered by. A call to sandbox.run(cmd, ...) from an admitted context in [RUNNING] state.

Steps.

P-1. Resolve the command. The command is a list of strings (["python", "-m", "reader.stage_0.validate", "--container", path]). The orchestration does not shell-interpret the list — no /bin/sh -c, no cmd.exe /c. This prevents shell-injection as a vector. [D] Rung 4.

P-2. Resolve the executable. Find the executable on the sandbox's PATH (not the host's PATH). If the executable is not present in the sandbox's view (because its path is not granted), fail with ExecutableNotFound. [R] Rung 3.

P-3. Hash the command. Compute sha256(canonical_serialize(cmd_list)). This is what is logged; the command itself is not. [D] Rung 4.

P-4. Spawn.

Path A: CreateProcessAsUserInSandbox with the AppContainer SID from E-2, the Job Object from E-1, and the executable from P-2. The process inherits the token; the token carries the AppContainer SID and the LowBox integrity level. CREATE_SUSPENDED is used first, then the process is assigned to the Job Object (in case AssignProcessToJobObject needs to happen after creation), then ResumeThread.

Path B: wsl.exe --distribution <distro> --exec <cmd> with stdin/stdout/stderr pipes inherited. The WSL session's seccomp filter and Landlock rules apply to the spawned process (inherited from the session via prctl(PR_SET_SECCOMP) and landlock_restrict_self being process-scoped, not session-scoped — the wrapper re-applies them at spawn).

P-5. Log spawn. Emit process.spawned { pid, command_hash }.

P-6. Monitor.

Wall-clock limit: the orchestration tracks elapsed time; on reaching max_wall_seconds, it kills the process (P-7) with reason timeout.

Memory limit: enforced by the Job Object (Path A) or cgroup (Path B). On exceed, the kernel kills the process with OOM; the orchestration logs resource.limit_reached { limit_name: "memory", action: "killed" }.

CPU limit: enforced by the Job Object's CpuRateControlInformation (Path A) or cgroup's cpu.max (Path B). On exceed, the kernel throttles; throttling is logged if it exceeds throttle_warn_fraction (default 0.5 = 50% throttled).

Process count: enforced by ActiveProcessLimit (Path A) or pids.max (Path B). On exceed, kernel kills the offending process; orchestration logs resource.limit_reached { limit_name: "processes", action: "killed" }.

P-7. Kill.

Path A: TerminateProcess on the target PID, then (if needed) TerminateJobObject for the tree.

Path B: SIGKILL to the process, then SIGKILL to the session's process group.

Log process.killed { pid, signal, reason }.

P-8. Capture exit.

Read stdout/stderr (if configured to capture). Compute hashes if audit.log_stdout is set.

Read the exit code. Log process.exited { pid, exit_code, duration_ms, stdout_hash?, stderr_hash? }.

Transition to [EXITED], [KILLED], or [TIMEOUT] based on the exit condition.

P-9. Return. The run() call returns a RunResult object with exit_code, stdout, stderr, duration_ms, killed_by (None if normal exit).

Time budget. Spawn is expected to complete in under 50 ms on Path A and under 300 ms on Path B (excluding the WSL session cold-start, already paid at admission). Execution time is the workload's. [S] Rung 2.

5.6 Phase 5 — Destruction
Triggered by. Exit of the with sandbox: context manager. This is the normal-path trigger. Exceptional triggers: process crash (handled by the kernel via KILL_ON_JOB_CLOSE), operator signal (SIGINT), or the orchestration's own shutdown.

Steps.

D-1. Stop all processes. If any process is still running (misbehaving workload, spawned child not yet reaped), kill the process tree. Path A: TerminateJobObject. Path B: SIGKILL to the session's process group. Log process.killed per killed process.

D-2. Revoke enforcement. Reverse-order rollback of E-7 through E-1:

Destroy WSL rules (Path B).

Revoke registry grants (Path A).

Remove network rules.

Revoke ACE grants.

Delete AppContainer profile (Path A).

Destroy cgroup / close Job Object handle.

D-3. Release admission ticket. Return the ticket to the concurrency manager. The active count decrements; the next queued request is admitted.

D-4. Log destruction. Emit enforcement.destroyed { reason: "normal" | "crash" | "timeout" | "operator", duration_ms }.

D-5. Transition to [DESTROYED]. The context handle is now invalid; further calls on it fail with SandboxDestroyed.

D-6. Cleanup audit resources. If the audit chain's write handle was opened per sandbox, close it. (In the current design, the audit chain handle is per-orchestration-process, not per-sandbox, so this step is a no-op. It exists for future flexibility.)

D-7. Return to [READY]. The orchestration process is ready for the next request.

Time budget. Destruction is expected to complete in under 300 ms. Path B destruction includes tearing down the WSL session, which may take longer if the WSL VM is being shut down entirely (rather than just the session). [S] Rung 2.

Idempotence. The destruction sequence is idempotent: calling it on an already-destroyed sandbox is a no-op (the context handle is invalid, and the sequence detects this and returns immediately). This matters for the crash-recovery path, where the destroy sequence may be invoked twice — once by the caller, once by the orphan sweep. [R] Rung 3.

5.7 Phase 6 — Orphan Cleanup
Triggered by. Three cases:

On initialization — the orphan sweep runs once (§5.2, I-8).

On a periodic timer — every orphan_sweep_interval_minutes (default 30).

On operator request — aionsandbox audit sweep.

Orphan types and sweep rules.

Orphan type 1 — AppContainer profiles. A profile that was created but not deleted. Detection: enumerate all AppContainer profiles via GetAppContainerProfiles; filter to those whose name starts with the sandbox's prefix (aionsandbox_); check the profile's creation time (from the profile's metadata or the audit chain). Sweep rule: delete any profile older than orphan_age_minutes (default 60) that is not referenced by an active context. The active-context list is maintained by the orchestration process (in-memory); a profile not in the list is orphaned. [R] Rung 3.

Orphan type 2 — Job Objects. A job handle held by a dead process. Detection: on Path A, job handles are kernel objects; a handle held by a dead process is automatically released by the kernel (KILL_ON_JOB_CLOSE fires). No sweep needed for Path A job objects. [D] Rung 4.

Orphan type 3 — WSL sessions. A WSL session not terminated. Detection: wsl.exe --list --running shows active sessions; filter to sandbox sessions (identified by a session-name prefix); check start time. Sweep rule: terminate sessions older than orphan_age_minutes that are not in the active list. [R] Rung 3.

Orphan type 4 — ACE grants. A path whose ACL still grants the orphaned SID. Detection: for each orphaned AppContainer profile (type 1), scan the paths in AION_SANDBOX/config/tracked_paths.yml for ACEs mentioning that SID. Sweep rule: revoke the ACE. [R] Rung 3.

Orphan type 5 — Firewall rules. A firewall rule pointing to an orphaned SID. Detection: netsh advfirewall firewall show rule output, filtered to rules with the sandbox's rule-name prefix. Sweep rule: remove rules whose target SID is not in the active list. [R] Rung 3.

Orphan type 6 — Loopback exemptions. A CheckNetIsolation exemption for an orphaned SID. Detection: CheckNetIsolation LoopbackExempt -s. Sweep rule: remove exemptions for SIDs not in the active list. [R] Rung 3.

Orphan type 7 — Audit .pending files. A .pending file from a failed compression. Detection: files in audit/chain/ with a .pending suffix. Sweep rule: retry compression. If compression fails orphan_compress_retries (default 3) times, rename to audit/breaks/<date>-compression-failed.json and log. [R] Rung 3.

Orphan type 8 — Orchestration lock. The lock file from a crashed process. Detection: orchestration.lock exists; the PID recorded in the file is not in the process table. Sweep rule: reclaim (handled during initialization, §5.2 I-1).

Logging. Every orphan sweep logs orphan.swept { orphan_type, count, sample_ids }. Individual orphan cleanups are logged at standard audit level; sweeps that find zero orphans are logged only at verbose level. [S] Rung 2.

What the sweep does not do. It does not attempt to reconstruct what the orphaned sandbox was doing. The orphan is a leftover side effect; the sweep removes it. What the sandbox did is recorded in the audit chain (assuming the chain is intact); the orphan itself is not a source of information. [R] Rung 3.

5.8 Phase 7 — Crash Recovery
Four crash scenarios. Each has a procedure.

Crash 1 — Orchestration process crashes. The Python process dies without running the destroy sequence.

Effect: the audit chain's current day's file has an unflushed tail. Job Objects on Path A are released by the kernel on process death (the handles are closed, KILL_ON_JOB_CLOSE fires). AppContainer profiles remain. WSL sessions remain. ACE grants remain. Firewall rules remain.

Recovery: the next orchestration startup runs the orphan sweep (§5.7) which cleans everything. The audit chain's tail is flushed on next append (the file was opened with buffered writes; a crash loses at most the last buffer's worth of events). The events lost are reconstructible from the audit chain's source events plus the resource-limit and enforcement records. If the loss is significant, the orchestration logs chain.break_detected { detected_by: "crash_recovery" } and follows §4.9. [R] Rung 3.

Crash 2 — Rust core crashes. The core binary or the PyO3 module crashes.

Effect: identical to Crash 1 from the orchestration's perspective — the core was in the middle of an application or destruction sequence. Partial enforcement may be applied.

Recovery: the orchestration detects the core's death (via the crashed child or the FFI error), logs enforcement.failed { component: "core", error_code: "core_died" }, and proceeds with the rollback sequence using the recorded applied_components list (from the last successful event; if the crash was mid-application, some components were applied, some were not — the rollback only touches the recorded ones). Orphan sweep cleans the rest. [R] Rung 3.

Crash 3 — Host system crash. The machine loses power or blue-screens.

Effect: identical to Crash 1, but the audit chain's current day's file may be corrupted (partial write at the end). AppContainer profiles, WSL sessions, firewall rules, and ACE grants remain until the next startup.

Recovery: on next startup, the orchestration runs verification (§4.8) on the last sealed day and the current day. If the current day's last line is malformed JSON, the orchestration truncates at the last valid line, logs chain.break_detected { detected_by: "truncation" }, and follows §4.9. Orphan sweep cleans the rest. [R] Rung 3.

Crash 4 — Consumer crashes. The process calling the sandbox crashes, but the orchestration continues.

Effect: the with sandbox: block is never exited; the context manager's __exit__ is not called; the destruction sequence is not run.

Recovery: this is not detectable by the orchestration (it has no way to know the consumer is dead, short of the consumer's pipes closing). The mitigation: the with block's __exit__ runs when the Python with statement is exited, including on exception; the only case where __exit__ doesn't run is a SIGKILL to the consumer, in which case the consumer's file descriptors close (including the sandbox's control pipes), and the orchestration detects the pipe closure and proceeds to destruction as if the consumer had exited. [R] Rung 3.

Post-crash consistency. In all four cases, the audit chain records what happened to the extent that events were flushed before the crash. Events not flushed are lost — this is the design's accepted residual risk. The chain's integrity is unaffected by the loss (a truncated chain verifies as long as the truncation is at the end; a mid-chain loss triggers chain.break_detected). [D] Rung 4.

5.9 WSL2 Cold-Start Handling
Path B's cold start is a specific lifecycle concern. On a 2015-era machine, the WSL2 VM's first launch may take 30–60 seconds; subsequent launches are faster because the VM stays resident in memory (its lifetime is managed by wsl.exe's background server).

Design choices.

C-1. Do not pre-warm by default. The sandbox does not launch WSL2 proactively. If the consumer needs Path B, they pay the cold-start on their first Path B invocation. This is the sovereign default: no background processes consume resources when the sandbox is idle. [R] Rung 3.

C-2. Optional pre-warm. The consumer can call Sandbox.prewarm_wsl() to launch WSL2 in the background before the first Path B invocation. The call returns immediately; the actual warm-up happens asynchronously. The next Path B invocation is faster because the VM is already running. config/wsl.yml sets prewarm: auto | manual | off (default off). [S] Rung 2.

C-3. Reuse across invocations. The WSL2 VM is a single VM per WSL2 installation, not per sandbox. Multiple sandbox sessions share the VM but each session gets its own namespace and cgroup. The VM's lifetime is managed by WSL2's own server process; the sandbox does not shut it down after each session. The first session pays the VM boot; subsequent sessions do not. [D] Rung 4.

C-4. Timeout. If WSL2 does not become available within wsl_cold_start_timeout_seconds (default 120), the backend probe returns Unavailable { reason: "cold_start_timeout" } and profiles requiring Path B fail with BackendUnavailable. [R] Rung 3.

C-5. Fallback. If Path B is unavailable but a profile requires it, the profile is rejected at load time. If the profile's requirements can be satisfied by Path A (a rare case — few profiles need syscall filtering, and those that do can't run on Path A), the orchestration offers a fallback profile. The fallback is explicit, not silent: the consumer sees the fallback and can accept or decline. [R] Rung 3.

C-6. Measurement. The actual cold-start time on the target hardware is Unknown (§5.13). The first Path B invocation logs wsl.cold_start_measured { duration_ms } as an informational event (not a chain.break_detected). [S] Rung 2.

5.10 Upgrade
Three kinds of upgrade. Each has its own procedure.

Upgrade 1 — Core binary update. The Rust core is replaced with a new build.

Compatibility: the core's interface to the orchestration is versioned (core_api: 1.0). A new core with a higher API version is rejected by the orchestration until the orchestration is updated. A new core with the same API version is accepted.

Procedure: stop all orchestration processes (the lock, §5.2 I-1, prevents two processes). Replace the core binary. Restart. The orphan sweep cleans up any leftover contexts from the old core's sessions (which should be none, if shutdown was graceful).

Rollback: keep the previous core binary as aionsandbox-core.prev. To roll back, replace and restart.

Logged: sandbox.start { event_note: "core_upgrade", from_version, to_version }.

Upgrade 2 — Profile update. A profile file is replaced with a new version.

Compatibility: the new version's schema field must match the orchestration's supported schema. A profile with schema: "2.0" is rejected by a schema-1.0 orchestration.

Procedure: the orchestration reloads profiles at startup. In-flight invocations continue with their already-resolved profile (the resolved profile is a snapshot, not a live reference). New invocations use the new version.

Versioning semantics: per §3.8. A minor or major version bump is logged as a distinct event type (profile.superseded), and a diff of the profile is written to AION_SANDBOX/profiles/archive/<name>-<oldversion>-to-<newversion>.diff for audit review.

Rollback: restore the previous profile from profiles/archive/ and reload.

Upgrade 3 — Schema update. The profile schema itself changes (rare; e.g., new field added, or a field's semantics changed).

Compatibility: the schema version bumps (schema: "1.0" → schema: "1.1" for additive; "1.0" → "2.0" for breaking). A 1.0 orchestration rejects 1.1 and 2.0 profiles.

Procedure: upgrade the orchestration first (to accept the new schema), then reload profiles. Old profiles continue to work if their declared schema is still supported by the orchestration. If an old profile needs to run on the new orchestration, the orchestration maintains backward compatibility for at least one schema version.

Migration: a migration script under AION_SANDBOX/tools/migrate_schema.py transforms old-schema profiles to new-schema form. The script is idempotent and produces a diff.

What upgrades do not do. No automatic upgrade. No background polling for updates. Upgrades are operator-initiated. This is the sovereign default. [D] Rung 4.

5.11 Shutdown
Graceful shutdown. The orchestration receives SIGINT (Ctrl+C on Windows) or SIGTERM.

Step 1. Stop accepting new requests. Requests in the queue are rejected with ShuttingDown.

Step 2. Wait for in-flight invocations to complete, up to shutdown_grace_seconds (default 30). For each invocation, if it does not complete in the grace window, proceed to step 3 for that invocation.

Step 3. Force-destroy all remaining invocations via the destroy sequence (§5.6). This includes killing running processes.

Step 4. Seal the audit chain if it is at a day boundary, or leave it open (it will be sealed on next startup).

Step 5. Release the orchestration lock. Exit code 0.

Forced shutdown. The orchestration receives SIGKILL (or is killed via Task Manager).

No shutdown sequence runs. Orphan cleanup on next startup handles everything. Exit code is the OS's.

Host shutdown. The OS is shutting down (Windows shutdown /s, power button, etc.).

Windows sends WM_QUERYENDSESSION to processes with windows; console processes get CTRL_CLOSE_EVENT (a form of SIGINT). The orchestration handles it as graceful shutdown with a shortened grace window (shutdown_grace_seconds_os default 5). If the OS proceeds to forced shutdown, the crash-recovery path applies on next boot.

Logged: sandbox.start { event_note: "host_shutdown", graceful: bool }.

Unclean shutdown detection. On the next startup, if the previous shutdown did not complete (no chain.rotated event for the previous day, no clean shutdown note), the orchestration logs sandbox.start { event_note: "unclean_previous_shutdown" } and runs the orphan sweep with elevated log level. [R] Rung 3.

5.12 The Full Lifecycle in One Pass
A single sandbox invocation, from request to destruction:

text
t=0ms      consumer calls Sandbox(profile, priority, consumer)
t=1ms      orchestration resolves profile, selects backend
t=2ms      concurrency manager admits (or queues)
t=3ms      context allocated (Path A: AppContainer + Job Object; Path B: WSL session)
t=4ms      enforcement applied (E-1..E-7)
t=15ms     enforcement fully applied; audit logs enforcement.applied
t=16ms     consumer calls sandbox.run(cmd)
t=18ms     process spawned; audit logs process.spawned
...        workload runs
t=1500ms   process exits; audit logs process.exited
t=1501ms   run() returns
t=1502ms   consumer exits `with` block
t=1503ms   destroy sequence runs (D-1..D-6)
t=1510ms   admission ticket released; audit logs enforcement.destroyed
Total overhead (excluding workload): Path A ≈ 10–30 ms; Path B ≈ 400 ms + cold-start (first invocation only). These are declared expectations, not measured values. [S] Rung 2.

Audit events per invocation (typical): 5 (sandbox.start, backend.selected, enforcement.applied, process.spawned, process.exited, enforcement.destroyed) — actually 6. For long workloads, process.killed or resource.limit_reached may be additional. For failures, enforcement.failed or policy.violation may be additional. [R] Rung 3.

5.13 Honest State — Lifecycle
What is designed (Known):

The nine-state machine and seven-phase lifecycle.

The initialization sequence (I-1..I-9), admission sequence (A-1..A-4), application sequence (E-1..E-7), execution sequence (P-1..P-9), destruction sequence (D-1..D-7).

The rollback semantics for failed application.

The orphan types and their sweep rules.

The four crash scenarios and their recovery procedures.

The upgrade procedures for core, profiles, and schema.

The shutdown procedures (graceful, forced, host).

WSL2 cold-start handling (C-1..C-6).

The audit events emitted at each phase.

What is inferred (Inferred):

The specific time budgets (declared as expectations, not measurements).

The orphan sweep's interaction with foreign system state (a firewall rule from another tool that happens to match the sandbox's naming prefix — a risk the prefix scheme mitigates but does not eliminate).

The crash-recovery completeness (the recovery procedures handle the cases named; other crash scenarios may exist).

The path-B cold-start duration on the specific 2015 hardware.

What is unknown (Unknown):

The actual initialization time on the target hardware.

The actual WSL2 cold-start duration on the target hardware.

The actual orphan sweep duration when many orphans exist.

Whether the crash-recovery procedures handle every real-world crash mode (rare kernel bugs, hardware faults, filesystem corruption).

Whether the periodic orphan sweep interval (30 minutes) is right for the workload patterns.

Gap Map (revised).

Class	Count	Items
Known [D]	26	+ the state machine, initialization sequence, admission sequence, application sequence, execution sequence, destruction sequence, rollback sequence, orphan types
Inferred [R]	15	+ the time budgets, the crash-recovery coverage, the prefix-based orphan scoping
Unknown [?]	6	+ init time, WSL2 cold-start time, orphan sweep duration, crash-mode coverage, orphan sweep interval fit, throttle-warn calibration
Ratio: 26:15:6. Directional, not factual. The lifecycle is the most fully-designed part of the sandbox because it is the most mechanistic — the SG's coverage of Recurse (§IV) and Synchronization (§IV) provided the structural vocabulary, and the kernel's documented behavior provided the concrete semantics.

Coherence ratio (revised). Plan primitives used in Part 5: Container (state), Transform (state transitions), Bound (fail-closed), Connect (audit events), Recurse (lifecycle), Synchronization (sequence and time). Six of six. Formative / Containing = 3/3 = 1.0. Unchanged across Parts 2–5.

Primary primitive (revised). Bound remains primary. Part 5 reinforces it: the fail-closed rule is the lifecycle's expression of Bound. A sandbox that cannot apply its full profile applies nothing. This is Bound applied to the lifecycle, not just to the sandbox's filesystem boundary. [R] Rung 3.

5.14 Stance
This part asserts:

The lifecycle has nine states, seven phases, and four crash scenarios.

Initialization runs once per process; admission and application run per invocation.

The application sequence is E-1..E-7 in fixed order; rollback on failure is reverse-order and idempotent.

Destruction is idempotent and logged.

Orphan cleanup runs on init, on a periodic timer, and on demand; eight orphan types are enumerated with their sweep rules.

Four crash scenarios are documented with recovery procedures.

Three upgrade types (core, profile, schema) are documented with compatibility rules.

Shutdown is graceful, forced, or host-initiated, with distinct procedures.

WSL2 cold-start handling includes pre-warm options and timeout behavior.

The fail-closed rule binds every lifecycle decision.

This part does not assert:

That the time budgets are accurate. They are declared expectations.

That the orphan sweep is complete. It covers eight types; more may exist.

That the crash-recovery procedures handle every crash. They handle four named scenarios.

That the upgrade procedures are complete. They handle three types; a fourth may be discovered.

That the state machine is fully observed. The orchestration does not (yet) emit explicit state-transition events; the state is implicit in the sequence of logged events.

What would falsify this part:

If the fail-closed rollback cannot be made idempotent (a bug in the reverse sequence), the crash-recovery procedures fail and orphan cleanup becomes the only recovery.

If WSL2 cold-start on the 2015 hardware exceeds wsl_cold_start_timeout_seconds (120 seconds), Path B is unusable on this machine and Path A becomes the only viable backend.

If the concurrency manager's admission queue cannot handle the observed request pattern (bursty vs. steady), the ceilings and priorities must be recalibrated.

If the orphan sweep cannot reliably distinguish sandbox-created objects from foreign objects (e.g., a firewall rule with the same name prefix from another tool), the sweep may remove foreign objects — a correctness failure.

What this part cannot determine from here:

The actual initialization, admission, application, execution, destruction, and orphan-sweep timings on the target hardware.

The actual crash frequency of the orchestration process (a software quality question, not a design question).

Whether the orphan-sweep interval (30 minutes) fits the workload pattern.

Whether the fail-closed rollback handles every possible failure in E-1..E-6 — the enumeration is by component, not by failure mode; some failure modes may cross components.

END OF PART 5.