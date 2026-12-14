# FRAMEWORK-TASKS.md — which frameworks need building, updating or straightening

This is the **work list for the specifications themselves** (the `.md` frameworks), separate from `TASKS.md` at the repo root (which tracks the Python package). The two are linked: a framework is turned into code only **after** its spec here is standalone, consistent and signed off by the owner.

> **Scope rule (owner, 2026-12-13):** we are *not* turning frameworks into code yet. First we update and straighten the specs. Many have not been touched for a long time, and all must be **standalone**.

> **Owner rulings recorded (2026-12-13, second batch):** (1) FSVE is a **math framework being rebuilt from scratch** — listed here only as a placeholder, *not reviewed*; (2) "drop the Pioneer framework" — see Q10 (no framework by that name exists in anything supplied; nothing was removed); (3) CAL v0.2, PRAXIS v0.7, SBUP v1.1.0 and DUAL-HELIX v2.0 supplied and filed.

> **Batch 3 (2026-12-13):** supplied from the owner's *math and scoring folder*: FSVE v4.4, FSVE-EXTENSIONS v2.0, RMF v0.6, SCORING BEDROCK v0.6, USR v1.0 → `scoring/` and `math/`. **Scoring Bedrock §0.4 declares FSVE (v1.4–v4.4) shelved and replaced by SB — so the "FSVE rebuild from scratch" is Scoring Bedrock.** FSVE and its extensions are kept as shelved reference.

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

Full discrepancy logs: `coding/README.md` §5 (D1–D13) and `scoring/README.md` §7 (D14–D19).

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


### SCORING BEDROCK v0.6 — `scoring/SCORING-BEDROCK-v0.6.md`
| Rule | Result | Evidence |
|---|---|---|
| S1 | ✗ | Grounded in **STRUCTURAL GRAMMAR** (revised_v2) — a framework not supplied. |
| S2 | ✗ | Uses SG primitives (Substrate, Bound, Container-Categorize, Relation, N-ary-Connect), evidence rungs `[D][R][S][M][?]`, the purpose tuple and purpose metric (CS-88…101), termination modes, Collapse Test — none defined in the file. Cites internal audit ids (SBRT*, IA-*). |
| S3 | ✔ | No integrations in the flow. |
| S4 | ~ | Changelog, fix record and trajectory present; status `DRAFT · UNAUDITED`; no exit gate. |
| S7 | ✔ | §5.1 is already a complete, structured schema; §5.4 states the validator-friendly projection rule. |
| S8 | ✔ | Designed for bidirectional consistency (every requirement has a field, every field a requirement). **Best-structured spec in the library; the natural replacement for FSVE.** |

### USR v1.0 — `scoring/USR-v1.0.md`
S1 ✔ (no required dependency; PSA v3.2 is origin only) · S2 ✔ · S3 ✔ · S4 ✗ (no version header / changelog / exit gate) · S7 ✗ (scoring sheet template only) · S8 ~. **Closest to standalone of all supplied specs.** Domain is human-reasoning assessment, not code.

### FSVE v4.4 and FSVE-EXTENSIONS v2.0 — `scoring/` *(shelved; audit skipped on purpose)*
Fail S1–S3 and S5 (FSVE depends on PDE, ADA, FCL, STP, CAL, RMF patterns, FORGE and a very large internal vocabulary; EXTENSIONS is a companion that *requires* FSVE v4.2). Not worth remediating while Scoring Bedrock replaces them — see **D14–D16** in `scoring/README.md`.

### TEF v0.3 — `review/TEF-v0.3.md`
| Rule | Result | Evidence |
|---|---|---|
| S1 | ✔ | No framework dependency declared or used; it reviews documents, it does not call frameworks. |
| S2 | ~ | Self-contained method, but its grounding is the **TEF Research Ledger CES-01…21**, which is not inside the document (**D23**). |
| S3 | ✔ | Nothing optional is required. |
| S4 | ✔ | Version history, migration table, defect register, expansion register, limitations (15) and open items (16). Status `UNAUDITED`. |
| S7 | ~ | Tag set and fracture types are explicit but there is no machine-readable schema; "output format" is its own open item 12. |
| S8 | ✗ | **D20–D24** (wrong §17 pointer, silently dropped cross-document section, tag count, stray text); **D31** (flat-tag replacement not propagated). |

