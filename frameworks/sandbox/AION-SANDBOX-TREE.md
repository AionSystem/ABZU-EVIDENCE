AION_SANDBOX/
│
├── README.md                              # top-level: what this is, status UNAUDITED, first build
├── COMPATIBILITY.md                       # §6.5 version handshake matrix (API / schema / core)
├── CHANGELOG.md                           # design v0.1.0 → future versions
├── LICENSE                                # sovereign — operator's chosen license
├── .gitignore                             # ignores runtime/, audit/chain/*.jsonl, *.zst, *.lock
├── .editorconfig
├── Makefile                               # build orchestration: build-rust, install-python, test, verify
├── build.sh                               # POSIX build helper (used by Makefile on WSL)
│
├── pyproject.toml                         # Python project metadata — points to src/python/aionsandbox
├── Cargo.toml                             # Rust workspace — member: src/rust/aionsandbox-core
├── Cargo.lock                             # committed for reproducible Rust builds
├── rust-toolchain.toml                    # pins the Rust toolchain version
├── requirements.txt                       # Python deps (pyyaml, zstandard, jsonschema, etc.)
├── requirements-dev.txt                   # dev deps (pytest, hypothesis, ruff, mypy)
│
├── spec/                                  # the 7-part design document series
│   ├── README.md
│   ├── Part1_Structural_Read.md
│   ├── Part2_Architecture.md
│   ├── Part3_Policy_Schema.md
│   ├── Part4_Audit_Chain.md
│   ├── Part5_Lifecycle.md
│   ├── Part6_Integration.md
│   └── Part7_Honest_State.md
│
├── docs/                                  # human-readable operational docs
│   ├── README.md
│   ├── ARCHITECTURE.md
│   ├── GETTING_STARTED.md
│   ├── GLOSSARY.md
│   ├── PROFILES.md                        # how to write/read a profile
│   ├── AUDIT.md                           # how to read/verify the audit chain
│   ├── THREAT_MODEL.md                    # §1.5 levels + Windows-specific risks
│   ├── CALIBRATION.md                     # U-1..U-7 — how to close each Unknown
│   ├── TROUBLESHOOTING.md
│   └── CONTRIBUTING.md
│
├── src/
│   │
│   ├── python/                            # the Python orchestration layer
│   │   └── aionsandbox/
│   │       ├── __init__.py                # exports __version__ = "0.1.0", Sandbox, Profile, Priority
│   │       ├── _version.py                # SANDBOX_API_VERSION = "1.0"
│   │       ├── errors.py                  # all exception types: ProfileNotFound, BackendUnavailable, etc.
│   │       ├── config.py                  # loads config/*.yml; Config dataclass
│   │       ├── logging.py                 # structured logging bridge to audit writer
│   │       │
│   │       ├── sandbox.py                 # §2.7 Sandbox class, context manager
│   │       ├── profile.py                 # §3 Profile.load, resolution, extends: chain
│   │       ├── validation.py              # §3.5 V-1 through V-12
│   │       ├── priority.py                # §2.5 Priority enum
│   │       │
│   │       ├── lifecycle/
│   │       │   ├── __init__.py
│   │       │   ├── initialize.py          # §5.2 I-1 through I-9
│   │       │   ├── admission.py           # §5.3 A-1 through A-4
│   │       │   ├── application.py         # §5.4 E-1 through E-7 + rollback
│   │       │   ├── execution.py           # §5.5 P-1 through P-9
│   │       │   ├── destruction.py         # §5.6 D-1 through D-7
│   │       │   ├── orphan_sweep.py        # §5.7 eight orphan types
│   │       │   ├── crash_recovery.py      # §5.8 four crash scenarios
│   │       │   ├── upgrade.py             # §5.10 three upgrade kinds
│   │       │   └── shutdown.py            # §5.11 graceful / forced / host
│   │       │
│   │       ├── backend/
│   │       │   ├── __init__.py
│   │       │   ├── base.py                # SandboxBackend Protocol
│   │       │   ├── selector.py            # §2.4 deterministic selection
│   │       │   ├── probe.py               # backend availability probe
│   │       │   ├── windows.py             # WindowsBackend (calls into Rust core)
│   │       │   ├── wsl.py                 # WslBackend (calls into Rust core)
│   │       │   └── availability.py        # BackendAvailability enum + dataclass
│   │       │
│   │       ├── concurrency/
│   │       │   ├── __init__.py
│   │       │   ├── manager.py             # §2.5 admission queue, ceilings, tickets
│   │       │   ├── limits.py              # load/parse config/concurrency.yml
│   │       │   ├── ticket.py              # AdmissionTicket dataclass
│   │       │   └── priority_queue.py      # three-tier priority queue
│   │       │
│   │       ├── audit/
│   │       │   ├── __init__.py
│   │       │   ├── canonical.py           # §4.5 canonical serialization (length-prefixed, sorted keys)
│   │       │   ├── writer.py              # §2.6 append-only JSONL writer
│   │       │   ├── verifier.py            # §4.8 seven-step verification
│   │       │   ├── seal.py                # §4.6 daily seal creation and chaining
│   │       │   ├── rotation.py            # §4.7 daily rotation and compression
│   │       │   ├── recovery.py            # §4.9 break detection + halt/declare/fork
│   │       │   ├── retention.py           # §4.7 hot/warm/cold tiers, archive INDEX.json
│   │       │   ├── second_medium.py       # §4.10 secondary seal copy
│   │       │   ├── events.py              # event type constants, E1..E16
│   │       │   └── event_builder.py       # builds event dicts from lifecycle callbacks
│   │       │
│   │       ├── core/
│   │       │   ├── __init__.py
│   │       │   ├── ffi.py                 # imports the PyO3 extension (aionsandbox_core)
│   │       │   ├── fallback.py            # subprocess CLI to aionsandbox-core.exe
│   │       │   ├── interface.py           # the Python-side Protocol the core must satisfy
│   │       │   └── probe_core.py          # verifies core_api version at import time
│   │       │
│   │       ├── adapters/
│   │       │   ├── __init__.py
│   │       │   ├── base.py                # AdapterProtocol, SANDBOX_API_VERSION check
│   │       │   ├── reader.py              # §6.1 Reader adapter, sandbox_for_stage(stage, risk)
│   │       │   ├── training.py            # §6.1 training adapter, sandbox_for_phase(phase)
│   │       │   └── ai.py                  # §6.1 AI adapter, sandbox_for_simulation / code_execution
│   │       │
│   │       ├── cli/
│   │       │   ├── __init__.py
│   │       │   ├── main.py                # aionsandbox CLI entry point
│   │       │   ├── verify.py              # aionsandbox audit verify <date>
│   │       │   ├── sweep.py               # aionsandbox audit sweep
│   │       │   ├── status.py              # aionsandbox status
│   │       │   ├── profile_cmd.py         # aionsandbox profile validate / list / diff
│   │       │   └── report.py              # aionsandbox audit report <date-range>
│   │       │
│   │       └── util/
│   │           ├── __init__.py
│   │           ├── hashing.py             # sha256 helpers, cross-platform
│   │           ├── paths.py               # path normalization, sandbox-root resolution
│   │           ├── lock.py                # orchestration.lock acquire/release/reclaim
│   │           └── time.py                # ISO-8601 UTC, millisecond precision
│   │
│   └── rust/                              # the Rust core — the enforcement binary
│       └── aionsandbox-core/
│           ├── Cargo.toml                 # crate manifest; features: pyo3, cli
│           ├── build.rs                   # PyO3 build shim, conditional on feature
│           ├── README.md
│           ├── src/
│           │   ├── lib.rs                 # crate root, feature-gated exports
│           │   ├── main.rs                # CLI binary (feature = "cli")
│           │   ├── api.rs                 # the SandboxBackend trait, core_api: "1.0"
│           │   ├── error.rs               # ApplyError, SpawnError, DestroyError enums
│           │   │
│           │   ├── backends/
│           │   │   ├── mod.rs             # backend dispatch
│           │   │   ├── windows/
│           │   │   │   ├── mod.rs         # WindowsBackend
│           │   │   │   ├── job_object.rs  # CreateJobObjectW, SetInformationJobObject, AssignProcessToJobObject
│           │   │   │   ├── appcontainer.rs # CreateAppContainerProfile, DeleteAppContainerProfile, DeriveAppContainerSidFromAppContainerName
│           │   │   │   ├── acl.rs         # SetEntriesInAcl, SetNamedSecurityInfo
│           │   │   │   ├── registry.rs    # registry ACL grant/revoke
│           │   │   │   ├── firewall.rs    # Windows Firewall rule add/remove
│           │   │   │   ├── loopback.rs    # CheckNetIsolation LoopbackExempt add/remove
│           │   │   │   ├── spawn.rs       # CreateProcessAsUserInSandbox, CREATE_SUSPENDED + ResumeThread
│           │   │   │   ├── probe.rs       # Win32 availability probe
│           │   │   │   └── cleanup.rs     # orphan sweep primitives for Windows
│           │   │   │
│           │   │   └── wsl/
│           │   │       ├── mod.rs         # WslBackend
│           │   │       ├── session.rs     # wsl.exe session management
│           │   │       ├── landlock.rs    # landlock_create_ruleset, landlock_add_rule, landlock_restrict_self
│           │   │       ├── seccomp.rs     # seccomp(SECCOMP_SET_MODE_FILTER), BPF load
│           │   │       ├── cgroup.rs      # cgroup v2 memory.max, cpu.max, pids.max
│           │   │       ├── namespace.rs   # unshare, network namespace setup
│           │   │       ├── spawn.rs       # exec inside the session
│           │   │       ├── probe.rs       # /sys/kernel/security/lsm check, kernel version check
│           │   │       └── cleanup.rs     # orphan sweep primitives for WSL
│           │   │
│           │   ├── ffi/
│           │   │   ├── mod.rs
│           │   │   ├── win32.rs           # Win32 FFI declarations (jobapi2, userenv, aclapi, advapi32)
│           │   │   ├── seccomp.rs         # libseccomp FFI
│           │   │   └── landlock.rs        # Landlock syscall FFI
│           │   │
│           │   └── pyo3/
│           │       ├── mod.rs             # feature = "pyo3" — exports the Python-callable module
│           │       ├── bindings.rs        # PyClass, PyMethod for AppliedSandbox
│           │       └── convert.rs         # Rust ↔ Python type conversions
│           │
│           └── tests/
│               ├── unit.rs
│               ├── integration_windows.rs
│               ├── integration_wsl.rs
│               └── fixtures/
│                   └── README.md
│
├── profiles/                              # §3.4 — the seven v0.1 profiles
│   ├── README.md
│   ├── reader.stage_0_intake.yml
│   ├── reader.stage_1_reservoir.yml
│   ├── reader.stage_2_readers.yml
│   ├── reader.stage_5_surgery.yml
│   ├── training.phase_preprocess.yml
│   ├── ai.code_execution.yml
│   ├── ai.simulation.yml
│   └── archive/                           # superseded profiles (§3.8, §5.10)
│       ├── README.md
│       └── (empty until first supersession)
│
├── policies/                              # §3.3 WSL-specific policy assets
│   ├── README.md
│   └── seccomp/
│       ├── README.md
│       ├── default.bpf                    # named profile "default" (§3.3)
│       ├── minimal.bpf                    # named profile "minimal"
│       ├── strict.bpf                     # named profile "strict"
│       └── src/                           # source for the BPF programs (compile via tools/)
│           ├── README.md
│           ├── default.c
│           ├── minimal.c
│           └── strict.c
│
├── schemas/                               # JSON Schemas for profiles, events, seals
│   ├── README.md
│   ├── profile.schema.json                # §3.2
│   ├── seal.schema.json                   # §4.6
│   ├── genesis.schema.json                # §4.2
│   ├── break.schema.json                  # §4.9
│   ├── evidence_row.schema.json           # Protocol v3.3 §V2 (referenced by design)
│   └── audit/
│       ├── README.md
│       ├── sandbox.start.schema.json              # E1
│       ├── backend.selected.schema.json           # E2
│       ├── enforcement.applied.schema.json        # E3
│       ├── enforcement.failed.schema.json         # E4
│       ├── enforcement.destroyed.schema.json      # E5
│       ├── process.spawned.schema.json            # E6
│       ├── process.exited.schema.json             # E7
│       ├── process.killed.schema.json             # E8
│       ├── resource.limit_reached.schema.json     # E9
│       ├── concurrency.admitted.schema.json       # E10
│       ├── concurrency.rejected.schema.json       # E11
│       ├── policy.violation.schema.json           # E12
│       ├── profile.loaded.schema.json             # E13
│       ├── profile.rejected.schema.json           # E14
│       ├── chain.rotated.schema.json              # E15
│       ├── chain.break_detected.schema.json       # E16
│       ├── profile.superseded.schema.json         # referenced §5.10 (reserved)
│       ├── orphan.swept.schema.json               # referenced §5.7 (reserved)
│       └── wsl.cold_start_measured.schema.json    # referenced §5.9 (reserved)
│
├── config/                                # §2, §4.10, §5.2, §5.7, §5.9
│   ├── README.md
│   ├── defaults.yml                       # global defaults, overridden by the files below
│   ├── concurrency.yml                    # §5.2 I-6 ceilings, priorities, wait budgets
│   ├── audit.yml                          # §4.10 second-medium policy, retention
│   ├── wsl.yml                            # §5.9 prewarm, cold_start_timeout
│   └── tracked_paths.yml                  # §5.7 orphan-sweep path list for ACE revocation
│
├── audit/                                 # §4 — runtime audit chain (gitignored content, dirs tracked)
│   ├── README.md
│   ├── chain/
│   │   └── README.md                      # holds <date>.jsonl and <date>.jsonl.zst at runtime
│   ├── seals/
│   │   └── README.md                      # holds <date>.seal.json at runtime
│   ├── genesis/
│   │   └── README.md                      # holds GENESIS.json once written
│   ├── breaks/
│   │   └── README.md                      # holds break records (normally empty)
│   ├── archive/
│   │   └── README.md                      # cold retention; INDEX.json created at first rotation
│   ├── seals_secondary/                   # §4.10 second medium (same machine)
│   │   └── README.md
│   └── verification_log/
│       └── README.md                      # one line per verification run
│
├── runtime/                               # §5.2, §5.5 — runtime coordination artifacts (gitignored)
│   ├── README.md
│   ├── orchestration.lock                 # §5.2 I-1 (created at first startup, gitignored)
│   ├── tickets/                           # §2.5 admission tickets (transient)
│   │   └── README.md
│   ├── sessions/                          # §5.3 context handles (transient)
│   │   └── README.md
│   └── tmp/
│       └── README.md                      # scratch for pipe-overflow file-as-interface pattern
│
├── tools/                                 # operator helpers and build tools
│   ├── README.md
│   ├── migrate_schema.py                  # §5.10 schema migration script
│   ├── verify_chain.py                    # thin wrapper over aionsandbox.audit.verifier
│   ├── generate_seccomp.py                # compiles policies/seccomp/src/*.c → *.bpf
│   ├── benchmark.py                       # U-2 / U-5 measurement harness
│   ├── probe_host.py                      # U-3 / U-4 — SLAT, WSL2, Hyper-V probe
│   ├── inspect_event.py                   # human-readable event dump from the chain
│   └── orphan_audit.py                    # non-destructive orphan enumeration (read-only)
│
├── tests/                                 # Python test suite
│   ├── __init__.py
│   ├── conftest.py                        # shared fixtures (fake core, tmp audit dir)
│   ├── README.md
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── test_canonical.py
│   │   ├── test_profile_validation.py
│   │   ├── test_backend_selector.py
│   │   ├── test_concurrency.py
│   │   ├── test_audit_writer.py
│   │   ├── test_audit_verifier.py
│   │   ├── test_seal.py
│   │   ├── test_rotation.py
│   │   ├── test_recovery.py
│   │   ├── test_lifecycle_states.py
│   │   ├── test_priority_queue.py
│   │   └── test_version_handshake.py
│   │
│   ├── integration/
│   │   ├── __init__.py
│   │   ├── test_first_build.py            # §7.4 — the first-build end-to-end test
│   │   ├── test_stage_0_intake.py
│   │   ├── test_fail_closed.py
│   │   ├── test_orphan_sweep.py
│   │   ├── test_crash_recovery.py
│   │   ├── test_concurrency_limits.py
│   │   └── test_cross_backend_parity.py   # Path A vs Path B on equivalent workloads
│   │
│   ├── contract/
│   │   ├── __init__.py
│   │   ├── test_profile_schema.py         # every profile validates against profile.schema.json
│   │   ├── test_event_schemas.py          # every event type has a schema; every emitted event validates
│   │   ├── test_seal_schema.py
│   │   └── test_adapter_api_version.py
│   │
│   ├── property/
│   │   ├── __init__.py
│   │   ├── test_canonical_determinism.py  # hypothesis: same dict → same bytes
│   │   ├── test_chain_verification_idempotence.py
│   │   └── test_rollback_idempotence.py
│   │
│   ├── synthetic/
│   │   ├── __init__.py
│   │   ├── generate_chain.py              # §4.8 canon.bin / verification benchmark fixture
│   │   ├── generate_profile_diff.py       # §5.10 archive diff fixture
│   │   └── README.md
│   │
│   └── fixtures/
│       ├── README.md
│       ├── profiles/
│       │   ├── README.md
│       │   ├── minimal_valid.yml
│       │   ├── invalid_missing_name.yml
│       │   ├── invalid_path_escape.yml
│       │   ├── invalid_deny_grant_conflict.yml
│       │   └── invalid_backend_contradiction.yml
│       ├── events/
│       │   ├── README.md
│       │   └── sample_chain_100.jsonl
│       └── models/
│           ├── README.md
│           ├── tiny_safetensors.safetensors
│           └── corrupted.bin
│
└── examples/                              # copy-paste starting points (not part of the shipped package)
    ├── README.md
    ├── run_first_build.py                 # §7.4 — the smallest end-to-end invocation
    ├── reader_stage_0_demo.py
    ├── ai_code_exec_demo.py
    └── custom_profile_template.yml