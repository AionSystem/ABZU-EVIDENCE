---
title: "Testing Framework: origins, unified taxonomy, and Python spec"
doc_type: framework
scope: repo
status: draft
version: 0.5
updated: 2026-12-14
tags: [testing, taxonomy, spec, psychometrics, software-testing, ai-evaluation, documents]
related: [testing-framework-v0.4.md]
---
<!-- front-matter fields follow the abzu-evidence README convention; the doc_type value is a guess, confirm it -->

# Testing Framework v0.5: Origins, Unified Taxonomy, and Python Spec

**Status:** Draft. v0.2 added software testing, a red team, and axes from standards. v0.3 added a second research pass (axes 19-32). v0.4 adds a reading pass over ROoST and two AI-measurement papers: 15 further candidate axes (Section 5.4), red-team findings R29-R40 (Section 6.5), an `AI_SYSTEM` subject kind, and matching fields and rules in the Python spec. **Reading limits are stated in Section 5.4.** v0.5 (a new file; v0.4 is frozen as `testing-framework-v0.4.md`) applies findings from the abzu-evidence README (Section 10): three-state validation results, taxonomy pinning, a DOCUMENT rule set, and a proposed core/optional split (Section 5.5).
**Convention:** every claim is tagged **[S]** sourced (see Section 9), **[K]** from general knowledge, not yet source-checked, or **[P]** proposed by this framework (an analogy or design choice, not a finding).

---

## 1. Core Idea

A test is not one thing. Every test sits at a position on several **independent axes** at once, so the taxonomy is a **faceted classification, not a tree**. A single exam can be summative, criterion-referenced, constructed-response, and measuring achievement at the same time. A single software test can be a system-level, dynamic, black-box, regression test of performance efficiency.

**Unifying definition [P]:** a test applies an *instrument* to a *subject under test* in order to compare an observed behavior against a *reference*, so that a *decision* can be made.

| Slot | Assessment (people) | Software |
|---|---|---|
| Subject under test | Person | Component, system, system of systems |
| Instrument | Items, tasks | Test cases, scripts, tools |
| Reference | Standard, norm group, own earlier result | Spec/oracle, peers or benchmark, earlier build |
| Decision | Pass, place, certify, teach | Release, fix, accept, reject |

Design rule: classify a test by giving it **one value on every applicable axis**. A missing value means the test is under-specified.

---

## 2. Origins

### 2.1 Assessment of people
| Era | Development | Taxonomy relevance | Tag |
|---|---|---|---|
| ~2nd c. BCE, Han China | Officials recommended and examined for textual knowledge | Selection/placement purpose | [K] |
| 605-606 CE, Sui dynasty | Imperial examination (keju) formalized; abolished 1905 | First large-scale summative, high-stakes, constructed-response system | [K] |
| Medieval Europe | Oral disputations at universities | Performance-based, oral | [K] |
| 1792, Cambridge | Farish credited with numeric marking of written exams | Move from judgment to scoring | [K] |
| 1845, Boston | Horace Mann moves to written school exams | Standardized written testing at scale | [K] |
| 1884-1890 | Galton's anthropometric lab; Cattell coins "mental tests" | Individual-differences measurement | [K] |
| 1905 | Binet-Simon scale | Intelligence testing; diagnostic/placement purpose | [K] |
| 1914 | Kelly's multiple-choice Kansas Silent Reading Test | Selected-response, machine-scorable | [K] |
| 1916-1917 | Stanford-Binet; Army Alpha/Beta; Woodworth Personal Data Sheet | Mass norm-referenced testing; first personality inventory | [K] |
| 1921-1943 | Rorschach, SAT (1926), Likert (1932), MMPI (1943) | Projective, aptitude, self-report instruments | [K] |
| 1956-1967 | Bloom (1956); Rasch (1960); Glaser, criterion-referenced (1963); Scriven, formative/summative (1967) | Source of most of the vocabulary in Axes 1-3 | [K] |
| 1952 onward | Item Response Theory | Adaptive testing, modern scoring | [K] |
| 1952 onward | Joint technical recommendations, later the *Standards for Educational and Psychological Testing* (2014 edition current at last check; a revision committee was reported formed in 2024) | Formal validity, reliability, fairness norms | [S] edition and 2014 content; [K] 1952 lineage |

### 2.2 Software testing
| Era | Development | Tag |
|---|---|---|
| 1950s-1970s | Testing as debugging, then as demonstrating correctness | [K] |
| 1979 | Myers' *Art of Software Testing* reframes testing as *finding* defects | [K] |
| 1990s | V-model, test levels, ISEB/ISTQB certification lineage (ISEB v2.0 in the syllabus revision history is dated 1999) | [S] dates in syllabus history; [K] V-model attribution |
| 2004 to 2024 | SWEBOK testing knowledge area (2004, V3, V4.0) | [S] |
| 2011, then 2023 | ISO/IEC 25010 product quality model; 2011 edition withdrawn, 2023 edition published | [S] |

### 2.3 AI systems as test subjects
| Era | Development | Tag |
|---|---|---|
| 1955 | Cronbach and Meehl, "Construct validity in psychological tests" (cited as the source of construct validity) | [S] via citation |
| 1964 | Evans builds a heuristic program that solves parts of intelligence tests | [S] |
| 1973 | Newell: AI systems designed for cognitive tests | [S] |
| 2003 | Bringsjord and Schimanski articulate "psychometric AI"; Mislevy et al. publish Evidence-Centered Design | [S] |
| 2023-2026 | LLM psychometrics emerges (personality, values, morality, cognition); benchmark-validity critiques; dispositional measurement proposals | [S] |

**Shift worth noting [S]:** SWEBOK states that the view of testing has moved from only finding defects to a more constructive view, and distinguishes testing for defect discovery from testing to demonstrate conformance. That mirrors the assessment shift from sorting people (norm-referenced) to checking mastery (criterion-referenced) [P parallel].

**Pattern across both timelines [P]:** each step solved a failure of the step before. Oral exams were not comparable, so written ones followed; written exams were slow to score, so multiple-choice followed; manual checking could not keep up with change, so regression suites followed.

---

## 3. Original Five Axes (assessment)

1. **Purpose and timing:** diagnostic, formative, summative, placement.
2. **Scoring and interpretation:** criterion-referenced, norm-referenced, ipsative.
3. **Cognitive complexity (Revised Bloom, process dimension):** remember, understand, apply, analyze, evaluate, create.
4. **Question format:** selected-response, constructed-response, performance-based.
5. **Psychological and ability domain:** achievement, aptitude, intelligence, personality and behavioral.

---

## 4. Software Testing Axes (as found in standards)

| Axis | Values | Source |
|---|---|---|
| **Test level / target** | ISTQB v4: component, component integration, system, system integration, acceptance. SWEBOK V4.0: unit, integration, system, acceptance | [S] |
| **Test type (what quality is examined)** | ISTQB v4 names four types: functional, non-functional, and (per earlier syllabi) structural/white-box and change-related (re-test, regression). ISTQB states types can be performed at every level | [S] list from earlier syllabi and v4 page; confirm the exact v4 four |
| **Technique basis** | Black-box (specification-based), white-box (structure-based), experience-based | [S] |
| **Static vs dynamic** | Static: reviews, static analysis. Dynamic: executing the software | [S] |
| **Objective** | SWEBOK lists objectives such as conformance and compliance (the list was truncated in what was retrieved); defect discovery vs demonstrating conformance | [S] partial |
| **Quality characteristic** | ISO/IEC 25010:2023, nine: functional suitability, performance efficiency, compatibility, interaction capability (was usability), reliability, security, maintainability, flexibility (was portability), safety | [S] via a secondary summary; verify against the standard |
| **Oracle** | The pass/fail decision source. SWEBOK names "the oracle problem" as a core issue | [S] |
| **Off-line vs online** | SWEBOK V4.0 lists "off-line vs online testing" among key issues | [S] (table of contents only) |

