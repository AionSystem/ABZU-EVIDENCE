# THE STRUCTURAL GRAMMAR

**Full Specification**

*Rebuilt uncompressed. Post-ADVERSARIA fold. Post-Agrippa fold. Post-Invariant-Testing fold. Post-Handoff fold (v0.3). Post-Corpus-Expansion-Queue fold (v0.3.1). v1.0 freeze. Tag-corrected.*

**Author:** Sheldon K. Salmon  
Independent AI Reliability Architect and Red-Team Frameworks Designer · AionSystem  
ORCID: 0009-0005-8057-5115 · aionsystem@outlook.com

---

- **Name:** Structural Grammar.
- **Historical nickname:** Alphabet (pars pro toto — rejected as inadequate).
- **Working primitives:** 18.
- **Read kinds:** 2.
- **Composition rules:** 8 (5 settled + 3 scoped).
- **Named compositions:** 5.
- **Read-rule properties:** 16.
- **Read-rule derived reads:** 4.
- **System-level properties:** 6.
- **Structural relationships:** 2.
- **Epistemic mechanisms:** 7.
- **Layers:** 11.
- **Test protocols:** 7.
- **Tag system:** 5 tags + 6 sub-rungs.
- **Tests passed:** 39 systems (15 original; rows 16 to 37 admitted provisionally from the corpus-expansion addenda: 20 ordinary cases and 2 special cases; rows 38 and 39, Euclid's algorithm and the Algorithm category, from the v0.3 handoff; see §XXVII).
- **Candidates rejected:** 1 (Differential Read, by ATP). Findings rejected at v1.0: 3 (§XXIX).
- **Collapses applied:** 14.
- **Version:** v1.0, a declared finite project (Path 1, §XXX), frozen as a baseline and awaiting a fresh-context audit. Built from the Post-Invariant-Testing fold, the v0.3 and v0.3.1 handoff folds, and the ten decisions recorded in §XXXI R16. The purpose-metric notes (CS-86 to CS-110) are staged in §XXXIII and are not part of v1.0.
- **Created:** October 5, 2026.
- **Revised:** October 10, 2026 (v1.0 freeze: ten open decisions resolved, §XXXI R16; file organized into Orientation, Core and Extensions). Earlier: October 9, 2026 (Post-Invariant-Testing fold; v0.3 and v0.3.1 handoff folds). No grammar element was added at v1.0; the Core is the elements as they stood after the v0.3 fold, plus small clarifications and fixes (seven findings applied; F25, F33, F34 and F38 fixed), all listed in R16.

---

> **CITATION LEDGER (key to the ✓V marks).** A citation marked **✓V** was verified against two or more independent sources and is **locked**: do not re-verify or edit it. **✓V1** marks a citation confirmed from only one source family; it is kept and flagged. A citation with no mark is **still to be verified**; the full list is in §XXXI. A citation that fails verification is removed. Status as of October 9, 2026.

---
## Contents

- **PART 0. ORIENTATION** — what the SG is for, how to use this file, the load map
- **PART A. CORE** (always load)
  - PREAMBLE — The Tag System, Corrected
  - TABLE OF LAYERS
  - I. FOUNDATION — PRECONDITION
  - II. SUBSTRATE — 2 AXIOMS, 5 PROPERTIES, 4 BASE TYPES, 3 SUB-TYPES
  - III. AGENCY — 6 MODES, 5 FACES, 2 GROUPS
  - IV. PLAN PRIMITIVES — 6
  - V. RISK PRIMITIVES — 6 PAIRED + 1 UNIVERSAL
  - VI. STANDALONE AXES — 3
  - VII. FORMULA ARGUMENTS — 3
  - VIII. READ KINDS — 2 (PROCEDURAL LAYER)
  - X. MODIFIER — REGISTER, 5 MODES
  - XI. PRINCIPLES — 2
  - XX. SYSTEM-LEVEL PROPERTIES — 6
  - XXIII. COUNTS
  - XXIV. THE FORMULA
  - XXV. THE READ RULES
- **PART B. EXTENSIONS** (load only when they fire)
  - **E1 COMBINATION** (30 KB)
    - XII. COMPOSITION RULES — 8 (PROCEDURAL LAYER)
    - XIII. NAMED COMPOSITIONS — 5 (PROCEDURAL LAYER)
  - **E2 READ CLOSURE** (17 KB)
    - XIV. READ-RULE PROPERTIES — 16 (PROCEDURAL LAYER)
    - XV. READ-RULE TAGS — 3 (PROCEDURAL LAYER)
    - XVI. READ-RULE DERIVED READS — 4 (PROCEDURAL LAYER)
    - XVII. MATRIX OPERATIONS — 1 (PROCEDURAL LAYER)
  - **E3 COMPARISON AND STRUCTURE** (7 KB)
    - IX. SECOND-ORDER LAYER — Comparison + Isomorphic Cluster (PROCEDURAL LAYER)
    - XVIII. STRUCTURAL LIMITS — 1
    - XIX. STRUCTURAL RELATIONSHIPS — 2 (RELATIONAL LAYER, NEW)
  - **E4 RECOVERY** (1 KB)
    - XXI. RECOVERY STATES — 6
  - **E5 EPISTEMIC PROTOCOLS** (24 KB)
    - XXII. EPISTEMIC LAYER — Test Protocols + Epistemic Mechanisms
  - **E6 SYSTEMS TESTED** (70 KB)
    - XXVI. THE COMPOSING-GRAMMAR FAMILY — 29 SYSTEMS
    - XXVII. THE 39 SYSTEMS TESTED
    - XXVIII. THE COLLAPSES APPLIED — HISTORY
  - **E7 LIMITS AND CANDIDATES** (24 KB)
    - XXIX. PARKED CANDIDATES AND REJECTIONS
    - XXX. THE HONEST STATE
  - **E8 REVISION RECORD** (38 KB)
    - XXXI. REVISION RECORD — SELF-READ CONSISTENCY PASS
    - XXXII. THE CORPUS EXPANSION QUEUE
  - **E9 STAGED MATERIAL (NOT PART OF v1.0)** (7 KB)
    - XXXIII. THE PURPOSE METRIC — STAGED, NOT APPLIED
- **END OF STRUCTURAL GRAMMAR**
---
# PART 0. ORIENTATION

*Read this first. It is about two pages. Everything below it is addressed by section number (§), and you load only what you need.*

## 0. WHAT THE STRUCTURAL GRAMMAR IS FOR

**Purpose.** The Structural Grammar (SG) is an attempt at a *ground structural grammar*: a small, fixed set of structural elements, rules for combining them, and a procedure for reading any system with them, so that the structure of very different systems (a door, a calendar, a genome, a contract) can be described in the same terms, compared, and tested, with its limits declared. The aspiration is for the SG to do for structure what the periodic table does for chemistry: one table to look elements up in, a way to see how they combine, and a way to see where something is missing.

**The analogy, and its limits.** [S] Rung 1. The periodic table works because its order is derived (atomic number follows from nuclear charge), because it predicted elements before they were found, and because independent chemists get the same entries. The SG has none of those yet. Its 18 working primitives were chosen by collapse tests, not derived from a principle; its predictive record is weak; and most reads were done by one author with AI assistance. v1.0 is the baseline that makes the analogy *testable*, not evidence that it holds (§XXX, L-4 to L-6).

**What the SG is.** A vocabulary (the elements), a read procedure (the markers and the formula), test protocols for checking claims, a record of 39 systems read with it, and a declared list of limits.

**What the SG is not.** Not a theory of everything. Not a claim that every structure is captured. Not a replacement for knowing the domain. Not finished science.

**Status: v1.0, a declared finite project.** The SG has a finish line (§XXX): every finding dispositioned, purpose and limits declared, the file organized for use, internal consistency checked, and a fresh-context audit. The first four are met; the audit is not, so v1.0 is **unaudited**. The Core is frozen. After v1.0 the file changes only by errata, or by the admission procedure (§XX.6) with a version bump.

## 0.2 HOW TO USE THIS FILE

1. **Load Part 0 and Part A (the Core).** That is enough for a quick read (§0.3). The Core is about 69 KB.
2. **Load an extension only when its LOAD WHEN fires** (the box at the top of each one, and the table below). Do not load an extension "just in case"; the largest one (E6) is mostly evidence you do not need to read a system.
3. **Section numbers are permanent addresses, not reading order.** §XII sits in an extension although it comes before §XX in the Core. Cite by number (for example §XX.6).
4. **Read the tags.** Each claim carries a tag and an evidence rung (5 strongest to 0 weakest): [D] directly readable from a source in context; [R] derived from two or more [D] points; [S] judgment, extrapolation, or recalled from memory; [?] open or unverified; [M] a claim about the SG's own behavior or history. Trust [D] at Rung 4 to 5. Treat [S] as judgment that could be otherwise, and [?] as open (Preamble).
5. **Only the Core and the read-time extensions (E1 to E5) are the grammar.** Anything marked *queued*, *deferred* or *staged* (E7, E9, and the dispositions in E6) is not grammar and must not be used as if it were.
6. **If a read needs something the SG does not have, say so.** Do not invent an element. Record the gap (Gap Map, §XVI.4) and, if it recurs, treat it as a candidate (§XXIX).

## 0.3 QUICK READ AND FULL READ

**Quick read (Core only).**

1. **Is the system readable?** Check the three conditions in §XX.5. If one fails for the whole system, it is Unreadable and the read stops there.
2. **Choose the read kind and target** (§VIII): System or Foundation; Instance or Category.
3. **Place the Core markers** (§XXV): 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 15 and 16, naming each element from §II to §VI and §X.
4. **Fill the formula** (§XXIV).
5. **Tag every claim** with its tag and rung, and declare the Source Deception Risk of each [D] source (markers 21 and 22, Preamble).

**Full read.** Add the markers whose definitions live in extensions. The Core's marker list (§XXV) names all 26; these are the ones that need more than the Core:

| Markers | Defined in | Load |
|:---|:---|:---|
| 4 (preservation declaration), 13 (Primary element), 14 (fixed point), 17 (derived reads), 18 (Assertion Surface), 19 (token presence), 20 (Anti-Hegemonic Check), 23 (Gap Map) | §XIV.14, §XVI.1, §XIV.12, §XVI, §XIV.15, §XIV.9, §XIV.16, §XVI.4 | E2 |
| 12 (cross-check by Comparison; the multi-modal part is §XIV.10 in E2), 25 (supersession), 26 (Isomorphic Cluster) | §IX, §XIX | E3 |
| 24 (Mechanism-match Check), and the Invariant-Testing verdict that marker 4 carries | §XXII | E5 |

## 0.4 THE LOAD MAP

| Part | Sections | Size | Load when |
|:---|:---|:---|:---|
| **A. Core** (quick read) | Preamble, Table of Layers, §I, §II, §III, §IV, §V, §VI, §VII, §VIII, §X, §XI, §XX, §XXIII, §XXIV, §XXV | 69 KB | Always |
| E1 Combination | §XII, §XIII | 30 KB | 2 or more primitives interact, or a known composite is suspected |
| E2 Read closure | §XIV, §XV, §XVI, §XVII | 17 KB | finishing a full read (derived reads, Gap Map, tags) |
| E3 Comparison and structure | §IX, §XVIII, §XIX | 7 KB | comparing, clustering, isomorphism, the Greimas limit |
| E4 Recovery | §XXI | 1 KB | a risk is Live and recovery matters |
| E5 Epistemic protocols | §XXII | 24 KB | testing a claim, adding or rejecting an element, Invariant-Testing |
| E6 Systems tested | §XXVI, §XXVII, §XXVIII | 70 KB | you need a worked example, or are auditing the evidence |
| E7 Limits and candidates | §XXIX, §XXX | 24 KB | before claiming what the SG can do, or proposing an addition |
| E8 Revision record | §XXXI, §XXXII | 38 KB | auditing or maintaining the file |
| E9 Staged material (not part of v1.0) | §XXXIII | 7 KB | only if purpose-metric work resumes |

**Special cases.** A system with no agency: all five faces Absent is allowed (§III). A self-referential system: §III (Self-referential modes) and §IV (Recurse). A system you suspect is outside the grammar: §XX.5, then E7. A claim you want to test: E5. A system with a preservation question (what survives change): §XIV.14 in E2, then Invariant-Testing in E5.

## 0.5 THE SIX THINGS TO KNOW ABOUT THE LIMITS

1. The evidence is 39 systems, mostly read by one author with AI help; rows 16 to 37 are provisional (§XXVII).
2. The sourcing is mostly Western and the SG's own Anti-Hegemonic flag fires on it (§XXX).
3. Thirteen preservation anchors are not recorded, and eight Invariant-Testing blocks are incomplete (§XXX, L-3).
4. The 18 primitives are a working set, not a derived one; five candidate operations (Enable first) are unresolved (§XXIX).
5. Predictive power is weak: one genuine prediction in the original 15 systems (§XXX, L-5).
6. v1.0 is unaudited. Where this file and an independent check disagree, the check wins.

---

# PART A. CORE

> **CORE: always load.** The elements of the grammar and the procedure for reading a system with them: the tag system, the layers, the foundation, substrate, agency, the six plan primitives, risks, axes, formula arguments, read kinds, register, principles, system-level properties (including readable scope and the density standard), counts, the formula, and the read rules. About 69 KB.

## PREAMBLE — The Tag System, Corrected

Earlier reads used the tags incompletely. This specification uses the full five-tag system. The correction is a structural change: earlier reads had collapsed [R] into [S], omitted [M] entirely, and used [?] loosely as "maybe" rather than as a marker of external verification need.

### The five tags

| Tag | Definition / When to use / Example |
|:---|:---|
| **[D]** | Directly readable from a source present in the current context (document, quoted output, tool result, mathematical proof) Facts, quotes, counts, measured values, explicitly stated claims "The Collapse Test lists eight questions" |
| **[R]** | Derived from two or more [D] points via a stateable inference step; descriptive, not directional Structural inferences from readable evidence where the step from evidence to conclusion is statable "The History/Relation asymmetry is the structural shape" |
| **[S]** | Strategic/directional; extrapolation; professional judgment; and all external literature or facts recalled from model memory (see Citation status below) Predictions, judgments, extensions past evidence, cited-but-not-in-context sources "The SG is one of the more rigorous grammars in the family" |
| **[?]** | Open, unverified, contested, or the model is unsure of its own source Gaps, ambiguities, things needing external verification "Whether the SG's primitive count will remain stable" |
| **[M]** | Claim about the SG's own behavior or history — sourced to this spec or a session log, else it carries [?] Self-referential claims about the grammar "The collapse count is 14 (§XXVIII)" |

**Why this matters:** [R] and [S] are structurally different claims. [R] says "this follows from what's in front of us, and the step is stateable." [S] says "I'm extending past what's in front of us" — the extension is judgment, not derivation. Collapsing them hides the difference between derived claims and extrapolated claims. [M] is a distinct tag because claims about the SG's own history are self-referential — they cannot be verified from the same source that verifies other claims.

### Citation status and provenance

**Citation status.** The grounding lines in this specification cite external works (Noether, Greimas, Lambek, Steedman, and others). Those works are not in this document's context. Under the tag definitions above, an attribution to an external work that has not been checked against the work is [S]. This specification keeps its existing [D] tags on grounded entries as **citation-grounded [D]**: the author's attribution to a named source, not yet verified here. A partial citation verification pass has been run (§XXXI); entries it did not reach remain citation-grounded and unverified. A verification pass is the step that earns a Rung 5 label for an externally cited entry; until then a citation-grounded [D] carries the proviso "unverified in this document". This is a qualifier on [D], not a sixth tag.

**Provenance of derived entries.** Entries derived from the author's own adversarial role framework (the five tags' correction, Evidence Rungs, Source Deception Risk, Retraction Protocol, Anti-Hegemonic Check, Gap Map, Supersession, Isomorphic Cluster, Evidentiary Density Standard, Mechanism-match Check) rest on one author-owned framework applied by one AI session, and are rated Source Deception Risk MEDIUM, not LOW. Their history is in §XXXI.

### Evidence sub-rungs (Rung 5 to Rung 0)

[D] is not binary. A [D] claim directly readable from one source is structurally different from a [D] claim corroborated by three independent sources. Treating [D] as binary inflates single-source observations, so each [D] claim carries a rung.

| Rung | Definition |
|:---|:---|
| **Rung 5** | Multi-source confirmed — two or more independent [D] sources in the current context agree |
| **Rung 4** | Single-source substantiated — one [D] source in the current context, not independently corroborated |
| **Rung 3** | Strongly-derived [R] — inference from multiple [D] points with a clearly stateable step |
| **Rung 2** | Weakly-derived [R] — inference from [D] points where the inference step itself requires justification, or the source base is thin; also [S] that is a design choice over externally grounded components (a partition, pairing, grouping, or scope) where the choice is stateable and its alternatives are nameable |
| **Rung 1** | [S]/[?] with weak support — an extension of a source beyond what it states, or an item below the Evidentiary Density Standard for its element type; some support, but no derivation chain back to [D] |
| **Rung 0** | [S]/[?] with no derivation chain — adopted by design (a premise held as if true, contested in the literature) or open (a [?] item awaiting external verification); support is absent, not weak |

**Figure 1. Tags and rungs**

```mermaid
flowchart LR
  D["[D] directly readable"] --> R5["Rung 5: two or more independent sources"]
  D --> R4["Rung 4: one source"]
  R["[R] derived by a stateable step"] --> R3["Rung 3: strong inference"]
  R --> R2["Rung 2: weak inference or thin base"]
  S["[S] strategic or recalled"] --> R2
  S --> R1["Rung 1: extension or thin evidence"]
  S --> R0["Rung 0: adopted by design or open"]
  Q["[?] open"] --> R0
```

*Each tag maps to the rungs it can carry. [D] claims sit at Rung 5 or 4, [R] claims at Rung 3 or 2, [S] claims at Rung 2, 1, or 0, and open [?] claims at Rung 0.*

Every [D], [R], and [S] claim in this specification declares its rung. The rung is not cosmetic — a Rung 4 [D] claim (single source) carries less weight than a Rung 5 (multi-source), and both carry more than a Rung 3 [R] (inference) even when the [R] is sound.

### Source Deception Risk

Every [D] claim is evaluated against the reliability of its source. This is a property of the source, not the claim.

| Risk rating | Meaning |
|:---|:---|
| **LOW** | Source has no known interest in deceiving, has been independently corroborated, or is a primary source with transparent provenance |
| **MEDIUM** | Source has some incentive to shape the finding; is single-sourced and not a primary source with transparent provenance (for example the author's own framework, or an AI-generated review); or draws on secondary/traditional attribution rather than direct evidence |
| **HIGH** | Source is known to be contested, has documented history of motivated reasoning, or the claim depends on interpretation that other sources dispute |

Source Deception Risk modulates the rung of an [D] claim. A single-source [D] claim is Rung 4; if that source is HIGH-risk, the effective rung drops to Rung 3 or lower.

Single-sourced does not by itself mean MEDIUM: a published primary source with transparent provenance can be single-sourced and LOW. A source that is the author's own work, or was produced by an AI review session, is MEDIUM at minimum until independently corroborated.

### Retraction Protocol

Every [D] claim carries a standing commitment to retraction if the source turns out to be deceptive, or the claim is contradicted by later findings.

**Trigger conditions:**

- A source is documented as deceptive
- A claim is contradicted by an independent source of equal or higher rung
- The claim's own sub-rungs drop below the threshold used to make it

**Output:** the claim moves to the retraction ledger, is marked RETRACTED, and any downstream [R] claims that depended on it are degraded accordingly.

**Grounding:** ADVERSARIA's retraction_status: ACTIVE field on every role card, plus its RETRACTED_ROLES ledger (currently empty, and maintained empty as a live commitment). [D] Rung 4 — single-source from ADVERSARIA, consistently applied across 50 role cards. SDR: MEDIUM (author's own framework).

---

### Scope declaration

The SG's sourcing is primarily from the Western tradition: philosophy, mathematics, linguistics, systems theory, and machine learning. Its claims to universality are scoped to the structural systems it reads, not to all possible structure. The Anti-Hegemonic flag fires on this document itself (§XIV.16, §XXX "The Anti-Hegemonic flag"). Declaring the scope is not the same as fixing the sourcing; the fix is one of the candidate paths in §XXX. [R] Rung 3.

---

## TABLE OF LAYERS

The SG's eleven layers, with the kind of each.

| Layer | Kind | Purpose |
|:---|:---|:---|
| **1 Foundation** | Ontological (precondition) | What makes a read possible |
| **2 Substrate** | Ontological | What the object is |
| **3 Agency** | Ontological | What acts on the object |
| **4 Plan primitives** | Ontological | What operations can be performed |
| **5 Risk primitives** | Ontological | How operations fail |
| **6 Standalone axes** | Ontological | Independent measurement dimensions |
| **7 Read kinds** | Procedural | What kinds of reads exist |
| **8 Read-rule properties** | Procedural | Well-formedness conditions on a read |
| **9 Composition rules + Named compositions** | Procedural | How primitives combine |
| **10 Structural relationships** | Relational | How reads relate to each other |
| **11 Epistemic** | Epistemic | Test protocols + epistemic mechanisms |

**Layers and load tiers.** The layers describe what the SG contains; Parts A and B of this file describe what to load. Layers 1 to 6 and the formula and read rules are in the Core. Layers 8 and 9 are in E1 and E2, layer 10 in E3, and layer 11 in E5. Evidence Rungs and Source Deception Risk are defined in the Preamble (Core) and the Gap Map in §XVI.4 (E2), so a full read needs E2 even though those mechanisms belong to layer 11.

**Figure 2. The eleven layers**

```mermaid
flowchart TD
  subgraph O["Ontological layers"]
    L1["1 Foundation (precondition)"] --> L2["2 Substrate"] --> L3["3 Agency"] --> L4["4 Plan primitives"] --> L5["5 Risk primitives"] --> L6["6 Standalone axes"]
  end
  subgraph P["Procedural layers"]
    L7["7 Read kinds"] --> L8["8 Read-rule properties"] --> L9["9 Composition rules and Named compositions"]
  end
  subgraph R["Relational layer"]
    L10["10 Structural relationships"]
  end
  subgraph E["Epistemic layer"]
    L11["11 Test protocols and epistemic mechanisms"]
  end
  L6 --> L7
  L9 --> L10
  L10 --> L11
```

*The SG's eleven layers in four groups. Layers 1 to 6 are ontological, 7 to 9 procedural, 10 relational, and 11 epistemic. Arrows show the order in which the layers build on each other.*

