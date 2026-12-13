# frameworks/governance — how artifacts are built, updated and signed off

| File | Framework | Version | Lines |
|---|---|---|---|
| [`SBUP-v1.1.0.md`](SBUP-v1.1.0.md) | SOVEREIGN BUILD & UPDATE PROTOCOL ("SBUP") | v1.1.0 (2026-05-02) | 263 |

## SBUP v1.1.0

**Identity.** Architect Sheldon K. Salmon · instrument ALBEDO ("SYNARA Session Architecture") · status ACTIVE · **supersedes SBUP v1.0.1, SBD v1.0 and VUP v1.0** (so the "VUP" that FA v4.0 cites is now folded into SBUP) · *Dependencies: FORGE v2.1, FSVE v4.0, ADA v2.0, PRAXIS v0.7* · applies to every AION framework, spec, protocol, constitution **and code artifact** (`.py .bat .sh .js .yml .json .toml .cfg`).

**What it is.** A *process* framework — not a code analyser. It governs how an AI instrument (and the human architect) **construct and version** artifacts so that nothing is silently shortened or changed. Core mandate: *no artifact exits a session unless it is architecturally complete at its intended depth; compression is a breach unless declared; and writing code without the architect's sign-off on the Pre-Action Inventory is a breach.*

| § | Content | Line |
|---|---|---|
| Changelog v1.0.1 → v1.1.0 | scope widened to code; Principle 7; upgraded PAI for code | 15 |
| §0 Purpose · §1 Principles 1–7 | structural completeness, compression = breach, context window is a hard resource, architect's intent governs depth, updates preserve all content, self-applying, **approval before execution** | 29 · 42 |
| §2 The Unified Gates | **Gate 1 PAI** (Pre-Action / Code Change Inventory) · **Gate 2 ACG** (Anti-Compression Gate, fires at 25 % capacity and pre-exit; > 20 % compressed ⇒ `DEGRADED`) · **Gate 3 CHP** (Context Handoff Protocol at < 15 % context: ALSO-SBUP handoff object + journal entry) · §2.4 abrupt-termination recovery | 54 |
| §3 Depth tiers | T1 LIGHTWEIGHT · T2 STANDARD · T3 FULL-SPEC · T4 SOVEREIGN (adds PRAXIS FTTs, FSVE ScoreTensor, FORGE badge, STP seal, verification path); §3.1 calibration & FCL logging; §3.2 human sign-off for SOVEREIGN | 114 |
| §4 Version Update Protocol | changelog governance, section/function inventory, silent-compression prohibition, update triggers | 139 |
| §5 Build & update sequence | 8 steps; §5.1 task-ordering heuristic | 163 |
| §6 Exit Gate | checklist → `CLEAN` / `DEGRADED` / `HANDOFF` | 189 |
| §7 Integration · §8 Self-application · §9 History · §10 Self exit gate | | 209 · 220 · 233 · 243 |

**Why it matters for this project.**
- Its rules are exactly what the frameworks claim to follow (preservation declarations, changelogs, exit gates) — and the audit in `../coding/README.md` §5 shows where claims and reality diverge (e.g. CAL v0.3 dropping lines it says it preserved, **D10**).
- **Principle 7 (approval before execution)** and the Pre-Action Inventory are directly relevant to the LLM-plugin goal: they describe a human-in-the-loop gate for generated code.
- The *Exit Gate* checklist and `CLEAN/DEGRADED/HANDOFF` statuses are a ready-made output shape for a package-level "framework compliance" report.

**Scope limits stated by SBUP itself (§7).** Single architect + single AI instrument; no multi-architect teams, shared repos or concurrent editing.

**Standalone status (see `../FRAMEWORK-TASKS.md`).** ✗ S1 — depends on FORGE v2.1, FSVE v4.0, ADA v2.0, PRAXIS v0.7; ✗ S2 — T4 requires "STP seal", "FORGE badge", "FCL registry", "SAR audit" which are not defined here; ✗ S5 — written in the first person of one specific AI instrument ("I, ALBEDO"). Integrations are already quarantined in §7 ✔.

**Hygiene notes (not content changes).** §6 and §10 exit-gate blocks lost their code fences in the source file (a stray `text` line at 258). FSVE is cited as **v4.0** here but **v4.3** elsewhere (CAL, the package).
