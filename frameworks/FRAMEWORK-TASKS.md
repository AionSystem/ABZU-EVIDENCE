# FRAMEWORK-TASKS.md — which frameworks need building, updating or straightening

This is the **work list for the specifications themselves** (the `.md` frameworks), separate from `TASKS.md` at the repo root (which tracks the Python package). The two are linked: a framework is turned into code only **after** its spec here is standalone, consistent and signed off by the owner.

> **Scope rule (owner, 2026-12-13):** we are *not* turning frameworks into code yet. First we update and straighten the specs. Many have not been touched for a long time, and all must be **standalone**.

> **Owner rulings recorded (2026-12-13, second batch):** (1) FSVE is a **math framework being rebuilt from scratch** — listed here only as a placeholder, *not reviewed*; (2) "drop the Pioneer framework" — see Q10 (no framework by that name exists in anything supplied; nothing was removed); (3) CAL v0.2, PRAXIS v0.7, SBUP v1.1.0 and DUAL-HELIX v2.0 supplied and filed.

Status legend: `[ ]` todo · `[~]` in progress · `[x]` done · `NS` = not yet supplied to the repo · `?` = needs the owner's confirmation.

---

## 1. The standalone rule (applies to every framework)

Every AION framework must work **on its own**: someone (or an LLM) who has only that one document can apply it completely.

A framework is **standalone** when all of these hold — use this as the acceptance checklist for every spec:

| # | Requirement | Test |
|---|---|---|
| S1 | **`Required dependencies: none`** is declared in the version header. | Header field present and literally "none". |
| S2 | **Every check, term, tag and format it uses is fully defined inside the document.** No "incorporated by reference", no "see v0.2", no "as defined in PRAXIS". | Search the file for `by reference`, `see v0.`, `carried forward … from`, `preserved … from`; zero hits that point outside the file. |
| S3 | **Integrations are optional and quarantined** in one section ("Optional integrations"). The framework's results are identical with every integration absent. | Delete that section; nothing else refers to it. |
| S4 | **Its own governance is inline** — version header, changelog, preservation declaration, exit gate are written out, not "per SBUP/VUP". | The exit-gate checklist is in the file. |
| S5 | **No circular or hidden coupling:** a numbered check/principle may not depend on another framework's numbering. When two frameworks share a concept (e.g. a PRAXIS check), each carries its **own full copy** of the definition. | Each id used is defined in this file. |
| S6 | **Self-describing identity:** name, version, date, authors, status, supersedes, scope, "what it is / is not". | Header complete. |
| S7 | **Machine-readable appendix** (for tooling / LLM-plugin use): a table or JSON block listing every check id, name, trigger, tier requirements, severity, output fields. Generated from, and consistent with, the prose. | Appendix present; ids match the prose 1:1. |
| S8 | **Internally consistent:** counts, tier tables and cross-references agree everywhere in the document. | No contradictions (e.g. "all 20 checks" vs per-tier subsets). |

**Consequence of duplication (decision, recommended):** because standalone forbids pointing at other specs, shared definitions will be **copied** into each framework. To stop copies drifting, the repo will keep one machine-readable **check catalogue** (`frameworks/catalog/`, built later) from which each framework's appendix (S7) is validated by a test. *Owner to confirm this approach.*

---

## 2. Standalone audit of the frameworks supplied so far

Findings from reading the supplied specs against S1–S8. ✗ = violates the rule today.

### CAL v0.3 — `coding/CAL-v0.3.md`
| Rule | Result | Evidence |
|---|---|---|
| S1 | ✗ | Header: *Dependencies: FUNCTIONAL-ARCHITECTURE v4.0 · SECH v0.1 · SBUP v1.1.0 · EVC v1.0* |
| S2 | ✗ | Layer A (FTT-1..14), Layer C (CAL-01..10), Layer D (ECI-01..10), §4 stage architecture and the §7 twenty-dimension map are all "incorporated by reference" to CAL v0.2 / PRAXIS v0.7 (lines 573–604, 1109–1138, 1165). **34 of the 59 checks have no full definition in the document.** |
| S3 | ✗ | §13 makes FA and SECH part of the required stack order. |
| S4 | ✗ | Exit gate refers to SBUP; version history refers to v0.2 content "preserved". |
| S5 | ✗ | Uses PRAXIS ids (FTT-1..14) without defining them in full. |
| S7 | ✗ | No machine-readable appendix. |
| S8 | ✗ | §10 says "all 20 CAL checks" mandatory, then gives per-tier subsets; tier table differs from POLY-ENGINEER. |

