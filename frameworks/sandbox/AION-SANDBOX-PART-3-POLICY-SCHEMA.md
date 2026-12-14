AION_SANDBOX — STRUCTURAL GRAMMAR READ AND DESIGN
PART 3 OF 7 — POLICY SCHEMA
3.0 What Part 3 Does
Part 2 declared the architecture. Part 3 declares the profile schema — the declarative format that Layer 3 (orchestration) reads and Layer 2 (core) enforces. The schema is the sandbox's primary interface to its operators. It is also the sandbox's policy surface: everything the sandbox can enforce is expressible here, and nothing outside here is enforceable.

The schema obeys four constraints derived from Parts 1–2:

Fail-closed (§2.9). Any invalid profile aborts at load time, not at invocation.

Backend-declared (§2.3–2.4). Every profile declares its required_capabilities; the orchestration selects the backend. A profile that requires a capability no available backend supports is rejected at load time.

Bound-primary (§1.4). The profile's central field is filesystem_grants, because Bound is the load-bearing primitive.

Per-context (§2.5). Profiles are templates. Every invocation resolves a profile into a fresh context (new SID, new Job Object). Profiles are not contexts.

3.1 File Format
Profiles are YAML 1.2, single-document, UTF-8, no anchors, no aliases, no merge keys. The prohibition on anchors is deliberate: profiles are declarative, not programmatic; a profile that shares state with another profile is a hidden coupling that the schema refuses to support. Composition, if needed, is done at the orchestration layer with a declared extends: field (§3.8), not with YAML anchors. [R] Rung 3.

Profiles live in AION_SANDBOX/profiles/. One file per profile. Naming: <consumer>.<stage_or_phase>_<purpose>.yml. Examples:

reader.stage_0_intake.yml

reader.stage_1_reservoir.yml

reader.stage_2_readers.yml

reader.stage_5_surgery.yml

training.phase_preprocess.yml

ai.code_execution.yml

ai.simulation.yml

The dot separates consumer from stage. The underscore separates stage from purpose. [S] Rung 2 — naming is a design choice, not a structural law.

3.2 The Complete Schema
Every profile is a mapping with the following fields. Required fields are marked (required); optional fields have declared defaults.

yaml
# ---- identity ----
name: <string>                    (required)   # unique identifier
version: <semver>                 (required)   # profile version, not schema version
schema: "1.0"                     (required)   # schema version this profile conforms to
description: <string>             (required)   # one-paragraph purpose statement
consumer: <string>                (required)   # which component (reader | training | ai)
extends: <profile-name>           (optional)   # inherit fields from a base profile

# ---- capability declaration ----
required_capabilities: [<cap>...]  (optional, default: [])
# Valid capability strings:
#   syscall_filter          — requires seccomp (WSL2 backend only)
#   path_rules              — requires Landlock (WSL2 backend only)
#   network_denied          — explicit declaration that network must be absent
#                             (satisfiable on both backends)
#   filesystem_write_scoped — requires write access to specific paths
#                             (satisfiable on both backends; different mechanisms)
#   registry_read           — requires read access to specific registry keys
#                             (Windows backend only)
#   registry_write_scoped   — requires write access to specific registry keys
#                             (Windows backend only)
#   process_tree_isolation  — explicit requirement for Job Object containment
#                             (Windows backend only)

# ---- backend preference ----
backend_preference: <enum>        (optional, default: auto)
# Values: auto | windows | wsl
# 'auto' lets the orchestration select per §2.4.
# 'windows' forces Path A; fails if required_capabilities cannot be satisfied.
# 'wsl' forces Path B; fails if WSL2 is unavailable.

# ---- resource limits ----
resource_limits:
  max_memory_mb: <int>            (optional, default: 2048)
  max_cpu_percent: <int>          (optional, default: 100)  # 100 = 1 core
  max_processes: <int>            (optional, default: 16)
  max_wall_seconds: <int>         (optional, default: 300)
  max_disk_write_mb: <int>        (optional, default: 512)
  max_open_files: <int>           (optional, default: 256)

