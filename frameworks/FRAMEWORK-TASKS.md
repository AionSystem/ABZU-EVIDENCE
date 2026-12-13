# FRAMEWORK-TASKS.md — which frameworks need building, updating or straightening

This is the **work list for the specifications themselves** (the `.md` frameworks), separate from `TASKS.md` at the repo root (which tracks the Python package). The two are linked: a framework is turned into code only **after** its spec here is standalone, consistent and signed off by the owner.

> **Scope rule (owner, 2026-12-13):** we are *not* turning frameworks into code yet. First we update and straighten the specs. Many have not been touched for a long time, and all must be **standalone**.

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

Findings from reading the three specs against S1–S8. ✗ = violates the rule today.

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

Full discrepancy log: `coding/README.md` §5 (D1–D9).

---

## 3. Build / update list

Order is a recommendation (foundations first, because later specs embed them). **The owner decides priority.**

### 3.1 Framework builds requested

#### [ ] CAL v0.4 — `coding/CAL-v0.4.md` *(new version, supersedes v0.3)*
Goal: a **standalone, internally consistent** Code-As-Language specification. Do not turn into code yet.
Requirements:
- [ ] **Self-contained (S1–S6):** write out in full every definition currently "by reference": FTT-1..14 (each with trigger, requirement, output format), FTT-CAL-01..10, FTT-ECI-01..10, the §4–§8 stage architecture and the 20-dimension Lens map. Needs CAL v0.2 and/or PRAXIS v0.7 from the owner (D1), or the owner re-states them.
- [ ] **One authoritative tier table** replacing the conflicting CAL §10 / POLY §3.2 tables (D2); fix the "all 20 CAL checks" contradiction (D3). Each tier → exact set of checks and the action on violation (BLOCK / WARN / LOG_ONLY).
- [ ] **Decide FTT-5 (Turing Check)**: kept as a design-level check; state explicitly whether it applies at function level (D4).
- [ ] **Remove required dependence on FA / SECH / SBUP / EVC.** Anything CAL needs from them (error-code/syndrome-completeness rules from SECH; exit-gate and preservation rules from SBUP/VUP; claim-verification tags from EVC) is written into CAL itself, or demoted to an *Optional integrations* section.
- [ ] **Stable ids:** keep existing check ids so older reports stay interpretable; add a compatibility table v0.3 → v0.4.
- [ ] **Machine-readable appendix (S7):** every check id, name, layer, trigger, tier membership, severity, output fields; consistent with the prose.
- [ ] **Resolve the audience statement:** CAL §13 says it is "not a public product … not for teams", but the package is meant to be universal. Owner to decide the wording for v0.4 (`?`).
- [ ] **Add what the code actually needs** that v0.3 lacks: static-detectability class for each check (AST-checkable / needs-runtime / needs-human), so tooling knows what can be automated.
- [ ] Add the owner's v0.4 additions (new sources / checks) — *owner to specify* (`?`).
- [ ] Preservation + changelog v0.3 → v0.4; exit gate written inline.
Open questions for the owner: new checks or sources to add in v0.4? Keep "59" as the headline number or renumber?

#### [ ] FSVE — **rebuild from scratch** — `…/FSVE-v5.0.md` *(domain folder TBD; name/version `?`)*
Status: the real FSVE spec is **NS**. The repo's `fsve_score.py` was built only from changelog descriptions of "FSVE v4.3", so it is a **placeholder implementation, not a faithful one**. The owner is rebuilding the framework from scratch.
What the current code assumes (to be confirmed, replaced or discarded — *not authoritative*):
- A "Basic" ScoreTensor of **4 of 13 axes**: EV (equal-weight mean of test coverage and pass rate), T_m (temporal momentum vs previous run), F_x (fragility = fragile packages / total), R_s (= 1 − F_x).
- FMIA-G17 *volatility inhibition* caps EV movement per run (default ±0.20); validity bands VALID ≥ 0.70, DEGRADED ≥ 0.40, SUSPENDED below; SHA-256 seal; "Scores Are Claims" (declare weighting assumptions); CCP §32 coverage-cartography input.
Tasks:
- [ ] Owner supplies the intended axes, formulas and purpose (what is being scored, for whom, and why 13 axes).
- [ ] Write the standalone spec (S1–S8), including a machine-readable axis catalogue.
- [ ] Decide what stays of v4.3 (if anything) and provide a v4.3 → new mapping so existing manifests remain interpretable.
- [ ] Only then: replace `src/aionsystem_test/fsve_score.py`, the manifest `fsve_score` block and its tests (15 test files use it — unit, property, contract, regression, mutation, integration, survivability — so expect a wide test rewrite).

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

