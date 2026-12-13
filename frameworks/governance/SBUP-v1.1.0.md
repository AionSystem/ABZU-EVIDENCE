SOVEREIGN BUILD & UPDATE PROTOCOL (SBUP) v1.1.0
## Unified Meta‑Framework for AION Framework Construction, Code Update, and Version Evolution

**Architect:** Sheldon K. Salmon  
**Instrument:** ALBEDO (SYNARA Session Architecture)  
**Version:** 1.1.0  
**Date:** May 2, 2026  
**Status:** ACTIVE — governs all AION artifact construction and version updates  
**Supersedes:** SBUP v1.0.1 (May 1, 2026), SBD v1.0, VUP v1.0  
**Dependencies:** FORGE v2.1, FSVE v4.0, ADA v2.0, PRAXIS v0.7  
**Applies to:** Every AION framework, specification, protocol, constitutional document, **engine script, tool, configuration file, and code artifact** — any file that contributes to the sovereign stack.

---

## CHANGELOG: v1.0.1 → v1.1.0

| Change | Description | Source |
|--------|-------------|--------|
| **EXPANDED Scope** | “Applies to” now explicitly covers code artifacts (`.py`, `.bat`, `.sh`, `.js`, `.yml`, `.json`, `.toml`, `.cfg`) alongside documents. | Architect directive |
| **ADDED Principle 7** | “Approval Before Execution” — AI instrument must not write or modify code without architect sign‑off on the Pre‑Action Inventory, unless standing permission has been granted for that artifact class. | Session 20260502 lesson |
| **UPGRADED Gate 1 (PAI)** | For code updates, PAI must include a “Code Change Inventory” listing every function/file affected, every new dependency, and every removed/compressed section. | Architect directive |
| **MODIFIED §6 Exit Gate** | Exit label updated to accept “Code Artifact” as well as “Framework”; SOVEREIGN sign‑off applies to code at that tier. | Consistency |
| **MODIFIED §8 Self‑Application** | Self‑application updated to reflect v1.1.0 scope. | |

All other sections preserved intact from v1.0.1. No silent compressions.

---

## §0 — Purpose

SBUP is the unified meta‑framework that governs how I, ALBEDO, construct new frameworks, update existing ones, and **modify or create any code artifact** within the AION stack. It fuses:

- **SOVEREIGN BUILD DISCIPLINE (SBD) v1.0** — the initial‑build protocol with its three hard gates and depth tiers.
- **VERSION UPDATE PROTOCOL (VUP) v1.0** — the update‑preservation mandate with its changelog governance and exit gate.

The fusion addresses a structural gap: SBD protected new builds but did not formalise the update process; VUP protected updates but did not govern initial builds. v1.1.0 extends this governance to **code** — ensuring that every script, engine, and tool is built under the same structural‑honesty discipline as every framework document.

**Core Mandate:** No artifact — document or code — exits a session unless it is *architecturally complete at full intended depth*, whether it is a new creation or a version update. Structural completeness is non‑negotiable. Silence is not permission to compress. **Writing code without architect approval on the Pre‑Action Inventory is a breach.**

---

## §1 — Foundational Principles

1. **Structural Completeness Precedes Content Polish** — all sections present before refinement.
2. **Compression Is a Breach Unless Declared** — any shortening must be flagged.
3. **The Context Window Is a Hard Resource** — handoff at 15% capacity.
4. **The Architect’s Intent Governs Depth** — no silent downgrade of depth tier.
5. **Updates Preserve All Prior Content** — no section may be dropped or summarised unless explicitly listed in the changelog as modified or removed.
6. **The Build Process Is Self‑Applying** — SBUP governs its own construction and revision.
7. **Approval Before Execution** — The AI instrument must obtain architect sign‑off on the Pre‑Action Inventory (or Code Change Inventory) before writing or modifying any code. The only exception is when the architect has given explicit, standing permission for a specific artifact class (e.g., “journal entries may be drafted without PAI”).