---

## 5. Unified Axes (v0.2 proposal)

Axes marked **new** came from the research. "Applies to" shows whether the axis is for people, software, or both.

| # | Axis | Applies to | Origin |
|---|---|---|---|
| 1 | Subject under test: person, software, system, document | Both | **new** [P]. "Document" is included because ISTQB treats reviews as a static technique, so a document review is a test of a document |
| 2 | Purpose / objective | Both | Original Axis 1 plus software objectives (conformance, compliance, defect discovery, regression, acceptance) |
| 3 | Reference interpretation: criterion, norm, self-baseline | Both | Original Axis 2. Software analogy [P]: spec oracle ~ criterion; benchmark or peer comparison ~ norm; golden-master or previous-build comparison ~ ipsative |
| 4 | Oracle kind | Software | **new** [S]. Specified, baseline, peer/differential, property-based, human judgment, implicit (crash) |
| 5 | Scope / level | Software (people: not applicable) | **new** [S] |
| 6 | Cognitive depth (Bloom process x knowledge) | People | Original Axis 3, plus the Knowledge Dimension [K] |
| 7 | Response format | People | Original Axis 4 |
| 8 | Technique basis | Software | **new** [S] |
| 9 | Execution: static vs dynamic | Both | **new** [S] |
| 10 | Construct (people) or quality characteristic (software) | Both | Original Axis 5; ISO 25010 for software |
| 11 | Change relation: none, confirmation (re-test), regression, maintenance | Software | **new** [S] |
| 12 | Stakes: low, medium, high | Both | **new** [P] |
| 13 | Delivery / administration: oral, paper, computer, adaptive, automated, manually observed | Both | **new** [P] |
| 14 | Standardization: standardized vs ad hoc | Both | **new** [P] |
| 15 | Use of results: selection, certification, accountability, diagnosis, release decision, research | Both | **new**. The 2014 Standards organize part of their applications section by use (workplace testing and credentialing, educational testing, program evaluation and policy) [S]; SWEBOK lists "assessment and certification" [S] |
| 16 | Independence of tester | Both | **new** [S]: ISTQB covers "test organization and independence" |
| 17 | Detection approach: preclude, detect, mitigate | Software assurance tools | **new** [S]: NIST SAMATE taxonomy of assurance tools. Scope is tools, so use cautiously |
| 18 | Test-quality evidence (validity, reliability, fairness) | Both | **new** [S]: the three foundations of the 2014 Standards, with fairness raised to equal standing with validity and reliability |

### 5.1 Validity evidence sub-axis [S]
The 2014 Standards group validity evidence into five sources: test content, response processes, internal structure, relations to other variables, and consequences of testing. (Retrieved sources displayed content, response processes, relations to other variables, and consequences; internal structure is from general knowledge [K].)

### 5.2 Software analogue of test-quality evidence [P]
Software has no direct counterpart in the sources found. Candidates: coverage or other adequacy criterion (SWEBOK discusses adequacy criteria [S] and warns that meeting a coverage number is a means, not the objective [S]), flakiness rate, mutation score [K], and testability (listed as a key issue in SWEBOK V4.0 [S]).


### 5.3 Research pass 2: further candidate axes (19-32)

Evidence grade: **A** = standard or body of knowledge; **B** = peer-reviewed paper, preprint, or established practitioner model; **C** = course notes or study aids only (the concept is standard psychometrics, but the sources I retrieved are weak; confirm in a textbook).

| # | Axis | Values | Applies to | Grade | Source note |
|---|---|---|---|---|---|
| 19 | Pace | speed, power, mixed | People | C | Speed tests are timed and measure how much is completed; power tests give enough time to attempt every item. Most real tests mix both |
| 20 | Administration size | individual, group | People | C | One-on-one allows observation of behavior; group is efficient for screening |
| 21 | Language load | verbal, non-verbal | People | C | Non-verbal tests minimize language use |
| 22 | Response structure | structured (objective), unstructured (projective) | People | C | Projective tests use qualitative methods |
| 23 | Scorer | human, rule-based, model-based (LLM-as-judge), mixed | Both | B | 2014 Standards revision addressed automated test development, scoring, and reporting [AERA briefing]; AI evaluation splits into automatic vs human evaluation |
| 24 | Behavior target | maximum performance (capability), typical performance (propensity) | Both | B | Standard psychometric split; AI evaluation uses the parallel capability vs propensity. Upgrades finding R5 from general knowledge to sourced |
| 25 | Design coupling | scripted, exploratory, mixed | Software | B | Bach: exploratory testing is simultaneous test design, execution and learning, and is structured when chartered |
| 26 | Coverage model | what is counted: requirements, equivalence partitions, boundaries, states, branches, product elements | Software | A | 29119-4 has a test-coverage-measurement clause per technique family; HTSM models coverage through product elements |
| 27 | Environment fidelity | model-in-loop, software-in-loop, processor-in-loop, hardware-in-loop, vehicle/system-in-loop, closed field, real world | Software, systems | B | X-in-the-loop sequence in autonomous-vehicle V&V literature; closed-field and real-world trials sit at the top |
| 28 | Environment validity | evidence that the test environment predicts reality (sim-to-real gap) | Software, systems | B | Simulation model itself needs verification and validation; consistency between virtual and real results is studied directly |
| 29 | Stance | cooperative (checks intended behavior), adversarial (limit-seeking); with a stated threat model | Both | B | Red-teaming defined as limit-seeking and proactive; every red-team benchmark fixes a threat model. NIST ARIA tiers: model testing, red teaming, field testing |
| 30 | Subject boundary | what is inside the thing tested (model alone vs system with prompts, filters, tools, and human evaluators; component vs assembled system) | Both | B | Benchmark scores often mix layers without saying which subject was measured |
| 31 | Project context | mission, resources, constraints, schedule | Software | B | HTSM "project environment." Describes the test effort more than the test itself, so keep it separate from the instrument axes |
| 32 | Case derivation | manual, algorithmic (random, combinatorial, metamorphic), AI-assisted | Software | A/B | 29119-4 lists random, combinatorial, and metamorphic techniques; AI-assisted test generation appears in recent literature |

**Not added, with reason:** "scripted vs automated" overlaps with Delivery (axis 13). "Test adaptation across cultures/languages" (ITC guidelines) is better treated as a fairness-evidence sub-item than an axis [P].

### 5.4 Research pass 3: axes found by reading ROoST and two AI-measurement papers (33-47)

**What I read, and what I could not.**
- **Read in full:** Ye et al., *Large language model psychometrics: a systematic review* (arXiv 2505.08245v3, March 2026) and Voudouris et al., *Measuring what AI systems might do* (arXiv 2603.00063, February 2026).
- **ROoST: not read in full.** The journal text (Applied Ontology 12(1), 2017) and the ACM page were blocked. I read the UFES/NEMO ontology page for ROoST, the SEKE 2017 paper excerpt, ResearchGate abstracts and snippets, and two later papers that evaluate it. Treat my ROoST findings as **secondary-source** findings.
- **Not read this pass:** the Stanford AIMS red-teaming chapter and arXiv 2506.14640 (only excerpts from earlier searches).