Note on the new Layer 10 (Structural relationships): this layer houses relationships between reads that are neither ontological (they're not properties of objects) nor procedural (they're not operations within a single read) nor epistemic (they're not validation procedures). Supersession and Isomorphic Cluster live here.

Note on the shape of the Epistemic layer (Layer 11): it contains both the seven test protocols and the seven epistemic mechanisms (Gap Map, Evidence Rungs, Source Deception Risk, Retraction Protocol, Evidentiary Density Standard, Mechanism-match Check, Invariant-Testing). The test protocols are procedures run on a candidate, with phases and questions. The epistemic mechanisms are standing rules, each with a firing condition, that track and govern claims, classifications, and additions within the grammar itself.

---

## I. FOUNDATION — PRECONDITION

The foundation is not a term inside the formula. It is what makes a read possible. The formula's scope is the working layer. Named separately.

**Overall tag:** [S] Rung 0 — a philosophical synthesis, not a verified bedrock. The grammar operates as if these are bedrock. Whether they actually are is a metaphysical question the grammar does not resolve. The Evidentiary Density Standard (§XX.6) confirms this reading: the foundation has one instance (this grammar's own use), not the 5+ independent instances required to be a [D] primitive.

### Bedrock — 3 members

| Member | Definition / Grounding | Tag | SDR |
|:---|:---|:---:|:---:|
| **Existence** | That there is something rather than nothing Parmenides; Kant (the "I think" presupposes being) | [S] Rung 0 | LOW |
| **Logic** | That there are constraints on what can be — non-contradiction as the minimum Aristotle (Metaphysics Γ); Frege | [S] Rung 0 | LOW |
| **Possibility** | That the space of what could be exceeds what is Kripke (Naming and Necessity, 1980); Lewis (On the Plurality of Worlds, 1986) | [S] Rung 0 | LOW |

**Termination:** Bedrock terminates. No further regress. This is a claim, not a proof. The grammar accepts it as a design choice — the alternative would be infinite regress, which the grammar chooses not to model. [S] Rung 0.

**Why [S] and not [D]:** each member's claim is contested in the philosophical literature. Paraconsistent logicians reject non-contradiction as bedrock. Modal actualists reject Possibility as primitive. The cascade is a coherent position among several, not a verified fact.

### Ground — 2 members

| Member | Definition / Grounding | Tag | SDR |
|:---|:---|:---:|:---:|
| **Substance** | That which persists through change Wiggins (Sameness and Substance Renewed, 2001) | [S] Rung 1 | LOW |
| **Identity** | That a thing is itself Wiggins; Aristotle (Metaphysics Z) | [S] Rung 1 | LOW |

**Note:** Wiggins's argument for "primitive substances" as "the ultimate existential grounding of all concrete existence" supports the ground layer, but the extension from Wiggins's specific argument to the SG's use is the SG's own synthesis. [S] Rung 1 is the honest rung.

### Legs — 2 members

| Member | Definition / Grounding | Tag | SDR |
|:---|:---|:---:|:---:|
| **Persistence** | Continuation through time Deleuze (Difference and Repetition, 1968); Plato's dyads (stasis/kinesis) | [S] Rung 1 | LOW |
| **Difference** | The principle of distinction Deleuze; Saussure (valeur) | [S] Rung 1 | LOW |

**Note on the pairing symmetry:** the SG has held that these pair (Persistence holds History, Difference holds Relation). This is a structural tendency, not a universal law. BFO splits into Continuant/Occurrent; Aristotle has ten categories; Whitehead has eight. The pairing is the SG's design choice. [S] Rung 1.

### Substrate axioms — 2 members

| Member | Definition |
|:---|:---|
| **History** | The object is its accumulated trajectory |
| **Relation** | The object is its current connections |

These are defined in detail in Layer II.

**Cascade:** Bedrock → Ground → Legs → Substrate. Terminates at Bedrock.

**Figure 3. The foundation cascade**

```mermaid
flowchart TD
  subgraph B["Bedrock (terminates here)"]
    E1["Existence"]
    E2["Logic"]
    E3["Possibility"]
  end
  subgraph G["Ground"]
    G1["Substance"]
    G2["Identity"]
  end
  subgraph LG["Legs"]
    P1["Persistence"]
    P2["Difference"]
  end
  subgraph S["Substrate axioms"]
    H["History"]
    R["Relation"]
  end
  B --> G
  G --> LG
  LG --> S
  P1 -.-> H
  P2 -.-> R
```

*The cascade runs from Bedrock (Existence, Logic, Possibility) through Ground (Substance, Identity) and Legs (Persistence, Difference) to the Substrate axioms (History, Relation). It terminates at Bedrock. Dotted arrows show the pairing tendency: Persistence holds History and Difference holds Relation.*

---

## II. SUBSTRATE — 2 AXIOMS, 5 PROPERTIES, 4 BASE TYPES, 3 SUB-TYPES

The substrate layer describes what the object being read is made of.

### The two axioms

| Axiom | Definition / State |
|:---|:---|
| **History** | The object is its accumulated trajectory Present · Absent |
| **Relation** | The object is its current connections Present · Absent |

**Grounded:** The substrate-state property (Present/Absent) was observed in the Matrix Construct read — History Absent, Relation Present. First system where a substrate axiom was absent. [D] Rung 4. Source Deception Risk: LOW (direct observation of a fictional text).

**The structural point:** substrate axioms are slots, not requirements. A system can have History without Relation (a pure archive with no current interactions) or Relation without History (the Matrix Construct — everything is relations between loaded elements, no accumulated trajectory).

### Relation modes — 2 base, 1 compound, 1 parameter

### Base modes (independent)

| Mode | Definition / Grounding | Tag | SDR |
|:---|:---|:---:|:---:|
| **Symmetric** | Connections run both ways Set theory (equivalence relations); graph theory | [D] Rung 5 | LOW |
| **Directed** | Connections run one way, compose transitively Order theory; the SG's own "Order" is this mode | [D] Rung 5 | LOW |

### Compound (not a sibling mode)

| Compound | Definition / Composition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Adjoint** | Pairing Two directed relations that cancel when paired Directed + Directed + Cancellation | [D] Rung 4 | LOW |

**Grounded:** Categorial grammar (Lambek, "The Mathematics of Sentence Structure," 1958 ✓V). The pair reduces — offer + acceptance → contract; enzyme + substrate → product; verb + noun → sentence. The compound is real; it's not a sibling mode of Symmetric or Directed, it's a specific combination.

**Why compound, not sibling:** when the collapse test was run, Adjoint Pairing decomposed into Directed + Directed + Cancellation. It's not a base mode; it's a named composition of Directed with a cancellation property. This is the same class as Fusion (which merges two connected same-type markers) — a rule that operates on existing structure.

### Parameter on Directed

| Parameter | Values / Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Dominance** | Governed · Ungoverned One element governs the other | [S] Rung 1 | LOW |

**Grounded:** Dependency grammar (Tesnière, Éléments de syntaxe structurale, 1959 ✓V1). Head/dependent asymmetry.

Why [S] Rung 1: the concept of dependency is grounded, but the extension to a general parameter on Directed (rather than a specific mode only applicable to linguistic trees) is the SG's framing. The parameter is useful — it captures what "governance" means structurally — but the extension is not directly from Tesnière.

### Substrate properties — 5

These are properties of any substrate, evaluated independently of the substrate's type or count.

| Property | Values / Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Count** | Single · Plural How many substrates the system has | [D] Rung 4 | LOW |
| **Temporal position** | Present · Historical · Simultaneous When the substrate is | [D] Rung 4 | LOW |
| **Shape** | Flat · Manifold · Fractal · Unstructured The geometric form of the substrate | [S] Rung 1 | LOW |
| **State** | Present · Absent Whether each axiom has an instance | [D] Rung 4 | LOW |
| **Type** | 4 base + 3 sub-types (see below) What the substrate is | [S] Rung 2 | LOW |

### Count — elaboration

- Single: the system has one substrate. Most systems.
- Plural: the system has multiple substrates. The nuclear triad (physical + informational + doctrinal). DNA (physical + informational). The generation ship (physical + biological + informational + social).

**Tag:** [D] Rung 4 — single-source from the triad read; the property is directly observable.

### Temporal position — elaboration

- Present: the substrate is what the object is now. Most systems.
- Historical: the substrate is what the object was. The counterfactual read (the substrate is a past state that has been transformed into an alternative past).
- Simultaneous: the substrate is both, co-actively. The generation ship at year 500 is both its present state and its accumulated trajectory at once.

**Tag:** [D] Rung 4 — the Simultaneous value was added from the generation-ship read; the Present and Historical values are directly observable.

**Candidate open item [?]:** whether Simultaneous and Present can co-occur (i.e., a system that is partially current and partially simultaneous) is not tested. This is a [?] item.

### Shape — elaboration

| Value | Definition / Grounding |
|:---|:---|
| **Flat** | Euclidean; no intrinsic curvature Euclid |
| **Manifold** | Locally Euclidean; globally curved Riemann (1854) |
| **Fractal** | Self-similar across scales Mandelbrot (1975) |
| **Unstructured** | No geometric structure Random graphs; unstructured data |

**Tag:** [S] Rung 1 — the values are grounded in their respective sources, but their application as a general substrate property (rather than as mathematical facts) is the SG's framing. The manifold hypothesis (Tenenbaum et al. 2000 ✓V; Bengio et al. 2013 ✓V1) supports the relevance of shape to substrates, but the four-value partition is the SG's.

**Why not a sub-type of Type:** shape is geometric form; type is what the substrate is. A physical substrate can be flat (a plane) or manifold (curved spacetime); an informational substrate can be flat (a list) or fractal (a self-similar encoding). Shape and Type are orthogonal.

### State — elaboration

- Present: the axiom has an instance in the system
- Absent: the axiom has no instance in the system

Both History and Relation can be independently Present or Absent. Most systems have both Present. The Matrix Construct has History Absent, Relation Present.

**Tag:** [D] Rung 4 — direct observation.

### Type — elaboration

Four base types and three sub-types.

### Substrate types — 4 base + 3 sub-types

### Base types — 4

| Type | Definition / Example | Tag | SDR |
|:---|:---|:---:|:---:|
| **Physical** | Matter, energy Whale fall | [D] Rung 5 | LOW |
| **Informational** | Code, symbols DNA | [D] Rung 5 | LOW |
| **Regulatory** | Control, signaling Autophagy | [D] Rung 4 | LOW |
| **Referential** | Content is about something outside itself Matrix Construct | [D] Rung 5 | LOW |

Physical / Informational distinction: information theory (Shannon 1948 ✓V) established the informational as distinct from the physical. DNA is both, but its informational aspect (the code) is separable from its physical aspect (the molecule).

**Regulatory:** Wiener's cybernetics (Cybernetics, 1948 ✓V) established control and signaling as a distinct substrate. Autophagy's regulatory substrate (mTOR/AMPK signaling, ATG gene network) is what decides when to consume; the physical substrate (membranes, organelles) is what is consumed.

**Referential:** Brentano (Psychology from an Empirical Standpoint, 1874) established intentionality — the property of being "about" something. The Matrix Construct's loaded environments are of real environments — the simulation points at a real dojo, a real weapon, a real person. Without the reference, the simulation is pure noise. [D] Rung 5.

### Sub-types — 3

| Sub-type | Parent / Definition / Example | Tag | SDR |
|:---|:---|:---:|:---:|
| **Neural** | Physical Neural geometry Counterfactual simulation | [D] Rung 4 | LOW |
| **Representational** | Informational Simulation content Counterfactual simulation | [D] Rung 4 | LOW |
| **Doctrinal** | Regulatory Policy rules Nuclear triad | [D] Rung 4 | LOW |

**Why sub-types, not base types:** the collapse test found that Neural is a specific geometry of Physical substrate (not a distinct kind of matter), Representational is a specific content mode of Informational substrate (simulation content is information), and Doctrinal is a specific application of Regulatory substrate (rules are a form of control). Each is a sub-type of a base type, not a sibling.

**Tag on the partition:** [S] Rung 2 — the partition into 4 base + 3 sub-types is the SG's framing. The individual types are grounded; the partition is design.

### Substrate shape values

| Value | Definition / Grounding | Tag | SDR |
|:---|:---|:---:|:---:|
| **Flat** | Euclidean; no intrinsic curvature Euclid | [D] Rung 5 | LOW |
| **Manifold** | Locally Euclidean; globally curved Riemann (1854) | [D] Rung 5 | LOW |
| **Fractal** | Self-similar across scales Mandelbrot (1975) | [D] Rung 5 | LOW |
| **Unstructured** | No geometric structure Random graphs | [S] Rung 1 | LOW |

**Note:** "Unstructured" is [S] because it names an absence rather than a form. Its placement in the list is the SG's design choice — the alternative would be to allow the shape property to simply be unassigned when the substrate has no geometric form.

---

## III. AGENCY — 6 MODES, 5 FACES, 2 GROUPS

The Agency layer describes what acts on the substrate.

### Agency modes — 6

A mode is how the agent(s) act — single, dual, merged, etc.

| Mode | Definition / Sub-modes / Grounding | Tag | SDR |
|:---|:---|:---:|:---:|
| **Single** | One agent — Kintsugi craftsman (one person performs the repair) | [D] Rung 5 | LOW |
| **Dual** | Two independent agents — Falconry (human and bird both act, neither is merged) | [D] Rung 5 | LOW |
| **Merged** | Multiple agents acting as one — Bunraku (three operators act as one puppet); honeybee (colony acts as one superorganism) | [D] Rung 5 | LOW |
| **Successional** | Mode changes over the system's lifetime — Whale fall (four distinct successional stages, each with its own primary agent) | [D] Rung 4 | LOW |
| **Contingent** | One agent's existence depends on another's Chain length: 1 to unbounded Turing's halting proof (D exists only if H exists) | [D] Rung 5 | LOW |
| **Self-referential** | The agent's product is the agent's reader Self-constituting · Self-consuming DNA (the code produces the polymerase that reads the code); autophagy (the cell consumes the substrate it is made of) | [D] Rung 5 | LOW |

**Tag on the mode count:** [S] Rung 1 — the modes are grounded; the claim that 6 is a complete list of sibling modes is the SG's. A 7th mode (e.g., Emergent, Distributed) could exist; none has been observed.

### Contingent chain length

The length of the dependency chain for Contingent mode is a continuum, not a bounded set.

- Turing's halting proof: length 1 (D depends on H)
- The Structural Grammar self-read: length 3 (operator → AI → alphabet)
- Generation ship: length 20+ (one per generation)

**Tag:** [D] Rung 4 — three instances across the continuum. The continuum is directly observable; the property is that chain length is unbounded.

### Self-referential sub-modes — 2

| Sub-mode | Definition / Example | Tag | SDR |
|:---|:---|:---:|:---:|
| **Self-constituting** | The product is the reader DNA — the code produces the polymerase that reads the code | [D] Rung 4 | LOW |
| **Self-consuming** | The reader consumes the substrate the reader is made of Autophagy — the cell destroys its own components | [D] Rung 4 | LOW |

**Why the distinction matters:** the sub-modes have different failure tendencies. Self-consuming loops tend toward Reinforcing Recurse (autophagy: stress → consume → more stress signals; counterfactual: rumination → more counterfactuals). Self-constituting loops are balanced by proofreading and repair (DNA: the code produces the reader, but errors are corrected). This is the "self-consuming → Reinforcing tendency" derived read, below.

### Mode co-activity

Modes at any mode layer can be co-active. Multiple modes can run simultaneously in the same system.

- Generation ship: 4 of 6 modes co-active (Successional + Contingent + Merged + Self-referential)
- Nuclear triad: 3 of 6 modes co-active (Merged + Contingent + Successional)
- Matrix Construct: 2 of 6 modes co-active (Merged + Self-constituting)

**Maximum observed:** 4 of 6 (generation ship).

**Tag:** [D] Rung 4 — the co-activity was observed in the triad and generation-ship reads. The maximum of 4 of 6 is a single observation.

**Applies to all mode layers:** Agency modes, face-modes, Utility modes, Register parameters. The property is not specific to Agency; it's a general property of any mode layer.

### Agency faces — 5

Faces describe what an agent has — the dimensions of its agency.

| Face | Group [S] / State / Modes | Tag | SDR |
|:---|:---|:---:|:---:|
| **Intent** | Agentive Present · Absent — | [D] Rung 5 | LOW |
| **Observation** | Capacitive Present · Absent Passive · Active | [D] Rung 5 | LOW |
| **Capacity** | Capacitive Present · Absent — | [D] Rung 5 | LOW |
| **Commitment** | Agentive Present · Absent — | [D] Rung 5 | LOW |
| **Utility** | Agentive Present · Absent Normal (base) + Self-negating (sub-mode) + Bounded self-consumption (sub-mode) | [D] Rung 5 | LOW |

### Face-absent state

Every face can be Present or Absent in a given system.

- Matrix Construct: Intent, Commitment, Utility Absent (three agentive faces missing — the Construct has no wants, no commitments, no preference ranking)
- DNA: Intent and Utility Absent (no wants, no preference ranking)
- Counterfactual simulation: Commitment Absent (the simulation can be abandoned mid-construction)

**Tag:** [D] Rung 4 — directly observed across three systems.

**The structural point:** Agency is a slot, not a requirement. A system can have capacitive faces (Observation, Capacity) and no agentive faces (Intent, Commitment, Utility). The Matrix Construct is the pure case — the code can act and sense but has no wants.

**Zero-agency configuration.** All five faces may be Absent. This is the default for passive physical objects (a paper clip, a door, a chair, a staircase), and it is permitted by "Agency is a slot, not a requirement." A zero-agency system may still produce output that passively reflects an external process (a stopwatch's display). [D] Rung 4: observed across the ordinary cases (§XXVII).

### Face groups — 2

| Group | Faces / Definition / Grounding | Tag | SDR |
|:---|:---|:---:|:---:|
| **Agentive** | Intent · Commitment · Utility What the system wants or will do Aristotle, energeia (actuality, activity) | [S] Rung 2 | LOW |
| **Capacitive** | Observation · Capacity What the system can do or can sense Aristotle, dynamis (potentiality, capacity) | [S] Rung 2 | LOW |

Why [S] Rung 2: the Aristotle grounding (energeia / dynamis) is real and supports the split conceptually. But the specific placement of each face into each group is the SG's design choice. Capacity could be argued as agentive (it's a capability of the agent). Observation could be argued as receptive rather than capacitive. The split lands plausibly but is interpretive.

### Observation modes — 2

| Mode | Definition / Grounding | Tag | SDR |
|:---|:---|:---:|:---:|
| **Passive** | Reading the substrate without changing it Bacon (passive observation) | [D] Rung 5 | LOW |
| **Active** | Intervening in the substrate to observe the response Bacon (Novum Organum, 1620 — experimental method); Pearl (do-calculus, 2000) | [D] Rung 5 | LOW |

**Why the distinction:** observation has modes. Reading activations is passive. Activation patching (intervening in the substrate to see the response) is active. Both are observations — both produce information — but the mechanisms differ and the information differs. P(Y|X) vs. P(Y|do(X)).

### Utility modes — 1 base + 2 sub-modes

| Mode | Type / Definition / Example | Tag | SDR |
|:---|:---|:---:|:---:|
| **Normal** | Base Ranks outcomes by the agent's preference Most systems | [D] Rung 5 | LOW |
| **Self-negating** | Sub-mode of Normal Prefers the non-occurrence of the agent's own object Nuclear triad (weapons exist to prevent their own use) | [D] Rung 4 | LOW |
| **Bounded self-consumption** | Sub-mode of Normal Prefers consuming a bounded amount of the agent's own substrate Autophagy (survival requires consuming some of itself, not all) | [D] Rung 4 | LOW |

**Grounded:** Normal (standard decision theory). Self-negating (Schelling, Arms and Influence, 1966 ✓V — "the power to hurt is bargaining power"). Bounded self-consumption (Simon, bounded rationality, 1955 ✓V).

**Why sub-modes, not sibling modes:** each of the two sub-modes is a preference structure that instantiates Normal's structure but adds a specific mechanism (self-reference, interval-valued). They are not independent of Normal; they are what Normal looks like under specific constraints.

**Utility mode co-activity:** Utility modes can be co-active (the generation ship uses Normal + trace Bounded self-consumption).

### Agency failures

Each Agency mode has a specific failure face — what happens when that mode breaks.

| Mode | Failure face / Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Single** | Usurped Another agent occupies the seat | [R] Rung 3 | LOW |
| **Dual** | Betrayed One agent acts against the other | [R] Rung 3 | LOW |
| **Merged** | Fractured The merge breaks | [R] Rung 3 | LOW |
| **Successional** | Stalled The mode change fails to occur | [R] Rung 3 | LOW |
| **Contingent** | Orphaned The conditioning agent fails | [R] Rung 3 | LOW |
| **Self-referential** | Fractured The self-loop breaks | [R] Rung 3 | LOW |

**Grounded:** Four independent mechanisms in the stack defend Agency: P7 Architect Sovereignty; CAR Law 3; MAP v1.0; AID patterns. [D] Rung 5 for the existence of the defenses. The failure-face names are [R] Rung 3 — derived from the mode structure, not independently observed.

**Why failure faces are named:** if Agency is the entity that acts, the failure of Agency is the wrong entity acting. Each mode has its own way of being wrong. Naming them makes the failure structure of Agency explicit.

---

## IV. PLAN PRIMITIVES — 6

Six operations that can be performed on a substrate.

| Primitive | Definition / Grounding | Tag | SDR |
|:---|:---|:---:|:---:|
| **Container** | Categorize, hold, classify Category theory (Eilenberg & Mac Lane, 1945 ✓V — the general form of categorization) | [D] Rung 5 | LOW |
| **Transform** | Apply a rule to change something Category theory (morphisms) | [D] Rung 5 | LOW |
| **Bound** | Limit a region, gate, filter Topology (Poincaré, Analysis Situs, 1895 — boundaries as fundamental) | [D] Rung 5 | LOW |
| **Connect** | Join two things Graph theory | [D] Rung 5 | LOW |
| **Recurse** | Apply the operation to its own output Recursion theory (Kleene, 1936) | [D] Rung 5 | LOW |
| **Synchronization** | Align the timing of two or more processes Kaneko (ed., Theory and Applications of Coupled Map Lattices, 1993 ✓V) | [D] Rung 4 | LOW |

The plan primitives are the load-bearing ontology. Every read names instances of these six (or marks them absent). The working primitive count is 18 (§XXIII): the six plan primitives, the six paired risks, Misapplied, Rate, Cost, Depth, Comparison, and Register. Register is the 18th [R] Rung 2: the §XXIII count rows reconcile to 18 only with Register included, and §XVI.1 names Register as a load-bearing primitive (Kintsugi). §XVI.1 also names Agency (Falconry), which is a layer rather than a counted primitive; it therefore defines the Primary element as a plan primitive, Agency, or Register. The working set of 18 has not grown since it was set; later additions are a read-rule property (§XIV.16), a derived read (§XVI.4), two structural relationships (§XIX), a system-level property (§XX.6) and epistemic mechanisms (§XXII Part B) [M], sourced to those sections.

**Container and Bound are independent.** A Container's hold does not require a Bound: a Container may hold members without limiting a region (a phone contact list). [D] Rung 4: observed in the ordinary cases (§XXVII).

### Bound — 1 base + 1 sub-aspect + 1 mode

| Item | Type / Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Separating** | Base Defines interior vs. exterior | [D] Rung 5 | LOW |
| **Enclosing** | Sub-aspect of Separating Holds a region (interior emphasized) | [S] Rung 2 | LOW |
| **Soft** | Mode Permits overflow at cost | [D] Rung 4 | LOW |

Separating (base): the fundamental operation of a bound. From topology: a point is on the boundary if every neighborhood contains both an interior and an exterior point.

Enclosing (sub-aspect): not a separate mode. An enclosing bound is a separating bound — the region it encloses is separated from its exterior. The two are aspects of the same operation. This was a collapse from a sibling mode in an earlier version of the grammar.

Soft (mode): a bound that permits overflow at cost. From superposition (Anthropic, "Toy Models of Superposition," 2022) — features pack into more directions than dimensions, exceeding the hard limit at the cost of interference. Soft bounds appear in operations research (soft constraints), type systems (soft type errors), and elsewhere.

### Connect — 3 dimensions

Rather than flat modes, Connect has three orthogonal dimensions.

| Dimension | Values / Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Type** | Untyped · Typed Whether the connection is between typed nodes | [D] Rung 5 | LOW |
| **Arity** | Binary · N-ary How many elements are connected | [D] Rung 4 | LOW |
| **Cancellation** | Plain · Adjoint Whether the connection cancels | [D] Rung 5 | LOW |

Why 3 dimensions, not 4 modes: the collapse test found that "Untyped, Typed, N-ary, Adjoint" mixed three different axes. Type is about whether connections are between typed or untyped nodes. Arity is about how many elements are joined. Cancellation is about whether the connection produces a composite that cancels. These are three distinct questions. Each Connect instance answers all three.

**Type grounding:** graph theory distinguishes typed graphs (nodes have types, edges are between compatible types) from untyped graphs.

**Arity grounding:** hypergraph categories (Fong & Spivak, An Invitation to Applied Category Theory, 2019 ✓V) establish n-ary connections as the general case.

**Cancellation grounding:** string diagrams (Coecke & Kissinger, Picturing Quantum Processes, 2017 ✓V) — cups and caps produce adjoint cancellation.

### Recurse — Polarity × Mechanism

Recurse has two orthogonal dimensions.

### Polarity dimension

| Mode | Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Reinforcing** | Self-amplifying (positive feedback) | [D] Rung 4 | LOW |
| **Balancing** | Self-correcting (negative feedback) | [D] Rung 4 | LOW |

**Grounded:** Causal Loop Diagrams (Forrester, Industrial Dynamics, 1961). The polarity of a feedback loop is a structural property — reinforcing loops amplify, balancing loops seek equilibrium.

### Mechanism dimension

| Mechanism | Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Direct** | The operation applies to its own output | [D] Rung 4 | LOW |
| **Inductive** | The operation fires because the pattern appeared before | [S] Rung 1 | LOW |

Direct is the standard recursive mechanism — the function calls itself.

Inductive is pattern-based — the operation fires because the same pattern appeared earlier. Grounded in induction heads (Olsson et al., "In-context Learning and Induction Heads," 2022 ✓V). A single paper; the extension to a general Recurse mechanism is the SG's.

Both dimensions are orthogonal. A Recurse can be Reinforcing + Direct (a standard runaway loop) or Reinforcing + Inductive (an induction head amplifying a pattern) or Balancing + Direct (a self-correcting controller) or Balancing + Inductive (a pattern that corrects itself when repeated).

### Recurse scope

**Instance-scoped:** the mode is assigned per system instance. Two systems can both have Recurse as load-bearing while one is Reinforcing and the other is Balancing.

**Mode read-scoped:** the reported mode depends on which read is performed.

- Nominal read: what's possible given the system's structure
- Operational read: what actually happens in practice

The Matrix Construct's Recurse is nominally Reinforcing (the possible depth is unbounded) but operationally Balancing (unloading stops any particular chain).

**Tag:** [D] Rung 4 — directly observed in the Matrix Construct.

### Transform — Base + Type-raising [S-scoped]

| Mode | Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Base** | The standard transform — apply a rule to change something | [D] Rung 4 | LOW |
| **Type-raising** | Changes functional role without changing content | [S] Rung 1 | LOW |

**Scope of Type-raising:** only systems with typed primitives.

**Grounded:** Combinatory Categorial Grammar (Steedman, 1987 ✓V). In CCG, a noun phrase can be raised to a function (NP → S/(S\NP)) — it reverses the role of functor and argument without changing content.

**Why [S]-scoped:** the mechanism is real for linguistic and typed-primitive systems. Whether it generalizes to untyped systems (a rock, an ecosystem) is the SG's extension and requires further testing.

### Primitive Parameter dimension [S]

| Dimension | Values / Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Parameter** | Continuous scalar (default 1.0) Modifies the primitive's behavior | [S] Rung 1 | LOW |

**Grounded:** ZX-Calculus (Coecke & Duncan, "Interacting Quantum Observables," 2008 ✓V). Every spider carries a phase α ∈ (-π, π]. The phase is a continuous numeric parameter that modifies the spider's behavior.

Why [S] Rung 1: single source. The extension from ZX-Calculus spider phases to a general primitive dimension across the SG is not directly from the source.

**What a Parameter would be:** a value attached to a primitive instance that modifies its behavior continuously. A Recurse with Parameter = 0.3 is a weak Recurse; with Parameter = 3.0 is a strong one. The Parameter is not a mode (categorical) or a face (qualitative) — it's a scalar.

---

## V. RISK PRIMITIVES — 6 PAIRED + 1 UNIVERSAL

### Paired risks

Six risks, each paired with one plan primitive.

| Risk | Pairs with / Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Unrated** | Container A node exists without a value. UNRATED ≠ SAFE | [D] Rung 4 | LOW |
| **Unfalsifiable** | Transform A claim cannot be tested | [D] Rung 4 | LOW |
| **Exempt** | Bound A node is excluded from the framework's own audit scope | [D] Rung 4 | LOW |
| **Coupled** | Connect A node's failure propagates with measurable strength | [D] Rung 4 | LOW |
| **Open** | Recurse A specific outcome is not assumed | [D] Rung 4 | LOW |
| **Desynchronization** | Synchronization Processes drift out of alignment | [D] Rung 4 | LOW |

**Grounded:** Four Laws of Recursive Risk (the author's own framework); Rumsfeld (unknown unknowns); Taleb (The Black Swan, 2007); Perrow (Normal Accidents, 1984 ✓V).

**Tag on the pairing:** [S] Rung 2 — the specific 1:1 mapping (Unrated pairs with Container, etc.) is the SG's design choice. Alternative pairings are conceivable (Container might pair with a different risk). The pairing holds for the systems tested but is not derived from source.

Why six paired risks, not more or fewer: the six arose from the Four Laws framework plus the analysis of Rumsfeld, Taleb, and Perrow. The pairing reflects the structural correspondence between each primitive's operation and its characteristic failure mode.

### Universal risk — Misapplied

| Universal risk | Faces / Applies to | Tag | SDR |
|:---|:---|:---:|:---:|
| **Misapplied** | Faces: Mis-categorized · Mis-transformed · Mis-bounded · Mis-connected · Mis-recursed · Mis-synced. Applies to all 6 plan primitives | [D] Rung 4 | LOW |

**Structural position:** a standalone risk axis parallel to Rate and Cost. The Misapplied risk is not paired with one primitive; it applies to all six.

**The matrix structure:** the specific risk matrix is a diagonal (6 paired cells) + universal column (6 Misapplied cells) = 12 populated cells, displayed as 6×7. Cells outside the diagonal and the Misapplied column are empty by structure — a specific risk applies only to its paired primitive; Misapplied applies to all six.

Tag on the 6 faces: [S] Rung 2 — each face is the same structure ("operation fired, output wrong") with different content per primitive. The content varies; the structure is identical.

Why Misapplied is a universal axis, not a 7th paired risk: the collapse test showed that Misapplied's content changes per primitive (mis-categorized vs. wrong transform vs. wrong bound) but its underlying structure is identical. It's not content-tied to one primitive like the paired risks are. It's inflectional rather than derivational.

### Risk state

| State | Definition | Tag |
|:---|:---|:---:|
| **Live** | Currently active in this read | [D] Rung 4 |
| **Dormant** | Not active in this read | [D] Rung 4 |

Every risk has a state during any given read. Which risks are live is part of the read output. The generation-ship read had five live risks; the honeybee read had two.

---

## VI. STANDALONE AXES — 3

Three independent dimensions that modulate the plan and risk layers.

### Rate — 3 faces

| Face | Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Ratio** | In what proportion (etymological root: Latin rata) | [D] Rung 5 | LOW |
| **Fluxion** | The derivative of a quantity (Newton) | [D] Rung 5 | LOW |
| **Frequency** | How often | [D] Rung 4 | LOW |

**Grounded:** Heraclitus (change is real); Aristotle (Physics III–IV, time as measure of change); Oresme (14c, first graphs of velocity vs. time); Newton (fluxions); Leibniz (dy/dx).

Why 3 faces, not 5: the collapse test reduced Rate's original 5 faces (Ratio, Fluxion, Flow, Frequency, Throughput). Flow and Throughput reduced to Rate itself (they were measured by Rate, not kinds of Rate). Fluxion is a specific kind of Ratio (the ratio of change). The 3 remaining are the independent kinds.

**Risk face:** Degradation.

**Rate as sole primary.** Rate can be the only load-bearing element of a system when no other primitive is present (the stopwatch, §XXVII row 25). [R] Rung 3.

### Cost — 4 faces

| Face | Definition / Grounding | Tag | SDR |
|:---|:---|:---:|:---:|
| **Absolute** | What must be paid Base economic sense | [D] Rung 5 | LOW |
| **Opportunity** | What must be foregone Wieser (1914 ✓V); Bastiat (1850 ✓V) | [D] Rung 5 | LOW |
| **Transaction** | What coordination requires Coase (1937); Williamson (1975) | [D] Rung 5 | LOW |
| **Attention** | What cognition requires Simon (1971) | [D] Rung 5 | LOW |

**Grounded:** four independent traditions, each establishing a distinct kind of cost.

**Risk face:** Expensive.

### Depth — 2 dimensions

### Magnitude dimension

| Value | Definition | Tag |
|:---|:---|:---:|
| **Shallow** | Few levels | [D] Rung 4 |
| **Deep** | Many levels | [D] Rung 4 |

### Constraint dimension

| Value | Definition | Tag |
|:---|:---|:---:|
| **Bounded** | Limited depth | [D] Rung 4 |
| **Unbounded** | Unlimited depth | [D] Rung 4 |

**Grounded:** Kleene (recursion depth); circuit depth (complexity theory); Craik & Lockhart (levels of processing, 1972 ✓V).

Why 2 dimensions, not 4 faces: the collapse test found that Shallow/Deep and Bounded/Unbounded are orthogonal. A shallow-but-unbounded system (wide but not nested) and a deep-but-bounded system (finite but deeply nested) are both possible. The four apparent faces reduce to two dimensions with two values each.

**Constraint on mode:** Required · Optional. Some systems are structurally required to be a specific mode — a generation ship must be Simultaneous Depth. [D] Rung 4.

**Risk face:** Wrong Depth (Too Shallow · Too Deep).

---

## VII. FORMULA ARGUMENTS — 3

Three arguments to the read formula.

| Argument | Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Target_1** | What the read aims at (first-order) | [D] Rung 5 | LOW |
| **Target_2** | What the comparison aims at (second-order) | [D] Rung 5 | LOW |
| **Order** | Approximation level of the read (1, 2, 3, 4) | [D] Rung 5 | LOW |

**Grounded:** Descartes (La Géométrie, 1637 — the read-aim relationship: any curve is determined by an equation, and the equation is what the read aims at); Feynman (perturbation order — the read can be at order 1, 2, 3, etc.).

**Why these are arguments, not primitives:** they don't describe operations. They describe what a read is aimed at and at what precision. Without Target_1, the read is undefined ("read the system for what?"). Without Order, the read has no precision level.

**The formula:** Read(System, Target_1, Order, Read_target), as written out in §XXIV. Target_2 enters only through Comparison (§IX).

---

## VIII. READ KINDS — 2 (PROCEDURAL LAYER)

Two kinds of reads.

| Kind | Direction / What it does / Output | Tag | SDR |
|:---|:---|:---:|:---:|
| **Working Read** | Horizontal Reads the system's primitives, axes, modes The markers | [D] Rung 4 | LOW |
| **Comparison Second-order** | Compares two working reads Judgment | [D] Rung 4 | LOW |

Why 2 kinds, not 3: the collapse test found that Foundation Read is a mode of Working Read (Read target = Foundation), not a distinct kind. Working Read is horizontal (across markers); the Foundation Read is the same operation aimed at the foundation layer instead of the system's own structure. Different target, same kind.

### Working Read parameter

| Parameter | Values / Definition | Tag |
|:---|:---|:---:|
| **Read target** | System · Foundation What the read aims at | [D] Rung 4 |

Why a parameter, not a separate kind: the read operation is identical. Both place markers and produce output. The only difference is what's being marked — the system's own structure vs. its foundation.

### Foundation anchors — 5

When Read target = Foundation, the read produces a primary anchor and optional secondary anchors.

| Anchor | Definition / Example | Tag | SDR |
|:---|:---|:---:|:---:|
| **Substance** | Material continuity is preserved Kintsugi (the same fragments, always) | [D] Rung 4 | LOW |
| **Identity** | Formal self-sameness is preserved A corporation (the legal person persists through change) | [D] Rung 4 | LOW |
| **History** | Accumulated trajectory is preserved Generation ship (every atom replaced, the trajectory persists) | [D] Rung 4 | LOW |
| **Relation** | Pattern of connections is preserved Interpretability field (the relational structure persists across models) | [D] Rung 4 | LOW |
| **Possibility** | The space of what could be is preserved A potential, an unrealized idea | [S] Rung 1 | LOW |

Direction reduces to Relation. The linear representation hypothesis (Park et al., "The Linear Representation Hypothesis and the Geometry of Large Language Models," 2023) preserves directions, but a direction is a relational structure. Direction is a kind of Relation, not a distinct anchor. [R] Rung 3.

---

## X. MODIFIER — REGISTER, 5 MODES

Register is a modifier — the felt quality of a state.

| Mode | Definition / Parameters / Example | Tag | SDR |
|:---|:---|:---:|:---:|
| **Intrinsic** | The quality belongs to the object — Kintsugi (wabi-sabi) | [D] Rung 4 | LOW |
| **Projected** | An agent projects it onto a non-agent Coordination ∈ {Coordinated, Distributed} Bunraku (coordinated by three operators); Nuclear triad (distributed across all observers) | [D] Rung 4 | LOW |
| **Detectable** | The quality is in the current state — Honeybee (colony reads as warm/busy or cold/disordered) | [D] Rung 4 | LOW |
| **Emergent** | The quality arises from the whole Mechanism ∈ {Trajectory, Structural} Whale fall (Trajectory — "life after death"); DNA (Structural — "unintentional elegance") | [D] Rung 4 | LOW |
| **Necessity** | The quality is forced by the structure — Halting proof ("inevitability") | [S] Rung 1 | LOW |

Necessity is [S] Rung 1: the modal-logic concept is grounded (Kripke), but the specific application to Register as a felt quality of mathematical proof is the SG's framing. Nagel and Chalmers support the irreducibility of felt quality, but not the specific mode.

**Mode co-activity applies:** Register sub-modes can be co-active (the alphabet self-read activates both Emergent sub-modes simultaneously).

### Register failure — Ungrounded

| Sub-mode | Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Fabricated** | Claim of confidence without supporting state | [D] Rung 4 | LOW |
| **Inverted** | Claim of doubt where evidence exists | [D] Rung 4 | LOW |
| **Flattened** | Absence of any felt quality at all | [D] Rung 4 | LOW |

**Grounded:** VELA epistemic veil (screen0_rules.yaml, epistemic_veil.patterns.ungrounded). The VELA system checks for five patterns of ungrounded assertion — all five are instances of Ungrounded.

---

## XI. PRINCIPLES — 2

Two principles that apply across every state.

| Principle | Definition | Tag | SDR |
|:---|:---|:---:|:---:|
| **Register** | The felt quality across every state | [D] Rung 4 | LOW |
| **Conservation** | What survives every Transform (Noether 1918 ✓V) | [D] Rung 4 | LOW |

Register (principle): every state has a felt quality, or has its failure (Ungrounded). The principle is that the modifier applies to all states.

Conservation (principle): every Transform has something that survives it. Noether's theorem (1918 ✓V) establishes that every continuous symmetry has a corresponding conservation law. The SG's use is a generalization — Conservation is what survives any Transform, not just continuous-symmetry ones. [D] Rung 4 — the grounding is Noether, but the generalization is the SG's.

---

## XX. SYSTEM-LEVEL PROPERTIES — 6

Six properties of the SG as a system, not properties of any given read.

#### 1. Adoption Cost

| Field | Value |
|:---|:---|
| **Definition** | The fixed cost of learning the SG |
| **Tag** | [S] Rung 1 |
| **SDR** | LOW |

**Structural role:** the SG has approximately 168 counted structural elements (the §XXIII count column summed row by row, composite rows by their components). [R] Rung 3 for the count; [S] Rung 1 for the cost claim. The cognitive cost of learning it is high. Whether the SG's read value justifies the learning cost is untested.

#### 2. Foundation

| Field | Value |
|:---|:---|
| **Definition** | The precondition |
| **Tag** | [S] Rung 1 |
| **SDR** | LOW |

**Structural role:** the foundation cascade (Existence · Logic · Possibility → Substance · Identity → Persistence · Difference → History · Relation) is the precondition for the formula. It's not a term inside the formula.

#### 3. Alphabet Membership

| Field | Value |
|:---|:---|
| **Definition** | Membership in the composing-grammar family (29 systems) |
| **Tag** | [S] Rung 2 |
| **SDR** | LOW |

**Structural role:** the SG is a member of a family of 29 formal graphical calculi. Whether the SG is a new member or a sub-variant of an existing one is the SG's own classification.

Why [S] Rung 2: a classification choice over a grounded set (the 29 systems listed in Section XXVI), with its alternative stateable (sub-variant of an existing member).

#### 4. Name Adequacy

| Field | Value |
|:---|:---|
| **Definition** | Whether the name matches the structure |
| **Grounding** | Saussure (Cours de linguistique générale, 1916 ✓V); Kripke (Naming and Necessity, 1980); Frege (sense vs. reference) |
| **Tag** | [D] Rung 5 |
| **SDR** | LOW |

**Structural role:** "Alphabet" was a pars pro toto (Greek ἀλφάβητος, alpha + beta) that named the first two items, not the structure. "Structural Grammar" is the correct name — a formal grammar describing structural reads.

#### 5. Readable Scope

| Field | Value |
|:---|:---|
| **Definition** | The class of systems the grammar can read |
| **Tag** | [S] Rung 2 |
| **SDR** | LOW |

**Structural role:** the SG has a domain — the class of systems it can read. The domain is determined by three conditions.

Why [S] Rung 2: a design choice over three stated conditions, each with a named unreadable instance from a different domain (Absolute Nothing, Paraconsistent logic, Pure continuous flux).

**Readable Scope values:**

| Value | Definition |
|:---|:---|
| **Fully-readable** | Passes all three conditions |
| **Partially-readable** | All three conditions hold for a proper part of the system, not the whole; the remainder is declared unread |
| **Unreadable** | At least one condition fails for the system as a whole |

**Conditions for readability:**

| Condition | Requirement |
|:---|:---|
| **Substrate-requiring** | The system must have a definable substrate |
| **State-definable** | The system must have a definable state at time t |
| **Marker-separable** | The system's structure must be decomposable into discrete markers |

**Unread systems — sub-declaration:**

| Class | Reason | Example |
|:---|:---|:---|
| **No-substrate** | Fails substrate-requiring | Absolute Nothing |
| **No-state** | Fails state-definable | Paraconsistent logic |
| **No-markers** | Fails marker-separable | Pure continuous flux |

**Disjoint values.** The three values are disjoint: a system meets all three conditions for the whole (Fully-readable), meets them for a proper part only (Partially-readable), or fails at least one for the whole (Unreadable). Each of the three named unread examples fails exactly one condition.

**Contentless structure.** A system that is only its own bound (the gap between two written words) has no definable state of its own: its structure is its effect on the adjacent systems, and those are readable. It is classed Unreadable, class No-state, and its Bound is described in the reads of the systems it separates. The SG adds no marker for effect on surroundings and no pure-bound parameter. The alternative, an effect-on-surroundings marker, would bring about 15 delimiter systems (spaces, rests, punctuation, thresholds, borders) into range; it is recorded in §XXIX. [S] Rung 2: a design choice with a named alternative.

**Category-readable versus Instance-readable.**

| Value | Definition |
|:---|:---|
| **Instance-readable** | The SG can read specific systems of this kind |
| **Category-readable** | The SG can read the class itself, producing a union profile over its instances |
| **Both** | The SG can do either |
| **Neither** | The class cannot be read at either level |

A class can be Instance-readable but not Category-readable (if instances share no structural shape) or the reverse. The two are independent. [S] Rung 2: the partition is a design choice over three stated conditions. Category is a sub-parameter of the read target (§XXV marker 15), not a third Read target value.

#### 6. Evidentiary Density Standard

| Field | Value |
|:---|:---|
| **Definition** | The threshold for adding a new element to the SG |
| **Grounding** | ADVERSARIA Session 10 ruling |
| **Tag** | [D] Rung 4 |
| **SDR** | MEDIUM |

**Structural role:** the SG's rule for how many independent instances are needed before adding a new element.

**The standard:**

| Element type | Minimum instances required |
|:---|:---|
| **New primitive** | 5+ independent instances across domains |
| **New mode** | 3+ instances, plus pass collapse test |
| **New property** | 3+ instances |
| **New composition rule** | 3+ instances |
| **New derived read** | 2+ instances |
| **New system-level property** | 2+ instances |
| **New parameter, sub-mode or sub-type on an existing element** (working row) | 3+ instances plus the Collapse Test (the "new mode" row) |
| **New Named Composition** (working row) | 3+ instances (the "composition rule" row) |
| **New cluster** (working row) | 3+ members |

**The witness standard:** an instance counts as independent only if it comes from a different domain or a different tradition. Two instances within the same domain are not independent.

**Working rows.** The standard's three working rows (parameters and sub-modes, Named Compositions, clusters) borrow the nearest existing minimum; they are a design choice [S] Rung 2 and apply to any future admission. **Freeze rule:** under v1.0 nothing is admitted. An item that meets the minimums is queued for the next version (§XXIX); admission requires a version bump and the Collapse Test.

**Why load-bearing:** without a density standard, additions are ad hoc. With one, the SG can refuse to add things that don't meet the bar. For example, the SG declined "Iatrogenic Corruption" because there was only one instance.

---

## XXIII. COUNTS

| Layer | Count |
|:---|:---|
| **Bedrock** | 3 |
| **Foundation layers** | 4 |
| **Substrate axioms** | 2 |
| **Substrate properties** | 5 |
| **Substrate base types** | 4 |
| **Substrate sub-types** | 3 |
| **Relation modes** | 2 base + 1 compound + 1 parameter |
| **Agency modes** | 6 |
| **Self-referential sub-modes** | 2 |
| **Agency faces** | 5 |
| **Face groups** | 2 |
| **Face states** | 2 |
| **Observation modes** | 2 |
| **Utility modes** | 1 base + 2 sub-modes |
| **Plan primitives** | 6 |
| **Bound modes** | 1 base + 1 sub-aspect + 1 mode |
| **Connect dimensions** | 3 |
| **Recurse dimensions** | 2 |
| **Paired risks** | 6 |
| **Universal risks** | 1 |
| **Standalone axes** | 3 |
| **Rate faces** | 3 |
| **Cost faces** | 4 |
| **Depth dimensions** | 2 |
| **Depth constraint** | 1 |
| **Formula arguments** | 3 |
| **Read kinds** | 2 |
| **Foundation anchors** | 5 |
| **Second-order members** | 2 (Comparison + Isomorphic Cluster) |
| **Register modes** | 5 |
| **Register parameters** | 2 |
| **Principles** | 2 |
| **Recovery states** | 6 |
| **Composition rules** | 8 (5 settled + 3 scoped) |
| **Named compositions** | 5 |
| **Read-rule properties** | 16 |
| **Read-rule tags** | 3 |
| **Read-rule derived reads** | 4 |
| **Matrix operations** | 1 |
| **Structural limits** | 1 |
| **Structural relationships** | 2 |
| **System-level properties** | 6 |
| **Test protocols** | 7 |
| **Epistemic mechanisms** | 7 |
| **Tag system** | 5 tags + 6 sub-rungs |
| **Working primitives** | 18 |

---

## XXIV. THE FORMULA

**System-level properties (about the Structural Grammar itself):**

```text
  Adoption Cost · Foundation (precondition) · Alphabet Membership
  · Name Adequacy · Readable Scope · Evidentiary Density Standard
```

**Foundation (precondition) [S]:**

```text
  Existence · Logic · Possibility
  → Substance · Identity
  → Persistence · Difference
```

**Working Read (horizontal, with Read target parameter):**

```text
  Read(System{substrate count, temporal position, shape, type},
       Target_1, Order, Read_target) = ⟨
    Plan{6} ⊗ Rate{3} ⊗ Cost{4} ⊗ Depth{2 dims},
    Risk{6+1} ⊗ Rate{3} ⊗ Cost{4} ⊗ Depth{2 dims}
  ⟩
  over Substrate{
    2 axioms, states: Present/Absent per axiom,
    Relation modes: Symmetric / Directed
      (Adjoint Pairing is a compound;
       Dominance is a parameter),
    properties: Count{Single/Plural},
                Temporal{Present/Historical/Simultaneous},
                Shape{Flat/Manifold/Fractal/Unstructured},
                Type{4 base + 3 sub-types}
  }
  evaluated by Agency{
    6 modes,
    Self-referential{2 sub-modes},
    5 faces (Present/Absent),
    2 face groups,
    face modes{Observation: Passive/Active;
               Utility: Normal + 2 sub-modes}
  }
  modulated by Register{
    5 modes,
    parameters: Coordination, Emergence mechanism
  }
  conserved by Conservation
  scoped by Target_1
  read-modally{Complementary, Tensioned}
  terminating at fixed point (read-scoped)
  checked for anti-hegemonic sourcing
  tagged with {D · R · S · ? · M} + sub-rungs
  sourced with deception risk rating
  produces Gap Map at close
```

**Read target parameter:**

```text
  System → reads the system's own structure
  Foundation → descends to the foundation layer
```

**Foundation Read (Read_target = Foundation):**

```text
  Anchors: Substance · Identity · History · Relation · Possibility
  Primary anchor + secondary anchors declared
  Direction reduces to Relation
```

**Second-order layer:**

```text
  Comparison — judgment (Greimas square + fifth-position limit)
  Isomorphic Cluster — cross-domain function clustering
```

**Primitive mode layers:**

```text
  Bound: Separating(base) + Enclosing(sub) + Soft(mode)
  Connect: Type × Arity × Cancellation
  Recurse: Polarity{Reinforcing, Balancing}
            × Mechanism{Direct, Inductive}
  Relation: Symmetric · Directed
```

**Primitive parameter:**

```text
  Parameter: continuous scalar
```

**Named compositions:**

```text
  Stateful system · Second-order History · Circuit · Feature · Justification Chain
```

**Structural relationships:**

```text
  Supersession · Isomorphic Cluster
```

**Composition rules (8):**

```text
  Internal: Fusion · Vacuous-recursion-removal · N-ary-Connect
            · Contraction
            · Function Composition [S-scoped]
            · Adjoining [S-scoped]
            · Unification [S-scoped]
  External: Diagonalization (5× confirmed)
```

**Read-rule properties (16):**

```text
  Determinacy · Nesting-as-scope (with Endoporeutic mode)
  · Coherence · Target-scope · Behavioral-properties
  · Parallel-walk · Gray-code-adjacency
  · Process-algebraic-semantics
  · Token-presence{Existential, Universal}
  · Multi-modal-read{Complementary, Tensioned}
  · Local-rewriting · Fixed-point-termination (read-scoped)
  · Read-rule-versioning · Preservation-declaration
  · Assertion-Surface{Factual status × Commitment level}
  · Anti-Hegemonic-Check
```

**Assertion Surface values:**

```text
  Factual status: Assertive · Hypothetical · Counterfactual · Fictional
  Commitment level: Asserted · Speculative · Presumed
```

**Read-rule tags:**

```text
  Reversible / Irreversible
  Live / Dormant (on each risk)
  Present / Absent (on each Agency face)
```

**Read-rule derived reads (4):**

```text
  Primary element · Coherence ratio
  · Self-consuming → Reinforcing tendency
  · Gap Map {known, inferred, unknown}
```

**Epistemic mechanisms (7):**

```text
  Gap Map (also a derived read) · Evidence Rungs · Source Deception Risk
  · Retraction Protocol · Evidentiary Density Standard
  · Mechanism-match Check · Invariant-Testing
```

**Mode co-activity:**

```text
  Applies to all mode/sub-mode layers (Agency, face-modes,
  Utility, Register)
```

**Scope declarations:**

```text
  Recurse modes — instance-scoped; mode read-scope (Nominal / Operational)
  Fixed-point termination — read-scoped
  Substrate axioms — state (Present / Absent)
  Depth mode — constraint (Required / Optional)
  Relation Dominance — parameter on Directed
  Transform Type-raising — scoped to typed-primitive systems
  Composition rules (Function Composition, Adjoining,
    Unification) — scoped
  Readable Scope — declared per system
  Anti-Hegemonic Check — applies to all reads
```

  
───

---

## XXV. THE READ RULES

**Required markers (all must be placed):**

1. Target_1 — what the read aims at
2. System — substrate count; temporal position; shape; type
3. Substrate axioms — History Present/Absent? Relation Present/Absent? Relation mode?
4. Preservation declaration — what is preserved through substrate change? The output carries the Invariant-Testing verdict and confidence (§XXII Part B, Mechanism 7).
5. Agency — which mode(s)? Co-active count? Sub-mode if Self-referential? Faces Present/Absent? Face groups? Observation mode? Utility mode(s)? Contingent chain length? Observation (reading a substrate the system acts on) is distinguished from Capacity (operating on a parameter the system is given); for pure arithmetic algorithms Observation is Absent and Capacity is Present
6. Plan — for each of 6, name instance or mark absent.
   - If Recurse: declare Polarity (Reinforcing / Balancing) and Mechanism (Direct / Inductive), and scope (Nominal / Operational)
   - If Connect: declare Type, Arity, Cancellation
   - If Bound: declare mode (Separating / Enclosing sub-aspect / Soft)
   - If Transform: declare mode (Base / Type-raising [S])
   - If Synchronization: Absent (could appear in this system, missing) or Not Applicable (outside the system's scope); a deterministic single-threaded algorithm has Synchronization N/A, not Absent
7. Specific risk — for each of 6 plan primitives, name paired risk instance; declare Live / Dormant
8. Universal risk — for each of 6 plan primitives, name Misapplied instance
9. Axes — Rate? Cost? Depth? Declare Depth Magnitude and Constraint; required/optional
10. Register — felt quality? Mode? Parameters? Check for Ungrounded
11. Order — approximation level
12. Cross-check — apply Comparison; declare multi-modal mode
13. Primary element — declare profile: instance | category-union | category-intersection | category-both (§XVI.1)
14. Fixed-point termination — read-scope
15. Read target — System or Foundation; Read_scope — Instance (default) or Category. A Category read reports the union profile of the instances and declares this in the output (§XVI.1); it may be Category-scoped at either target
16. If Read target = Foundation: descend to foundation. Primary anchor. Secondary anchors.
17. Derived reads — coherence ratio; self-consuming→reinforcing; primary element
18. Assertion Surface — Factual status + Commitment level
19. Token presence — Existential / Universal

**Markers 20 to 26:**

20. Anti-Hegemonic Check — declare sourcing axis; check for cross-tradition coverage; declare coverage_type: transmission | independent_discovery | both | none (§XIV.16)
21. Source Deception Risk — for each [D] source, declare LOW / MEDIUM / HIGH
22. Evidence Rungs — for each [D], [R], and [S] claim, declare Rung 5 / 4 / 3 / 2 / 1 / 0
23. Gap Map — produce {known, inferred, unknown, total} at close
24. Mechanism-match Check — verify classification is by mechanism, not vocabulary
25. Supersession check — does this system have a predecessor or successor?
26. Isomorphic Cluster — which cross-domain clusters does this read belong to?

Placement is parallel, not sequential. Coherence holds for walk order; fails across versions.

**Determinacy constraint:** each marker placed in exactly one slot.

**Target scope:** markers belong to a Target.

**Reversibility tag:** each read is tagged Reversible or Irreversible.

**Read-rule versioning:** reads are version-bound.

**Fixed-point termination:** read terminates when no new markers appear.

---

# PART B. EXTENSIONS

*Each extension fires only under its own LOAD WHEN condition. Section numbers are permanent addresses.*

---

> **EXTENSION E1: COMBINATION** · About 30 KB · Addresses: §XII, §XIII
>
> **LOAD WHEN:** Two or more primitives interact in the system; a known composite pattern is suspected (stateful system, circuit, feature, justification chain); or a read needs simplifying (fusion, contraction, diagonalization).
>
> **SKIP WHEN:** The system has a single primitive, or you are only naming what is present.
>
> **NEEDS:** the Core.

## XII. COMPOSITION RULES — 8 (PROCEDURAL LAYER)

Eight rules for how primitives and markers combine. Five are settled; three are scoped.

### Settled — 5

#### 1. Fusion

| Field | Value |
|:---|:---|
| **Definition** | Merges two connected same-type markers into one |
| **Classification** | Internal |
| **Grounding** | ZX-Calculus (Coecke & Duncan, "Interacting Quantum Observables," 2008 ✓V) — connected same-colour spiders fuse into one |
| **Tag** | [D] Rung 5 |
| **SDR** | LOW |
| **Output** | One merged marker, preserving combined content |

**Structural role:** takes two markers of the same type that are connected and produces a single marker whose content is the union. The merged marker maintains all other connections.

**Example:** two Containers that are connected fuse into one Container with combined scope. Two Bounds that are nested fuse into one Bound with combined limit.

#### 2. Vacuous-recursion-removal

| Field | Value |
|:---|:---|
| **Definition** | Removes a recursion that adds no information |
| **Classification** | Internal |
| **Grounding** | ZX-Calculus self-loop rule; Peirce's Existential Graphs — "two nested cuts with nothing between them may be erased" |
| **Tag** | [D] Rung 5 |
| **SDR** | LOW |
| **Output** | The recursion is removed; the underlying structure remains |

**Structural role:** a Recurse that adds no information is removable. The recursion is vacuous — it looks like a recursion but produces no new structure.

**Example:** a pseudogene is a vacuous recursion — it looks like a gene but produces nothing. A waggle dance that recruits no one is vacuous.

#### 3. N-ary-Connect

| Field | Value |
|:---|:---|
| **Definition** | Connects N compatible elements |
| **Classification** | Internal |
| **Grounding** | Hypergraph categories (Fong & Spivak, An Invitation to Applied Category Theory, 2019 ✓V) — spiders connect any set of ports |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |
| **Output** | A single connection joining N elements |

**Structural role:** the general form of Connect. Fusion is the n=2 same-type case; N-ary-Connect generalizes to any number of elements.

**Distinct from Fusion:** Fusion produces one merged object from two. N-ary-Connect produces a linked set from N distinct objects. Different outputs.

#### 4. Contraction

| Field | Value |
|:---|:---|
| **Definition** | Joining reduces shared dimensions into one object |
| **Classification** | Internal |
| **Grounding** | Tensor network diagrams (Penrose, "Applications of Negative Dimensional Tensors," 1971) — contraction removes shared indices |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |
| **Output** | A single object with the shared dimension removed |

**Structural role:** when two objects share a dimension, contraction reduces them to one object with that dimension eliminated. Distinct from Fusion (which merges same-type markers) — Contraction operates on the dimensions of objects, not the markers.

**Example:** trophallaxis (food sharing) in a honeybee colony contracts two bees' food states into one. Attention contraction (query-key-value merges into output) contracts three matrices into one.

#### 5. Diagonalization

| Field | Value |
|:---|:---|
| **Definition** | Constructs an element that escapes its enumeration |
| **Classification** | External |
| **Grounding** | Cantor (1891 ✓V, uncountability of reals); Russell (1901); Gödel (1931 ✓V); Turing (1936 ✓V) |
| **Tag** | [D] Rung 5 |
| **SDR** | LOW |
| **Output** | A new element that cannot be in the original enumeration |

**Structural role:** the only external composition rule. It fires when reading a different system. A self-read uses the four settled internal rules, plus any scoped rule whose scope the system meets; an external read adds Diagonalization.

**Confirmed 5×:**

1. Halting proof — the diagonal witness D escapes the enumeration
2. Autophagy — xenophagy consumes foreign matter not enumerated
3. Counterfactual — reveals an option the imaginer hadn't enumerated
4. Matrix Construct — Neo escapes the enumeration of what the Construct permits
5. Generation ship — the 500-year civilization escapes the founders' enumeration

**Why External:** the diagonal move requires reading a different system than the one being read. Self-reads don't produce diagonalization; they read forward only.

### Scoped — 3

Three rules fire only in systems with specific structural features.

#### 6. Function Composition

| Field | Value |
|:---|:---|
| **Definition** | Merges two functions into a composite function |
| **Classification** | Internal |
| **Scope** | Systems with composable operations |
| **Grounding** | Combinatory Categorial Grammar (Steedman, 1987 ✓V) |
| **Tag** | [S] Rung 1 — single source, below the 3+ instances the density standard asks of a composition rule; scope is the SG's |
| **SDR** | LOW |

**Structural role:** two operations that compose (output of one is input of another) can be merged into a single composite operation. In CCG, (S\NP)/NP · NP → S\NP.

**Why scoped:** requires operations with defined composition. A rock doesn't have composable operations; a language does.

#### 7. Adjoining

| Field | Value |
|:---|:---|
| **Definition** | Embeds a structure inside another structure |
| **Classification** | Internal |
| **Scope** | Tree-structured systems |
| **Grounding** | Tree Adjoining Grammar (Joshi, Levy & Takahashi, 1975 ✓V) |
| **Tag** | [S] Rung 1 — single source, below the 3+ instances the density standard asks of a composition rule; scope is the SG's |
| **SDR** | LOW |

**Structural role:** an auxiliary tree is inserted at a node in another tree, with the foot node expanding into the original node's subtree. This is distinct from substitution (which replaces a leaf).

**Why scoped:** requires tree-structured systems. Flat systems don't have nodes to adjoin at.

#### 8. Unification

| Field | Value |
|:---|:---|
| **Definition** | Merges partial structures by finding a compatible completion |
| **Classification** | Internal |
| **Scope** | Constraint-based systems |
| **Grounding** | HPSG (Pollard & Sag, Information-Based Syntax and Semantics, 1987) |
| **Tag** | [S] Rung 1 — single source, below the 3+ instances the density standard asks of a composition rule; scope is the SG's |
| **SDR** | LOW |

**Structural role:** two feature structures can unify if their values are compatible at every level. Unification allows partial specifications — a feature can be unspecified and get its value from unification. Distinct from Fusion (which merges fully-specified structures).

**Why scoped:** requires systems with partial specifications and constraints. Fully-determined systems don't have anything to unify.

### Internal vs. External

Internal rules fire in any read where their structure is present. The four settled ones (Fusion, Vacuous-recursion-removal, N-ary-Connect, Contraction) fire in every read. The three scoped ones (Function Composition, Adjoining, Unification) fire only where their scope is met.

External rules require reading a different system — only Diagonalization.

**The structural point:** a self-read uses the four settled internal rules, plus any scoped rule whose scope the system meets (4 to 7 of 8). An external read can use all 8. Whether the SG's own self-read meets the scope of the three scoped rules is not recorded [?] Rung 0. The Diagonalization rule is what distinguishes external reads from self-reads.

## XIII. NAMED COMPOSITIONS — 5 (PROCEDURAL LAYER)

Five specific combinations of primitives that produce recognizable structural objects.

#### 1. Stateful system

| Field | Value |
|:---|:---|
| **Members** | Bound + Sync + Connect |
| **Definition** | A system with state, timing, and connection |
| **Grounding** | Harel, "Statecharts: A Visual Formalism for Complex Systems," 1987 ✓V |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |

**Structural role:** when Bound, Sync, and Connect operate together on a state structure, the result is a "stateful system" — a system whose state is bounded, whose timing is synchronized, and whose parts are connected. This is what Harel formalized as Statecharts.

**Example:** a cellular automaton is a stateful system (bounded cells, synchronized ticks, connected neighbors).

#### 2. Second-order History

| Field | Value |
|:---|:---|
| **Members** | Transform + History |
| **Definition** | History transformed into an alternative History |
| **Grounding** | Counterfactual simulation read |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |

**Structural role:** when Transform is applied to History (the substrate axiom), the result is a second-order History — History transformed into an alternative History. The system operates on the trajectory, not on the object.

**Example:** counterfactual simulation — the substrate is the past event (History), and the system produces an alternative past (a Transform of History).

#### 3. Circuit

| Field | Value |
|:---|:---|
| **Members** | Connect + Transform + function role |
| **Definition** | A subgraph that performs a function |
| **Grounding** | Olsson et al., "In-context Learning and Induction Heads," 2022 ✓V |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |

**Structural role:** a circuit is a subgraph of the network that performs a specific function. It's composed of nodes (attention heads, MLPs, or neurons) and edges (information flow). The functional role is the third element — the circuit exists to do something.

**Example:** induction heads are a two-head circuit that performs pattern completion.

#### 4. Feature

| Field | Value |
|:---|:---|
| **Members** | Container + Relation |
| **Definition** | A direction (Relation) holding a concept (Container) |
| **Grounding** | Park et al., "The Linear Representation Hypothesis and the Geometry of Large Language Models," 2023 |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |

**Structural role:** a feature is a direction in activation space that corresponds to a concept. The direction holds the concept (Container function); the direction relates to other directions (Relation function). A feature is not a single neuron — it's a direction that can be spread across many neurons (superposition).

**Example:** the "gender direction" in word embeddings is a feature — a Relation (direction) that holds a Container (the gender concept).

#### 5. Justification Chain

| Field | Value |
|:---|:---|
| **Members** | Recurse (Direct) + Bound + Termination mode |
| **Definition** | A chain of reasoning in which the justification operation applies to its own output, bounded at a stopping point. The relation between the iteration and the bound fixes the chain's shape. |
| **Grounding** | Sextus Empiricus, *Outlines of Pyrrhonism* I.164–177 ✓V; Diogenes Laertius, *Lives of Eminent Philosophers* IX.88 ✓V; Albert, *Traktat über kritische Vernunft*, 1968 ✓V; Fogelin, *Pyrrhonian Reflections on Knowledge and Justification*, 1994 ✓V1 |
| **Tag** | [D] Rung 5 (the Sextus and Diogenes attribution; Albert's coinage) · [D] Rung 4 (Fogelin) · [R] Rung 3 (the decomposition, and exhaustiveness for linear propositional chains) · [R] Rung 2 (the fixed-point reading of the termination modes) · [?] Rung 0 (exhaustiveness beyond that model) |
| **SDR** | LOW for the historical sources; MEDIUM for the 2026 preprint (single source, unrefereed) |
| **Output** | One of three termination modes, declared or silent |

**Position:** the fifth Named Composition, and the first diagnostic one. The four before it describe positive structural objects (state, history, circuit, feature). This one is a tool for inspecting how other chains of reasoning end. (The fifth slot was formerly held by Galois Pair, collapsed in Pass 1; see §XXVIII.)

##### What this is

A Justification Chain is a chain of reasoning in which the justification operation applies to its own output. You have a claim, you ask what justifies it, you get an answer, and you apply the same question to the answer. The chain is bounded at a stopping point, and the relation between the iteration and the bound determines the chain's shape.

Three shapes are possible for a linear chain of propositional justifications. There is no fourth.

- The bound never fires → infinite regress.
- The bound fires without further recursion → arbitrary assertion.
- The bound fires at a node already in the chain → circularity.

This is the ancient skeptic Agrippa's trilemma, recorded by Sextus Empiricus in *Outlines of Pyrrhonism* (the five Agrippan modes are set out at I.164–177) and attributed to Agrippa by Diogenes Laertius (IX.88). It has been known for roughly two thousand years. This entry formalizes it as a Named Composition within the Structural Grammar.

##### Why it is a Named Composition, not a grammar

The collapse test (§XXII, Part A, Test 3, Question 4) asks whether a candidate decomposes into existing primitives (4.1) or requires new structure (4.2). The trilemma's three horns decompose into one operation with three termination relations:

- **The operation:** Recurse (Direct), §IV. The justification question applies to its own output.
- **The bound:** Bound, §IV. The chain has a stopping point. The stop can be Separating (a hard stop) or Soft (permits overflow at cost). A foundational stop is a hard Separating Bound. An arbitrary stop is an undeclared Bound: it exists in practice but nobody declared it.
- **The termination mode:** the relation between Recurse and Bound. Three are possible:

| Termination mode | What happens |
|:---|:---|
| **Bound never fires** | Regress: the operation continues past every candidate stopping point |
| **Bound fires without further recursion** | Arbitrary assertion: the operation stops at a point nothing further justifies |
| **Bound fires at a node already in the chain** | Circularity: the operation returns to a prior point |

**Figure 4. The three termination modes**

```mermaid
flowchart TB
  subgraph A["Infinite regress: the bound never fires"]
    A1["claim"] --> A2["justification"] --> A3["justification"]
    A3 -.-> A4["continues without end"]
  end
  subgraph B["Arbitrary assertion: the bound fires with no further recursion"]
    B1["claim"] --> B2["justification"] --> B3["unjustified stop"]
  end
  subgraph C["Circularity: the bound fires at a node already in the chain"]
    C1["claim"] --> C2["justification"] --> C3["justification"]
    C3 --> C1
  end
```

*Three chains built from the same operation and bound. In regress the chain continues without end. In arbitrary assertion it ends at an unjustified stop. In circularity the last justification returns to the first claim.*

All three are describable in the SG's existing vocabulary. No new primitive, read kind, composition rule, or epistemic mechanism is required. Question 4 returns Compound (4.1 yes, 4.2 no), and the SG files compounds of this kind as Named Compositions, in the same class as Stateful system (Bound + Sync + Connect), Second-order History (Transform + History), Circuit (Connect + Transform + function role), and Feature (Container + Relation).

The test result: the Agrippa trilemma is a Named Composition. Not a grammar, a primitive, or a mode.

**Why it is not a grammar.** A grammar requires its own substrate, agency, plan primitives, risk primitives, standalone axes, read kinds, read-rule properties, composition rules, and epistemic layer. That is what the Structural Grammar is: approximately 168 counted structural elements (the §XXIII count column summed row by row, composite rows by their components). The Agrippa trilemma, plus the three classical responses to it (foundationalism, coherentism, infinitism), plus Toulmin's argument scheme, Wittgenstein's hinge propositions, and Peirce's fallibilism, comes to roughly 20–30 unique elements that overlap heavily. That is enough content for a Named Composition, not for a grammar.

##### The composition formula

```text
Justification Chain = Recurse (Direct) + Bound + Termination mode

where Termination mode ∈ {
    Bound-never-fires        → infinite regress
    Bound-fires-no-recursion → arbitrary assertion
    Bound-fires-in-chain     → circularity
}
```

The composition is deterministic: given a chain of justifications, the termination mode is fixed by where the bound fires, or whether it fires at all. For a linear chain of propositional justifications, no fourth mode is possible, because there is no fourth way for a bounded iterative operation to terminate. Whether the chain model itself is the only way to model warrant is the open question recorded under Grounding.

##### Reading the termination modes as fixed-point relations

The termination mode is not a new dimension. The SG already defines Fixed-point termination (§XIV.12): a process terminates at a fixed point when no new markers appear. Applied to a chain of claims, the three modes are the three ways a chain can relate to a fixed point.

| Termination mode | Fixed-point relation | What happens to new claims |
|:---|:---|:---|
| **Regress** | No fixed point | New claims keep appearing; nothing stops them |
| **Arbitrary assertion** | Fixed point at a new node | The chain stops at a claim that nothing further justifies |
| **Circularity** | Fixed point at a visited node | The chain returns to a claim it has already made, so no new claims appear |

Two consequences follow. First, the Justification Chain needs no vocabulary beyond Recurse (Direct), Bound, and Fixed-point termination: the entry's "Termination mode" is the chain's fixed-point relation. Second, read-scoped termination still holds. A chain may have no fixed point (regress) while a read of that chain does, in the same way that autophagy has no fixed point while the read of autophagy does.

Figure 5 turns the mapping into a two-question test.

**Figure 5. How to read a termination mode**

```mermaid
flowchart TD
  Q1{"Do new claims keep appearing?"}
  Q1 -->|"yes: no fixed point"| R["Regress"]
  Q1 -->|"no: fixed point"| Q2{"Was the stopping node already in the chain?"}
  Q2 -->|"yes: visited node"| C["Circularity"]
  Q2 -->|"no: new node"| A["Arbitrary assertion"]
```

*A decision tree. First question: do new claims keep appearing? If yes, the chain is in regress. If no, ask whether the stopping node was already in the chain: if yes, circularity; if no, arbitrary assertion.*

**Tag:** [R] Rung 2. The SG defines fixed-point termination for reads; applying it to a chain of claims is a scope extension. The mapping itself follows directly from the SG's definition.

##### What this composition reveals

Three findings follow directly from formalizing the trilemma this way.

**First: the trilemma is a theorem of the model, not three distinct phenomena.** There is one operation (Recurse Direct), one Bound, and three possible relations between them. The "trilemma" is the result that these relations are exhaustive for the chain model. There is no fourth option because there is no fourth relation.

**Second: circularity is the only mode where the bound exists but points inward.** In regress, the bound never fires. In arbitrary assertion, the bound fires at something external. In circularity, the bound fires at something the chain has already visited. The three modes differ in where the bound points. The informal statement of the trilemma does not make this clarification.

**Third: every belief system terminates in one of the three modes, and the question is whether the termination is declared or silent.** This is the composition's practical consequence, and it connects the trilemma to the rest of the Structural Grammar.

##### The declared versus silent distinction

Every justification chain terminates. Nothing in the composition changes that. What the composition clarifies is whether the termination is declared.

A **declared stopping point** is one where the chain's terminus is named, inspectable, and acknowledged as a terminus. A foundationalist who says "this is where I stop, because I hold X as a bedrock axiom" has made a declared stop. The stop is arbitrary in the strict sense, since it is not justified further, but it is visible. Anyone can see where the chain ends and ask whether the stopping point is acceptable.

A **silent stopping point** is one where the chain terminates but the termination is not acknowledged. A believer who says "the bridge is safe" without naming why, and who would not recognize the belief as resting on an axiom, has made a silent stop. The stop is just as arbitrary as the declared one, but it is invisible. The chain looks continuous when it is not.

The composition's practical value is that it distinguishes these two cases. It does not resolve the trilemma. No one has, and the SG does not claim to. It makes the termination mode visible, and once visible, the stopping point can be inspected.

**Figure 6. Declared and silent stops**

```mermaid
flowchart TB
  subgraph D["Declared stop"]
    D1["claim"] --> D2["justification"] --> D3["declared axiom, for example ZFC"]
  end
  subgraph S["Silent stop"]
    S1["claim"] --> S2["justification"] --> S3["unexamined assumption"]
    S3 -.->|"loop not acknowledged"| S1
  end
  style D3 stroke-width:3px
  style S3 stroke-dasharray: 5 5
```

*The same chain structure, shown twice. In the declared stop the terminus is named and acknowledged. In the silent stop the chain loops back to its start but the loop is never acknowledged. The difference is visibility, not structure.*

##### The composition in SG terms

- **Substrate:** Informational + Referential. The chain is a structure of claims; it points at justifications outside itself.
- **Agency:** Single + Contingent. Each claim in the chain is an agentive act (a claim made by someone). The chain is contingent: each claim's justification depends on the prior claim. Chain length: 1 to unbounded (unbounded in the regress mode).
- **Primary element:** Recurse (Direct). The operation applies to its own output.
- **Polarity:** instance-scoped. A given chain can be Balancing (the recursion corrects itself and terminates stably) or Reinforcing (the recursion amplifies and spirals), and this varies by instance. The composition does not fix the polarity; it names the structure that determines it.
- **Mechanism:** Direct. Not Inductive.
- **Bound mode:** Separating for a fully declared stop; Soft for a stop that permits overflow at cost. The chain's own declaration decides which applies. A chain that names its bedrock is Separating. A chain that says "we stop here for now" is Soft.
- **Register:** Emergent (Mechanism: Structural). The chain's felt quality emerges from its shape. A declared stop feels grounded and a silent stop feels ungrounded; the register is a function of the structure.

**Risks live:**

- **Open (Recurse):** the termination mode is not fixed by the structure; it is a choice the chain makes.
- **Exempt (Bound):** a silent stop is a Bound excluded from its own chain's audit scope. This is the SG's Exempt risk in its plainest form.
- **Coupled (Connect):** the three modes are coupled; a shift in one affects the others.
- **Unrated (Container):** "declared" versus "silent" is not always clearly marked in natural-language chains.
- **Desynchronization (Sync):** the bound can misfire if the chain's temporal sequence is disrupted.

**Misapplied:** the chain can be mis-recursed (the justification applies to the wrong claim), mis-bounded (the stop is declared at the wrong level), or mis-connected (the chain links claims that are not actually related).

##### The two worked examples

**Example 1: the declared stop.** A mathematician says: "I work in ZFC set theory." Asked to justify this choice, the mathematician says: "ZFC is a standard foundation, widely used, and sufficient for the results I need." Asked to justify that, the mathematician says: "At some point you have to pick a foundation. ZFC is mine, and I've declared it."

The chain terminates. The bound fires at a declared axiom. This is an arbitrary stop, since the mathematician has not proven ZFC is the correct foundation, but it is a declared stop. The chain is honest about where it ends.

**Example 2: the silent stop.** A person says: "The bridge is safe to cross." Asked to justify this, the person says: "People cross it every day." Asked whether other people crossing a bridge proves it is safe, the person says: "Well, obviously it's safe, otherwise they wouldn't cross it."

The chain terminates here, but the termination is silent. The person does not recognize that the belief rests on a circular argument. The chain looks like a justification; it is actually a loop. The silent stop is the same structural failure as the declared one, but it is hidden.

**Figure 7. The two worked examples**

```mermaid
flowchart TB
  subgraph M["The mathematician: declared stop"]
    M1["I work in ZFC"] --> M2["Because it is a standard foundation"] --> M3["Because that is why I chose it"] --> M4["This is my declared axiom"]
  end
  subgraph K["The bridge-crosser: silent stop"]
    K1["The bridge is safe"] --> K2["Because people cross it"] --> K3["Because if it were not safe, they would not cross it"] --> K4["Obviously it is safe"]
    K4 -.->|"unacknowledged loop"| K1
  end
```

*Two four-step chains with the same shape. The mathematician's chain ends at a declared axiom. The bridge-crosser's chain ends at a silent stop that loops back to the original claim.*

##### What the composition does not claim

- It does not resolve the trilemma. Every chain still terminates in one of the three modes. The composition names the modes; it does not eliminate them.
- It does not say all chains are equally bad. A declared stop at a well-motivated bedrock is different from a silent stop at an unexamined assumption. The composition makes the distinction visible; it does not evaluate the specific stop.
- It is not a theory of justification. It is a structural description of how justification chains terminate. Whether ZFC is a good foundation, or the bridge really is safe, is a substantive question the composition does not address.
- It is not new in the informal sense. The Agrippa trilemma is ancient. What is new is its formalization as a Named Composition and the resulting ability to state where chains stop in the SG's own vocabulary.

##### Grounding

**Primary sources:**

- Sextus Empiricus, *Outlines of Pyrrhonism*, I.164–177. The five modes of the "more recent Sceptics," of which three form the trilemma. Primary text; multiple modern translations exist (Loeb, Cambridge, Oxford).
- Diogenes Laertius, *Lives of Eminent Philosophers*, IX.88. Attribution of the modes to Agrippa. Primary text.

**Secondary sources:**

- Hans Albert, *Traktat über kritische Vernunft* (Mohr Siebeck, 1968) ✓V. Coined "Münchhausen trilemma" for the same structure, building on a trilemma Popper used (dogmatism, infinite regress, psychologism).
- Robert J. Fogelin, *Pyrrhonian Reflections on Knowledge and Justification* (Oxford University Press, 1994) ✓V1. Examines Agrippa's Five Modes and argues that recent writings on justification have made no significant progress in answering the problems the modes pose.

**Live debate (open):** Lucas Gage, "Agrippa's Trilemma is a False Trichotomy" (preprint, PhilArchive GAGATI-3; archived 2026-02-27). It argues that the appearance of exhaustiveness depends on assuming warrant must be a propositional relation terminating in truth-correspondence. It is a single, unrefereed source, so the objection is recorded as open, not as established. The composition does not resolve it. Note where the objection lands: it targets the chain model, which is exactly the premise that Recurse (Direct) is the whole operation.

**Tags on this entry:** [D] Rung 5 for the Sextus and Diogenes attribution and for Albert's coinage (each confirmed by more than one independent source). [D] Rung 4 for Fogelin (one publisher abstract, repeated across catalogues). [R] Rung 3 for the SG decomposition: the derivation that the trilemma collapses to Recurse + Bound + Termination mode is a strong inference from the SG primitives with a clearly stateable step. [R] Rung 2 for the fixed-point reading of the termination modes. [?] Rung 0 for exhaustiveness beyond the linear propositional chain model. SDR: LOW for the historical sources, MEDIUM for the 2026 preprint.

##### Relationship to the rest of the SG

The Justification Chain is not referenced by the other Named Compositions. Its primary use is as a diagnostic for how chains of reasoning terminate, which bears directly on the read-rule property Assertion Surface (§XIV.15) and on the epistemic mechanisms in §XXII.

No primitives are added. No existing primitives are modified. The composition is purely additive: it names a structure that was always describable in the SG's vocabulary but had not been named.

**Figure 8. Where the Justification Chain sits**

```mermaid
flowchart TB
  N["XIII Named compositions"] --> N1["Stateful system"]
  N --> N2["Second-order History"]
  N --> N3["Circuit"]
  N --> N4["Feature"]
  N --> N5["Justification Chain"]
  N5 --> M1["Recurse (Direct)"]
  N5 --> M2["Bound"]
  N5 --> M3["Termination mode"]
  M3 --> T1["Regress"]
  M3 --> T2["Arbitrary assertion"]
  M3 --> T3["Circularity"]
  style N5 stroke-width:3px
```

*The Justification Chain is the fifth Named Composition in section XIII. It is built from Recurse (Direct), Bound, and a Termination mode, which takes one of three values.*

##### References

- Albert, H. (1968). ✓V *Traktat über kritische Vernunft*. Tübingen: Mohr Siebeck.
- Diogenes Laertius. *Lives of Eminent Philosophers*, Book IX. Trans. R. D. Hicks. Loeb Classical Library, Harvard University Press, 1925.
- Fogelin, R. J. (1994). ✓V1 *Pyrrhonian Reflections on Knowledge and Justification*. New York: Oxford University Press.
- Gage, L. (2026). ✓V1 Agrippa's Trilemma is a False Trichotomy. Preprint, PhilArchive GAGATI-3 (archived 2026-02-27).
- Sextus Empiricus. *Outlines of Pyrrhonism*. Trans. R. G. Bury. Loeb Classical Library, Harvard University Press, 1933.

---

> **EXTENSION E2: READ CLOSURE** · About 17 KB · Addresses: §XIV, §XV, §XVI, §XVII
>
> **LOAD WHEN:** You are finishing a full read: the derived reads (Primary element, coherence ratio, Gap Map), the read-rule properties a marker cites, the Reversible or Irreversible tag, or the Anti-Hegemonic Check.
>
> **SKIP WHEN:** You are doing a quick read (markers 1 to 19 only).
>
> **NEEDS:** the Core.

## XIV. READ-RULE PROPERTIES — 16 (PROCEDURAL LAYER)

Sixteen well-formedness conditions and properties of a read.

#### 1. Determinacy

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | Every marker placed in exactly one slot |
| **Grounding** | Euler diagrams (1768); Stapleton et al. (2007 ✓V) |
| **Tag** | [D] Rung 5 |
| **SDR** | LOW |

**Structural role:** a valid read must place each marker in exactly one slot. If a marker could belong to multiple slots, the read is undetermined — not wrong, just incomplete.

#### 2. Nesting-as-scope

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | Markers nest; nesting carries scope. Mode: Endoporeutic (read proceeds outside-in) |
| **Grounding** | Peirce, Existential Graphs (1882+) |
| **Tag** | [D] Rung 5 |
| **SDR** | LOW |

**Structural role:** markers can nest, and the nesting carries scope information. Peirce's endoporeutic method: interpretation proceeds from the outermost cut inward.

**Endoporeutic mode:** when scopes nest, the read proceeds outside-in. This is a mode of Nesting-as-scope, not a separate property (collapsed in the second collapse pass).

#### 3. Coherence

| Field | Value |
|:---|:---|
| **Scope** | Walk-order |
| **Definition** | Read is invariant under walk order |
| **Grounding** | Mac Lane, "Natural Associativity and Commutativity," 1963 ✓V |
| **Tag** | [D] Rung 5 |
| **SDR** | LOW |

**Structural role:** any order of markers produces the same read. The grammar's structure removes ambiguity before the read begins.

**Limit:** Coherence holds across walk order; it fails across versions. Two reads of the same nominal system under different rule versions are different reads. This is the Read-rule-versioning property (below).

#### 4. Target-scope

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | Markers belong to a Target; cannot cross without declaration |
| **Grounding** | Descartes (La Géométrie, 1637) |
| **Tag** | [D] Rung 5 |
| **SDR** | LOW |

**Structural role:** markers are scoped to a Target. A marker placed inside one Target cannot cross into another without explicit declaration.

#### 5. Behavioral properties

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | Boundedness · Reversibility · Liveness · Dead states |
| **Grounding** | Petri nets (Murata, 1989 ✓V) |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |

**Structural role:** the read is a process with formal behavioral properties.

| Property | Definition |
|:---|:---|
| **Boundedness** | The read stays within the matrix |
| **Reversibility** | Any read can be undone |
| **Liveness** | Every marker can be placed |
| **Dead states** | Reads that terminate without completing |

**Note:** Reversibility is not universal. Succession (whale fall) and proof steps (halting proof) are monotonic — they can't be reversed. Reversibility is a tag on each read, not a universal property.

#### 6. Parallel-walk

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | Markers are concurrent, not sequential |
| **Grounding** | String diagrams (Hotz, 1970s; Penrose) |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |

**Structural role:** markers can be placed concurrently, not just sequentially. The walk order is a mechanical convenience, not a structural requirement.

**Distinct from Coherence:** Coherence says order doesn't matter; Parallel-walk says markers are concurrent. Different claims.

#### 7. Gray-code-adjacency

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | Matrix layout for structural reasoning |
| **Grounding** | Karnaugh Maps (1953 ✓V) |
| **Tag** | [S] Rung 1 |
| **SDR** | LOW |

**Structural role:** the matrix can be arranged so that structural neighbors are physically adjacent, enabling reasoning by grouping.

**Why [S]:** the mechanism is grounded (Karnaugh), but the application as a general matrix-layout principle for the SG is the operator's extension.

#### 8. Process-algebraic-semantics

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | Read as a CSP process; verifiable |
| **Grounding** | SysML (OMG, 2006); Hoare's CSP (1978 ✓V1) |
| **Tag** | [S] Rung 1 |
| **SDR** | LOW |

**Structural role:** the read can be given process-algebraic semantics — the walk is a CSP process, the markers are events, coherence is a refinement check.

**Why [S]:** the mechanism is grounded (SysML, CSP), but the extension to the SG's reads is analogical.

#### 9. Token-presence

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | Existence shown, not declared. Modes: Existential · Universal |
| **Grounding** | Spider Diagrams (Gil, Howse & Kent, 1999 ✓V); Constraint Diagrams (Kent, 1997 ✓V) |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |

**Structural role:** existence is shown by placing a token, not declared by a statement. Empty regions are declared empty.

**Token presence modes:**

| Mode | Definition |
|:---|:---|
| **Existential** | Individual witness (a specific token) |
| **Universal** | Constraint on all tokens |

#### 10. Multi-modal-read

| Field | Value |
|:---|:---|
| **Scope** | Sub-modes: Complementary · Tensioned |
| **Definition** | Two or more representational modes |
| **Grounding** | Hyperproof (Barwise & Etchemendy, 1994) |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |

**Structural role:** a read can carry multiple representational modes simultaneously.

**Multi-modal modes:**

| Mode | Definition |
|:---|:---|
| **Complementary** | The modes differ but reinforce each other |
| **Tensioned** | The modes differ and conflict |

**Confirmed:** Tensioned multi-modal is confirmed across multiple reads (nuclear triad, DNA, autophagy, counterfactual, Matrix Construct, generation ship).

#### 11. Local-rewriting

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | Finite moves connect equivalent reads |
| **Grounding** | Reidemeister moves (1927) |
| **Tag** | [S] Rung 1 |
| **SDR** | LOW |

**Structural role:** the equivalence of two reads can be captured by a finite set of local moves.

**Why [S]:** the mechanism is grounded (Reidemeister), but the extension to read equivalence is analogical.

#### 12. Fixed-point-termination

| Field | Value |
|:---|:---|
| **Scope** | Read-scoped |
| **Definition** | Read terminates when no new markers appear |
| **Grounding** | The SG's own self-read observation |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |

**Structural role:** the read terminates at a fixed point — when no new markers appear. Read-scoped: the read terminates; the system being read may or may not. Autophagy has no fixed point; the read of autophagy does.

#### 13. Read-rule-versioning

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | Reads are version-bound |
| **Grounding** | The SG's own self-read observation |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |

**Structural role:** the read rules are coupled to the SG. When the SG changes, the rules change. Two reads of the same nominal system under different rule versions are different reads. A read made under an earlier version of the rules is not comparable to a read made under a later version without declaring the version.

#### 14. Preservation-declaration

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | What is preserved through substrate change |
| **Grounding** | Theseus's ship (Plutarch); Wiggins; Parfit; Nozick |
| **Tag** | [D] Rung 5 |
| **SDR** | LOW |

**Structural role:** when the substrate changes, the read declares what's preserved. The anchor can be Substance, Identity, History, Relation, or Possibility.

The declaration is a claim, not a fact. What the read declares is preserved and what the system actually preserves are two different things: the declaration asserts, and the system may or may not satisfy the assertion. Testing the assertion is Invariant-Testing's job (§XXII Part B, Mechanism 7). A read that declares an anchor without access to a trajectory cannot be tested; its anchor is then an untested claim.

**No anchor declarable.** A system classed Unreadable (§XX.5) declares no anchor. The read returns ANCHOR: NONE DECLARABLE, and Invariant-Testing returns UNDETERMINED (untestable). The five anchors listed above are the only values a readable system can declare. [S] Rung 2.

#### 15. Assertion Surface

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | The frame the markers are placed in |
| **Grounding** | Peirce (Sheet of Assertion); Searle (Speech Acts, 1969 ✓V); Austin (How to Do Things with Words; William James Lectures 1955, published 1962 ✓V) |
| **Tag** | [D] Rung 5 |
| **SDR** | LOW |

**Structural role:** the read must declare what frame it's asserted in.

**Assertion Surface — 2 dimensions:**

**Dimension 1 — Factual status:**

| Value | Definition |
|:---|:---|
| **Assertive** | About what is |
| **Hypothetical** | About what would be under conditions |
| **Counterfactual** | About what would have been |
| **Fictional** | About what is within an invented frame |

**Dimension 2 — Commitment level:**

| Value | Definition |
|:---|:---|
| **Asserted** | Claimed as true |
| **Speculative** | Proposed as possible |
| **Presumed** | Assumed for the sake of argument |

**Combination space:** 12.

#### 16. Anti-Hegemonic Check

| Field | Value |
|:---|:---|
| **Scope** | Universal |
| **Definition** | Every read must declare its sourcing axis and check whether sources span more than one tradition |
| **Grounding** | ADVERSARIA P5 — Anti-Hegemonic Check |
| **Tag** | [D] Rung 4 |
| **SDR** | MEDIUM |

**Structural role:** a well-formedness condition on the read. Parallel to Determinacy. It is classified as a read-rule property, not an epistemic mechanism.

The check is generative, not symbolic. ADVERSARIA's own P5 surfaced the finding that most pre-modern non-Western adversarial precedents are documented as customs, not titled offices — a structural fact that would have been invisible without the check.

**The check produces:**

- a declaration of the sourcing axis;
- a check for whether sources span more than one tradition;
- a flag if the read is sourced entirely from one tradition;
- a `coverage_type`, declaring which kind of multi-tradition pass was achieved:

| coverage_type | Meaning |
|:---|:---|
| **transmission** | The concept passed from one tradition to another (Babylonian → Indian → Chinese → Greek → Islamic → European) |
| **independent_discovery** | Two or more traditions arrived at the structure without documented transmission |
| **both** | Transmission is documented for part of the lineage and independent discovery for another part |
| **none** | The read is single-tradition sourced; the flag fires |
| **direct_observation** | The read has no tradition-sourced axis because the structure is observed in the system itself (a paper clip); coverage_type is N/A and the flag does not fire |

**Open questions:** whether transmission and independent discovery should be weighted differently; whether `both` is a meaningful category or a partition artifact (a concept transmitted and independently rediscovered is different from one transmitted along a branch and discovered along another, and the current field does not distinguish these). [D] Rung 4 for the `coverage_type` field; [?] Rung 0 for the open questions.

## XV. READ-RULE TAGS — 3 (PROCEDURAL LAYER)

Three tags applied to specific elements of the read.

| Tag | Applied to | Values | Tag on existence | SDR |
|:---|:---|:---|:---:|:---:|
| **Reversible / Irreversible** | The read | Two values | [D] Rung 4 | LOW |
| **Live / Dormant** | Each risk | Two values | [D] Rung 4 | LOW |
| **Present / Absent** | Each Agency face | Two values | [D] Rung 4 | LOW |

## XVI. READ-RULE DERIVED READS — 4 (PROCEDURAL LAYER)

Four derived reads produced at the close of every read.

#### 1. Primary element

| Field | Value |
|:---|:---|
| **Definition** | Which element (a plan primitive, Agency, or Register) is load-bearing for this system |
| **Tag** | [S] Rung 2 |
| **SDR** | LOW |

**Structural role:** names the element whose absence would collapse the system. Kintsugi → Register. Falconry → Agency. Bunraku → Sync. Whale fall → Bound separating. Halting proof → Recurse. Autophagy → Recurse.

**Why [S]:** the concept of "load-bearing" is the SG's framing. A system could be argued to have multiple load-bearing primitives; the choice of one is a judgment.

**Union versus instance.** The derived read must declare which kind of profile it reports:

- **Instance read:** reports the single load-bearing element for the specific system.
- **Category read:** reports the union of load-bearing elements across the instances of a category. A union may be a tie (three-way in the algorithm-category read); the tie is a union artifact, not a property of any instance.
- **Both:** a category read should report the union (what appears across all instances) and the intersection (what is shared by all instances). The union answers "what can this category load-bear on?"; the intersection answers "what does every instance of this category load-bear on?" These are different questions.

**Ties.** A read may list more than one load-bearing element, ordered by a criterion the read declares. The chair is co-load-bearing on Bound, Connect and Container, and eight recorded reads tie; a single value presented for a tie is an arbitrary pick, the same defect class as an undeclared scope. For category reads the union may tie, and the tie is reported as is. [S] Rung 2.

The §XXV marker 13 declares `profile: instance | category-union | category-intersection | category-both`. [S] Rung 2 for the union/instance distinction.

#### 2. Coherence ratio

| Field | Value |
|:---|:---|
| **Definition** | Formative / Containing balance (Plan / Risk). ≈1 for persistence |
| **Tag** | [S] Rung 0 |
| **SDR** | LOW |

**Structural role:** the ratio of formative dynamics (initiate, differentiate, propagate) to containing dynamics (integrate, stabilize, hold). A system with ratio ≈1 persists; a system with high formative and low containing is unstable; the inverse is rigid.

**Why [S]:** no external source for a periodic-table-as-recursive-waveform reading could be verified (a previously cited 2025 source was not found and has been removed). The coherence ratio is the SG's own construct, applied to its Plan/Risk axes.

**Counting rule:** classify each active dynamic in the read as formative (initiate, differentiate, propagate) or containing (integrate, stabilize, hold), then divide the formative count by the containing count. The count measures kinds of dynamics, not intensities, so the classification of each dynamic remains a judgment. Where a simulation exists, count events per window instead and report the ratio as a time series. A working band of about 0.8 to 1.25 is proposed [S].

#### 3. Self-consuming → Reinforcing tendency

| Field | Value |
|:---|:---|
| **Definition** | Self-consuming self-reference tends toward Reinforcing Recurse |
| **Tag** | [S] Rung 1 |
| **SDR** | LOW |

**Structural role:** when the Self-referential Agency mode is self-consuming (the reader consumes the substrate the reader is made of), the Recurse polarity tends toward Reinforcing — runaway. Contrast: self-constituting loops (DNA) are balanced by proofreading and repair.

Why [S] Rung 1: two instances (autophagy, counterfactual). Not enough density to be [D].

**Examples:**

- Autophagy: stress → consume → more stress signals if over-activated
- Counterfactual: rumination → more counterfactuals → more rumination
- Generation ship: the pattern of replacement amplifies identity

#### 4. Gap Map

| Field | Value |
|:---|:---|
| **Definition** | {known, inferred, unknown} counts and ratio for the read |
| **Grounding** | ADVERSARIA |
| **Tag** | [D] Rung 4 |
| **SDR** | MEDIUM |

**Structural role:** a per-read accounting of epistemic completeness. Produced at the close of every read. Also Epistemic Mechanism 1 (§XXII Part B).

**Fields:**

| Field | Meaning |
|:---|:---|
| **known** | Count of [D] claims in the read |
| **inferred** | Count of [R] claims in the read |
| **unknown** | Count of [?] claims in the read |
| **total** | Sum of the three |
| **ratio** | Derived — e.g., 3:1:1 |

**Why load-bearing:** the ratio is information. A read with 5 [D] and 1 [?] is epistemically different from a read with 3 [D] and 3 [?]. The tags alone don't capture that; the ratio does.

## XVII. MATRIX OPERATIONS — 1 (PROCEDURAL LAYER)

### Clustering

| Field | Value |
|:---|:---|
| **Definition** | Partitions the matrix into blocks of mutually-dependent elements |
| **Grounding** | Design Structure Matrix (Steward, "The Design Structure System," 1981) |
| **Tag** | [D] Rung 4 |
| **SDR** | LOW |

**Structural role:** the matrix can be clustered to reveal which primitives are structurally interdependent. Two primitives that always appear together are a cluster; two that never co-occur are independent.

---

> **EXTENSION E3: COMPARISON AND STRUCTURE** · About 7 KB · Addresses: §IX, §XVIII, §XIX
>
> **LOAD WHEN:** You are comparing two systems or two reads, clustering systems, checking whether reads are isomorphic, asking about a predecessor or successor, or the read hits the Greimas limit.
>
> **SKIP WHEN:** You are reading one system on its own.
>
> **NEEDS:** the Core.

## IX. SECOND-ORDER LAYER — Comparison + Isomorphic Cluster (PROCEDURAL LAYER)

### Comparison

| Member | Function / Faces | Tag | SDR |
|:---|:---|:---:|:---:|
| **Comparison** | Judgment Identity · Similarity · Correspondence · Divergence | [D] Rung 5 | LOW |

**Grounded:** Peirce (semiotics); Searle (Speech Acts, 1969 ✓V — the judgment is a form of assertive speech act).

### Comparison faces — 4

| Face | Definition / Symmetry | Tag | SDR |
|:---|:---|:---:|:---:|
| **Identity** | A is B Symmetric | [D] Rung 5 | LOW |
| **Similarity** | A is similar to B (degree of match) Symmetric | [D] Rung 5 | LOW |
| **Correspondence** | A's parts map to B's parts Symmetric | [D] Rung 5 | LOW |
| **Divergence** | A diverges from B (directional) Directional | [D] Rung 5 | LOW |

Identity vs. Similarity — not collapsed: Identity is symmetric and transitive (equivalence class). Similarity is symmetric but not transitive (metric). Different algebraic structures. [R] Rung 3.

**Comparison symmetry:** three faces are symmetric (Identity, Similarity, Correspondence); one is directional (Divergence).

### Comparison structure — Greimas square

**Four positions:** S1 · S2 · ~S1 · ~S2. Fifth position required when substrate state and agent state are orthogonal. [D] Rung 5 — Greimas (Sémantique structurale, 1966 ✓V).

**Fifth-position limit confirmed 11×:**

1. Whale fall (dead substrate + live agent)
2. Halting proof (undecidable element in decidable framework)
3. Structural Grammar self-read (closed object + open reader)
4. Nuclear triad (weapon + not-a-weapon)
5. DNA (chemical + code)
6. Autophagy (maintenance + death)
7. Counterfactual (real + almost-real)
8. Matrix Construct (something + nothing)
9. Generation ship (same ship + different ship)
10. Interpretability (methods + findings)
11. Riemann Hypothesis (true or false + proved or unproved)

**The structural limit:** systems where substrate state and agent state are orthogonal cannot be expressed in four positions. The square needs a fifth position. This limit has been confirmed across 11 systems, all read by the same reader — the largest instance count of any SG claim.

### Comparison failures

| Layer | Failure | Sub-modes | Tag | SDR |
|:---|:---|:---|:---:|:---:|
| **Operation** | Mismatch | False match · False mismatch · Incomparable | [R] Rung 3 | LOW |
| **Layer** | Uncompared | Isolated · Deferred · Abandoned | [R] Rung 3 | LOW |

### Isomorphic Cluster

Definition. A set of systems across different domains that perform the same function.

Distinct from pairwise Comparison. Comparison compares two reads and produces a judgment. Isomorphic Cluster collects n reads sharing a function and produces a cluster — not a judgment, but a group.

Structural role. A derived read at the second-order layer — it arises from comparing multiple reads, but the output is a cluster, not a judgment.

Grounding. ADVERSARIA build's cross-domain clustering: six independent cross-civilizational instances of Doctrinal Dialectical Testing (Tibetan debate, Scholastic disputatio, Pilpul, Munazara, Dharma Combat, School of Names); five cross-domain instances of Surrogate Adversary Force (OPFOR, Aggressor Squadron, PLA Online Blue Army, BATUS, GACTC). [D] Rung 4 — consistently applied across 50 role cards.

Why this is a real finding, not just a cataloging convenience: the Doctrinal Dialectical Testing cluster's six independent instances across unconnected civilizations (Tibet, medieval Europe, Jewish diaspora, Islamic world, Zen Japan, ancient China) suggest that formalized adversarial dialectic is a structural attractor — a solution that multiple independent cultures arrive at. Without cluster formalization, that fact wouldn't surface.

**Tag:** [D] Rung 4. SDR: MEDIUM (the clusters are documented in the author's own ADVERSARIA framework).

## XVIII. STRUCTURAL LIMITS — 1

### Greimas fifth-position limit

| Field | Value |
|:---|:---|
| **Definition** | Systems where substrate state and agent state are orthogonal cannot be expressed in four positions |
| **Grounding** | Greimas (Sémantique structurale, 1966 ✓V) — the fourth position is a limit |
| **Tag** | [D] Rung 5 |
| **SDR** | LOW |

**Structural role:** the Greimas square has four positions (S1, S2, ~S1, ~S2). Some systems cannot be expressed in four — they require a fifth position.

**Confirmed 11×:**

1. Whale fall
2. Halting proof
3. Structural Grammar self-read
4. Nuclear triad
5. DNA
6. Autophagy
7. Counterfactual
8. Matrix Construct
9. Generation ship
10. Interpretability
11. Riemann Hypothesis

**The structural statement:** when substrate state and agent state are orthogonal (dead substrate + live agent, or closed object + open reader), the four-position square fails. A fifth position is required.

## XIX. STRUCTURAL RELATIONSHIPS — 2 (RELATIONAL LAYER, NEW)

This is the new layer. It houses relationships between reads that are neither ontological nor procedural nor epistemic.

#### 1. Supersession

| Field | Value |
|:---|:---|
| **Definition** | A structural relationship between two reads where one replaced the other |
| **Distinct from isomorphism** | Two systems can share a function without one replacing the other (isomorphic equivalents). Two systems share a function because one replaced the other (supersession). |
| **Grounding** | ADVERSARIA — MIL-STRAT-005 (Cold War "Aggressor") supersedes into MIL-STRAT-001 (OPFOR); COG-THEO-010 (Promoter of Justice) succeeds COG-THEO-001 (Advocatus Diaboli) |
| **Tag** | [D] Rung 4 |
| **SDR** | MEDIUM |

**Structural role:** supersession is a directed relationship. Read A supersedes Read B if A replaced B, inheriting B's function while changing its structure.

**Example:** the Cold War "Aggressor" system supersedes into OPFOR. The two share a function (surrogate adversary force) but one replaced the other because the first was documented as failing.

#### 2. Isomorphic Cluster (formalized — moved here from second-order)

| Field | Value |
|:---|:---|
| **Definition** | A set of systems across different domains that perform the same function |
| **Distinct from pairwise Comparison** | Comparison compares two reads. Isomorphic Cluster collects n reads sharing a function. |
| **Grounding** | ADVERSARIA — Doctrinal Dialectical Testing cluster (6 cross-civilizational instances); Surrogate Adversary Force cluster (5 cross-domain instances) |
| **Tag** | [D] Rung 4 |
| **SDR** | MEDIUM |

**Structural role:** cross-domain clustering of reads. The output is a cluster, not a judgment.

**Why the cluster formalization is generative:** the Doctrinal Dialectical Testing cluster's six independent instances across unconnected civilizations (Tibet, medieval Europe, Jewish diaspora, Islamic world, Zen Japan, ancient China) suggest that formalized adversarial dialectic is a structural attractor — a solution that multiple independent cultures arrive at. Without cluster formalization, that fact wouldn't surface.

---

> **EXTENSION E4: RECOVERY** · About 1 KB · Addresses: §XXI
>
> **LOAD WHEN:** A risk is Live in the read and the read must say how the system recovers.
>
> **SKIP WHEN:** No risk is Live.
>
> **NEEDS:** the Core.

## XXI. RECOVERY STATES — 6

Six recovery states, one for each failure.

| Failure | Recovery | Tag | SDR |
|:---|:---|:---:|:---:|
| **Rate/Degradation** | Recovery | [R] Rung 3 | LOW |
| **Cost/Expensive** | Affordability | [R] Rung 3 | LOW |
| **Register/Ungrounded** | Grounding | [R] Rung 3 | LOW |
| **Agency/Usurped** | Restoration | [R] Rung 3 | LOW |
| **Comparison/Mismatch** | Correct Match | [R] Rung 3 | LOW |
| **Recurse/Open** | Renormalization | [D] Rung 4 | LOW |

Renormalization is grounded in Wilson (1971) and 't Hooft & Veltman (1972) — the recovery from an infinite loop is absorbing the infinity into a redefined parameter.

Why the other five are [R] Rung 3: the recovery-state concept is the SG's framing. The individual state names are derived from the failure structure (each failure has a natural inverse), but they haven't been independently observed as separate systems.

---

> **EXTENSION E5: EPISTEMIC PROTOCOLS** · About 24 KB · Addresses: §XXII
>
> **LOAD WHEN:** You are testing or auditing a claim; adding, changing or rejecting an element (ATP, Collapse Test); running Invariant-Testing on a preservation anchor; rating evidence or Source Deception Risk.
>
> **SKIP WHEN:** You are only applying the grammar to a system and not testing anything.
>
> **NEEDS:** the Core.

## XXII. EPISTEMIC LAYER — Test Protocols + Epistemic Mechanisms

### Part A — Test protocols (7)

### Test 1 — Soft Test v2.0

**Phases:** 5. Sub-questions: 26.

**Phase 1 — Grounding (6 layers):**

| Layer | Question |
|:---|:---|
| **1.1 Etymology** | What is the word's origin? Root meaning? |
| **1.2 Source** | Who created the concept? When? |
| **1.3 Mechanism** | What does the concept actually do? |
| **1.4 Structure** | What is the concept's internal structure? |
| **1.5 Counter-ground** | What's the strongest opposing grounding? |
| **1.6 Counter-etymology** | What's the etymology that would refute this? |

**Phase 2 — Domain selection (5 types):**

| Type | Count | Purpose |
|:---|:---|:---|
| **Confirmatory** | 2 | Domains where the candidate should obviously apply |
| **Adversarial** | 3 | Domains where the candidate might fail |
| **Neutral** | 2 | Domains unrelated to the candidate |
| **Boundary** | 2 | Domains at the edge of the candidate's scope |
| **Crossover** | 1 | A domain from a different family |

**Phase 3 — Reduction (4 levels):**

| Level | Question |
|:---|:---|
| **3.1 Single** | Does it reduce to any single primitive? |
| **3.2 Compound** | Does it reduce to a combination of primitives? |
| **3.3 Recursive** | Does it reduce to a primitive applied to itself? |
| **3.4 Self-referential** | Does it reduce to a property of the test itself? |

Phase 4 — Falsification-first: strongest falsifier, weakest falsifier, null hypothesis, counter-null, boundary condition.

Phase 5 — Structural profile: produce the SG profile of the candidate.

**Verdict:** fails if any phase cannot be completed; passes to ATP if all phases complete.

### Test 2 — ATP v2.0

**Phases:** 10. Sub-questions: 59.

**Phase 1 — Falsification attempt (7 levels):**

| Level | Question |
|:---|:---|
| **1.1 Strongest falsifier** | What single observation would disprove the candidate? |
| **1.2 Second strongest** | What second observation would disprove? |
| **1.3 Weakest falsifier** | What's the trivial falsifier that wouldn't matter? |
| **1.4 Null hypothesis** | What if the candidate is a restatement of existing structure? |
| **1.5 Counter-null** | What if the candidate is genuinely new? |
| **1.6 Boundary** | Where does the candidate stop being itself? |
| **1.7 Twin** | What other candidate looks like this one? |

**Phase 2 — Adversarial domain selection (5 kinds):**

| Kind | Count |
|:---|:---|
| **Structural adversarials** | 3 |
| **Functional adversarials** | 2 |
| **Historical adversarials** | 2 |
| **Cross-family adversarials** | 2 |
| **Null adversarial** | 1 |

**Phase 3 — Reduction against full alphabet (4 levels):**

| Level | Question |
|:---|:---|
| **3.1 Primitive reduction** | Test against each of the 18 primitives individually |
| **3.2 Compound reduction** | Test against 2-primitive and 3-primitive compounds |
| **3.3 Recursive reduction** | Test against each primitive applied to itself |
| **3.4 Meta reduction** | Test against properties of the grammar |

**Phase 4 — Counter-example search (4 kinds, 5 counter-examples):**

| Kind | Count |
|:---|:---|
| **Superficial twins** | 2 |
| **Deep twins** | 1 |
| **Family members** | 1 |
| **Boundary cases** | 1 |

**Phase 5 — Null test (6 questions):**

| Question | SG grounding |
|:---|:---|
| **Triviality** | Is the candidate distinguishable from a trivial restatement? |
| **Bundling** | Is the candidate a bundle of existing concepts? |
| **Circularity** | Does the candidate depend on itself? |
| **Tautology** | Does the candidate say the same thing twice? |
| **Obviousness** | Was the candidate already obvious? |
| **Normativity** | Is the candidate prescriptive rather than descriptive? |

**Phase 6 — Predictive test (5 predictions):**

Structural prediction · Failure prediction · Cross-domain prediction · Greimas prediction · Test prediction.

**Phase 7 — Parsimony test (4 questions):**

Necessity · Marginal gain · Cost-benefit · Alternative simplicity.

**Phase 8 — Boundary test (5 questions):**

Lower boundary · Upper boundary · Failure boundary · Domain boundary · Scale boundary.

  
Phase 9 — Source integrity check (6 questions):

Direct claim · Extension · Attribution · Citation · Consensus · Timeliness.

**Phase 10 — [D] tag audit (7 questions):**

Direct readability · Source presence · Extension detection · Synthesis · Operationalization · Reproducibility · Falsification.

*Sub-question counting rule: each prescribed domain, counter-example, or question counts once. Soft Test (26) and Null-Alternative (17) reconcile under this rule; the ATP total is 59 under it.*

**Verdicts:**

- All 10 phases → [D]
- 8–9 phases → [S] with scope
- 5–7 phases → [S] candidate
- Fewer than 5 → rejected

### Test 3 — Collapse Test v2.0

**Phases:** 8. Sub-questions: 16.

Question 1 — Sibling or derivative?

1.1 Does the candidate add independent structure?  
1.2 Does the candidate share a parent with existing modes?

Question 2 — Sub-mode or mode?

2.1 Is the candidate a variant of an existing mode?  
2.2 Does the candidate have its own sub-structure?

Question 3 — Parameter or categorical mode?

3.1 Is the candidate a continuous value on an existing mode?  
3.2 Is the candidate a discrete value?

Question 4 — Compound or primitive?

4.1 Does the candidate decompose into existing primitives?  
4.2 Does the candidate require new structure?

Question 5 — Instance or class?

5.1 Is the candidate a specific instance of an existing category?  
5.2 Does the candidate require its own class?

**Question 6 — Historical comparison:**

6.1 Has a similar candidate been tested before?  
6.2 What was the outcome?

**Question 7 — Cross-test:**

7.1 Does this candidate affect other tests?  
7.2 Does it interact with the ATP?

**Question 8 — Self-test:**

8.1 Does the collapse test apply to itself?  
8.2 What would happen if the collapse test were collapsed?

**Verdicts:**

| Result | Classification |
|:---|:---|
| **Q1 yes, Q2 no** | Sibling mode |
| **Q2 yes** | Sub-mode |
| **Q3 yes** | Parameter |
| **Q4 yes** | Compound |
| **Q5 yes (first)** | Instance |
| **Q5 yes (second)** | New class |

### Test 4 — Null-Alternative Test v2.0

**Phases:** 8. Sub-questions: 17.

Phase 1 — Define the alternative: G-minimal, G-medium, marginal difference.

Phase 2 — Same-read criterion: what counts as same read; partial reduction; number of differing markers.

Phase 3 — Test on known systems: run G-minimal, G-medium, G-full on 5 systems; compare.

Phase 4 — Marginal information gain: for each added primitive/mode/axis, what it buys.

Phase 5 — Ornamental detection: is any element never used; is any element used trivially; does removing any element change any read.

Phase 6 — Necessity test: for each element, is it load-bearing; can it be replaced by a compound.

Phase 7 — Boundary of comparison: what does the simpler grammar miss; is the miss acceptable.

Phase 8 — Verdict: does the simpler grammar give the same reads.

### Test 5 — Predictive Test v2.0

**Fields:** 15.

**Before the read:**

1. Target domain
2. Primary element
3. Agency mode(s)
4. Register mode
5. Risk state
6. Greimas limit
7. Preservation anchor
8. Assertion Surface
9. Coherence ratio
10. Falsification condition

**After the read:**

11. Match
12. Mismatch
13. Explanation
14. Update
15. Calibration

### Test 6 — Cross-Test Protocol v1.0

**Sub-tests:** 5.

1. Soft Test tests ATP
2. ATP tests Soft Test
3. ATP tests itself
4. Collapse Test tests ATP
5. Predictive Test tests all

### Test 7 — Self-Test Protocol v1.0

**Sub-tests:** 5.

1. Soft Test on Soft Test
2. ATP on ATP
3. Collapse Test on Collapse Test
4. Null-Alternative on itself
5. Predictive Test on itself

### Part B — Epistemic mechanisms (7)

### Mechanism 1 — Gap Map

- **Also:** a read-rule derived read (§XVI.4) and marker 23.
- **Fires:** at the close of every read.
- **Output:** {known, inferred, unknown, total} counts and ratio.
- **Grounding:** ADVERSARIA. [D] Rung 4. SDR: MEDIUM.

### Mechanism 2 — Evidence Rungs

- **Fires:** on every [D], [R], and [S] claim.
- **Output:** Rung 5 / 4 / 3 / 2 / 1 / 0.
- **Grounding:** ADVERSARIA. [D] Rung 4. SDR: MEDIUM.

### Mechanism 3 — Source Deception Risk

- **Fires:** on every [D] claim, evaluated against its source.
- **Output:** LOW / MEDIUM / HIGH.
- **Grounding:** ADVERSARIA. [D] Rung 4. SDR: MEDIUM.

### Mechanism 4 — Retraction Protocol

- **Fires:** when a source turns out deceptive or a claim is contradicted.
- **Output:** the claim is formally retracted, recorded in a retraction ledger; any [R] claims that depended on it are degraded.
- **Grounding:** ADVERSARIA's RETRACTED_ROLES ledger. [D] Rung 4. SDR: MEDIUM.

### Mechanism 5 — Evidentiary Density Standard

- **Fires:** on every proposed addition to the SG.
- **Output:** the minimum instance count required; the witness standard applied.
- **Grounding:** ADVERSARIA Session 10. [D] Rung 4. SDR: MEDIUM.

### Mechanism 6 — Mechanism-match Check

- **Fires:** on every candidate for classification.
- **Output:** classification by mechanism, not vocabulary.
- **Grounding:** ADVERSARIA's Session 11 re-audit (two near-misses excluded on mechanism, not word-match). [D] Rung 4. SDR: MEDIUM.

### Mechanism 7 — Invariant-Testing

- **Fires:** on every read that declares a preservation anchor. Returns UNDETERMINED when no transformation set or trajectory is available.
- **Output:** a verdict (HOLDS / PARTIAL / FAILS / UNDETERMINED) with per-transformation evidence.
- **Grounding:** Boole (1841), Cayley and Sylvester (1840s–1850s), and Hilbert (1890, 1893) for invariant theory; Klein (1872 ✓V1) for geometry as invariance; Noether (1918 ✓V) for symmetry and conservation; Hoare (1969) for loop invariants; Meyer (Design by Contract, Eiffel) for class invariants; Euler (1758) for topological invariants; Eilenberg and Mac Lane (1945 ✓V) for structure-preserving maps.
- **Tag:** [S] Rung 1 for the mechanism as a whole: the concept of invariance is grounded in nine sources across six domains, but applying it to test a read's preservation declaration is the SG's extension. [D] Rung 5 for the concept of invariance. SDR: LOW. The Evidentiary Density Standard has no row for epistemic mechanisms; nine sources exceed the highest threshold it sets (5+).

##### What it is

Invariant-Testing is a diagnostic procedure the SG applies to any read that declares a preservation anchor. It tests whether the declared anchor actually survives the system's transformations: whether the property named in the read's Preservation-declaration is a genuine invariant of the system or an aspirational description.

The SG already declares what is preserved (§XIV.14, Preservation-declaration), names the kinds (§VIII, Foundation anchors), and has a general principle (§XI, Conservation). Before this mechanism it had no way to test whether a specific declaration is accurate. Invariant-Testing closes that gap.

##### The three inputs

| Input | Source | Required |
|:---|:---|:---|
| **The read's Preservation-declaration** | §XXV, marker 4 | Yes |
| **The system's transformation set** | The read's own observations | Yes. Without it the mechanism returns UNDETERMINED |
| **The observed trajectory** | The read's own observations across transformations | Yes. Without it the mechanism returns UNDETERMINED |

A read with a declared anchor but no transformation set or no trajectory cannot be tested. The mechanism returns UNDETERMINED and notes the missing input.

##### Procedure

For each transformation T in the system's transformation set:

1. Identify the anchor's expected state before T: what the anchor says should be true before the transformation.
2. Identify the anchor's expected state after T: what the anchor says should be true after the transformation.
3. Observe the anchor's actual state after T.
4. Compare expectation to observation: retained, degraded, or lost.
5. Record the per-transformation verdict.

After all transformations are tested, aggregate:

- All transformations retained → **HOLDS**
- At least one transformation degraded and none lost → **PARTIAL**
- Any transformation lost → **FAILS**
- No transformation set or trajectory, or an ambiguous transformation set → **UNDETERMINED**

**Figure 9. How Invariant-Testing reaches a verdict**

```mermaid
flowchart TD
  S["Read declares a preservation anchor"] --> Q{"Transformation set and trajectory available?"}
  Q -->|"no"| U["UNDETERMINED: the read is untested, not falsified"]
  Q -->|"yes"| T["For each transformation: compare the anchor's expected state with its observed state"]
  T --> V{"Aggregate the per-transformation verdicts"}
  V -->|"any lost"| F["FAILS"]
  V -->|"none lost, at least one degraded"| P["PARTIAL"]
  V -->|"all retained"| H["HOLDS"]
```

*A decision tree. A read with no transformation set or trajectory returns UNDETERMINED. Otherwise each transformation is judged retained, degraded, or lost, and the verdicts are aggregated: any loss gives FAILS, no loss with at least one degradation gives PARTIAL, and all retained gives HOLDS.*

##### Output format

```yaml
invariant_testing:
  system: [system name]
  declared_anchor: [Substance | Identity | History | Relation | Possibility]
  transformation_set:
    granularity: [coarse | fine]
    - id: [T1]
      description: [what the transformation is]
      group: [A — semantics-preserving | B — semantics-extending]
      anchor_state_before: [expected]
      anchor_state_after_expected: [per anchor]
      anchor_state_after_observed: [actual]
      per_transformation_verdict: [retained | degraded | lost]
      sub_classification: [retained (semantics-preserving) | retained (semantics-adjacent)]
    - id: [T2]
      ...
  test_result: [HOLDS | PARTIAL | FAILS | UNDETERMINED]            # reported per scope (below)
  undetermined_kind: [untested | untestable]  # only when UNDETERMINED
  scope: [strict | mixed]                                          # strict: Group A only; mixed: A and B
  confidence: [LOW | MODERATE | HIGH]
  evidence_notes: [what the observations were; any ambiguity]
```

Confidence records how unambiguous the observations are and how sharply the anchor is defined. It does not change the verdict.

**Granularity.** Coarse: the transformation set tests only major transformation classes (reimplementation, optimization, refactoring, partial evaluation, parallelization, approximation). Fine: the set tests specific variants within a class (extended Euclid, binary GCD, generalization to other Euclidean domains). A coarse set may return the same verdict as a fine set while missing the distinction the fine set makes.

**Group A and Group B.** Per the Euclid refinement, the Relation anchor degrades under semantics-extending transformations (Group B), not under semantics-preserving ones (Group A). The verdict depends on which group the set includes; the `scope` field declares this.

**Semantics-adjacent.** A transformation that changes the output signature's representation without changing the input-output map (for example, a reimplementation that returns the same value in a different type). It is retained, but as semantics-adjacent, not as semantics-preserving.

**Verdicts per scope.** The aggregation rule in Figure 9 is unchanged and applies within each scope separately. A read reports a strict verdict (Group A only) and, where Group B transformations were tested, a mixed verdict (Groups A and B), each computed by the rule. A Group B transformation that is lost gives FAILS under mixed scope and leaves the strict verdict untouched; "PARTIAL under mixed scope" is a verdict only when the rule yields it (no loss, at least one degradation). Example: a door that HOLDS under strict scope and FAILS under mixed scope. [S] Rung 2: the alternative, capping Group B losses at PARTIAL, was rejected because it makes the scope field change the rule instead of the input.

[D] Rung 4 for the fields; [R] Rung 3 for the claim that the semantics-extending refinement applies beyond number-theoretic algorithms (untested).

##### Verdicts and their meanings

| Verdict | Meaning | What it says about the read |
|:---|:---|:---|
| **HOLDS** | The declared anchor survives every observed transformation | The preservation declaration is accurate for the observed trajectory. The read's Foundation anchor is confirmed. |
| **PARTIAL** | The declared anchor degrades under at least one transformation and is lost under none | The preservation declaration is over-strong. The anchor holds under some conditions but not all. The read should declare its scope. |
| **FAILS** | The declared anchor is lost under at least one transformation | The preservation declaration is inaccurate. Either the anchor should be re-declared, or the read should acknowledge that the system does not preserve what it claimed. |
| **UNDETERMINED** | Insufficient trajectory, or an ambiguous transformation set | The mechanism cannot produce a verdict. The read is not falsified; it is untested. Two kinds: **untested** (no transformation set or trajectory yet; fixable with data) and **untestable** (the read can declare no anchor, so no test is possible; a scope fact, §XX.5). |

##### Worked examples

**Example 1: Kintsugi, anchor Substance.** Transformation set: T1 break, T2 join with lacquer, T3 cure.

| Transformation | Anchor before | Anchor expected after | Anchor observed after | Verdict |
|:---|:---|:---|:---|:---|
| T1 (break) | All fragments present | All fragments present | Fragments created from the original object | retained |
| T2 (join) | Fragments present | Fragments present | Fragments held by lacquer, not consumed | retained |
| T3 (cure) | Fragments present | Fragments present | Fragments intact, lacquer hardened | retained |

Result: HOLDS. Confidence: HIGH. The fragments persist across all three transformations, and the declared scope ("the same fragments, always") is accurate.

**Example 2: Generation ship, anchor History.** Transformation set: T1 replication (original crew dies, descendants are born), T2 material replacement (every atom replaced), T3 cultural drift (language and customs shift), T4 structural persistence (the ship's organization persists).

| Transformation | Anchor before | Anchor expected after | Anchor observed after | Verdict |
|:---|:---|:---|:---|:---|
| T1 (replication) | Original trajectory stored | Trajectory persists in records and culture | Records and culture carry the trajectory | retained |
| T2 (material replacement) | Informational and organizational trajectory | Trajectory survives material loss | The trajectory is not material; it survives | retained |
| T3 (cultural drift) | Trajectory of the ship | Trajectory accumulates | Trajectory drifts; the drift is the trajectory | retained (ambiguity) |
| T4 (structural persistence) | Organizational continuation | The vehicle persists | The organization carries the trajectory | retained |

Result: HOLDS. Confidence: MODERATE, with the ambiguity recorded in the evidence notes.

The ambiguity is in the anchor's definition, not in the verdict. If History means "the specific original trajectory, unaltered," then T3 degrades the anchor. If History means "the ongoing accumulation of trajectory," then T3 is the anchor's normal state and no degradation occurs. The declared anchor does not distinguish between these readings. The mechanism surfaces the ambiguity; resolving it is the read's responsibility.

**Example 3: Interpretability, anchor Relation.** Transformation set: T1 retraining, T2 model replacement, T3 feature drift.

| Transformation | Anchor before | Anchor expected after | Anchor observed after | Verdict |
|:---|:---|:---|:---|:---|
| T1 (retraining) | Relational structure over features | Relational structure persists | Holds for some features, fails for others | degraded |
| T2 (model replacement) | Relational structure over features | Relational structure persists across models | Holds for canonical features (the gender direction), fails for idiosyncratic features | degraded |
| T3 (feature drift) | Feature-level relations | Pattern of relations persists | Pattern persists when a feature analog exists; fails otherwise | degraded |

Result: PARTIAL. Confidence: MODERATE. The declared anchor is over-strong. Relation holds for a subset of features (canonical directions, per Park et al., 2023 ✓V1) but not for all, so the read should qualify its scope.

##### What it closes

The SG declares what is preserved. Before this mechanism it did not test whether the declaration is accurate. Invariant-Testing is that test.

##### What it does not do

- **It does not prove safety.** The invariant is structural (does the property survive), not behavioral (is the system safe). Rice's theorem still applies to behavioral properties.
- **It does not replace the read.** Invariant-Testing is downstream of a read. The read declares the anchor; Invariant-Testing tests it.
- **It does not close all preservation claims.** Systems with no trajectory (fictional texts, static declarations) return UNDETERMINED. This is a scope declaration, not a defect.
- **It does not resolve the Agrippa trilemma.** A preservation declaration still terminates at a declared stop. Invariant-Testing tests whether the declaration is accurate; it does not justify why the declaration was made.
- **It does not resolve ambiguity in an anchor's definition.** When a declared anchor admits more than one reading (the Generation ship's History), the mechanism surfaces the ambiguity but does not choose between readings. The read resolves it.

##### Relationship to existing SG elements

| Element | Relationship |
|:---|:---|
| **Preservation-declaration (§XIV.14)** | Provides the input: the declared anchor to test |
| **Conservation, principle (§XI)** | Provides the theoretical grounding: something survives every Transform |
| **Foundation anchors (§VIII)** | Provides the anchor value: Substance, Identity, History, Relation, or Possibility |
| **Justification Chain (§XIII.5)** | Sibling diagnostic: it tests how reasoning chains terminate; Invariant-Testing tests what survives transformations |
| **Gap Map (§XVI.4, Mechanism 1)** | Complement: the Gap Map counts claims; Invariant-Testing tests one class of claim, preservation anchors |
| **Preservation declaration marker (§XXV, marker 4)** | Required in every read; its output carries the Invariant-Testing verdict and confidence. A separate verdict marker was tested under the Collapse Test (Test 3, Question 4): it decomposes into marker 4 plus Mechanism 7, so it is not added [R] Rung 2 |
| **Systems tested (§XXVII)** | The mechanism's prospective test bed; the table records declared anchors where the SG's text supplies them |

##### Tags on this entry

[D] Rung 5 for the concept of invariance, confirmed for each of the nine sources by independent references. [R] Rung 3 for the derivation that preservation declarations can be tested against trajectories: the inference follows from the definition of an invariant as what survives a transformation. [R] Rung 2 for the claim that the mechanism needs no new primitive: its steps (iterate over a transformation set, compare expectation with observation, aggregate) are describable in existing vocabulary, but the Collapse Test (Test 3) has not been run on it. [S] Rung 2 for the output format (HOLDS / PARTIAL / FAILS / UNDETERMINED): a design choice over grounded components, with alternatives nameable (for example a binary HOLDS / FAILS with a separate confidence band). [S] Rung 1 for the per-transformation verdict values (retained / degraded / lost): an extension of the general mechanism to a specific granularity. [S] Rung 1 for the mechanism as a whole. SDR: LOW.

##### Open questions

- Whether the mechanism applies at Foundation Read target specifically or to any read. The current specification says any read with a declared anchor and a trajectory; a read at System target that declares a secondary anchor can test it. Whether the mechanism is required or optional for Foundation Read is undeclared.
- Whether the SG should carry a system-level property tracking verdicts across its 39 systems (§XXVII). The mechanism tests a per-read claim; the current specification is per-read only.
- Whether "transformation" and "observed trajectory" need formal definitions. The mechanism assumes the read's own observations establish both.

---

> **EXTENSION E6: SYSTEMS TESTED** · About 70 KB · Addresses: §XXVI, §XXVII, §XXVIII
>
> **LOAD WHEN:** You want a worked example or precedent, you are checking how a primitive behaved in a real system, or you are auditing the evidence base. This is the largest part of the file.
>
> **SKIP WHEN:** You do not need precedent. Do not load it to learn the grammar.
>
> **NEEDS:** the Core.

## XXVI. THE COMPOSING-GRAMMAR FAMILY — 29 SYSTEMS

The SG is a member of a family of 29 formal graphical calculi.

| # | System / Year / Contribution |
|:---|:---|
| **1** | Euler Diagrams 1768 Topological definition |
| **2** | Venn Diagrams 1881 Completeness, canonical configuration |
| **3** | Peirce's Existential Graphs 1882+ Nesting as scope, Assertion Surface, Endoporeutic mode |
| **4** | Feynman Diagrams 1948 Vertices, loops, perturbation order |
| **5** | Karnaugh Maps 1953 ✓V Gray-code adjacency |
| **6** | Bond Graphs 1959 Effort/flow duality |
| **7** | Commutative Diagrams 1945+ Universal properties |
| **8** | String Diagrams 1970s Coherence, Adjoint cancellation |
| **9** | Formal Concept Analysis 1982 Concept lattice |
| **10** | Petri Nets 1962 Behavioral properties |
| **11** | Musical Notation 11c+ Raster vs. marks |
| **12** | ZX-Calculus 2008 Fusion, vacuous removal, Parameter dimension |
| **13** | SysML 2006 Process-algebraic semantics |
| **14** | Hypergraph Categories 2010s N-ary Connect |
| **15** | Periodic Table 1869 Generative prediction, coherence ratio |
| **16** | Spider Diagrams 1999 Token presence |
| **17** | Hyperproof 1994 Multi-modal read |
| **18** | Causal Loop Diagrams 1961 Loop polarity |
| **19** | Design Structure Matrix 1981 Matrix clustering |
| **20** | Influence Diagrams 1984 Utility node |
| **21** | Factor Graphs 2001 ✓V Typed edges |
| **22** | Tensor Network Diagrams 1971 Contraction |
| **23** | Reidemeister Moves 1927 Local rewriting |
| **24** | Statecharts 1987 Composite primitive |
| **25** | Greimas Semiotic Square 1966 Opposition square |
| **26** | Toulmin Argument Diagram 1958 Warrant as rule |
| **27** | Constraint Diagrams 1997 Universal tokens |
| **28** | Venn-II 1994 Disjunction |
| **29** | Categorial Grammar 1958 Adjoint Pairing |

What the SG has that none of the family has: uniform grounding method for every member; named failure for every positive member; second-order comparison layer; anti-truncation standard; a foundation cascade; explicit read kinds; and an epistemic layer (7 test protocols + 7 epistemic mechanisms).

## XXVII. THE 39 SYSTEMS TESTED

| # | Domain | Type | Declared anchor | Load-bearing primitive / New findings |
|:---|:---|:---|:---|:---|
| 1 | **Kintsugi** | Craft | Substance | Register Register can be intrinsic |
| 2 | **Falconry** | Partnership | Not recorded | Agency dual Agency is a slot |
| 3 | **Bunraku** | Performance | Not recorded | Sync, Agency merged Merged Agency |
| 4 | **Honeybee** | Biology | Not recorded | Recurse, typed Connect (confirmations) |
| 5 | **Whale fall** | Biology | Not recorded | Bound separating Successional Agency, Emergent Register, Greimas limit |
| 6 | **Halting proof** | Mathematics | Not recorded | Recurse Contingent Agency, Necessity Register, Diagonalization |
| 7 | **Riemann Hypothesis** | Mathematics | Not recorded | Bound separating Greimas limit (counted in the 11× list, §IX, §XVIII), Recurse absent |
| 8 | **Nuclear triad** | Sociotechnical | Not recorded | Bound separating Substrate plurality, Self-negating Utility, Distributed Projection, Tensioned multi-modal |
| 9 | **DNA** | Biology | Not recorded | Recurse (self-constituting) Agency faces can be absent, Self-referential Agency, Structural Emergence, Depth simultaneity, Referential substrate |
| 10 | **Autophagy** | Biology | Not recorded | Recurse (self-consuming) Self-consuming Self-reference, Bounded Self-consumption Utility, Fixed-point read-scope, Recurse instance-scope |
| 11 | **Counterfactual** | Cognition | Not recorded | Recurse Historical-substrate, Second-order History, Commitment absent, Reversibility tag = Reversible |
| 12 | **Matrix Construct** | Fiction | Not recorded | Recurse History absent, Agentive/Capacitive split, Referential substrate, Recurse mode read-scope |
| 13 | **Generation ship** | Space + Longevity | History | Bound separating + Recurse Simultaneous temporal position, Preservation declaration, Chain length spectrum, Utility co-activity, Depth constraint |
| 14 | **Interpretability** | ML | Relation | π₁, Foundation Read, Recurse π₁ real instance, Relation anchor, Observation mode, Decomposition, Circuit, Feature |
| 15 | **Structural Grammar** | self-read | History (secondary: Relation), declared in the §XXXI self-read | Self Recurse Read-rule versioning, Sub-mode co-activity, Five of six |
| 16 | **Paper clip** | Everyday object (Physical) | Not recorded in the addendum | Zero-agency configuration; no tradition-sourced axis (CS-01, CS-02) |
| 17 | **Door** | Everyday object (Physical) | Substance | Bound; passive state without Transform; general stateful composition (CS-03, CS-04) |
| 18 | **Chair** | Everyday object (Physical) | Substance | Bound + Connect + Container co-load-bearing; Container sub-modes; multi-primitive Primary (CS-05, CS-06) |
| 19 | **Staircase** | Everyday object (Physical) | Substance | Bound + Connect, two-way tie; serial bounds, enabling function, cluster boundary (CS-07 to CS-09) |
| 20 | **Dictionary entry** | Everyday artifact (Informational + Referential) | Identity | Container + Bound, two-way tie; abstract referent, self-indexing Bound, Container-Describe (CS-10 to CS-12) |
| 21 | **Phone contact list** | Everyday artifact (Informational + Referential, Plural) | Identity | Connect primary, the first such system; external edges, sparse edges, Container without a bound (CS-13 to CS-15) |
| 22 | **Library catalog card** | Everyday artifact (Informational + Referential) | Identity | Container + Bound + Connect; referential chain, positional Bound, schema-constrained description (CS-16 to CS-18) |
| 23 | **Bus schedule** | Everyday artifact (Informational + Regulatory) | Identity | Bound + Connect + Synchronization; Sync-encoding, event referent, unenforced Regulatory (CS-19 to CS-21) |
| 24 | **Calendar** | Everyday artifact (Informational + Regulatory) | Identity | Bound + Container + Connect; nested Bound, temporal Container, cyclic Rate (CS-22 to CS-24) |
| 25 | **Stopwatch** | Everyday object (Physical + Informational) | Identity (M4 also lists Substance and Relation) | Rate, the first sole-primary Rate; Measure as a distinct operation; duration referent (CS-25 to CS-27) |
| 26 | **Bowl of soup cooling** | Physical process (Physical + Informational) | Substance | Transform, undergone rather than performed; attractor Bound; physical Recurse (CS-28 to CS-31) |
| 27 | **Traffic light** | Everyday machine (Physical + Regulatory + Informational) | Substance | Recurse (cyclic); internal-trigger state change without Agency; timer as rate-generator (CS-32 to CS-36) |
| 28 | **Traffic roundabout** | Everyday structure (Physical + Regulatory) | Substance | Synchronization, performed by the participants with no artifact encoding it (Bunraku, row 3, also performs its Sync); Distributed Agency; design-enables-performance (CS-37 to CS-41) |
| 29 | **Thermostat** | Everyday machine (Physical + Regulatory + Informational) | Identity (M4 also lists Substance and Relation) | Compare; setpoint-bounded oscillation; two-layer Agency; Enable and Measure co-occur (CS-42 to CS-46) |
| 30 | **Parking meter** | Everyday machine (Physical + Regulatory + Informational) | Substance | Bound (temporal); Compare; internal timer; transaction record (CS-47 to CS-51) |
| 31 | **Vending machine** | Everyday machine (Physical + Regulatory + Informational) | Substance | Compare + Transform + Bound + Container, a four-way tie; state machine; depleting Container (CS-52 to CS-57) |
| 32 | **Recipe** | Prescribed procedure (Informational + Regulatory + Referential) | Identity | Prescribe (candidate), the first prescribed procedure; template versus instance; logical-dependency ordering (CS-58 to CS-62) |
| 33 | **Checkout queue** | Social structure (Social + Regulatory + Informational, Plural) | Identity, weakly held | Synchronization, performing and rule-governed; FIFO ordering; fairness; social substrate (CS-63 to CS-67) |
| 34 | **Houseplant** | Living organism (Physical + Biological + Regulatory) | Substance | Transform, irreversible growth; self-maintenance; responsiveness without Observation; biological substrate (CS-68 to CS-72) |
| 35 | **Book on a shelf** | Everyday artifact (Physical + Informational + Referential, co-instantiated) | Substance | Container (Describe); co-instantiated substrates; positional Bound; completes the referential-container cluster (CS-73 to CS-77) |
| 36 | **Book of Psalms** (special case) | Sacred text collection (Informational + Referential + Social, Plural) | Identity (M4 also lists History and Relation) | Container + Bound + Connect three-way tie, Prescribe a strong fourth; canonical order; external taxonomy; enumerated category (CS-78 to CS-81) |
| 37 | **The gap** (special case) | Delimiter (Physical + Informational, weakly held) | None declarable | Bound as the entire system; contentless structure; untestable versus untested (CS-82 to CS-85) |
| 38 | **Euclid's algorithm** (instance read) | Mathematics (instance) | Relation (Exact) | Recurse; algorithm instance read; union and instance profiles diverge (v0.3 row 16; see F36) |
| 39 | **Algorithm (category)** (category read) | Category | Not recorded (union profile; anchor degraded) | Three-way tie in the union; a category read whose union profile differs from any instance's (v0.3 row 17; see F36) |

**Declared anchor:** every read must declare a preservation anchor (§XXV, marker 4). The anchors shown are those the SG's own Foundation anchors table (§VIII) names for these systems. Fourteen systems have no anchor recorded here (rows 2 to 12, row 16 and row 39, plus row 37, where the read finds that none can be declared); see §XXX, The anchor-testing gap. The anchors for rows 17 to 36 are those tested in the corpus-expansion addenda's read cards (the read-card field M27, which this specification carries on marker 4).

#### The v0.3 record columns (Fix F.1) and rows 38 and 39 (Fix F.2)

Three columns were added to the system table at v0.3: Primary element, Invariant verdict and Anti-Hegemonic flag. The values the handoff records are shown here for rows 1 to 15 and 38 and 39. Rows 16 to 37 carry their anchors, results and findings in the tables below; the Anti-Hegemonic flag is not recorded for them in this table. Primary element is recorded only for rows 38 and 39; the other rows stay unrecorded until the anchors are back-filled (R13-k). [D] Rung 4 for the values as recorded; [S] Rung 2 for the unrecorded cells.

| # | System | Primary element | Load-bearing | Invariant verdict | Anti-Hegemonic flag |
|:---|:---|:---|:---|:---|:---|
| 1 | Kintsugi | — | Register | HOLDS · HIGH | does not fire |
| 2 | Falconry | — | Agency (dual) | UNDETERMINED | [?] |
| 3 | Bunraku | — | Sync | UNDETERMINED | [?] |
| 4 | Honeybee | — | Recurse | UNDETERMINED | [?] |
| 5 | Whale fall | — | Bound separating | UNDETERMINED | [?] |
| 6 | Halting proof | — | Recurse | UNDETERMINED | [?] |
| 7 | Riemann Hypothesis | — | Bound separating | UNDETERMINED | [?] |
| 8 | Nuclear triad | — | Bound separating | UNDETERMINED | [?] |
| 9 | DNA | — | Recurse (self-constituting) | UNDETERMINED | [?] |
| 10 | Autophagy | — | Recurse (self-consuming) | UNDETERMINED | [?] |
| 11 | Counterfactual | — | Recurse | UNDETERMINED | [?] |
| 12 | Matrix Construct | — | Recurse | UNDETERMINED | [?] |
| 13 | Generation ship | — | Bound + Recurse | HOLDS · MODERATE (ambiguity in anchor) | [?] |
| 14 | Interpretability | — | [?] | PARTIAL · MODERATE | [?] |
| 15 | Structural Grammar | — | Recurse | PARTIAL · LOW | fires (single-tradition core) |
| 38 | Euclid's algorithm | Recurse | Recurse | PARTIAL · MODERATE (mixed scope); HOLDS under Group A | does not fire |
| 39 | Algorithm (category) | Three-way tie (union) | N/A (category) | PARTIAL (coarse set) | does not fire (transmission) |

**Rows 38 and 39.** These are Euclid's algorithm (an instance read) and the Algorithm category (a category read), recorded in the v0.3 handoff as rows 16 and 17. They are appended here, not inserted, so that the row citations already used in this specification and in the findings queue stay valid (§XXXI F36). Euclid's algorithm is a number-theoretic instance with Recurse load-bearing and the anchor Relation (Exact): Invariant-Testing returns PARTIAL (MODERATE) under mixed scope and HOLDS under Group A. The category read reports a three-way union tie and an anchor degraded under a coarse transformation set, and shows that a union profile can differ from every instance's profile (§XVI.1). The read cards for both are not in the handoff, so only the recorded values are carried. [D] Rung 4 for the values as recorded; [?] Rung 0 for the reads themselves.

### Rows 16 to 37: the corpus-expansion cases and two special cases (provisional)

**Provenance.** Rows 16 to 37 come from three corpus-expansion addenda: a planned 20-case run of deliberately ordinary systems, meant to test whether the SG's findings were an artifact of the original 15 systems being exotic, followed by two special cases chosen to stress the SG at its edges. All 20 ordinary cases are now read. Addendum 1 covers #2 (paper clip), #1 (door), #3 (chair), #4 (staircase), #6 (dictionary entry), #8 (phone contact list), #7 (library catalog card), #9 (bus schedule) and #10 (calendar). Addendum 2 covers #12 (stopwatch), #5 (bowl of soup cooling), #13 (traffic light), #14 (traffic roundabout), #15 (thermostat), #16 (parking meter) and #17 (vending machine). Addendum 3 covers #11 (recipe), #18 (checkout queue), #19 (houseplant) and #20 (book on a shelf), then the special cases the Book of Psalms and the gap (the space between two written words). The rows follow read order. The full read cards (markers M2 through M27) stay in the addenda. This section records only what the cases add to the SG.

**Provisional status.** The addenda state that their findings are not admitted to §XXVII until all 20 cases complete; that condition is now met. Rows 16 to 37 stay marked provisional for a different reason: the evidence is one reader's (§XXX, L-1) and the Invariant-Testing and anchor records are incomplete (§XXX, L-3). At v1.0 every finding below carries a final disposition (last column). **0 elements added;** the seven findings applied to the Core are small clarifications and fixes. Where the addendum marks a finding "CONFIRMED" or "density met," that records an instance count, not an applied change. [M] sourced to the addenda.

**Read by one reader.** The same reader declared the anchors, chose the transformations and judged the outcomes. Under the standard already set in §XXX, these results illustrate the mechanism; they do not validate it. Source Deception Risk: MEDIUM (the author's own cases, one reader).

#### Invariant-Testing results, rows 17 to 37

| Row | System | Anchor tested | Group B transformations, as recorded | Result as reported | Confidence | Aggregate under §XXII's rule |
|:---|:---|:---|:---|:---|:---|:---|
| 17 | Door | Substance | remove panel: lost; convert to window: lost | HOLDS under Group A; PARTIAL under mixed scope | HIGH | FAILS |
| 18 | Chair | Substance | dismantle: lost; convert to stool: lost; burn: lost | HOLDS under Group A; PARTIAL under mixed scope | HIGH | FAILS |
| 19 | Staircase | Substance | reverse direction: degraded; dismantle: lost; convert to ramp: lost | HOLDS under Group A; PARTIAL under mixed scope | HIGH | FAILS |
| 20 | Dictionary entry | Identity | change headword: lost; collapse two entries: degraded; merge with etymology-only entry: degraded | HOLDS under Group A; PARTIAL under mixed scope | HIGH | FAILS |
| 21 | Phone contact list | Identity | merge two lists: degraded; schema extension: retained; export to vCard: retained | HOLDS under Group A; HOLDS under B extension; degraded under B merge | MODERATE | PARTIAL |
| 22 | Library catalog card | Identity | change which book is described: lost; merge with another card: degraded; delete subject headings: degraded | HOLDS under Group A; PARTIAL under mixed scope | HIGH | FAILS |
| 23 | Bus schedule | Identity | change stops served: degraded; merge two schedules: degraded; convert to unscheduled service: lost | HOLDS under Group A; PARTIAL under mixed scope | HIGH | FAILS |
| 24 | Calendar | Identity | switch calendar system: degraded; merge two calendars: degraded; lose year boundary: lost | HOLDS under Group A; PARTIAL under mixed scope | HIGH | FAILS |
| 25 | Stopwatch | Identity | to countdown timer: degraded; merge with a clock: degraded; to smartwatch: degraded | HOLDS under Group A; PARTIAL under mixed scope | HIGH | PARTIAL |
| 26 | Bowl of soup cooling | Substance | boil down to stock: degraded; freeze: degraded; spoil: lost | Not recorded (block cut off after T7) | Not recorded | FAILS, from the visible lost T7 |
| 27 | Traffic light | Substance | to pedestrian-only signal: degraded; merge with cross-street control: retained; convert to roundabout: lost | Not recorded (block cut off after T7) | Not recorded | FAILS, from the visible lost T7 |
| 28 | Traffic roundabout | Substance | to light-controlled: lost; to uncontrolled junction: lost; widen lanes: retained | HOLDS under Group A; PARTIAL under mixed scope | HIGH | FAILS |
| 29 | Thermostat | Identity | Transformation set empty in the addendum | Not recorded | Not recorded | UNDETERMINED |
| 30 | Parking meter | Substance | to free parking: lost; to parking sensor: degraded; T7 not recorded (block cut off) | Not recorded | Not recorded | FAILS, from the visible lost T5 |
| 31 | Vending machine | Substance | to arcade machine: lost; merge with payment kiosk: degraded; to open shelf: lost | HOLDS under Group A; PARTIAL under mixed scope | HIGH | FAILS |
| 32 | Recipe | Identity | substitute a key ingredient: degraded; reorder the steps: lost (entry cut off) | Not recorded (block cut off) | Not recorded | FAILS, from the visible lost T6 |
| 33 | Checkout queue | Identity, weakly held | switch to priority queueing: degraded; later entries not recorded | Not recorded (block cut off) | Not recorded | PARTIAL or FAILS (cut off after T5) |
| 34 | Houseplant | Substance | propagate by cutting: degraded (entry cut off); later entries not recorded | Not recorded (block cut off) | Not recorded | PARTIAL or FAILS (cut off after T5) |
| 35 | Book on a shelf | Substance | annotate throughout: retained; excise a chapter: degraded; translate: degraded | HOLDS under Group A; PARTIAL under mixed scope | HIGH | PARTIAL |
| 36 | Book of Psalms | Identity | No Group B entries recorded; T3 (reorder within a psalm), filed under Group A, is degraded | Not recorded (block cut off at T4) | Not recorded | PARTIAL or worse (cut off) |
| 37 | The gap | None declarable | remove the gap: destroyed, and the words lose separate identity; widen to a paragraph break: becomes a different feature. Group A entries are "retained-ambiguous" | UNDETERMINED (scope mixed) | LOW | UNDETERMINED (untestable, see CS-83) |

The paper clip (row 16) has no read card in addendum 1, so no anchor or result is recorded for it. Eight of the thirteen Invariant-Testing blocks in addenda 2 and 3 are incomplete: the soup, traffic light, parking meter, recipe, checkout queue, houseplant and Psalms blocks end mid-entry with no result, scope or confidence line, and the thermostat block lists an anchor and a granularity but no transformations. The Group A transformations that are visible are retained, with one exception: the Psalms' T3 is listed as Group A (semantics-preserving) yet degrades the anchor, so either it is misfiled or a Group A transformation can degrade. [?] Rung 0. Row 29's confirmations section says the thermostat "persists under Group B extension," but no transformation set backs that, so it is not tabulated as a result. The gap's Group A entries use a value, "retained-ambiguous," that Mechanism 7 does not define (retained, degraded, lost). [D] Rung 4. Registered in §XXXI as F29.

**A mismatch, resolved at v1.0 (F25).** The addenda split each transformation set into Group A (semantics-preserving) and Group B (semantics-extending) and report a scoped verdict, "PARTIAL under mixed scope." The A/B split and a scope field were added to Mechanism 7's output format at v0.3 (§XXII Part B, R13-h), and v1.0 decided that verdicts are reported per scope with the aggregation rule unchanged (§XXII Part B). Under that rule, any lost transformation gives FAILS under mixed scope. Of the sixteen rows whose aggregate can be determined (rows 17 to 28, 30 to 32 and 35), thirteen contain at least one lost transformation and would aggregate to FAILS, not PARTIAL; only the contact list, the stopwatch and the book aggregate to PARTIAL. Three more rows (33, 34, 36) are cut off before their result and could be PARTIAL or FAILS. The thermostat and the gap are UNDETERMINED. The split is a reasonable response to a real problem, since burning a chair or spoiling a soup is arguably not a test of whether its substance is preserved. The last column is the mixed-scope verdict computed by the rule; the strict (Group A) verdict is HOLDS in each row that reports it; the "Result as reported" column is the addenda's and is superseded where it says PARTIAL for a row with a lost transformation. [D] Rung 4, readable from §XXII and the addenda. Registered in §XXXI as F25.

**Uniformity.** Twelve rows have a complete recorded result with the same shape (all Group A retained, at least one Group B degraded or lost), and eleven of the twelve carry identical wording. The gap is the one recorded result of a different kind. A test that returns the same shape for a door, a calendar, a vending machine and a book has not yet discriminated between them. This may reflect how the Group B transformations were chosen. [R] Rung 2; whether it is a defect of the set or a real property of ordinary artifacts is [?] Rung 0.

**One anomaly, recorded as [?] Rung 0.** The contact list degrades under one Group B transformation (merge) and retains under the other two (schema extension, export). The addendum reads this either as a real third class of transformation (identity-destroying, a possible "Group C") or as an ordinary per-transformation verdict that §XXII already handles. It proposes the second reading pending more data, and the anomaly is not a candidate SG change. Under §XXII as written, the contact list is simply PARTIAL.

#### Special cases: the Book of Psalms and the gap

Both cases sit outside the ordinary corpus and were chosen to stress the SG at its edges.

**The Book of Psalms (row 36).** Read at collection level: Informational + Referential + Social substrate, Plural; Container, Bound and Connect in a three-way tie with Prescribe a strong fourth; Agency Present at collection level (Intent, Commitment, Utility, distributed across the composing community, Observation Absent); Compare, Recurse and Synchronization (encoded) also present. The anchor tested is Identity (the 150 psalms in canonical order). Sourcing: the textual form is Jewish (Masoretic), the form-type taxonomy is mainly 20th-century Western academic, and liturgical use spans Jewish, Christian and some Islamic traditions; coverage_type is transmission. It produced four findings (CS-78 to CS-81) and brought the encoding-systems cluster to 5 and the referential-container cluster to 4. Its Invariant-Testing block is cut off (see above).

**The gap (row 37).** The instance read is the space between "cat" and "sat." It was chosen because it might not be readable, and the result is a limit, not a clean read. Bound (Separating) is the only primitive that fits, and it fits as the entire system; all other primitives are Absent; Agency is trivially Absent; History is Absent; no preservation anchor can be declared, so Invariant-Testing returns UNDETERMINED with confidence LOW. The addendum rates it PARTIALLY-READABLE under §XX.5, failing the State-definable condition and passing Substrate-requiring; its entry for the third condition (Marker-separable) is not recorded. It produced four findings (CS-82 to CS-85). Three of them concern vocabulary: contentless structure (CS-82), the untestable-versus-untested distinction for UNDETERMINED (CS-83) and pure-bound systems (CS-84). CS-85 is a scope question: the gap's structure is entirely its effect on its neighbours, and no marker in §XXV describes that. The addendum offers two paths and leaves the choice to the author. Path 1 declares contentless structure outside the SG's readable range and sharpens the scope statement. Path 2 adds an effect-on-surroundings marker, which would bring about 15 delimiter systems (spaces, rests, punctuation, thresholds, borders) into range. The addendum recommends Path 1, and recommends adopting CS-83 whichever path is taken, because it does not depend on whether the gap is readable. Decided at v1.0: Path 1 is taken and CS-83 is applied (§XX.5, §XXII). [S] Rung 2 for the recommendation.

**Three points, settled at v1.0.** First, §XX.5 as written defines Partially-readable as "passes some but not all" conditions and Unreadable as "fails at least one," so a system that fails exactly one condition fits both values; the gap's classification is therefore not decided by the spec, and Path 1 versus Path 2 depends partly on that. Second, the read declares no anchor, but §XIV.14 lists five anchors (Substance, Identity, History, Relation, Possibility) and no "none" value, and marker 4 requires a declaration. Third, CS-83 contrasts the gap with the paper clip's anchor being UNDETERMINED for lack of a transformation set, and the status block calls the case #8 anomaly an UNDETERMINED anomaly; neither is supported by the addenda (the paper clip has no read card, and the case #8 anomaly was a Group B merge degradation). All three are settled: F34 by the disjoint values in §XX.5, F33 by §XIV.14, and the CS-83 evidence by rewriting it on the thermostat (untested) and the gap (untestable). [D] Rung 4. Registered in §XXXI as F33 and F34.

**Update from the purpose notes (CS-93, CS-98; staged, not adopted).** The notes read the gap as readable under any declared purpose: distance 1 for spelling, small but nonzero for meaning, a category boundary for grammar, pattern-dependent for rhyme, undefined with no purpose. If adopted, this is a third option beside Path 1 and Path 2: the gap is neither declared out of scope nor given an effect-on-surroundings marker, but classified by purpose-conditional readability, which would change §XX.5's conditions. It rests on one case and one reader and is a design choice. v1.0 took Path 1 (§XX.5), so this option is not used. [R] Rung 3. See §XXXIII.

#### Findings register (110 findings, final dispositions at v1.0)

Totals, counted from the row labels: CS-01 to CS-85 (corpus-expansion addenda) are 0 HIGH, 60 MEDIUM, 23 LOW and 2 confirmations (CS-31, CS-46), 85 in all. CS-86 to CS-110 (the purpose-metric handoff notes, registered at v0.3.1 and staged in §XXXIII) carry the notes' own labels: 12 HIGH, 4 MEDIUM, 7 "Below density" and 2 "State declaration", 25 in all. Overall: 12 HIGH, 64 MEDIUM, 23 LOW, 7 below density, 2 state declarations and 2 confirmations, 110 in all. The notes tag CS-92 [D] Rung 4, CS-103 [S] Rung 2 and every other finding [R] Rung 3. The addenda's own running totals do not reconcile with their finding IDs (the last checkpoint reads 53 MEDIUM and 18 LOW, which sums to 71 against 85 IDs); see §XXXI F30. The addenda tag their stated findings predominantly [R] Rung 3: the gap is readable from the cited section and the case, and the proposed fix is a design choice. Where the addenda refined a finding at a later case, the table shows the latest wording. Status is PENDING for every row; rows the addenda mark CONFIRMED record an instance count, not an applied change.

| ID | Case | Sev | Target | Finding | Proposed fix | v1.0 disposition |
|:---|:---|:---|:---|:---|:---|:---|
| CS-01 | Paper clip | LOW | §III | The zero-agency configuration (all five faces Absent) is permitted by "Agency is a slot, not a requirement" but never stated. All five faces are Absent in twelve of the twenty ordinary cases (the traffic light and houseplant are unresolved, see CS-32 and CS-70; the contact list, roundabout, thermostat, parking meter, vending machine and checkout queue have faces Present). Refined at the stopwatch: a zero-agency system may still produce output if the output passively reflects an external process | State that all five faces may be Absent; this is the default for passive physical objects; a zero-agency system may produce output that passively reflects an external process (a stopwatch display) | Applied to the Core (R16) |
| CS-02 | Paper clip | LOW | §XIV.16 | `coverage_type` has no value for reads with no tradition-sourced axis (direct observation) | Add `direct_observation`; for such reads coverage_type is N/A and the flag does not fire | Applied to the Core (R16) |
| CS-03 | Door | MEDIUM | §II or §IV | A system can have states (open, closed) and no Transform; the SG has no vocabulary for it. Refined at the chair: the property needs an internal configuration change, so the chair's occupied/unoccupied does not count | Add property Passive State: Present or Absent | Deferred: below §XX.6 (§XXIX) |
| CS-04 | Door | LOW | §XIII.1 | Named Composition 1 (Stateful system) is Harel-specific; a general stateful composition (Bound + Connect, optional Sync) is missing | Add a general composition; rename the Harel one. Reinforced by CS-52 | Queued for v1.1 (§XXIX) |
| CS-05 | Chair | MEDIUM | §IV Container | Container does not distinguish holding as categorizing from holding as physical support. Extended by CS-12, CS-15, CS-18 and CS-23 | Add Container sub-modes: Categorize, Support, Describe, Contain-list (Temporal-hold proposed under CS-23) | Queued for v1.1 (§XXIX) |
| CS-06 | Chair | MEDIUM | §XVI.1 (the handoff's O-9, §XXXI) | Primary element assumes one primary; the chair is co-load-bearing on Bound, Connect and Container, and later cases (staircase, dictionary entry, library catalog card, bus schedule, calendar, vending machine) tie as well; the vending machine is a four-way tie (Compare, Transform, Bound, Container). An arbitrary pick presented as a single value is the same defect class as an undeclared scope | Allow a list, ordered by a criterion declared in the read | Applied to the Core (R16) |
| CS-07 | Staircase | MEDIUM | §IV Bound, §XIII | No vocabulary for N bounds in sequence | Add Named Composition: Serial Bound | Deferred: below §XX.6 (§XXIX) |
| CS-08 | Staircase | MEDIUM | §IV Plan | Enabling function: the system enables a transformation in an external traverser without transforming itself | Add plan primitive Enable, pending Collapse Test and Evidentiary Density Standard. Further instances: roundabout (CS-40), thermostat (CS-46), recipe (CS-61), checkout queue | Deferred: below §XX.6 (§XXIX) |
| CS-09 | Staircase | LOW | cluster declaration | The staircase falls outside the minimal-physical-bound cluster (single Bound). The addendum cites §XXXII, which now exists (v0.3.1) but carries the cluster hypothesis test, not cluster declarations | Declare the cluster boundary; serial-bound objects form a separate cluster | Recorded (§XXVII, Clusters) |
| CS-10 | Dictionary entry | MEDIUM | §II Referential | Referential has only been tested with concrete (dojo) and modeled (Matrix) referents; a dictionary entry's referent is a meaning | Add Referential parameter `referent_kind`: Concrete, Modeled, Abstract | Queued for v1.1 (§XXIX) |
| CS-11 | Dictionary entry | MEDIUM | §IV Bound, §XIV.14 | Self-indexing Bound: the headword is both the entry's Bound and its referent | Add Bound parameter `indexical`: External, Self-indexing | Queued for v1.1 (§XXIX) |
| CS-12 | Dictionary entry | LOW | §IV Container | Describe: holds information about a referent; distinct from Categorize and Support. Refines CS-05 | Add Describe as a third sub-mode | Queued for v1.1 (§XXIX) |
| CS-13 | Phone contact list | MEDIUM | §IV Connect | Edges can point outside the system (a contact's relative who has no entry). Every earlier Connect had internal edges | Add Connect parameter `edge_reach`: Internal, External, Both | Rejected (§XXIX) |
| CS-14 | Phone contact list | MEDIUM | §IV Connect | Many contacts are isolated nodes; the SG has no vocabulary for sparse Connect | Add Connect parameter `edge_density`: Uniform, Sparse, Heavy-tailed | Deferred: below §XX.6 (§XXIX) |
| CS-15 | Phone contact list | LOW | §IV Container | Container without a bounded interior: membership with no boundary around each entry. Refines CS-05 | Container's hold does not require a Bound | Applied to the Core (R16) |
| CS-16 | Library catalog card | MEDIUM | §II Referential | Referential chain: card refers to book, book refers to subject | Add Referential parameter `referent_chain`: Single, Chained | Deferred: below §XX.6 (§XXIX) |
| CS-17 | Library catalog card | MEDIUM | §IV Bound | Positional Bound: identity is anchored by position (call number), unlike the headword's self-indexing | Add Bound parameter `anchor_type`: Internal, Positional, Self-indexing. Second instance: book on a shelf (CS-76) | Queued for v1.1 (§XXIX) |
| CS-18 | Library catalog card | LOW | §IV Container | Container-Describe with standardized fields; free-text and schema-constrained description are not distinguished. Refines CS-12 | Add `description_format`: Free, Schema-constrained | Deferred: below §XX.6 (§XXIX) |
| CS-19 | Bus schedule | MEDIUM | §IV Synchronization | Sync-encoding versus Sync-performing: the schedule encodes coordination without performing it. The pattern recurs in the calendar | Add Sync parameter `sync_role`: Performing, Encoding; or resolve through CS-08 (Enable). Instances: encoding in bus schedule, calendar and traffic light (CS-35); performing in the roundabout (CS-37) and the checkout queue (CS-64); encoding also in the recipe | Closed: reduces to the read's substrate and Agency declarations (§XXIX) |
| CS-20 | Bus schedule | MEDIUM | §II Referential | Event referent: the schedule refers to events, not objects or meanings. Extends CS-10 and CS-16 | Extend `referent_kind` to include Event | Queued for v1.1 (§XXIX) |
| CS-21 | Bus schedule | MEDIUM | §II Regulatory | Regulatory without enforcement: the schedule constrains behavior but enforces nothing | Add Regulatory parameter `enforcement`: Enforced, Encoded, Delegated. Four instances, all Encoded: bus schedule, traffic light, roundabout, parking meter (CS-34, CS-39, CS-50) | Deferred: below §XX.6 (§XXIX) |
| CS-22 | Calendar | MEDIUM | §IV Bound, §XIII | Nested Bound: days within weeks within months within years; the same bound type at several magnitudes. Connects to CS-07 | Add Named Composition: Nested Bound | Rejected (§XXIX) |
| CS-23 | Calendar | MEDIUM | §IV Container, §II | Temporal Container: the contents are positions in a cycle, not objects, meanings or events. Refines CS-05 and CS-20 | Add Container sub-mode Temporal-hold, or extend `referent_kind` | Deferred: below §XX.6 (§XXIX) |
| CS-24 | Calendar | LOW | §VI Rate | Cyclic Rate: time is a loop, not a line; Fluxion assumes linear change. The addendum's proposed resolution is a parameter (lighter than a fourth face), to be revisited if Cyclic recurs. Cyclic structure recurs in CS-33 and CS-43 | Add Rate parameter `rate_shape`: Linear, Cyclic | Closed: reduces to Recurse and Rate (§XXIX) |
| CS-25 | Stopwatch | MEDIUM | §IV Plan | Measurement: an operation that produces information about a quantity without altering it. None of the six plan primitives covers it. Passive like CS-08 | Add plan primitive Measure, or a Named Composition under §XIII; pending Collapse Test and Evidentiary Density Standard | Deferred: below §XX.6 (§XXIX) |
| CS-26 | Stopwatch | LOW | §VI Rate | Rate as the sole primary element, with no supporting Agency; tests whether "standalone axis" means load-bearing alone. Refines CS-01 | State in §VI that Rate may be primary in the absence of other primitives | Applied to the Core (R16) |
| CS-27 | Stopwatch | LOW | §II Referential | Duration as a referent kind: the interval between events, not an event or a position. Extends CS-10, CS-20, CS-23 | Extend `referent_kind` to include Duration | Queued for v1.1 (§XXIX) |
| CS-28 | Soup cooling | MEDIUM | §IV Transform | Undergone Transform: the system is transformed by physics, not by itself. Every earlier Transform case had the system as operator | Add Transform parameter `operator`: Self, External, Physics, Process-driven | Closed: reduces to the Agency declaration (§XXIX) |
| CS-29 | Soup cooling | MEDIUM | §IV Bound | Equilibrium as terminal Bound: reached, not declared; a physical attractor. Later confirmed by the thermostat's setpoint | Add Bound sub-mode Attractor | Queued for v1.1 (§XXIX) |
| CS-30 | Soup cooling | LOW | §IV Recurse | Physical Balancing Recurse driven by the environment, with no operator. Refines CS-28 | Add Recurse parameter `operator`, parallel to CS-28 | Closed: reduces to the Agency declaration (§XXIX) |
| CS-31 | Soup cooling | CONFIRMATION | §II Substrate | Substance plurality via a measured quantity (Physical + Informational temperature state) | None; positive confirmation | Closed: confirmation |
| CS-32 | Traffic light | MEDIUM | §III Agency, §II Passive State | Internal-trigger state change without Agency: the light changes its own state on a timer yet is not agentive. The addendum calls it the corpus's deepest finding so far; it challenges the Present/Absent binary | Add Capacity sub-distinction `capacity_kind`: Agentive, Scripted | Deferred: below §XX.6 (§XXIX) |
| CS-33 | Traffic light | MEDIUM | §IV Recurse | Bounded cyclic Recurse: a fixed-period cycle is neither Reinforcing nor Balancing. Connects to CS-24 | Add Recurse dimension `recurse_shape`: Linear, Cyclic (the addendum prefers a shape dimension over a third polarity) | Closed: reduces to Recurse and Rate (§XXIX) |
| CS-34 | Traffic light | LOW | §II Regulatory | Second instance of regulation without enforcement. Refines CS-21 | None beyond CS-21 | Deferred: below §XX.6 (§XXIX) |
| CS-35 | Traffic light | MEDIUM | §IV Synchronization | Third instance of Sync-encoding (bus schedule, calendar, traffic light). Refines CS-19 | None beyond CS-19; see density note below | Closed: reduces to the read's substrate and Agency declarations (§XXIX) |
| CS-36 | Traffic light | MEDIUM | §IV Transform, §III Agency | Timer as internal rate-generator; earlier rates were external. Possibly covered by CS-28's operator parameter. Connects to CS-25 | Covered by CS-28 if adopted; otherwise a Generate primitive | Closed: reduces to the Agency declaration (§XXIX) |
| CS-37 | Roundabout | MEDIUM | §IV Synchronization | A performing Sync: the participants perform it and no artifact encodes it. Bunraku (row 3) also performs its Sync, so the roundabout is not the first. With three encoding instances this makes four for the distinction | Adopt `sync_role`: Performing, Encoding (CS-19) | Closed: reduces to the read's substrate and Agency declarations (§XXIX) |
| CS-38 | Roundabout | MEDIUM | §III Agency | Distributed Agency: coordination emerges from independent agents with no controller | Add Agency mode Distributed. Second instance: checkout queue; refined by CS-65 (Emergent, Rule-governed) | Deferred: below §XX.6 (§XXIX) |
| CS-39 | Roundabout | MEDIUM | §II Regulatory | Third instance of regulation without enforcement. Refines CS-21 | Adopt `enforcement` (CS-21) | Deferred: below §XX.6 (§XXIX) |
| CS-40 | Roundabout | MEDIUM | §IV Plan, §IV Synchronization | Design-enables-performance: the geometry enables a Sync that drivers perform. Third instance of CS-08 (staircase, bus schedule, roundabout) | Advance Enable to the Collapse Test | Deferred: below §XX.6 (§XXIX) |
| CS-41 | Roundabout | LOW | §XV | Reversibility tag confirmed for a distributed system | None; positive confirmation | Closed: confirmation |
| CS-42 | Thermostat | MEDIUM | §IV Plan | Comparison against a setpoint: reads a value, compares it to a target, produces a decision. No primitive names it. Connects to CS-25 | Add plan primitive Compare, or a Named Composition (Controller: Measure + Compare + Transform + Recurse) | Deferred: below §XX.6 (§XXIX) |
| CS-43 | Thermostat | MEDIUM | §IV Recurse, §IV Bound | Setpoint-bounded oscillation: Balancing feedback that oscillates around its target instead of settling. Connects to CS-29 and CS-33 | Recurse parameter `convergence`: Convergent, Oscillating; or fold into Cyclic (CS-33) | Closed: reduces to Recurse and Rate (§XXIX) |
| CS-44 | Thermostat | MEDIUM | §III Agency | Two-layer Agency: a sensing layer and a switching layer with different Agency status; the SG's Agency is one state per system | Add optional marker 5b, Agency layers | Deferred: below §XX.6 (§XXIX) |
| CS-45 | Thermostat | LOW | §III Agency | Second instance of CS-32. Refines CS-32 | None beyond CS-32 | Deferred: below §XX.6 (§XXIX) |
| CS-46 | Thermostat | CONFIRMATION | §IV Plan | Enable and Measure co-occur as distinct operations; with Compare, all three candidates are present in one system | None; positive confirmation | Closed: confirmation |
| CS-47 | Parking meter | MEDIUM | §III Agency | Third instance of internal-trigger state change (traffic light, thermostat, parking meter) | Adopt `capacity_kind` (CS-32) | Deferred: below §XX.6 (§XXIX) |
| CS-48 | Parking meter | MEDIUM | §IV Plan | Second instance of Compare (elapsed time against paid duration) | Advance CS-42 | Deferred: below §XX.6 (§XXIX) |
| CS-49 | Parking meter | MEDIUM | §IV Bound | Time-bounded Bound: activates by elapsed time, not by structure or declaration. Connects to CS-29 | Add Bound parameter `bound_activation`: Structural, Declared, Attractor, Time-bounded; CS-78 proposes a fifth value, Canonical | Queued for v1.1 (§XXIX) |
| CS-50 | Parking meter | LOW | §II Regulatory | Fourth instance of regulation without enforcement. Refines CS-21 | None beyond CS-21 | Deferred: below §XX.6 (§XXIX) |
| CS-51 | Parking meter | MEDIUM | §II Substrate | Payment state as a transaction record, distinct from the meter's physical and regulatory substrate | Add Informational sub-type: Static, State-record, Transaction-ledger | Deferred: below §XX.6 (§XXIX) |
| CS-52 | Vending machine | MEDIUM | §IV Plan, §XIII | Multi-state machine with conditional transitions; the state structure has no vocabulary of its own. Connects to CS-04 | Add Named Composition State machine: Bound (state set) + Connect (transitions) + Compare (conditions) | Queued for v1.1 (§XXIX) |
| CS-53 | Vending machine | MEDIUM | §III Agency, §IV Plan | Input acceptance (receiving a signal) versus Observation (reading a substrate) | Clarify §III Observation as substrate-only; add an input-reception concept. Parallels CS-70 | Closed in part: marker 5 now separates Observation from Capacity; no input-reception concept is added |
| CS-54 | Vending machine | MEDIUM | §IV Container | Depleting Container: inventory decreases with use; every earlier Container was static | Add Container parameter `depletion`: Static, Finite-depleting, Regenerating | Deferred: below §XX.6 (§XXIX) |
| CS-55 | Vending machine | MEDIUM | §IV Plan | Third instance of Compare (thermostat, parking meter, vending machine) | Adopt Compare as a primitive or Named Composition, consistently with CS-08 and CS-25; see density note below | Deferred: below §XX.6 (§XXIX) |
| CS-56 | Vending machine | LOW | §II Substrate | Second instance of the transaction-ledger sub-type. Advances CS-51 | None beyond CS-51 | Deferred: below §XX.6 (§XXIX) |
| CS-57 | Vending machine | LOW | §III Agency | Fourth instance of internal-trigger state change. Confirmation only | None | Deferred: below §XX.6 (§XXIX) |
| CS-58 | Recipe | MEDIUM | §IV Plan, §XIII | Prescribed procedure for another agent: the recipe specifies the whole operation sequence and performs nothing. Distinct from Enable, which provides capability. Connects to CS-08 and CS-19 | Add Named Composition or primitive Prescribe (instruction sequence + dependency ordering) | Deferred: below §XX.6 (§XXIX) |
| CS-59 | Recipe | MEDIUM | §II Substrate, §XIV.14 | Template versus instance: the recipe is a pattern instantiable many times; its identity does not depend on any execution | Add a substrate or system-level property `instantiation`: Instance, Template | Deferred: below §XX.6 (§XXIX) |
| CS-60 | Recipe | MEDIUM | §IV Connect | Logical-dependency ordering: step N+1 requires step N, which is neither physical adjacency nor serial Bound | Add Connect parameter `ordering`: Physical, Logical, Causal (Chronological added by CS-63) | Closed: reduces to Directed Relation (§XXIX) |
| CS-61 | Recipe | LOW | §IV Enable | Fourth Enable instance (staircase, bus schedule, roundabout, recipe). Reinforces CS-08 | None beyond CS-08 | Deferred: below §XX.6 (§XXIX) |
| CS-62 | Recipe | LOW | §IV Plan | Measure and Compare embedded by prescription: the recipe specifies measurements and comparisons the cook performs. Extends CS-58 | None beyond CS-58 | Deferred: below §XX.6 (§XXIX) |
| CS-63 | Checkout queue | MEDIUM | §IV Connect, §IV Plan | FIFO as a distinct ordering type: chronological with a fairness rule. Connects to CS-60 | Add Connect `ordering` value Chronological, or a Named Composition Queue | Closed: reduces to Directed Relation (§XXIX) |
| CS-64 | Checkout queue | MEDIUM | §IV Synchronization | Performing Sync has two sub-kinds: the roundabout's is emergent, the queue's is rule-governed. Extends CS-19 | Add `performing_kind`: Emergent, Rule-governed | Deferred: below §XX.6 (§XXIX) |
| CS-65 | Checkout queue | MEDIUM | §III Agency | Rule-governed distributed agency, against the roundabout's emergent kind. Refines CS-38 | Add `distributed_kind`: Emergent, Rule-governed | Deferred: below §XX.6 (§XXIX) |
| CS-66 | Checkout queue | MEDIUM | §XIV | Fairness as a structural property: FIFO distributes service order by an explicit principle | Add a read-rule property Fairness criterion: None, FIFO, Priority-based, Weighted | Deferred: below §XX.6 (§XXIX) |
| CS-67 | Checkout queue | MEDIUM | §II Substrate | Social substrate: an emergent, observable structure with no physical artifact constituting it. Second instance with the Psalms (CS-80) | Add a fifth substrate base type Social, pending density | Deferred: below §XX.6 (§XXIX) |
| CS-68 | Houseplant | MEDIUM | §IV Transform | Irreversible growth: monotonic, unlike the reversible soup. Connects to CS-28 and §XV | Add Transform parameter `reversibility`: Reversible, Irreversible | Rejected (§XXIX) |
| CS-69 | Houseplant | MEDIUM | §IV Recurse, §XIII | Biological self-maintenance: Balancing Recurse where the system is the operator of its own regulation, distinct from the soup (no operator) and the thermostat (designed mechanism) | Add Recurse parameter `self_maintenance`, or a Named Composition Autopoietic system | Deferred: below §XX.6 (§XXIX) |
| CS-70 | Houseplant | MEDIUM | §III Agency | Responsiveness without Observation: the plant responds to light and gravity with no representation of them. Connects to CS-53 | Clarify §III Observation as representation-based, or add `responsiveness`: Observational, Non-observational | Deferred: below §XX.6 (§XXIX) |
| CS-71 | Houseplant | MEDIUM | §II Substrate | Biological substrate as a candidate fifth base type: self-maintaining, self-reproducing organization. Connects to CS-67 | Add substrate base type Biological, pending density | Deferred: below §XX.6 (§XXIX) |
| CS-72 | Houseplant | LOW | §XV | Irreversible tag confirmed for biological growth | None; positive confirmation | Closed: confirmation |
| CS-73 | Book on a shelf | MEDIUM | §II Substrate | Co-instantiated substrates: the text is the ink on paper, not a separable layer, unlike earlier dual-substrate cases | Add substrate parameter `substrate_relation`: Separate, Co-instantiated | Deferred: below §XX.6 (§XXIX) |
| CS-74 | Book on a shelf | MEDIUM | §IV Container | Container-Describe at 3 instances (dictionary entry, library card, book); the addendum marks density met | Adopt Describe as a Container sub-mode (CS-12); see density table | Queued for v1.1 (§XXIX) |
| CS-75 | Book on a shelf | MEDIUM | §XIX.2, §XXVII | Referential-container cluster reaches 3 members (dictionary entry, library card, book); the addendum declares it. It cites §XXXII, which now exists (v0.3.1) but carries the cluster hypothesis test, not cluster declarations | Declare the cluster; see Clusters | Recorded (§XXVII, Clusters) |
| CS-76 | Book on a shelf | LOW | §XIV.14, §XIV.12 | Shelf position as an assigned, external Bound; second instance of positional Bound (library card, book). The addendum's text also calls it a third instance. Refines CS-17 | None beyond CS-17 | Queued for v1.1 (§XXIX) |
| CS-77 | Book on a shelf | LOW | §II Substrate | Zero-agency confirmation (the twelfth case with all five faces Absent) | None | Closed: confirmation |
| CS-78 | Book of Psalms | MEDIUM | §IV Bound | Canonical order as a structural Bound: fixed by authoritative tradition, not by structure, declaration or physics. Connects to CS-49 and CS-17 | Add `bound_activation` value Canonical (CS-49), or a property Canonical Fixity | Queued for v1.1 (§XXIX) |
| CS-79 | Book of Psalms | MEDIUM | §IV Container | Form classification is applied by readers, not carried by the psalms: an external taxonomy, unlike the internal ATG family partition | Add Container parameter `taxonomy_source`: Internal, External; or treat it as a property of the read | Deferred: below §XX.6 (§XXIX) |
| CS-80 | Book of Psalms | LOW | §II Substrate | The liturgical community as social substrate; second instance of CS-67 | None beyond CS-67 | Deferred: below §XX.6 (§XXIX) |
| CS-81 | Book of Psalms | MEDIUM | §XXV marker 15 | Collection as category at scale: a fully enumerated category of 150 | Add `category_size`: Open, Bounded, Enumerated | Deferred: below §XX.6 (§XXIX) |
| CS-82 | The gap | MEDIUM | §XXV marker set | Boundary without content: every marker assumes positive content; a system that is only its bound is readable in outline, not in full | Scope decision (see the special cases); not a design choice | Applied as a scope statement (§XX.5) |
| CS-83 | The gap | MEDIUM | §XXII Mechanism 7 | Untestable versus untested: UNDETERMINED covers both a missing transformation set (fixable with data) and no declarable anchor (a scope declaration) | Add two kinds of UNDETERMINED to Mechanism 7's output vocabulary; the addendum recommends this whichever scope path is chosen | Applied to the Core (R16) |
| CS-84 | The gap | MEDIUM | §IV Bound | Pure-bound systems: Bound is the entire system, where it was always one feature before | Add Bound parameter `bound_completeness`: Partial, Complete; or a single-member Named Composition Separator | Closed: not adopted under gap Path 1 (§XX.5) |
| CS-85 | The gap | MEDIUM | §XXV markers, §XIV | The marker that is not about the system: the gap's structure is its effect on adjacent systems, and no marker describes that | Reading A: add a read-rule property `effect_on_surroundings`. Reading B: declare the gap Unreadable. The addendum calls this a scope decision and leaves it to the author | Closed: not adopted under gap Path 1 (§XX.5) |
| CS-86 | Distance | HIGH | §XX | The SG has no metric. Relation records that A connects to B, not how far apart they are, how strongly A acts on B, or what it costs to turn one into the other; the gap case could not be placed for this reason | Add a system-level property Metric with values Euclidean, Manhattan, Geodesic, Capability, Custom, Undeclared; when Undeclared the read returns DISTANCE: UNDEFINED. The purpose metric (§XXXIII) is one value | Staged (§XXXIII) |
| CS-87 | Distance | HIGH | §IV Relation | Relation is binary, present or absent: a graph without edge weights | Add a Relation parameter weight: Unweighted or Weighted; Weighted requires a metric declaration (CS-86); the weight is the cost function c | Staged (§XXXIII) |
| CS-88 | Purpose | HIGH | §XIV | A relation's weight is not intrinsic to the pair; it depends on which operations the observer admits, which depends on purpose | Add a read-rule property Purpose with values Declared, Regressive, Circular, Absent; when Declared it is stated as P = (T, R, c, μ, τ, λ) | Staged (§XXXIII) |
| CS-89 | Purpose | Below density | §XIII | Purposes nest; each layer filters the operation set of the layer below. Termination modes parallel the Justification Chain (§XIII.5) | Add a Named Composition Purpose Chain: Recurse (Direct) + Bound + Termination mode. One instance | Staged (§XXXIII) |
| CS-90 | Purpose | Below density | §XIV, §XXX | Null purpose: operations fire and outcomes accumulate but nothing coheres (Drift: direction absent; Aimlessness: target absent; Indifference: valence absent); distance is undefined | Extend the Purpose property (CS-88) with Absent; add a note to §XXX | Staged (§XXXIII) |
| CS-91 | Purpose | Below density | §IV | Purpose is generated, not given: curiosity drives experience, experience produces self-awareness, self-awareness yields purpose; the chain closes a loop with CS-89 | Add a Named Composition candidate Purpose Generation (Curiosity + Experience + Self-awareness) | Staged (§XXXIII) |
| CS-92 | Purpose | HIGH | §XX, §XXIV | Distance is the cheapest path through an admitted operation set. Forward: d_Ω(A, B) is the least total cost of a sequence of operations in Ω carrying A to B. Inverse: Ω* is the operation set whose distance best matches the observed distance | Add the formal definition. The note tags it [D] Rung 4 as a definition | Staged (§XXXIII) |
| CS-93 | Purpose | HIGH | §XX.5, §XXX | Every distance is defined relative to a purpose; change the purpose and the distance changes, and both answers are true | Update §XX.5; add the gap as an illustration in §XXX | Staged (§XXXIII) |
| CS-94 | Purpose | Below density | §XX | The cost function c is not intrinsic to any operation; it belongs to the purpose declaration | Add a note under Metric | Staged (§XXXIII) |
| CS-95 | Purpose | Below density | §XIV | A purpose without a termination condition τ cannot produce a metric (complete: yes; open: no; circular: τ is the initial state, so yes but uncorrectable) | Add a note under the Purpose entry | Staged (§XXXIII) |
| CS-96 | Purpose | Below density | §XIV | The relevance function R filters which operations contribute to the metric; irrelevant operations exist but do not affect distance | Add a note under the Purpose entry | Staged (§XXXIII) |
| CS-97 | Purpose | Below density | §XIII.5 | The purpose chain terminates in Foundational, Regressive or Circular mode, the same structure as the Justification Chain | Extend §XIII.5 with a companion entry for the Purpose Chain | Staged (§XXXIII) |
| CS-98 | The gap | HIGH | §XXX, §XXVII | The gap is readable under any declared purpose: distance 1 for spelling, small but nonzero for meaning, a category boundary for grammar, pattern-dependent for rhyme, UNDEFINED with no purpose | Update §XXX; record purpose-conditional readability for the gap. Bears on the scope decision (CS-82, 84, 85) | Staged (§XXXIII) |
| CS-99 | Cost and force | HIGH | §VI, §XX | The cost function c is a vector over §VI's four Cost faces (Absolute, Opportunity, Transaction, Attention); the scalar metric is its time projection and the vector is the path diagnostic | Make the §VI Cost axis the source of c's components | Staged (§XXXIII) |
| CS-100 | Cost and force | HIGH | §XX | The SG has no vocabulary for the force behind a purpose. Four factors (Drive, Willingness, Hope, Reward) multiply, because a zero on any one collapses pursuit; the note relates this to expectancy-value theory (Vroom, 1964, attributed from model memory, unverified, [S] Rung 2) | Add a system-level property Purpose Force: M_S(P) = drive × willingness × hope × reward; additive models not supported | Staged (§XXXIII) |
| CS-101 | Cost and force | HIGH | §XIV | Nominal distance d_P and effective distance d*_S(P) = d_P / M_S(P) are distinct and both honest | Add a read-rule property Effective distance; report both when the system is purposive | Staged (§XXXIII) |
| CS-102 | Cost and force | MEDIUM | §XX | Reward has intrinsic and reciprocal components; reciprocal reward has magnitude, probability, delay and a reciprocity ratio | Extend Reward (CS-100): reward = intrinsic + discounted reciprocal; reciprocal requires declaring the counterparty | Staged (§XXXIII) |
| CS-103 | Cost and force | MEDIUM | §XX | Reward is discounted by delay: present value = reward × e^(−λt), with λ declared per system | Add λ to the purpose tuple | Staged (§XXXIII) |
| CS-104 | Cost and force | MEDIUM | §XIII, §XXIV | Purpose structure, force, nominal distance, effective distance, behavior and outcome form a six-layer stack, with layer 6 feeding layer 2 | Add a Purpose Stack as a Named Composition or formula entry; one instance | Staged (§XXXIII) |
| CS-105 | Cost and force | MEDIUM | §XXX | Drift is the purpose loop running without convergence, not the absence of purpose | Add a note to §XXX | Staged (§XXXIII) |
| CS-106 | SG self-read | HIGH | §XIV | The termination mode of a purpose chain (Foundational, Regressive, Circular) is not declared anywhere, so a regressive chain reads like a foundational one from inside and d*_S(P) cannot be interpreted | Add a read-rule property Purpose Chain Termination (PCT), required for purposive systems and N/A for non-purposive ones | Staged (§XXXIII) |
| CS-107 | SG self-read | State declaration | §XXX | Read through the purpose metric, the SG's own purpose chain is regressive: τ is undefined, the target moves with each fold, and unadopted findings accumulate faster than they resolve | The author confirms or refutes the finding | Confirmed as history; closed by τ (§XXX) |
| CS-108 | SG self-read | HIGH | §XXIV | Any question can be run as a purpose tuple with force, distance and PCT; the note offers a reusable template | Add a Question Read as a specialization of the formula, with the template as its output format (O-37: specialization or a distinct read kind) | Staged (§XXXIII) |
| CS-109 | SG self-read | HIGH | §XX | The pursuit condition needs an abandonment threshold τ_S that no entry defines; the self-read suggests it is set per system-purpose pair | Add a system-level property τ_S, declared not discovered; the read returns UNDECLARED when absent | Staged (§XXXIII) |
| CS-110 | SG self-read | State declaration | §XXX | The SG can be a declared finite project (Path 1: declare τ), a declared living grammar (Path 2: regress by design) or silent about it (Path 3: the current state, which the note calls the only structurally dishonest path) | The author chooses Path 1, 2 or 3 | Decided: Path 1 (§XXX) |

#### Density claims in the addenda, checked against §XX.6

The final report declares seven findings "density-confirmed." §XX.6 sets different minimums by element type (new primitive 5+, new mode 3+ plus the Collapse Test, new property 3+, new composition rule 3+) and a witness standard: an instance is independent only if it comes from a different domain or tradition.

| Finding | Addenda's final count | Element type implied | §XX.6 minimum | Reading |
|:---|:---|:---|:---|:---|
| Sync `sync_role` (CS-19, 35, 37, 64) | 5 (the addendum's note reads "4 encoding + 2 performing overlap") | Parameter | 3+ | Encoding has 4 (bus schedule, calendar, traffic light, recipe), Performing has 2 (roundabout, checkout queue); the Performing value is below 3. [?] |
| Regulatory `enforcement` (CS-21, 34, 39, 50) | 3 (4 in addendum 2) | Parameter | 3+ | All instances are Encoded; Enforced and Delegated have none. The finding supports "regulation can be unenforced," not the three-valued parameter. |
| Enable (CS-08, 40, 61) | 5 (staircase, bus schedule, roundabout, recipe, checkout queue) | New plan primitive | 5+ | Meets the number if all five are accepted. The later instances stretch the definition (CS-08 is enabling a transformation in an external traverser; the queue "enables fair access"), and the Collapse Test is outstanding. |
| Compare (CS-42, 48, 55) | 3 | New plan primitive | 5+ | Below the primitive minimum. The addendum itself cites the property-or-mode threshold for this finding. |
| `capacity_kind` (CS-32, 45, 47, 57) | 3 (4 in addendum 2) | Parameter | 3+ | All instances are automatic machines of one class. Whether that counts as independent domains is [?]. |
| Container-Describe (CS-12, 18, 74) | 3 (dictionary entry, library card, book) | Sub-mode | 3+ plus Collapse Test | Meets the number; all three are information-bearing reference artifacts, and the Collapse Test has not been run. |
| Referential-container cluster (CS-75) | 3, the same three systems | Cluster | None stated | Counted as a separate addition though it rests on the same instances as Container-Describe. |

Below density per the addenda: Measure (2, though addendum 2 lists the stopwatch, parking meter and thermostat), Prescribe (1), Autopoietic (1), Social substrate (2: checkout queue, Psalms), Biological substrate (1), Template as a property (1), Distributed Agency (2). None of the candidate primitives has been through the Collapse Test. [D] Rung 4 for the thresholds and counts, which are readable from §XX.6 and the addenda; whether the addenda's domain calls satisfy the witness standard is [?] Rung 0. Registered in §XXXI as F31, F32 and F35.

#### Density claims in the purpose notes, checked against §XX.6

The notes mark twelve findings "adoptable," most with density "N/A" (system-level, parameter, property, formal definition, invariant, illustration, structural). §XX.6 has no N/A row: a new system-level property needs 2+ instances, a new property 3+, a new derived read 2+, and the witness standard applies.

| Finding | Element type implied | §XX.6 minimum | Instances in the notes | Reading |
|:---|:---|:---|:---|:---|
| CS-86 Metric | New system-level property | 2+ | 1 (the gap) | Below the minimum |
| CS-87 Relation weight | Parameter on a primitive (no row; the property row, 3+, is the nearest) | 3+ | 1 | Below the minimum |
| CS-88 Purpose | New read-rule property | 3+ | 1 | Below the minimum |
| CS-100 Purpose Force | New system-level property | 2+ | 1 | Below the minimum |
| CS-101 Effective distance | New read-rule property or derived read | 3+ or 2+ | 1 | Below the minimum |
| CS-106 PCT | New read-rule property | 3+ | 1 (the SG's own read) | Below the minimum |
| CS-109 τ_S | New system-level property | 2+ | 1 (the SG's own read) | Below the minimum |
| CS-92, 93, 98, 99 | A definition, an invariant statement, an illustration and a mapping of existing Cost faces | None applies | 1 each | Not new elements; they change definitions or examples, so §XX.6 does not rule on them |
| CS-108 Question template | A specialization or a third read kind | No row | 1 | Read kinds number 2 (§VIII); a third needs its own ruling (O-37) |

Every instance is one case read by one reader (the gap, the SG itself, and two hypothetical worked examples that the notes tag illustrative, not empirical). The seven findings that add an element with a §XX.6 minimum are each at one instance against minimums of 2 or 3. The eleven findings the notes label below density are at one instance against 3. [D] Rung 4 for the thresholds and counts, which are readable from §XX.6 and the notes; whether any instance is independent is [?] Rung 0. Registered in §XXXI as F37.

#### What the twenty cases and two special cases show

- **Corpus bias.** 77 findings in the 20 ordinary cases is about 3.9 per case, rising in the later, more complex cases; the two special cases add 8 more (85 in all). The addenda read this as confirming the corpus-bias hypothesis, with a nuance: no finding contradicted a primitive, and every ordinary-case finding sits at the sub-primitive level or at the edge of the primitive set. [S] Rung 2: the rate is readable, the interpretation is the author's.
- **Sub-primitive structure.** The largest category is parameters, sub-modes and sub-types on existing primitives (Container, Bound, Connect, Referential, Sync, Regulatory, Rate, Recurse, Transform, Substrate). [S] Rung 2.
- **Missing operations.** The final report names five candidate operations the six primitives do not: Enable (5), Measure (2), Compare (3), Prescribe (1) and Autopoietic (1). It reads the first three as passive with respect to their targets and infers that the SG assumed every operation changes something. [S] Rung 1: that inference is the author's, and only Enable reaches the §XX.6 primitive number.
- **Operator-less structure.** CS-28 to CS-30, CS-32, CS-36, CS-47 and CS-68 to CS-70 concern systems whose operations have no agentive operator or whose operator is the system itself. [S] Rung 2.
- **Cyclic and oscillating structure.** CS-24, CS-33 and CS-43 converge on one shape distinction. [R] Rung 3.
- **Agency challenges.** CS-32, CS-38, CS-44, CS-53, CS-65 and CS-70 each strain the single-state Agency assumption. [R] Rung 3.
- **New substrate candidates.** Social (CS-67, CS-80), Biological (CS-71) and a Template property (CS-59). All are below density.
- **A different class of finding.** The gap is the first case to produce a scope question rather than a sub-primitive refinement. The addendum states that the frame held for the ordinary cases and that the gap asks what the SG is for. [S] Rung 2.
- **Candidate Named Compositions.** Serial Bound (CS-07), Nested Bound (CS-22), general Stateful system (CS-04), State machine (CS-52) and, per CS-58 and CS-69, Prescribe and Autopoietic system in composition form. If the first four were admitted, §XIII would grow from 5 to 9. Each needs the Collapse Test and the Evidentiary Density Standard.
- **Confirmations.** The addenda record 34 positive confirmations across the 20 ordinary cases. [M] sourced to the addenda.

#### Decisions the addenda leave to the author

For the corpus findings, the final report offers three paths: adopt the seven density-confirmed additions in place (about one session); run a second 20-case expansion aimed at the below-density candidates; or run the ATP and Collapse Test on the five candidate primitives to separate genuine primitives from compositions. For the gap, the choice between Path 1 and Path 2 above. The report also notes about 15 candidate findings that each need one more instance. No decision is recorded in the addenda. [M] sourced to the addenda.

#### Clusters

The addenda declare seven clusters, each at 3 to 5 members: **minimal-physical-bound** (paper clip, door, chair), **encoding-systems** (bus schedule, calendar, traffic light, recipe, and the Psalms after the special case), **enabling-systems** (staircase, bus schedule, roundabout, recipe, checkout queue), **internal-timed-machine** (traffic light, thermostat, parking meter, vending machine), **control-systems** (thermostat, parking meter, vending machine), **measurement-instruments** (stopwatch, parking meter, vending machine) and **referential-container** (dictionary entry, library card, book on a shelf, and the Psalms). Candidates named in the addenda and still below the addenda's density bar: traversal-path (staircase), relational-network (contact list), temporal-container (calendar), nested-scale-bound (calendar), passive-physical-process (soup), performing-coordination (roundabout, checkout queue), multi-state-machine (vending machine), transaction-ledger-systems (parking meter, vending machine), prescriptive-artifacts (recipe, Psalms), distributed-agency (roundabout, checkout queue), rule-governed-coordination (checkout queue), autopoietic-systems (houseplant), canonical-collections (Psalms), social-substrate (checkout queue, Psalms) and pure-boundary systems (the gap). The addenda's status lines give inconsistent candidate counts (5, 12 and 13) against these lists.

Three cautions. First, §XX.6 sets no minimum for declaring a cluster; the addenda use 3 as their bar, which is a working choice. [D] Rung 4. Second, the vending machine's place in measurement-instruments rests on a Measure the addendum calls possibly implicit, and the internal-timed-machine profile lists Recurse as present while the vending machine's read marks Recurse correctly absent. [D] Rung 4. Third, overlap is heavy: the parking meter and the vending machine each sit in three clusters, and the Psalms in four. The addenda conclude that the cluster structure is a graph with heavy overlap, not a tree or a partition, and recommend a cluster-graph model. That recommendation is queued for v1.1 (§XXIX). [S] Rung 2.

## XXVIII. THE COLLAPSES APPLIED — HISTORY

Fourteen collapses across three passes.

### Pass 1 — 7 collapses

| # | Collapse | Before | After |
|:---|:---|:---|:---|
| 1 | **Utility modes** | 3 flat | 1 base + 2 sub-modes |
| 2 | **Bound modes** | 3 flat | 1 base + 1 sub-aspect + 1 mode |
| 3 | **Connect modes** | 4 flat | 3 dimensions |
| 4 | **Depth faces** | 4 flat | 2 dimensions |
| 5 | **Register sub-modes** | 4 flat sub-modes | 2 modes + parameters |
| 6 | **Galois Pair** | 5th named composition | Adjoint Pairing + Closure |
| 7 | **Disjunction** | 6th composition rule | Connect type |

### Pass 2 — 5 collapses

| # | Collapse | Before | After |
|:---|:---|:---|:---|
| 8 | **Co-activity** | 4 properties | 1 property (layered) |
| 9 | **Relation modes** | 4 flat | 2 base + 1 compound + 1 parameter |
| 10 | **Rate faces** | 5 flat | 3 faces |
| 11 | **Deep/Surface Read** | Distinct read kind | Parameter on Foundation Read |
| 12 | **Endoporeutic Direction** | 17th read-rule property | Mode of Nesting-as-scope |

### Pass 3 — 2 collapses

| # | Collapse | Before | After |
|:---|:---|:---|:---|
| 13 | **Substrate types** | 7 flat | 4 base + 3 sub-types |
| 14 | **Read kinds** | 3 | 2 |

---

> **EXTENSION E7: LIMITS AND CANDIDATES** · About 24 KB · Addresses: §XXIX, §XXX
>
> **LOAD WHEN:** Before you claim what the SG can or cannot do, before you propose an addition (what was rejected, queued or deferred, and why), or when someone asks what the SG's purpose and finish line are.
>
> **SKIP WHEN:** You are reading a system.
>
> **NEEDS:** the Core.

## XXIX. PARKED CANDIDATES AND REJECTIONS

| Item | Status | Tag | SDR |
|:---|:---|:---:|:---:|
| **Differential Read (Saussure)** | Rejected by ATP — failed 8 of 10 phases | [D] Rung 4 | LOW |
| **Substrate Shape** | Folded with [S] tag | [S] Rung 1 | LOW |
| **Primitive Parameter dimension** | Folded with [S] tag | [S] Rung 1 | LOW |
| **Foundation cascade** | Folded with [S] tag | [S] Rung 0 | LOW |
| **Substrate type list** | Folded with [S] tag | [S] Rung 2 | LOW |
| **Agency face groups** | Folded with [S] tag | [S] Rung 2 | LOW |
| **Readable Scope** | Folded with [S] tag | [S] Rung 2 | LOW |
| **Iatrogenic Corruption (from ADVERSARIA)** | Not adopted — single instance, declined by the density standard | [D] Rung 4 (the decline itself) | MEDIUM |
| **Adoption Cost** | Folded with [S] tag | [S] Rung 1 | LOW |
| **Recurse Inductive mechanism** | Folded with [S] tag | [S] Rung 1 | LOW |
| **Relation Dominance** | Folded with [S] tag | [S] Rung 1 | LOW |
| **Self-consuming → Reinforcing tendency** | Folded with [S] tag | [S] Rung 1 | LOW |
| **Enable, Measure, Compare, Prescribe, Autopoietic (candidate plan primitives or compositions, CS-08, CS-25, CS-42, CS-58, CS-69)** | Final disposition in Decisions at v1.0 (below) | [S] Rung 1 | MEDIUM |
| **Serial Bound and Nested Bound (new Named Compositions, CS-07, CS-22), general Stateful system (CS-04), State machine (CS-52)** | Final disposition in Decisions at v1.0 (below) | [S] Rung 1 | MEDIUM |
| **Passive State (new property, CS-03)** | Final disposition in Decisions at v1.0 (below) | [S] Rung 1 | MEDIUM |
| **New parameters and sub-modes on Container, Bound, Connect, Referential, Synchronization, Regulatory, Rate, Recurse, Transform and Substrate (CS-05, 10 to 21, 23, 24, 27 to 30, 33, 43, 49, 51, 54)** | Final disposition in Decisions at v1.0 (below) | [S] Rung 1 | MEDIUM |
| **Invariant-Testing aggregation under mixed scope, a possible Group C, and a multi-element Primary (CS-06)** | Per-scope verdicts decided at v1.0 (§XXII Part B); multi-element Primary (CS-06) applied (§XVI.1); a Group C is deferred | [S] Rung 1 | MEDIUM |
| **Agency refinements: `capacity_kind`, Distributed mode, Agency layers, input acceptance (CS-32, 38, 44, 53)** | Final disposition in Decisions at v1.0 (below) | [S] Rung 1 | MEDIUM |
| **Cluster-graph model (overlapping clusters)** | Final disposition in Decisions at v1.0 (below) | [S] Rung 1 | MEDIUM |
| **New substrate types and properties: Social, Biological, Template, co-instantiated (CS-59, 67, 71, 73, 80)** | Final disposition in Decisions at v1.0 (below) | [S] Rung 1 | MEDIUM |
| **Bound, Container and category refinements from the Psalms: Canonical bound, external taxonomy, category size (CS-78, 79, 81)** | Final disposition in Decisions at v1.0 (below) | [S] Rung 1 | MEDIUM |
| **Untestable versus untested UNDETERMINED (CS-83)** | Final disposition in Decisions at v1.0 (below) | [S] Rung 1 | MEDIUM |
| **Contentless structure: effect-on-surroundings marker versus declaring it out of scope (CS-82, 84, 85)** | Final disposition in Decisions at v1.0 (below) | [?] Rung 0 | MEDIUM |
| **Fairness criterion as a read-rule property (CS-66)** | Final disposition in Decisions at v1.0 (below) | [S] Rung 1 | MEDIUM |
| **Purpose metric and its additions (CS-86 to CS-110)** | Final disposition in Decisions at v1.0 (below) | [R] Rung 3 | MEDIUM |
| **Non-Western family entries, broader primitive grounding, Anti-Hegemonic Check as a system-level property (R13-l, m, n)** | Final disposition in Decisions at v1.0 (below) | [S] Rung 2 | MEDIUM |

### Decisions at v1.0 (freeze)

Every finding has a final disposition (last column of the findings register in §XXVII). Counts: 7 applied to the Core, 2 recorded, 2 decided, 19 closed, 3 rejected, 14 queued for v1.1, 23 staged, 40 deferred, 110 in all.

**Rejected (3).**

| Finding | Reason |
|:---|:---|
| CS-13 External edges | Reduces to the Referential substrate (§II): an edge to something outside the system is what Referential means. [R] Rung 2 |
| CS-22 Nested Bound | Reduces to Bound plus Nesting-as-scope (§XIV.2). The calendar and the Psalms stay as worked examples. [R] Rung 2 |
| CS-68 Reversibility on Transform | §XV already tags each read Reversible or Irreversible; the addenda's own CS-72 says the tag captures the houseplant. [R] Rung 2 |

**Closed by reduction (11 findings, no element needed).** Each has a named alternative reading. [R] Rung 2.

| Finding | Why it needs no new element |
|:---|:---|
| Sync role (CS-19, 35, 37) | Where a Sync is carried follows from the read's declarations: carried in an artifact or device (an Informational or Regulatory substrate) it is encoded; carried in the behavior of agents (§III) it is performed |
| Cyclic shape (CS-24, 33, 43) | Oscillation around a setpoint is Balancing Recurse (§IV); a cyclic Rate is the Frequency face of Rate (§VI), how often, over a Recurse |
| Operator (CS-28, 30, 36) | Whether a Transform or Recurse has an agentive operator is the Agency declaration (§III): faces Absent means no agentive operator; Self-referential means the system is its own. A designed process (a traffic light's timer) versus a natural one (cooling soup) is the Regulatory versus Physical substrate (§II) |
| Ordering (CS-60, 63) | Ordering is a Directed Relation (§II) over a substrate whose spatial or temporal property supplies the kind |

**Queued for v1.1 (14 findings).** These meet or nearly meet §XX.6. Under the freeze nothing is admitted; admission needs a version bump.

| Candidate | Findings | Evidence | Unmet condition |
|:---|:---|:---|:---|
| Bound provenance (what fixes the bound: Structural, Declared, Attractor, Time-bounded, Positional, Self-indexing, Canonical) | CS-11, 17, 29, 49, 76, 78 | Seven systems; most values at 1 to 2 instances | Collapse Test Q3; each value tagged [S] Rung 1 |
| Referent kind (Concrete, Modeled, Abstract, Event, Duration) | CS-10, 20, 27 | Five values across four systems | Show it is not just the referent's own §II profile; Collapse Test Q3 |
| Container sub-modes Categorize and Describe | CS-05, 12, 74 | Describe at 3, all reference artifacts | One instance outside reference artifacts; Collapse Test Q2 |
| Stateful system with Sync optional | CS-04, 52 | Door, vending machine, thermostat, traffic light | A verified grounding for plain finite-state machines |
| Cluster-graph model (overlapping clusters; a model change, no finding ID) | none | Overlap observed in the ordinary cases (parking meter, vending machine each in three clusters) and in the Psalms; the §XXXII hypothesis test's second branch | The Collapse Test and a decision on §XIX.2's partition wording |

**Deferred (40 findings).** One or two instances against minimums of 3 or 5, so below §XX.6. No further reads are planned under the freeze; the findings stay in §XXVII as the evidence base. They include the five candidate operations:

| Candidate | Recorded instances | Preliminary Collapse Test Q4 ([S] Rung 1, not a completed run) |
|:---|:---|:---|
| Enable | 5 | Open: a primitive, or a Bound or Connect whose operand is an external agent's operation. The only candidate at the primitive minimum (5); the others depend on it |
| Prescribe | 2 | Compound: Enable plus ordering plus embedded Measure and Compare |
| Measure | 2 | Compound: Passive Observation plus Describe |
| Compare | 3 | Compound: Bound (target) plus Categorize plus Transform (decision) |
| Autopoietic | 1 | Probably a Self-constituting sub-mode |

Whether Enable is a nineteenth primitive is an open question that v1.0 declares as a limitation (§XXX, L-4); it does not change the working count of 18.

**Staged (23 findings).** CS-86 to CS-106, CS-108 and CS-109: the purpose metric and its additions, kept in §XXXIII and not part of v1.0.

## XXX. THE HONEST STATE

### The clean [D] core

Every [D] below is either readable in this document or citation-grounded (see Citation status, preamble). A partial citation verification pass has been run (§XXXI); the remaining citations are unchecked.

The 18 working primitives (each grounded in a source). The 3 standalone axes. Comparison. The Greimas square + fifth-position limit (11× confirmed). Fusion, Vacuous-recursion-removal, Contraction, Diagonalization. Most read-rule properties. The 3 read-rule tags. Clustering. Name Adequacy. The 6 epistemic mechanisms from ADVERSARIA, the author's own framework (SDR MEDIUM) (Gap Map, Evidence Rungs, Source Deception Risk, Retraction Protocol, Evidentiary Density Standard, Mechanism-match Check). The 2 structural relationships. Renormalization as a recovery state. The historical grounding of the Justification Chain (Agrippa's five modes at Sextus I.164–177, Diogenes Laertius IX.88, Albert's coinage). The concept of invariance as a foundational idea (Boole, Cayley and Sylvester, Hilbert, Klein, Noether, Hoare, Meyer, Euler, Eilenberg and Mac Lane).

### The [S] items

Foundation cascade. Substrate type list. Agency mode count (as a complete list). Agency face groups. Utility sub-modes (as sub-modes rather than independent). The 6 paired-risk-to-plan-primitive pairing. Register modes (some). Recovery states (most). Gray-code-adjacency. Process-algebraic-semantics. Local-rewriting. Primary element derived read. Coherence ratio derived read. Self-consuming → Reinforcing tendency. Alphabet Membership. Readable Scope. Adoption Cost. Relation Dominance. Recurse Inductive mechanism. Primitive Parameter dimension. Substrate Shape. Invariant-Testing as a whole (Rung 1), its output format (Rung 2), and its per-transformation verdict values (Rung 1).

### The [R] items (newly distinguished from [S])

The substrate-state property (Present/Absent per axiom) — inferred from the Matrix Construct. Historical-substrate temporal position — inferred from the counterfactual. Simultaneous temporal position — inferred from the generation ship. Substrate plurality — inferred from the triad. Agency mode co-activity — inferred from the triad and generation ship. Utility mode co-activity — inferred from the generation ship. Self-referential sub-modes (self-constituting vs. self-consuming) — inferred from DNA and autophagy. Contingent chain length as a continuum — inferred from three instances. Diagonalization as external-only — inferred from the self-read. Read-rule versioning — inferred from the two self-reads. Fixed-point termination as read-scoped — inferred from autophagy vs. the SG's own self-read. Recurse mode as instance-scoped — inferred across multiple reads. The Anti-Hegemonic Check's generative effect — inferred from ADVERSARIA's findings. Isomorphic Cluster as a real finding — inferred from ADVERSARIA's six cross-civilizational Doctrinal Dialectical Testing instances. The Justification Chain decomposition (Recurse Direct + Bound + Termination mode) and its exhaustiveness for linear propositional chains. The fixed-point reading of the three termination modes. The derivation that preservation declarations can be tested against trajectories, and the claim that Invariant-Testing needs no new primitive (the Collapse Test has not been run on it).

### The [?] items

Whether Simultaneous and Present can co-occur. Whether the Agency mode count is complete at 6. Whether the substrate type list is complete at 4 base + 3 sub. Whether the foundation cascade terminates (it's a design choice, not a proof). Whether the primitive Parameter dimension generalizes beyond ZX-Calculus. Whether Type-raising extends to untyped systems. Whether the SG's predictive power will improve with the Predictive Test protocol. Whether the Evidentiary Density Standard's thresholds (5+ for primitives, 3+ for modes, etc.) are the right numbers. Whether Anti-Hegemonic Check should be a read-rule property only or also a system-level property. Whether the Justification Chain's exhaustiveness holds when warrant is not a propositional relation (Gage, 2026 preprint ✓V1). Whether the Evidentiary Density Standard needs a row for Named compositions; the five Named compositions each rest on a single grounding source. Whether Invariant-Testing is required or optional at Foundation Read target. Whether the SG should track per-system Invariant-Testing verdicts as a system-level property. Whether "transformation" and "observed trajectory" need formal definitions. Whether §XVI.1's naming of Agency as a primitive should be reconciled with the count of 18. Whether the three scoped composition rules are met by the SG's own self-read. Whether ADVERSARIA's instances count as independent witnesses under the Evidentiary Density Standard, given that ADVERSARIA is one author-owned framework applied by one AI session. Whether the citation-grounded [D] entries survive a verification pass. Whether Invariant-Testing should adopt the addendum's Group A and B scope split, and whether a contact-list-style merge degradation implies a third group (§XXVII; [?] Rung 0). Whether the queued Container, Bound, Connect and Referential parameters (§XXVII findings queue) belong in the grammar or are corpus-specific. Whether the corpus-bias reading of the 85 findings holds when the cases are chosen and read by someone other than the author's session. Whether Enable, Measure and Compare form a real class of passive operations and whether any of them reaches the 5+ primitive minimum (§XXVII; [?] Rung 0). Whether the addenda's instance counts satisfy the witness standard when most instances are engineered devices judged by one reader. Whether a cluster needs a stated minimum membership. Whether contentless structure (the gap) is inside the SG's scope, which the addenda leave to the author. Whether §XX.5's Partially-readable and Unreadable values should be made disjoint, since a system failing exactly one condition fits both.

### The anchor-testing gap

Fourteen of the thirty-nine systems in §XXVII have no declared anchor recorded (rows 2 to 12, row 16 and row 39, plus row 37, where the read finds that none can be declared), although §XXV marker 4 requires a preservation declaration in every read. Twenty-five systems do. Three of them (Kintsugi, Generation ship, Interpretability) were tested informally with Invariant-Testing and are reported as its worked examples: Kintsugi returned HOLDS (confidence HIGH), Generation ship returned HOLDS with an ambiguity in the anchor's definition (MODERATE), and Interpretability returned PARTIAL (MODERATE). Rows 17 to 36 (door through the Psalms) carry declared anchors from the corpus-expansion addenda; their results are tabulated in §XXVII, together with a mismatch between the addenda's scoped verdicts and Mechanism 7's aggregation rule (§XXXI F25) and eight incomplete Invariant-Testing blocks (§XXXI F29). Those tests were run by the same reader that declared the anchors, so they illustrate the mechanism; they do not validate it. [D] Rung 4 for the count of missing anchors, which is readable from §XXVII.

Invariant-Testing (§XXII Part B, Mechanism 7) closes the mechanism-side gap. The record-keeping gap remains open. The thirteen missing declarable anchors (rows 2 to 12, 16 and 39) are declared by re-reading each system, not by inference. When all thirty-eight declarable anchors are declared and the mechanism has been run against each system, §XXVII should carry the anchor and the verdict as separate columns. This is a gap in the SG's record-keeping, not in its grammar: the read rules require the declaration, and the recorded output omitted it. The fix is mechanical: declare the anchors, run the mechanism, record the verdicts.

The Structural Grammar self-read (§XXXI) declared History as primary anchor and Relation as secondary, and ran Invariant-Testing on History: PARTIAL, confidence LOW. The ADVERSARIA fold's tag correction reclassified earlier reads, so the anchor degrades under that transformation; the Agrippa and Invariant-Testing folds are retained. Trajectory before those folds is not recorded in this document. One reader declared the anchor and ran the test, so it illustrates the mechanism and does not validate it.

### The [M] items

The collapse count is 14 (§XXVIII). The 39 systems tested (§XXVII; rows 16 to 37 provisional; rows 38 and 39 from v0.3). The 29-system family membership (§XXVI). The fold lineage named in the header (ADVERSARIA, Agrippa, Invariant-Testing). Each is sourced to this specification. Claims about versions earlier than those folds are not sourced in this document and are not made.

### The patterns

- The grammar describes well, predicts weakly. One genuine prediction (Greimas limit) across the original 15 systems; the twenty-two corpus-expansion cases were not scored for predictions.
- The grammar's complexity is on the edge of unusable. Approximately 168 counted structural elements (§XXIII, summed row by row).
- The grammar has at least one class of unreadable systems (pure-relational).
- The epistemic layer was thin until this fold. The ADVERSARIA build showed the gap.
- The tag system was incomplete before this specification. [R], [?], and [M] were underused; [D] was treated as binary.

### The working primitive count

18, with Register as the 18th [R] Rung 2 (§IV). §XVI.1's use of Agency as a "primitive" was addressed by wording at v0.3 (§XVI.1 now names the Primary element: a plan primitive, Agency, or Register), pending the author's confirmation (§XXXI F1).

### The Anti-Hegemonic flag (added at v0.3, Fix G.1)

The Anti-Hegemonic Check (§XIV.16) has been applied to the SG itself. The flag fires.

**Sourcing axis.** Western philosophy, mathematics, linguistics, systems theory, machine learning, physics, classical rhetoric. The handoff counts approximately 96 distinct sources across 15 traditions, 14 of the 15 Western; that count was not re-made in this specification. [?] Rung 0 for the count as carried.

**Non-Western entry points.** ADVERSARIA's Isomorphic Cluster (§XIX.2) carries six cross-civilizational instances of Doctrinal Dialectical Testing (Tibetan debate, Scholastic disputatio, Pilpul, Munazara, Dharma Combat, School of Names). That cluster is an [author-owned] finding rated SDR MEDIUM, not a primary grounding. It is the SG's single non-Western structural entry.

**The check's own blind spot.** ADVERSARIA P5 surfaced that pre-modern non-Western adversarial precedents are documented as customs, not titled offices. The check is designed to catch single-tradition sourcing; its own provenance came from a context where non-Western sources were underdocumented. Adding sources may not fix the flag without changing what counts as a source.

**Candidate fixes (ranked; none applied):**

- **A.3:** add non-Western entries to the 29-system family (§XXVI). Candidates: Pāṇini's Aṣṭādhyāyī (about 500 BCE); Nāgārjuna's catuṣkoṭi (about 150 to 250 CE); the I Ching hexagram system; ʿilm al-mīzān; Japanese kata. Each requires ATP and the Evidentiary Density Standard before admission. Deferred (R13-l).
- **A.4:** broaden plan-primitive grounding with non-Western precedents per primitive. Requires instance density and a test. Deferred (R13-m).
- **A.5:** elevate the Anti-Hegemonic Check to a §XX system-level property. Requires the Collapse Test on the promotion. Deferred (R13-n).
- **A.1 and A.2:** scope declaration in the Preamble. Applied at v0.3.

**What the v0.3 change does.** It declares the flag. It does not remove it; the flag stands until A.3, A.4 and A.5 are tested and applied. [R] Rung 3 for the flag; [S] Rung 2 for the candidate fixes.

### The corpus bias (added at v0.3.1)

The SG's original systems (rows 1 to 15, and rows 38 and 39) are biased toward structurally exotic cases. Nearly all produced new findings (the honeybee row records confirmations only). Each was selected, consciously or not, for its ability to surprise. This is a sourcing bias, distinct from the Anti-Hegemonic flag: it is a bias in what kind of system the SG has read, not in where the sourcing comes from.

**The consequence.** A grammar built only from surprises is a grammar of surprises. Its clusters may be clusters of interesting systems rather than of structural types, and its counted structural elements (168 under §XXIII; the handoff states 179, §XXXI F36) may include elements that fire only on exotic configurations.

**The test.** Read ordinary systems. If the grammar is complete, boring systems slot in cleanly with no new findings. If it is over-fit, they fail to read or produce unexpected findings. The test has since been run (§XXVII, §XXXII): all 20 ordinary cases returned at least one finding. Read at v1.0 as refinement at the sub-primitive level, with the edge of the primitive set (Enable) declared in L-4 (§XXXI R16, O-11). [R] Rung 3: the bias is readable from §XXVII; the consequence is a stateable inference.

### The SG's own purpose and finish line (decided at v1.0)

**Purpose (T).** A ground structural grammar: a small fixed set of structural elements, rules for combining them, and a read procedure, so that the structure of any system can be described, compared and tested in the same terms, with declared limits. The aspiration is that it does for structure what the periodic table does for chemistry (§0).

**Decision (CS-110): Path 1, a declared finite project.** The SG has a finish line (τ). v1.0 is finished when all of these hold: (1) every finding and open item has a final disposition (met: §XXVII, §XXXI R16); (2) the purpose, identity and limits are declared in one place (met: §0, below); (3) the file is organized so a first-time reader or AI can find what to load (met: Part 0 and the load map); (4) the file is internally consistent: counts reconcile and every cross-reference resolves (checked by script at build; [R] Rung 3, not an independent audit); (5) a fresh-context audit finds no unsettled item (not met: v1.0 is UNAUDITED).

**CS-107 (the SG's chain was regressive): confirmed as history.** While τ was undefined, every fold added findings faster than it resolved them. With τ declared the chain is Foundational. After v1.0 the file changes only by errata, or by the admission procedure (§XX.6) with a version bump. [R] Rung 3.

**What this does not do.** Meeting τ makes v1.0 a finished baseline. It does not show that the SG is a ground grammar; the conditions for that claim are in L-6 below.

### Known limitations of v1.0

- **L-1 Evidence base.** 39 systems, read largely by one author with AI assistance; ADVERSARIA's 50 cards are not shown to be independent witnesses (F10). Rows 16 to 37 are provisional.
- **L-2 Sourcing.** Mostly Western; the Anti-Hegemonic flag fires on the SG itself (above). Non-Western fixes (R13-l, m, n) are not done.
- **L-3 Anchor record.** 13 declarable anchors are not recorded (rows 2 to 12, 16, 39); eight Invariant-Testing blocks are incomplete (F29); the paper clip has no read card (F27). The back-fill (R13-k) is not done.
- **L-4 The element set is not derived.** The 18 working primitives were chosen by collapse tests, not derived from a principle. Five candidate operations are unresolved; Enable has 5 instances (§XXIX).
- **L-5 Predictive power is weak.** One genuine prediction (the Greimas limit) across the original 15 systems; the later cases were not scored for predictions.
- **L-6 The periodic-table claim is unearned.** It would need (i) an ordering principle from which the elements follow, (ii) gaps predicted in advance and later filled by real findings, and (iii) independent readers reaching the same entries. None is met.
- **L-7 Citations.** About 45 are still to be verified (§XXXI ledger).
- **L-8 Size.** About 168 counted elements; the Core is organized so that a read uses far fewer (§0).
- **L-9 Unaudited.** v1.0 has not been certified by a fresh-context audit.

---

> **EXTENSION E8: REVISION RECORD** · About 38 KB · Addresses: §XXXI, §XXXII
>
> **LOAD WHEN:** You are auditing or maintaining the file, tracing why something changed, or checking a citation.
>
> **SKIP WHEN:** You are reading a system or using the grammar.
>
> **NEEDS:** the Core.

## XXXI. REVISION RECORD — SELF-READ CONSISTENCY PASS

This section records a self-read of this specification under its own read rules, and the fixes made. It is the specification reading itself: Target_1 is structural integrity (internal consistency, tag and rung discipline), Order 2, Read target System with a Foundation descent for the anchor.

### The self-read, compressed

- **System:** Informational + Regulatory + Referential substrate; History and Relation both Present.
- **Preservation declaration:** History (the fold lineage) primary, Relation (layer structure) secondary. Invariant-Testing on History: **PARTIAL**, confidence LOW (see §XXX, The anchor-testing gap).
- **Agency:** Self-referential, Contingent (chain length 3, §III) and Successional co-active.
- **Primary element:** Recurse. [S] Rung 2.
- **Live risks:** Desynchronization (stale and inconsistent counts), Exempt (the spec's own tag and SDR rules were not applied to its own citations), Unrated (unsourced [M] claims), Coupled (a count error propagates to the header, §XXIII, and the closing block).
- **Anti-Hegemonic Check:** sourcing axis is Western philosophy, mathematics, linguistics, systems theory, and machine learning. Non-Western material enters only through ADVERSARIA's clusters, which are the author's own framework. **Flag: single-tradition core.** [R] Rung 3. The flag stands; this pass does not change the sourcing.
- **Fixed point:** reached at read scope; no new marker categories appeared in the second scan.

### Findings and status

| ID | Finding | Tag | Status |
|:---|:---|:---:|:---|
| F1 | Primitive count stated as 18; the §IV enumeration yields 17 | [R] Rung 3 | Resolved at v1.0: Primary element (a plan primitive, Agency, or Register) stands (§XVI.1) |
| F2 | Collapse Test header said 14 sub-questions; the text lists 16 | [D] Rung 4 | Fixed (16) |
| F3 | ATP Phase 4 labeled "5 kinds", lists 4; total did not reconcile | [D] Rung 4 | Fixed (4 kinds, 5 counter-examples; total 59; counting rule stated) |
| F4 | §XII said a self-read uses "4 of 5" rules, later "7 of 8"; "internal rules fire in any read" contradicted the scoped rules | [D] Rung 4 | Fixed. Whether the self-read meets the scoped rules' scope is [?] |
| F5 | Riemann Hypothesis row lists the Greimas limit but is not among the 10× | [D] Rung 4 | Resolved: counted, 11× (RH meets the orthogonality criterion, like the Halting proof) |
| F6 | External citations carry [D], but the [D] definition requires the source in context | [R] Rung 3 | Fixed by the Citation status clause; partial verification pass run (below) |
| F7 | SDR criteria and ratings disagreed; ADVERSARIA-grounded entries rated LOW | [R] Rung 3 | Fixed: criteria clarified, ADVERSARIA-grounded entries now MEDIUM |
| F8 | Single-tradition sourcing core | [R] Rung 3 | Declared above; flag stands |
| F9 | [M] claims sourced to version labels that are not in this document | [D] Rung 4 | Fixed: references removed, [M] items sourced to this spec |
| F10 | Whether ADVERSARIA's 50 cards are independent witnesses | [?] Rung 0 | Declared limitation L-1; not resolvable by this pass |
| F11 | §III heading listed "1 AXIOM"; none is defined and §XXIII counts none | [D] Rung 4 | Fixed (heading and Contents) |
| F12 | §VII formula omitted Read_target and differed from §XXIV | [D] Rung 4 | Fixed |
| F13 | "Approximately 120 elements" had no counting rule | [R] Rung 3 | Fixed: 168 under the §XXIII column sum |
| F14 | Table cells fused by export (13 split terms); two-part cells under "/" headers remain fused | [D] Rung 4 | Closed: 13 split terms fixed; two-part cells under "/" headers are combined by design and the headers say so |
| F15 | Remaining references to older part labels and a handoff quotation | [D] Rung 4 | Fixed |
| F16 | Self-read had no declared anchor in §XXVII | [D] Rung 4 | Fixed (row 15) |
| F17 | Invariant-Testing fires on every anchor-declaring read, but no read-rule marker requires its output | [R] Rung 2 | Resolved: the verdict rides on marker 4; no new marker |
| F18 | Quote "the power to hurt is bargaining power" attributed to The Strategy of Conflict (1960); it is from Arms and Influence (1966) | [D] Rung 5 | Fixed |
| F19 | Bastiat's essay dated 1848; it is 1850 | [D] Rung 5 | Fixed |
| F20 | Kaneko cited as "1991/1993"; the verified item is the 1993 edited volume | [D] Rung 5 | Fixed |
| F21 | Constraint Diagrams dated 1999; introduced in 1997 (Kent), formalized in 1999 (Gil, Howse, Kent) | [D] Rung 5 | Fixed |
| F22 | Factor Graphs dated 1981; the term and framework are 2001 (Kschischang, Frey, Loeliger) | [D] Rung 5 | Fixed |
| F23 | "Svancara 2025" could not be found | [R] Rung 2 | Removed; Coherence ratio now [S] Rung 0 |
| F24 | Gage preprint DOI and "version 2" date not verifiable | [D] Rung 4 | Removed; the PhilArchive record is kept |
| F25 | The corpus-expansion addenda report Invariant-Testing as "PARTIAL under mixed scope" using a Group A and B split and a scope field; §XXII defined neither before v0.3, and its aggregation rule still gives FAILS for any lost transformation (13 of the 16 rows whose aggregate can be determined contain one) | [D] Rung 4 | Resolved at v1.0: verdicts are reported per scope and the aggregation rule is unchanged (§XXII Part B) |
| F26 | The addenda cite identifiers this specification did not contain (§XXXII, O-9, Group A and B) | [D] Rung 4 | Resolved at v0.3 and v0.3.1 (see above) |
| F27 | The paper clip is counted as a tested system (CS-01, CS-02) but the addendum carries no read card for it; anchor and result unrecorded | [D] Rung 4 | Declared limitation L-3; row 16 marked "Not recorded" |
| F28 | The addenda hold admission to §XXVII until 20 cases complete | [M] sourced to the addenda | Condition now met (20 of 20 read, plus two special cases). Rows 16 to 37 admitted on the author's instruction and kept provisional because the evidence is one reader's (L-1); findings dispositioned at v1.0 (R16) |
| F29 | Eight of the thirteen Invariant-Testing blocks in addenda 2 and 3 are incomplete (soup, traffic light, parking meter, recipe, checkout queue, houseplant and Psalms cut off mid-entry with no result; thermostat has no transformations), though the thermostat's confirmations cite Group B persistence; the Psalms' T3 is filed under Group A yet degrades; the gap uses "retained-ambiguous," which §XXII does not define | [D] Rung 4 | Declared limitation L-3; the incomplete blocks stay marked |
| F30 | The addenda's tallies do not reconcile: the last checkpoint reads 53 MEDIUM and 15 LOW-equivalent counts that sum to 71 against 85 finding IDs; earlier checkpoints drift the same way; status lines give inconsistent cluster-candidate counts | [D] Rung 4 | Counted from row labels in §XXVII: 60 MEDIUM, 23 LOW, 2 confirmations; addenda tallies not used |
| F31 | The addenda mark Enable, Compare and other findings "density met"; §XX.6 requires 5+ for a new primitive and a different-domain witness standard, and most instances are engineered or reference artifacts judged by one reader. Only Enable reaches the primitive number (5) | [D] Rung 4 for the thresholds; [?] Rung 0 for independence | Resolved at v1.0: working rows added to §XX.6; every "density met" claim is dispositioned (§XXIX) |
| F32 | The `enforcement` parameter has four instances, all Encoded; Enforced and Delegated are unobserved in the corpus | [D] Rung 4 | Noted in §XXVII; not applied |
| F33 | The gap's read declares no anchor; §XIV.14 lists five anchors and no "none," and marker 4 requires a declaration. CS-83 cites a paper clip UNDETERMINED result and a case #8 "UNDETERMINED anomaly" that the addenda do not contain (the paper clip has no read card; the case #8 anomaly was a Group B merge degradation) | [D] Rung 4 | Resolved at v1.0: §XIV.14 (no anchor declarable) and §XXII Mechanism 7 (untested versus untestable); CS-83's evidence rewritten on rows that exist |
| F34 | §XX.5 defines Partially-readable as passing some but not all conditions and Unreadable as failing at least one, so a system failing exactly one condition fits both; the gap fails State-definable, and its Marker-separable entry is not recorded | [D] Rung 4 | Resolved at v1.0: §XX.5 values are now disjoint; the gap is Unreadable, class No-state |
| F35 | The final report counts Container-Describe and the referential-container cluster as two density-confirmed additions resting on the same three systems; lists CS-04 (a Named Composition) among Agency modes; and states counts that differ from earlier addenda (`capacity_kind` 4 to 3, `enforcement` 4 to 3, Measure 3 to 2). It also uses "consecutive" for zero-agency counts although machines with faces Present intervene | [D] Rung 4 | Noted in §XXVII; counts taken from the finding rows where they differ |
| F36 | The v0.3 and v0.3.1 handoff describes an SG with a 27-marker protocol (its read card's M27 is Invariant-Testing), 179 counted structural elements, and Euclid's algorithm and the Algorithm category as rows 16 and 17. This specification has 26 markers (the Invariant-Testing verdict rides on marker 4, F17), 168 counted elements (F13), and had neither row | [D] Rung 4 | Resolved at v1.0: rows stay 38 and 39 (numbered by admission order); there is no 27th marker, the verdict rides on marker 4 |
| F37 | The purpose-metric notes mark twelve findings "adoptable," most with density "N/A"; §XX.6 has no N/A row (new system-level property 2+, new property 3+, new derived read 2+). Each finding rests on one case read by one reader, and the notes' worked examples are illustrative, not empirical | [D] Rung 4 for the thresholds; [?] Rung 0 for independence | Resolved at v1.0: CS-86 to CS-110 are staged, not admitted (§XXXIII) |
| F38 | Row 28 (roundabout) is recorded as "the first performing Sync," but row 3 (Bunraku) records Sync as primary and performed by its operators. The `sync_role` instance counts (CS-19, 35, 37, 64) depend on which is right | [D] Rung 4 | Resolved at v1.0: row 28 and CS-37 reworded; Bunraku also performs its Sync |

**Gap Map for this pass:** known 15, inferred 8, unknown 4, total 27, ratio 15:8:4.

**Gap Map for the v0.3, v0.3.1 and purpose-note fusion:** known 3 (the v0.3 fixes as the handoff states them; the §XXXII content; the 25 findings as the notes state them), inferred 5 (the rename to Primary element; rows 38 and 39 appended, not inserted; the status changes to F1, F25 and F26; the §XXXII tracking table filled from §XXVII; the condensed §XXXIII), unknown 4 (whether a 27th marker exists; 179 versus 168 counted elements; the handoff's source count of 96 across 15 traditions; the read cards for rows 38 and 39), total 12, ratio 3:5:4.


### R13: Post-Handoff fold (v0.3)

**Source:** the 2026-10-09 SG update handoff note (Sheldon K. Salmon): seven findings, A to G, with eleven proposed fixes.

| ID | Finding | Target | Status |
|:---|:---|:---|:---|
| R13-a (G.1, G.2) | Anti-Hegemonic flag fires on the SG; was undeclared | §XXX, new subsection; this entry | Applied |
| R13-b (A.1, A.2) | Scope declaration | Preamble | Applied |
| R13-c (B.1) | Category or Instance sub-parameter on Read target | §XXV marker 15 | Applied (O-1) |
| R13-d (B.2) | Category-readable versus Instance-readable | §XX.5 | Applied |
| R13-e (C.1, C.2) | Primary element: union versus instance, union and intersection | §XVI.1; §XXV marker 13 | Applied; renamed from "Primary primitive" |
| R13-f (C.3) | Distinguish Observation from Capacity | §XXV marker 5 | Applied |
| R13-g (C.4) | Synchronization Not Applicable, distinct from Absent | §XXV marker 6 | Applied |
| R13-h (D.1, D.2) | Transformation-set granularity; Group A and B; scope | §XXII Mechanism 7 output format | Applied; aggregation rule under mixed scope not defined (F25) |
| R13-i (E.1) | `coverage_type` field | §XIV.16 | Applied |
| R13-j (F.1, F.2) | Three columns and two rows in the system table | §XXVII | Applied; rows appended as 38 and 39 (F36) |
| R13-k (F.3) | Back-fill anchors for the missing systems | §XXVII | Deferred: mechanical; requires re-reading each system under Foundation target |
| R13-l (A.3) | Non-Western entries in the 29-system family | §XXVI | Deferred: requires ATP and §XX.6 |
| R13-m (A.4) | Broaden primitive grounding | §IV | Deferred: requires instance density |
| R13-n (A.5) | Anti-Hegemonic Check as a system-level property | §XX | Deferred: requires the Collapse Test |

Eleven applied, four deferred with stated reasons. **Gap Map for the handoff pass (as given):** known 4, inferred 5, unknown 2, total 11, ratio 4:5:2.

**Cross-finding note.** R13-e, R13-f and R13-g refine existing §XXV markers and are not new elements. R13-h and R13-i add output fields to existing mechanisms. R13-c and R13-d extend a parameter's value set. None of the eleven adds a primitive, mode, composition rule or system-level property, so none required the Collapse Test or §XX.6. §XX.6 has no row for parameter value-extensions; that is a gap in the standard itself, noted at v0.3. [D] Rung 4 for the applied items; [S] Rung 2 for the deferral reasons.

**Open items created at v0.3** [?] Rung 0:

- **O-1:** Does the SG need a Category/Instance sub-parameter, or should Category be a Read target value? (v0.3 chose the sub-parameter; the alternative is one value.)
- **O-2:** Should the Primary element declare union versus instance explicitly? (v0.3: yes.)
- **O-3:** Does the Anti-Hegemonic Check need the transmission/independent-discovery distinction? (v0.3: yes.)
- **O-4:** Does Invariant-Testing need to declare transformation-set granularity? (v0.3: yes.)
- **O-5:** Is the category read's union profile the right output, or should it also report the intersection? (v0.3: both.)
- **O-6:** Does Capacity-only agency hold for all pure arithmetic algorithms, or is Euclid a special case?
- **O-7:** Is Synchronization present in any deterministic algorithm, or is it concurrency-specific?
- **O-8:** Does Euclid's refinement of the Relation anchor scope apply beyond number-theoretic algorithms?
- **O-9:** Does the SG need a tie-breaking rule for the Primary element derived read? (CS-06 asks the same question for instance reads.)
- **O-10:** Does the SG need a category-read mode distinct from system-read?

### R14: Corpus Expansion Queue (v0.3.1)

**Source:** the 2026-10-09 SG update session (clustering-sketch finding: corpus bias toward exotic systems; cluster overlap).

| ID | Change | Target | Status |
|:---|:---|:---|:---|
| R14-a | Corpus bias finding | §XXX, new subsection | Applied |
| R14-b | 20-case ordinary-corpus queue | §XXXII, new section | Applied; the queue is complete (20 of 20 read), so §XXXII records it |
| R14-c | Read protocol and tracking table | §XXXII | Applied; tracking table filled from §XXVII |
| R14-d | Cluster hypothesis test | §XXXII | Applied; outcome recorded |

**Gap Map for the handoff pass (as given):** known 1, inferred 1, unknown 1, total 3, ratio 1:1:1.

**Open item created at v0.3.1** [?] Rung 0:

- **O-11:** Do the 20 ordinary cases slot cleanly into the SG's existing families, or does the grammar fail on ordinary systems? (Partly answered in §XXXII: all 20 returned at least one finding; resolved at v1.0 as refinement at the sub-primitive level, R16.)

### R15: Purpose-metric handoff notes (registered at v0.3.1; none applied)

**Source:** the 2026-10-09 SG addition queue notes, v1.0 to v1.3 (Sheldon K. Salmon; special cases: the gap, distance, purpose, cost and force, and the SG's own self-read). The notes' disposition: "Not yet applied to the SG. Do not merge without a decision on each item."

| ID | Change | Target | Status |
|:---|:---|:---|:---|
| R15-a | CS-86 to CS-110 registered in the findings queue | §XXVII | Registered; 0 findings applied |
| R15-b | Formal object, stack, PCT and question template staged | §XXXIII | Staged; not part of the grammar |
| R15-c | Density check of the notes' "adoptable" claims against §XX.6 | §XXVII; F37 | Done |
| R15-d | Open items O-12 to O-40 recorded | this entry | Done |
| R15-e | Adoption, deferral or rejection of each of CS-86 to CS-110 | various | Decided at v1.0 (R16): staged, not admitted |

**Open items from the notes** [?] Rung 0:

- **O-12:** Does the SG need a Metric property, or is the metric implicit in the read's purpose?
- **O-13:** Should Relation weight be scalar, band, or a purpose-relative function?
- **O-14:** Is Purpose a read-rule property or a system-level property?
- **O-15:** Does the Purpose Chain belong in §XIII or a new subsection?
- **O-16:** Are curiosity, experience and self-awareness universal or agent-specific?
- **O-17:** Does the capability equation apply to all metrics or only capability types?
- **O-18:** Is drift a valid state or an absence?
- **O-19:** Does Purpose Chain termination hold for non-agent systems?
- **O-20:** Does adding Purpose change the readability conditions?
- **O-21:** Should the purpose tuple be a named type or an inline declaration?
- **O-22:** How does the purpose metric interact with anchor declarations?
- **O-23:** What is the relationship between purpose-relative distance and Fixed-point termination?
- **O-24:** Does drift interact with the existing Exempt risk?
- **O-25:** Should the exchange rate μ be part of every purpose, or only when the cost function is a vector?
- **O-26:** Is the time-scalar projection the only universal scalar, or are there others (energy, attention units)?
- **O-27:** Is the multiplicative structure of M_S(P) universal, or does it break for some factor configurations?
- **O-28:** Can drive, willingness, hope and reward be measured independently, or are they entangled?
- **O-29:** Should τ_S be per system or per purpose?
- **O-30:** How does effective distance handle cross-purpose competition for the same drive?
- **O-31:** Is reciprocal reward's four-part structure complete?
- **O-32:** Does λ apply to intrinsic reward, reciprocal reward, or both?
- **O-33:** Does the six-layer stack iterate indefinitely, or terminate in a fixed point?
- **O-34:** Does drift have a recovery condition?
- **O-35:** Is PCT a read-rule property or a system-level property?
- **O-36:** What is the relationship between PCT and the Justification Chain's three termination modes?
- **O-37:** Is the question template a special case of the system read, or a distinct read kind?
- **O-38:** Should τ_S be declared by the reader or inferred from behavior?
- **O-39:** When a chain is declared Regressive by design (Path 2), does the metric have a different interpretation?
- **O-40:** Does the SG's own PCT declaration change how future reads interpret the SG's findings?

### R16: v1.0 freeze (ten decisions)

The ten open decisions from the v2 disposition register were resolved on the Architect's instruction to finish the SG ("this is the stop"). The outcomes:

| # | Decision | Outcome |
|:---|:---|:---|
| 1 | Cycle purpose and τ | Purpose: a ground structural grammar (§0). τ: the five conditions in §XXX |
| 2 | The SG's own τ (CS-107, CS-110) | Path 1, a declared finite project; CS-107 confirmed as history |
| 3 | Density ruling | CS-86 to CS-109 stay staged (§XXXIII); §XX.6 gains three working rows and a freeze rule |
| 4 | The plain rows | Applied: CS-01, 02, 06, 15, 26, 83; recorded: CS-09, 75; closed: five confirmations; rejected: CS-13, 22, 68 |
| 5 | The eight conditional rows | Checked: Sync role, cyclic shape, operator and ordering reduce to existing declarations (11 findings closed); Bound provenance, referent kind, Container sub-modes and the Stateful amendment are queued for v1.1 (14 findings) |
| 6 | Aggregation under mixed scope (F25) | Verdict per scope; rule unchanged |
| 7 | The gap | Path 1: contentless structure is Unreadable, class No-state; CS-82 applied, CS-84 and CS-85 closed, CS-98 staged |
| 8 | Form questions | Category stays a sub-parameter of Read target (O-1 resolved); the question template is not a third read kind (O-37 resolved); read kinds stay 2 |
| 9 | Row numbering and markers | Rows stay 38 and 39; no 27th marker (F36) |
| 10 | Deferred v0.3 fixes | R13-k, l, m, n are held as declared limitations L-2 and L-3, not done |

**Open items at v1.0.** Resolved: O-1, O-9 (ties are listed, §XVI.1), O-10 (no separate category-read mode; Read_scope is a field), O-11 (read as the addenda read it: no finding contradicted a primitive and the findings sit at the sub-primitive level or at the edge of the primitive set, so the Core stands as a working set, the edge (Enable) is declared in L-4, and the sub-primitive findings are dispositioned in §XXIX; [S] Rung 2) and O-37. O-2 to O-8 stand as [?] Rung 0 notes. O-12 to O-40 belong to the staged purpose metric and stay open with it. The Build Protocol v1.0 assumes three read kinds, 27 markers and the staged purpose metric; the SG has two read kinds, 26 markers and no purpose metric, so the Protocol, not the SG, needs the correction.

### R17: Provenance and history moved out of the grammar (v1.0 cleanup)

At the v1.0 cleanup, version stamps, fold history and finding references were removed from the Core and from E1 to E5, so that those parts read as the grammar and not as its history. E6 to E9 were not touched. The name ADVERSARIA stays in the Grounding lines, where it is cited as a source. Every removed item is listed here: 17 rewritten passages with their original text, and 31 stamps. [M] sourced to this entry.

**Passages rewritten.**

| Where | Original text |
|:---|:---|
| Preamble, provenance | **ADVERSARIA provenance.** ADVERSARIA is the author's own adversarial role taxonomy framework. The ADVERSARIA fold in this specification (the five tags' correction, Evidence Rungs, Source Deception Risk, Retraction Protocol, Anti-Hegemonic Check, Gap Map, Supersession, Isomorphic Cluster, Evidentiary Density Standard, Mechanism-match Check) came from a fresh AI session that ran ADVERSARIA on the SG. Every entry grounded in ADVERSARIA therefore rests on one author-owned framework applied by one AI session, and is rated Source Deception Risk MEDIUM, not LOW. |
| Preamble, evidence sub-rungs | The SG's previous versions treated this as binary, which inflated single-source observations. The ADVERSARIA build introduced the rung system (from its own "Rung 5: Confirmed" vs. "Rung 4: Substantiated" distinction), and this spec folds it in. |
| Preamble, Source Deception Risk | New mechanism, folded in from ADVERSARIA. Every [D] claim is evaluated against |
| Preamble, Retraction Protocol | New mechanism, folded in from ADVERSARIA. Every [D] claim carries |
| §I, overall tag | The ADVERSARIA build's Evidentiary Density Standard (folded in this session) confirms this reading: |
| §IV, working primitive count | §XVI.1 also names Agency (Falconry), which is a layer rather than a counted primitive; that use is unreconciled [?] Rung 0. Addressed by wording at v0.3: §XVI.1 now defines the Primary element as a plan primitive, Agency, or Register, so it no longer calls Agency a primitive; the author confirms (§XXXI F1). This specification records no primitive added in the Post-ADVERSARIA, Post-Agrippa, or Post-Invariant-Testing folds: the ADVERSARIA fold's additions are a read-rule property (§XIV.16), a derived read (§XVI.4), two structural relationships (§XIX), a system-level property (§XX.6), and epistemic mechanisms (§XXII Part B) [M], sourced to those sections. |
| §XX.5, disjoint values | **Disjoint values (v1.0, F34).** The three values above are now disjoint. Before v1.0, "passes some but not all" and "fails at least one" both described a system that fails exactly one condition, which is how each of the three named unread examples fails. |
| §XX.5, contentless structure | The SG adds no marker for effect on surroundings (CS-85) and no pure-bound parameter (CS-84). |
| §XX.5, category versus instance | Whether Category should be a sub-parameter of the read target (as applied) or a third Read target value is the handoff's O-1 (§XXXI). |
| §XX.6, working rows | **Working rows (added at v1.0, F31 and F37).** Before v1.0 the standard had no row for parameters and sub-modes, Named Compositions or clusters. The three working rows above borrow the nearest existing minimum; they are a design choice [S] Rung 2 and apply to any future admission. |
| §XX.6, working-row labels | (working row, v1.0) |
| §XX.6, why load-bearing | The ADVERSARIA build declined "Iatrogenic Corruption" on principled grounds because there was only one instance. |
| §XXV, marker group heading | **New markers (from ADVERSARIA fold):** |
| §XXII Part B, scope comment | # added at v0.3: Group A only, or A and B |
| §XXII Part B, closing tags | [D] Rung 4 for the field additions; [R] Rung 3 for the claim that the semantics-extending refinement applies beyond number-theoretic algorithms (untested; the handoff's O-8). |
| §XVI.1, marker 13 sentence | The §XXV marker 13 now declares |
| §IX, heading | ### Isomorphic Cluster (from ADVERSARIA fold) |

**Stamps removed.**

| Section | Stamps |
|:---|:---|
| Preamble | (added at v0.3, Fix A.2) |
| Table of Layers | (v1.0) |
| §III | (v1.0, CS-01) |
| §IV | (v1.0, CS-15) |
| §VI | (v1.0, CS-26) |
| §XIV | (v1.0, F33); (added at v0.3, Fix E.1); (v1.0, CS-02); (added at v0.3); (NEW — from ADVERSARIA fold) |
| §XVI | (revised at v0.3; formerly "Primary primitive"); (added at v0.3, Fixes C.1 and C.2); (decided at v1.0, CS-06 and O-9); (NEW — from ADVERSARIA fold) |
| §XIX | (NEW — from ADVERSARIA fold) |
| §XX | (decided at v1.0: Path 1; CS-82, CS-84, CS-85); (added at v0.3, Fix B.2); (NEW — from ADVERSARIA fold) |
| §XXII | # added at v0.3 (Fix D.1); # added at v0.3 (Fix D.2); # added at v0.3 (Fix D.2); # only when UNDETERMINED (v1.0, CS-83); (added at v0.3, Fix D.1); (added at v0.3, Fix D.2); (decided at v1.0, F25); (v1.0, CS-83) |
| §XXV | (v0.3, Fix C.3); (v0.3, Fix C.4); (v0.3, Fix B.1); ; v0.3); ; v0.3, Fix E.1) |

### Citation verification — status ledger

**Legend.** ✓V = verified against two or more independent sources; locked, do not touch. ✓V1 = one source family only; kept and flagged. No mark = left to verify. Each check used web search in this pass.

**LOCKED (✓V), 37 citations:** Schelling, *Arms and Influence* (1966); Bastiat (1850); Wieser (1914); Kaneko (ed., 1993); Albert, *Traktat über kritische Vernunft* (1968); Sextus, *Outlines* I.164–177 (some scholars cite 164–79); Diogenes Laertius IX.88; Stapleton et al. (2007); Kent (1997); Gil, Howse & Kent (1999); Kschischang, Frey & Loeliger (2001); Lambek (1958); Olsson et al. (2022); Steedman (1987); Joshi, Levy & Takahashi (1975); Coecke & Duncan (2008); Coecke & Kissinger (2017); Fong & Spivak (2019); Harel (1987); Murata (1989); Tenenbaum et al. (2000); Karnaugh (1953); Perrow (1984); Craik & Lockhart (1972); Simon (1955); Gödel (1931); Turing (1936); Cantor (1891; journal volume dated 1890–91); Noether (1918); Greimas (1966); Saussure (1916); Eilenberg & Mac Lane (1945); Mac Lane (1963); Searle (1969); Austin (lectures 1955, book 1962); Shannon (1948); Wiener (1948).

**KEPT, ONE SOURCE (✓V1), 7 citations:** Fogelin (1994), publisher record only. Gage preprint, PhilArchive record and PhilPapers listing (same platform family). Park et al. (2023), one proceedings record. Bengio et al., paper confirmed but the 2013 year was not shown. Hoare, CSP (1978), two Oxford records. Tesnière (1959), one review article. Klein (1872), one source.

**REMOVED:** Svancara (2025), not found. The Gage DOI and "version 2" date, not verifiable.

**CORRECTED during verification:** Schelling quote re-attributed to *Arms and Influence* (1966); Bastiat 1848 → 1850; Kaneko "1991/1993" → 1993; Constraint Diagrams 1999 → 1997; Factor Graphs 1981 → 2001; Austin "1955" → lectures 1955, book 1962.

**LEFT TO VERIFY (unmarked in the text), about 45:** Forrester 1961; Taleb 2007; Descartes 1637; Russell 1901; Penrose 1971; Pollard & Sag 1987; Euler 1758 and 1768; Peirce 1882; OMG SysML 2006; Hoare 1969; Barwise & Etchemendy 1994; Reidemeister 1927; Steward 1981; Kripke 1980; Frege; Boole 1841; Cayley and Sylvester; Hilbert 1890 and 1893; Kleene 1936; Wiggins 2001; Deleuze 1968; Lewis 1986; Riemann 1854; Mandelbrot 1975; Brentano 1874; Bacon 1620; Pearl 2000; Coase 1937; Williamson 1975; Wilson 1971; 't Hooft & Veltman 1972; Poincaré 1895; Toulmin 1958; Venn 1881; Venn-II 1994; Formal Concept Analysis 1982; Bond graphs 1959; Petri 1962; Influence diagrams 1984; Feynman 1948; Mendeleev 1869; Meyer (Design by Contract); Oresme; hypergraph categories (dates); ZX-calculus 2008; Toy Models of Superposition 2022; Hotz (string diagrams); the Loeb translations (Hicks 1925, Bury 1933); Tanner 1981; Popper's trilemma attribution; the remaining family-table dates. Searches for Taleb, Forrester, Feynman 1948, Penrose 1971, Steward 1981 and Kripke 1980 returned no match so far, so these are the likeliest to fail.

## XXXII. THE CORPUS EXPANSION QUEUE

**Status.** Added at v0.3.1 as a staging section for 20 ordinary systems; the queue is now fully read (20 of 20), and the reads are admitted to §XXVII provisionally (rows 16 to 35, F28). This section records the design, the protocol and the outcome of the expansion. [M] sourced to the v0.3.1 handoff and to §XXVII.

### Purpose

Add 20 ordinary systems to §XXVII. Each read uses the same marker protocol (§XXV: 26 markers; the handoff's 27th, Invariant-Testing, rides on marker 4, F17) but produces a read card rather than a full specification. The card's key field is New findings. For an ordinary case the expected answer is NONE; a finding from an ordinary case is a signal that the grammar has a gap.

### The selection criteria

A case counts as ordinary only if it satisfies all four:

1. **Daily:** a system a person interacts with routinely.
2. **Simple:** clear structure, no unusual features.
3. **Unremarked:** never discussed as interesting in any field.
4. **Readable-or-boundary:** either fits an existing SG family or tests the readability boundary (§XX.5).

### The 20 cases

The family codes F1 to F6 are those of the ATG, a related grammar; the SG itself carries no such partition.

| Case | System | Substrate | Expected family or structure | What the read tests |
|:---|:---|:---|:---|:---|
| 1 | A door | Physical | Bound separating | Minimum physical bound. Does the SG read a door, or is it below the complexity threshold? |
| 2 | A paper clip | Physical | Bound separating | Absolute minimum complexity. Does the SG have a floor? |
| 3 | A chair | Physical | Container + Bound | Does Container apply to a static physical object? |
| 4 | A staircase | Physical | Connect + Bound | Does Connect work without Transform? |
| 5 | A bowl of soup cooling | Physical | Transform | Does Transform require agency? |
| 6 | A dictionary entry | Informational | Container | Pure informational Container, no agency, no Transform |
| 7 | A library catalog card | Informational + Referential | Container + Referential | Does Referential substrate require agency? |
| 8 | A phone contact list | Informational | Container + Connect | Simple graph with no Transform, no Recurse |
| 9 | A bus schedule | Informational + Regulatory | Bound + Connect | Does the SG read a schedule (no agent, pure constraint)? |
| 10 | A calendar | Informational + Regulatory | Bound + Rate | Bounded temporal informational. Does Rate apply? |
| 11 | A recipe | Informational + Regulatory | Transform + Bound (F1) | Does the ATG's Sequence family (F1) apply to a non-computational domain? |
| 12 | A stopwatch | Physical + Informational | Rate | Is Rate a system in itself, or always a modifier? |
| 13 | A traffic light | Regulatory | Synchronization | Simple single-device Sync. Does Sync require multiple agents? |
| 14 | A traffic roundabout | Regulatory + Physical | Synchronization + Connect | Distributed sync with no central controller. Does Sync require governance? |
| 15 | A thermostat | Regulatory + Physical | Recurse (Balancing) | Simple feedback loop. Does the SG read balancing-only recursion? |
| 16 | A parking meter | Regulatory + Physical | Bound separating + Rate | Bounded regulatory at minimum scale |
| 17 | A vending machine | Informational + Regulatory | Container + Bound + Transform | Deterministic state machine. Does the SG read state machines? |
| 18 | A checkout queue | Regulatory + Social | Synchronization + Agency (multi) | Ordinary social sync. Does the SG read queuing? |
| 19 | A houseplant | Physical + Biological + Regulatory | Recurse (Balancing) | Biology without self-reference |
| 20 | A book on a shelf | Physical + Informational | Container + Referential | Dual substrate, static, no agency. Does substrate plurality require agency? |

**Coverage.** Physical-only (5), informational-only (4), regulatory (3), informational and regulatory (2), physical and informational (2), mixed, biological or social (4). Every substrate type appears. Every ATG family except F6 (Optimize) appears in the expected column; F6 is excluded deliberately because optimization is not ordinary. [S] Rung 2 for the selection criteria.

### The read card

```
CASE [N]: [name]
M2 Substrate: [type(s)]; count; temporal; shape
M3 Axioms: History Present/Absent; Relation Present/Absent; mode
M4 Anchor: [declared anchor, if any]
M5 Agency: [faces present; should be minimal]
M6 Plan: [primitives present; which is load-bearing]
M13 Primary: [element]
M14 Fixed-point: [read-scoped / system-scoped]
M18 Assertion: [status + commitment]
M20 Anti-Heg: [axis; flag; coverage_type]
M4 Invariant verdict: [verdict + confidence]   (the handoff's card labels this M27; it rides on marker 4, F17)
FAMILY ASSIGNMENT: [F1..F6 | NONE]
CLUSTER MEMBERSHIP: [existing cluster | NEW CLUSTER | NONE]
READABILITY: [Fully / Partially / Unreadable]
NEW FINDINGS: [NONE | list]
```

### Tracking

All 20 cases were read in the planned order (paper clip, door, chair, staircase, dictionary entry, phone contact list, library catalog card, bus schedule, calendar, stopwatch, soup, traffic light, roundabout, thermostat, parking meter, vending machine, recipe, checkout queue, houseplant, book on a shelf). The findings column lists finding IDs, including those the addenda label confirmations.

| Case | System | §XXVII row | Status | Findings |
|:---|:---|:---|:---|:---|
| 1 | A door | 17 | Read; provisional | CS-03, CS-04 |
| 2 | A paper clip | 16 | Read; no read card (F27) | CS-01, CS-02 |
| 3 | A chair | 18 | Read; provisional | CS-05, CS-06 |
| 4 | A staircase | 19 | Read; provisional | CS-07 to CS-09 |
| 5 | A bowl of soup cooling | 26 | Read; provisional | CS-28 to CS-31 |
| 6 | A dictionary entry | 20 | Read; provisional | CS-10 to CS-12 |
| 7 | A library catalog card | 22 | Read; provisional | CS-16 to CS-18 |
| 8 | A phone contact list | 21 | Read; provisional | CS-13 to CS-15 |
| 9 | A bus schedule | 23 | Read; provisional | CS-19 to CS-21 |
| 10 | A calendar | 24 | Read; provisional | CS-22 to CS-24 |
| 11 | A recipe | 32 | Read; provisional | CS-58 to CS-62 |
| 12 | A stopwatch | 25 | Read; provisional | CS-25 to CS-27 |
| 13 | A traffic light | 27 | Read; provisional | CS-32 to CS-36 |
| 14 | A traffic roundabout | 28 | Read; provisional | CS-37 to CS-41 |
| 15 | A thermostat | 29 | Read; provisional | CS-42 to CS-46 |
| 16 | A parking meter | 30 | Read; provisional | CS-47 to CS-51 |
| 17 | A vending machine | 31 | Read; provisional | CS-52 to CS-57 |
| 18 | A checkout queue | 33 | Read; provisional | CS-63 to CS-67 |
| 19 | A houseplant | 34 | Read; provisional | CS-68 to CS-72 |
| 20 | A book on a shelf | 35 | Read; provisional | CS-73 to CS-77 |

### The outcome table, and where the expansion landed

| Outcome | Meaning | Action |
|:---|:---|:---|
| All 20 slot cleanly, no new findings | Grammar validated for ordinary systems | Clusters from §XXVII hold; proceed to prediction testing |
| Some slot, some do not | The failing cases mark the grammar's boundary | Each failure is a candidate for §XX.5 or a new element |
| Many produce new findings | The grammar is over-fit to exotic cases | The counted elements need structural review; the corpus was the problem, not the grammar |

**Observed.** All 20 cases returned at least one finding ID (77 IDs in all, about 3.9 per case); none returned NONE. The addenda read the findings as sitting at the sub-primitive level or at the edge of the primitive set, with none contradicting a primitive (§XXVII). The count matches the third row; the content is closer to the second. Decided at v1.0 (R16, O-11): read as refinement at the sub-primitive level, with the edge of the primitive set (Enable) declared in L-4. [D] Rung 4 for the counts, which are readable from §XXVII; [S] Rung 2 for the reading, which rests on the addenda's own interpretation.

### The cluster hypothesis test

The original sketch found clusters that cross-cut: 4 of 17 systems sat in two or more clusters and 1 in three. The expansion tests whether that overlap is a property of the exotic corpus or of the grammar.

- If ordinary systems cluster cleanly, the overlap was an artifact of the exotic corpus and the clusters are partitions for ordinary systems.
- If ordinary systems also cross-cut, the overlap is structural and the SG needs a cluster-graph model (§XIX.2 revision), not a partition.

**Observed.** The parking meter and the vending machine, both ordinary cases, each sit in three clusters (§XXVII, Clusters). That is the second branch. The cluster-graph model is queued, not applied (§XXIX). [S] Rung 2.

### What the queue does not do

- It does not replace §XX.6. A single ordinary-case finding does not admit a new element; it flags a candidate.
- It does not close the anchor-testing gap (R13-k).
- It does not fix the Anti-Hegemonic flag. The ordinary cases are Western-everyday systems and do not change the sourcing axis.

[S] Rung 2 for the read order; [R] Rung 3 for the cluster hypothesis test.

---

> **EXTENSION E9: STAGED MATERIAL (NOT PART OF v1.0)** · About 7 KB · Addresses: §XXXIII
>
> **LOAD WHEN:** Only if the purpose-metric work is resumed. Nothing in it is grammar.
>
> **SKIP WHEN:** Always, unless you are resuming that work.
>
> **NEEDS:** the Core.

## XXXIII. THE PURPOSE METRIC — STAGED, NOT APPLIED

**Status.** A staging record for the purpose-metric handoff notes (2026-10-09, versions v1.0 to v1.3; v1.2 and v1.3 are cumulative and contain the earlier drafts). It is not part of the grammar: no count in §XXIII or the header changes, and no finding is applied. At v1.0 the 23 purpose findings other than CS-107 and CS-110 are staged here (the density ruling, §XXXI R16 decision 3); CS-107 and CS-110 were decided in §XXX. The notes state "Not yet applied to the SG. Do not merge without a decision on each item," and advise against merging. The 25 findings are in the findings queue (§XXVII, CS-86 to CS-110); their open items are O-12 to O-40 (§XXXI R15); the density check is in §XXVII and F37. The worked examples in the notes (a student and a degree; a child and reading) are illustrative, not empirical. [M] sourced to the notes.

### The formal object

A purpose is a tuple P = (T, R, c, μ, τ, λ).

| Component | Meaning |
|:---|:---|
| **T** | Target: the state or relation pursued |
| **R** | Relevance function: which operations serve T |
| **c** | Cost function: what each operation costs |
| **μ** | Exchange vector: how cost components convert to the scalar metric (declared by the purpose) |
| **τ** | Termination: when the purpose is satisfied |
| **λ** | Discount rate: temporal discounting of reward (per-system constant) |

The purpose metric d_P(A, B) is the least total cost, over sequences of operations relevant to P (R⁻¹(1)), of carrying A to B. **Forward:** declare P, enumerate the relevant operations, assign costs, convert by μ, find the cheapest path. **Inverse:** observe a distance, enumerate candidate purposes, compute each one's distance, and select the purpose whose metric matches (this is what a reader does in saying "cat is near sat"). The structural chain is: purpose selects the operation set, which defines the edge weights, which determine the distance, which decides nearness. Without a purpose, the distance is undefined. [D] Rung 4 for the mathematics; [R] Rung 3 for the structural application.

### The cost function

Each operation has a cost vector over §VI's four Cost faces (Absolute, Opportunity, Transaction, Attention); a path's cost is the component-wise sum. "Cheapest" needs a preference order, so the notes adopt a declared exchange vector μ (single-currency conversion), over lexicographic ordering and Pareto fronts. Working answer: the time scalar is the metric and the four faces are the diagnostic reported after the shortest-time path is found. [R] Rung 3: a design choice, not a theorem.

### Force and effective distance

Force behind a purpose: M_S(P) = drive × willingness × hope × reward, multiplicative because a zero on any factor collapses pursuit. Reward = intrinsic + discounted reciprocal reward (reciprocal has magnitude, probability, delay and reciprocity ratio); delay is discounted by e^(−λt) with λ declared. Effective distance d*_S(P) = d_P(current, target) / M_S(P), the distance as experienced. Pursuit condition: S pursues P if and only if d*_S(P) < τ_S, the system's abandonment threshold. The notes relate the multiplicative form to expectancy-value theory (Vroom, 1964), attributed from model memory and unverified; it would enter the §XXXI ledger if applied. [R] Rung 3 for the structure; [S] Rung 2 for the discount model and the Vroom attribution.

### The six-layer purpose stack

1. Purpose structure P. 2. Force toward purpose M_S(P). 3. Nominal distance d_P. 4. Effective distance d*_S(P). 5. Behavior: pursue if d*_S(P) < τ_S. 6. Outcome: pursuit produces experience, which updates drive, hope, reward and willingness, so layer 6 feeds layer 2. [R] Rung 3.

### Purpose Chain Termination (CS-106)

| PCT mode | Condition | Effect on the metric |
|:---|:---|:---|
| **Foundational** | The chain ends in a declared purpose with a definite τ | Stable and finite; d*_S(P) is interpretable |
| **Regressive** | No anchor; every purpose defers upward; τ undefined | Unstable and growing; the system is in structural drift however much work it produces |
| **Circular** | The purpose serves itself | Self-consistent but uncorrectable from outside |

The notes propose PCT as a required declaration for any system with a declared P, and PCT: N/A for non-purposive systems (a paper clip, a door). [R] Rung 3.

### The question template (CS-108)

```
PURPOSE: P = (T, R, c, μ, τ, λ)
FORCE:   drive, willingness, hope, reward, M_S(P)
DISTANCE: d_P, d*_S(P)
PCT:     FOUNDATIONAL | REGRESSIVE | CIRCULAR
BEHAVIOR: pursuit continues iff d*_S(P) < τ_S
```

The template treats a question as a purpose tuple and returns a structural answer, not a moral one. Whether it is a specialization of the system read or a distinct read kind is O-37. [R] Rung 3.

### The SG's own purpose chain (CS-107, CS-110)

The notes read the SG through its own metric. T is "a finished SG": a grammar that reads any system with no unresolved findings and no unread cases. R includes reading cases, adding findings, applying handoffs, running Collapse Tests and revising sections. τ is undefined. The notes rate force high with hope declining as findings accumulate; they put nominal distance as large and growing (85 or more unadopted findings, unbounded unread cases, 30 or more open items, each fold adding findings faster than it resolves them) and the chain as Regressive. They offer three paths: **Path 1,** declare τ and the chain becomes Foundational and finishable; **Path 2,** declare a living grammar, so the regress is the design and the chain terminates in declared circularity; **Path 3,** say nothing (the current state), which the notes call the only structurally dishonest path. The finding is not that the SG is badly built; it is that τ is undeclared. Neither the finding nor a path has been confirmed or chosen. [R] Rung 3; the choice is the author's.

### The notes' recommended order (for reference)

Adopt the twelve findings the notes label adoptable (CS-86, 87, 88, 92, 93, 98, 99, 100, 101, 106, 108, 109); decide CS-107 and CS-110; revise §XX.5 for the gap; add the gap to §XXVII with purpose-conditional readability; add the purpose metric and the question template to §XXIV; add the meta-metric and τ_S to §XX; defer the eleven below-density findings; reference the notes from §XXXI; run a second corpus expansion on purpose-bearing systems to build density. This specification's check (§XXVII, F37) finds the seven findings that add an element with a §XX.6 minimum (CS-86, 87, 88, 100, 101, 106, 109) below that minimum, so the order stands as the notes' proposal, not as a finding of this specification.

---

## END OF STRUCTURAL GRAMMAR — FULL CURRENT STATE

- **Name:** Structural Grammar.
- **Author:** Sheldon K. Salmon (ORCID 0009-0005-8057-5115).
- **Historical nickname:** Alphabet (pars pro toto — rejected as inadequate).
- **Working primitives:** 18.
- **Read kinds:** 2.
- **Composition rules:** 8 (5 settled + 3 scoped).
- **Named compositions:** 5.
- **Read-rule properties:** 16.
- **Read-rule derived reads:** 4.
- **System-level properties:** 6.
- **Structural relationships:** 2.
- **Epistemic mechanisms:** 7.
- **Layers:** 11.
- **Test protocols:** 7.
- **Tag system:** 5 tags ([D] · [R] · [S] · [?] · [M]) + 6 sub-rungs (Rung 5 to Rung 0).
- **Tests passed:** 39 systems across 8+ domains (15 original; rows 16 to 37 provisional, from the corpus-expansion addenda; rows 38 and 39 from the v0.3 handoff).
- **Candidates rejected:** 1 (Differential Read, by ATP). Findings rejected at v1.0: 3 (§XXIX).
- **Collapses applied:** 14 across three passes.
- **Version:** v1.0, a declared finite project (Path 1, §XXX), frozen as a baseline and awaiting a fresh-context audit. Built from the Post-Invariant-Testing fold, the v0.3 and v0.3.1 handoff folds, and the ten decisions recorded in §XXXI R16. The purpose-metric notes (CS-86 to CS-110) are staged in §XXXIII and are not part of v1.0.
- **Created:** October 5, 2026.
- **Revised:** October 10, 2026 (v1.0 freeze: ten open decisions resolved, §XXXI R16; file organized into Orientation, Core and Extensions). Earlier: October 9, 2026 (Post-Invariant-Testing fold; v0.3 and v0.3.1 handoff folds). No grammar element was added at v1.0; the Core is the elements as they stood after the v0.3 fold, plus small clarifications and fixes (seven findings applied; F25, F33, F34 and F38 fixed), all listed in R16.

This is the current, complete, and only authoritative state of the Structural Grammar. Nothing is compressed. Nothing is truncated. Save this as the working file.
