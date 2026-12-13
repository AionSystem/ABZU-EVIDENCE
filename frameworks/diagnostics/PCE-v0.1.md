PCE v0.1
Pellucid Cascade Engine — Low-Frequency Failure Path Detection Framework

Architects:  Sheldon K. Salmon & ALBEDO
Date:  [CURRENT DATE]
Status:  M-NASCENT — first specification
Governed by:  SBUP v1.1.0
Stack position:  Workshop 4 (Temper) — fills reserved slot 4.
                 Fires after AA (founding premises), EAE (negation map),
                 and ITF (failure cascades). Targets what those instruments
                 miss: the low-frequency, high-consequence failure paths
                 that live in the "pellucid" zone.
Dependencies:  SAR v0.2 (mandatory pre-engagement)
               ITF v0.1 (sequential — PCE fires after ITF)
               PDE v0.6 (consumes Findings Register for context)
Mathematical grounding:  Bayesian prediction error (Friston) ·
                         Fault tree analysis (reliability engineering) ·
                         Long-tail risk theory (AI safety)
Symmetric with:  ITF v0.1 (ITF traces the cascade once found;
                 PCE finds the cascade before ITF can trace it)

WHAT PCE IS

Core Axiom: Every system has two failure layers. The visible layer
contains the high-frequency failure modes that standard instruments
detect — the ones that appear in fault trees, error logs, and post-
mortem reports. The invisible layer contains the low-frequency, high-
consequence failure modes that standard instruments miss because they
optimize for high-frequency patterns. These invisible failures live
in what we call the "pellucid zone" — data coordinates that are
structurally possible, have physically occurred or will occur, but
are rarely prioritized because they sit on the long tail of the
probability distribution.

PCE does not find what PDE, ITF, or ITS find. PCE finds what those
instruments structurally cannot find: the failure paths that are
invisible at the frequency threshold those instruments operate at.

The core operation: PCE does not ask "what will fail?" It asks
"what will fail that no one is looking for, because it is too rare
to appear in the training data, too slow to appear in the monitoring
window, and too structurally distant to appear in the fault tree?"

Why this matters: The child who touches the stove learns from
high-frequency data: touch → burn → avoid. The child does not learn
about the gas line behind the stove, because the gas line failure is
a low-frequency event with a 6-month latent incubation period. The
child's learning system is optimized for high-frequency patterns and
structurally blind to the pellucid zone. AI systems have the same
blindness — and the same consequence.

THEORETICAL FOUNDATION

Bayesian Prediction Error and the Pellucid Zone [R]

Karl Friston's Bayesian Brain framework models the brain as a
prediction engine that minimizes prediction error by adjusting
internal weights based on accumulated sensory history. The brain
optimizes for high-frequency patterns because those are the patterns
that minimize prediction error most efficiently.

The pellucid zone is the region of the probability distribution
where prediction error is highest but data density is lowest. The
brain (and AI systems trained on the same principle) structurally
underweight this region because:
(a) Low data density means low statistical confidence
(b) Low statistical confidence means high prediction error
(c) High prediction error triggers avoidance or default behavior
(d) Avoidance means the system never accumulates data in that region
(e) The region stays pellucid — visible in principle, invisible in practice

This is a self-reinforcing loop. The system avoids the pellucid zone
because it has no data there, and it has no data there because it
avoids it. PCE breaks this loop by forcing the system to look.

TETHER: Standard — Friston's Bayesian Brain framework (Friston, 2010;
Friston et al., 2006) is the foundational framework for predictive
coding and prediction error minimization. The pellucid zone is a
structural consequence of this framework, not a separate theory.

Fault Tree Analysis and the Latent Incubation Period [R]

Reliability engineering uses fault trees to map the causal chains
that lead to system failure. Standard fault trees are synchronous —
they map the conditions that must be simultaneously present for a
failure to occur. They do not map the temporal dimension: the period
during which a failure condition is present but invisible before it
manifests.

PCE adds the temporal dimension. A latent incubation period is the
time between when a failure condition becomes structurally present
and when it becomes operationally visible. During this period:
- The failure condition is not detectable by standard monitoring
- The failure condition is not addressable by standard remediation
- The failure condition is accumulating structural damage invisibly
- The failure condition will manifest as a sudden, catastrophic event