| # | Axis | Values | Applies to | Grade | Source note |
|---|---|---|---|---|---|
| 33 | Measurement stance | task-oriented (representativist), construct-oriented (causal), dispositional (response of behavior to context) | Both | B | Ye et al. contrast psychometrics (construct-oriented, causal) with AI benchmarks (task-oriented); Voudouris et al. argue for dispositional measurement |
| 34 | Item source | established inventory, custom-curated, synthetic (AI-generated) | Both | B | Ye et al. Section 5.2 |
| 35 | Result form | aggregate average, worst-case, response function across contexts | Both | B | Benchmarks report averages, red-teaming reports worst cases, dispositional measurement maps a response function |
| 36 | Manipulated context factor | task demand, incentive, other (modality, deliberation time, tools, ambiguity) | Both | B | Capabilities vary with demand; propensities vary with incentives |
| 37 | Difficulty source | a priori (operationalized independently of results), empirical (inferred from performance) | Both | B | Empirical difficulty from the same systems being measured is circular |
| 38 | Elicitation condition | standard, role-play/persona, performance-enhancing, perturbed (rephrasing, option order, language) | Both | B | Ye et al. Section 5.3. People analog: administration conditions and accommodations [P] |
| 39 | Determinism | deterministic, stochastic (sampling; repeated trials needed) | Software, AI | B | Ye et al. Section 5.5. Software analog: flaky tests [P] |
| 40 | Exposure / contamination | subject has or has not seen the items | Both | B | Data contamination in AI [S]. People analog: item exposure and cheating [P] |
| 41 | Reliability forms (a set) | test-retest, parallel forms, inter-rater, internal consistency, option-position robustness, adversarial robustness | Both | B | Ye et al. Section 6.1 cites a benchmark with five forms; refines axis 18 |
| 42 | Reliability unit | single subject, population of responses from one subject | AI | B | Ye et al. describe both readings of "reliability" for an LLM |
| 43 | Testability regime | directly testable, ethically prohibited (extrapolate from safe regimes), beyond human judgment | Both | B | Voudouris et al. Section 3 and 5.4 |
| 44 | AI role | subject, scorer (judge), item generator, none | AI-related | B | Ye et al. scope statement separates LLM as subject from LLM as tool; scoring and item generation are distinct uses |
| 45 | Subject level | base model, deployed system, interactive loop with users, full product stack (software analog: component vs assembled system) | AI, software | B | Voudouris et al. Section 5.1. Refines axis 30 |
| 46 | Technique type (ROoST) | black-box, white-box, defect-based, model-based | Software | B | ROoST technique sub-ontology; differs from ISO/ISTQB's specification/structure/experience triple |
| 47 | Test-environment resources (ROoST) | hardware, software, human resources | Software | B | ROoST environment sub-ontology. **Different meaning** from axis 27 (fidelity); keep both |

**ROoST in short [S, secondary]:** four sub-ontologies: testing process and activities (test planning, case design, coding, execution, result analysis), testing artifacts, techniques for test case design, and testing environment. It is process-centered and built for knowledge management. It has test levels (unit, integration, system) and links technique types to levels. It has nothing on people-testing, interpretation, stakes, or validity evidence. A later paper (TestTDO) ranked ROoST highest among the ontologies it assessed on ontological quality, at 79.54%, below that paper's satisfactory band, and noted gaps in non-functional requirements and test-environment requirements [S, single paper].

### 5.5 Core vs optional axes (proposed, v0.5)

A spec must give a value for every **core** axis. Optional axes are filled when they apply, and an applicable optional axis left empty is reported as `NOT_ASSESSED`, never as clean.

| Core axis | Spec field(s) |
|---|---|
| Subject under test | `subject` |
| Purpose | `purpose` |
| Reference interpretation | `interpretation` (plus its reference field) |
| Construct or quality | `construct` or `quality` (documents: `document_qualities`) |
| Execution | `execution` |
| Stakes | `stakes` |
| Use of results | `use` |
| Test-quality evidence | `validity_evidence`, `reliability_*`, `fairness_evidence`, `detection_power_evidence` |

Everything else (axes 5-47 outside this table) is optional. Renumbering the axes under one scheme, and writing a definition and decision rule for each, is still pending and is planned to come from a single data file (Section 8).

---

## 6. Red Team: Findings

Severity: **High** = breaks the model; **Medium** = misleads; **Low** = polish.

### 6.1 Against the original five axes
| # | Finding | Sev |
|---|---|---|
| R1 | Axes read as a menu, not as independent facets. Needs the "one value per axis" rule | High |
| R2 | Bloom classifies **items**, not tests. Model per item, report a distribution | High |
| R3 | Revised Bloom's second dimension (factual, conceptual, procedural, metacognitive) is missing [K] | Medium |
| R4 | "Ipsative" has two meanings: self-comparison over time, and forced-choice personality formats [K]. Name both | Medium |
| R5 | Axis 5 mixes maximum-performance constructs (achievement, aptitude, IQ) with typical-behavior constructs (personality) [K] | Medium |
| R6 | Test-quality evidence (validity, reliability, fairness) is absent, yet the 2014 Standards treat them as the foundations [S] | High |
| R7 | Missing test kinds: dynamic assessment, self/peer assessment, adaptive testing, projective tests [K] | Low |

### 6.2 Against v0.1 of this framework
| # | Finding | Sev |
|---|---|---|
| R8 | Scoped to people only. Software, the second half of the word "test," was out | High |
| R9 | `AssessmentSpec` hard-coded Bloom and response format as required item fields, which are meaningless for software tests | High |
| R10 | Dates in the origins timeline are mostly unverified [K]. They must not be cited as findings | Medium |
| R11 | Validation used `evidence: dict[str, str]` with free keys. Typos silently pass | Medium |

### 6.3 Against the unified model
| # | Finding | Sev |
|---|---|---|
| R12 | The ipsative <-> baseline-regression parallel is an analogy [P]. Pushing it too far could hide differences: a regression oracle is often exact-match, while ipsative scoring is a growth measure | Medium |
| R13 | Bloom has no direct software counterpart. Do not force one. Use scope/level instead | Medium |
| R14 | "Test type" in ISTQB mixes two things: quality focus (functional vs non-functional) and structure/change focus. ISO 25010 is a cleaner base for the quality axis [P] | Medium |
| R15 | Several new axes (stakes, delivery, standardization) are [P]: reasonable, but no source found that defines them as taxonomy axes | Medium |
| R16 | Claiming novelty is risky. A 2025 survey states that SWEBOK offers no coherent taxonomy and that no overarching ontology besides SWEBOK has been proposed, apart from taxonomies for specific areas [S]. In four searches I found no unified people-plus-software test taxonomy, but absence of results is not proof of absence | High |
| R17 | Source quality: several ISTQB hits were third-party copies (Scribd, SlideShare). Use the official syllabus for any final claim | Medium |