# ---- filesystem grants ----
filesystem_grants:
  read_only:                       (optional, default: [])
    - <host-path>:<sandbox-path>
  read_write:                      (optional, default: [])
    - <host-path>:<sandbox-path>
  deny:                            (optional, default: [])
    - <host-path>
# Paths use forward slashes on both backends; the orchestration translates
# to Windows form for the Windows backend and to POSIX form for WSL.

# ---- network capabilities ----
network:
  mode: <enum>                     (optional, default: none)
  # Values: none | loopback_only | outbound_allowlist | full
  # 'none' is the default and the strongest. AppContainer's zero-capability
  # token enforces this on Path A; WSL's empty network namespace enforces
  # it on Path B.
  outbound_allowlist:              (optional, required if mode: outbound_allowlist)
    - <host>:<port>
  loopback_exempt: <bool>          (optional, default: false)
  # If true, adds the AppContainer SID to the loopback exemption list via
  # CheckNetIsolation. This is a machine-wide change; the sandbox records
  # it in the audit chain and the operator is required to sign off.

# ---- registry grants (Windows backend) ----
registry_grants:
  read_only:                       (optional, default: [])
    - <registry-key>
  read_write:                      (optional, default: [])
    - <registry-key>
# Ignored on the WSL backend (there is no Windows registry inside WSL).

# ---- WSL-specific rules (WSL backend) ----
wsl_rules:
  landlock_abi_min: <int>          (optional, default: 1)
  # Minimum Landlock ABI required. Fails the profile if the WSL kernel
  # exposes a lower ABI.
  seccomp_profile: <string>        (optional, default: "default")
  # Named seccomp profile to apply. Named profiles are stored in
  # AION_SANDBOX/policies/seccomp/<name>.bpf and are precompiled.

# ---- process rules ----
process_rules:
  deny_exec: [<string>...]         (optional, default: [])
  # Executable names or paths that the sandboxed process may not invoke.
  # Enforcement depends on backend: Windows uses a process-creation callback
  # (only available in some configurations); WSL uses a seccomp filter that
  # denies execve on matching paths.
  inherit_env: <bool>              (optional, default: false)
  # If false, only a minimal env is passed (PATH, HOME, TEMP).
  allow_child_processes: <bool>    (optional, default: true)

# ---- audit configuration ----
audit:
  level: <enum>                    (optional, default: standard)
  # Values: minimal | standard | verbose
  #   minimal — enforcement events only
  #   standard — enforcement + process spawn/exit
  #   verbose — standard + every file open and network attempt
  log_command: <bool>              (optional, default: false)
  # If true, logs the full command line (not just the hash).
  # Default false to avoid leaking secrets.
  log_stdout: <bool>               (optional, default: false)
  log_stderr: <bool>               (optional, default: false)

# ---- priority ----
priority_default: <enum>           (optional, default: batch)
# Values: interactive | batch | deferred
# Consumer can override per invocation.

# ---- metadata ----
created: <date>                    (optional)
author: <string>                   (optional)
notes: <string>                    (optional, multi-line)
3.3 Field Semantics — The Load-Bearing Ones
Not every field needs elaboration. Six do.

required_capabilities — the backend selector. This is the field that decides whether a profile runs on Path A or Path B (§2.4). A profile with [] runs on Windows (fast). A profile with [syscall_filter] or [path_rules] forces WSL (slow, but stronger at the kernel-syscall layer). The orchestration does not infer capability requirements; the profile declares them. A profile that needs Landlock but does not declare path_rules is a silent under-enforcement, and the schema's validation rules (§3.5) cannot detect it — only the profile author can. This is the schema's honest limit: it enforces what is declared, not what is intended. [R] Rung 3.