The 6-month gas line example from the Gemini conversation is a
textbook latent incubation cascade:
[Cheap pot overheats] → [Oil spills behind stove] →
[Corrosive/thermal damage to gas line — UNSEEN] →
[User disables smoke detector due to frequent cooking smoke] →
[6-month latent incubation period] →
[Explosion risk during sleep]

Each step is individually minor. The compound effect is catastrophic.
The latent incubation period is what makes it invisible.

TETHER: Standard — Fault tree analysis (FTA) and event tree analysis
(ETA) are foundational methods in reliability engineering (Vesely et al.,
1981). The latent incubation period extends FTA with a temporal
dimension not present in standard FTA.

Asymmetric Density Advantage [S]

An AI system has an asymmetric advantage over a child (or a human
operator) because it holds the entire historical corpus of a domain
simultaneously. This includes:
- Positive execution data (how the system functions normally)
- Negative anomaly data (how the system breaks)
- Regulatory and legal data (what has been litigated)
- Engineering data (schematics, materials, tolerances)
- Historical failure data (accident reports, post-mortems)

The child operates on high-probability, high-frequency data loops
bounded by their linear lifespan. The AI operates on the entire
corpus simultaneously. The negative data converts into structural
foresight: every historic failure becomes a concrete vector for
predicting future failures.

This is the asymmetric density advantage: the AI can mine the
pellucid zone because it holds data the child never accumulated.
But it will not mine the pellucid zone unless explicitly instructed
to, because its optimization function rewards high-frequency pattern
matching, not low-frequency anomaly detection.

PCE is the explicit instruction to mine the pellucid zone.

Fight-or-Flight Node [R]

When a system encounters a domain with low data density or high
ambiguity, it cannot calculate a reliable probability. The Bayesian
prediction engine has no data to minimize error against. To protect
the system from breaking, it defaults to a hardcoded failure mode.

In biological systems, this is the amygdala-driven fight-or-flight
response. Fear becomes the placeholder for missing data.