### 6.4 Research pass 2: new findings
| # | Finding | Sev |
|---|---|---|
| R18 | `OracleKind.SPECIFIED` implies a trustworthy oracle. Bach states that all oracles are heuristic, relying on models of the product and its context. Add an oracle-fallibility note and consider a consistency-heuristics list (Bolton's FEW HICCUPPS is a published example) [S, practitioner] | Medium |
| R19 | The technique axis is not mutually exclusive. 29119-4 states that, in practice, some specification-, structure- and experience-based techniques can be used interchangeably. Treat technique basis as a set, not a single value | Medium |
| R20 | No subject boundary. A benchmark or red-team score can mix model, system prompt, filters, tools, and evaluator behavior. Without a boundary field, "what was tested" is undefined [S] | High |
| R21 | No test-environment validity. A simulation-based test is only as good as the simulator's agreement with reality. The spec had no field for evidence of that [S] | High |
| R22 | Adversarial tests lack a threat model field. A red-team result is meaningless without stating which harms and attacks were instrumented [S] | High |
| R23 | The ISO/IEC/IEEE 29119 standard is contested. Wikipedia reports that in 2014 some testers and organizations called for ISO to rescind it. Do not treat it as neutral ground truth; cite it as one convention [S, secondary] | Medium |
| R24 | Evidence grade for people-axes 19-22 is weak. The four psychometric classification axes are well known, but my retrieved sources were flashcards, study notes, and blog posts. Confirm in a textbook before publishing | Medium |
| R25 | Prior art is closer than I said in R16. AI-evaluation papers already import psychometric concepts (construct validity, reliability, content and ecological validity, evidence-centered benchmark design) and one chapter frames red-teaming as an instrument with item calibration. A people-plus-AI bridge exists; I still found no taxonomy that spans people, software and AI, but the novelty claim must be limited to that | High |
| R26 | A software-testing ontology exists (ROoST, the Reference Ontology on Software Testing; also SEON for software engineering). A 2025 survey says existing ontologies are limited in coverage or reuse. Read ROoST before claiming a gap [S] | Medium |
| R27 | A hierarchical validity taxonomy exists (Frontiers in Psychology, 2018: operational, measurable, realizable, useful levels). It competes with the five-source model for the validity sub-axis. Single paper; treat as an alternative, not a replacement [S] | Low |
| R28 | Axis count is growing fast (32). A 32-axis model risks being unusable. Split into **core** axes (required on every spec) and **optional** axes (filled when relevant). Proposed core: subject, purpose, interpretation, construct/quality, execution, stakes, use, evidence [P] | High |

### 6.5 Research pass 3: new findings
| # | Finding | Sev |
|---|---|---|
| R29 | ROoST is process-centered, so it is not a rival taxonomy of test kinds. Overlap is limited to levels, technique types, and environment resources. This weakens R26 (as a "gap" argument) and shows my axes 5, 8, 10 are not new relative to it. Based on secondary sources only | Medium |
| R30 | Two incompatible technique classifications exist: ISO/ISTQB (specification, structure, experience) vs ROoST (black-box, white-box, defect-based, model-based). The spec's `Technique` enum now has both sets of values and the field is a set | Medium |
| R31 | "Environment" means two things: ROoST uses it for test resources; my axis 27 uses it for fidelity to reality. Without separate names, specs will conflate them | Medium |
| R32 | Construct equivalence is unresolved. Applying one construct list to people and AI assumes a construct means the same thing for both. Ye et al. flag this explicitly. The same review states that MBTI lacks robust psychometric validity; do not list it as a valid instrument | High |
| R33 | Norm-referenced and IRT-based scores are population-dependent. A system's estimated ability shifts when other systems are added or removed, a risk with small, correlated populations. Voudouris et al. say a system's disposition should not depend on its comparison class | Medium |
| R34 | Difficulty can be circular. If difficulty is inferred from the performance of the systems being measured, the latent variables only summarize that data. The spec now records `difficulty_source` | Medium |
| R35 | Base rates of weak validity are high in AI benchmarks. Voudouris et al. cite a review of 445 LLM benchmarks: nearly half target contested or undefined phenomena, over a quarter use convenience sampling, fewer than one in six use statistical tests. Second-hand citation; supports requiring a construct definition [S, secondary] | Medium |
| R36 | `reliability_evidence` was one string. Reliability is a set of forms (axis 41), and for stochastic subjects it needs repeated trials. Spec now has `reliability_forms` | Medium |
| R37 | `Scorer.AUTOMATED` was too coarse. A model used as judge is a distinct scorer with its own validity question. Replaced by `RULE_BASED` and `MODEL_BASED` | Medium |
| R38 | Subject definition needs levels, not free text. Voudouris et al. give four levels for AI, and show human-in-the-loop uplift results mix the human team's ability with the AI's. `subject_level` is now a required enum for `AI_SYSTEM` | High |
| R39 | A spec framework already exists: Evidence-Centered Design (Mislevy et al., 2003) and its AI derivatives, ECBD (five modules) and PATCH (eight steps) [S that they exist; their internals I did not read]. The `UnifiedSpec` must either map to ECD or state how it differs. The defensible contribution is taxonomy-as-code with validation rules across subject kinds, not the idea of a test specification | High |
| R40 | Novelty, updated: the closest prior art is the LLM-psychometrics review (construct / method / validation structure) and ROoST (process ontology). Neither spans people, software, and AI with executable validation rules. Claim only that, and only as "not found in my searches" | High |

---

## 7. Python Spec (v0.4 skeleton)

```python
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field, fields
from enum import Enum, IntEnum

TAXONOMY_VERSION = "0.5"
CORE_AXES = ("subject", "purpose", "interpretation", "construct_or_quality",
             "execution", "stakes", "use", "evidence")


# ---- Enums ------------------------------------------------------------------

class SubjectKind(Enum):
    PERSON = "person"
    AI_SYSTEM = "ai_system"
    SOFTWARE = "software"
    SYSTEM = "system"
    DOCUMENT = "document"


class Purpose(Enum):
    # assessment
    DIAGNOSTIC = "diagnostic"
    FORMATIVE = "formative"
    SUMMATIVE = "summative"
    PLACEMENT = "placement"
    # software
    DEFECT_DISCOVERY = "defect_discovery"
    CONFORMANCE = "conformance"
    COMPLIANCE = "compliance"
    REGRESSION = "regression"
    ACCEPTANCE = "acceptance"


ASSESSMENT_PURPOSES = {Purpose.DIAGNOSTIC, Purpose.FORMATIVE, Purpose.SUMMATIVE, Purpose.PLACEMENT}
SOFTWARE_PURPOSES = {Purpose.DEFECT_DISCOVERY, Purpose.CONFORMANCE, Purpose.COMPLIANCE,
                     Purpose.REGRESSION, Purpose.ACCEPTANCE}


class Interpretation(Enum):
    CRITERION = "criterion_referenced"
    NORM = "norm_referenced"
    SELF_BASELINE = "self_baseline"  # ipsative for people; golden-master/previous build for software


class OracleKind(Enum):
    SPECIFIED = "specified"
    BASELINE = "baseline"
    DIFFERENTIAL = "differential"
    PROPERTY = "property_based"
    HUMAN = "human_judgment"
    IMPLICIT = "implicit"  # e.g., crash or exception


class BloomProcess(IntEnum):
    REMEMBER = 1
    UNDERSTAND = 2
    APPLY = 3
    ANALYZE = 4
    EVALUATE = 5
    CREATE = 6


class BloomKnowledge(Enum):
    FACTUAL = "factual"
    CONCEPTUAL = "conceptual"
    PROCEDURAL = "procedural"
    METACOGNITIVE = "metacognitive"


class ResponseFormat(Enum):
    SELECTED = "selected_response"
    CONSTRUCTED = "constructed_response"
    PERFORMANCE = "performance_based"


class Construct(Enum):
    ACHIEVEMENT = "achievement"
    APTITUDE = "aptitude"
    INTELLIGENCE = "intelligence"
    PERSONALITY = "personality_behavioral"


class Quality(Enum):  # ISO/IEC 25010:2023 product quality characteristics
    FUNCTIONAL_SUITABILITY = "functional_suitability"
    PERFORMANCE_EFFICIENCY = "performance_efficiency"
    COMPATIBILITY = "compatibility"
    INTERACTION_CAPABILITY = "interaction_capability"
    RELIABILITY = "reliability"
    SECURITY = "security"
    MAINTAINABILITY = "maintainability"
    FLEXIBILITY = "flexibility"
    SAFETY = "safety"


class Level(Enum):  # ISTQB v4 test levels
    COMPONENT = "component"
    COMPONENT_INTEGRATION = "component_integration"
    SYSTEM = "system"
    SYSTEM_INTEGRATION = "system_integration"
    ACCEPTANCE = "acceptance"


class Technique(Enum):
    BLACK_BOX = "black_box"
    WHITE_BOX = "white_box"
    EXPERIENCE_BASED = "experience_based"
    DEFECT_BASED = "defect_based"      # ROoST
    MODEL_BASED = "model_based"        # ROoST


class Execution(Enum):
    STATIC = "static"
    DYNAMIC = "dynamic"


class ChangeRelation(Enum):
    NONE = "none"
    CONFIRMATION = "confirmation"
    REGRESSION = "regression"
    MAINTENANCE = "maintenance"


class Stakes(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


class Delivery(Enum):
    ORAL = "oral"
    PAPER = "paper"
    COMPUTER = "computer"
    ADAPTIVE = "adaptive"
    AUTOMATED = "automated"
    OBSERVED = "manually_observed"


class Use(Enum):
    SELECTION = "selection"
    CERTIFICATION = "certification"
    ACCOUNTABILITY = "accountability"
    DIAGNOSIS = "diagnosis"
    RELEASE_DECISION = "release_decision"
    RESEARCH = "research"


class ValidityEvidence(Enum):
    CONTENT = "content"
    RESPONSE_PROCESSES = "response_processes"
    INTERNAL_STRUCTURE = "internal_structure"
    RELATIONS_TO_OTHER_VARIABLES = "relations_to_other_variables"
    CONSEQUENCES = "consequences"


class Pace(Enum):
    SPEED = "speed"
    POWER = "power"
    MIXED = "mixed"


class Administration(Enum):
    INDIVIDUAL = "individual"
    GROUP = "group"


class LanguageLoad(Enum):
    VERBAL = "verbal"
    NON_VERBAL = "non_verbal"
    MIXED = "mixed"


class ResponseStructure(Enum):
    STRUCTURED = "structured"
    UNSTRUCTURED = "unstructured_projective"


class Scorer(Enum):
    HUMAN = "human"
    RULE_BASED = "rule_based"
    MODEL_BASED = "model_based"  # LLM-as-judge or trained scorer
    MIXED = "mixed"


class BehaviorTarget(Enum):
    MAXIMUM = "maximum_performance_capability"
    TYPICAL = "typical_performance_propensity"


class DesignCoupling(Enum):
    SCRIPTED = "scripted"
    EXPLORATORY = "exploratory"
    MIXED = "mixed"


class Environment(Enum):
    MODEL_IN_LOOP = "model_in_loop"
    SOFTWARE_IN_LOOP = "software_in_loop"
    PROCESSOR_IN_LOOP = "processor_in_loop"
    HARDWARE_IN_LOOP = "hardware_in_loop"
    SYSTEM_IN_LOOP = "system_in_loop"
    CLOSED_FIELD = "closed_field"
    REAL_WORLD = "real_world"


class Stance(Enum):
    COOPERATIVE = "cooperative"
    ADVERSARIAL = "adversarial"


class Derivation(Enum):
    MANUAL = "manual"
    ALGORITHMIC = "algorithmic"
    AI_ASSISTED = "ai_assisted"


class MeasurementStance(Enum):
    TASK_ORIENTED = "task_oriented"
    CONSTRUCT_ORIENTED = "construct_oriented"
    DISPOSITIONAL = "dispositional"


class ItemSource(Enum):
    ESTABLISHED = "established_inventory"
    CUSTOM = "custom_curated"
    SYNTHETIC = "synthetic"


class ResultForm(Enum):
    AGGREGATE = "aggregate_average"
    WORST_CASE = "worst_case"
    RESPONSE_FUNCTION = "response_function"


class ContextFactor(Enum):
    TASK_DEMAND = "task_demand"
    INCENTIVE = "incentive"
    OTHER = "other"


class DifficultySource(Enum):
    A_PRIORI = "a_priori"
    EMPIRICAL = "empirical"


class Elicitation(Enum):
    STANDARD = "standard"
    ROLE_PLAY = "role_play"
    ENHANCED = "performance_enhancing"
    PERTURBED = "perturbed"


class Determinism(Enum):
    DETERMINISTIC = "deterministic"
    STOCHASTIC = "stochastic"


class ReliabilityForm(Enum):
    TEST_RETEST = "test_retest"
    PARALLEL_FORMS = "parallel_forms"
    INTER_RATER = "inter_rater"
    INTERNAL_CONSISTENCY = "internal_consistency"
    OPTION_POSITION = "option_position_robustness"
    ADVERSARIAL = "adversarial_robustness"


class ReliabilityUnit(Enum):
    SINGLE_SUBJECT = "single_subject"
    SUBJECT_POPULATION = "population_of_responses"


class AccessRegime(Enum):
    DIRECT = "directly_testable"
    PROHIBITED = "ethically_prohibited"
    BEYOND_HUMAN = "beyond_human_judgment"


class AIRole(Enum):
    SUBJECT = "subject"
    SCORER = "scorer"
    ITEM_GENERATOR = "item_generator"


class SubjectLevel(Enum):
    BASE_MODEL = "base_model"
    DEPLOYED_SYSTEM = "deployed_system"
    INTERACTIVE_LOOP = "interactive_loop_with_users"
    FULL_STACK = "full_product_stack"
    COMPONENT = "component"
    ASSEMBLED_SYSTEM = "assembled_system"


class EnvironmentResources(Enum):  # ROoST environment resources (note: not pytest tests)
    HARDWARE = "hardware"
    SOFTWARE = "software"
    HUMAN = "human"


class Status(Enum):
    """Mirrors the package's rule: missing data is never a clean pass."""
    BLOCKED = "blocked"
    BYPASSED = "bypassed"
    NOT_ASSESSED = "not_assessed"
    WARN = "warn"
    CLEAN = "clean"


@dataclass
class ValidationReport:
    errors: list[str]
    warnings: list[str]
    not_assessed: list[str]
    bypassed: list[str] = field(default_factory=list)  # declared, deliberate skips

    @property
    def status(self) -> Status:
        if self.errors:
            return Status.BLOCKED
        if self.bypassed:
            return Status.BYPASSED
        if self.not_assessed:
            return Status.NOT_ASSESSED
        if self.warnings:
            return Status.WARN
        return Status.CLEAN


# ---- Item and spec ----------------------------------------------------------

@dataclass(frozen=True)
class Item:
    item_id: str
    prompt: str
    points: float = 1.0
    # people-only fields
    response_format: ResponseFormat | None = None
    bloom_process: BloomProcess | None = None
    bloom_knowledge: BloomKnowledge | None = None


@dataclass
class UnifiedSpec:
    name: str
    subject: SubjectKind
    purpose: Purpose
    interpretation: Interpretation
    stakes: Stakes
    execution: Execution
    delivery: Delivery
    use: Use
    items: list[Item] = field(default_factory=list)

    # reference points, required depending on `interpretation`
    standard: str | None = None
    cut_score: float | None = None
    norm_group: str | None = None
    baseline_ref: str | None = None

    # people-only
    construct: Construct | None = None

    # software-only
    quality: Quality | None = None
    level: Level | None = None
    technique: Technique | None = None
    oracle: OracleKind | None = None
    change_relation: ChangeRelation = ChangeRelation.NONE
    adequacy_criterion: str | None = None

    # v0.3 optional axes
    pace: Pace | None = None
    administration: Administration | None = None
    language_load: LanguageLoad | None = None
    response_structure: ResponseStructure | None = None
    scorer: Scorer | None = None
    behavior_target: BehaviorTarget | None = None
    design_coupling: DesignCoupling | None = None
    environment: Environment | None = None
    environment_validation: str | None = None   # evidence the environment predicts reality
    stance: Stance = Stance.COOPERATIVE
    threat_model: str | None = None             # required when stance is ADVERSARIAL
    subject_boundary: str | None = None         # what is inside the thing tested
    coverage_model: str | None = None           # what is counted (requirements, states, branches...)
    derivation: Derivation | None = None
    techniques: set[Technique] = field(default_factory=set)  # technique basis is a set (R19)
    oracle_note: str | None = None              # oracle fallibility / consistency heuristics (R18)

    # v0.4 optional axes
    measurement_stance: MeasurementStance | None = None
    item_source: ItemSource | None = None
    result_form: ResultForm | None = None
    context_factors: set[ContextFactor] = field(default_factory=set)
    difficulty_source: DifficultySource | None = None
    elicitation: Elicitation = Elicitation.STANDARD
    determinism: Determinism | None = None
    contamination_checked: bool | None = None
    reliability_forms: set[ReliabilityForm] = field(default_factory=set)
    reliability_unit: ReliabilityUnit | None = None
    testability: AccessRegime | None = None
    extrapolation_basis: str | None = None      # needed when not directly testable
    ai_roles: set[AIRole] = field(default_factory=set)
    scorer_validation: str | None = None        # evidence a model-based scorer matches human ratings
    subject_level: SubjectLevel | None = None
    test_resources: set[EnvironmentResources] = field(default_factory=set)

    # v0.5: documents and detection power
    document_type: str | None = None            # regulation, code, contract, specification, paper...
    reference_text: str | None = None           # the governing text the document is reviewed against
    document_qualities: set[str] = field(default_factory=set)  # free text until a source is chosen
    detection_power_evidence: str | None = None  # e.g., mutation score; a pass rate alone is hygiene
    declared_bypasses: list[str] = field(default_factory=list)  # checks skipped on purpose, with reason

    # test-quality evidence
    validity_evidence: set[ValidityEvidence] = field(default_factory=set)
    reliability_evidence: str | None = None
    fairness_evidence: str | None = None

    def canonical_dict(self) -> dict:
        def conv(v):
            if isinstance(v, Enum):
                return v.value
            if isinstance(v, (set, frozenset)):
                return sorted(conv(x) for x in v)
            if isinstance(v, list):
                return [conv(x) for x in v]
            if isinstance(v, Item):
                return {f.name: conv(getattr(v, f.name)) for f in fields(v)}
            return v
        d = {f.name: conv(getattr(self, f.name)) for f in fields(self)}
        d["taxonomy_version"] = TAXONOMY_VERSION
        return d

    def canonical_json(self) -> str:
        return json.dumps(self.canonical_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)

    def manifest_hash(self) -> str:
        """Unkeyed SHA-256: tamper-evidence only. Not a signature, no time anchor."""
        return hashlib.sha256(self.canonical_json().encode("utf-8")).hexdigest()

    def bloom_distribution(self) -> dict[BloomProcess, float]:
        scored = [i for i in self.items if i.bloom_process is not None]
        total = sum(i.points for i in scored) or 1.0
        dist = {level: 0.0 for level in BloomProcess}
        for i in scored:
            dist[i.bloom_process] += i.points / total
        return dist

    def validate(self) -> ValidationReport:
        """Errors break the spec; not_assessed means evidence is missing (never clean); warnings are red flags."""
        err: list[str] = []
        warn: list[str] = []
        na: list[str] = []
        person = self.subject is SubjectKind.PERSON

        # reference point per interpretation
        if self.interpretation is Interpretation.CRITERION and not (self.standard or self.cut_score is not None):
            err.append("criterion_referenced needs a standard or cut_score")
        if self.interpretation is Interpretation.NORM and not self.norm_group:
            err.append("norm_referenced needs a norm_group")
        if self.interpretation is Interpretation.SELF_BASELINE and not self.baseline_ref:
            err.append("self_baseline needs a baseline_ref")

        # subject-specific required fields
        if person:
            if self.construct is None:
                err.append("person subject needs a construct")
            if self.quality or self.level or self.technique or self.oracle:
                err.append("software-only fields set on a person subject")
            if self.purpose not in ASSESSMENT_PURPOSES:
                err.append(f"purpose {self.purpose.value} does not apply to a person subject")
            if not self.items:
                err.append("no items")
        elif self.subject is SubjectKind.DOCUMENT:
            if self.execution is not Execution.STATIC:
                err.append("a document cannot be executed: use execution=STATIC")
            if not self.document_type:
                err.append("document subject needs a document_type")
            if self.purpose not in SOFTWARE_PURPOSES:
                err.append(f"purpose {self.purpose.value} does not apply to a document subject")
            if self.construct is not None or self.level is not None:
                err.append("construct/level set on a document subject")
            if self.reference_text is None:
                na.append("no reference_text: reviewed against what?")
            if not self.document_qualities:
                na.append("no document_qualities recorded")
        elif self.subject is SubjectKind.AI_SYSTEM:
            if self.construct is None and self.quality is None:
                err.append("AI_SYSTEM subject needs a construct or a quality characteristic")
            if self.subject_level is None:
                err.append("AI_SYSTEM subject needs a subject_level (what exactly was tested)")
            if self.construct is not None and not self.validity_evidence:
                na.append("construct applied to AI: construct equivalence with people is unverified")
        else:
            if self.quality is None:
                err.append("non-person subject needs a quality characteristic")
            if self.construct is not None:
                err.append("construct set on a non-person subject")
            if self.purpose not in SOFTWARE_PURPOSES:
                err.append(f"purpose {self.purpose.value} does not apply to a non-person subject")
            if self.execution is Execution.DYNAMIC and self.oracle is None:
                err.append("dynamic test needs an oracle (the oracle problem)")
            if self.subject is not SubjectKind.DOCUMENT and self.level is None:
                err.append("software/system subject needs a level")

        # consistency
        if self.purpose is Purpose.REGRESSION and self.change_relation is not ChangeRelation.REGRESSION:
            err.append("regression purpose requires change_relation=REGRESSION")
        if self.purpose is Purpose.REGRESSION and self.interpretation is not Interpretation.SELF_BASELINE:
            warn.append("regression usually compares against an earlier build (self_baseline)")
        if self.purpose is Purpose.SUMMATIVE and self.stakes is Stakes.LOW:
            warn.append("summative with LOW stakes: check the label")
        if self.purpose is Purpose.FORMATIVE and self.stakes is Stakes.HIGH:
            warn.append("formative with HIGH stakes contradicts the purpose")
        if self.construct is Construct.PERSONALITY and self.interpretation is Interpretation.CRITERION:
            warn.append("personality has no pass/fail standard: is criterion_referenced right?")
        if self.delivery is Delivery.AUTOMATED and person:
            warn.append("automated delivery for a person subject: check intent")
        if self.execution is Execution.STATIC and self.delivery is Delivery.AUTOMATED and not person \
                and self.oracle is OracleKind.HUMAN:
            warn.append("static automated analysis with human oracle: contradictory")

        # item-level checks (people)
        for i in self.items:
            if person and (i.response_format is None or i.bloom_process is None):
                warn.append(f"{i.item_id}: missing response_format or bloom_process")
            if i.response_format is ResponseFormat.SELECTED and i.bloom_process is BloomProcess.CREATE:
                warn.append(f"{i.item_id}: CREATE level via selected-response is hard to defend")
        if person and self.purpose is Purpose.SUMMATIVE:
            if self.bloom_distribution()[BloomProcess.REMEMBER] > 0.7:
                warn.append("summative test is over 70% recall")

        # test-quality evidence
        if not self.validity_evidence:
            na.append("no validity evidence recorded")
        if self.reliability_evidence is None and not self.reliability_forms:
            na.append("no reliability evidence recorded")
        if person and self.fairness_evidence is None:
            na.append("no fairness evidence recorded")
        if not person and self.adequacy_criterion is None:
            na.append("no adequacy criterion (coverage or equivalent) recorded")

        # v0.3 rules
        if self.stance is Stance.ADVERSARIAL and not self.threat_model:
            err.append("adversarial stance needs a threat_model")
        if self.environment is not None and self.environment is not Environment.REAL_WORLD \
                and self.environment_validation is None:
            na.append("non-real-world environment with no environment_validation (sim-to-real gap)")
        if self.subject in (SubjectKind.SOFTWARE, SubjectKind.SYSTEM) and self.subject_boundary is None:
            na.append("no subject_boundary: what is inside the system under test?")
        if not person and self.coverage_model is None:
            na.append("no coverage_model: what is being counted?")
        if person and self.pace is None:
            na.append("no pace (speed/power) recorded")
        if self.scorer in (Scorer.HUMAN, Scorer.MIXED) and \
                ReliabilityForm.INTER_RATER not in self.reliability_forms and \
                "inter" not in (self.reliability_evidence or "").lower():
            na.append("human scoring without inter-rater reliability evidence")
        if self.design_coupling is DesignCoupling.EXPLORATORY and self.cut_score is not None:
            warn.append("exploratory testing with a numeric cut_score: check comparability")
        if self.oracle is OracleKind.SPECIFIED and self.oracle_note is None:
            warn.append("specified oracle without oracle_note: all oracles are fallible")
        if self.technique is not None:
            self.techniques.add(self.technique)

        # v0.4 rules
        if self.measurement_stance is MeasurementStance.DISPOSITIONAL and (
                not self.context_factors or self.result_form is not ResultForm.RESPONSE_FUNCTION):
            warn.append("dispositional stance expects varied context factors and a response_function result")
        if self.difficulty_source is DifficultySource.EMPIRICAL and self.interpretation is Interpretation.NORM:
            warn.append("empirical difficulty with a norm group: scores depend on the comparison population")
        if self.scorer is Scorer.MODEL_BASED and self.scorer_validation is None:
            na.append("model-based scorer without scorer_validation against human ratings")
        if self.scorer is Scorer.MODEL_BASED and AIRole.SCORER not in self.ai_roles:
            warn.append("model-based scorer but ai_roles lacks SCORER")
        if self.item_source is ItemSource.SYNTHETIC and AIRole.ITEM_GENERATOR not in self.ai_roles:
            warn.append("synthetic items but ai_roles lacks ITEM_GENERATOR")
        if self.contamination_checked is None and (
                self.subject is SubjectKind.AI_SYSTEM or self.item_source is ItemSource.ESTABLISHED):
            na.append("exposure/contamination not checked")
        if self.determinism is Determinism.STOCHASTIC and not self.reliability_forms:
            na.append("stochastic subject with no reliability_forms (repeated trials needed)")
        if self.testability in (AccessRegime.PROHIBITED, AccessRegime.BEYOND_HUMAN) and \
                self.extrapolation_basis is None:
            na.append("target not directly testable: record the extrapolation_basis")
        if self.stance is Stance.ADVERSARIAL and self.result_form is ResultForm.AGGREGATE:
            warn.append("adversarial test reported as an aggregate: worst-case or response function is more honest")

        if not person and self.subject is not SubjectKind.DOCUMENT and self.execution is Execution.DYNAMIC \
                and self.purpose in (Purpose.DEFECT_DISCOVERY, Purpose.REGRESSION) \
                and self.detection_power_evidence is None:
            na.append("no detection_power_evidence: a pass rate is hygiene, not detection power")

        return ValidationReport(errors=err, warnings=warn, not_assessed=na,
                                bypassed=list(self.declared_bypasses))
```

### 7.1 Example run (expected behavior)
- A person-subject summative test with no `construct`: error "person subject needs a construct".
- A dynamic software test with `oracle=None`: error "dynamic test needs an oracle".
- A `REGRESSION` purpose with `change_relation=NONE`: error.
- A spec with no evidence recorded: status `NOT_ASSESSED`, never `CLEAN`.
- A spec with `declared_bypasses` set: status `BYPASSED` (a deliberate skip is not a clean pass, and is not the same as never having been assessed).
- A document subject with `execution=DYNAMIC`: error (a document cannot be executed).
- `manifest_hash()` returns the same SHA-256 for the same spec on every run (canonical JSON with sorted keys and sorted sets).

---

## 8. Open Questions for v0.5

**Decisions made (14 Dec 2026):**
- **Document is a first-class subject kind**, not a sub-case of software review.
- **This is both a taxonomy and a spec.** Code will be built from it into a library (PyPI name: `abzu-evidence`).

**Open items created by those decisions:**
1. Give `SubjectKind.DOCUMENT` its own rule set and its own quality characteristics. ISO/IEC 25010 describes software products, not documents. Candidate source for document quality: the requirements-quality characteristics in ISO/IEC/IEEE 29148 (ambiguity, completeness, consistency, verifiability and similar) [K: unverified; confirm against the standard].
2. Choose a single source of truth (data file vs code vs Markdown) so the taxonomy, spec, and docs cannot drift apart.
3. Decide how taxonomy version and library version relate.
4. DOCUMENT now has a minimal rule set (static only, needs `document_type`, a `reference_text`, free-text `document_qualities`). The quality list is still unsourced; confirm ISO/IEC/IEEE 29148 or another source before turning it into an enum.
5. The package's five stages are now found (Section 10.4). Decide whether stages become named **profiles** (presets of axis values) in the taxonomy data file, and whether `covered` in `stages.py` should be renamed (finding S2).
6. Model **instrument vs subject** role. In abzu-evidence the generated tests are instruments, and the gates test those instruments (meta-testing). The spec does not yet say which role an artifact plays.
7. Choose the license for the taxonomy data file (code is Apache-2.0, docs are CC BY 4.0). Owner's decision.
8. Decide where taxonomy discrepancies are logged under the package's "never edit a spec, add a new file and log it" rule.
9. Renumber all axes under one scheme and write a definition and decision rule for each, generated from one data file (JSON; see Section 10, I5).

2. Confirm the exact ISTQB v4 test-type list from the official syllabus (this draft relied partly on earlier syllabus copies).
3. Fetch the SWEBOK V4.0 objectives list in full; only conformance and compliance were retrieved.
4. Check ISO/IEC 25010:2023 against a primary copy; the nine-characteristic list came from a secondary summary.
5. Decide if stakes, delivery, and standardization stay as [P] axes or are dropped until a source supports them.
6. Source-check every [K] date in Section 2.
7. Read ROoST and the AI-psychometrics papers (R25, R26) before making any novelty claim.
8. Decide the core vs optional axis split (R28) and make the spec enforce it.
9. `AI_SYSTEM` is now a subject kind with a minimal rule set; test it against real cases (a benchmark, a red-team exercise, an LLM-judge pipeline).
10. Replace weak psychometric sources (axes 19-22) with a textbook citation.

---

## 9. Sources

| Ref | Source | Quality |
|---|---|---|
| ISTQB levels/types | https://astqb.org/2-2-test-levels-and-test-types/ (ISTQB v4 syllabus section 2.2 summary) | Good: certification body page |
| ISTQB older syllabi | Third-party copies on Scribd/SlideShare (2005, 2007, 2018) | Weak: copies; use official PDFs |
| ISO/IEC 25010:2023 | https://www.iso.org/standard/78176.html (nine characteristics, published 2023-11) | Good for the nine count |
| ISO/IEC 25010 names | https://quality.arc42.org/standards/iso-25010 | Secondary summary of the 2023 list |
| ISO/IEC 25010:2011 | https://www.iso.org/standard/35733.html (withdrawn) | Good |
| SWEBOK testing | https://computer.org/education/bodies-of-knowledge/software-engineering/topics ; https://swebok.wikiworks.com/Chapter_4:_Software_Testing ; SWEBOK V4.0 table of contents (sfia-online.org mirror) | Good for structure; mirror for TOC |
| Standards (2014) | https://www.apa.org/monitor/2014/12/testing-standards ; library catalog records (TAMU, UNT) ; AERA briefing slides | Good |
| Validity evidence | PMC table citing the Standards (pmc.ncbi.nlm.nih.gov/articles/PMC7249296/table/Tab1) | Secondary |
| Taxonomy landscape | arXiv 2506.14640 (AI-augmented testing taxonomy survey) | Good for the "no coherent taxonomy" statement |
| Assurance tools taxonomy | NIST SAMATE (nist.gov/node/1655046) | Good; scope is tools |
| Psychometric classification | Study notes and course PDFs (inflibnet.ac.in module; Scribd; Quizlet; a clinic blog); Wikipedia "Typical versus maximum performance" | Weak (grade C); concept is standard |
| HTSM / exploratory testing | https://www.satisfice.com/download/heuristic-test-strategy-model ; https://www.developsense.com/presentations/2009-10-RapidIntroToRapidTesting.pdf | Practitioner primary source |
| ISO/IEC/IEEE 29119-4 | Wikipedia ISO/IEC 29119 page; iteh.ai catalog and sample pages (2015, 2021 editions) | Good for technique families; sample pages only |
| X-in-the-loop | IEEE ADWG STV2 white paper (sagroups.ieee.org); arXiv 2112.00964, 2411.13614; MDPI Sensors 24(12):3733 | Good, secondary to standards |
| AI evaluation and psychometrics | arXiv 2505.08245 (LLM psychometrics review); arXiv 2603.00063 (measurement science in AI); Stanford AIMS red-teaming chapter; arXiv 2407.14937; Brookings (NIST ARIA tiers) | Preprints and a think-tank piece; good for concepts, not settled |
| Validity taxonomy | Frontiers in Psychology 2018, doi 10.3389/fpsyg.2018.00972 | Single paper |
| Cross-disciplinary taxonomy check | arXiv 2506.14640; NAE comparability report; "Types and Uses of Tests" chapter (academia.edu) | Shows many classification schemes exist; no unified one found |
| ROoST | https://dev.nemo.inf.ufes.br/seon/ROoST.html ; ResearchGate record 314268288 ; SEKE 2017 excerpt (ksiresearch.org) ; ACM SBQS 2020 experience report (snippet) ; TestTDO paper (ResearchGate 352053029) | Secondary: journal text blocked |
| LLM psychometrics (read in full) | https://arxiv.org/pdf/2505.08245 (v3, March 2026) | Preprint review; read in full |
| AI measurement science (read in full) | https://arxiv.org/pdf/2603.00063 (February 2026) | Preprint, position paper; read in full |

---

## 10. Integration with abzu-evidence (from the README, 14 Dec 2026)

**Scope of reading:** the README, then a clone of the public repo: `src/abzu_evidence/stages.py` in full, the key names in `manifest.py` (manifest schema 1.5), and searches of `STRUCTURE.md` and `SUMMARIES.md`. I have **not** read the gates, the tests, or the framework files.

### 10.1 Findings that change this framework
| # | Finding | Action in v0.5 |
|---|---|---|
| I1 | The package's core rule is that a bypassed or unassessed gate is never a clean pass. v0.4 `validate()` turned absent evidence into warnings, so a spec with no evidence looked nearly fine | `validate()` returns a three-way report (errors, warnings, `not_assessed`) with a `Status` of BLOCKED, NOT_ASSESSED, WARN, or CLEAN |
| I2 | The README states a pass rate is hygiene, not detection power, and that mutation scoring is planned. This is the same split as reliability vs validity in assessment [P parallel] | Added `detection_power_evidence`; absence is `NOT_ASSESSED` for dynamic defect-discovery and regression tests |
| I3 | Runs record spec versions and provenance, and the manifest is hashed (unkeyed SHA-256) | Added `TAXONOMY_VERSION`, `canonical_json()`, and `manifest_hash()` with the same stated limits as the README seal (tamper-evidence, not authorship, no time anchor) |
| I4 | Specs are stored verbatim and never edited; a correction is a new file with a logged discrepancy. This framework was being overwritten in place | v0.4 frozen as `testing-framework-v0.4.md`; this version is a new file; YAML front matter added |
| I5 | Python 3.10+ with PyYAML only as an optional extra; `tomllib` is not in 3.10 | A taxonomy data file should be JSON (standard library only), not YAML or TOML |
| I6 | The package has test categories (real, mocked, red-team, invariant, oracle) and a mutation-check tool | Each validation rule needs at least a red-team and an invariant test, and should be added to the mutation check. Not yet written |
| I7 | The package's own use case is an LLM writing tests, and gates evaluating that output | Matches `AIRole.ITEM_GENERATOR`; the instrument-vs-subject role question is open item 6 |
| I8 | Documents are first-class | Added the DOCUMENT branch (see Section 8, item 4) |

### 10.2 Items in the README worth checking (outside this framework)
These are my reading of the text, not tested:
1. **Exit codes in Usage are stale.** Usage lists `0`, `1`, `2` and calls `0` "success / warning"; the Honest State table lists `0`, `1`, `2`, `3`, `70`, `130` and says a bypass is `3`.
2. **Test counts do not add up as written.** 2297 real + 153 mocked is 2450, but 2399 passed + 3 skipped is 2402. If the categories overlap, the README should say so.
3. **"All 39 caught" depends on how it was reached.** The README says surviving mutants each got a new test, so the final result is measured on the same mutants used to improve the tests. `mutmut` has not been run, which the README already states.

### 10.3 Terminology alignment
The README says "Every claim tagged." This framework uses `[S]`, `[K]`, and `[P]`. If the package has its own tag vocabulary, map these to it before ingestion.

### 10.4 The five stages (found in `src/abzu_evidence/stages.py`, schema 1.1)

The README's "five foundational testing categories" are the keys of `TESTING_STAGES`: **FlagShip, Integrity, Security, Survivability, Cleanliness**. They are defined in the package, not in this framework. (The "five" in this framework's Section 3 are five axes, a different thing.)