filesystem_grants.deny — the deny list. AppContainer is default-deny: everything is denied unless granted. The deny list is redundant on Path A for objects outside read_only and read_write, but it is honored for two cases: (1) it overrides an inherited grant from an extends: chain, and (2) it explicitly documents intent — a reviewer reading the profile sees "this path is deliberately denied" rather than "this path is not mentioned." On Path B, the deny list is applied as explicit Landlock deny rules, which override more permissive inherited rules. [R] Rung 3.

network.mode — the network posture. Four values, ordered by strength:

none — no network at all. On Path A, this is the default AppContainer token (zero network capabilities). On Path B, the WSL network namespace has no interfaces.

loopback_only — loopback only. On Path A, this requires CheckNetIsolation LoopbackExempt (machine-wide change, logged). On Path B, the network namespace has a loopback interface but no external interfaces.

outbound_allowlist — outbound to named endpoints, denied otherwise. On Path A, this requires a Windows Firewall rule per endpoint, applied by the orchestration before the process runs and removed after. On Path B, this uses iptables rules inside the namespace.

full — no restriction. Not recommended; the schema allows it because some consumers (the AI's code-execution profile) may need network for package installation. Every use of full is recorded in the audit chain with the caller identity, and the sandbox's README declares that full is a declared exception, not a default.

The default is none. A profile that wants network must say so. [D] Rung 4.

wsl_rules.seccomp_profile — the syscall filter. Named profiles, precompiled to BPF. Three standard profiles ship with v0.1:

default — permits the syscalls needed to run a Python interpreter (open, read, write, mmap, brk, exit, close, fstat, lseek, rt_sigaction, rt_sigprocmask, ioctl, access, getdents64, futex, sched_yield, clock_gettime, getpid, gettid, readlink, stat, fstat, lstat, poll, select, pipe2, dup2, dup3, mprotect, munmap, munlock, mlock, getrandom, prlimit64, rseq, exit_group). Denies everything else.

minimal — permits only what is needed to inspect a file (open, read, close, fstat, exit, exit_group). For intake validation.

strict — permits only getpid, gettid, exit, exit_group, write to a specific fd. For extremely constrained workloads.

The profile names a seccomp profile; it does not define one. Defining a new seccomp profile is a compile step outside the schema. This keeps the schema declarative and the BPF programs auditable. [R] Rung 3.

process_rules.allow_child_processes — the process tree. If false, the process may not fork or spawn. On Path A, this is enforced by the Job Object's ActiveProcessLimit set to 1. On Path B, this is enforced by a seccomp rule denying clone and fork. The default is true because most workloads (including Python) need child processes. Profiles for intake validation set it to false. [D] Rung 4.

audit.level — the event depth. The three levels differ by event volume. A verbose profile that logs every file open can produce thousands of events per second; the audit chain's linear-recomputation verification (§2.6) becomes a bottleneck. The default is standard. Profiles that need verbose should declare a short max_wall_seconds to bound the event volume. [S] Rung 2 — the calibration is the design's.

3.4 Concrete Profiles — v0.1 Named Set
The schema is abstract until instantiated. Seven profiles ship in v0.1, one per consumer-stage pair. Each is written in full.

Profile 1 — reader.stage_0_intake.yml

yaml
name: reader.stage_0_intake
version: 0.1.0
schema: "1.0"
description: >
  Validate an inbound model container. Reads the file header, verifies the
  format, computes the accession hash. No execution of model weights.
  No network. Reads only from the inbound directory, writes only to the
  manifest directory.
consumer: reader
required_capabilities: [network_denied]
backend_preference: auto
resource_limits:
  max_memory_mb: 1024
  max_cpu_percent: 50
  max_processes: 4
  max_wall_seconds: 60
  max_disk_write_mb: 16
  max_open_files: 64
filesystem_grants:
  read_only:
    - "./01_SOURCE/MODELS_INBOUND/STAGED:/inbound"
  read_write:
    - "./02_READER/data/manifests:/out/manifests"
  deny:
    - "./01_SOURCE/MODELS_INBOUND/QUARANTINE"
    - "."
network:
  mode: none
process_rules:
  inherit_env: false
  allow_child_processes: false
audit:
  level: standard
  log_command: true
priority_default: batch
Profile 2 — reader.stage_1_reservoir.yml

yaml
name: reader.stage_1_reservoir
version: 0.1.0
schema: "1.0"
description: >
  Run the reservoir dump. Loads the model, runs it against the driving
  corpus, injects activations into the Ember reservoir, harvests the
  trajectory tensor. Read-only access to the model and the corpus;
  write access to the harvests directory.
consumer: reader
required_capabilities: [network_denied, filesystem_write_scoped]
backend_preference: auto
resource_limits:
  max_memory_mb: 16384
  max_cpu_percent: 400
  max_processes: 32
  max_wall_seconds: 7200
  max_disk_write_mb: 65536
  max_open_files: 512
filesystem_grants:
  read_only:
    - "./01_SOURCE/MODELS_INBOUND/STAGED:/inbound"
    - "./01_SOURCE/CORPORA:/corpora"
    - "./03_EMBER/src:/ember"
  read_write:
    - "./02_READER/data/harvests:/out/harvests"
network:
  mode: none
process_rules:
  inherit_env: true
  allow_child_processes: true
audit:
  level: standard
  log_stdout: false
priority_default: deferred
Profile 3 — reader.stage_2_readers.yml

yaml
name: reader.stage_2_readers
version: 0.1.0
schema: "1.0"
description: >
  Run the eight reader groups against a harvested trajectory. Reads the
  harvest tensor; produces group_read objects; writes to group_reads
  and structural_maps directories.
consumer: reader
required_capabilities: [network_denied, filesystem_write_scoped]
backend_preference: auto
resource_limits:
  max_memory_mb: 16384
  max_cpu_percent: 400
  max_processes: 32
  max_wall_seconds: 14400
  max_disk_write_mb: 4096
  max_open_files: 256
filesystem_grants:
  read_only:
    - "./02_READER/data/harvests:/in/harvests"
    - "./03_EMBER/src:/ember"
  read_write:
    - "./02_READER/data/group_reads:/out/group_reads"
    - "./02_READER/data/structural_maps:/out/structural_maps"
network:
  mode: none
process_rules:
  inherit_env: true
  allow_child_processes: true
audit:
  level: standard
priority_default: deferred
Profile 4 — reader.stage_5_surgery.yml

yaml
name: reader.stage_5_surgery
version: 0.1.0
schema: "1.0"
description: >
  Perform surgical removal on a model copy. Reads the original model,
  writes to a working copy, produces the refined model. Original is
  never modified. No network.
consumer: reader
required_capabilities: [network_denied, filesystem_write_scoped]
backend_preference: auto
resource_limits:
  max_memory_mb: 32768
  max_cpu_percent: 800
  max_processes: 16
  max_wall_seconds: 3600
  max_disk_write_mb: 8192
  max_open_files: 256
filesystem_grants:
  read_only:
    - "./02_READER/data/intake_queue:/in/models"
  read_write:
    - "./02_READER/data/refined_models:/out/refined"
  deny:
    - "./01_SOURCE/MODELS_INBOUND/STAGED"
network:
  mode: none
process_rules:
  inherit_env: true
  allow_child_processes: true
audit:
  level: verbose
  log_command: true
priority_default: interactive
Profile 5 — training.phase_preprocess.yml

yaml
name: training.phase_preprocess
version: 0.1.0
schema: "1.0"
description: >
  Preprocess training pairs. Reads raw pairs, writes cleaned pairs.
  No network, no model access.
consumer: training
required_capabilities: [network_denied, filesystem_write_scoped]
backend_preference: auto
resource_limits:
  max_memory_mb: 4096
  max_cpu_percent: 200
  max_processes: 8
  max_wall_seconds: 1800
  max_disk_write_mb: 1024
  max_open_files: 128
filesystem_grants:
  read_only:
    - "../AION_DATA/03_PAIRING/EXTRACTED_PAIRS:/in/pairs"
  read_write:
    - "../AION_DATA/03_PAIRING/CLEANING:/out/cleaned"
network:
  mode: none
process_rules:
  inherit_env: false
  allow_child_processes: true
audit:
  level: standard
priority_default: batch
Profile 6 — ai.code_execution.yml

yaml
name: ai.code_execution
version: 0.1.0
schema: "1.0"
description: >
  Execute AI-generated code for verification. Write access to a scratch
  directory only. Loopback permitted for local test servers. No outbound
  network.
consumer: ai
required_capabilities: [network_denied, filesystem_write_scoped]
backend_preference: auto
resource_limits:
  max_memory_mb: 8192
  max_cpu_percent: 200
  max_processes: 16
  max_wall_seconds: 300
  max_disk_write_mb: 512
  max_open_files: 256
filesystem_grants:
  read_only:
    - "./scratch:/in"
  read_write:
    - "./scratch:/out"
network:
  mode: loopback_only
  loopback_exempt: true
process_rules:
  inherit_env: false
  allow_child_processes: true
audit:
  level: verbose
  log_stdout: true
priority_default: interactive
Profile 7 — ai.simulation.yml

yaml
name: ai.simulation
version: 0.1.0
schema: "1.0"
description: >
  Run numerical simulations. Write access to a scratch directory.
  Verbose audit for reproducibility. No network.
consumer: ai
required_capabilities: [network_denied, filesystem_write_scoped]
backend_preference: auto
resource_limits:
  max_memory_mb: 16384
  max_cpu_percent: 800
  max_processes: 32
  max_wall_seconds: 7200
  max_disk_write_mb: 2048
  max_open_files: 256
filesystem_grants:
  read_only:
    - "./scratch:/in"
  read_write:
    - "./scratch:/out"
network:
  mode: none
process_rules:
  inherit_env: true
  allow_child_processes: true
audit:
  level: verbose
  log_stdout: true
priority_default: interactive
3.5 Validation Rules
The orchestration validates every profile at load time. A profile that fails any rule is rejected; the orchestration does not retry, does not substitute. The rules are checks on the profile's structure and internal consistency, not checks on the profile's policy (a policy can be internally consistent and still wrong — §3.10).

V-1. Schema version. schema: "1.0" — a profile that declares a different schema version is rejected with UnknownSchema.

V-2. Required fields present. name, version, schema, description, consumer — missing any is MissingField.

V-3. Name uniqueness. A profile whose name matches an already-loaded profile is rejected unless its version is strictly greater (in which case the newer supersedes) or unless the orchestration is explicitly configured to allow overrides. Default: reject with DuplicateProfile.

V-4. Consumer match. The consumer field must match the adapter that loaded the profile. A profile loaded by the Reader adapter that declares consumer: training is rejected with ConsumerMismatch. This prevents cross-consumer profile confusion.

V-5. Capability availability. Every capability in required_capabilities must be satisfiable by at least one available backend. If not, the profile is rejected at load time with CapabilityUnavailable. This is the fail-closed rule applied to load, not invocation.

V-6. Backend preference consistency. If backend_preference: windows is set but required_capabilities includes syscall_filter or path_rules, the profile is rejected with BackendContradiction — the Windows backend cannot satisfy those capabilities, so the preference is contradictory.

V-7. Path grant sanity. Every path in filesystem_grants must be a string of the form <host-path>:<sandbox-path> or <host-path>. The host path must be absolute or relative to the sandbox root. Paths must not escape the sandbox root with ... A path that resolves outside the root is rejected with PathEscape.

V-8. Network grant consistency. If network.mode: none, the outbound_allowlist must be empty (or absent). If network.mode: outbound_allowlist, the outbound_allowlist must be non-empty. Violations: NetworkContradiction.

V-9. Resource limit sanity. Every resource limit must be a positive integer. max_wall_seconds must be ≥ 1. max_memory_mb must be ≥ 64. Violations: ResourceLimitInvalid.

V-10. extends: resolution. If extends is declared, the base profile must exist and must be fully loaded before the extending profile. Fields declared in the extending profile override the base; fields not declared inherit. The extension chain is limited to depth 3 to prevent cycles and to keep the resolved profile auditable. Violations: ExtendsNotFound, ExtendsCycle, ExtendsDepthExceeded.

V-11. Deny-list consistency. A path in filesystem_grants.deny that is also in read_only or read_write is rejected with DenyGrantConflict. This is the explicit-intent rule: a profile that grants and denies the same path is a design error.

V-12. Audit level and event budget. If audit.level: verbose and max_wall_seconds > 300, the profile is rejected with AuditBudgetExceeded unless the operator explicitly overrides. The override is logged. This prevents the audit chain from becoming the bottleneck for long-running verbose profiles.

Twelve rules. Every validation failure produces a specific error code, recorded in the audit chain with the profile's name and version. [R] Rung 3 — the rule set is the design's; the error-code pattern is standard.

3.6 Profile Resolution — From Declared to Enforced
The orchestration transforms a profile into an AppliedSandbox in a fixed sequence. The sequence is the sandbox's Transform primitive (§1.4). The order is not arbitrary — a desynchronized order is a named risk (§1.5).

Step 1 — Load. Read the YAML file. Parse. Validate against V-1 through V-12. Resolve extends: if present. Result: a fully-resolved Python dict.

Step 2 — Backend selection. Apply §2.4's rule against required_capabilities and backend_preference. Result: a chosen backend (WindowsBackend or WslBackend).

Step 3 — Concurrency admission. Ask the concurrency manager (§2.5) for admission. On rejection, fail with ResourcePressure. Result: an admission ticket.

Step 4 — Context creation. Create a fresh context: on Windows, a new AppContainer SID via CreateAppContainerProfile and a new Job Object via CreateJobObjectW; on WSL, a new WSL2 session via wsl --distribution <distro> --user <user> with a fresh namespace. Result: a context handle.

Step 5 — Enforcement application. Apply the profile to the context in the order:

Job Object limits set (before any process spawns).

AppContainer profile created (before any process spawns).

ACE grants applied to the host paths referenced in filesystem_grants (before any process spawns).

Network rules applied: firewall rules for outbound_allowlist, CheckNetIsolation for loopback_exempt (before any process spawns).

Registry grants applied (before any process spawns).

WSL rules applied: Landlock ruleset, seccomp filter, network namespace setup (before any process spawns).

If any step fails, roll back everything applied so far and return ApplyError. This is the fail-closed rule (§2.9).

Step 6 — Audit entry. Write an enforcement.applied event to the audit chain with the profile name, version, backend, SID, and caller.

Result. An AppliedSandbox handle. The caller may now run commands inside it.

Step 7 — Destroy (on context exit). Reverse order of application: destroy network rules, revoke ACE grants, delete AppContainer profile, close Job Object handle (which triggers KILL_ON_JOB_CLOSE if any processes remain), release admission ticket, write enforcement.destroyed event.

The resolution sequence is a read in the SG's sense (§1.4). It has a fixed point: the AppliedSandbox handle. It is Reversible per §XIV.5: every application has a corresponding revocation. It is Bounded per §XIV.5: the sequence has a known number of steps. [R] Rung 3.

3.7 Profile Inheritance — The extends: Mechanism
extends: is the schema's only composition mechanism. It exists because several profiles share boilerplate (the same filesystem grants, the same resource ceilings) and duplicating that boilerplate across profiles is a maintenance hazard. [S] Rung 2.

Rules.

The base profile is loaded first, fully resolved (including any extends: chain of its own).

The extending profile's declared fields override the base's fields.

List-valued fields (required_capabilities, filesystem_grants.read_only, etc.) replace, not merge. A profile that extends another and declares required_capabilities: [network_denied] gets exactly that list, not the union with the base's list. Merge semantics are deliberately not supported: a merge is a hidden coupling that a reviewer cannot see from the extending profile alone.

Depth limited to 3. An extension chain of depth 4 is rejected.

Cycles are rejected.

When to use extends:. Only when the intent is genuinely "this profile is a base profile with these specific changes." If the intent is "this profile shares some configuration with that profile," the correct answer is to not use extends: and instead duplicate the configuration. Duplication is auditable; inheritance is not. [R] Rung 3 — the design's stance.

3.8 Profile Metadata and Versioning
Every profile has a version: <semver>. The version is the profile's own, not the schema's. Semantics:

Patch (0.1.0 → 0.1.1): a comment change, a description update, a metadata-only change. No enforcement change.

Minor (0.1.0 → 0.2.0): a new field, a new grant, a widened resource limit, a widened network grant. Enforcement becomes more permissive or expands.

Major (0.1.0 → 1.0.0): a removed field, a removed grant, a tightened resource limit, a tightened network grant. Enforcement becomes more restrictive or shrinks.

The distinction matters because the audit chain records the profile version with every event. A read of the audit chain can determine, for any invocation, exactly which profile version enforced it. The versioning scheme makes the audit chain's profile references stable across minor changes (a patch bump does not invalidate a prior event's profile reference). [R] Rung 3.