### FUNCTIONAL-ARCHITECTURE v4.0 — `coding/FUNCTIONAL-ARCHITECTURE-v4.0.md`
| Rule | Result | Evidence |
|---|---|---|
| S1 | ✗ | Grounded in "PRAXIS v0.7"; header mentions VUP compliance. |
| S2 | ~ | **Mostly self-contained** — the Pre-Check (§14) carries function-level text for FTT-1..14 (minus FTT-5). But PRAXIS is cited as the source and §14 says it is "Stage 0 of PRAXIS". |
| S3 | ✗ | §12 integrations (FSVE, ANCHOR/GRAFT, VERITAS, PHYSICS-AS-UI, FORGE, AI Codegen) are inline in the main flow, not quarantined. |
| S4 | ~ | Own exit gate present (VUP-style) but names VUP. |
| S7 | ~ | Metadata schema (§6) is machine-readable YAML; no id/threshold catalogue. |
| S8 | ✗ | Pre-Check has 13 FTT blocks (no FTT-5) while POLY-ENGINEER counts 14. |

### POLY-ENGINEER v2.2 — `coding/POLY-ENGINEER-v2.2.md`
| Rule | Result | Evidence |
|---|---|---|
| S1 | ✗ | *Dependencies: ALBEDO-CORE v4.4, SBUP v1.1.0, CAL v0.3 (spec), FA v4.0 (spec), FÓRMIO v2.0.* |
| S2 | ✗ | CAL/FA rule-bases are named (`cal_rules.json`, `fa_rules.json`) but not supplied or embedded; "Quick PDE+EAE" smoke test, role registry, 11 personas, safe mode are described only as v2.0/v2.1 features not present in this document. |
| S3 | ✗ | CAL and FA are *required* inputs of §3–§4, not optional. |
| S7 | ~ | Manifest example given; no rule-base catalogue. |
| S8 | ✗ | Tier tables disagree with CAL §10 (HIGH, MEDIUM). Placeholder seal hash. |

Full discrepancy log: `coding/README.md` §5 (D1–D13).

### PRAXIS v0.7 — `coding/PRAXIS-v0.7.md`
| Rule | Result | Evidence |
|---|---|---|
| S1 | ✗ | No dependency header; declares itself part of "Stack: PUF v1.5 \| SS v1.0 \| AION Constitutional Stack". |
| S2 | ~ | **Nearly self-contained** — all 14 FTT checks, stages, dimension map, output formats are written out in full. Gaps: Stage 3 leans on **Sebesta's book** (chapter numbers cited, criteria R/W/Re/C used) without restating them; PUF/SS undefined. |
| S3 | ✔ | No framework integrations in the flow. |
| S4 | ~ | Has a "Preservation declaration" and deltas (v0.5→v0.6, v0.6→v0.7) but no exit gate. |
| S7 | ✗ | No machine-readable catalogue (but output blocks are regular — easy to extract). |
| S8 | ✔ | Internally consistent (14 checks everywhere). **Best candidate to become the first standalone framework**, and the authoritative text for FTT-1..14. |

### CAL v0.2 — `coding/CAL-v0.2.md`
Same S1–S5 failures as CAL v0.3 (dependencies FA/SECH/SBUP/EVC; §7 Lens map and stage text partly "from PRAXIS v0.7"), **but** it does contain the complete CAL-01..10 / ECI-01..10 text and the 20-row Lens map. Plus D11 (condensed FTT copies), file hygiene (no title line, `.md.txt`). Superseded; kept as source material.

### SBUP v1.1.0 — `governance/SBUP-v1.1.0.md`
| Rule | Result | Evidence |
|---|---|---|
| S1 | ✗ | *Dependencies: FORGE v2.1, FSVE v4.0, ADA v2.0, PRAXIS v0.7.* |
| S2 | ✗ | Depth tier T4 requires "FSVE ScoreTensor, FORGE badge, STP seal" and FCL registry / SAR audits — none defined in the file. Written in the first person of one AI instrument ("I, ALBEDO"). |
| S3 | ✔ | Integrations are already isolated in §7. |
| S4 | ✔ | Own changelog, version history, exit gate (§6, §10). |
| S8 | ~ | Exit-gate blocks lost their code fences (rendering only). |
Note: it **supersedes VUP v1.0 and SBD v1.0**, so those are no longer separate frameworks. Process framework (governs authoring), not a code analyser.

