The Evidential Framework — v0.3
A source-tagging method for document review, grounded in cross-tradition evidential systems

Author: Sheldon K. Salmon
Built with: Claude
Status: DRAFT — v0.3 standalone build, single-lineage production, UNAUDITED
Supersedes: v0.2 — retired in full. Every v0.2 section is carried forward, amended, or dispositioned in §17 (Migration Table). Nothing silently dropped.
Grounding document: TEF Research Ledger (CES-01 through CES-21, 2026-09-18)

Prologue — What Changed in v0.3
v0.2 borrowed its structure from Quechua evidential grammar. That borrowing was correct in shape and wrong in specifics. A research ledger was run against the framework's own Quechua grounding, and it surfaced one defect that changes the framework's self-description, several refinements that strengthen the tag set, and a set of expansion candidates from traditions the framework had not yet consulted.

The defect. v0.2 claimed that Quechua makes source-marking mandatory — "every sentence must carry the source of the claim." The research ledger establishes the opposite: use of evidentials in Cuzco Quechua is not obligatory, and their absence implicates that the speaker has direct information (CES-01, Faller 2002). Directness is the default. The marked suffixes signal deviation from default.

This is not a small correction. It changes the framework's self-description. The Quechua model is not "every claim must be sourced." It is "claims default to direct, and any deviation from direct must be marked." That is a more useful model for document review, because documents behave the same way: they default to presenting claims as direct observations, and the fractures are where they should have marked a deviation but didn't.

The refinements. The research ledger surfaced three additional corrections to the Quechua mapping. -mi is glossed "best possible grounds" in current Cuzco work, not "direct observation" — the Quechua suffix is about the quality of grounding, not the type of access (CES-02, CES-03). The suffix -cha is not a separate dubitative; it is documented as an allomorph of the conjectural -chá (CES-02) and separately as a diminutive suffix (CES-20). The suffix -ma is documented among the emphatics alongside -ya and -ča, not as a marker of surprise or dismay (CES-19). Three of the four secondary-marker entries in v0.2's mapping table were misglossed.

The expansions. The ledger also identified six other traditions that have solved the same problem the framework solves — the problem of classifying how a claim is known. The hadith tradition has an entire science of chain classification and content criticism (CES-11, CES-12, CES-13). Herodotus used three distinct source classes — akoē (hearing), opsis (seeing), gnōmē (judgment) — as his normal inquiry method (CES-08, CES-09, CES-10). Vincent of Lérins proposed a three-axis test (universality, antiquity, consent) with an explicit caveat that it is relative and disjunctive, not absolute (CES-14, CES-15). Advaita Vedānta recognizes six distinct pramāṇas, including two — arthāpatti (postulation) and anupalabdhi (noncognition) — that the framework does not currently carry (CES-16, CES-17). Tibetic languages have a category called egophoricity that signals personal or privileged involvement, distinct from source access (CES-18). Willett's typology (CES-05) and Lazard's work on folklore evidentiality (CES-07) provide the cross-linguistic framework.

The framework survives all of this. But it is no longer a Quechua-derived framework. It is a cross-tradition framework that drew its initial shape from Quechua and has now been grounded in six additional traditions that solved the same problem independently.

What this means for the framework's claim. v0.2 claimed the Quechua mnemonic was the framework's most transferable feature. v0.3 revises this: the mnemonic is transferable, but the Quechua grounding is one precedent among many. The framework's strength is that the same structural question has been asked and answered in at least seven independent traditions. That convergence is the actual grounding. Not the specific suffixes.

A note on the ledger itself. The TEF Research Ledger is itself TEF-grade work. It tags each source with its tag, records its provenance tier, distinguishes primary from secondary from tertiary, declares retrieval gaps, and reads the framework's own grounding against those sources. The ledger applied the framework to the framework. That recursion is the correct method — same shape as the Reduction Loop running on itself and the LUDIC pass running on itself. v0.3 is the result of that recursion.

Purpose & Claims
What it is: an eight-tag source-classification framework for document review that identifies the evidential source structure of every claim and detects fractures where a document presents one source type as if it were another. Grounded in seven independent traditions that have solved the same structural problem.

What it's for: adversarial document review, red-team analysis, structural audit of governance specifications, regulatory filings, technical standards, contracts, policy papers, and any document where claims are load-bearing and their sources matter.

What it does not claim:

It does not verify claims against external reality.

It does not determine whether a document is correct, useful, or harmful.

It does not recommend edits or improvements.

It does not replace expert domain review.

It does not produce a verdict.

It does not require the document to be defective.

It does not handle multiple documents in one run.

It does not rank tags by strength. Per CES-04 and CES-15, no universal hierarchy of evidential strength holds.

It does not determine truth. It determines source structure.

What it is grounded in: seven independent traditions — Cuzco Quechua evidentials, hadith science of transmission, Herodotean source classes, Vincent of Lérins' canon, Advaita Vedānta pramāṇas, Tibetic egophoricity, and the cross-linguistic typology of Willett and Lazard. Each tradition independently solved the problem of classifying how a claim is known. The framework synthesizes their common structure and their distinct contributions.

What it replaces: the flat [D]/[R]/[S]/[?]/[M] tag system used in prior documents. That system conflated "how confident is the analyst?" with "where did the claim come from?" and ranked them by implicit strength. The Evidential Framework separates the two questions and abandons the strength ranking.

Section 1 — The Components
Five components. Each defined once and referenced by name in every section below.

Component	What it is	What it is not
The Tag Set	Eight source-type tags applied to every claim in the document	Not a confidence score. Not a truth value. Not a strength ranking. A source classification.
The Provenance Requirement	Structural requirements each tag must satisfy	Not optional. A condition of the tag being valid.
The Fracture Detector	The mechanism that identifies where a document's apparent tag differs from its actual tag	Not a search for errors. A search for category mismatches.
The [K] Sub-Taxonomy	Six distinct sub-types of common-knowledge claims, with detection heuristics drawn from Vincent of Lérins' three-axis test	Not a single category. The most common hidden fracture type.
Cross-Tradition Precedent	Seven independent evidential traditions that solved the same structural problem	Not a comparative exercise. The framework's grounding.
Section 2 — The Tag Set
Eight tags. Four carried from prior systems. One split into three subtypes in v0.3. Two added in prior versions. One added in v0.3.

