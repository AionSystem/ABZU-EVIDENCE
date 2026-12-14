AION_SANDBOX — STRUCTURAL GRAMMAR READ AND DESIGN
PART 4 OF 7 — AUDIT CHAIN
4.0 What Part 4 Does
Part 2 declared the audit engine as a component (§2.6). Part 4 declares the audit chain in full: the event schema, the canonical serialization, the hash-chain construction, the verification procedure, the rotation and retention policy, the compression policy, and the recovery procedure for a broken chain.

The audit chain is the sandbox's Self-constituting product (§1.3) and its verification mechanism. The chain is emitted by the sandbox's operation; the chain's correctness is verified by recomputation. This is the sandbox's answer to the SG's read-rule property Reversibility (§XIV.5) — not every enforcement action is reversible, but every enforcement action is reconstructible from the chain. [D] Rung 4.

The chain also carries the sandbox's Retraction Protocol (SG §XXII.Mechanism 4) — a tamper signal or a broken chain degrades every downstream claim derived from it. This is the sandbox's honest limit: it can prove what it enforced; it cannot prove what it enforced to a party who does not trust the hash function. [R] Rung 3.

4.1 Design Principles
Six principles govern the chain. Every decision below derives from one of them.

P1 — Append-only. Events are written once. No event is modified. No event is deleted (until retention expiry, §4.7). [D] Rung 4.

P2 — Hash-chained. Each event's hash depends on the previous event's hash. A modification to any event invalidates every event after it. [D] Rung 4.

P3 — Locally verifiable. The chain can be verified without network access, without a trusted third party, without a blockchain. Verification is a linear scan recomputing hashes. [D] Rung 4.

P4 — Minimally disclosing. Event payloads record what happened structurally (a process spawned, a policy denied an action) without recording the content of user data, command arguments, or file contents. The chain proves enforcement; it does not leak secrets. [R] Rung 3.

P5 — Deterministically serializable. The byte representation of an event is canonical: same event → same bytes → same hash, independent of platform, Python version, or dictionary iteration order. [D] Rung 4.

P6 — Recoverable. A chain break is detectable and recoverable. The break is logged as a first-class event; the chain does not silently continue. [R] Rung 3.

4.2 File Layout
text
AION_SANDBOX/
├── audit/
│   ├── chain/                     # the active chain
│   │   ├── 2026-10-05.jsonl       # today (uncompressed, active write)
│   │   ├── 2026-10-04.jsonl.zst   # yesterday (compressed, sealed)
│   │   ├── 2026-10-03.jsonl.zst   # older (compressed, sealed)
│   │   └── ...
│   ├── genesis/
│   │   └── GENESIS.json           # the chain's origin record
│   ├── seals/                     # daily seal records
│   │   ├── 2026-10-04.seal.json
│   │   ├── 2026-10-03.seal.json
│   │   └── ...
│   ├── breaks/                    # chain break records (normally empty)
│   │   └── ...
│   └── README.md
Naming. One file per UTC day. <YYYY-MM-DD>.jsonl for the active day (uncompressed, open for append). <YYYY-MM-DD>.jsonl.zst for sealed days (compressed). [S] Rung 2 — the naming is a design choice.

Rotation. At 00:00 UTC, the orchestration seals the current day's file: computes its final hash, writes a seal record (§4.6), and compresses the file. A new <date>.jsonl opens for the new day. Rotation is atomic — a crash mid-rotation leaves the previous day's file unsealed and the new day's file absent; the recovery procedure (§4.9) detects this and seals the previous day on the next start. [R] Rung 3.

Genesis. GENESIS.json is written once, at the sandbox's first initialization. It contains:

json
{
  "schema": "audit-genesis-1.0",
  "created": "2026-10-05T14:32:11Z",
  "host_fingerprint": "<sha256 of a stable host identifier>",
  "sandbox_version": "0.1.0",
  "prev_hash": "0000000000000000000000000000000000000000000000000000000000000000"
}
The genesis record's prev_hash is 32 zero bytes. Every subsequent event chains back to this record. The genesis record is written before any event; it cannot be replaced once written (the schema requires the file to be absent at write time). [D] Rung 4.

4.3 Event Schema
Every event is a JSON object with the following fields. Fields marked (required) are present in every event. Fields marked (optional) are present only when applicable.