### DUAL-HELIX v2.0 — `prompts/DUAL-HELIX-v2.0.md`
| Rule | Result | Evidence |
|---|---|---|
| S1 | ✗ | No dependency header; built on VELA / VELA-C / TOPOS. |
| S2 | ✗ | "VELA", "VELA-C", "TOPOS", "the veils", "the bin / shared bin mechanics" are used but never defined. |
| S5/S6 | ✗ | No scope statement for use outside AION; mandatory fixed closing sentence ("…into dragon lairs"). |
| S7 | ✗ | Prompt steps not machine-readable. |
Domain note: prose/prompt framework — **not** part of the code-checking pipeline.

---

## 3. Build / update list

Order is a recommendation (foundations first, because later specs embed them). **The owner decides priority.**

### 3.1 Framework builds requested

#### [ ] CAL v0.4 — `coding/CAL-v0.4.md` *(new version, supersedes v0.3)*
Goal: a **standalone, internally consistent** Code-As-Language specification. Do not turn into code yet.
Requirements:
- [ ] **Self-contained (S1–S6):** write out in full every definition currently "by reference": FTT-1..14 (use **PRAXIS v0.7 as the authority** — D11), FTT-CAL-01..10 and FTT-ECI-01..10 (from `CAL-v0.2.md` lines 673–1002), the §4–§8 stage architecture, and the 20-dimension Lens map (`CAL-v0.2.md` line 1062). **Source material is now in the repo (D1, D8 resolved by supply).**
- [ ] **Restore the four constraint lines v0.3 silently dropped (D10)** or explicitly mark them removed with a reason: Minsky certification mandatory for all loops; FTT-14 on any new system design; ECI-03 on every read path; ECI-06 non-negotiable for archival/training data. Reconcile FTT-12's trigger wording (D12).
- [ ] **One authoritative tier table** replacing the conflicting CAL §10 / POLY §3.2 tables (D2); fix the "all 20 CAL checks" contradiction (D3). Each tier → exact set of checks and the action on violation (BLOCK / WARN / LOG_ONLY).
- [ ] **Decide FTT-5 (Turing Check)**: kept as a design-level check; state explicitly whether it applies at function level (D4).
- [ ] **Remove required dependence on FA / SECH / SBUP / EVC.** Anything CAL needs from them (error-code/syndrome-completeness rules from SECH; exit-gate and preservation rules from SBUP/VUP; claim-verification tags from EVC) is written into CAL itself, or demoted to an *Optional integrations* section.
- [ ] **Stable ids:** keep existing check ids so older reports stay interpretable; add a compatibility table v0.3 → v0.4.
- [ ] **Machine-readable appendix (S7):** every check id, name, layer, trigger, tier membership, severity, output fields; consistent with the prose.
- [ ] **Resolve the audience statement:** CAL §13 says it is "not a public product … not for teams", but the package is meant to be universal. Owner to decide the wording for v0.4 (`?`).
- [ ] **Add what the code actually needs** that v0.3 lacks: static-detectability class for each check (AST-checkable / needs-runtime / needs-human), so tooling knows what can be automated.
- [ ] Add the owner's v0.4 additions (new sources / checks) — *owner to specify* (`?`).
- [ ] Preservation + changelog v0.3 → v0.4; exit gate written inline.
Open questions for the owner: new checks or sources to add in v0.4? Keep "59" as the headline number or renumber? Keep the v0.3 layer lettering (A PRAXIS · B APD · C CAL · D ECI) or the v0.2 one (A PRAXIS · B CAL · C ECI)?

#### [ ] FSVE — **math framework, rebuild from scratch** *(placeholder entry — not reviewed)*
Owner ruling (2026-12-13): FSVE is a **math framework** that must be **rebuilt from scratch**; no review of any existing FSVE material is needed yet. This entry only reserves its place in the plan.
- [ ] Owner supplies the rebuilt spec (suggested domain folder: `frameworks/math/`).
- [ ] Audit against S1–S8 and write the standalone version.
- [ ] Only then: decide what replaces `src/aionsystem_test/fsve_score.py` (today a **placeholder**, not a faithful implementation), the manifest `fsve_score` block, and the 15 test files that use it.
- Cited elsewhere as "FSVE v4.3" (CAL, package) and "FSVE v4.0" (SBUP, D13) — version naming to be settled by the rebuild.

### 3.2 Updates to frameworks already supplied