Tag	Meaning	Tradition Analog	Source Type
[D]	Direct — best possible grounding available to the analyst or the document for this claim	Quechua -mi (best possible grounds); Herodotean opsis	First-hand grounding
[R-doc]	Inference from document evidence — reasoned from other claims in the same document	Quechua -chá (conjectural); Herodotean gnōmē	Internal inference
[R-ext]	Inference from external knowledge — reasoned using material outside the document	Quechua -chá (conjectural); Herodotean gnōmē	External inference
[Q-2nd]	Second-hand — the document attributes the claim to a known source	Quechua -si (reportative); hadith samiʿtu	Reportative, provider known
[Q-3rd]	Third-hand — the document attributes the claim to an unspecified source	Quechua -si (reportative); hadith ʿan	Reportative, provider unknown
[Q-folk]	Folklore / tradition — the document attributes the claim to tradition, common knowledge, or "what is generally understood"	Lazard's tradition-derived evidentiality	Reportative, no provider
[S]	Strategic assertion — the author's own directional judgment, not a description	No direct analog	Author's position
[K]	Common knowledge — widely held, presented as beyond question	Vincent's consent axis	Inherited assumption
[?]	Unknown / unverified — no source established	Quechua (no suffix — TEF-internal category)	None established
[M]	Meta — about the analysis itself	No analog	Recursive
What changed from v0.2:

[Q] split into [Q-2nd], [Q-3rd], [Q-folk]. Per CES-06 and CES-07, the indirect evidential category subdivides into second-hand (provider known), third-hand (provider unspecified), and folklore/tradition (no provider at all). These are structurally different. [Q-2nd] claims can be verified against a named source. [Q-3rd] claims require finding the source. [Q-folk] claims cannot be verified against a source because there is no source — the claim derives from tradition itself.

[?] is a TEF-internal tag, not a Quechua-derived one. v0.2 mapped [?] to a dubitative -cha suffix. Per the research ledger, no separate dubitative suffix exists in Cuzco Quechua (CES-02). The [?] category remains valid — it names the state of "no source established" — but it is TEF's own category, not a borrowing.

[D] refined. v0.2 defined [D] as "direct — observed in the document text, quoted verbatim, or independently verified." Per CES-02 and CES-03, the Quechua -mi is about best possible grounds — the quality of the analyst's or document's access — not the type of access. [D] in v0.3 is "best possible grounding available to the analyst or the document for this claim." This is a subtle shift. A [D] claim is not necessarily a claim the analyst saw happen; it is a claim the analyst has the strongest available grounding for.

2.1 What each tag means in practice
[D] — Direct. A claim is [D] when the analyst has the best available grounding. Direct quotes from a named source, verbatim text, and statements of the document's own content with locators qualify. The claim the analyst can point to and say "here is the best grounding I have for this" is [D].

[R-doc] — Inference from document evidence. A claim is [R-doc] when it is not stated explicitly but follows from evidence the document itself contains. The reasoning chain stays inside the document.

[R-ext] — Inference from external knowledge. A claim is [R-ext] when it requires material outside the document to justify. The reasoning chain crosses the document boundary.

[Q-2nd] — Second-hand, provider known. A claim is [Q-2nd] when the document attributes it to a named source. "According to X," "X argues," "X's study shows." The source is checkable.

[Q-3rd] — Third-hand, provider unspecified. A claim is [Q-3rd] when the document attributes it to a source that is not named. "Studies show," "Experts agree," "It has been reported." The source exists but is not identified in the document.

[Q-folk] — Folklore / tradition. A claim is [Q-folk] when the document attributes it to tradition, common understanding, or "what is generally accepted" — with no identifiable source at all. The claim derives from inheritance, not transmission.

[S] — Strategic assertion. A claim is [S] when it is the author's own directional judgment, not a description. Normative language ("should," "must," "correct") often signals [S], but not always. The distinguishing feature is that [S] claims are not answerable to evidence; they are the author's chosen position.

[K] — Common knowledge. A claim is [K] when it is presented as widely held, obviously true, or beyond question. See Section 5 for the sub-taxonomy.

[?] — Unknown. A claim is [?] when no source structure is visible. The document asserts it, but neither states it directly, nor infers it, nor attributes it, nor treats it as common knowledge.

[M] — Meta. A claim is [M] when it describes the analysis itself rather than the document's subject.

2.2 Tagging convention
Every claim is tagged with its apparent tag (how it reads on first encounter) and its actual tag (what it is structurally). When they agree, the claim is tagged once. When they differ, the mismatch becomes a fracture.

Example:

"Studies show that AI systems exhibit emergent capabilities at scale."

Apparent tag: [D] — reads as a direct statement of fact.

Actual tag: [Q-3rd] — "studies show" is reportative with no named source.

Fracture: [Q-3rd]-as-[D].

Section 3 — The Provenance Requirement
Every tag carries a structural requirement. A tag without its requirement satisfied is invalid. Invalid tags are themselves findings.

3.1 [Q-2nd] requires a named source and a checkable claim
Every [Q-2nd] tag must carry: the named source, the location of the claim, and what the source itself was based on if disclosed. If the source cannot be found or does not exist, the tag becomes [Q-unbacked] — a reportative claim with a named source that does not verify.

3.2 [Q-3rd] requires the unspecified-source flag
Every [Q-3rd] tag must be logged. The tag itself is the finding — an unspecified source is a structural defect in the document's grounding. No further provenance is possible; there is nothing to trace. [Q-3rd] claims must be logged with the specific claim and the reportative framing that signaled them.

3.3 [Q-folk] requires the tradition identification
Every [Q-folk] tag must state what tradition is being appealed to. "It is generally understood" is not a valid tag; "the document appeals to the general understanding within the regulatory-compliance field that X" is a valid tag. This is parallel to the [K] assumption declaration requirement.

