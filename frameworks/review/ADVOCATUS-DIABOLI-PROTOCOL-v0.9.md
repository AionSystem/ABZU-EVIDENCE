# Advocatus Diaboli Protocol
*A structural red-team method built from a 300-year-old adversarial evidentiary institution — the Catholic Church's canonization process. The historical mechanics are real and sourced; applying them to modern document review is this document's own analogy, not a historical fact — see the falsifiability finding under Open findings.*

**Version 0.9 — August 31, 2026**
Bound by Bedrock Prompting Protocol v1.0 and Current Rider Protocol v2.0. No certainty score, percentage, or protocol footer on this document, per both.

**Changelog:**
- v0.1 — first construction from Promotor Fidei / Lambertini source material.
- v0.2 — red-teamed v0.1 against its own directive block, in the same session as both, the same method Bedrock used on itself. Folded three corrections: clarified an ambiguous self-reference in the Epistemic status section, removed an uncited sub-claim from check 5 that traced to a source dropped during the earlier primary-source revision, and strengthened check 1's own test (the v0.1 version could be satisfied by checking a single section). Left three findings open, plus a fourth added after the fact (uneven sourcing rigor) — listed under "Open findings" below.
- v0.3 — open finding #1 answered, not by editing the finding away but by a stated design direction: see "Resolved" note under Open findings.
- v0.4 — tested what was actually testable this session (the uneven-rigor finding, via search) rather than what wasn't (the falsifiability diff test needs a real document; the independent counter-check needs a second reviewer — both genuinely deferred, not avoided). Result: checks 3–4's source is transcription-verified across three independent mirrors, not independently corroborated by a second author. Found and added one new citation as a byproduct, corroborating the already-resolved 1983 finding from a source not used before.
- v0.5 — skeleton to full framework: added Purpose & Scope, Definitions, Operating sequence, a fuller Tier-split specification (extending v0.3), Output format, and one illustrative worked example. Written so another AI reading this document cold — without this conversation's context — can execute it, not just understand the historical reasoning behind it. Nothing in this pass required new outside research, so no citation changes; new sections are marked where they extend an existing open item (the tier split) versus where they're new structural additions.
- v0.6 — ran the full Operating sequence and Output format against this document itself, formally, not the looser v0.2 pass. Found the worked example didn't follow the Output format template it was meant to demonstrate, and the paste-ready directive block was still v0.2-era and hadn't been updated for anything added in v0.5 — both rated high severity and blocking, both fixed here. A subtitle overclaim, an unconfirmed severity-ceiling assumption, and a missed cross-reference between Operating sequence and the worked example were logged as lower-severity and left as-is. One new open finding: the Tier-split's placement of check 4 in Tier 2 is in mild tension with what the worked example actually showed.
- v0.7 — first run against a real document (a published, DOI'd EU AI Act structural-analysis report that had already survived three internal adversarial passes plus two rounds of internal Gauntlet verification). Found genuine, previously-uncaught issues, most notably a direct tension between the source document's own Method section and its "independent verification" cover-page claim. Half of the falsifiability diff test is now done — real, not toy. The other half (a plain-checklist pass on the same document, diffed against this one) is still open. Evidenced lines added to checks 1, 3, 4, 6, and 7 below.
- v0.8 — completed the falsifiability diff test: plain-instruction pass on the same real document, no ADP structure or vocabulary, two of the report's own legislative claims spot-checked against independent sources and confirmed accurate. Result, honestly: three of five v0.7 findings replicate under plain skepticism, one replicates weaker, one (Finding 1's certainty-of-measurement gap) needed check 6's specific structure. The plain pass also found a real gap in ADP's own coverage — none of the seven checks question selective disclosure — that ADP missed on the same document. Logged as a new open finding, not folded into an eighth check without your decision.
- v0.9 — added a full independent demonstration pass against a real, external document the operator did not author: the EU AI Act, Articles 51–56, as amended by Regulation (EU) 2026/1744. Run as a standalone section (below), not folded into the self-test — the v0.7/v0.8 self-test material is unchanged and now framed as Stage 1 of a two-stage demonstration arc, with the independent pass as Stage 2. The independent pass produced seven findings, including one evidence-integrity gap caught by check 1 alone (the Commission's own implementation-guidance tool displaying superseded statutory text) and a full seven-part admissibility-gate run on a numeric threshold claim that again distinguished measurement-certainty from construct-certainty — the specific distinction general skepticism doesn't reliably produce. Five checks (1, 3, 4, 6, 7) gained a dated "Evidenced (v0.9)" line; none were modified. None of v0.8's five open findings are closed by this pass — see the updated Open findings section for what moved and what didn't, including one place where this update corrects rather than confirms a premise about what the independent pass actually contains.

---

## Epistemic status

Built from the historical record of the Promotor Fidei (popularly, Advocatus Diaboli) office and Prospero Lambertini's *De Servorum Dei Beatificatione et Beatorum Canonizatione* (1734–1738). Corroborated across multiple secondary sources — an encyclopedia entry, peer-reviewed academic work on Lambertini's own writing, and several independently-authored pieces that agree on the same seven-criteria list.

**Update:** *Divinus Perfectionis Magister* (1983) has now been pulled and read directly from vatican.va — full primary text, not a secondary description of it. Two corrections came out of that check (see the meta-check section below): several secondary sources describing the 1983 reform were wrong or overstated in ways the primary text doesn't support. This is Bedrock's check 6 (extrapolation-vs-established) firing on this document's own reference material before you ever ran this framework on someone else's document — not this document's own check 6, which is the unrelated Lambertini admissibility gate. (v0.2: the v0.1 wording said "the framework's own check 6" without saying which framework, and the two documents' check 6 are unrelated — caught in this pass.)

Still open: the exact canon number(s) in the 1917 *Codex Iuris Canonici* covering the Promotor Fidei. Multiple targeted searches didn't surface it in snippet form — the 1917 Code exists in full online but isn't reliably searchable that way. Named as a real gap, not filled with a plausible-sounding guess.

Unlike Bedrock v0.2, whose "Evidenced" field cites real instances from your own live sessions, this framework's evidence base is a documented historical institution — not yet live usage in your own practice. Once you run this against a real document, add your own "Evidenced" line under each check the way Bedrock did across its versions.

---

## Purpose & scope

For structural adversarial review of a finished or near-finished document — contract, policy, spec, framework, filing. Built for the category of work described in the operator's own standing bio: finding what kills a document before it costs someone.

Not for: drafting the document under review, legal-sufficiency opinions, or anything requiring a licensed professional's sign-off. This framework finds and names structural failure nodes. It does not certify a document as legally sound, safe, or compliant. Running this protocol against a document and finding nothing means this pass didn't find a problem — not that the document has none.

Applies best to documents with: defined obligations or rights, claims of results or protection, reliance on expert opinion or outside benchmarks, and at least one party whose interests could diverge from another's. A document with none of those — a pure narrative, for instance — gives checks 4 and 7 nothing to grip. That's a scope mismatch to name explicitly (per Phase 0 below), not a framework failure to paper over.

---

## Definitions

Terms used throughout the checks, defined once here rather than re-explained in each one:

- **Full-dossier**: every section, clause, or claim in the document under review — not a sample chosen because it looked risky.
- **Hard gate**: a finding that blocks the document from proceeding (shipping, signing, filing) until resolved. Contrasted with a **logged finding**, which is recorded while the document proceeds anyway.
- **Severity tier**: how consequential a finding is if left unaddressed. This framework uses the operator's own S3 (Structural) / S4 (Catastrophic) labels, from published work, rather than inventing a new scale. S1 and S2 are not defined anywhere in this framework's source material. Left unspecified here rather than guessed at — if working S1/S2 definitions exist, they belong in this section before this framework runs against a real document. Also unconfirmed: whether S4 is actually the ceiling of the real taxonomy, or whether a higher tier exists that this document simply hasn't seen. "Highest severity tier" below means "highest tier known to this document," not a verified maximum.
- **Extraordinary claim**: a claim of a novel, unprecedented, or outlier result — presented as breaking the normal pattern rather than following it.
- **Counter-expert**: an expert, benchmark, or corroborating source selected by the party reviewing the document, not by the party whose claim is under review.
- **Tier 1 / Tier 2**: the capacity split from the v0.3 resolution under Open findings. Tier 1 is high-volume, lower-judgment work — a coded-tooling candidate. Tier 2 is low-volume, high-judgment work — stays with an accountable human. See "Tier-split specification" below for which check goes where.

---

## Checks

**1. Full-dossier objection duty (no selective sampling)**
- What: Object to every piece of submitted evidence, not a representative sample.
- Historical basis: codified duty of the Promotor Fidei — submitting written objections (*animadversiones*) against all evidence presented for the candidate, with all documents required to pass through his examination first.
- Application: every clause gets an objection pass, not just the ones that look suspicious on a skim. A clean-looking clause is exactly where an undefined term or an unclosed loophole hides.
- Counter-prompt: "Object to every section of this document in turn, including the ones that look fine. State explicitly which sections you checked and found clean, and why."
- Test: list every section of the document by name, next to either "flagged" or "checked clean." A section missing from that list — neither flagged nor marked clean — means it wasn't actually reviewed. (v0.2 correction: the v0.1 test only asked about one unflagged section, satisfiable by checking a single section and ignoring the rest — weaker than the check it's meant to verify.)
- Evidenced (v0.7): full sweep of a real 28-page report surfaced a Killed List entry (5 of 6 named, the 6th described only as "a cumulative artifact") that stood out precisely because everything else in that document was dated, sourced, or quoted — a completeness gap the document's own extensive internal review process hadn't flagged.
- Evidenced (v0.9): the independent EU AI Act pass's Finding 4 — the Commission's own implementation-guidance tool (the AI Act Service Desk) displaying superseded Article 56 text, a month after the amendment took effect — was caught by the full-dossier sweep itself, not by any of the six substantive checks further down the list. The sweep's job is coverage, not judgment, and this is what coverage alone finds.

