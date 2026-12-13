# frameworks/review — document-review frameworks

Frameworks for reviewing **documents** (specifications, regulations, contracts, policy papers, other frameworks) rather than code. They matter to this package because the north star includes running *documents and frameworks* — not only source code — through the same risk/failure-code pipeline.

| File | Framework | Version | Date | Status (own header) | Lines |
|---|---|---|---|---|---|
| [`TEF-v0.3.md`](TEF-v0.3.md) | THE EVIDENTIAL FRAMEWORK ("TEF") | v0.3 (supersedes v0.2) | 2026-09 (ledger dated 2026-09-18) | DRAFT — v0.3 standalone build, single-lineage, UNAUDITED | 748 |
| [`PKPF-v0.6.md`](PKPF-v0.6.md) | PLANKTON'S KRABBY PATTY FORMULA ("PKPF") | v0.6 (supersedes v0.5) | — (undated) | DRAFT — v0.6 fused build, single-lineage, UNAUDITED | 1,709 |

> **Reading depth.** Both files were read **in full**, line by line, before this README was written. Line numbers below are for the stored (verbatim, never edited) copies.

**How the two fit together.** TEF answers *"where does each claim in this document come from?"* (source-tagging, per claim). PKPF answers *"which review lenses have we run, which haven't we, and what did they find?"* (coverage tracking, per document class). TEF is a lens; PKPF is the bookkeeping that decides which lenses to run next. They do not reference each other.

---

## 1. TEF v0.3 — `TEF-v0.3.md`

**Identity.** Author Sheldon K. Salmon, built with Claude. *Grounding document:* the **TEF Research Ledger (CES-01…CES-21, 2026-09-18)** — not supplied. v0.3 fixes defects in v0.2 that the ledger found (Appendix A, D1–D7).

**What it is.** A source-classification method for document review. Every claim gets an **apparent tag** (how it reads) and an **actual tag** (what it structurally is). A mismatch is a **fracture**. It deliberately does **not** judge truth, rank tags by strength, or recommend edits (Purpose & Claims, lines 27–54).

| Part | Content | Line |
|---|---|---|
| Prologue — what changed | Quechua evidentials are *not* obligatory (absence implies direct); `-mi` = "best possible grounds"; three secondary markers were misglossed | 10 |
| §1 Components (5) | Tag Set · Provenance Requirement · Fracture Detector · [K] Sub-Taxonomy · Cross-Tradition Precedent | 56 |
| §2 Tag set | `[D]` direct · `[R-doc]` / `[R-ext]` inference · `[Q-2nd]` / `[Q-3rd]` / `[Q-folk]` reportative · `[S]` strategic assertion · `[K]` common knowledge · `[?]` unknown · `[M]` meta; apparent-vs-actual tagging convention | 65 |
| §3 Provenance requirement | what each tag must carry to be valid (named source, locator, assumption declaration, external anchor, …); substates `[Q-unbacked]`, `[Q-orphan]`, `[Q-ambig]`; the hadith "reception-verb" idea | 121 |
| §4 Fracture detector | four fractures: reportative-as-`[D]`, strategic-as-`[D]`, external-inference-as-internal, `[K]`-as-`[D]`; **no ranking** rule | 160 |
| §5 `[K]` sub-taxonomy | six sub-types (`rhet, inst, trad, jur, tech, def`) with a Vincent-of-Lérins three-axis test | 203 |
| §6 Quechua mapping (corrected) · §7 Cross-tradition precedent (7 traditions) | mnemonic and grounding | 280 · 326 |
| §8 How to run | one document in; evidential map (5 parts) out; 5-step sequence | 385 |
| §9–§11 Worked examples | EU AI Act paper · ISA guidance · hadith method applied to the Research Ledger | 416 · 463 · 512 |
| §12 Does / doesn't · §13 Limitations (15) and open items (16) · §14 Version history · §15 Migration table · §16 Naming | | 550 · 585 · 650 · 655 · 681 |
| Appendices A–D | Defect register · Expansion register · Open precedent axes · CES cross-reference | 686 · 697 · 713 · 724 |

**Why it matters for the package.** It is a ready-made **machine-friendly classification of claim provenance**. Concrete uses: tag the claims in a docstring/README/spec an LLM is asked to implement; flag `[Q-3rd]` ("studies show"), `[S]`-as-`[D]` and `[K]`-as-`[D]` in documents run through the future document-review path; reuse "fracture = apparent ≠ actual" as a finding shape in the risk/failure-code catalogue. **Note** TEF is explicitly judgment-based (Limitation 1) — it gives no algorithm — so any automation would be heuristic and must say so.

