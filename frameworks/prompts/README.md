# frameworks/prompts — prompt and prose-transformation frameworks

| File | Framework | Version | Lines |
|---|---|---|---|
| [`DUAL-HELIX-v2.0.md`](DUAL-HELIX-v2.0.md) | DUAL-HELIX ("upgraded prompt wrapper — VELA · TOPOS · VELA-C") | v2.0 (March 2026) | 92 |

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