#### [ ] FUNCTIONAL-ARCHITECTURE v4.0 → next version (`v4.1` or `v5.0` — owner `?`)
- [ ] Make standalone: declare `Required dependencies: none`; reword "grounded in PRAXIS v0.7" so the document defines what it uses; move §12 integrations into an *Optional integrations* section (S3).
- [ ] Fix D4: align the Pre-Check with the FTT count (add FTT-5 at function level or state it is excluded and why).
- [ ] Decide the canonical short name (**FA** vs **FUNCTIONAL-ARCHITECTURE**, D5) and use it consistently.
- [ ] Add a machine-readable catalogue (principles P-1..P-20, AP-1..AP-19, testing patterns, FQI axes/weights/caps, Pre-Check blocks with relevance filter) — S7.
- [ ] Make FQI computable by tooling: define which sub-factors are AST-detectable vs need declared metadata.

#### [ ] POLY-ENGINEER v2.2 → v2.3
- [ ] Make standalone (S1–S3): embed, or make optional, CAL and FA; define or drop "Quick PDE+EAE", ALBEDO-CORE, FÓRMIO, role registry, personas, safe mode references (D7).
- [ ] Take the tier tables from the single authoritative source in CAL v0.4 (D2) and the corrected FTT count (D4).
- [ ] Replace the placeholder seal (D9); align the manifest schema with what the package actually writes (`engine_version`, `schema_version`, `frameworks_applied`, `cal_audit`/`fa_audit`, `forge_verdict`, `fsve_score`, `compliance_bypass_record`, `integrity_seal`).
- [ ] Decide whether roles/personas are in scope for the package (`?`).
- [ ] Now that a reference implementation exists (this repo), revise §5/§8 ("deferred until sovereign platform").