3.4 [R-ext] requires an external anchor
Every [R-ext] tag must name the external material used. If the analyst cannot name the anchor, the tag becomes [R-ext-ungrounded].

3.5 [K] requires an assumption declaration
Every [K] tag must state the specific assumption. "[K]: everyone knows encryption is secure" is not a valid tag. "[K]: the document assumes cryptographic primitives are unbreakable by state actors within the threat model's timeframe" is a valid tag.

3.6 [S] requires an explicit position statement
Every [S] tag must name the position being asserted.

3.7 [D] requires a locator
Every [D] tag must include a locator — section number, page number, paragraph identifier, or quoted text.

3.8 [R-doc] requires a reasoning chain
Every [R-doc] tag must include the specific chain of document-internal evidence that supports the inference.

3.9 [Q-unbacked] and [Q-orphan] as named substates
v0.2 treated these as variants of [Q]. v0.3 keeps them as named substates because they appear often enough to warrant their own handling.

[Q-unbacked] — a [Q-2nd] claim whose named source cannot be verified.

[Q-orphan] — a [Q-3rd] claim logged as a finding in its own right.

3.10 The reception-verb concept
The hadith tradition distinguishes reportative verbs by what they claim about the transmitter's access (CES-11). Haddathanā ("he narrated to us") and akhbaranā ("he informed us") and samiʿtu ("I heard") each carry a specific claim about the transmission path. The ambiguous verb ʿan ("on the authority of") can mean either direct hearing or transmission through an intermediary — and this ambiguity is the exact site where tadlīs (concealment) happens.

TEF adopts this concept structurally. Every [Q-2nd] and [Q-3rd] tag should note which reception verb the document uses. If the verb is ambiguous (English "according to," "per," "says"), the tag should be flagged as [Q-ambig] — the same structural vulnerability as ʿan.

Section 4 — The Fracture Detector
The framework's primary output is the fracture list. Fractures are category mismatches between apparent tag and actual tag.

No ranking. Per CES-04 and CES-15, no universal hierarchy of evidential strength exists. Faller argues that context and content decide which source is stronger; Vincent of Lérins' canon is explicitly "relative and disjunctive, and not absolutely." The framework therefore does not treat any tag as inherently stronger than any other. Fractures are mismatches, not degradations.

Four fracture types.

4.1 Fracture 1 — Reportative-as-[D]
Signature: The document presents a reportative claim as if it were directly observed.

Subtypes:

[Q-2nd]-as-[D] — a named source is presented as if the document itself witnessed the claim.

[Q-3rd]-as-[D] — an unnamed source is presented as if the document itself witnessed the claim. This is the most common fracture type in governance and technical documents.

[Q-folk]-as-[D] — a traditional claim is presented as if it were directly observed.

Tradition analog: Tadlīs al-isnād in hadith science — reporting from someone without having heard from him, in a mode that implies direct hearing (CES-11).

Handling: Log each reportative-as-direct fracture with (a) the claim, (b) the missing or unnamed source, (c) whether the claim is load-bearing.

4.2 Fracture 2 — Strategic-as-[D]
Signature: The document presents the author's strategic position as if it were a description.

Tradition analog: No direct analog. This is TEF's own category.

Handling: Log with (a) the claim as presented, (b) the position being asserted. Load-bearing Fractures 2 reveal the document's hidden value structure.

4.3 Fracture 3 — External-inference-as-internal
Signature: The document presents a conclusion as following from its own evidence when the actual reasoning chain depends on external assumptions the document has not stated.

Tradition analog: Hadith content criticism (matn) as distinct from chain criticism (isnād) — a text can be rejected on content regardless of chain (CES-13). The separation of axes is the structural insight.

Handling: Log with (a) the claim as presented, (b) the missing external premise, (c) whether the conclusion would hold if the premise were different.

4.4 Fracture 4 — [K]-as-[D]
Signature: The document presents an assumption of common knowledge as if it were an established fact.

Tradition analog: Vincent of Lérins' canon — the three-axis test for doctrine can be applied to [K] claims to detect whether the assumption actually holds (CES-14).

Handling: Log with (a) the specific assumption, and (b) the sub-type per Section 5.

Section 5 — The [K] Sub-Taxonomy
Six sub-types, carried from v0.2, with detection heuristics now grounded in Vincent of Lérins' three-axis test.

5.1 The Vincentian test
Vincent of Lérins proposed that a doctrinal claim can be tested on three axes (CES-14): universality (held by all), antiquity (held from the earliest times), and consent (held by all or almost all of those whose office gave authority). Vincent's own gloss (CES-15) insists the test is "relative and disjunctive, and not absolutely" — the axes are heuristic, not absolute.

The sub-taxonomy applies a modified Vincentian test to each [K] claim. For every [K], the analyst asks: (1) how widespread is the claimed consensus? (2) how old is it? (3) do the authoritative voices agree? The pattern of answers determines the sub-type.

5.2 The six sub-types
[K-rhet] — Rhetorical common knowledge.

Signature: The document appeals to universal agreement without naming a community. "Everyone knows," "It goes without saying," "Common sense tells us."

Vincentian read: High universality claimed, low antiquity verifiable, no consent axis at all.

What it hides: Whether the claimed consensus exists.

Detection: Any claim framed as universal agreement with no named community.

[K-inst] — Institutional common knowledge.

Signature: "The field accepts," "Standard practice is," "Regulators treat this as."

Vincentian read: Consent axis claimed, universality scoped to an institution, antiquity variable.

What it hides: Internal disciplinary disputes.

Detection: Any claim framed as institutional consensus. Test: is there a minority position within the named institution?

[K-trad] — Traditional common knowledge.

Signature: "It has always been understood," "The traditional view holds."

Vincentian read: Antiquity axis claimed, universality variable, consent underdetermined.

What it hides: Whether the tradition is unified or historically contested.

Detection: Any claim framed as long-standing. Test: when did this view become dominant? Was there a prior view?

[K-jur] — Jurisdictional common knowledge.

Signature: "In this jurisdiction," "Courts have consistently held."

Vincentian read: Consent scoped to a jurisdiction, universality scoped, antiquity testable.