### PKPF v0.6 — `review/PKPF-v0.6.md`
| Rule | Result | Evidence |
|---|---|---|
| S1 | ✗ | Companion **ASRF v0.5** (§4.10 severity-conditional verifier rule); body also leans on 4LRR, LUDIC, Ember reservoir, PROPORTION, OCTOPUS, AA, PDE, "Do No Harm" (**D29**). No Dependencies line. |
| S2 | ✗ | As above; worked example 3 only makes sense with ASRF v0.4/v0.5 text. |
| S3 | ✗ | The ASRF handoff is wired into the confidence rules, not optional. |
| S4 | ✔ | Migration table, version history, Protocol Integrity Record, disclosed omission of v0.5 §12. |
| S7 | ✔ | Harvest Block is an explicit schema (§7). |
| S8 | ✗ | **D25** (default rule contradicts runs), **D26** (confidence bands vs promotions), **D27**, **D28**, **D30**. |
Also: 203 KB, mostly evidence record. A standalone v0.7 should separate the normative core (§1–§5, §7) from the worked-example record (§6, §10).

### BUILD PROTOCOL v1.0 — `governance/BUILD-PROTOCOL-v1.0.md`
| Rule | Result | Evidence |
|---|---|---|
| S1 | ~ | Claims "Standalone: YES"; SG v0.3.1 and SB v0.6 are "standing frameworks" (optional); supersedes unsupplied PROTOCOL v3.3. |
| S2 | ✗ | READ set and purpose tuple (CS-88…101) live in SG (unsupplied); EVC, EMT, CIG etc. *are* defined inside. |
| S3 | ✔ | SG/SB optional; module sets are task-scoped. |
| S4 | ✔ | Full v3.3 migration table, integrity record, Build State (IN CYCLE, round 1 of 3). |
| S7 | ~ | Build State / handoff / audit blocks are fixed text formats, no schema. |
| S8 | ✗ | D37 (undefined `CTG`, `PEAP`; "40+" vs 39), and D32/D34 against the protocols built under it. |

### BEDROCK PROMPTING PROTOCOL v1.0 — `prompts/BEDROCK-PROMPTING-PROTOCOL-v1.0.md`
S1–S3 ✔ (no dependencies), S4 ✔ (changelog), S7 ✗ (prose), S8 ~ (D39). **Closest to a usable LLM-plugin system prompt in the library.**

### CURRENT RIDER PROTOCOL v3.1 — `prompts/CURRENT-RIDER-PROTOCOL-v3.1.md`
S1/S2 ✗ (BP, SG, SB, RESEARCH v3.1 needed to read §0/§5.4/§P.4), S4 ✔, S7 ~ (EVIDENCE_ROW fields), S8 ✗ (D35, D39). Its own τ requires a test that has **not been run**.

### BEDROCK RED-TEAM PROTOCOL v3.1 — `review/BEDROCK-RED-TEAM-PROTOCOL-v3.1.md`
S1/S2 ✗ (RESEARCH v3.1, SG, SB, BP), S3 ✔, S4 ✔, S7 ~ (Check Disposition + EVIDENCE_ROW), S8 ✗ (D32, D33, D34, D35).

### ADVOCATUS DIABOLI PROTOCOL v0.9 — `review/ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md`
S1 ✔ (strict), S2 ✔ (method fully defined), S4 ✔, S5 ✗ (S1/S2 severities undefined — D40), S7 ✔ (Output format), S8 ~ (D40–D42). **Best standalone of the review frameworks**; its own open findings (no independent reviewer, selective-disclosure gap, unverified 1917 canon) are disclosed.

### RESEARCH v3.1 — `review/RESEARCH-v3.1.md`
| Rule | Result | Evidence |
|---|---|---|
| S1 | ~ | Says SG/SB/BP are "available, not dependencies", but §7 is a "complete projection of SB §5.1". |
| S2 | ✗ | SB §5.1 schema and SG primitives needed to read §2–§7. |
| S3 | ✔ | Companion coupling isolated in Annex A; manual trigger is primary. |
| S4 | ✔ | Migration table, falsifiability declarations, integrity record. |
| S7 | ✔ | Full artifact YAML, BYPASS schema, CES entry, constraint block. **Best schema in the library.** |
| S8 | ✗ | D43 (SB-fixed mislabel), D44 (not a complete SB §5.1 projection), D45 (CIG v2.0), D46 (FSVE). |