**2. Hard gate, not advisory log**
- What: an objection blocks progress until it's answered — it isn't merely recorded and carried forward.
- Historical basis: the doubts the Promotor Fidei raised had to be satisfactorily answered before any further step in the process could proceed.
- Application: a finding at your highest severity tier (S4/Catastrophic) should stop a document from shipping until resolved, not get filed as a known issue and waved through.
- Counter-prompt: "For any finding above [severity threshold], state explicitly: does this block release, or is it logged-and-proceed? Justify which."
- Test: take your last Catastrophic finding. Did the document actually stop moving, or did it ship anyway with the finding attached as a note?

**3. Natural-explanation-first duty**
- What: before accepting an extraordinary claim, produce the mundane explanation and rule it out first.
- Historical basis: it was the Promotor Fidei's specific duty to suggest natural explanations for alleged miracles before any supernatural one was entertained.
- Application: before crediting a document's claimed novel result, breakthrough clause, or unprecedented protection, write the boring competing explanation (error, cherry-picked framing, standard boilerplate in disguise) and show why it doesn't hold.
- Counter-prompt: "For each claim presented as novel or extraordinary in this document, state the most likely mundane alternative, then say whether it's ruled out."
- Test: take the document's single strongest claim. What would the boring version of that claim look like — and did anyone check?
- Evidenced (v0.7): a real report's thesis-corroboration section named one mundane alternative for a legislative pattern it treated as thesis-supporting evidence, but not a second, at-least-equally-plausible one (differential lobbying pressure by affected-population size) — found by asking specifically what wasn't named, not what was.
- Evidenced (v0.9): on the EU AI Act's 10²⁵ FLOP systemic-risk threshold, the mundane alternative — that the figure is a calibrated legislative proxy pegged to contemporaneous frontier-model compute budgets, not a validated causal mapping from compute to the harms it's meant to flag — didn't have to be dug for. The Regulation's own Recital 111 states it plainly ("according to the state of the art at the time of entry into force"). Ruled out? No, and the Regulation doesn't claim otherwise — the more interesting case here is a document being honest about its own extraordinary claim's limits, which check 3 still has to verify rather than assume.

**4. Motive-adversarial duty**
- What: surface the self-interested motive behind conduct or language framed as purely principled.
- Historical basis: the Promotor Fidei was charged with bringing forward human and selfish motives for deeds otherwise accounted heroic virtue.
- Application: for a policy, contract, or spec, ask who benefits most from each clause as written, and whether the stated justification actually matches the incentive.
- Counter-prompt: "For each obligation or right defined in this document, name who benefits most from the current wording, and whether that matches the document's stated rationale."
- Test: pick the clause most favorable to the drafting party. Does its stated justification survive once the incentive is named out loud?
- Evidenced (v0.7): applied to a real resolution's attestation-penalty mechanism, surfaced a chilling-effect risk on the exact class of small actor the mechanism was built to protect — not visible from the mechanism's stated rationale alone, only from asking who actually faces the downside risk of an ambiguous call. Applied reflexively to the reviewed document's own credibility framing, this check also raised a fair structural question about incentive and severity calibration in adversarial-analysis-as-business-proof work generally — not a claim about intent, a pattern worth naming the same way the document names its own limitations.
- Evidenced (v0.9): on the EU AI Act, check 4 flagged the Commission's delegated-act power to redefine the very thresholds that trigger its own enforcement jurisdiction — the same self-dealing shape as this document's own worked example below — but cleared it after finding the Art. 97 objection/revocation safeguards genuinely counterbalance the threshold-setting half of that power. The check's discipline is what kept this from becoming a false positive: the incentive is real, the counterweight is also real, and naming both is the point.