json
{
  "id": "<uuid-v4>",               (required)  # event identifier
  "ts": "<ISO-8601 UTC>",           (required)  # event timestamp, millisecond precision
  "seq": <integer>,                (required)  # monotonic sequence within the day
  "type": "<event-type>",          (required)  # see §4.4
  "actor": {                        (required)  # who caused this event
    "kind": "<enum>",               # sandbox | orchestrator | consumer | operator | system
    "id": "<string>"                # sandbox SID | consumer name | operator username
  },
  "context": {                      (required)  # the sandbox context this event is about
    "sid": "<string>",              # AppContainer SID or WSL session id
    "job": "<string>",              # Job Object handle (opaque, hex-encoded)
    "profile": "<string>",          # profile name
    "profile_version": "<semver>",  # profile version
    "backend": "<enum>"             # windows | wsl
  },
  "payload": {                      (required)  # event-type-specific fields, see §4.4
    ...
  },
  "prev_hash": "<sha256-hex>",      (required)  # hash of the previous event (or genesis)
  "hash": "<sha256-hex>"            (required)  # this event's hash, see §4.5
}
Field rules.

id: UUID v4, generated per event. Not derived from the event's content (an event's identity is independent of its payload).

ts: UTC, ISO 8601 with millisecond precision (2026-10-05T14:32:11.482Z). No timezone offsets other than Z. Sub-millisecond time is truncated, not rounded.

seq: monotonic integer, starting at 1 for each day's file, incrementing by 1 per event. Gaps in seq are a tamper signal. Overflow is not a concern (an event per millisecond is well below integer bounds).

type: one of the strings in §4.4.

actor.kind: five values, declared below.

actor.id: opaque to the chain; the schema names it but does not define its format. The orchestration fills it; consumers can rely on it being stable across an event's lifetime.

context.sid: for Windows, the AppContainer SID as a string (S-1-15-2-...); for WSL, the sandbox session ID as a string.

context.job: for Windows, the Job Object handle as a lowercase hex string; for WSL, the cgroup path.

payload: event-type-specific; each type declares its own payload schema (§4.4).

Optional top-level fields.

prev_day_hash — present only on the first event of a new day; the previous day's seal hash.

notes — free-form string, max 512 chars. Used for operator annotations (e.g., "manual CheckNetIsolation override authorized by Architect").

What is never in an event.

Command lines (only their SHA-256 hash).

File contents.