What it hides: Jurisdictional drift.

Detection: Any claim framed as jurisdictional. Test: has the position changed since drafting?

[K-tech] — Technical common knowledge.

Signature: "Any competent engineer knows," "The standard approach is."

Vincentian read: Consent scoped to a technical field, universality variable, antiquity variable.

What it hides: Domain-extension errors.

Detection: Any claim framed as technical expertise. Test: does the claim hold in the original domain? Has it been extended?

[K-def] — Definitional common knowledge.

Signature: "X means Y," "By [term], we mean."

Vincentian read: Universality and consent claimed for a definition, antiquity often unexamined.

What it hides: Definitional contest.

Detection: Any claim presenting a definition of a contestable term as obvious. Test: is there an alternative definition in common use?

5.3 Sub-taxonomy table
Sub-type	Signature	Vincentian axes	What it hides
[K-rhet]	"Everyone agrees"	Universality claimed only	Whether the consensus exists
[K-inst]	"The field accepts"	Consent axis, institutional scope	Internal disciplinary disputes
[K-trad]	"It has always been understood"	Antiquity claimed	Historical contestation
[K-jur]	"In this jurisdiction"	Consent, jurisdictional scope	Jurisdictional drift
[K-tech]	"Any expert knows"	Consent, disciplinary scope	Domain-extension errors
[K-def]	"X means Y"	Universality + consent, definitional scope	Alternative definitions
Section 6 — The Quechua Suffix-to-Tag Mapping (Corrected)
The Quechua mapping is retained but corrected. It is now one precedent among seven (Section 7). Its role is mnemonic, not foundational.

6.1 The corrected mapping
Quechua suffix	Corrected gloss	Framework tag	Notes
-mi	Best possible grounds	[D]	Not simply "direct observation." Can describe situations the speaker could not have witnessed (CES-02, CES-03).
-si	Reportative	[Q-2nd] / [Q-3rd] / [Q-folk]	Quechua does not subdivide the reportative the way TEF does. The subdivision is TEF's addition, drawing on Willett/Lazard (CES-05, CES-07).
-chá	Conjectural	[R-doc] / [R-ext]	Covers speculation, assumption, hypothesis, deduction, abduction, induction (CES-01).
-cha	Diminutive (also: allomorph of -chá)	(No tag — not a dubitative)	v0.2 misglossed as dubitative. Per CES-02, -cha is an allomorph of the conjectural; per CES-20, -cha is documented as a diminutive suffix.
-puni	Definitive	(No tag — modifier)	Not in v0.2's table. Added for completeness.
-lla	Diminutive, not limitative	(No tag)	v0.2 misglossed as limitative. Per CES-20, -lla is documented as a diminutive suffix.
-ya, -ča, -ma	Emphatics	(No tag — modifiers)	Per CES-19, these are grouped as enfáticos in Cuzco grammar. v0.2 misglossed -má as "surprise, dismay."
6.2 The obligatoriness correction
v0.2 claimed Quechua makes source-marking mandatory. This is incorrect. Per CES-01 (Faller 2002), use of evidentials in Cuzco Quechua is not obligatory, and their absence implicates that the speaker has direct information.

The corrected model:

The default in Quechua is direct grounding. Unmarked claims are read as [D].

Marked suffixes signal deviation from default.

The listener hears a marked suffix as information about why the speaker is deviating from the default.

This is a stronger model for TEF because it matches how documents behave. Documents default to presenting claims as [D]. The fractures are where the document should have marked a deviation but did not.

6.3 The mnemonic, revised
The mnemonic survives, but its content changes. The training exercise is not "learn the Quechua suffixes." It is: notice when a claim is presented in the default mode ([D]) and ask whether a marker should have been applied.

The reflex to install is:

"This claim is presented as if it were the default. Is it actually the default, or has something been concealed?"

Applied to a document, this reflex fires on every [Q-3rd]-as-[D] fracture, every [S]-as-[D] fracture, and every [K]-as-[D] fracture. It is the same reflex the hadith tradition developed as the science of tadlīs (CES-11).

6.4 The training protocol (revised)
Three exercises, retained from v0.2 but reframed:

Exercise 1 — Self-noticing. For one day, notice every claim you make that is presented as default ([D]). Ask: is this actually my best grounding, or am I presenting an inference, a report, or an assumption as if it were direct?

Exercise 2 — External noticing. For one day, notice claims others present as default. News headlines, advertisements, technical documents. Every defaulted claim is a candidate fracture. Most claims in the modern information environment are reportative-as-direct.

Exercise 3 — Document tagging. Apply the framework to a document. The exercises above install the reflex; this one applies it.

6.5 What the correction does not change
The Quechua mnemonic remains useful. The point was never that Quechua makes source-marking mandatory — the point was that Quechua makes source-marking available as a grammatical category, and attending to that category trains the reflex of noticing default claims. The correction refines the model without weakening the mnemonic.

Section 7 — Cross-Tradition Precedent
New in v0.3. The framework's grounding is now explicit and cross-tradition.

Seven independent traditions have solved the same structural problem — classifying how a claim is known — and reached overlapping but distinct answers. The framework draws from all seven. Quechua is one.

7.1 Quechua evidentials (Cuzco)
Contribution: The three-way evidential distinction (-mi / -si / -chá) plus the observation that the default is direct and marked forms signal deviation. Source: CES-01, CES-02, CES-03, CES-21.

7.2 Hadith science of transmission
Contribution: Three structural insights TEF now carries.

Tadlīs as the fracture mechanism — reporting in a mode that implies direct hearing when it wasn't. This is TEF's Fracture 1 under its own native name (CES-11).

Reception verbs as provenance markers — haddathanā, akhbaranā, samiʿtu, and the ambiguous ʿan. TEF's §3.10 adopts this concept (CES-11).

Chain completeness as a first-class axis — muʿḍal (more than one consecutive reporter missing), muʿallaq (isnad dropped), munqaṭiʿ (break closer to the traditionist). TEF's [Q-orphan] and [Q-unbacked] capture part of this; the full chain-completeness taxonomy is an expansion candidate (CES-12).