**Standalone status** (see `../FRAMEWORK-TASKS.md`): ✔ S1 (declares no framework dependency), ~ S2 (every claim about its own grounding cites **CES-01…21 from the unsupplied Research Ledger** — Appendix D maps them but the ledger text is not inside TEF), ✔ S4 (version history, migration table, defect register), ✔ S3 (no optional integrations required), ~ S7 (no machine-readable tag/fracture schema; "output format" is open item 12), ✗ S8 (internal inconsistencies D20–D24 below).

---

## 2. PKPF v0.6 — `PKPF-v0.6.md`

**Identity.** Author Sheldon K. Salmon, built with Claude over multiple conversations. *Method applied:* "Risk in the Risk in the Risk". *Companion document:* **ANOMALY STRATIFICATION & RESPONSE FRAMEWORK (ASRF) v0.5** — not supplied; coupled at §4.10 and reviewed live as Worked Example 3. Its header declares **no Dependencies line**.

**What it is.** A "dual-mode review-coverage framework for recursive risk decomposition in document analysis". Instead of re-running every lens from scratch on each document ("Plankton never accumulates"), it *records* which review modalities were tried on which document class, *computes* the complement (what hasn't been tried), and *detects anomalies* (documents no known modality fits). Nothing it produces is verification — "findings still require the Bite" (a human read-through).

| Part | Content | Line |
|---|---|---|
| Prologue (what changed v0.3 → v0.6) | v0.6 = third live run: PKPF applied to its own companion ASRF | 1 |
| §1 Components (7) | Patty (the document) · Grill (available lenses) · Bite · Formula · Complement · Dead Batch · Live Grill | 54 |
| §2 Mode selection | four YES/NO criteria S1–S4 → first-match-wins → COMPLEMENT / REPERTOIRE / BOTH (default BOTH when ambiguous); `MODE:` declaration line | 73 |
| §3 Trajectory **COMPLEMENT** | coverage table; rank = coverage × fusion potential ÷ cost; **Dead Batch log**; Live Grill queue | 124 |
| §4 Trajectory **REPERTOIRE** | receptor table with confidence bands LOW/MEDIUM/HIGH; **anomaly test** MATCH / WEAK MATCH / ANOMALY; repertoire expansion; binding log; **§4.8 signal-caveat detection (two-pass)**; **§4.9 genre-scope test** (ordered four checks after Swales 1990, dual-response when genre is mixed); **§4.10 ASRF coupling**; **§4.11 five candidate modalities** (boundary-definition, undefined-judgment-term, data-provenance, enforcement-mechanism, adversarial-craft) | 222 |
| §5 Fusion | modality / trajectory / cross-document fusion, fusion-pair ranking, **Symmetry Audit Rule** (§5.5), cross-document comparison with N-class scaling (§5.6), batch mode (§5.7), Domain Friction dual-response (§5.8) | 548 |
| §6 Worked examples | EU AI Act paper · ISA guidance · **ASRF v0.4** (self-referential) · 2- and 3-class comparison | 730 |
| §7 **Harvest Block** | the single output schema (`HARVEST BLOCK:` with ~14 fields) | 1482 |
| §8 Limitations & open items | 8.1 limitations (incl. new v0.6 ones) · 8.2 open for v0.7 · 8.3 answered · 8.4 carried | 1556 |
| §9 Migration (v0.5→v0.6) · §10 Version history · §11 Naming · §12 Grounding index · Protocol Integrity Record | | 1637 · 1661 · 1671 · 1684 · 1700 |

**Why it matters for the package.** It is the closest thing in the library to a **test-selection learner**: its Dead Batch / Repertoire / Coverage tables are the same idea as a ledger of *which checks have found something on which kind of code*, and its **Harvest Block** is a ready template for a per-run result object. Concretely reusable: the *genre filter* (don't run a check that cannot apply to this artifact type), *signal-caveat* (a document naming an open question and declining to pursue it is a finding), the *Symmetry Audit* (does the artifact obey the standard it imposes — e.g. do CAL's own checks pass CAL?), and the rule that results are **"REVIEW-PASS ARTIFACT — findings logged, not verified"** (compare the package's own HUMAN_REVIEW/BYPASSED honesty rules).

**Standalone status** (see `../FRAMEWORK-TASKS.md`): ✗ S1 (companion ASRF v0.5 is needed for the severity-conditional verifier rule in §4.10; the body also relies on unsupplied "4LRR / Risk in the Risk", LUDIC, "Ember reservoir", PROPORTION, OCTOPUS, AA, PDE, "Do No Harm"/"Constitution stack" — none declared as dependencies, D29), ✗ S2 (as above), ✗ S3 (§4.10 is not optional), ✔ S4 (migration table, version history, integrity record, disclosed omission), ✔ S7 (Harvest Block is an explicit schema), ✗ S8 (D25–D30). It is also 203 KB, mostly worked-example history — a standalone v0.7 should split the **normative core** (§1–§5, §7) from the **evidence record** (§6, §10).

---

## 3. How this maps onto the code in `src/`

| Package element | Related framework idea | Fidelity |
|---|---|---|
| `Finding` / `register` (PDE) | TEF fracture shape; PKPF Harvest Block | none — PDE types predate both |
| `manifest` `compliance_manifest.json` | PKPF Harvest Block (`status: REVIEW-PASS ARTIFACT`) | conceptual only |
| `cli --json-output` | TEF "evidential map" output | none (TEF leaves format open, item 12) |
| `scanner` / gates | PKPF genre filter, coverage table | none |

Per the owner's direction **no code changes follow from this**; the specs are still being collected (`../FRAMEWORK-TASKS.md`).

## 4. Discrepancies and gaps found while reading (this folder)

| # | Finding | Where |
|---|---|---|
| D20 | TEF header says every v0.2 section is "dispositioned in **§17 (Migration Table)**"; the migration table is **§15** (there is no §17). | TEF 7 vs 655 |
| D21 | TEF claims "Nothing silently dropped", but the migration table lists v0.2 "§10 Cross-Document Pattern — CARRIED / Minor revision" and **v0.3 has no cross-document-pattern section** (its §10 is Worked Example 2). The only trace is the §15 row itself. | TEF 8, 670, 679 |
| D22 | TEF says "**Eight** tags" (§1, §2) but the §2 table has **ten** rows (`D, R-doc, R-ext, Q-2nd, Q-3rd, Q-folk, S, K, ?, M`) — and four further tags/substates used elsewhere (`Q-unbacked`, `Q-orphan`, `Q-ambig`, `R-ext-ungrounded`) are not in the table. | TEF 28, 57, 66–78, 125, 149–158 |
| D23 | TEF is built on the **TEF Research Ledger (CES-01…21)** which is not in the document; claims such as "-cha is an allomorph of -chá" rest on it (S2). The ledger's own §11 reading describes it as second-hand in places. | TEF 9, 724–748 |
| D24 | TEF Worked Example 2 contains an editing artefact: "Claim 5: *Ninhursag's healing methodology…* (Not applicable — this is from a different document.)" followed by a replacement Claim 5. | TEF 497–501 |
| D25 | PKPF §2.2's last rule says "**COMPLEMENT — otherwise**", but all three worked examples (S2 true, S1/S3/S4 false) record "default rule (§2.5) fired → **BOTH**". Walking §2.2 literally gives COMPLEMENT; BOTH is justified only by §2.5's "ambiguous → BOTH". | PKPF 91, 106, 753, 940, 1288 |
| D26 | PKPF's confidence bands (HIGH = 7+ bindings, MEDIUM = 3–6) are contradicted in use: statutory-text/timing/linkage are "promoted to MEDIUM" after **one** binding to make the EU-AI-Act anomaly test a MATCH, while the same receptors appear as LOW in §4.2; severity calibration is HIGH at "2+" (v0.4 table) and "3+" (v0.6) bindings. | PKPF 240–262, 761–770, 533 |
| D27 | PKPF §4.8 Pass 2 is described as "passed **both** clauses" and "the **two-clause** test", but the operational cut it applies has **three** clauses (a)(b)(c). | PKPF 384–388 |
| D28 | PKPF counts drift: §3.4 says "**Six** receptors logged LIVE" above a table of **seven** rows; the Harvest Block says "6 LIVE entries" but also "7 receptor bindings"; the ISA class is called "International regulatory guidance" in §6.3.2 and "ISA environmental regulatory guidance" elsewhere. | PKPF 210–219, 950, 1395, 1429 |
| D29 | PKPF names only ASRF as a companion, yet depends on unsupplied/undeclared frameworks: 4LRR ("Risk in the Risk in the Risk" method), LUDIC, "Ember reservoir", PROPORTION, OCTOPUS, AA, PDE, "Do No Harm", "Constitution stack". | PKPF 5–7, 207, 261, 345, 488, 587, 612 |
| D30 | PKPF §4.7 says a single review "cannot rewrite the repertoire it depends on" (one-way, stable), yet §4.4 and every worked example add receptors **during** the pass. Only §4.10's severity rule gates this. | PKPF 344–345 vs 293, 925 |
| D31 | TEF v0.3 says it **replaces the flat `[D]/[R]/[S]/[?]/[M]` tag system** "used in prior documents", but every other supplied spec (CAL, PRAXIS — which call them "ECF tags" — and the others that quote `[D]/[R]/[S]/[?]`) still uses the flat tags. No re-tagging plan exists, and TEF's `[S]` ("author's position") differs from the flat `[S]` of CAL/PRAXIS ("strategic"). | TEF 54 vs CAL v0.3 1235, PRAXIS v0.7 1130 ("ECF tags") |
