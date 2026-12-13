# frameworks/prompts — prompt and prose-transformation frameworks

| File | Framework | Version | Lines |
|---|---|---|---|
| [`DUAL-HELIX-v2.0.md`](DUAL-HELIX-v2.0.md) | DUAL-HELIX ("upgraded prompt wrapper — VELA · TOPOS · VELA-C") | v2.0 (March 2026) | 92 |
| [`BEDROCK-PROMPTING-PROTOCOL-v1.0.md`](BEDROCK-PROMPTING-PROTOCOL-v1.0.md) | BEDROCK PROMPTING PROTOCOL — verified-only guide to prompting Claude against its own failure modes | v1.0 (2026-08-28) | 131 |
| [`CURRENT-RIDER-PROTOCOL-v3.1.md`](CURRENT-RIDER-PROTOCOL-v3.1.md) | CURRENT RIDER PROTOCOL — identity-first delivery layer for the Bedrock directives | v3.1 (stopped, round 3 of 3) | 462 |

## DUAL-HELIX v2.0

**Identity.** Architect Sheldon K. Salmon (AI Reliability Architect) · co-architect Claude (Anthropic) · supersedes Dual-Helix v1.2 · March 2026. *This is not a code framework* — it is a **prompt template** for turning an input into "pellucid, high-density prose" while preserving its core essence.

**What it is.** A fixed prompt in which two "strands" — **VELA** (token-to-user) and **VELA-C** (session-to-repository) — are held in the right relationship by a **base-pair layer, TOPOS** ("persistent shape"), and a **helix prompt** activates the whole structure. The v2.0 change is that TOPOS runs **first and last**: a shape is named before the work and a *deformation check* confirms it survived compression.

| Part | Content | Line |
|---|---|---|
| Architecture diagram | VELA ↕ TOPOS base pairs ↕ VELA-C, prompt on top | 16 |
| **The prompt** | Input → *TOPOS Base Pair Activation* (persistent shape, containment surface, steering geometry) → Task → Preliminary Extraction (sharpest paradox) → Analogize Spatially (≤ 120 words, outsider observer) → Structure Rigorously (3–5 diagnostic tells, each with a falsifying external test) → Condense Stringently → **Deformation Check** → Output format → fixed closing line ("Perfection is so boring — let's evolve [theme] into dragon lairs.") | 30 |
| What changed from v1.2 | v1.2 had two strands and a shared threshold; v2.0 adds the base-pair layer, helix role for the prompt, and the deformation check | 64 |
| Usage note | `[R]` TOPOS step is mandatory and not cosmetic; `[S]` every AION framework processed through it carries a TOPOS shape declaration as its first epistemic act | 78 |

**Relevance to this project.** It is a reusable **LLM prompt component** (the plugin direction): a deterministic, step-ordered prompt with a self-check. It is a candidate for the "prose transformation / summarisation" side of the tool and for how framework documents are condensed — not for code analysis.

**Standalone status (see `../FRAMEWORK-TASKS.md`).** ✗ S2/S5 — **VELA, VELA-C, TOPOS, "the veils", "the bin / shared bin mechanics" are used but never defined** in this document; they presumably have their own specs (not supplied). ✗ S6/S7 — no dependency header, and no machine-readable form of the prompt's steps. Also note the output is required to end with a fixed whimsical sentence, which would have to be optional for general (non-AION) use.

## BEDROCK PROMPTING PROTOCOL v1.0 — `BEDROCK-PROMPTING-PROTOCOL-v1.0.md`

> **Reading depth.** Read **in full** (131 lines).

**Identity.** Written in the **first person from the model's point of view** ("I predict likely next tokens"); v1.0, 2026-08-28; five-version changelog (v0.1 → v1.0, each a red-team pass). Its epistemic status is stated: drawn from published research on LLM behaviour and from observable behaviour in conversation; "no scores, percentages, or certainty tags anywhere".