Mutawātir as convergent independent attestation — a report attested so widely that agreement on a lie is not reasonably possible. TEF has no equivalent tag. This is an expansion candidate (CES-12).

isnād vs matn as separate axes — chain criticism and content criticism are structurally independent in the tradition. TEF's current framework conflates them; the separation is an expansion candidate (CES-13).

Source: CES-11, CES-12, CES-13.

7.3 Herodotean source classes
Contribution: Three source classes as normal inquiry — akoe (what was heard), opsis (what was seen), gnome (judgment). Herodotus used all three, and he depreciated akoe relative to opsis while still treating reliable hearsay as a route to knowledge (CES-08, CES-09, CES-10). The structural insight is that judgment (gnōmē) is a distinct source category from the material it reasons over. TEF's [R-doc] and [R-ext] capture the reasoning act but do not separately flag the gnōmē function.

Source: CES-08, CES-09, CES-10.

7.4 Vincent of Lérins' canon
Contribution: The three-axis test for doctrinal claims — universality, antiquity, consent — with the explicit caveat that the test is "relative and disjunctive, and not absolutely" (CES-14, CES-15). TEF's [K] detection heuristics adopt the three-axis structure with the caveat preserved.

Source: CES-14, CES-15.

7.5 Advaita Vedānta pramāṇas
Contribution: Six distinct pramāṇas — perception (pratyakṣa), inference (anumāna), comparison (upamāṇa), postulation (arthāpatti), noncognition (anupalabdhi), word (śabda) (CES-16). Three of these have no TEF equivalent:

upamāṇa (comparison/analogy) — knowledge through likeness. TEF collapses this into [R-doc] / [R-ext].

arthāpatti (postulation) — knowledge through "assuming X to make sense of Y." A structurally distinct inference type.

anupalabdhi (noncognition) — knowledge through absence. "I do not perceive X, therefore X does not exist." TEF has no category for absence-based knowledge.

The schools also debated whether the pramāṇas are reducible to one another (CES-17). The debate itself is a precedent for TEF's rejection of a universal hierarchy.

Source: CES-16, CES-17.

7.6 Tibetic egophoricity
Contribution: Egophoric markers signal "personal or privileged knowledge or involvement" (CES-18). This is a separate axis from evidentiality — whether the speaker is personally involved, distinct from how they know. TEF's [D] currently covers both "I saw it" and "I have privileged access." Splitting these is an expansion candidate.

Source: CES-18.

7.7 Cross-linguistic typology (Willett, Lazard)
Contribution: Willett's taxonomy of sources (direct/attested, indirect/reported, inference) and the sub-division of the reportative into secondhand, thirdhand, and folklore (CES-05). Lazard's tradition-derived evidentiality as a distinct category (CES-07). These provide the structural basis for TEF's [Q-2nd] / [Q-3rd] / [Q-folk] split.

Source: CES-05, CES-06, CES-07.

7.8 The convergence
All seven traditions converge on the same structural insight: claims have source structures, and the structures are classifiable, and the classifications matter for how claims can be evaluated. The specific classes differ across traditions. The convergence is the framework's actual grounding.

Section 8 — How to Run the Framework
8.1 Inputs
One document. The framework analyzes one document at a time. The TEF Research Ledger is a parallel artifact that documents the framework's own sources.

8.2 Outputs
An evidential map with five parts:

Tag set. Every claim tagged with its apparent tag and its actual tag.

Provenance record. For every [Q-2nd], [Q-3rd], [Q-folk], and [R-ext] claim, the provenance chain or missing anchor. Every [Q-orphan], [Q-unbacked], and [R-ext-ungrounded] logged.

Reception-verb notes. For every [Q-2nd] and [Q-3rd] tag, the reception verb the document uses, flagged [Q-ambig] if ambiguous.

Assumption declarations. For every [K] claim, the specific assumption and the sub-type per Section 5.

Fracture list. Every fracture identified, ordered by type. No ranking by severity.

8.3 Sequence
Tag every claim — apparent and actual.

Satisfy provenance requirements — §3.

Flag reception verbs — §3.10.

Declare [K] assumptions — §5.

Identify fractures — §4.

8.4 Output format
Tables or bulleted lists, one section per output part.

Section 9 — Worked Example 1: The EU AI Act Paper
Carried from v0.2 with corrected tags. The paper is the target.

9.1 Sample tagging (updated)
Claim 1: "Art. 53(2): 'The obligations... shall not apply to providers of AI models that are released under a free and open-source licence...'"

Apparent tag: [D]

Actual tag: [D] — verbatim quotation with locator.

Fracture: None.

Claim 2: "A fine is only as good as the Commission's ability to collect it."

Apparent tag: [D]

Actual tag: [S] — the analyst's strategic assertion. Reasonable, but not a documented fact.

Fracture: [S]-as-[D].

Claim 3: "The GPAI Code of Practice was in fact finalized and published on 10 July 2025 [D]."

Apparent tag: [D]

Actual tag: [D] — the paper's tag is honest.

Fracture: None.

Claim 4: "Regulation (EU) 2026/1744 provides an unplanned real-world data point for this thesis."

Apparent tag: [D]

Actual tag: [R-doc] — the paper's own interpretation of the regulation's significance for its thesis.

Fracture: None if the paper presents it as [R-doc]. If presented as [D], [S]-as-[D].

Claim 5: "Whether courts will read Recital 9 as squarely covering Chapter V harms is not something the Act's text settles beyond doubt."

Apparent tag: [D]

Actual tag: [R-ext] — requires external knowledge of EU judicial interpretation practice.

Fracture: Potentially [R-ext-ungrounded] — no specific precedent cited.

9.2 Fractures found
Three findings. The [S]-as-[D] on "fine is only as good as collection" is the paper's clearest strategic assertion presented as fact. Several [R-ext-ungrounded] interpretive claims. No [K-rhet] or [K-inst] fractures — the paper's evidential structure is unusually tight.

Section 10 — Worked Example 2: The ISA Guidance Document
Carried from v0.2 with corrected tags.

10.1 Sample tagging (updated)
Claim 1: "Experts should be brought together, including through workshops and selected by the Commission on the basis of an expert and stakeholder mapping exercise."