Environment variable values (only variable names, and only when the profile sets inherit_env: false and the orchestration records the minimal env's names).

Process stdout or stderr (only a hash, only if audit.log_stdout is set).

Network payloads.

User identifiers other than the operator's username when the actor is an operator.

This is P4 (minimally disclosing). [D] Rung 4.

4.4 Event Types
Sixteen event types ship in v0.1. Each has a fixed payload schema.

Enforcement lifecycle events.

E1 — sandbox.start. Emitted when the orchestration begins a new invocation. Payload: {profile_required_capabilities, priority, consumer_requested}. Actor: consumer.

E2 — backend.selected. Emitted after backend selection. Payload: {backend, reason, available_backends}. Actor: orchestrator.

E3 — enforcement.applied. Emitted after successful application. Payload: {applied_components: [list], applied_order: [list]}. Actor: sandbox.

E4 — enforcement.failed. Emitted on any failure in the application sequence. Payload: {failed_component, error_code, error_message, rollback_performed: bool}. Actor: sandbox.

E5 — enforcement.destroyed. Emitted on sandbox exit. Payload: {reason: normal|crash|timeout|operator, duration_ms}. Actor: sandbox.

Process lifecycle events.

E6 — process.spawned. Emitted when the sandbox spawns a process. Payload: {pid, command_hash}. Actor: sandbox.

E7 — process.exited. Emitted on process exit. Payload: {pid, exit_code, duration_ms, stdout_hash?, stderr_hash?}. Actor: sandbox.

E8 — process.killed. Emitted when a process is killed (by wall-clock timeout, by resource limit, by KILL_ON_JOB_CLOSE). Payload: {pid, signal, reason}. Actor: sandbox.

Resource events.

E9 — resource.limit_reached. Emitted when a limit is hit. Payload: {limit_name, current_value, ceiling, action: killed|denied|throttled}. Actor: sandbox.

E10 — concurrency.admitted. Emitted when the concurrency manager admits a request. Payload: {active_count, ceiling, wait_ms}. Actor: orchestrator.

E11 — concurrency.rejected. Emitted when the concurrency manager rejects a request. Payload: {active_count, ceiling, priority, reason}. Actor: orchestrator.

Policy events.

E12 — policy.violation. Emitted when an enforcement rule denies an action. Payload: {attempted_action, profile_rule, denied_by}. Actor: sandbox.

E13 — profile.loaded. Emitted when a profile is loaded and validated. Payload: {profile_name, profile_version, profile_hash, validation_rules_passed}. Actor: orchestrator.

E14 — profile.rejected. Emitted when a profile fails validation. Payload: {profile_name, profile_version, failed_rule, error_code}. Actor: orchestrator.

Chain events.

E15 — chain.rotated. Emitted when a day's file is sealed. Payload: {sealed_date, seal_hash, event_count}. Actor: system.

E16 — chain.break_detected. Emitted when verification finds a break. Payload: {break_at_seq, expected_prev_hash, found_prev_hash, detected_by}. Actor: system.

Sixteen types. Every event type has a payload schema — a JSON Schema record in AION_SANDBOX/schemas/audit/<event-type>.schema.json. The orchestration validates every event against its schema before writing. A schema-invalid event is a bug in the orchestration, not in the enforcement — but the orchestrator refuses to write it, and the refusal is itself logged. [R] Rung 3.

4.5 Canonical Serialization and Hash Construction
The chain's integrity depends on canonical bytes: the same event must produce the same bytes on every platform. The SG's own practice (§FSVE §34.2, cited in the Reader Pipeline spec) is length-prefixed fields, sorted keys. This design adopts that convention.

Canonical serialization rules.

UTF-8 encoding. No BOM.

Keys sorted lexicographically (byte-wise on the UTF-8 representation), not locale-aware.

No whitespace between tokens. {"a":1,"b":2} not { "a": 1, "b": 2 }.

String escapes minimal — only \", \\, and control characters below U+0020. No \u escapes for characters that are valid UTF-8.

Numbers canonicalized — integers without decimal point or exponent; floats rejected (events use no floats; timestamps are strings; durations are integers in milliseconds).

Null is null. Empty string is "". Empty array is []. Empty object is {}.

No trailing newline in the serialized bytes. The newline separating JSONL records is a file-format separator, not part of the event's hash input.

Hash construction.

text
event_bytes = canonical_serialize({
    "id": event.id,
    "ts": event.ts,
    "seq": event.seq,
    "type": event.type,
    "actor": event.actor,
    "context": event.context,
    "payload": event.payload,
    "prev_hash": event.prev_hash
})
event.hash = sha256(event_bytes).hex()
The hash field itself is not part of the hashed content. This is the standard hash-chain pattern (the hash of the previous block is included; the hash of the current block is computed from everything else). [D] Rung 4.

Why sha256. The SG's own practice and the sandbox's own adoption use sha256 as the canonical hash. It is well-audited, widely available, and produces 32-byte digests — small enough to include in every event without bloating the chain. Alternatives (blake3, sha3-256) are faster or more modern; sha256 is chosen for ecosystem compatibility and because the chain's verification cost is dominated by I/O, not hashing. [S] Rung 2.

Timestamp determinism. ISO 8601 UTC with Z, milliseconds, always three digits after the decimal point (2026-10-05T14:32:11.482Z, not 2026-10-05T14:32:11.482Z). No leap-second handling — the sandbox uses the system clock's UTC time directly. If the system clock is non-monotonic (an NTP correction moves time backward), the orchestration detects seq ordering violations and logs a chain.break_detected event with detected_by: clock_anomaly. [R] Rung 3.

4.6 Daily Seals
A daily seal is a compact record proving a day's chain is intact without requiring recomputation of the full chain. It is written at rotation time (§4.2).

Seal record.

json
{
  "schema": "audit-seal-1.0",
  "date": "2026-10-04",
  "event_count": 41842,
  "first_event_seq": 1,
  "last_event_seq": 41842,
  "first_event_hash": "<sha256-hex>",
  "last_event_hash": "<sha256-hex>",
  "file_hash": "<sha256-hex>",
  "prev_day_seal_hash": "<sha256-hex>",
  "sealed_at": "2026-10-05T00:00:03.211Z",
  "seal_hash": "<sha256-hex>"
}
File hash. file_hash = sha256(concatenation of all event_bytes in the file, in seq order). Not the hash of the JSONL file bytes — the file's whitespace and newlines are not part of the canonical content, so hashing the file bytes would produce a hash that depends on the writer's formatting. Hashing the concatenation of event_bytes is canonical. [R] Rung 3.

Seal hash. seal_hash = sha256(canonical_serialize(seal_record_excluding_seal_hash)). Same canonicalization rules as §4.5.

Chain of seals. Every seal includes prev_day_seal_hash, chaining seals across days independently of the daily event files. Verifying a seal requires only the seal record and the previous day's seal hash. This allows verification of an arbitrary day's integrity without loading the full chain. [D] Rung 4.

What a seal proves. A seal with a valid seal_hash and a matching prev_day_seal_hash proves: (a) the seal record itself has not been modified since sealing; (b) the seal's file_hash matches the recomputed hash of the day's events, so the events have not been modified since sealing; (c) the day's events chain from the previous day's last event. It does not prove that no one with write access deleted the seal record and rewrote the chain — for that, the seal records must be distributed to a second medium (see §4.10).

What a seal does not prove. Authenticity of the actor. The seal binds bytes, not identities. An operator with write access to both the chain and the seal records can rewrite history consistently. The sandbox's threat model treats this as an accepted residual risk — the sandbox's audit chain is tamper-evident, not tamper-proof. [D] Rung 4.

4.7 Rotation, Compression, Retention
Rotation. Daily, at 00:00 UTC. The current <date>.jsonl is closed, its last event's hash becomes the last_event_hash in the seal, and the file is renamed to <date>.jsonl.pending for compression. After compression succeeds, the file is renamed to <date>.jsonl.zst. The seal record is written only after compression succeeds. If compression fails, the .pending file remains for the next rotation cycle to retry; the seal is not written; the next day's events reference the previous day's last event hash directly rather than through the seal. [R] Rung 3.

Compression. Zstandard (zstd) at default level (3). Chosen for: fast decompression (important for verification), reasonable compression ratio, standard tooling on Linux and available on Windows via zstandard Python package or the zstd binary. Alternative (gzip) is more portable but slower to decompress. [S] Rung 2.

Retention tiers.

Age	Location	Compression	Accessible to
0–7 days	audit/chain/	None or .zst	Orchestration, verification
8–90 days	audit/chain/	.zst	Verification
91+ days	audit/archive/	.zst	Verification (slower)
Retention is bounded by disk space. The orchestration checks available disk space at rotation time; if free space is below audit_min_free_gb (default 5), the oldest archived days are moved to cold storage (external drive or, if the operator configures, an offsite copy — disabled by default in the sovereign configuration) and their entries in audit/archive/INDEX.json are marked moved_to_cold. [S] Rung 2.

No automatic deletion. The sandbox does not delete audit days. If disk space is constrained, the sandbox refuses to start (fail-closed) rather than silently deleting history. The operator is responsible for archiving or expanding storage. [R] Rung 3.

4.8 Verification Procedure
Verification is a function verify(date) -> Verdict. The verdict is one of: VALID, INVALID { first_break_seq, reason }, INCOMPLETE { missing_range }.

Algorithm.

text
def verify(date):
    # Step 1 — load the seal record
    seal = load_seal(date)
    if seal is None:
        return INCOMPLETE { missing_range: date }

    # Step 2 — verify the seal's own hash
    if sha256(canonical_serialize(seal without seal_hash)) != seal.seal_hash:
        return INVALID { first_break_seq: None, reason: "seal_hash_mismatch" }

    # Step 3 — verify the seal chains from the previous day
    prev_seal = load_seal(previous_day(date))
    if prev_seal is not None and seal.prev_day_seal_hash != prev_seal.seal_hash:
        return INVALID { first_break_seq: None, reason: "seal_chain_broken" }

    # Step 4 — load the day's events
    events = load_events(date)
    if len(events) != seal.event_count:
        return INVALID { first_break_seq: None, reason: "event_count_mismatch" }

    # Step 5 — verify each event's hash and chain
    expected_prev_hash = seal.first_event_prev_hash
    for event in events:
        # Canonical serialization and hash recomputation
        recomputed = sha256(canonical_serialize(event without hash)).hex()
        if recomputed != event.hash:
            return INVALID { first_break_seq: event.seq, reason: "event_hash_mismatch" }
        if event.prev_hash != expected_prev_hash:
            return INVALID { first_break_seq: event.seq, reason: "prev_hash_mismatch" }
        expected_prev_hash = event.hash

    # Step 6 — verify the final hash matches the seal
    if expected_prev_hash != seal.last_event_hash:
        return INVALID { first_break_seq: seal.last_event_seq, reason: "last_hash_mismatch" }

    # Step 7 — verify the file hash
    file_hash_recomputed = sha256(concat(event_bytes for event in events)).hex()
    if file_hash_recomputed != seal.file_hash:
        return INVALID { first_break_seq: None, reason: "file_hash_mismatch" }

    return VALID
Cost. Linear in event count. A day with 100k events verifies in well under a second on the target hardware. The verification cost is dominated by canonical serialization (Python), not by hashing (C). If serialization becomes a bottleneck, the orchestration caches canonical bytes per event at write time (a parallel .canon.bin file per day) so verification reads bytes rather than re-serializing. The cache is regenerable from the .jsonl; it is a performance optimization, not a source of truth. [R] Rung 3.

Cadence. Verification runs on three triggers:

On startup — the last sealed day is verified. If it fails, the sandbox refuses to start (fail-closed) until the operator acknowledges the break.

On rotation — the just-sealed day is verified before the seal record is written. If verification fails, the seal is not written; the day is marked unsealable and the failure is logged.

On demand — aionsandbox audit verify <date> runs verification for a specified date.

What verification does not do. It does not verify that the events reflect what actually happened — only that they are internally consistent. An event that lies about the enforcement is not detectable by verification (P4's price). Verification proves integrity of the record, not truth of the record. [D] Rung 4.

4.9 Recovery from a Broken Chain
A broken chain is a first-class condition. The sandbox's response has three rules.

Rule 1 — Never silently continue. A break halts the sandbox's operation. It does not log a note and proceed. The sandbox's next startup refuses to open a new day's file until the operator has decided how to proceed. [D] Rung 4.

Rule 2 — Record the break. When a break is detected, the orchestration writes a chain.break_detected event to the current day's file, if that file is writable, or to audit/breaks/<date>-<seq>.json if not. The break record includes: the date, the sequence number where the break was found, the expected prev_hash, the found prev_hash, and the verifier's identity. [R] Rung 3.

Rule 3 — Operator decision. The break is presented to the operator (via the sandbox's CLI) with three options:

halt — the default. The sandbox refuses to run until the operator resolves the break (by restoring a known-good backup, or by accepting the tamper and continuing with a declaration).

declare — the operator declares that the break is understood and authorized (e.g., a manual repair, a filesystem issue, a hardware fault). The declaration is recorded; the sandbox resumes with the break noted in the chain as a declared condition.

fork — the operator forks the chain: a new genesis record is written with prev_genesis_hash pointing to the last known-good seal. The fork is a clean break; the pre-fork chain is retained for audit reference. This is the correct choice if the pre-fork chain cannot be verified and must not be trusted.

The operator's decision is recorded in audit/breaks/<date>-resolved.json. The decision itself is part of the chain's history. [S] Rung 2.

What the operator cannot do. The sandbox provides no mechanism to silently repair a chain, to re-derive a seal, or to overwrite an event. The design's stance is that an unrepairable chain is a fact worth recording, not a problem to hide. [R] Rung 3.

4.10 External Verification — The Second Medium
The hash chain as described is tamper-evident against accidental corruption and against modifications that do not also modify the seals. It is not tamper-evident against an actor with write access to both the chain and the seals. The design's honest limit.

The mitigation. Daily seal records are copied to a second medium. The second medium is:

A separate physical location on the same machine (a directory outside AION_SANDBOX/). This protects against directory-level tampering but not against root-level tampering.

A removable drive (USB, external HDD). This protects against root-level tampering if the drive is physically removed after the copy.

A second machine on the local network. This protects against machine compromise but requires a second machine.

Default configuration. The sandbox writes seal records to a second directory on the same machine (AION_SANDBOX/audit/seals_secondary/) and, if the operator has configured an external mount point, copies them there at rotation time. The second-medium policy is declared in AION_SANDBOX/config/audit.yml. [S] Rung 2.

What this provides. With a second medium in place, a tamper of the chain requires modifying both the primary chain and the secondary seal copy. The operator's threat model determines whether this is sufficient (typical household threat model) or not (nation-state threat model). The design names the limit; the operator decides the mitigation. [R] Rung 3.

Not implemented in v0.1. Cryptographic signing of seal records (GPG, Ed25519) is deferred to v0.2. The current design assumes the second medium is trusted; signing would extend trust to any holder of the public key, which is a different threat model and requires a key-management design. [S] Rung 2.

4.11 What the Chain Records and Does Not Record
Records.

Every enforcement event, in order, with a stable identifier.

Every process lifecycle event.

Every resource-limit event.

Every policy violation.

Every profile load, reject, or backend selection.

Every chain rotation and break.

Does not record.

The content of user data.

Command arguments (only hashes).

File contents or file paths inside the sandbox (only hashes for privacy).

Process output (only optional hashes).

Environment variable values.

Network payloads.

The caller's source code or script contents.

The chain is a structural record, not a content record. Its purpose is to prove what the sandbox enforced and when, not to reproduce what the sandbox ran. [D] Rung 4.

4.12 Stance
This part asserts:

The audit chain is append-only, hash-chained, and locally verifiable.

Events are canonicalized (length-prefixed, sorted keys, UTF-8, no whitespace) and hashed with SHA-256.

16 event types ship in v0.1, each with a fixed payload schema.

Daily seals chain across days independently of the event files.

Rotation is daily at 00:00 UTC; compression is Zstandard; retention is tiered (hot 7 days, warm 90 days, cold indefinitely).

Verification is a seven-step linear scan returning VALID | INVALID | INCOMPLETE.

A broken chain halts the sandbox; the operator chooses halt, declare, or fork.

The chain is tamper-evident, not tamper-proof. A second medium (local directory, removable drive, or second machine) extends the evidentiary boundary; the design does not implement cryptographic signing in v0.1.

This part does not assert:

That SHA-256 will not be broken. If it is, the chain's integrity claims collapse (a known residual risk).

That the second-medium configuration is sufficient for any particular threat model. The design names the limit; the operator decides.

That the event set is complete. 16 types cover v0.1's requirements; new types require schema additions and a minor version bump.

That the verification procedure is fast enough at scale. The canon.bin cache (§4.8) is the mitigation if serialization becomes the bottleneck; the cache's design is not specified here.

That operators will configure a second medium. The default is same-machine; the operator is responsible for the threat model's adequacy.

What would falsify this part:

If SHA-256's collision resistance is broken (external event), the chain's tamper-evidence claim fails.

If the canonical serialization is not deterministic across platforms (a bug), verification produces false positives (declaring valid chains invalid). This is detectable by writing a conformance test suite.

If the event volume exceeds the chain's write throughput (a target of 10k events/second sustained), the orchestration must buffer or batch, and the chain's linear order may be relaxed.

If an operator's threat model requires tamper-proof (not tamper-evident) records, the design is insufficient and requires cryptographic signing or a distributed ledger — both outside v0.1's scope.

What this part cannot determine from here:

The actual event volume of the sandbox's workloads (measurement-dependent).

The actual verification time on the target hardware (measurement-dependent).

Whether the second-medium configuration will be deployed in practice.

Whether the event set's sixteen types are the right sixteen (discoverable only when the sandbox runs).

4.13 Derived Reads Updated
Gap Map (revised).

Class	Count	Items
Known [D]	22	+ the chain design (append-only, hash-chained, seals, rotation), the event schema, the canonical serialization rules, the verification algorithm, the recovery procedure
Inferred [R]	12	+ the seal-chain semantics, the verification cost analysis, the recovery-decision shape
Unknown [?]	5	the calibration of resource limits, the performance on 2015 hardware, the exact WSL2 startup time, the Hyper-V availability, the chain's behavior at target event rate
Ratio: 22:12:5. The design's integrity layer is more grounded than its policy layer (Part 3's ratio was 17:10:5). Directional.

Coherence ratio (revised). Plan primitives used in Part 4: Container (events), Transform (canonical serialization), Bound (append-only, hash boundary), Connect (hash chain), Recurse (rotation and verification), Synchronization (sequence and time ordering). Six of six. Formative (Transform + Connect + Recurse) / Containing (Container + Bound + Synchronization) = 3/3 = 1.0. Unchanged across Parts 2–4.

Primary primitive (revised). Bound remains primary. Part 4 strengthens the interpretation: the chain is a Bound — it separates events that happened from events that did not, and its hash chain is the enforcement of that separation. The sandbox's primary primitive expresses itself in three layers: the kernel boundary (Layer 1), the policy boundary (Layer 3), and the evidentiary boundary (Part 4). Bound is not the sandbox's boundary; Bound is what the sandbox is, at all three layers. [R] Rung 3.

END OF PART 4.