Supersession. When a profile version is superseded, the previous version is retained in AION_SANDBOX/profiles/archive/. The orchestration does not load archived versions; the archive exists for audit reference. [S] Rung 2.

3.9 Where the Schema Does Not Reach
The schema is declarative. It cannot express:

Conditional logic. There is no if: <condition> then: <grant>. A profile's grants are unconditional. If a workload needs conditional behavior, the condition is resolved by the consumer before profile selection, and the consumer selects one of N profiles.

Time-based rules. No "grant X for the first 60 seconds, then revoke." Time-based policy is not enforced by the kernel primitives the sandbox uses; enforcing it in the orchestration layer would be a software-enforced boundary (strength 2), weaker than the kernel-enforced boundary the sandbox claims.

Dynamic grants. No "grant access to path P when process Q requests it." Dynamic grants are a form of runtime negotiation that would require the sandbox to be in the enforcement path per request, which the kernel primitives do not support.

Per-command policy. No "this profile applies to command A but not command B." The profile applies to the whole sandbox context; commands within the context inherit the profile. If different commands need different policies, the consumer runs them in separate sandbox contexts.

Fine-grained syscall policy on Path A. The Windows backend does not expose per-syscall filtering. A profile on Path A can enforce resource limits, filesystem boundaries, and network boundaries, but cannot deny individual syscalls. If syscall-level policy is required, the profile must declare syscall_filter and force Path B. [D] Rung 4.