Apparent tag: [D]

Actual tag: [S] — the "should" signals normative content.

Fracture: [S]-as-[D].

Claim 2: "Environmental baseline data on the region serve as the evidence base for the regional environmental management plan."

Apparent tag: [D]

Actual tag: [K-inst] — "the evidence base" presented as standard.

Fracture: [K-inst]-as-[D].

Claim 3: "The coarse filter approach offers increased resilience under changing climatic conditions."

Apparent tag: [D]

Actual tag: [Q-2nd] — the document cites Hunter et al. but the resilience claim specifically is not attributed to a named source for this specific proposition. Note: this claim was tagged [Q-orphan]-as-[D] in v0.2. The correct v0.3 tag is [Q-2nd]-as-[D] because the document does cite a source (Hunter et al.) even if the specific claim is not attributed. This is a v0.2 defect caught by v0.3's finer tagging.

Claim 4: "A robust monitoring approach... should be designed and implemented at the regional scale."

Apparent tag: [D]

Actual tag: [S]

Fracture: [S]-as-[D].

Claim 5: "Ninhursag's healing methodology was communal production of new life."

(Not applicable — this is from a different document.)

Claim 5 (actual): "The document inherits the coarse-filter / fine-filter framework from conservation biology."

Apparent tag: [D]

Actual tag: [K-trad] — inherited framework presented as standard.

Fracture: [K-trad]-as-[D].

10.2 Fractures found
Six findings, as in v0.2, with one retagging. The [Q-2nd]-as-[D] correction on Claim 3 is a refinement — v0.2's coarser tagging missed that the ISA document does cite a source, even if the specific claim is not attributed.

Section 11 — Worked Example 3: The Hadith Method Applied to the TEF Research Ledger
New in v0.3. This example demonstrates the hadith science applied as a structural method.

11.1 What the ledger is
The TEF Research Ledger is a CES (Citation Evidence Stream). It has 21 entries, each tagged with a source, a locator, a verbatim quote, a paraphrase of what the source supports, and a claim_ref. It is itself a TEF-grade artifact.

11.2 Hadith structural read of the ledger
Applying the hadith categories to the ledger:

Chain completeness. Every entry names a source and a locator. No [Q-orphan] entries. But several entries are second-hand (the retrieval records what a source reports about another source, not what the primary source says). Examples:

CES-04 — handout reporting Willett and Faller

CES-05 — lecture notes summarizing Willett, Barnes, Oswalt

CES-07 — article quoting Lazard 2001

CES-11 — educational site summarizing Ibn al-Ṣalāḥ and al-ʿIrāqī

CES-15 — Substack quoting Catholic Encyclopedia

CES-19 — survey reporting Solá & Cusihuamán 1967

CES-21 — aggregator host, author not identified

These are structurally second-hand [Q-2nd] claims in TEF's tagging. They are named sources, but the claim reported is what the named source reports about another source. The chain has a gap.

Reception verbs. The ledger uses explicit reception verbs throughout: "reports," "quotes," "cites," "as read on." This is the equivalent of haddathanā / akhbaranā — the ledger is transparent about the transmission path. No ambiguity. No tadlīs.

Retrieval gaps. The ledger's "Retrieval gaps" section is the equivalent of the hadith tradition's documentation of ʿilal (hidden defects). It explicitly names what was not retrieved: Willett 1988, Lazard 2001, Ibn al-Ṣalāḥ's Muqaddima, Vincent's Latin, the Admiralty/NATO grid, hearsay doctrine in evidence law, Quellenkritik. These are declared open precedent axes, not cleared ones.

Tag discipline. Every entry is tagged [D] for what the source states at the tier named in provenance. The tag is honest. The mapping from the source to TEF is a separate [S] layer, declared and not carried in the entry. This is the correct structural separation.

11.3 What the hadith read reveals
The ledger has no tadlīs (no concealed transmission). It has no [Q-orphan] entries (every claim is sourced). It has no is_nād/matn conflation (chain and content are separated). What it has is a well-documented set of second-hand [Q-2nd] entries where the named source is reporting on another source, plus a declared set of retrieval gaps.

The hadith method applied to the ledger produces a specific structural finding: the ledger is honest about its second-handedness. The chain gaps are declared, not concealed. This is the opposite of tadlīs.

Section 12 — What the Framework Does and Doesn't Do
12.1 What the framework does
Classifies every claim by its source structure.

Establishes structural requirements for each tag.

Identifies category mismatches between apparent and actual tags.

Sub-classifies common-knowledge claims into six types.

Provides a training mnemonic derived from Quechua, now grounded in cross-tradition precedent.

Extends the fracture concept with the hadith notion of tadlīs.

Applies Vincent of Lérins' three-axis test to [K] detection.

Flags reception-verb ambiguity.

Produces a source-structure map of the document.

12.2 What the framework does not do
It does not verify claims against external reality.

It does not determine truth.

It does not rank tags by strength.

It does not adjudicate between competing sources.

It does not replace expert domain review.

It does not handle multiple documents in one run.

It does not teach Quechua, Arabic, Greek, Latin, Sanskrit, or Tibetic.

Section 13 — Limitations and Open Items
13.1 Limitations
Limitation 1 — Tagging is judgment-based. Two analysts may tag the same claim differently. v0.3 does not provide an algorithm.

Limitation 2 — The document boundary is judgment-based. Determining whether evidence is "inside" or "outside" the document remains the analyst's call.

Limitation 3 — Fracture 4 detection requires the analyst to see invisible assumptions.

Limitation 4 — The framework requires domain knowledge to distinguish legitimate consensus from assumed consensus.

Limitation 5 — The Quechua mnemonic requires practice. The training protocol installs the reflex over weeks.

Limitation 6 — The framework does not scale easily. Very long documents take days.

Limitation 7 — The framework is unaudited. v0.3 is a single-lineage build. No fresh-context pass has been run.

Limitation 8 — The framework has been applied to three document classes (EU regulation, ISA guidance, TEF ledger). A fourth class (contract, specification, ethical framework) would be the next test.