### LUDIC v5.1 — `prompts/LUDIC-v5.1.md`
S1 ✔ solo, S2 ~ (RES/REF/floor lean on SG/SB/CRP names), S3 ✔, S4 ✔, S7 ✔ (Harvest Block, evidence row), S8 ✗ (D43, D47, D48, D35).

### WHY PROTOCOL v0.4 — `review/WHY-PROTOCOL-v0.4.md`
S1 ✗ (CORE v3.3; AA, ITF, PDE, EPE, OCTOPUS, PROPORTION), S2 ✔ for the method (floors, Split, records defined inside), S4 ✔, S7 ✔ (Descent Record), S8 ✗ (D49, D50, D51, D45, D52). Self-application is `UNAUDITED` across three same-lineage passes.

### SCORING BEDROCK v0.6 (re-supplied)
Byte-identical to `scoring/SCORING-BEDROCK-v0.6.md` — nothing new filed, audit above stands.

### PDE v0.6 — `diagnostics/PDE-v0.6.md`
S1 ✔ (Dependencies: None; annexes), S2 ~, S3 ✔, S4 ✔, S7 ✔ (best schema set), S8 ~ (D53 vs package, D65 lineage). Self-scan still owed (UNAUDITED). **Highest-priority framework to align the package with (Q31).**

### MPTE v1.2 — `diagnostics/MPTE-v1.2.md`
S1 ✗ (PDE v0.5, Protocol v3.2), S2 ✗, S3 ✗, S4 ✔, S7 ✔, S8 ✗ (D54, D55, D62, D63). Independent validation pending by its own §10.9.

### PCE v0.1 — `diagnostics/PCE-v0.1.md`
S1 ✗ (SAR v0.2, ITF v0.1, PDE v0.6, SBUP), S2 ✗, S3 ✗, S4 ~, S7 ✗, S8 ✗ (D60, D61). First spec, no red team.

### OCTOPUS v1.3 — `diagnostics/OCTOPUS-v1.3.md`
S1 ✔, S2 ✔, S3 ✔, S4 ✔, S7 ~, S8 ~ (D56, D64). Best standalone of the diagnostics set.

### PLIMSOLL v1.1.0 — `diagnostics/PLIMSOLL-v1.1.0.md`
S1–S4 ✔, S7 ✔ (verifier and certification report schemas), S8 ~ (D56–D59, D66). Declares itself OPEN QUESTION rung 1 / S1 — cannot self-certify.

### STRUCTURAL GRAMMAR v1.0 — `foundations/STRUCTURAL-GRAMMAR-v1.0.md`
S1–S3 ✔ (self-contained; ADVERSARIA, its earlier source framework, is unsupplied), S4 ✔ (revision record, honest limits L-1…L-9), S7 ~, S8 ✗ **as a foundation** (D67–D70). Read in full except E6/E8 evidence sections (see its README). Fresh-context audit not yet met by its own definition.

### LEGAL v3.1 — `review/LEGAL-v3.1.md`
S1 ✗ (FSVE principles, PROTOCOL v3.3, pipeline: FORGE/SAR/ANTI-FORGE), S2 ~, S3 ✗, S4 ✔, S7 ✔ (LVF), S8 ✗ (D74–D77).

### UAIRF v1.1 — `review/UAIRF-v1.1.md`
S1–S4 ✔ (SG optional; revision log arithmetic reconciles), S7 ✔ (§7, §22 templates), S8 ~ (D72, D73). **Read only in part** (§0, §24–§26, activation prompt); §1–§23 by heading.

### KEYSTONE DESCENT v1.6 — `review/KEYSTONE-DESCENT-v1.6.pdf`
S1–S3 ✔, S4 ~ (no changelog in the public edition), S7 ✔ (record template), S8 ✔. Declares its own failure modes; CC BY 4.0 (only licensed spec in the library).