#### [ ] PRAXIS v0.7 → v0.8 *(candidate first standalone framework)*
- [ ] Make standalone: add `Required dependencies: none`; restate the Sebesta criteria (R/W/Re/C and the Stage 3 dimensions' decision questions) instead of citing chapter numbers; define or drop PUF/SS.
- [ ] Decide which of the 9 declared **v0.8 candidates** (Dijkstra wp-calculus, Brooks, NATO reports, Minsky Ch. 4/10, calibration data, **domain profiles**, **inverse mode**, coordinator pattern) are in scope — *domain profiles* and *inverse mode* map directly onto the package (per-domain check weights; analysing existing code).
- [ ] Add a machine-readable FTT catalogue (id, trigger, blocking?, output fields) and an exit gate (S4/S7).

#### [ ] SBUP v1.1.0 → next version
- [ ] Standalone (S1/S2/S5): inline or demote FORGE/FSVE/ADA/PRAXIS; define STP seal, FCL registry and SAR audit or move them to optional integrations; generalise the "I, ALBEDO" wording to "the instrument".
- [ ] Decide how SBUP's gates map to the package (Pre-Action Inventory ⇒ a pre-generation plan for `amplify`; Anti-Compression Gate ⇒ diff check of regenerated artifacts; exit statuses `CLEAN/DEGRADED/HANDOFF` ⇒ report status) — **design only, no code yet**.
- [ ] Fix the broken exit-gate code fences (§6, §10).

#### [ ] DUAL-HELIX v2.0 → next version
- [ ] Define VELA, VELA-C, TOPOS, "veils" and "bin" inside the document or replace with plain terms (S2).
- [ ] Make the closing sentence optional / configurable; add a scope statement for non-AION use; add a machine-readable step list.
- [ ] Decide whether it belongs to the code-checking product at all or to a separate "prose" module (`?`).

### 3.3 Frameworks referenced by the supplied specs but **not yet supplied (NS)**
Each needs: owner supplies the current document → audit against S1–S8 → update to standalone. (Already supplied since the first batch: PRAXIS v0.7, CAL v0.2, SBUP v1.1.0 — and SBUP **replaces VUP v1.0 / SBD v1.0**, so those two are no longer separate items.)

| Framework | Last known version | Referenced by | Why we need it / notes |
|---|---|---|---|
| **FSVE** | "v4.3" / "v4.0" | POLY, SBUP, `src/` | Math framework — **rebuild from scratch** (see 3.1). |
| **FORGE** | v2.1 | POLY, SBUP, `src/` (`forge_audit.py`) | Implemented from changelog descriptions (DCG, CGP, Cq). Needs its real spec and a standalone pass. |
| **PDE** | v0.5 | `src/` (`pde_types.py`) | Finding/register schema, PDES score, 12 domains — implemented from descriptions. Needs its real spec. |
| **SECH** | v0.1 | CAL, FA | Structured error codes, syndrome completeness. Directly relevant to the planned **risk and failure-code catalogue**. |
| **EVC** | v1.0 | CAL | Epistemic verification of claims (`[D][R][S][?]`). |
| **ADA** | v2.0 | SBUP | Refinement-loop framework; SBUP uses it for change management across rounds. |
| **STP**, **FCL registry**, **SAR audit** | ? | SBUP | "STP seal" (T4 artifacts), calibration log, audit type. May be sections of other frameworks — owner to say. |
| **PUF**, **SS** | v1.5, v1.0 | PRAXIS | The stack PRAXIS says it belongs to. |
| **VELA**, **VELA-C**, **TOPOS** | ? | DUAL-HELIX | Strands/base-pair layer the prompt depends on. |
| **ALBEDO-CORE**, **FÓRMIO** | v4.4, v2.0 | POLY | Dependencies of POLY-ENGINEER. |
| **ANCHOR / GRAFT**, **VERITAS**, **PHYSICS-AS-UI** | ? | FA §12 | Consumers of FQI. |
| **The owner's other ~25+ frameworks** | ? | — | Later batches; each gets an audit entry and a domain folder. |

### 3.4 Cross-cutting work
- [ ] **Risk & failure-code catalogue** (north star): a standalone spec defining risk/failure codes, severities and how findings reference them — likely built on SECH + the check ids. *Owner to confirm scope.*
- [ ] **Canonical check catalogue** (`frameworks/catalog/`): one machine-readable source of all check ids used across standalone specs; tests assert each spec's appendix matches it (guards against duplication drift).
- [ ] **Standalone linter test** (`tests/frameworks/`): automate S1–S3, S8 where possible (header says `Required dependencies: none`; no `by reference` / `see v0.` phrases; ids used ⊆ ids defined).
- [ ] **Spec → code traceability table**: after each spec is finalised, record which `src/` module implements which check id and fidelity (extend `coding/README.md` §6). Code changes (e.g. D6 id re-mapping, FQI, tier actions) follow **after** sign-off, not before.

---

## 4. Workflow for each framework

1. Owner supplies the current document (any form). It is stored verbatim in its domain folder.
2. **Audit** against S1–S8 → add/extend an entry in §2 above.
3. List the changes needed in §3 (ids of the decisions required from the owner).
4. Owner rules on the open questions; the new version is drafted as a **new file** (`NAME-vX.Y.md`) — the old one is never overwritten.
5. Tests/guards updated; framework README and the index in `frameworks/README.md` updated.
6. Only after sign-off: add the implementation tasks to the root `TASKS.md` and write code.

## 5. Decisions needed from the owner (collected)

| # | Question | Blocks |
|---|---|---|
| Q1 | Approve the **standalone rule** S1–S8 and the "copy, then guard with a catalogue" approach. | everything |
| Q2 | Priority order for CAL v0.4 vs FSVE rebuild vs the other frameworks. | scheduling |
| Q3 | ~~CAL v0.2 and PRAXIS v0.7 documents~~ **Supplied 2026-12-13 — answered.** Remaining: confirm PRAXIS is the authority for FTT text where CAL v0.2 differs (D11). | CAL v0.4 |
| Q4 | Which tier table is authoritative (D2/D3) — or define a fresh one in v0.4. | CAL v0.4, POLY v2.3 |
| Q5 | FTT-5 at function level: include or exclude (D4). | FA update, CAL v0.4 |
| Q6 | CAL audience statement ("not a public product") vs the universal-package goal. | CAL v0.4 |
| Q7 | ~~What FSVE measures~~ **Deferred by owner** — FSVE is a math framework being rebuilt; the owner will supply it. | FSVE rebuild |
| Q8 | Scope of POLY-ENGINEER roles/personas in this package. | POLY v2.3 |
| Q9 | Confirm the list of other frameworks that need updating (§3.3) and add any I don't know about. | audit queue |
| Q10 | **"Drop the Pioneer framework"** — I find no framework by that name in anything supplied or in the repo, so nothing was removed. Did you mean **POLY-ENGINEER** (the "engineer" framework)? If so, should it be removed from `frameworks/coding/`, or only deprioritised? | POLY-ENGINEER v2.3 |
| Q11 | DUAL-HELIX is a prose/prompt framework: keep it in this repo under `prompts/` as a reference, or treat it as out of scope for the code-checking product? | scope |
| Q12 | SBUP supersedes VUP/SBD: confirm VUP and SBD no longer need their own entries. | audit queue |
| Q13 | Which PRAXIS v0.8 candidates (esp. *domain profiles*, *inverse mode*) should drive the package roadmap? | PRAXIS v0.8 |