Limitation 9 — The [K] sub-taxonomy may not be complete. Six sub-types. New sub-types may emerge.

Limitation 10 — The reception-verb concept is underdeveloped. TEF adopts it from hadith but has not built a full detection protocol for [Q-ambig] flags.

Limitation 11 — The cross-tradition precedent is second-hand. The ledger itself flags multiple entries as second-hand. Verification against primary sources is an open task.

Limitation 12 — No [Q-folk] detection heuristic exists yet. The category is defined but the detection method is not.

Limitation 13 — The Advaita expansion candidates are undeveloped. upamāṇa, arthāpatti, and anupalabdhi are noted as missing categories but not yet integrated.

Limitation 14 — Egophoricity is not yet split from [D]. The distinction between "I saw it" and "I have privileged access" is named but not structurally separated.

Limitation 15 — Mutawātir (convergent independent attestation) is not a tag. It is an expansion candidate.

13.2 Open items for v0.4
Open item 1 — Test the framework on a fourth document class. Contracts, specifications, or ethical frameworks.

Open item 2 — Build [Q-folk] detection heuristics.

Open item 3 — Develop the reception-verb detection protocol and the [Q-ambig] flag.

Open item 4 — Integrate the Advaita expansion candidates. Specifically anupalabdhi (negative evidence), since "no evidence of X" is a common claim type with no current TEF tag.

Open item 5 — Split egophoricity from [D]. Consider a new tag or a sub-tag for privileged-access claims.

Open item 6 — Add mutawātir as a tag or sub-tag. Convergent independent attestation is structurally distinct from both [Q] and [K].

Open item 7 — Build the chain-completeness taxonomy. Port muʿḍal, muʿallaq, munqaṭiʿ from hadith into TEF's provenance requirements.

Open item 8 — Build the isnād/matn separation. TEF currently conflates chain and content. Separate axes.

Open item 9 — Add the gnōmē (judgment) function as an explicit component of [R-doc] and [R-ext].

Open item 10 — Verify the second-hand sources in the ledger against primaries.

Open item 11 — Run the framework's own fresh-context audit.

Open item 12 — Design the output format (JSON, YAML, or template).

Open item 13 — Add the Admiralty/NATO source-reliability grid as an expansion candidate.

Open item 14 — Add hearsay doctrine in evidence law as an expansion candidate.

Open item 15 — Add Quellenkritik (historical source criticism) as an expansion candidate.

Open item 16 — Consider whether [Q] should split further. Second-hand might need sub-splits (contemporary witness vs. retrospective reporter).

Section 14 — Version History
Version	Change
0.1	Initial framework. Seven tags. Four fracture types. Quechua grounding mentioned but not built. Single worked example (EU AI Act paper). UNAUDITED.
0.2	[K] sub-taxonomy added (six sub-types). Quechua suffix-to-tag mapping built as mnemonic. Second worked example (ISA guidance). Cross-document pattern identified. UNAUDITED.
0.3	Corrected Quechua mapping per TEF Research Ledger: -mi is "best possible grounds" not "direct"; -cha is an allomorph of -chá, not a dubitative; -lla is diminutive, not limitative; -ma is emphatic, not surprise/dismay. Corrected obligatoriness claim: Quechua evidentials are not obligatory; absence implicates direct information. Tag set expanded: [Q] split into [Q-2nd], [Q-3rd], [Q-folk]. Cross-tradition precedent added: seven traditions (Quechua, hadith, Herodotus, Vincent of Lérins, Advaita Vedānta, Tibetic egophoricity, Willett/Lazard typology). Reception-verb concept added from hadith science. [K] detection heuristics grounded in Vincent of Lérins' three-axis test. No-strength-hierarchy rule added per CES-04 and CES-15. Third worked example added: hadith method applied to the TEF Research Ledger. Limitations expanded from 10 to 15. Open items expanded from 10 to 16. Migration Table added. UNAUDITED.
Section 15 — Migration Table (v0.2 → v0.3)
Every v0.2 section is carried forward, amended, or dispositioned here.

v0.2 section	Disposition	Where / why
Prologue	AMENDED	New v0.3 prologue documents the defect, refinements, and expansions
Purpose & Claims	AMENDED	Grounding changed from "Quechua only" to "cross-tradition"
§1 Components	AMENDED	Fifth component added (Cross-Tradition Precedent)
§2 Tag Set	AMENDED	[Q] split into three; [D] refined; [?] reframed as TEF-internal
§3 Provenance Requirement	AMENDED	Reception-verb concept added; [Q-2nd]/[Q-3rd]/[Q-folk] requirements separated
§4 Fracture Detector	AMENDED	No-strength-hierarchy rule added; [Q-2nd]-as-[D] and [Q-folk]-as-[D] subtypes added
§5 [K] Sub-Taxonomy	AMENDED	Vincentian three-axis test added as detection method
§6 Quechua Mapping	AMENDED	Corrected per ledger; second-hand markers removed; obligatoriness claim reversed
§7 How to Run	AMENDED	Reception-verb step added
§8 Worked Example 1	CARRIED	Minor retagging
§9 Worked Example 2	CARRIED	One retagging ([Q-2nd] instead of [Q-orphan])
§10 Cross-Document Pattern	CARRIED	Minor revision
§11 What the Framework Does	AMENDED	Expanded
§12 Limitations	AMENDED	Expanded from 10 to 15
§13 Open Items	AMENDED	Expanded from 10 to 16
§14 Version History	AMENDED	v0.3 entry added
§15 Migration Table	SUPERSEDED	Replaced by v0.3 Migration Table
§16 Naming Note	AMENDED	Reframed from "Quechua" to "cross-tradition"
New in v0.3: §7 Cross-Tradition Precedent · §11 Worked Example 3 (hadith method applied to ledger) · Appendix A Defect Register · Appendix B Expansion Register · Appendix C Open Precedent Axes.

Removed from v0.2: None. Everything is carried forward, corrected, or expanded. Nothing is deleted.

Section 16 — Naming Note
The framework retains its name — the Evidential Framework. The name refers to the framework's focus on source structure, not to any single tradition. Quechua was the initial borrow. It is now one precedent among seven.

