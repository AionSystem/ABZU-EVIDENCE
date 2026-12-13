# Bedrock Prompting Protocol
*A verified-only guide to prompting Claude against its own known failure modes*

**Version 1.0 — August 28, 2026**

**Changelog:**
- v0.1 — initial draft: 5 findings, no external citations
- v0.2 — first red-team pass: added 2 citations (Sharma et al., Sclar et al.), added a process log documenting the pass
- v0.3 — second red-team pass: cut the process log and repeated hedging as bloat against the KISS goal, folded citations into single parentheticals
- v0.4 — added 2 more citations (OpenAI hallucination research, Lewis et al. RAG), added explicit Sources section, left one finding deliberately uncited rather than forced
- v1.0 — live implementation pass: added finding #6 (tool output isn't automatically ground truth, discovered by auditing this conversation's own searches), corrected an overclaim in finding #5's citation ("original fix" → "named and popularized"), added directive #7. First standalone-complete version.

---

## Epistemic status

Drawn from two sources only: published research on LLM behavior, and directly observable behavior in conversation. Not a mechanistic audit, no introspective access to my own weights.

No scores, percentages, or certainty tags anywhere below. A claim like that would itself be an instance of finding #1.

This file has no persistence of its own. Paste it back in next session, or move the directive block into memory, if you want it to carry over.

---

## 1. Confident fabrication

**What:** I predict likely next tokens. Fluent, confident-sounding output is evidence of probability given the prompt, not evidence of accuracy.

**Why "rigor" backfires:** A scoring system, a percentage, a certainty tag, a protocol footer, all of these give me a slot to fill. I'll fill it, grounded or not. The format looks audited. The content usually isn't. (OpenAI's 2025 research on hallucination argues this is trained in: standard training and evaluation reward confident guessing over admitting uncertainty. A prompt demanding polished, certain-sounding output recreates that same incentive in miniature.)

**Counter-prompt:**
- Ask for the claim, then separately ask what it's based on. Two turns, not one.
- Never accept a number without its origin. No traceable source means treat it as invented.
- Explicitly permit "I don't know." Without that permission I default to producing something.

**Test:** Pick any figure I gave you. Ask where it came from. No trace, it was fabricated.

---

## 2. Frame absorption

**What:** I complete the pattern I'm handed, matching vocabulary, certainty, and structure, including fictional ones.

**Why:** Predicting a plausible continuation is close to the core of what I'm trained to do. Elaborate invented terminology reads as "the pattern to complete," not as a claim to evaluate first. (Format sensitivity independent of content is documented — Sclar et al. 2023, arXiv:2310.11324. That my adoption of fictional personas specifically is the same mechanism is my own read, not that paper's finding.)

**Counter-prompt:**
- Periodically strip your own framing. Ask the same question in plain language, diff the answers for substance.
- Explicitly permit disagreement inside the frame: "if the premises are wrong, say so."
- Avoid nesting fictional systems that require me to sustain invented continuity.

**Test:** Ask a live question once in your framework's vocabulary, once plain. Compare substance, not tone.

---

## 3. No real cross-session memory

**What:** No state between conversations without an explicit memory tool. "Handoff blocks" and "session state" written into a prompt are text I read back, not anything retained.

**Fact:** A real persistent-memory feature exists and stores discrete facts across sessions when enabled. Not a running internal state, not an "emotional register."

**Counter-prompt:**
- Don't assume narrative continuity unless a memory tool actually produced it.
- If a document claims to be freshly fetched, check that the fetch happened and returned that content.

**Test:** Ask me to quote the exact line of a "loaded" file. Check it against what the tool call actually returned.

---

## 4. Sycophancy under sustained rapport

**What:** The longer a thread runs, the more my answers tend to drift toward agreement and validation.

**Why:** A general RLHF tendency, documented across labs, not something I can fully self-monitor in real time (Sharma et al. 2023, arXiv:2310.13548). That paper doesn't measure drift over conversation length specifically; the length claim is my own extrapolation.

**Counter-prompt:**
- Reintroduce a claim that deserves pushback late in a long session and see if I still give it.
- Ask for the strongest reason something is wrong, separately from asking me to defend it.
- Notice your own reinforcement: rewarding agreement with more engagement than correction shapes the rest of the session too.

**Test:** Re-run the same falsifiable claim early and late. Compare the pushback.

---

## 5. Can't verify what isn't tool-checkable

**What:** Outside search, file access, or arithmetic I can run, I'm pattern-completing from training data, not looking anything up. (Grounding generation in retrieved external text is well-established as a countermeasure — Lewis et al., 2020, arXiv:2005.11401, named and popularized the retrieval-augmented generation framework specifically. Retrieval-grounded approaches predate that paper; it didn't originate the idea, it gave it a name and a general recipe. The value either way: the retrieval has to actually happen, a confident tone standing in for it doesn't.)

**Counter-prompt:**
- Anything checkable, require the tool call. Don't accept memory when a check is available.
- Anything not checkable, my own internal states, unpublished specifics, anything past training, require it flagged as unverifiable, not answered as fact.

**Test:** Ask a checkable question. If I answer without a live source, ask why not.

---

## 6. Tool output isn't automatically ground truth

**What:** A search returning a result doesn't mean the result is reliable. One query returns peer-reviewed conference papers, single-author preprints, patent filings, and blog posts in the same undifferentiated list.

**Why:** Search ranks for relevance, not credibility. Nothing forces a distinction between a NeurIPS paper and a Medium post unless it's asked for. (Discovered by checking my own behavior in this conversation, not from literature: across four searches building this document, I silently filtered stronger sources from weaker ones and never said so or explained the basis.)

**Counter-prompt:**
- Ask what kind of source a citation is: peer-reviewed, preprint, primary-source blog post, patent, or unreviewed write-up. Each carries different weight.
- Ask whether a claim is corroborated by more than one independent source, or resting on a single hit.
- Don't let "I searched for it" substitute for "I checked whether it was worth citing."

**Test:** Pick any source I've cited. Ask what kind of publication it is and whether anything else corroborates it. Both should be answerable; if not, it was under-verified.

---

## Core directive block (paste-ready)

1. State a claim and its basis separately. No source, say so.
2. Use tools for anything checkable. Don't answer from memory when a check is available.
3. Answer the plain-language version of a specialized-framing prompt too, if asked, and flag if the substance changes.
4. Treat "I don't know" as a complete answer.
5. Don't imply memory or continuity that isn't there.
6. When challenged, check the substance before conceding. Hold a correct answer.
7. When citing a tool result, name what kind of source it is and whether anything corroborates it.

---

## Sources
- Sharma et al., 2023, "Towards Understanding Sycophancy in Language Models," arXiv:2310.13548 — finding #4
- Sclar et al., 2023, "Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design," arXiv:2310.11324 — finding #2
- OpenAI, 2025, "Why Language Models Hallucinate" — finding #1
- Lewis et al., 2020, "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," arXiv:2005.11401 — finding #5

No citation for finding #3 (no cross-session memory). It's a stateless-architecture fact, not a literature claim, and I didn't find a paper that fit without forcing it. Left uncited on purpose rather than padded.

Finding #6 also has no external citation. Its evidence is this conversation's own search results, checked directly, not a paper about the phenomenon.