### TESTING FRAMEWORK v0.5 — `testing/TESTING-FRAMEWORK-v0.5.md`
S1 ✔ (stands alone; references ISTQB, ISO/IEC 25010, SWEBOK, ROoST as sources, not as dependencies), S2 ✔, S3 ✔, S4 ~ (owner-edited in place instead of cutting v0.6; v0.4 is frozen but was not supplied), S7 ✔ (the Python skeleton is machine-readable; run by `tests/frameworks/test_testing_framework.py`), S8 ~ (**D109–D115**: tag collision with the library's `[S]`, duplicate numbering in §8, `doc_type` guess, two README items confirmed and fixed, S2 confirmed in `stages.py`). Evidence is graded A/B/C inside the spec; several `[K]` dates and the ISTQB v4 type list are still unchecked against primary sources (spec §8 items 2-6).

### AION_SANDBOX Parts 1-7 and tree — `sandbox/`
S1 ✔, S2 ~ (cites SG, Protocol v3.3 and the Reader Pipeline spec; the last two **not supplied**), S3 ✔, S4 ✔ (§7.8 integrity record), S7 ✔ (profile/event/seal as text), S8 ✗ (**D79–D92**). Status UNAUDITED, design only. **Ported** into `src/abzu_evidence/sandbox/` (profiles, audit chain, lifecycle, concurrency, handshake; container and process backends). Open: Q41–Q43.

### THE CONSTITUTION v3.0 (three volumes) and Constitutional Engine v2.2 — `constitution/`
S1 ~ (cites instruments not supplied), S2 ✔, S3 ~ (Laws 7/8 reserved; ecosystem parts unexercisable), S4 ~ (hash chain has six placeholder links, **D99**; canonical hash unverifiable from a PDF), S7 ✗ (PDF; the engine encodes v2.2 only), S8 ~ (**D98-D106**). Prepared from text extraction and targeted checks, **not read in full**. The engine was run in a scrubbed environment: 4 PASS / 4 FAIL printed, exit 0. Open: Q45, Q46.

### UNIVERSAL BYTECODE VM spec v0.6, code v0.4, mutation check — `verification/`
S1 ✔, S2 ✔, S3 ✔, S4 ✔ (v0.6 is a design spec; code is v0.4), S7 ✔, S8 ~ (**D93–D95**). `UVM-v0.4.py selftest --no-c` printed ALL PASSED and `spec-sync --check` reported in sync when run here; the mutation check was not run. Its **method** is used by this repo (invariants, mutation check, tool totality, oracle). Open: Q44.

### RMF v0.6 — `math/RMF-v0.6.md`
| Rule | Result | Evidence |
|---|---|---|
| S1 | ✗ | *Dependencies: PDE v0.5, EAE v0.3, FSVE v4.0, STP v2.0 (FROZEN-2.0), CAL v0.3, SymPy; governed by SBUP v1.1.0* — despite the "STANDALONE" filename. |
| S2 | ✔ for own history | Explicit: "No references to 'see v0.5' or 'transfer intact'"; every section physically present. ✗ for STP/FSVE/PDE/EAE concepts it uses. |
| S3 | ✗ | STP sealing (§8.4) and FSVE scoring (§8.5) are inside the constitutional layer, not optional. |
| S4 | ✔ | Version history, FORGE record (pending), integrity-seal procedure (seal still `PROVISIONAL`). |
| S7 | ~ | Registry/map/KIC schemas explicit; no id catalogue. |
| S8 | ✔ | Self-consistent. Note: RMF depends on FSVE v4.0 while FSVE ≥ 4.1 imports patterns from RMF (**D16**). |
Implementation status per its own §10.1/§14: several features specified-only; no real enumeration run yet.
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

#### [~] TESTING FRAMEWORK → **v0.6** — `testing/TESTING-FRAMEWORK-v0.6.md` *(owner is writing; v0.5 filed as draft 2026-12-14)*
Goal: the framework that says what a test is, so no kind or style of test is left out by accident. Work list (the owner leads; items come from the spec's own §8 and §10):
- [ ] **Cut v0.6 as a new file** at the next restructure (the library rule: never edit a spec, add a new file and log the discrepancy). v0.5 stays verbatim here.
- [ ] **One data file** (JSON, standard library only) as the single source of truth for axes, values, definitions and decision rules; the Markdown tables and the Python enums are generated from it, so they cannot drift (spec §8 items 2 and 9, I5). Renumber all axes under one scheme.
- [ ] **Stages as named profiles** in that data file (Q47) and the instrument-vs-subject role (mutation testing tests the tests; S3).
- [ ] **Fill the gaps found by the stage mapping:** Cleanliness has no home (reproducibility and supply-chain exposure; S4); DOCUMENT quality list needs a source (ISO/IEC/IEEE 29148 unverified).
- [ ] **Resolve the tag collision** (D109, Q48) and the `doc_type` guess (D111); fix the §8 numbering (D110).
- [ ] **Source-check** every `[K]` date (§2), the ISTQB v4 test types, SWEBOK V4 objectives, the ISO/IEC 25010:2023 list, and replace the grade-C psychometric sources (axes 19-22).
- [ ] **Tests for the validation rules:** at least one red-team and one invariant test per rule, each added to the mutation check (spec I6).
- [ ] **Map to Evidence-Centered Design** or state how the spec differs (R39); keep the novelty claim limited to "not found in my searches" (R40).

#### [~] FSVE → **replaced by SCORING BEDROCK** *(owner ruling + SB §0.4)*
FSVE v4.4 and FSVE-EXTENSIONS v2.0 are **shelved**; they stay in `scoring/` as reference only. The scoring framework going forward is Scoring Bedrock. Work list:
- [ ] **SCORING BEDROCK → v0.7:** resolve its 10 open items (O-1…O-10: class extension rules, tolerance verification, minimum report format, default contest resolution, qualified-person definition, regressive-mode measurement, earliest-expiry rule, cross-language scoring, versioning whitelist); make it **standalone** by defining the Structural Grammar primitives it uses inline (S1/S2) — or supply SG and treat it as an explicit dependency (`?`); add an exit gate (S4); run the independent audit its status says is missing.
- [ ] **Re-point every framework that cites FSVE (D15):** SBUP (T4 "FSVE ScoreTensor"), CAL v0.3, POLY-ENGINEER v2.2, RMF v0.6 §8.5/§9.3 → Scoring Bedrock's `Score` object or nothing.
- [ ] **Decide the fate of `src/abzu_evidence/fsve_score.py`** (a placeholder that is *not* an FSVE v4.4 implementation — D14), the manifest `fsve_score` block, and the 15 test files that use it: replace with an SB `Score` projection (design first, **no code until SB is signed off**).
- [ ] Map the package's outputs onto SB §5.1 fields (Applicable-classes, Valid-until, Verified-by/level, Contest-status, Threshold-sources, Supersedes) — see `scoring/README.md` §6.
- [ ] Owner to confirm FSVE v4.4 / EXTENSIONS are archive-only (Q14).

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
| **ASRF** — Anomaly Stratification & Response Framework | v0.5 (reviewed as v0.4 in PKPF §6.5) | PKPF | Companion of PKPF; supplies 8 domains D1–D8, strain types, severity S1–S4. **Needed to make PKPF standalone or to audit §4.10.** |
| **TEF Research Ledger** | CES-01…21, 2026-09-18 | TEF | Grounding source list for TEF v0.3 (**D23**). |
| **4LRR (Risk in the Risk in the Risk)**, **LUDIC**, **Ember reservoir**, **PROPORTION**, **OCTOPUS**, **AA** | ?, ?, ?, v1.2.2, v1.3, v0.1 | PKPF, ASRF | Named by PKPF (**D29**); owner to say which are separate frameworks and which are sections of others. |
| **STRUCTURAL GRAMMAR (SG)** | v1.0 | BP, RT, CRP, SB, RESEARCH, LUDIC, UAIRF | **Supplied (batch 8)** — `foundations/STRUCTURAL-GRAMMAR-v1.0.md`. Others cite v0.3.1 / revised_v2 (**D36, D68**); purpose metric is staged (**D67**). |
| **ADVERSARIA** | ? | SG (epistemic mechanisms) | The author's earlier adversarial role framework (50 role cards); source of Gap Map, Evidence Rungs, SDR, Retraction, Density Standard. Not supplied. |
| **RESEARCH** | v3.1 | RT §0/§P.4, CRP §P.4, LUDIC | **Supplied (batch 6)** — `review/RESEARCH-v3.1.md`. |
| **AA, ITF, EPE, ITS, EAE, SAR, ANTI-FORGE, PROPORTION, LEGAL, MCP/CCF modules** | v0.1, v0.1, v0.4, v0.2, v0.5, v0.2, v1.3, v1.2.2, v3.1, — | WHY, ASRF, PCE, MPTE, OCTOPUS | Instruments named by the diagnostics set (**D49, D54, D57, D60, D64**); **OCTOPUS** is now supplied (`diagnostics/`). Owner to say which exist as separate frameworks and which are sections of others. |
| **CORE v3.3** | v3.3 | WHY PROTOCOL | Same framework as **PROTOCOL v3.3** (retired by BP v1.0)? Dates conflict (**D49**). |
| **PROTOCOL v3.3** | v3.3 (Oct 2026) | BUILD PROTOCOL | Retired by BP v1.0; owner to say archive-only. |
| **FSVE** | v4.4 (now supplied) | POLY, SBUP, RMF, `src/` | **Supplied and shelved** — replaced by Scoring Bedrock (see 3.1). |
| **FORGE** | v2.1 | POLY, SBUP, `src/` (`forge_audit.py`) | Implemented from changelog descriptions (DCG, CGP, Cq). Needs its real spec and a standalone pass. |
| **STRUCTURAL GRAMMAR (SG)** | revised_v2 | SCORING BEDROCK | Grounding of SB (primitives, rungs, purpose metric, Collapse Test). **Needed to make SB standalone or to audit it.** |
| **EAE**, **STP / sovereign-trace**, **SAR**, **House Constitution**, **PSA v3.2**, **TRIAGE**, **Fusion Workshop** | v0.3, v2.0, v0.2, v1.3, v3.2, v0.9, — | RMF, FSVE, USR | Engines/instruments/sources named by the math and scoring specs. |
| **PDE** | v0.6 | `src/` (`pde_types.py`) | **Supplied (batch 7)** — `diagnostics/PDE-v0.6.md`. Package implements v0.5 from descriptions and diverges (D53). |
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
| Q2 | Priority order: CAL v0.4 vs Scoring Bedrock v0.7 vs PRAXIS standalone pass vs the rest. | scheduling |
| Q3 | ~~CAL v0.2 and PRAXIS v0.7 documents~~ **Supplied 2026-12-13 — answered.** Remaining: confirm PRAXIS is the authority for FTT text where CAL v0.2 differs (D11). | CAL v0.4 |
| Q4 | Which tier table is authoritative (D2/D3) — or define a fresh one in v0.4. | CAL v0.4, POLY v2.3 |
| Q5 | FTT-5 at function level: include or exclude (D4). | FA update, CAL v0.4 |
| Q6 | CAL audience statement ("not a public product") vs the universal-package goal. | CAL v0.4 |
| Q7 | ~~What FSVE measures~~ **Answered by batch 3:** FSVE is shelved; Scoring Bedrock replaces it. | — |
| Q8 | Scope of POLY-ENGINEER roles/personas in this package. | POLY v2.3 |
| Q9 | Confirm the list of other frameworks that need updating (§3.3) and add any I don't know about. | audit queue |
| Q10 | **"Drop the Pioneer framework"** — I find no framework by that name in anything supplied or in the repo, so nothing was removed. Did you mean **POLY-ENGINEER** (the "engineer" framework)? If so, should it be removed from `frameworks/coding/`, or only deprioritised? | POLY-ENGINEER v2.3 |
| Q11 | DUAL-HELIX is a prose/prompt framework: keep it in this repo under `prompts/` as a reference, or treat it as out of scope for the code-checking product? | scope |
| Q12 | SBUP supersedes VUP/SBD: confirm VUP and SBD no longer need their own entries. | audit queue |
| Q13 | Which PRAXIS v0.8 candidates (esp. *domain profiles*, *inverse mode*) should drive the package roadmap? | PRAXIS v0.8 |
| Q14 | Confirm **FSVE v4.4 and FSVE-EXTENSIONS v2.0 are archive/reference only** and that Scoring Bedrock is the single scoring framework going forward. | scoring plan |
| Q15 | Supply **Structural Grammar (SG)** — or decide whether SB should inline the SG primitives it needs. | SB standalone |
| Q16 | After SB replaces FSVE: should SBUP's depth tier T4 ("FSVE ScoreTensor"), CAL, POLY and RMF be re-pointed at SB? | D15 |
| Q17 | **USR** grades human/LLM reasoning, **RMF** is continued-fraction math discovery: keep both as library reference only, or are they meant to feed the package (e.g. USR as an LLM-explanation grader; RMF's ledger/expiry/ERQS ideas)? | scope |
| Q18 | SB's pass/fail-only rule ("no middle category") vs the package's ALLOW/WARN/BLOCK/HUMAN_REVIEW: which governs the LLM-plugin output? | D15 |
| Q19 | **TEF v0.3** retires the flat `[D][R][S][?][M]` tags that CAL, PRAXIS and others still use (D31). Should the library move to TEF's tag set, keep both, or leave TEF as a review-only vocabulary? | CAL v0.4, PRAXIS v0.8 |
| Q20 | **PKPF/TEF are document-review frameworks.** Confirm they belong in the package roadmap as the "documents and frameworks" review path (north star), and whether PKPF should be split into a normative core + evidence record for v0.7. | review path scope |
| Q21 | Supply **ASRF v0.5** (and the TEF Research Ledger), or say they are archive-only. PKPF §4.10 and TEF's grounding cannot be audited without them. | D23, D29 |
| Q22 | **Reconcile the review frameworks.** TEF, PKPF, Bedrock Red-Team, ADP overlap and define four different result shapes (D42). Pick one as the primary document-review spec for the package, or merge into one standalone spec with a single finding schema? | review path |
| Q23 | **Use the Bedrock directives as the LLM plugin's system prompt?** Bedrock Prompting's 7-line block (and CRP's wrapped version, only after its §8 A/B test is run) are ready candidates. Should the package ship them, and should the A/B test become a package benchmark? | LLM plugin |
| Q24 | **τ doctrine (D32):** must a τ be runnable by someone other than the author (BP) or only reachable by the author (Red-Team/CRP fix)? | BP, RT, CRP |
| Q25 | **One severity scale?** ADP's S3/S4 (S4 highest), ASRF's S1–S4 (S1/S2 severe) and HIGH/MEDIUM/LOW disagree (D40). Which is canonical for risk/failure codes? | risk catalogue |
| Q26 | Adopt **BP's purpose + τ + 3-round cap + Build State** as the lifecycle rule for this repository's own framework work? Supply SG, RESEARCH v3.1 (or mark archive-only)? | process, audits |
| Q27 | **SCORING_BEDROCK_v0.6.md was re-supplied and is byte-identical** to the copy already filed. Confirm nothing changed and no newer SB exists (SB v0.7 is still the open task). | SB v0.7 |
| Q28 | **Replace `fsve_score.py` with RESEARCH's countable confidence formula?** RESEARCH v3.1 is the only supplied score that is fully computable from counts with its arithmetic displayed (and it is SB-shaped). Adopt it (adapted to test evidence) as the basis for the package score, or keep the placeholder until SB v0.7? | D14, scoring plan |
| Q29 | **Use WHY PROTOCOL's five floors + NO_FLOOR as the root-cause part of failure codes?** (Axiomatic / Historical / Mandate / Cognitive / Incentive / NO_FLOOR.) | risk catalogue |
| Q30 | **CORE v3.3 vs PROTOCOL v3.3**: same framework under two names? And which is canonical for the `EMT`, `CIG`, `EVC` module versions (D45)? | audits |
| Q31 | **PDE v0.6 vs `pde_types.py`.** The package implements PDE "v0.5" and diverges from v0.6 (D53: score formula, certification path, missing substrate/GAUNTLET/MIGRATION_OMISSION). Bring the package to v0.6 (declare `substrate`, adopt the compounding formula and Phase-2 certification) or keep the package's own simplified model and document it as a deliberate deviation? | `pde_types.py`, `fsve_score.py` |
| Q32 | **Canonical severity for risk codes.** PLIMSOLL's bright-line S1–S4 (S1 worst) vs OCTOPUS/ADP's S4-worst vs PDE's CRITICAL…LOW (D56, extends Q25). Recommendation: PDE words for findings, PLIMSOLL S1–S4 for *consequence* class. Confirm or choose. | risk catalogue |
| Q33 | **Independence standard for the plugin's verifier/council** (D58): fresh context (BP), new session/operator (PDE), or PLIMSOLL's three-axis (different model family *and* organization, builder-independent selection, frame probe)? | plugin design, D2 |
| Q34 | **Supply or retire:** SAR, ITF, AA, EAE, EPE, ITS, ANTI-FORGE, LEGAL v3.1, PROPORTION v1.2.2 (D57), MCP/CCF. Also: is PCE v0.1 to get its red team (v0.2) before use? | audit queue |
| Q35 | **Use MPTE/PCE ideas in the package?** (a) MPTE-style collision/fracture detection over the package's own check-id tables (cures D6-type faults); (b) PCE's fight-or-flight node taxonomy (hallucinate / collapse / default / refuse) as LLM failure codes. | roadmap |
| Q36 | **Purpose metric (D67).** SG v1.0 declares CS-86…110 staged and "not part of the grammar", while SB v0.6 (and BP, RESEARCH, LUDIC through it) builds on CS-88…101. Promote those findings into an SG v1.1 (needs a decision per item, and the density minimum), or inline the purpose tuple inside SB v0.7 and drop the "no new grammar" claim? | SB v0.7, SG v1.1 |
| Q37 | **Which SG is current?** Confirm v1.0 (2026-10-10) supersedes the "v0.3.1 / revised_v2" the other specs cite, and that BP, RT, CRP, LUDIC, RESEARCH, SB should be re-pointed (D36, D68, D69). | re-pointing pass |
| Q38 | **Keystone Descent vs WHY PROTOCOL (D71):** keep both, merge into one descent method, or retire one? And **licence:** Keystone is CC BY 4.0 — is the library to carry a licence (per spec or repo-wide)? | review path, repo licence |
| Q39 | **Nine review frameworks (D78, extends Q22).** Suggested core: **UAIRF** (what must hold + property records) for specs, **LEGAL's Claim-ID consolidation** for findings, **PLIMSOLL** as the gate, **Keystone/WHY** for root cause — the rest become lenses/archive. Confirm or choose. | review path |
| Q40 | **Supply or retire:** ADVERSARIA (SG source), ANTI-FORGE, SAR, FORGE, and the "separate master file" behind Keystone Descent. | audit queue |
| Q41 | **Parent-path deny (D82).** Is a deny on `.` legal alongside grants beneath it, and which wins? | sandbox profiles |
| Q42 | **The design's seven Reader/training/AI profiles.** File them as data in this repo once the Reader exists, or keep them out? | sandbox |
| Q43 | **Network exception (Part 5 E-4).** Is `network.mode: full` plus a recorded `policy.violation` the intended way to declare a network exception? The port assumes yes. | sandbox |
| Q45 | **Canonical text for the Constitution.** Supply the canonical UTF-8 source (or build artifact) so the v3.0 hash `4eecf264…` can be verified; until then the PDFs are renderings. | constitution |
| Q46 | **Engine behaviour (D103-D105).** Is stateful screening across inputs intended, and should the self-test fail on any FAIL? | constitution |
| Q44 | **Oracle independence (UVM O2).** Should the repo's oracle be rewritten by a different author or a fresh session that has not seen the package? | verification |
| Q47 | **Stages as profiles (testing §10.4, S1).** Recommendation: make the five stages named *profiles* (presets of axis values) in the taxonomy data file, and have `stages.py` reference the profile ids, so the taxonomy and the package cannot drift apart. Confirm, or keep the stages package-only. | testing, `src/abzu_evidence/stages.py` |
| Q48 | **Tag vocabulary (D109).** The testing spec's `[S]` (sourced) collides with the library's `[S]` (judgment). Rename the spec's tags (for example `[SRC] [GEN] [PRO]`) or map them? | testing |
| Q49 | **Taxonomy licensing and versioning (spec §8 items 3 and 7).** Licence for the taxonomy data file (code Apache-2.0, specs and docs CC BY 4.0) and how the taxonomy version relates to the package version. | testing |