These limits are honest: the schema does what the kernel primitives allow, not more. A profile that needs one of the above cannot be expressed as a profile; it requires a different mechanism (a WSL2 policy in wsl_rules.seccomp_profile for syscall filtering, or a consumer-level conditional for the rest).

3.10 What the Schema Cannot Detect
The schema validates structure. It does not validate policy intent. The following are design errors that pass V-1 through V-12:

Under-declared capabilities. A profile that needs Landlock but declares required_capabilities: [] runs on Path A with a weaker boundary. The schema cannot detect the mismatch.

Over-declared capabilities. A profile that declares syscall_filter but does not need it forces Path B unnecessarily, costing 37 seconds per cold invocation.

Widened grants without intent. A profile that grants read_write to / is valid per V-7 (the path is well-formed) but is a boundary failure in practice.

Insufficient limits. A profile that sets max_memory_mb: 128 for a workload that needs 8 GB fails at runtime with an OOM kill, not at load.

Mismatched consumer. A Reader profile loaded by the training adapter is rejected by V-4; but a Reader profile that happens to be useful for training is a duplicated profile, not a shared one.

The schema is a structural check, not a truth check. This is the SG's own honest limit (§T2.3, "structural alignment check, not a truth check"). The profile author is responsible for the policy intent; the schema is responsible for the structural validity. [R] Rung 3.