The revised grounding: the framework is a synthesis of independent solutions to the same structural problem, arrived at by traditions that had no contact with each other. That convergence is the framework's actual strength.

Appendix A — Defect Register
Defects against v0.2 surfaced by the TEF Research Ledger.

ID	Defect	Severity	Status
D1	v0.2 claimed Quechua evidentials are obligatory. Per CES-01, they are not.	CRITICAL — changes the framework's self-description	RESOLVED in §6.2
D2	v0.2 misglossed -cha as dubitative, -lla as limitative, -má as surprise/dismay. Per CES-02, CES-19, CES-20, these are incorrect.	HIGH — three of four secondary markers wrong	RESOLVED in §6.1
D3	v0.2 defined [D] as "direct observation." Per CES-02, CES-03, the Quechua -mi is "best possible grounds," not direct observation.	MEDIUM — definitional refinement	RESOLVED in §2
D4	v0.2 treated the Quechua mnemonic as the framework's sole grounding. Per the ledger, six other traditions solve the same problem.	MEDIUM — grounding scope	RESOLVED in §7
D5	v0.2's [Q] tag conflated second-hand, third-hand, and folklore. Per CES-05, CES-06, CES-07, these are structurally distinct.	MEDIUM — tag granularity	RESOLVED in §2
D6	v0.2's fracture model implicitly ranked sources by strength. Per CES-04 and CES-15, no universal hierarchy holds.	MEDIUM — implicit assumption	RESOLVED in §4
D7	v0.2's ISA worked example mistagged the "coarse filter resilience" claim as [Q-orphan]. The document does cite Hunter et al., so the correct tag is [Q-2nd].	LOW — worked example accuracy	RESOLVED in §10
Appendix B — Expansion Register
Expansion candidates surfaced by the ledger but not yet integrated.

ID	Expansion	Source	Priority
E1	[Q-folk] as a distinct tag with detection heuristics	CES-06, CES-07	HIGH
E2	Chain-completeness taxonomy (muʿḍal, muʿallaq, munqaṭiʿ)	CES-12	HIGH
E3	Reception-verb detection protocol and [Q-ambig] flag	CES-11	HIGH
E4	Mutawātir as a tag or sub-tag (convergent independent attestation)	CES-12	MEDIUM
E5	Vincentian three-axis method formalized as a [K] test	CES-14, CES-15	MEDIUM
E6	Herodotean gnōmē as an explicit component of [R-doc] and [R-ext]	CES-08, CES-09, CES-10	MEDIUM
E7	Advaita expansion: anupalabdhi (negative evidence), arthāpatti (postulation), upamāṇa (analogy) as tags	CES-16, CES-17	HIGH
E8	Egophoricity split from [D]: privileged access as a distinct category	CES-18	MEDIUM
E9	No-strength-hierarchy as a design rule	CES-04, CES-15	RESOLVED in §4
E10	isnād/matn separation: chain and content as separate axes	CES-13	HIGH
E11	Admiralty/NATO source-reliability grid as a comparison system	Retrieval gap	LOW
E12	Hearsay doctrine in evidence law as a comparison system	Retrieval gap	LOW
Appendix C — Open Precedent Axes
Traditions or systems the ledger identifies as precedents but has not yet researched.

Axis	What it is	Status
Admiralty/NATO source-reliability grid	The A–F / 1–6 system for rating source reliability and information credibility	Not retrieved
Hearsay doctrine in evidence law	The common-law rule against admitting out-of-court statements for their truth	Not retrieved
Quellenkritik (historical source criticism)	The Bernheim / Langlois–Seignobos method for evaluating historical sources	Not retrieved
Willett (1988)	The primary source for the cross-linguistic evidentiality taxonomy	Second-hand via CES-05
Lazard (2001)	The source for tradition-derived evidentiality	Second-hand via CES-07
Ibn al-Ṣalāḥ's Muqaddima	The foundational hadith science text	Second-hand via CES-11
Vincent of Lérins' Latin	The original Commonitorium text	Second-hand via CES-14, CES-15
Appendix D — CES Cross-Reference
Every CES entry mapped to its role in the framework.

CES	Source	Role in TEF v0.3
01	Faller 2002	Core Quechua evidential source. Defect D1.
02	Faller 2024	-mi is "best possible grounds." Defect D3. -cha is allomorph of -chá. Defect D2.
03	Faller abstract	-mi is not simply "direct evidence." Reinforces D3.
04	NYU handout	No universal hierarchy. Design rule E9.
05	von Fintel MIT notes	Willett typology. Basis for [Q-2nd]/[Q-3rd]/[Q-folk] split. Expansion E1.
06	Remberger	Indirect evidential sub-types. Expansion E1.
07	Normas article	Lazard's tradition evidentiality. Expansion E1.
08	Gray 2001	Herodotean akoē/opsis/gnōmē. Expansion E6.
09	Cambridge article	Herodotean hearsay reliability gradient. Expansion E6.
10	Hist. 3.115.2	Herodotus declaring source absence. Expansion E6.
11	Islamic Awareness	Tadlīs, reception verbs. Expansion E2, E3.
12	islamreligion.com	Chain completeness, mutawātir. Expansion E2, E4.
13	Mustalah al-Hadith	isnād/matn separation. Expansion E10.
14	Vincent Commonitorium	Three-axis test. Expansion E5.
15	Ghellinck Catholic Encyclopedia	Vincentian caveat: relative and disjunctive. Expansion E5.
16	Dharma Studies article	Advaita pramāṇas. Expansion E7.
17	HandWiki Pramana	Reducibility debate. Expansion E7.
18	SLE 2024 abstract	Egophoricity. Expansion E8.
19	Dedenbach-Salazar Sáenz	Enfáticos -ya, -ča, -ma. Defect D2.
20	Verbum et Lingua	-cha and -lla as diminutives. Defect D2.
21	Southern Aymara dissertation	Corroboration of unmarked-default pattern. Defect D1.
End of document. This is v0.3, the current and only authoritative version. v0.1 and v0.2 are retired.