**What it is.** Six *known failure modes* of an LLM, each with **What / Why / Counter-prompt / Test**, plus a paste-ready 7-line **core directive block**: (1) confident fabrication · (2) frame absorption · (3) no cross-session memory · (4) sycophancy under rapport · (5) can't verify what isn't tool-checkable · (6) tool output isn't automatically ground truth. Four citations (Sharma 2023, Sclar 2023, OpenAI 2025, Lewis 2020); findings 3 and 6 are deliberately uncited. The seven directives (line 113) are the "directive source" that CRP, the Red-Team Protocol and BP all point back to.

| Part | Line |
|---|---|
| Epistemic status | 15 |
| Findings 1–6 | 25 · 40 · 55 · 69 · 84 · 96 |
| Core directive block (paste-ready) | 111 |
| Sources | 123 |

**Relevance to this package — high.** The directive block is directly usable as the **system-prompt content of the LLM plugin and of `llm.py` test-generation calls**: "state a claim and its basis separately", "use tools for anything checkable", "treat 'I don't know' as a complete answer", "when citing a tool result, name what kind of source it is". Its **tests** ("pick any figure, ask where it came from") are runnable as evaluation cases. Nothing in `src/` implements it yet.

**Standalone status.** ✔ S1–S3 (no framework dependency; not an AION framework in form), ✔ S4 (changelog), ✗ S7 (prose, no schema), ~ S8 (D39: "no certainty tags anywhere" vs BP's HIGH/MODERATE/LOW bands).

## CURRENT RIDER PROTOCOL v3.1 — `CURRENT-RIDER-PROTOCOL-v3.1.md`

> **Reading depth.** Read **in full** (462 lines).

**Identity.** "An identity-first delivery layer, bound by the Bedrock Prompting Protocol"; **v3.1, final under the current purpose, stopped at round 3 of BP v1.0's 3-round cap**; `UNAUDITED`. Standing frameworks referenced: BP v1.0, SG v0.3.1, SB v0.6, RESEARCH v3.1.

**What it is.** A test of whether **identity-framing a directive block** ("You are the analyst who finds what kills a document") produces substantively different output from the plain Bedrock directive list — and, where it does, a wrapper that delivers six checkable behaviours (basis-before-claim, source-tier, "I don't know", hold ground, no false continuity, verify-before-assert) *without* a persona narrative. Its own conclusion is that the identity wrapper may be **decorative** and that this is untested (§8, §10).

| Part | Content | Line |
|---|---|---|
| §P Purpose / τ / invariant / reflexivity (declared, **not proven** until the test runs) | | 10 |
| §0 Two sources and the inheritance boundary | directive content from Bedrock Prompting, structural fixes from the Red-Team Protocol | 35 |
| §1 Subject · §2 Scale (behavioral / borderline / narrative, ±1 tier) · §3 Output purpose | | 83 · 94 · 115 |
| §4 Bedrock directive mapping (6 of 7 inherited; plain-language directive not) | | 132 |
| §5 Scope boundary = primary element (Collapse Test: Bound) | licensed vs not licensed (badge-making, persona continuity, simulated memory) | 147 |
| §6 Five principles | identity before instruction, pattern resonance, positive restatement, hybrid braking, continuous reinforcement | 180 |
| §7 **Paste-ready block** (self-tiered Behavioral) | | 222 |
| §8 **Falsifiability test** (run once with the CRP block, once with the plain Bedrock block; diff substance; runner declared) | | 276 |
| §9 Handoff, **EVIDENCE_ROW**, enforcement · §10 Limits · §11 Migration · §12 Integrity · §13 Status | | 311 · 357 · 370 · 395 · 434 |

**Relevance to this package.** §8's A/B protocol (framed prompt vs plain prompt, diff for substance) is exactly the **evaluation harness the LLM plugin needs** for any prompt it ships; `EVIDENCE_ROW` is a ready per-run record shape (compare `compliance_manifest.json`). The block itself is a candidate plugin system prompt — but only after the test is run, per the protocol's own §10.

**Standalone status.** ✗ S1/S2 (BP, SG, SB, RESEARCH are needed to read §0, §5.4, §P.4; RESEARCH is not supplied), ✔ S4, ~ S7 (EVIDENCE_ROW is a field list), ✗ S8 (D39 `confidence 50` in §13, D35 "Standalone: YES").