Mitigation. Profile review is a Level 4 (adapter) responsibility. Each consumer's adapter includes a review_profiles() function that prints a human-readable diff of a profile against its archived predecessor, so a profile change is reviewable before it takes effect. The diff is not enforcement; it is a review aid. [S] Rung 2.

3.11 Stance
This part asserts:

Profiles are YAML 1.2, single-document, no anchors, no aliases.

The complete schema has 9 top-level sections and 40+ fields with declared defaults.

Twelve validation rules (V-1 through V-12) reject structurally invalid profiles at load time.

Seven concrete profiles ship in v0.1 (Reader Stage 0, 1, 2, 5; training preprocess; AI code execution; AI simulation).

Profile resolution is a seven-step sequence with strict ordering and fail-closed rollback.

extends: is the only composition mechanism, depth-limited to 3, with replace-not-merge semantics.

Profile versioning is semver, with a defined patch/minor/major semantic tied to enforcement permissiveness.

The schema cannot express conditional, time-based, dynamic, per-command, or Path-A syscall policy; those require other mechanisms.

This part does not assert:

That the profile defaults are calibrated. The resource limits in the concrete profiles are proposals, not measurements. The Reader Pipeline spec's own calibration notes (§Stage 5 Open Items) apply: the actual limits will be set after the first workload runs.