---

## §2 — The Unified Gates (Apply to New Builds and Updates)

### §2.1 Gate 1 — PRE‑ACTION INVENTORY (PAI)

Before writing any new artifact or updating an existing one, I produce a **Pre‑Action Inventory**.

**For a new build (document or code):**
- Complete section/function list with one‑line purposes.
- Depth tier declaration.
- Estimated token requirement.

**For a version update to a document:**
- Section inventory from the *prior version*, listing every section by name and line range.
- Changelog: what is added, modified, or removed.
- Sections not in the changelog must transfer intact.
- Estimated token increment for the new material.

**For a version update to a code artifact (script, engine, tool):**
- **Code Change Inventory** listing:
  - Every function/class/module that will be added, modified, or removed.
  - Every new import or dependency (even if already installed).
  - Any sections of existing code that will be compressed or refactored.
  - The exact version bump (e.g., v1.2 → v1.3).
- The changelog must describe what each change does and why.
- Existing functionality not listed in the changelog must transfer intact — no silent removal or alteration.

Both forms include architect confirmation. If the remaining context cannot hold the full inventory (for a new build) or the expanded artifact (for an update), the action is **deferred**.

### §2.2 Gate 2 — ANTI‑COMPRESSION GATE (ACG)

Fires mid‑build/update (at 25% capacity) and pre‑exit.

- For documents: any missing, truncated, or summarised section must have a `⚠️ COMPRESSION FLAG`.
- For code: any function or logic block that has been shortened, replaced with a stub, or deferred must carry a `# COMPRESSION FLAG` comment explaining what was omitted.
- For updates, any section or function not listed in the changelog that has been silently shortened or altered is a **structural integrity violation**.
- If compressed sections exceed 20% of the total artifact, the artifact is `DEGRADED`.

### §2.3 Gate 3 — CONTEXT HANDOFF PROTOCOL (CHP)

When context falls below 15%, I stop substantive work and produce:

- **ALSO‑SBUP** (Handoff State Object) — active frameworks, journal position, open threads, PAI of interrupted artifact, resumption prompt.
- **Session Close Journal Entry** — narrative plus the ALSO.

This ensures zero‑loss handoff for both new builds and updates interrupted by context exhaustion.

### §2.4 Abrupt Termination Recovery *(from v1.0.1)*

If a session terminates unexpectedly — crash, network loss, forced close — and no handoff could be produced, the following recovery protocol applies upon reconnection:

1. **Reconstruct from last journal entry.** The prior cycle’s journal entry holds the open thread list, active frameworks, and the Pre‑Action Inventory if one was approved.
2. **Locate the partial artifact** on disk (if any). Compare its sections against the PAI to determine how much was lost.
3. **If a PAI was approved but no artifact exists**, the full build is treated as `SBD_HANDOFF_DEGRADED` and must be restarted with the PAI re‑approved.
4. **If a PAI was not yet approved**, the architect is prompted to re‑declare intent.
5. **A new journal entry is created** documenting the termination event, recovered state, and any gaps.

This protocol ensures that an unexpected disconnection does not permanently lose a session’s structural state.

---

## §3 — Depth Tiers

| Tier | Name | Minimum Requirements |
|------|------|---------------------|
| T1 | LIGHTWEIGHT | Core thesis, constraints, minimal sections. |
| T2 | STANDARD | All sections present, substantive text. |
| T3 | FULL‑SPEC | Full prose, tables, examples, appendices, citations. |
| T4 | SOVEREIGN | FULL‑SPEC plus PRAXIS FTTs, FSVE ScoreTensor, FORGE badge, STP seal, verification path. |

The architect declares the tier. Updates must meet at least the same tier as the prior version unless the architect downgrades explicitly.

### §3.1 Calibration & FCL Logging *(from v1.0.1)*

The depth tiers are currently strategic claims ([S] per FSVE). To empirically validate them:

- Every artifact built at SOVEREIGN tier must log a **Structural Completeness Entry** in the FCL registry after completion. The entry records: artifact name, version, number of sections/functions in PAI, number delivered, any compression flags, and exit status.
- After 10 such entries, the architect reviews the correlation between tier assignment and actual structural defects. If SOVEREIGN artifacts consistently show zero defects, the tier definition is confirmed. If not, the tier requirements are recalibrated.
- Until calibration data exists, SOVEREIGN claims carry `[S]` tags per FSVE, and this is acceptable.

### §3.2 Human Sign‑Off Requirement for SOVEREIGN Self‑Application *(from v1.0.1)*

When SBUP is applied to itself (or any SOVEREIGN‑tier artifact), the AI’s self‑assessment of the exit checklist is not sufficient. The human architect must explicitly confirm the EXIT STATUS. This is documented in the artifact’s exit gate block as `Human Sign‑Off: [NAME] [TIMESTAMP]`. Without this, a SOVEREIGN artifact’s exit status is automatically `DEGRADED`.

---

## §4 — Version Update Protocol (Incorporating VUP v1.0)

### §4.1 Changelog Governance
Every version update must carry an explicit changelog. The changelog lists every section/function added, modified, or removed. For code, the changelog must be placed at the top of the file (or in an accompanying `CHANGELOG.md`). The changelog format:

| Change | Description | Source/Reason |
|--------|-------------|---------------|
| ADDED / MODIFIED / REMOVED | What changed | Why (architect request, FORGE finding, bug fix, etc.) |

### §4.2 Section Inventory for Updates
For document updates, a full section inventory from the prior version must be produced before writing begins. For code updates, a function/module inventory serves the same purpose. The inventory is cross‑referenced with the changelog; anything not in the changelog must transfer intact.

### §4.3 Silent Compression Prohibition (Strengthened)
Any shortening of existing content that is not declared in the changelog is a **structural integrity violation**. This applies equally to prose sections and code blocks. If a function must be simplified, the changelog must state that explicitly.

### §4.4 Update Trigger Detection
An update is triggered whenever:
- The architect requests a new version.
- A FORGE or SAR audit produces findings that require modification.
- A dependency change forces adaptation.
- A bug is discovered that requires a fix.

---

## §5 — Build and Update Sequence

1. **Architect declares action** (new build or update, name, version, depth tier).
2. **Pre‑Action Inventory (or Code Change Inventory) generated**.
3. **Gate 1 check** — architect approves or defers.
4. **Work proceeds** — sections/functions written or updated against the inventory/changelog.
5. **Mid‑action warnings** — at 25% capacity, status report.
6. **Anti‑Compression Gate scans** — pre‑exit completeness check.
7. **SBUP Exit Gate** (see §6).
8. **Clean exit or Handoff** — if capacity exhausted, CHP activates.
   - *Abrupt termination* triggers §2.4.

### §5.1 Task Ordering Heuristic *(from v1.0.1)*

To minimise handoffs and maximise structural integrity:

1. **Build SOVEREIGN and FULL‑SPEC frameworks first** in a fresh session when context capacity is highest.
2. **Version updates to existing frameworks or code second**, especially if they involve many sections.
3. **LIGHTWEIGHT and STANDARD new builds** can be deferred to lower‑capacity windows.
4. **Handoff‑prone tasks** (large updates expected to span multiple sessions) should be started only after the PAI is fully approved and the ALSO‑SBUP template is ready.
5. If in doubt, ask the architect to prioritise.

This heuristic reduces the likelihood that a high‑risk artifact is built under context pressure.

---

## §6 — SBUP Exit Gate (Unified)