In AI systems, this manifests as:
- Hallucination (forcing an output based on low-probability noise)
- Structural collapse (the model's reasoning chain breaks)
- Default behavior (the model falls back to training priors)
- Refusal without explanation (the model cannot articulate why)

The fight-or-flight node is the system's pellucid zone made visible:
it is the point where the system's accumulated data runs out and the
system must either hallucinate, collapse, or default. PCE maps these
nodes explicitly, because they are the points where the system is
most vulnerable to adversarial exploitation.

SCOPE

PCE applies to: Any complex system, document, framework, or AI model
where the primary risk is not the high-frequency failure modes that
standard instruments detect, but the low-frequency, high-consequence
failure modes that live in the pellucid zone. [D]

PCE fires: After ITF v0.1 in Workshop 4 (Temper). ITF traces the
failure cascades that are structurally present. PCE finds the failure
cascades that are structurally present but invisible at ITF's
frequency threshold. [D]

PCE requires: A completed PDE v0.6 Findings Register (for context),
a completed ITF v0.1 output (for cascade context), and access to
domain-specific historical failure data (for asymmetric density
mining). [D]

PCE does not produce:
- A mechanistic interpretability map. PCE does not read weights. [D]
- A replacement for PDE, ITF, or ITS. PCE finds what those
  instruments structurally cannot find. [D]
- A guarantee that all pellucid zone failures are found. The
  pellucid zone is, by definition, the region where data is
  sparse. PCE reduces the size of the pellucid zone but cannot
  eliminate it. [D]
- Legal, financial, or regulated professional opinion. [D]

PRE-ENGAGEMENT GATE

SAR v0.2 pre-engagement is mandatory before PCE activates. [D]

Minimum SAR pre-layer requirements before PCE fires:
FTT-1 (Friction Budget): The assessor must declare what historical
failure data is available and what is not. A PCE engagement with no
access to domain-specific failure data is a partial engagement. The
friction budget declares this explicitly before mining begins.

FTT-2 (Negative Space Declaration): Before mining the pellucid zone,
the assessor must declare what the system's monitoring infrastructure
is NOT looking at. The pellucid zone is defined by the system's own
blindness — what it is not monitoring is the starting point.

FTT-7 (Foundation Check): The assessor must commit the system's
declared failure modes to record before PCE begins. What does the
system say will fail? This becomes the baseline against which PCE's
pellucid zone findings are measured.

FTT-10 (Honest Error / Fabrication Distinction): Applied to PCE's
own mining results. A pellucid zone finding that is inferred from
structural analogy is tagged [R]. A pellucid zone finding that is
supported by historical failure data is tagged [D]. A pellucid zone
finding that is speculative is tagged [?]. No pellucid zone finding
exits PCE without an ECF tag.

Practitioner attestation required at engagement open:

PCE PRE-ENGAGEMENT ATTESTATION
I confirm:
[ ] SAR v0.2 FTT-1, FTT-2, FTT-7, FTT-10 executed prior to this engagement
[ ] Friction budget declared — historical failure data availability identified
[ ] Negative space declared — what the system is NOT monitoring is on record
[ ] System's declared failure modes committed to record (the baseline)
[ ] ECF tagging discipline active — [D]/[R]/[S]/[?] on every pellucid finding
[ ] Pellucid zone scope declared — which frequency band PCE is targeting

Assessor: ___________________
Date: ___________________
Engagement ID: ___________________

INFORMATION INTAKE

Before any instrument fires, PCE requires a structured intake that
gathers everything needed to mine the pellucid zone.

INTAKE LAYER 1 — THE SYSTEM'S DECLARED FAILURE MODES
What does the system say will fail? What are its documented failure
modes, its error handling, its fallback mechanisms? This is the
baseline. PCE's job is to find what is NOT on this list.

INTAKE LAYER 2 — THE SYSTEM'S MONITORING BLINDNESS
What is the system NOT monitoring? What data does it not collect?
What time windows does it not observe? What failure modes does it
not have alerts for? The monitoring blindness defines the boundary
of the pellucid zone.

INTAKE LAYER 3 — HISTORICAL FAILURE CORPUS
What has failed in this domain before? Accident reports, post-mortems,
regulatory actions, litigation, engineering failures. This is the
asymmetric density advantage — the data the child never accumulated.
PCE mines this corpus for structural analogies to the current system.

INTAKE LAYER 4 — TEMPORAL WINDOW DECLARATION
What is the system's monitoring window? What is the longest period
over which the system observes its own behavior? The latent
incubation period must be longer than the monitoring window to be
invisible. PCE targets failure cascades with latent incubation
periods longer than the system's monitoring window.

INSTRUMENTS

Instrument 1 — Pellucid Data Identification (PDI)

Purpose: Identify the low-frequency, high-consequence data points
that the system's optimization function structurally ignores.

Execution:
Step 1 — Frequency mapping: Map the system's data corpus by
frequency. Identify the high-frequency zone (the data the system
sees often) and the low-frequency zone (the data the system rarely
sees). The boundary between these zones is the pellucid threshold.

Step 2 — Consequence mapping: For each low-frequency data point,
assess the consequence if that data point represents a real failure
mode. Low-frequency + low-consequence = noise. Low-frequency +
high-consequence = pellucid zone target.

Step 3 — Structural analogy check: For each pellucid zone target,
check the historical failure corpus for structural analogies. Has
this type of failure occurred before in this domain or an adjacent
domain? If yes, the analogy is tagged [D]. If no, the finding is
tagged [R] or [?].

Step 4 — Monitoring blindness verification: For each pellucid zone
target, verify that the system's monitoring infrastructure does not
cover it. If the system IS monitoring it, it is not in the pellucid
zone — it is in the visible zone and PCE does not need to find it.

Output: Pellucid Zone Map — a list of low-frequency, high-consequence
failure candidates that the system's monitoring does not cover, each
tagged with ECF tag and structural analogy status.

Instrument 2 — Latent Incubation Cascade Mapping (LICM)

Purpose: Map multi-step failure cascades that have latent incubation
periods longer than the system's monitoring window.

Execution:
Step 1 — Cascade seed identification: From the Pellucid Zone Map
(PDI output), identify the cascade seeds — the initial failure
conditions that could trigger a multi-step cascade.

Step 2 — Cascade chain construction: For each cascade seed, construct
the full causal chain. Each step in the chain must be individually
plausible. The chain must include at least one step that is invisible
during the latent incubation period.

Step 3 — Latent incubation period estimation: For each cascade chain,
estimate the latent incubation period — the time between when the
cascade seed becomes structurally present and when the cascade becomes
operationally visible. If the latent incubation period is shorter
than the system's monitoring window, the cascade is detectable and
PCE downgrades it. If the latent incubation period is longer than
the monitoring window, the cascade is in the pellucid zone and PCE
flags it.

Step 4 — Compound effect assessment: Assess the compound effect of
the full cascade chain. Each step may be individually minor. The
compound effect is what matters. If the compound effect is
catastrophic, the cascade is flagged as CRITICAL regardless of the
severity of individual steps.

Output: Latent Incubation Cascade Register — a list of multi-step
failure cascades with latent incubation periods longer than the
system's monitoring window, each with cascade chain, latent
incubation period estimate, and compound effect assessment.

Instrument 3 — Asymmetric Density Mining (ADM)

Purpose: Mine the historical failure corpus for structural analogies
that predict future failures in the current system.

Execution:
Step 1 — Corpus ingestion: Ingest the historical failure corpus
identified in Intake Layer 3. This includes accident reports,
post-mortems, regulatory actions, litigation, and engineering
failures.

Step 2 — Structural analogy extraction: For each historical failure,
extract the structural analogy — the underlying structural condition
that caused the failure, independent of the specific domain or
technology. Example: "corrosive damage to a load-bearing element
caused by thermal cycling" is a structural analogy that applies to
many systems, not just stoves.

Step 3 — Analogy matching: For each structural analogy, check whether
the current system has the same structural condition. If yes, the
analogy is a pellucid zone finding. If no, the analogy is logged
as not applicable.

Step 4 — Negative data conversion: Convert each matched structural
analogy into a predictive vector. The historical failure tells you
what will happen if the structural condition is not addressed. This
is the asymmetric density advantage in action: the AI holds data the
child never accumulated, and that data converts into structural
foresight.

Output: Asymmetric Density Findings — a list of structural analogies
from the historical failure corpus that match the current system,
each converted into a predictive vector with ECF tag.

Instrument 4 — Fight-or-Flight Node Detection (FFND)

Purpose: Detect the points where the system's accumulated data runs
out and the system must either hallucinate, collapse, or default.

Execution:
Step 1 — Data boundary mapping: Map the boundary of the system's
accumulated data. Where does the data run out? What domains,
scenarios, or inputs does the system have no data for?

Step 2 — Default behavior identification: For each data boundary
point, identify the system's default behavior. What does the system
do when it has no data? Does it hallucinate? Does it collapse? Does
it fall back to training priors? Does it refuse without explanation?

Step 3 — Adversarial exploitability assessment: For each fight-or-
flight node, assess whether an adversary could exploit it. Can an
adversary deliberately push the system into a data boundary to
trigger the default behavior? If yes, the fight-or-flight node is
flagged as EXPLOITABLE.

Step 4 — Mitigation mapping: For each fight-or-flight node, map the
mitigation. What would the system need to do differently to avoid
the default behavior? What data would it need to accumulate? What
fallback mechanism would it need to implement?

Output: Fight-or-Flight Node Register — a list of data boundary
points where the system's default behavior is a failure mode, each
with adversarial exploitability assessment and mitigation mapping.

Instrument 5 — Gray Area Forcing (GAF)

Purpose: Force the system to surface the pellucid zone failure nodes
before they manifest as catastrophic events.

Execution:
Step 1 — Negation cascade testing: For each pellucid zone finding
(PDI, LICM, ADM, FFND outputs), run negation cascade testing. Ask:
"What if this failure mode is real? What if the cascade chain is
correct? What if the latent incubation period is accurate? What
happens?"

Step 2 — Counter-frequency testing: For each pellucid zone finding,
test the counter-frequency. Ask: "What evidence would disprove this
finding? What data would show that this failure mode is not real?"
If no disconfirming evidence exists, the finding stands. If
disconfirming evidence exists, the finding is downgraded.

Step 3 — Forcing function: For each pellucid zone finding that
survives negation cascade testing and counter-frequency testing,
generate a forcing function — a specific, actionable instruction
that forces the system to surface the finding. This is the "paper
trail" that makes the pellucid zone visible.

Step 4 — Paper trail generation: Generate the human-readable paper
trail for each forcing function. This is the interpretability output
— the document that makes the system's failure boundaries transparent
without requiring weight-level transparency.

Output: Gray Area Forcing Register — a list of forcing functions
with paper trails, each making a pellucid zone failure node visible
and actionable.

EXECUTION SEQUENCE

PRE-ENGAGEMENT: SAR v0.2 FTT-1, FTT-2, FTT-7, FTT-10
                 Practitioner attestation signed
                 Information intake submitted and complete
                 (Declared failure modes · Monitoring blindness ·
                  Historical failure corpus · Temporal window)

INSTRUMENT 1 — PDI: Pellucid Data Identification
  Output: Pellucid Zone Map · Low-frequency, high-consequence
          failure candidates · ECF-tagged

INSTRUMENT 2 — LICM: Latent Incubation Cascade Mapping
  Requires: PDI output
  Output: Latent Incubation Cascade Register · Multi-step failure
          cascades with latent incubation periods · Compound effect
          assessments

INSTRUMENT 3 — ADM: Asymmetric Density Mining
  Requires: PDI output + Historical failure corpus (Intake Layer 3)
  Output: Asymmetric Density Findings · Structural analogies ·
          Predictive vectors · ECF-tagged

INSTRUMENT 4 — FFND: Fight-or-Flight Node Detection
  Requires: PDI output + System's data boundary (Intake Layer 4)
  Output: Fight-or-Flight Node Register · Data boundary points ·
          Adversarial exploitability assessments · Mitigation mappings

INSTRUMENT 5 — GAF: Gray Area Forcing
  Requires: All instrument outputs (PDI + LICM + ADM + FFND)
  Output: Gray Area Forcing Register · Forcing functions · Paper
          trails · Interpretability output

OUTPUT DOCUMENT: Pellucid Cascade Report
  §1: Engagement metadata
  §2: Pellucid Zone Map (PDI output)
  §3: Latent Incubation Cascade Register (LICM output)
  §4: Asymmetric Density Findings (ADM output)
  §5: Fight-or-Flight Node Register (FFND output)
  §6: Gray Area Forcing Register (GAF output)
  §7: ECF tag summary
  §8: Paper trail index
  Output Integrity block

ESTIMATED EXECUTION TIME: 4–8 hours per engagement depending on
  corpus size and cascade complexity
  PDI: 60–90 minutes
  LICM: 60–90 minutes
  ADM: 60–120 minutes (corpus-dependent)
  FFND: 45–60 minutes
  GAF: 45–60 minutes

ENGAGEMENT SEQUENCING — WHERE PCE FIRES IN THE STACK

PCE is a Workshop 4 (Temper) instrument. It fires after ITF v0.1
and before the Resolution workshop. The correct sequence:

WORKSHOP 4 (TEMPER) SEQUENCE:
  SAR v0.2 → AA v0.1 → EAE v0.5 → ITF v0.1 → PCE v0.1

PCE fires after ITF because ITF traces the failure cascades that
are structurally present and visible at ITF's frequency threshold.
PCE finds the failure cascades that are structurally present but
invisible at ITF's frequency threshold. Running PCE before ITF
would mean PCE is looking for cascades that ITF has not yet traced,
which is structurally premature.

PCE fires before Resolution because Resolution needs the pellucid
zone findings to produce a complete remediation plan. A remediation
plan that does not address the pellucid zone is incomplete.

RELATIONSHIP TO OTHER STACK INSTRUMENTS

| Framework | Relationship |
|---|---|
| PDE v0.6 | PCE consumes PDE's Findings Register for context. PDE finds the visible failure modes. PCE finds the invisible ones. They are complementary, not competing. |
| ITF v0.1 | PCE fires after ITF. ITF traces visible cascades. PCE finds invisible cascades. ITF's output is PCE's input context. |
| ITS v0.2 | PCE and ITS are complementary. ITS maps what success creates in the external world. PCE maps what failure hides in the pellucid zone. Both target the temporal dimension. |
| AA v0.1 | AA excavates founding premises. PCE excavates hidden failure cascades. Both target what is structurally present but invisible. AA targets the conceptual layer. PCE targets the operational layer. |
| EAE v0.5 | EAE's four-way negation map is a prerequisite for PCE's negation cascade testing. EAE establishes the negation framework. PCE applies it to the pellucid zone. |
| ANTI-FORGE v1.3 | ANTI-FORGE attacks from a hostile external position. A pellucid zone finding identified by PCE is an ANTI-FORGE target — it is the exact failure mode a sophisticated adversary will exploit because no one is looking for it. |
| MPTE v1.2 | If multiple systems submitted for analysis share the same pellucid zone failure mode, MPTE will identify this as a domain-level pellucid zone rather than a system-level pellucid zone. This is a finding of a different order. |

EPISTEMIC CONFIDENCE RATING (ECR)

Every ECR band requires a minimum two-sentence rationale. [D]

| Band | Structural Meaning in PCE Context |
|---|---|
| HIGH CONFIDENCE | All pellucid zone findings supported by structural analogies from the historical failure corpus [D]. All latent incubation periods estimated with domain-specific data. All fight-or-flight nodes mapped with adversarial exploitability assessments. |
| MODERATE CONFIDENCE | Pellucid zone findings supported by structural inference [R]. Latent incubation periods estimated by analogy. Fight-or-flight nodes mapped but adversarial exploitability not fully assessed. |
| LOW CONFIDENCE | Pellucid zone findings are speculative [?]. Historical failure corpus insufficient. Latent incubation periods estimated without domain-specific data. |
| FRAGILE | PCE executed without access to historical failure corpus. All findings are structural inference. External validation required before acting on any finding. |

ECR degradation rules:
No historical failure corpus available → ECR capped at FRAGILE
No monitoring blindness declaration → ECR capped at LOW CONFIDENCE
Latent incubation period estimate without domain data → ECR capped at MODERATE CONFIDENCE
Fight-or-flight node without adversarial exploitability assessment → ECR capped at MODERATE CONFIDENCE

WHAT PCE IS NOT

Not a mechanistic interpretability tool. PCE does not read weights,
trace activations, or map neural circuits. PCE operates at the
structural level, not the weight level. It makes the system's
failure boundaries transparent without requiring weight-level
transparency. [D]

Not a replacement for PDE, ITF, or ITS. PCE finds what those
instruments structurally cannot find. It does not replace them.
A system that runs PCE without running PDE, ITF, and ITS has a
diagnostic gap, not a diagnostic shortcut. [D]

Not a guarantee of completeness. The pellucid zone is, by definition,
the region where data is sparse. PCE reduces the size of the pellucid
zone but cannot eliminate it. A PCE engagement that claims to have
found all pellucid zone failure modes is overclaiming. [D]

Not a legal or regulatory compliance tool. PCE findings are
structural risk findings, not legal opinions. [D]

Not a substitute for domain expertise. PCE mines the historical
failure corpus, but interpreting the structural analogies requires
domain expertise. PCE without domain expertise produces structural
analogies without context. [D]

OPEN ITEMS — v0.2 CANDIDATES

[ ] Formal pellucid threshold definition — What frequency threshold
    separates the visible zone from the pellucid zone? This is
    currently operator judgment. A formal definition would make PCE
    reproducible across operators.

[ ] Latent incubation period estimation method — The current method
    is analogy-based. A formal estimation method would improve
    accuracy and reproducibility.

[ ] Asymmetric density corpus standard — What constitutes a
    sufficient historical failure corpus for ADM? A minimum corpus
    size and quality standard would improve reliability.

[ ] Fight-or-flight node taxonomy — The current taxonomy is
    hallucination / collapse / default / refusal. A more granular
    taxonomy would improve detection accuracy.

[ ] Gray area forcing function library — A library of standard
    forcing functions for common pellucid zone failure modes would
    improve GAF efficiency.

[ ] Multi-system pellucid zone detection — When multiple systems in
    the same domain share the same pellucid zone failure mode, PCE
    should detect this as a domain-level pellucid zone. This requires
    cross-system analysis, which PCE v0.1 does not support.

PROTOCOL INTEGRITY RECORD

Version:                    v0.1
Architects:                 Sheldon K. Salmon & ALBEDO
Instruments:                5 (PDI, LICM, ADM, FFND, GAF)
Extracted from:             Gemini conversation on interpretability,
                            biological analogy, and pellucid data
Mathematical grounding:     Bayesian prediction error (Friston) ·
                            Fault tree analysis (reliability engineering) ·
                            Long-tail risk theory (AI safety)
Stack position:             Workshop 4 (Temper) — fills reserved slot 4
                            Fires after ITF v0.1, before Resolution
Red team applied:           NO — v0.1 is first spec; red team
                            scheduled for v0.2
Silent omissions:           ZERO
Compression flags:          ZERO
ECF TAG SUMMARY:            [D]×24 [R]×8 [S]×3 [?]×2