That the seven concrete profiles are complete. They cover the stages declared in the Reader Pipeline v0.1, the training pipeline's preprocess phase, and two AI workloads. More stages may need profiles as they are built.

That V-1 through V-12 catch every structural error. They catch the twelve named classes; other error classes may exist.

That the extends: mechanism is used correctly. The schema supports it; the design discourages its overuse (§3.7).

What would falsify this part:

If the profile resolution sequence cannot be implemented in the Rust core with atomic rollback on all backends, the fail-closed guarantee breaks.

If AppContainer SID creation is too slow for per-invocation use, the per-context grain must be relaxed (session-scoped instead of context-scoped), and the schema's isolation claim weakens.

If the twelve validation rules miss a class of errors that cause real boundary failures in practice, the rule set must be extended.

If a profile that passes V-1 through V-12 still causes an under-enforcement in practice, the schema's "structural check, not truth check" boundary is misplaced and needs rethinking.

What this part cannot determine from here:

The exact resource limits per risk class (calibration-dependent; §Stage 5 of the Reader Pipeline).

The exact Wall-time and disk-write limits for each workload (measurement-dependent).

Whether the seven concrete profiles cover the actual usage patterns of the consumers (discoverable only when the consumers run).

Whether the profile review function (§3.10) is sufficient to catch policy errors before they reach production.

3.12 Derived Reads Updated
Two derived reads from §1.10 update with Part 3's content:

Gap Map (revised). The Unknown column shrinks from 6 to 4 (the policy schema, the audit event structure, the integration contract, and the calibration values remain, but "the policy schema" now moves from Unknown to Known, and "the exact WSL2 startup time" and "the Hyper-V availability" remain Unknown as hardware-dependent).

Revised Gap Map:

Class	Count	Items
Known [D]	17	+ the profile schema, the validation rules, the resolution sequence
Inferred [R]	10	+ profile resolution ordering, the extends: semantics
Unknown [?]	5	the calibration of resource limits, the performance on 2015 hardware, the exact WSL2 startup time, the Hyper-V availability, the audit chain's behavior at target event rate
Ratio: 17:10:5. Directional, not factual. The design's policy layer is more grounded than its calibration layer.

Coherence ratio (revised). Plan primitives used in Part 3: Bound (dominant), Transform (resolution sequence), Connect (grants), Container (context), Synchronization (order), Recurse (rollback on failure). Six of six. Formative (Transform + Connect + Recurse = 3) / Containing (Container + Bound + Synchronization = 3) = 1.0. Unchanged.

END OF PART 3.