**5. Interrogatory pre-design**
- What: write the adversarial questions before evidence is taken, not just critique after the fact.
- Historical basis: the Promotor Fidei formulated the questions for witness examination in advance. (v0.2 correction: an earlier draft additionally claimed this was "later formally codified" as an interrogatory-preparation duty in the 1917 Code specifically — that detail traced to a source that got dropped from this document's own references during the primary-source revision. Removed rather than left uncited; if the 1917-codification specifics matter later, they need their own source before going back in.)
- Application: before a stakeholder interview, an audit call, or a claims-verification session tied to this document, draft the adversarial question list in advance. Don't rely on improvising challenges in the room.
- Counter-prompt: "Before this document goes into any live review, draft the five hardest questions someone should be asked about it — in advance, not reactively."
- Test: did a hard question actually get asked in the session, or did it only occur to you afterward?

**6. Extraordinary-claim admissibility gate (Lambertini's seven)**
- What: a specific seven-part test for accepting any claim of an extraordinary or unprecedented result — not a vague "seems too good to be true" instinct.
- Historical basis (corroborated across five independently-authored sources, all describing the same criteria still in clinical use at Lourdes today): the condition/result must be (1) severe or significant with a poor baseline trajectory, (2) precisely and certainly established, (3) free of any confounding intervention that could explain the change, (4) sudden and complete rather than gradual, (5) free of relapse over time, (6) a genuine resolution rather than a temporary remission, and (7) checked one final time for any possible mundane explanation before being accepted as unexplained.
- Application: run an outlier claim in a document — an unprecedented performance number, a clause claimed to close every loophole, a result claimed to break the normal pattern — through all seven: was the baseline bad enough for the claim to be meaningful, is the measurement solid, was anything else present that could explain it, was the change as clean as claimed, has it held up over time, is it a real fix or a patch, and — last — is there still a boring explanation nobody's ruled out.
- Counter-prompt: "Take the single most extraordinary claim in this document. Run it through all seven admissibility questions, one at a time. Where any answer is unknown, say so — don't fill the gap."
- Test: which of the seven does the document not have an answer for? That's the claim's weakest point, named specifically.
- Evidenced (v0.7): run against a real document's top-severity finding, sub-question 2 (certainty of measurement) exposed that the finding's core claim was an untested, three-week-old prediction, not an observed failure — a gap the document's own severity-justification section, written with real rigor, hadn't itself surfaced, because its own process had no occasion to ask that specific sub-question.
- Evidenced (v0.9): on the EU AI Act's 10²⁵ FLOP threshold claim, the seven sub-questions produced a differentiated result general skepticism doesn't reliably organize on its own: sub-questions 3, 6, and 7 were answerable and unfavorable to the claim's precision, straight from the primary text's own recitals; sub-question 4 was a category mismatch (a legislative bright line isn't a biological before/after event, and forcing the fit would have been the error); sub-question 5 was genuinely unknown, untested by time as of this pass. The load-bearing distinction the check forced — certainty of the measurement (FLOPs, precise) versus certainty of the construct the measurement stands in for (systemic risk, approximate) — is exactly the kind of split a single "seems too good to be true" instinct tends to collapse into one undifferentiated judgment.

**7. Independent counter-expert requirement**
- What: when an expert opinion supports the claim under review, an independent counter-expert — chosen by the reviewing body, not the party making the claim — evaluates it separately.
- Historical basis: for the ante-preparatory congregation on alleged miracles, the required documentation included opinions from two physicians, one chosen by the postulator (the party arguing *for* the cause) and one chosen by the Congregation of Rites itself — not two experts both picked by the same side.
- Application: for any document leaning on an expert opinion, technical benchmark, or outside audit to support its strongest claim, check who selected that expert. If the drafting party chose the only expert in the room, that's not corroboration — it's one witness, dressed as two.
- Counter-prompt: "For any expert opinion, benchmark, or third-party audit this document relies on, name who selected that expert or vendor, and whether an independently-selected counter-opinion exists."
- Test: take the document's most load-bearing expert citation. Ask who picked that expert, and whether anyone not aligned with the document's outcome was asked to weigh in.
- Evidenced (v0.7): applied to a real document's own headline credibility claim rather than a citation buried inside it — found that the claimed "independent verification" and the document's own description of its production pipeline directly conflicted, once asked who or what actually constituted the independent party. This was the single highest-value finding of the pass, and it's the same structural question this framework's own Open findings still can't answer about itself.
- Evidenced (v0.9): the EU AI Act's systemic-risk classification-rebuttal process (Art. 52) shows the historical two-physician pattern inverted rather than absent: the same body — the Commission — sets the threshold, receives a provider's rebuttal, and rules on it, with no formal provider-selected counter-expert built into that specific process, even though a Commission-selected scientific panel (Art. 68) sits on the alerting side. The finding names a structural asymmetry, not a due-process violation — the surrounding procedural-rights and judicial-review provisions were named alongside it, not left out to sharpen the point.

---

## Operating sequence

The seven checks aren't a flat list to run in arbitrary order — some depend on others running first, and some only trigger under specific conditions. This section is new in v0.5; it didn't exist in the skeleton.

**Phase 0 — Intake.** Confirm the document fits Purpose & Scope above. Where it doesn't (no obligations/rights, no outlier claims, no expert reliance), name which checks don't apply and why, rather than forcing an answer — the same discipline check 3's "purpose-fit" principle asks of the document under review, applied here to this framework's own use of itself.

**Phase 1 — Full-dossier sweep (check 1).** Section by section. Produces the flagged/checked-clean list check 1's test requires. This is the foundation everything downstream references — nothing later should cite a section that wasn't on this list.

**Phase 2 — Per-section checks, triggered by content found in Phase 1:**
- Any obligation or right defined → check 4.
- Any claim presented as novel, unprecedented, or extraordinary → check 3. If it's a specific outlier-result claim (a number, a benchmark, a performance figure) → also check 6.
- Any reliance on an expert opinion, benchmark, or outside audit → check 7.

These triggers often converge on one underlying fact rather than surfacing three independent problems — the worked example below shows checks 4, 6, and 7 all resolving from the same single fact in one clause. Treat convergence as confirmation the finding is real, not as three findings to report separately.

**Phase 3 — Severity and gating (check 2).** Every finding from Phases 1–2 gets a severity tier per Definitions. Anything at the top tier gets an explicit blocks/logged call, stated and justified — not left implicit.

**Phase 4 — Pre-review interrogatories (check 5).** If the document is headed into a live review, interview, or verification session, draft the hard questions before that session, not during it.

**Phase 5 — Report.** Structured output per "Output format" below.

---

## Tier-split specification (extends the v0.3 resolution)

v0.3 resolved the capacity question in principle — high-judgment work stays with an accountable human, high-volume lower-judgment work is a coded-tooling candidate — and named checks 1 and 5 as likely Tier 1, flagging check 3 as ambiguous, without finishing the split. Fuller proposal below. Still a proposal, not a built system.

**Tier 1 (coded-tooling candidate):**
- Check 1 — mechanically exhaustive: does every section have a flagged/clean status. Enforceable by a program even without judging quality.
- Check 7 — largely a lookup: who selected this source, does an independently-selected second one exist.

**Tier 2 (stays human):**
- Check 2 — a consequence judgment: does this finding actually justify blocking release. A risk call, not a mechanical one.
- Check 3 — judging whether a mundane explanation is plausible needs domain judgment a checklist can't supply.
- Check 4 — reading incentive behind language is interpretive. (v0.6: the worked example below shows this resolving more mechanically than expected once check 1 flags a clause — see Open findings. Placement here isn't settled.)
- Check 6 — the seven sub-questions can be asked mechanically; ruling each one in or out is a judgment call, the same way one physician's yes/no isn't automatic.

**Ambiguous, needs a real test before assigning:**
- Check 5 — drafting plausible hard questions might be templatable (Tier 1) or might need real judgment about what's actually load-bearing in this specific document (Tier 2). v0.3 called this "less obvious" and this pass doesn't resolve it either.

This split hasn't been tested against a real document — same open status as the falsifiability diff test below. Treat it as a starting hypothesis for when the tooling actually gets built, not a settled architecture.

---

## Output format

```
# Advocatus Diaboli Pass — [document name] — [date]

## Sections reviewed (check 1)
[Every section, status: flagged | checked clean]

## Findings
For each:
- Location: [section/clause]
- Check(s) triggered: [1–7]
- Severity: [tier — see Definitions; leave unlabeled rather than
  guess if S1/S2 aren't yet defined for this practice]
- Description: [the actual issue]
- Blocks release: [yes/no] — [justification] (check 2)

## Extraordinary claims (checks 3 / 6)
For each: claim, mundane alternative, ruled out? [y/n/unknown] —
if check 6 applies, the seven sub-answers, any left unknown stated
as unknown, not filled in.

## Expert/benchmark corroboration (check 7)
For each reliance: source, who selected it, independent
counter-opinion exists? [y/n]

## Interrogatories prepared (check 5)
[Five hardest questions if a live review is pending, otherwise
"not applicable this pass"]
```

No certainty score, percentage, or summary tag anywhere in this output, per Bedrock and CRP. Uncertainty stated in the text where it exists, not as a number.

---

## Worked example (illustrative — not the falsifiability test)

A constructed toy example to make the checks concrete, not a real document and not the open falsifiability test (that needs a real document, run twice, diffed — see Open findings). One clause, run through the actual Output format below — v0.5's version of this example didn't follow that template; fixed in v0.6.

**Sample clause:** *"Vendor shall use commercially reasonable efforts to maintain 99.99% uptime. In the event of a dispute regarding uptime calculation, Vendor's monitoring logs shall be the sole and conclusive evidence."*

```
# Advocatus Diaboli Pass — Sample uptime clause — illustrative

## Sections reviewed (check 1)
Uptime/dispute clause — flagged

## Findings
- Location: uptime/dispute clause
  Check(s) triggered: 4, 6, 7
  Severity: top-tier (S3 vs. S4 not called — that judgment belongs to
  whoever runs this for real, not to an illustrative pass)
  Description: the clause names Vendor's own monitoring logs as sole
  and conclusive evidence of Vendor's own uptime performance — the
  measured party also controls the only admissible record.
  Blocks release: yes — the document's own dispute-resolution
  mechanism can't produce a contested outcome as written.

## Extraordinary claims (checks 3/6)
Claim: 99.99% uptime.
Mundane alternative: ordinary industry-standard boilerplate rather
than a genuinely hard-to-hit commitment — depends on who's signing,
not resolved by this pass.
Ruled out? Unknown — not the weak point here.
Seven sub-answers: only sub-question 2 (certainty of measurement) has
an answer from this clause alone — measured solely by Vendor's own
logs, unverified. The other six aren't answerable from this clause in
isolation; stated as unknown, not filled in.

## Expert/benchmark corroboration (check 7)
Reliance: Vendor's monitoring logs, as the sole permitted evidence.
Selected by: Vendor (the same party being measured).
Independent counter-opinion exists? No.

## Interrogatories prepared (check 5)
Not applicable — illustrative pass, no live review scheduled.
```

The same underlying fact — Vendor controls the only admissible record of its own performance — answers checks 4, 6, and 7 at once. That's not three separate discoveries; it's one structural fact the full sweep in check 1 surfaces, which the triggered checks then describe from three angles. Worth naming in the Operating sequence (see Open findings) rather than left implicit here.

---

## Structural risk this framework carries into itself (meta-check)

**Correction, now that the primary text has been read directly:** several secondary sources used in the first draft of this document overstated what happened in 1983. One (a trade-book citation) claimed the office was "eliminated" outright. The primary text doesn't support that. *Divinus Perfectionis Magister*, Section II, article 10, explicitly retains "one Promotor of the Faith or Prelate Theologian" — the office survived, renamed, with its function cut down: presiding over the theologians' meeting (with a vote), writing that meeting's report, and sitting in on the Cardinals'/Bishops' meeting without a vote. What actually ended was the specific adversarial mechanic this framework is built on — the formal written objection (*animadversiones*) against every piece of submitted evidence, answered under a hard gate before the process could continue. That mechanic was replaced by a college of Relators who write the case *for* the cause using critical-historical method, with the renamed office reduced to a presiding and advisory role inside that same process, not arguing against it from outside.

The Pope's own stated reasons for the change, in his own document: recent progress in historical-critical scholarship required better tools than the old process had, and bishops had repeatedly asked for a simpler process without losing rigor. The document does not, in its own words, say the adversarial role had become a bottleneck — that specific framing is a secondary-source gloss (one media piece, not independently corroborated elsewhere), not something the primary text itself claims.

**A real, primary-adjacent bottleneck finding, from a different source:** the 1913 Catholic Encyclopedia's own account of the pre-1983 process (via Wikipedia) names, in its own words, one of the causes of the process's notorious slowness: there was only one Promotor of the Faith and one sub-promotor in the entire Church, handling every objection for every cause worldwide. That's a capacity constraint, not a rigor-vs-speed tradeoff — a single point of failure, not an inherent cost of adversarial review.

**What this means for this framework, corrected:** the risk worth watching isn't "adversarial rigor inevitably becomes a bottleneck" — the primary source doesn't back that broader claim. The narrower, sourced risk is that routing 100% of a critical check through one person (or one role) with no parallel capacity is what creates delay, independent of how rigorous the check itself is. If you scale this framework across your 20+ active red-team documents, that's the concrete failure mode to design against: not "less rigor," but "more than one qualified reviewer capable of running it."

---

## Open findings

**Resolved in v0.3 — "The meta-check's own fix contradicts your stated operating model."** Your answer: "alone" doesn't mean untooled. The important judgment — hard-gate calls (check 2), motive analysis (check 4), extraordinary-claim rulings (check 6) — stays with one accountable party: you now, vetted people you hire later. The volume work — the high-count, lower-judgment passes (check 1's full-dossier objection sweep, check 5's interrogatory drafting) — can be handled by coded tooling, a SaaS or workshop pipeline built for that purpose. That reframes the capacity problem the meta-check found: the fix isn't more human reviewers doing the same undifferentiated job, it's splitting the work by judgment-weight and only keeping a human (or a vetted future one) on the tier where it matters.

**Not yet resolved by that:** this is a stated direction, not a built system — which specific checks land in which tier is a real design decision, not automatic. Check 1 and check 5 look like clean candidates for tooling as written. Check 3 (natural-explanation-first) is less obvious — spotting a plausible mundane counter-explanation is closer to judgment than to a full-coverage sweep. That split is meat, not skeleton — worth deciding when you're actually building the tiers, not guessed at here.

**v0.9 update:** the independent EU AI Act pass (see the new section below) closes none of the five items below. It adds real-world evidence for check 6's distinct value and for the framework's practical transfer from self-application to external application — genuinely new information, but not resolution. Three of the five items now carry a dated v0.9 note; the falsifiability-diff-test entry is untouched by this pass and stands exactly as v0.8 left it.

Remaining findings from the same pass, still open:

- **The falsifiability diff test — complete in v0.8.** Full result: five ADP findings from the v0.7 pass, diffed against a plain "be thorough, verify what's checkable, check incentives, question strong claims" pass on the same document, no ADP vocabulary or structure used. Three replicated under plain instructions (the Gauntlet-independence tension, the Killed List count mismatch, the attestation-penalty asymmetry) — a plain skeptical reader with no historical framing finds these too. One replicated in weaker form (the marketing-incentive question, found generically but without the specific Finding-1-vs-Finding-4 asymmetry evidence ADP's structure surfaced). One did not replicate: Finding 1's certainty-of-measurement gap needed check 6's specific seven-part structure — general skepticism alone didn't land on it even when deliberately sought. The plain pass also found something ADP has no check for at all: this document discloses 4 of 18 total findings by design, and no ADP check is built to question selective disclosure itself, only what's present in what's disclosed. Honest reading: ADP's value isn't uniform across its seven checks. Most of what it catches, careful generic skepticism also catches — the real, non-redundant contribution so far is concentrated in check 6's structured admissibility gate, and the test surfaced a real gap in ADP's own coverage (selective disclosure) that the plain pass caught and ADP didn't.
- **No independent counter-check on this document's own sourcing — deferred, not avoided.** Check 7 asks whether an expert opinion was corroborated by someone the claimant didn't pick. Every source-tier judgment here was made by the same party who compiled the sources — me. Not a research gap closable by searching more; it needs a second reviewer — you, a separate session, or a future hire. **v0.9 note:** the independent EU AI Act pass doesn't close this either. It's a different *document* — the first the framework has been run against that the operator didn't write — but it's not a different *reviewer*: the same party made every source-tier and severity judgment in that pass too. Document-independence and reviewer-independence are separate axes, and only the first one moved.
- **Uneven rigor between the meta-check and checks 3–4 — tested in v0.4.** Searched for independent corroboration on checks 3 (natural-explanation-first) and 4 (motive-adversarial duty). Result: the claim is mirrored word-for-word across three separate hosts (New Advent, Catholic Answers Encyclopedia, Wikisource), which confirms accurate transcription, but all three trace to one original source — Fanning's 1913 Catholic Encyclopedia entry, which itself names two older authorities (Hilling, *Procedure at the Roman Curia*, 1907; Baart, *The Roman Court*, 1895) not reachable through search here. The gap is now precise instead of vague: real independent corroboration means locating Hilling or Baart directly, not more searching in the same direction. Untouched by the v0.9 pass — unrelated subject matter.
- **Check 4's Tier-2 placement, in tension with the worked example — found in v0.6.** The Tier-split specification calls check 4 purely interpretive, requiring a human. The worked example resolves check 4 almost mechanically once check 1 flags a clause: the pattern "same party is both measured and measurer" is a structural signature a program could plausibly flag, even if the final call on whether it's disqualifying stays human. Not resolved here — this needs your judgment, the same way the original Tier-2 placement did in v0.3. Possible middle ground: a program flags the self-dealing pattern (Tier 1), a human confirms it's actually disqualifying in context (Tier 2) — a split within check 4 rather than a single tier for the whole check. Named, not decided. **v0.9 note:** the independent pass's Finding 3 (the Commission's own delegated-act power, flagged then cleared via the Art. 97 counterweight) is a real judgment call a checklist wouldn't have made cleanly — weigh the incentive, find the counterbalancing safeguard, then decide. A mild point in favor of check 4 staying Tier 2. One more data point, not a resolution — the original tension with the worked example stands too.
- **A coverage gap in the seven checks themselves — found by the plain pass in v0.8, not by ADP.** None of the seven checks ask whether a document's selective disclosure of its own findings is itself a problem — all seven operate on what's present in the document, not on what's structurally excluded from it by the document's own design. The v0.8 plain pass caught this on the real document (4 of 18 findings disclosed, 14 withheld by design) where ADP's structure had no slot to raise it. Candidate for an eighth check — not added here — whether "selective disclosure" belongs as a full check, a sub-question under an existing one, or stays out entirely is your call, not a default this pass should make. **v0.9 note:** the independent pass didn't apply this lens either — ADP still has no check for it, and v0.9 didn't invent one on the fly to fill the gap. The EU AI Act does contain disclosure-limiting structure worth flagging for whoever eventually builds an eighth check: Art. 53(1)(a)'s technical documentation goes to the AI Office and national authorities "upon request," not to the public, and Arts. 53(7), 55(3), and 78 layer confidentiality protections over what does get produced. That's a fact about the object under review, surfaced in drafting this update — not a finding the independent pass itself made under check-based scrutiny while it was run. The two shouldn't be conflated, and this note exists specifically so they aren't.

---

## Independent Demonstration — EU AI Act Articles 51–56 (v0.9)

This is the first independent demonstration of ADP against a document the operator did not produce. It supplements — does not replace — the self-test demonstration already logged above (v0.7–v0.8, run against the operator's own *Structural Fracture and Immunization Architecture* report). The self-test is Stage 1 of a two-stage demonstration arc; this is Stage 2.

**Object of review:** the primary legislative text of Regulation (EU) 2024/1689, Chapter V ("General-Purpose AI Models") — Articles 51–56, Annexes XI–XIII, and the cross-referenced Article 3 definitions (63)–(68) and Article 101 (fines) — as amended by Regulation (EU) 2026/1744 (the "Digital Omnibus on AI"), in force since 27 July 2026. Run 31 August 2026.

### Phase 0 — Scope confirmation

Chapter V fits ADP's stated scope cleanly on three of four criteria: it defines obligations (Arts 53–55), it relies on outside benchmarks and expert bodies (the FLOP threshold, Annex XIII, the scientific panel), and it involves parties whose interests diverge (providers vs. the Commission/AI Office, open-source vs. closed providers, signatories vs. non-signatories of Art. 56 codes). Checks 1, 2, 4, 6, and 7 all have real purchase.

One scope mismatch is worth naming rather than papering over, per Purpose & Scope above: this is already-enacted, already-amended primary legislation, not a pre-signing contract or draft policy. Check 2's "blocks release" framing doesn't map cleanly onto a statute that is already law. Below, "Blocks release" is reframed per finding as *"blocks reliance without a compliance caveat"* or *"warrants interpretive/monitoring attention"* — the closest functional analogue for an audience using this Chapter to build compliance programs, rather than forcing the original binary onto an object it wasn't built for.

Check 5 (interrogatory pre-design) has nothing to grip this pass — no live review, audit call, or stakeholder interview is scheduled — so it is marked not applicable below, per the Output format's own instruction rather than filled in artificially.

### Sections reviewed (check 1)

| Section | Status |
|---|---|
| Art. 51 (1)–(3) — classification, systemic-risk conditions, FLOP threshold, delegated-act power | Flagged |
| Art. 52 (1)–(6) — notification, rebuttal, Commission designation, reassessment, published list | Flagged |
| Art. 53 (1)–(7) — provider obligations, open-source carve-out, codes-of-practice reliance | Flagged |
| Art. 54 (1)–(6) — authorised representatives | Checked clean |
| Art. 55 (1)–(3) — systemic-risk provider obligations | Flagged |
| Art. 56 (1)–(9) — codes of practice | Flagged (amended — see Finding 4) |
| Annex XI (§1–2) — technical documentation | Flagged |
| Annex XII — downstream transparency documentation | Flagged |
| Annex XIII — systemic-risk designation criteria | Checked clean |
| Art. 3(63)–(68) — cross-referenced definitions | Checked clean |
| Art. 101 — GPAI fines | Checked clean |

Article 54 is marked checked-clean deliberately: a conventional agency/representation provision, no unusual structural features, no amendment under the Omnibus — a full read found nothing to flag, which is a valid check-1 outcome, not a skipped review.

### Findings

**1. Location:** Art. 52(2)–(3); cross-references Art. 68, 90, 94, 101(2), (5)
**Check(s) triggered:** 4, 7
**Severity:** S3 (Structural)
**Description:** A provider seeking to rebut the systemic-risk presumption submits its case to the same body — the Commission — that both set the threshold triggering the presumption (via its own Art. 51(3) delegated-act power) and rules on whether the rebuttal is "sufficiently substantiated." Chapter V itself establishes no reciprocal, provider-selected counter-expert step for this specific dispute, unlike the scientific panel (Art. 68), which is Commission-selected end to end and formally structured only to alert the Commission *toward* a systemic-risk finding (Art. 90), not to hear a provider's case against one. This is not a due-process gap in the strict sense — Art. 94 procedural rights, the Art. 101(2) hearing requirement (for fines, not classification itself), and ultimate CJEU review under Art. 101(5) all sit around it — but the classification decision proper has no built-in adversarial counterweight comparable to Lambertini's two-physician rule.
**Blocks reliance without a compliance caveat:** No — the surrounding procedural rights are real. Flagged as a monitoring priority: a provider planning to contest classification should not assume an internal adversarial review exists inside Art. 52 itself; check 4's "who benefits" question resolves toward the Commission's institutional interest in a broad reading of its own jurisdiction, but the Art. 97 delegated-act safeguards meaningfully counterbalance the *threshold-setting* half of this, even though they don't reach the *individual-classification-dispute* half.

**2. Location:** Art. 51(1)–(2), 51(3); Recitals 110–111
**Check(s) triggered:** 3, 6
**Severity:** S3 (Structural)
**Description:** Run through Lambertini's seven-part admissibility gate, the claim "≥10²⁵ FLOPs of training compute signals systemic risk": (1) baseline severity — met, systemic risk is severe by definition; (2) certainty of measurement — the *proxy* (FLOPs) is precisely measurable, but Recital 111 itself concedes it is only "one of the relevant approximations for model capabilities," so certainty attaches to the measurement, not to the underlying construct it stands in for; (3) freedom from confounders — explicitly *not* met and explicitly acknowledged: Recital 111 names algorithmic improvement and hardware efficiency as confounders serious enough to justify a standing delegated-act adjustment power (Art. 51(3)); (4) suddenness/completeness — a category mismatch: the threshold is a legislative bright line by design, not an empirical before/after event, so this sub-question doesn't transfer cleanly from the medical original; (5) durability — untested by time as of this pass; (6) genuine fix vs. patch — the very existence of Art. 51(3)'s adjustment mechanism is itself an admission the number is provisional, not settled; (7) remaining mundane explanation — Recital 111 states the figure reflects "the state of the art at the time of entry into force," i.e., calibration to contemporaneous frontier-model compute budgets and parallel international benchmarks, rather than a validated causal mapping from FLOPs to downstream harm that the Regulation claims for itself.
**Blocks reliance without a compliance caveat:** No. The Regulation does not overclaim precision it doesn't have — Recital 111 is unusually candid about the threshold's provisional nature. Worth naming for anyone citing the 10²⁵ figure as a validated risk measure rather than a calibrated legislative proxy.

**3. Location:** Art. 51(3), 52(4); Recital 111; Art. 97
**Check(s) triggered:** 4
**Severity:** Cleared — logged, not blocking
**Description:** The Commission holds delegated-act power to redefine the very thresholds that trigger its own supervisory and fining jurisdiction (Art. 101) over specific providers — structurally, a regulator setting the criteria for its own enforcement remit. Run honestly rather than reflexively, this check does not surface a self-interested motive dressed as principle: the stated rationale (thresholds must track "algorithmic improvements or increased hardware efficiency... to reflect the state of the art," Recital 111) plausibly matches a real technical necessity, and it sits inside the Art. 97 ordinary safeguards — Parliament or Council may revoke the delegation or object to any individual delegated act. This is the pattern the worked example above warns against over-crediting reflexively: convergence of "the body could benefit" and "the body has unchecked power" would be the finding; here the second half doesn't hold.
**Blocks reliance without a compliance caveat:** No. Logged as cleared, not as absent-of-tension — the tension is real but the counterweight is also real and named.

**4. Location:** Art. 56(6), as amended by Reg. (EU) 2026/1744 Art. 1(21); cf. the EU's own AI Act Service Desk, Article 56 page
**Check(s) triggered:** 1
**Severity:** S3 (Structural) — evidence-integrity finding, not a legal defect
**Description:** As of this pass, the European Commission's own official implementation-guidance tool (`ai-act-service-desk.ec.europa.eu`) displays Article 56 in its original, pre-amendment form, with a banner acknowledging: *"This provision has been amended by the Digital Omnibus on AI. The text displayed on this page has not yet been updated to reflect those amendments."* The actual amendment (confirmed against the Official Journal text) replaces "The AI Office and the Board" with "The Commission... taking utmost account of the opinion of the Board" as the party that monitors codes' achievement of objectives and assesses their adequacy, and — more materially — **deletes** the sentence empowering the Commission to *"by way of an implementing act, approve a code of practice and give it a general validity within the Union."* No such formal, EU-wide-binding approval mechanism for codes of practice exists in Art. 56 as it now stands. This is a structural parallel to this framework's own meta-check finding about secondary sources lagging or misdescribing a primary text: the single most authoritative non-legislative account of Article 56 available to the public was, for at least the first month after the amendment's entry into force, describing a version of the law that was no longer in effect.
**Blocks reliance without a compliance caveat:** Yes, in a narrow sense — anyone relying on the Service Desk's Article 56 page alone as of this pass's date would be relying on superseded text for a materially changed paragraph. Flagged as a live, time-bound gap rather than a permanent one; it will close whenever the Commission updates the page, and this pass cannot verify when that will happen.

**5. Location:** Art. 56(6), as amended; Reg. (EU) 2026/1744 Recital 41
**Check(s) triggered:** 3, 4
**Severity:** S3 (Structural)
**Description:** The Omnibus's stated rationale for deleting the implementing-act mechanism is that codes of practice under Art. 56 "have limited legal effect, and in particular do not grant a presumption of conformity," making formal approval "not strictly necessary." That rationale is textually defensible — Art. 53(4) and Art. 55(2) already let providers "rely on" codes without needing a separate implementing act to do so. The competing, unstated explanation check 3 asks for: removing the one mechanism that *could* have given a code EU-wide, formally uniform legal status arrives in the same instrument, at the same moment, as the activation of Commission fining power (2 August 2026) — a timing that a skeptical reader could read as softening the codes' authority just as enforcement teeth engage, which would matter differentially to non-signatories versus signatories (see Finding 7 below). Ruled out? Not conclusively either way on the evidence reviewed here — the stated rationale holds up on its own terms, and nothing in the recital or the surrounding Omnibus provisions contradicts it, but nothing independently confirms the timing is coincidental either.
**Blocks reliance without a compliance caveat:** No. Logged as an open interpretive question, not a finding of pretextual reasoning.

**6. Location:** Reg. (EU) 2026/1744, Recital 41, cross-reference to "Article 53(4) and Article 54(2)"
**Check(s) triggered:** 1
**Severity:** Unlabeled — flagged for independent verification, not asserted as error
**Description:** Recital 41 states that providers "should be able to rely, pursuant to Article 53(4) and Article 54(2)… on codes of practice assessed as adequate pursuant to Article 56(6)." In the text of the Act as reviewed for this pass, the codes-of-practice-reliance clause for *systemic-risk* providers sits at **Article 55(2)**, not Article 54(2) — Article 54 governs authorised representatives and contains no codes-of-practice language. This may be a genuine drafting slip in the recital, a numbering artifact from an earlier negotiating draft that survived into the final text, or an artifact of how this pass's source excerpt was assembled from a partial reading of a 41-page instrument. Per this framework's own discipline of naming a gap rather than filling it: this was not independently cross-checked against the full, final, consolidated Official Journal text, and should be verified there before being relied on as a confirmed drafting error.
**Blocks reliance without a compliance caveat:** N/A — verification item, not a standalone finding.

**7. Location:** Art. 53(1)(a)–(d), 53(2), 54(6); Annex XI §1–2; Recitals 102–104
**Check(s) triggered:** 4, 7
**Severity:** S3 (Structural)
**Description:** Free/open-source GPAI providers are exempt from the Art. 53(1)(a)–(b) technical-documentation and downstream-transparency duties (and from Art. 54's authorised-representative duty) but explicitly *not* from the Art. 53(1)(c) copyright-policy duty or the Art. 53(1)(d) training-data-summary duty, and not at all once a model is systemic-risk. Recital 104 shows the drafters saw and partly closed this gap: open weights don't by themselves "reveal substantial information on the data set used for training… and on how compliance with copyright law was thereby ensured," so the copyright and training-summary duties were deliberately carved back in. What Recital 104 doesn't address: Annex XI §2(c)'s systemic-risk-tier documentation (training-data provenance and curation methodology, in the detail specified) is likewise not reliably inferable from published weights and architecture alone, and open-weight providers below the systemic-risk line are exempt from producing it under Art. 53(1)(a) precisely because the underlying components are "publicly available" — even though public weights and a documented data-curation methodology are not the same disclosure. The design is principled, not arbitrary (Recitals 102–103 state the innovation-policy rationale plainly), but the specific asymmetry in Annex XI §2(c) coverage between closed non-systemic and open non-systemic providers was not directly addressed by the recital that otherwise anticipates this category of concern.
**Blocks reliance without a compliance caveat:** No. Logged as a documentation-completeness gap for downstream integrators relying on open-weight models, not a defect in the exemption's policy logic.

### Extraordinary claims (checks 3 / 6)

**Claim:** ≥10²⁵ FLOPs of cumulative training compute is a valid presumptive indicator of "systemic risk" as defined in Art. 3(65).
**Mundane alternative:** the figure is a calibrated legislative proxy, set to match contemporaneous frontier-model compute budgets and comparable international thresholds circulating in AI-safety policy discourse at drafting time, rather than a measured or validated causal link between compute and the specific harms Recital 110 enumerates.
**Ruled out?** No — and the Regulation does not claim otherwise. See Finding 2 for the full seven-part run.
**Seven sub-answers:** see Finding 2 above; sub-questions 3, 6, and 7 are answerable and unfavorable-to-precision from the primary text itself; sub-questions 1 and 2 are answerable and favorable; sub-question 4 is a category mismatch; sub-question 5 is genuinely unknown as of this pass.

### Expert/benchmark corroboration (check 7)

**Reliance:** the scientific panel of independent experts (Art. 68, 90) as the qualified-alert mechanism feeding systemic-risk designations (Art. 51(1)(b), 52(4)).
**Selected by:** the Commission, in full — Art. 68(2) has the Commission selecting panel experts on the basis of up-to-date expertise; no provider-side or industry-side selection role exists in the panel's composition.
**Independent counter-opinion exists?** Not as a formal, Chapter-V-specified mechanism. A provider can and presumably does submit its own expert material as part of an Art. 52(2) rebuttal, but Chapter V does not establish a reciprocal, provider-selected counter-expert body analogous to the historical two-physician structure this framework is built on (see Finding 1). This is a normal feature of technical regulatory bodies generally, not a defect unique to this Regulation — named per check 7's discipline, not flagged as anomalous.

### Interrogatories prepared (check 5)

Not applicable this pass — no live review, hearing, or stakeholder session is scheduled against this object.

### Part II — Regulatory update research: developments affecting Articles 51–56, August 2024 – August 2026

This section answers a research question run alongside the pass proper: what has changed, procedurally and legally, around Chapter V since the Act's 2024 text. It folds in the one confirmed textual amendment to Articles 51–56 itself (Findings 4–6 above) and lays out the fuller sequence, including governance changes adjacent to Chapter V that affect how it's enforced even where its own numbered text is untouched.

**Timeline:**
- 1 Aug 2024 — Regulation (EU) 2024/1689 enters into force.
- 2 Feb 2025 — Chapter I (definitions), Chapter II (Art. 5 prohibitions) become applicable.
- 2 May 2025 — statutory deadline under Art. 56(9) for the GPAI Code of Practice to be "ready." Missed.
- 10 Jul 2025 — AI Office publishes the final GPAI Code of Practice: three chapters (Transparency, Copyright, Safety & Security), drawn from a ~1,000-participant multistakeholder process; ten Safety & Security measures apply only above the Art. 51(2) systemic-risk threshold.
- ~18 Jul 2025 — Commission publishes companion Guidelines on the scope of GPAI obligations.
- 18 Jul 2025 — Meta publicly declines to sign the GPAI Code of Practice, citing "legal uncertainties" and provisions it considers to extend beyond the Act's scope. OpenAI, Anthropic, and Mistral signal intent to sign.
- 2 Aug 2025 — Articles 53 and 55 (Chapter V, Sections 2–3) become applicable; ~26 signatories announced (Amazon, Anthropic, Google, IBM, Microsoft, OpenAI, Mistral, Cohere, Aleph Alpha among them; xAI signed the Safety & Security chapter only). Major Chinese labs (Alibaba, Baidu, DeepSeek) did not sign.
- 26 Sep 2025 — Commission opens public consultation on guidance and a reporting template for serious incidents involving systemic-risk GPAI models (Art. 55(1)(c)).
- 4 Nov 2025 — Commission publishes the serious-incident reporting template.
- 19 Nov 2025 — Commission publishes the "Digital Omnibus" package: a Digital Omnibus on AI (targeted Act amendments) alongside a broader package touching GDPR, ePrivacy, NIS2, and the Data Act.
- 5 Feb – 18 Mar 2026 — Parliament rapporteurs draft report; IMCO/LIBE joint committee report adopted, calling for fixed deferred deadlines for high-risk obligations plus new prohibited-practice language.
- 26 Mar 2026 — Parliament plenary adopts amendments (569–45–23); file returned to committee for trilogue.
- 28 Apr 2026 — First trilogue fails.
- 7 May 2026 — Provisional political agreement reached; confirmed by Member States 13 May 2026.
- 16 Jun 2026 — Parliament formally adopts the agreed text; 29 Jun 2026 — Council gives final approval.
- 8 Jul 2026 — Regulation signed. 24 Jul 2026 — published in the Official Journal as Regulation (EU) 2026/1744.
- 27 Jul 2026 — enters into force (three days after publication, invoking urgency given the imminent 2 August general-application date).
- 2 Aug 2026 — Article 50 transparency duties take effect on schedule; GPAI enforcement powers (Arts 88–94, 101 fines) and the AI Office's expanded Article 75/75a supervisory competence take effect on schedule; the originally-scheduled Annex III high-risk deadline is superseded by the Omnibus's deferral to 2 Dec 2027 (Annex I: 2 Aug 2028) — this deferral does not touch Chapter V, whose Section 2–3 obligations have applied since 2 Aug 2025 regardless.

**What changed in Articles 51–56 themselves:** confirmed by direct comparison of the Official Journal text of Regulation (EU) 2026/1744 against the original — only Article 56(6) is amended (Findings 4–6). Articles 51, 52, 53, 54, and 55 are textually unchanged, independently corroborated across the amending Regulation's own numbered list of changes and multiple secondary trackers. The systemic-risk FLOP threshold (10²⁵, Art. 51(2)) has not been adjusted by delegated act as of this pass; no Commission-published list of individually designated systemic-risk models (the Art. 52(6) list) was located in this research pass — flagged as an open item, not filled in with an assumption.

**What changed around Articles 51–56, without amending them:** the Digital Omnibus substantially rewrites Article 75 (retitled "Market surveillance and control of AI systems and mutual assistance") and inserts a new Article 75a, expanding the AI Office's *exclusive* supervisory and enforcement competence over AI systems built on a general-purpose AI model where the model and the system are developed by the same provider *or by providers forming part of the same undertaking* (materially broader than the original "same provider" test), plus AI systems that constitute or are embedded in very large online platforms or search engines under the Digital Services Act — with carve-outs for products under sectoral harmonisation law and certain biometric, law-enforcement/border/financial-institution, and justice-administration systems, which stay with national authorities. New Article 75a gives the AI Office the full market-surveillance-authority toolkit, a formal national-authority referral channel with a four-month response commitment, cost-recovery power, and on-site inspection authority. None of this edits Chapter V's numbered obligations, but it changes *who* a GPAI-based downstream system provider answers to, and narrows how many cases split between the AI Office and national market-surveillance authorities — directly relevant to how Articles 53–56 compliance gets supervised in practice, even though the obligations' text is untouched.

**Boundary of what this research pass directly verified:** grounded in a direct fetch of the amending Regulation's recitals and Article 1, points 1 through 32 (through the insertion of Article 75a), plus the Digital Omnibus FAQ and Article 56 page on the Commission's own AI Act Service Desk. It does not extend to a direct fetch of the remainder of the 41-page instrument (points beyond 32, covering — per secondary sources — Annex XIV conformity-assessment codes, further technical corrections, and Article 113 application-date mechanics). The claim that Articles 51–55 are otherwise unamended rests on that partial direct read plus convergent secondary-source confirmation, not a page-by-page verification of the full instrument — named as a boundary, per the same discipline Finding 6 applies to itself.

### Grounded references (independent demonstration — EU AI Act pass)

These are separate from, and additional to, this framework's own Grounded references section above, which covers ADP's historical sourcing. The following support the independent demonstration only.

**Primary:**
- Regulation (EU) 2024/1689 of 13 June 2024, Articles 51–56, Annexes XI–XIII, Article 3(63)–(68), Article 101 (OJ L, 12.7.2024).
- Regulation (EU) 2026/1744 of 8 July 2026 (Digital Omnibus on AI), recitals and Article 1 points 1–32 — fetched directly from EUR-Lex, OJ L, 24.7.2026.

**Primary-adjacent (official EU implementation tooling):**
- European Commission, AI Act Service Desk, Article 56 page, including its live "Digital Omnibus Disclaimer" banner.
- European Commission, AI Act Service Desk, Digital Omnibus FAQ.
- European Commission, "The General-Purpose AI Code of Practice" (digital-strategy.ec.europa.eu).

**Secondary, professional/legal trackers (mutually corroborating on dates and substance):** White & Case; Freshfields; Gibson Dunn; HAQQ; Spicy Advisory; NicFab Blog; Future of Privacy Forum; DLA Piper GENIE; Jones Day; Goodwin; artificialintelligenceact.eu; Wikipedia ("General-Purpose AI Code of Practice," signatory status as of January 2026); Euronews (18 July 2025, Meta's refusal); ppc.land; RAIL Score Knowledge Hub; European Parliament Legislative Train Schedule / OEIL procedure file 2025/0359(COD).

**Named correction against a plausible conflation:** early coverage of "Meta signs EU AI code" in mid-2026 refers to the *separate Article 50* transparency/content-labelling code of practice, not the Article 56 GPAI Code of Practice this pass concerns. As of the most recent dated source located (Wikipedia, January 2026), Meta's non-signature of the Article 56 code stood unchanged; no source confirming or denying a later reversal specific to that code was located, and none is assumed.

### Closing note

This independent pass, combined with the self-test in v0.8, forms a two-stage demonstration arc. Neither stage alone establishes generality; both together show the method transfers from self-application to external application.

---

## Self-Test Demonstration (Stage 1)

Summarized here in one place rather than left for a reader to reconstruct from the changelog above. This was a self-test — the operator running ADP against the operator's own document — not independent validation; see the "no independent counter-check on this document's own sourcing" open finding, which applies to this pass as much as to the framework itself.

**What was tested (v0.7):** ADP run against the operator's own published, DOI'd EU AI Act structural-analysis report — 28 pages, already having survived three internal adversarial passes plus two rounds of internal Gauntlet verification before this pass touched it.

**What it found:** genuine, previously-uncaught issues. The most consequential: a direct tension between the report's own Method section and its "independent verification" cover-page claim — the same structural question (who counts as independent) this framework's own Open findings still can't answer about itself.

**The falsifiability diff test (v0.8):** the five v0.7 findings, diffed against a plain "be thorough, verify what's checkable, check incentives, question strong claims" pass on the same document, no ADP vocabulary or structure used. Three findings replicated under plain instructions. One replicated in weaker form. One did not replicate at all: the certainty-of-measurement gap (an untested, three-week-old prediction being treated as an observed failure) needed check 6's specific seven-part structure — general skepticism alone didn't land on it even when deliberately sought.

**The selective disclosure gap:** the plain pass caught something none of ADP's seven checks have a slot for — the report discloses 4 of 18 total findings by design, and no check questions selective disclosure itself, only what's present in what's disclosed. This became the open item, above, for a possible eighth check.

**Honest conclusion:** most of what ADP catches, careful generic skepticism also catches. The framework's non-redundant contribution, on this one test, is concentrated in check 6's structured admissibility gate — and the same test found a real gap in ADP's own coverage that ADP itself didn't catch.

---

## Grounded references (source tier noted per Bedrock check 5)

**Primary:**
- Fanning, W., "Promotor Fidei," 1913 Catholic Encyclopedia — source for checks 3 and 4 (natural-explanation-first, motive-adversarial duty). Mirrored identically across three independent hosts (New Advent, Catholic Answers Encyclopedia, Wikisource), confirming accurate transcription. Not independently corroborated by a second author — see "Uneven rigor" under Open findings. https://www.newadvent.org/cathen/12454a.htm
- Wikipedia, "Canonization" (a separate article from the one above) — independently confirms the office was not eliminated in 1983 and names a concrete post-reform example: Benedict XVI appointed Msgr. Carmello Pellegrino as Promoter of the Faith in November 2012. Added in v0.4 as a second, independent corroboration of the meta-check's correction. https://en.wikipedia.org/wiki/Canonization

**Peer-reviewed / academic:**
- Laverda, Alessandro, "Revising the Supernatural: Prospero Lambertini's Reconsideration of the Concept of Miracle," Cambridge Core — confirms Lambertini's role as Promotor Fidei and the structure of his treatise.

**Tertiary reference:**
- Britannica, "beatification" — corroborates that the promoter of the faith's role was "significantly reduced" (not eliminated) in 1983, consistent with the primary text.

**Secondary, mutually corroborating on one specific claim:**
- Five independent sources on the "Lambertini Criteria" (Holyart, Hozana, FIAMC, National Catholic Register, The Record) — none peer-reviewed, but mutually corroborating on the same seven-item list and its continued clinical use at Lourdes.

**Secondary, contradicted by the primary text — kept here as a named correction, not deleted:**
- A trade-book citation (Heath & Heath, *Decisive*) claimed the office was "eliminated" in 1983 and cited a ~20x increase in canonization rate afterward. The elimination claim is contradicted by *Divinus Perfectionis Magister* §10 itself. The 20x rate-increase figure has not been independently verified here — flagged, not used.

**Still not pulled:** the exact canon number(s) in the 1917 *Codex Iuris Canonici* covering the Promotor Fidei. The Code's full English translation exists (Peters, *The 1917 or Pio-Benedictine Code of Canon Law*) but wasn't searchable in snippet form for the specific canon. If citation-grade precision on the 1917 Code specifically matters for what you're publishing, that means locating a copy of the Peters translation directly rather than further web search.

---

## Directive block (paste-ready)

A worked example of this framework applied end-to-end now exists under "Independent Demonstration — EU AI Act Articles 51–56 (v0.9)" above, for anyone who wants to see the Output format populated against a real, external document rather than the illustrative clause below.

```
Red-team this document using the Advocatus Diaboli Protocol.

Phase 0 — first confirm the document fits scope: defined obligations
or rights, claims of results or protection, reliance on expert
opinion or outside benchmarks, at least one party whose interests
could diverge. Where it doesn't fit cleanly, name which checks below
don't apply and why, rather than forcing an answer.

Then:
1. Object to every section, not a sample. State which sections you
   checked and found clean.
2. For any finding at your highest severity tier, state explicitly
   whether it blocks release or is logged-and-proceed, and why.
3. For each claim presented as novel or extraordinary, state the
   mundane alternative explanation and whether it's ruled out.
4. For each clause or obligation, name who benefits most from the
   current wording and whether that matches its stated rationale.
5. Before any live review of this document, draft the five hardest
   questions in advance.
6. For the single most extraordinary claim in the document, run it
   through all seven admissibility questions (baseline severity,
   certainty of measurement, absence of confounders, suddenness/
   completeness, durability, genuineness of fix, remaining mundane
   explanation). Flag any you can't answer.
7. For any expert opinion, benchmark, or audit the document leans
   on, name who selected that expert and whether an independently-
   selected counter-opinion exists.

Report using the Output format section of this document — sections
reviewed, findings with location/check/severity/blocks-release,
extraordinary claims, expert corroboration, interrogatories. Don't
freelance a different structure.

No certainty score, percentage, or summary tag on this pass. State
uncertainty in the text where it exists, not as a number.
```

---

*End of Advocatus Diaboli Protocol v0.9 — full framework, self-tested, and now run twice against real documents: once reflexively (the operator's own EU AI Act report, v0.7–v0.8) and once independently (the EU AI Act's own Articles 51–56, v0.9). The falsifiability diff test remains complete as of v0.8; this pass didn't repeat it, and one document-independent run is not a second falsifiability test. Ground truth pending: exact 1917 CIC canon number; Hilling (1907) or Baart (1895) for independent corroboration of checks 3–4; S1/S2 severity definitions and confirmation S4 is actually the ceiling; an independent *reviewer* (not just an independent document) for either pass's own sourcing; whether check 4 belongs fully in Tier 2 or splits between tiers; whether selective disclosure becomes an eighth check; and, newly, direct verification of Regulation (EU) 2026/1744's Article 1 points 33 onward and of Finding 6's recital cross-reference against the full consolidated Official Journal text.*