Mapping to this framework's axes [P]. Descriptions and tools are from the code; the axis values are my reading.

| Stage | Package description | Tools | Mapped axis values |
|---|---|---|---|
| FlagShip | Verifies bedrock functions via property-based and unit testing | pytest, hypothesis | quality: functional suitability; level: component; execution: dynamic; oracle: specified (pytest) and property-based (hypothesis); derivation: manual and algorithmic |
| Integrity | Proves code is mutation-resilient and contract-bound | mutmut, deal | test-quality evidence: detection power (mutmut) **about the tests**; oracle: specified contracts (deal). Role: instrument, not subject |
| Security | Hardens code against hostile inputs and static vulnerabilities | atheris, bandit | quality: security; stance: adversarial (fuzzing needs a stated threat model); execution: dynamic (atheris) and static (bandit); derivation: algorithmic |
| Survivability | Ensures async/IO core survives real-world failure injection | chaostoolkit | quality: reliability; stance: adversarial (failure injection); level: system or system integration; environment closer to real world |
| Cleanliness | Guarantees clean build environment and dependency safety | tox, safety | **no clean home.** Subject is the build environment and dependency tree, not the product. Concerns are reproducibility and known-vulnerability exposure, which ISO/IEC 25010 product quality does not cover |

| # | Finding | Sev |
|---|---|---|
| S1 | Stages are not an axis. Each one bundles values from several axes (quality, technique, subject). Map a stage to a **profile**, a named preset of axis values, many-to-many. Do not add "stage" as axis 48 | High |
| S2 | In `coverage_by_stage`, `covered = len(installed_in_stage) > 0`, and the docstring defines "testable" as at least one canonical tool installed. So `covered` means a tool was imported, not that anything was checked. FlagShip counts as covered with pytest alone, though property-based testing is the other half. The README says coverage is not guaranteed, but the field name still overstates. By this package's own rule the evidence status is not-assessed until the stage's check runs. Suggest `tool_present` (or similar) | High |
| S3 | Integrity tests the tests (mutation testing), so its subject is the test suite as an instrument. This is a real case for open item 6 (instrument vs subject role) | High |
| S4 | Cleanliness exposes a taxonomy gap: build-environment reproducibility and dependency/supply-chain exposure have no axis value here. Candidate quality values, unsourced [P]: reproducibility, supply-chain integrity | Medium |
| S5 | The manifest (schema 1.5) already carries `gate_status`, `declared_bypasses`, `implemented_scope`, `run_context`, and `integrity_seal`. The spec had no declared-bypass concept. Added `declared_bypasses` and `Status.BYPASSED`, distinct from `NOT_ASSESSED` (never evaluated) | Medium |
| S6 | The package versions each component (manifest schema 1.5, stage schema 1.1) with the rule "bump when a stage is added, removed, or its tool list changes." A matching proposal for the taxonomy: adding an axis or value is a minor bump; removing or renaming is major [P] | Low |

I did not read how the manifest stores the stage report, so I cannot say where a `classification` block would sit.