### 3.3 Frameworks referenced by the supplied specs — **not yet supplied (NS)**
Each needs: owner supplies the current document → audit against S1–S8 → update to standalone. "Long time since updated" per owner; the last-known versions below come from the supplied specs.

| Framework | Last known version | Referenced by | Why we need it / notes |
|---|---|---|---|
| **PRAXIS** | v0.7 (v0.5, v0.6 earlier) | CAL, FA | Source of FTT-1..14 and the stage architecture. Under the standalone rule CAL and FA each embed what they use; PRAXIS itself may stay as its own standalone spec. |
| **CAL v0.2** | v0.2 | CAL v0.3 | Only needed as source text for CAL v0.4 (D1). |
| **FSVE** | "v4.3" | POLY, `src/` | Rebuild (see 3.1). |
| **FORGE** | v2.1 | POLY, `src/` (`forge_audit.py`) | Implemented from changelog descriptions (DCG, CGP, Cq). Needs its real spec; likely also needs a standalone pass. |
| **PDE** | v0.5 | `src/` (`pde_types.py`) | Finding/register schema, PDES score, 12 domains — implemented from descriptions. Needs its real spec. |
| **SECH** | v0.1 | CAL, FA | Structured error codes, syndrome completeness. Directly relevant to the planned **risk and failure-code catalogue**. |
| **SBUP** | v1.1.0 | CAL, FA, POLY | Build/update governance. Under S4 each spec writes its own gate; SBUP can stay a standalone process spec. |
| **VUP** | v1.0 | FA | Version-update protocol (header, preservation, exit gate). |
| **EVC** | v1.0 | CAL | Epistemic verification of claims (the `[D][R][S][?]` tags). |
| **ALBEDO-CORE** | v4.4 | POLY | Dependency of POLY-ENGINEER. |
| **FÓRMIO** | v2.0 | POLY | Dependency of POLY-ENGINEER. |
| **ANCHOR / GRAFT** | ? | FA §12 | Reliability-certification consumers of FQI. |
| **VERITAS** | ? | FA §12 | Damage-assessment consumer of FQI (judgment-adjacent oversight rules). |
| **PHYSICS-AS-UI** | ? | FA §12 | Consumer of pure-function rules. |
| **The owner's other ~25+ frameworks** | ? | — | To be supplied in later batches; each gets an audit entry here and a domain folder. |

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
| Q3 | CAL v0.2 and PRAXIS v0.7 documents (for D1) — or restate FTT-1..14, CAL-01..10, ECI-01..10 yourself. | CAL v0.4 |
| Q4 | Which tier table is authoritative (D2/D3) — or define a fresh one in v0.4. | CAL v0.4, POLY v2.3 |
| Q5 | FTT-5 at function level: include or exclude (D4). | FA update, CAL v0.4 |
| Q6 | CAL audience statement ("not a public product") vs the universal-package goal. | CAL v0.4 |
| Q7 | What FSVE is meant to measure and its axes (13?). | FSVE rebuild |
| Q8 | Scope of POLY-ENGINEER roles/personas in this package. | POLY v2.3 |
| Q9 | Confirm the list of other frameworks that need updating (§3.3) and add any I don't know about. | audit queue |