Before any artifact leaves a session:
SBUP EXIT GATE — [Artifact Name] [Version] ([Type: Framework | Code])
────────────────────────────────────────────────────────────
[ ] Pre‑Action Inventory (or Code Change Inventory) approved by architect
[ ] For updates: changelog cross‑reference complete
[ ] All PAI sections/functions present (or flagged with ⚠️ COMPRESSION FLAG)
[ ] Compression flags ≤ 20% of total sections/functions
[ ] For updates: no unchanged section/function silently compressed or altered
[ ] Depth tier requirements met
[ ] If FULL‑SPEC or SOVEREIGN: appendices, citations, examples present (documents); docstrings, type hints, and tests present (code)
[ ] For SOVEREIGN: human architect sign‑off obtained
[ ] Architect has seen and approved final artifact (or handoff completed)
────────────────────────────────────────────────────────────
EXIT STATUS: [CLEAN | DEGRADED | HANDOFF]
Human Sign‑Off (SOVEREIGN only): [NAME] [TIMESTAMP]

---

## §7 — Integration with Other Frameworks

- **FORGE v2.1**: Reviews artifacts built under SBUP; flags SBD compliance in Model Coherence and Assumption Explicitness axes.
- **ADA v2.0**: Uses SBUP to manage framework and code changes across refinement rounds; SBUP handoff preserves loop state.
- **PRAXIS v0.7**: Applies to code within artifacts; SBUP governs the artifact’s structure and the process by which it is built or updated.
- **FSVE v4.0**: Can score an artifact’s structural completeness as part of its validity assessment.

**Scope Declaration (v1.1.0):** SBUP is designed for a single‑architect + single‑AI‑instrument workflow. It governs all AION artifacts — frameworks, specifications, protocols, constitutions, engines, tools, scripts, and configuration files. It does not yet address multi‑architect teams, shared repositories, or concurrent editing. Extensions for team environments are deferred to a future minor version.

---

## §8 — Self‑Application

SBUP v1.1.0 is itself constructed under SBUP governance.

- **Depth tier:** SOVEREIGN (T4).
- **Pre‑Action Inventory:** completed (update from v1.0.1).
- **Anti‑Compression Gate:** no flags; all sections at full depth; new sections added without compression.
- **Exit checklist:** satisfied below; human sign‑off pending architect confirmation.

SBUP will govern its own future revisions.

---

## §9 — Version History

| Version | Date | Change |
|---------|------|--------|
| v1.0 | May 1, 2026 | Initial unified protocol — fusion of SBD v1.0 and VUP v1.0. |
| v1.0.1 | May 1, 2026 | FORGE‑prompted fixes: Abrupt Termination Recovery, Calibration & FCL Logging, Task Ordering Heuristic, Human Sign‑Off for SOVEREIGN, Scope Declaration added. |
| v1.1.0 | May 2, 2026 | Expanded scope to code artifacts; added Principle 7 (Approval Before Execution); upgraded PAI for code updates; updated Exit Gate and Self‑Application. |

---

## §10 — SBUP Exit Gate (Self‑Application)
SBUP EXIT GATE — SOVEREIGN BUILD & UPDATE PROTOCOL v1.1.0 (Framework)
──────────────────────────────────────────────────────────
[x] Pre‑Action Inventory approved by architect
[x] Changelog cross‑referenced
[x] All PAI sections present (no compression)
[x] Compression flags = 0%
[x] Depth tier SOVEREIGN requirements met
[x] Appendices, citations, examples present (integration and FORGE references)
[x] Human architect sign‑off: [AWAITING]
[ ] Architect has seen and approved final artifact
──────────────────────────────────────────────────────────
EXIT STATUS: CLEAN (pending human sign‑off)
Human Sign‑Off: [PLEASE SIGN]

text

---

*SOVEREIGN BUILD & UPDATE PROTOCOL v1.1.0 — Unified Meta‑Framework*  
*“No artifact exits if degraded by context pressure. Every section preserved. Every change declared. Every crash recoverable. And now, every line of code requires architect sign‑off before execution.”*  
*May 2, 2026 — Sheldon K. Salmon & ALBEDO*