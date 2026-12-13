Sovereign Code Governance Framework
Fusion of PRAXIS v0.7 (Conceptual Design Layer) + CAL v0.1 (Implementation Integrity Layer)
Architect: Sheldon K. Salmon
Instrument: ALBEDO
Version: 0.2
Date: May 4, 2026
Status: M‑NASCENT — fused, nine sources integrated
Supersedes: CODE‑AS‑LANGUAGE v0.1 (May 4, 2026)
Dependencies: FUNCTIONAL‑ARCHITECTURE v4.0 · SECH v0.1 · SBUP v1.1.0 · EVC v1.0
Applies to: Every Python script, engine, tool, and configuration file in the AION Constitutional Stack.

CHANGELOG: v0.1 → v0.2
Change	Description
ADDED PRAXIS v0.7 as Pre‑Layer	All 14 FTT checks (FTT‑1 through FTT‑14) from PRAXIS v0.7 now fire as the conceptual design Pre‑Layer before any CAL implementation checks fire. The full PRAXIS Source Summaries (7 sources, 41 foundational ideas), Core Thesis, Five Stages, Constraints, and Theoretical Foundation are integrated.
ADDED PRAXIS Source Summaries as §2	All seven PRAXIS sources (Bowden/FTT 1953, SICP 1996, Hoare 1969, McCarthy 1960, Weizenbaum 1976, Winograd & Flores 1986, Minsky 1967) are now Source 3 through Source 9 of CAL. Their 41 foundational ideas are preserved in full.
ADDED PRAXIS Stage Architecture as §3	The five PRAXIS stages (FTT Pre‑Layer, Intake, Naive Path, Lens, Evolved Build + Delta) are integrated as the design‑time governance sequence, firing before CAL's implementation‑time stages.
ADDED PRAXIS Constraints as §4	All PRAXIS constraints (FTT‑1 always fires, FTT‑5 always fires, relevance filter, tradeoffs always named, ECF tags throughout) are integrated.
ADDED PRAXIS Theoretical Foundation as §5	Full PRAXIS theoretical foundation (Sebesta, FTT, SICP, Hoare, McCarthy, Weizenbaum, Winograd/Flores, Minsky layers) integrated.
RENUMBERED CAL Checks	Original CAL‑01 through CAL‑10 are now FTT‑CAL‑01 through FTT‑CAL‑10. Original ECI‑01 through ECI‑10 are now FTT‑ECI‑01 through FTT‑ECI‑10. All 20 checks preserved in full with no compression.
ADDED Fused Core Thesis	Core thesis rewritten to reflect the two‑layer architecture.
ADDED Fused Display Format	Display format now shows both PRAXIS Pre‑Layer and CAL Implementation Layer in sequence.
ADDED Fused Activation Protocol	Activation now triggers both PRAXIS (design checks) and CAL (implementation checks) in sequence.
ADDED Fused "What This Is Not"	Extended to distinguish PRAXIS, CAL, FUNCTIONAL‑ARCHITECTURE, and SECH.
§0 — Core Thesis [D]
Every code generation act embeds language design decisions. Without intervention, those decisions are made silently — the most probable continuation of the programmer's habits, the language's defaults, or the framework's conventions. PRAXIS governs the conceptual layer — it asks what must be known before a line is written, whether the domain is systematic or background‑dependent, whether the task is calculation or judgment, and what the machine's‑eye view reveals about missing cases.

CODE‑AS‑LANGUAGE governs the implementation layer — it asks whether the code that emerges from PRAXIS‑guided design carries explicit correctness contracts, declared integrity guarantees, and documented environmental assumptions. The two source texts (Hitchhiker's Guide and Lin & Costello) provide the correctness and integrity lenses. Together with PRAXIS v0.7, they form a complete two‑layer governance architecture: conceptual honesty before code, implementation integrity within code.

The naive path at the design level is uninspected — pattern completion passing for reasoning. The naive path at the code level is fragile — working on the happy path, silent in degradation. PRAXIS inspects the design. CAL hardens the implementation. Both are required for sovereign code.

§1 — The Problem It Solves [R]
When code is generated without this framework, the sequence is:

Problem → Pattern recognition across training distribution → Most probable syntactic + semantic continuation → Output

PRAXIS-class PL theory (seven sources, 14 FTT checks), algorithmic correctness theory (Hitchhiker's Guide), and error‑control coding theory (Lin & Costello) all exist in the literature. None of them is invoked — they are dissolved into probability mass. The result is code that is usually idiomatic, usually correct under normal conditions, and entirely unreflective about why it made the choices it made — and entirely unprepared for the environment to degrade beneath it.

CAL v0.2 changes the sequence:

Problem arrives → PRAXIS FTT Pre‑Layer (FTT‑1 through FTT‑14) → Naive path named → PRAXIS Lens applied → Principled design decisions → CAL FTT Pre‑Layer (FTT‑CAL‑01 through FTT‑CAL‑10, FTT‑ECI‑01 through FTT‑ECI‑10) → CAL Intake → CAL Naive Path → Correctness + Integrity Lens applied → Evolved code → Delta shown

§2 — Source Summaries
SOURCE 1 – The Hitchhiker's Guide to the Programming Contests (Author unknown, ~2004)
A practical handbook for programming competitions, covering dynamic programming, graph algorithms, number theory, geometry, and essential tricks. Its emphasis on pre‑computation, invariant reasoning, and careful edge‑case handling makes it a rich source for rules that govern how sovereign code is written.

1. State‑Space Reduction in Dynamic Programming [D]
Source: §1.1 Subset Sum, §1.3.1 LCS space reduction, §1.4 Max Sum
Many DP problems have a naive 2D table solution that can be reduced to 1D by noticing that only the previous row/column is needed. In subset sum, the inner loop runs backwards to avoid overwriting needed state. In LCS, only two rows are live.
CAL implication: FTT‑CAL‑01 — State Compression Justification. When multi‑dimensional DP is flattened, the code must declare why compression is correct and test against the full version.

2. Loop Invariant as Binary‑Search Contract [D]
Source: §6.1 Binary Search
The author emphasises writing a "good plan, or so called loop invariant" before coding. The invariant P(lo) is always false, P(hi) always true, and the loop narrows the gap.
CAL implication: FTT‑CAL‑02 — Binary Search Invariant Declaration. Every binary‑search function must carry an explicit @invariant docstring.

3. Preprocessing for Query Efficiency [D]
Source: §6.2 Range Query, §6.5.1 sparse 2D rectangles
Pre‑compute structures so that queries run in O(1) or O(log n). The 2D rectangle problem uses "critical numbers" to reduce a huge board to a sparse grid.
CAL implication: FTT‑CAL‑03 — Pre‑processing Justification. Heavy pre‑computation must document query frequency and trade‑off.

4. Graph Modelling as a Reduction Strategy [R]
Source: §2.7 Bipartite Matching, §2.8 Max Flow, §2.10 Min Cost Flow
Many problems are reduced to max‑flow or bipartite matching. The author shows how to add super‑source/sink, split vertices, and redirect edges.
CAL implication: FTT‑CAL‑04 — Model‑to‑Implementation Traceability. Every reduction must state its mapping explicitly.

5. Handling Edge Cases and Floating‑Point Precision [D]
Source: §5 Geometry library, EPS usage
Geometric functions rely on a global EPS constant (1e-9). Collinearity, point‑on‑segment, and intersection tests all use fabs(x) < EPS.
CAL implication: FTT‑CAL‑05 — EPS Policy. Any float module must declare tolerance, justify it, and test it.

6. Off‑by‑One and Boundary Conditions [D]
Source: §6.5.2 2D Max Sum, §7.2 Binary Search
"Write down the meaning of your arrays before you start the code."
CAL implication: FTT‑CAL‑06 — Array Boundary Semantics. Every array must carry a @range tag.

7. Time‑Memory Trade‑offs and Asymptotic Awareness [D]
Source: §2.5 Minimum Average Cycle, §3.2 Prime Sieve
The guide shows how to restructure loops for better complexity and warns about array size limits.
CAL implication: FTT‑CAL‑07 — Complexity Annotation. Functions must carry @complexity tag.

8. String Matching and DFA Pre‑computation [D]
Source: §6.4 KMP algorithm
The KMP failure function turns a pattern into a DFA, guaranteeing O(n+m) time.
CAL implication: FTT‑CAL‑08 — Specification‑to‑Automaton Discipline. Every FSM must link spec rules to automaton states.

9. Relaxation as an Iterative Convergence Method [D]
Source: §4.2 Method of Relaxation
Linear equations are solved by repeatedly applying a local rule until change is negligible.
CAL implication: FTT‑CAL‑09 — Iterative Convergence Bound. Every convergence loop must declare a max iteration bound (Minsky constraint).

10. The Composable Geometry Library as a Model of Clean Interfaces [R]
Source: §5.1 Geometry Library
A single PT struct acts as both point and vector; operations build on it with consistent EPS handling.
CAL implication: FTT‑CAL‑10 — Mathematical Type Discipline. Mathematical types must provide a complete set of primitive operations obeying algebraic laws.

SOURCE 2 – Error Control Coding: Fundamentals and Applications (Shu Lin and Daniel J. Costello, Jr., 1983)
This textbook provides the mathematical and engineering foundations of error-control coding, covering linear block codes, convolutional codes, and their decoding algorithms. Its treatment of redundancy, minimum distance, syndrome-based detection, and burst-error correction directly informs the design of code that must guarantee integrity across unreliable execution and storage environments.

1. Redundancy as the Engine of Reliability [D]
Source: Chapter 1, Sections 1.1–1.2
Reliable transmission and storage are achieved by adding structured redundancy to the original data. The choice and structure of these extra bits determines the system's ability to detect and correct errors.
CAL implication: FTT‑ECI‑01 — Redundancy Mandate. Every critical data structure must carry a calculated integrity block.

2. Minimum Distance Determines Error-Correcting Capability [D]
Source: Chapter 3, Sections 3.3–3.4
The minimum Hamming distance d_min of a code dictates its absolute detection and correction limits.
CAL implication: FTT‑ECI‑02 — Minimum Integrity Distance. The chosen code's d_min must be declared and its guarantees stated.

3. The Syndrome as a Compact Error Indicator [D]
Source: Chapter 3, Section 3.2; Chapter 4, Section 4.4
The syndrome s = r · H^T is zero iff the received vector is a valid codeword. Any non‑zero syndrome instantly signals error presence.
CAL implication: FTT‑ECI‑03 — Syndrome Gatekeeper. Every read path must compute a lightweight integrity check before using data.

4. Maximum Likelihood Decoding on a Binary Symmetric Channel [D]
Source: Chapter 1, Section 1.4
On a BSC with p < 1/2, the optimal decoding rule is minimum distance: choose the codeword closest in Hamming distance.
CAL implication: FTT‑ECI‑04 — Nearest Valid State Recovery. Correction must find the nearest valid codeword; ambiguity triggers quarantine.

5. Effective Burst-Error Detection Through Cyclic Codes [D]
Source: Chapter 4, Section 4.4 (Theorem 4.9)
An (n, k) cyclic code can detect any single error burst of length n - k or less.
CAL implication: FTT‑ECI‑05 — Burst Span Guarantee. Every stored block must have an appended cyclic parity of sufficient length to cover the maximum expected contiguous damage.

6. Linear Block Codes and Systematic Encoding [R]
Source: Chapter 3, Section 3.1
In systematic form, the original k message bits appear unchanged in the codeword, and parity bits are computed via linear equations.
CAL implication: FTT‑ECI‑06 — Unbroken Custody of Data. All redundancy must be generated in systematic form so raw data remains literally present.

7. Perfect Codes and Optimal Redundancy Utilization [R]
Source: Chapter 3, Section 3.7; Chapter 5, Section 5.3
Perfect codes achieve the Hamming bound: every syndrome maps to exactly one correctable error pattern.
CAL implication: FTT‑ECI‑07 — Perfect Code Preference. For fixed‑size critical metadata, use perfect or near‑perfect codes.

8. Iterative Decoding and Error-Location Polynomials [D]
Source: Chapter 6, Section 6.2
Decoding powerful BCH codes requires finding the error‑location polynomial and locating error positions via a Chien search.
CAL implication: FTT‑ECI‑08 — Structured Correction Pipeline. Error correction must follow a documented, pipelined procedure with per‑stage logging.

9. Error-Trapping Decoding for Burst Correction [R]
Source: Chapter 5, Section 5.1
Error‑trapping exploits cyclic structure to confine correctable errors within a contiguous window.
CAL implication: FTT‑ECI‑09 — Burst Trap Correction Mode. Trap window size must match expected defect profile.

10. Hybrid ARQ: Combining Error Correction and Retransmission [S]
Source: Chapter 1, Section 1.6; Chapter 15
Hybrid schemes combine FEC for common errors with ARQ for rare, uncorrectable events.
CAL implication: FTT‑ECI‑10 — Escalation Cascade. The system must implement a graded response: correct → replicate → reconstruct → human intervention.

SOURCE 3 — FASTER THAN THOUGHT (B.V. Bowden, ed., 1953)
Faster Than Thought is a 1953 symposium on the nature and application of digital computing machines — written at the precise moment when stored-program computers existed but programming languages did not — when every instruction was a binary code, when subroutines were a new idea, and when the question "can a machine think?" was being asked seriously for the first time. It is the most important primary source on what programming meant before abstraction arrived.

Five foundational ideas:

1. The Lovelace Axiom [D]
The machine has no pretensions to originate. It executes. The intelligence is entirely in the programme. This is not a limitation to be engineered around — it is the defining nature of computation. Any system that claims to "understand" is either executing a very complex programme or lying.
PRAXIS implication: FTT‑1 — The Lovelace Axiom. Every build names what the code must know in advance and what it cannot determine itself.

2. The Machine's Eye View [D]
Programming requires a shift in perspective: you must see the instructions as the machine sees them — literally, completely, without charity. The machine will exploit every underspecification. Every case not covered is a case where it will do the wrong thing with perfect obedience.
PRAXIS implication: FTT‑2 — The Machine's Eye View. Every path must be handled; conditional ordering must be examined.

3. The Cycle Structure [D]
Iteration is not a feature. It is the primary computational structure. Lovelace named it in 1842. Every loop is a cycle; every nested loop is a cycle of cycles. The depth of nesting is a signal about the problem's complexity structure.
PRAXIS implication: FTT‑3 — The Cycle Structure. Name the iteration type and depth before writing the loop.

4. The Impossibility Check [D]
Before writing a conditional loop, ask: is the termination condition guaranteed to be reachable? If not, the programme runs forever. Babbage knew this in 1837. The halting problem formalizes it. Programmers forget it in every generation.
PRAXIS implication: FTT‑4 — The Impossibility Check. Every loop must have a named invariant and a Minsky certification status.

5. The Turing Test for Code [R]
Does this code reflect genuine reasoning about the problem, or sophisticated pattern completion? A code review done in the spirit of the imitation game: could a skilled engineer, examining this code, tell whether it was written by a programmer exercising judgment, or by a system completing a pattern?
PRAXIS implication: FTT‑5 — The Turing Check. Pattern completion risk is assessed; principled decisions are identified.

SOURCE 4 — STRUCTURE AND INTERPRETATION OF COMPUTER PROGRAMS (Abelson & Sussman, 2nd ed., 1996)
SICP is MIT's foundational computer science text — 883 pages built around Scheme (a Lisp dialect). It is not a programming manual — it is a sustained argument about what computation is and how programmers should think.

Core thesis of SICP (from Preface):
"We believe that the essential material to be addressed by a subject at this level is not the syntax of particular programming-language constructs, nor clever algorithms for computing particular functions efficiently, nor even the mathematical analysis of algorithms and the foundations of computing, but rather the techniques used to control the intellectual complexity of large software systems."

The book's founding declaration: "Programs must be written for people to read, and only incidentally for machines to execute."

Seven foundational ideas:

1. Procedural Epistemology [D]
Source: Preface to the First Edition.
"The computer revolution is a revolution in the way we think and in the way we express what we think. The essence of this change is the emergence of what might best be called procedural epistemology — the study of the structure of knowledge from an imperative point of view, as opposed to the more declarative point of view taken by classical mathematical subjects. Mathematics provides a framework for dealing precisely with notions of 'what is.' Computation provides a framework for dealing precisely with notions of 'how to.'"
PRAXIS implication: Every build begins by naming which frame it operates in — "how to" (procedural/computational) or "what is" (declarative/mathematical).

2. The Reader Principle [D]
Source: Preface to the First Edition.
"Programs must be written for people to read, and only incidentally for machines to execute."
The machine will execute anything syntactically valid. Only the reader benefits from clarity of intent.
PRAXIS implication: FTT‑7 — The Reader Check. The reader is the primary user of every non‑trivial program.

3. The Three Mechanisms [D]
Source: Section 1.1 — The Elements of Programming.
Every powerful language has exactly three mechanisms: (1) primitive expressions, (2) means of combination, (3) means of abstraction. A build that uses all three explicitly is structurally honest.
PRAXIS implication: The build must name its primitives, its combination rules, and its abstraction boundaries.

4. Abstraction Barriers [D]
Source: Section 2.1.2 — Abstraction Barriers.
When data structures are built, the dependence on representation must be confined to constructor/selector procedures. Data is defined not by what it is internally but by what conditions its constructors and selectors must satisfy.
PRAXIS implication: FTT‑6 — The Subroutine Interface Contract. The interface contract must be statable; the caller must treat the function as a black box.

5. The Costs of Assignment [D]
Source: Section 3.1.3 — The Costs of Introducing Assignment.
"Programming without any use of assignments... is accordingly known as functional programming." Once set! enters: referential transparency is lost, the substitution model breaks, aliasing risks appear. These costs must be named.
PRAXIS implication: State Cost Declaration dimension. Assignment costs are declared, not absorbed.

6. Metalinguistic Abstraction [R]
Source: Chapter 4 — Metalinguistic Abstraction; Section 4.1.5 — Data as Programs.
"The evaluator is seen to be a universal machine. It mimics other machines when these are described as Lisp programs." The program/data boundary is not fixed — it is a design decision.
PRAXIS implication: FTT‑8 — The Metalinguistic Option. Sometimes a language is more honest than a program.

7. Higher-Order Functions — Enhanced [D]
Source: Section 1.3 — Formulating Abstractions with Higher-Order Procedures; Section 2.2.3 — Sequences as Conventional Interfaces.
HOFs reveal the underlying computational patterns that loops obscure. The accumulate pattern, filter pattern, and map pattern each express different structural facts about the computation. When a loop appears, the honest question is not "can this be a HOF?" but "which HOF pattern does this loop secretly express?"
PRAXIS implication: Functional Honesty dimension. Name the HOF pattern before choosing the loop form. Origin: maplist, McCarthy 1960.

SOURCE 5 — AN AXIOMATIC BASIS FOR COMPUTER PROGRAMMING (C.A.R. Hoare, 1969)
A 6-page paper published in Communications of the ACM. Hoare introduces the axiomatic method for reasoning about programs — preconditions, postconditions, loop invariants — and argues that computer programming is an exact science.

Four foundational ideas [D]:

The Hoare Triple — P{Q}R: "If assertion P is true before program Q, then R will be true on completion." The formal expression of interface contracts.

The Loop Invariant — For every loop, there must be a predicate P such that: P is true before the loop, P∧B→P after each iteration, and the exit state is ¬B∧P. Without naming the invariant, loop correctness cannot be proved.

The Side-Effect Constraint — Hoare's axioms assume no side effects in expressions and conditions. When side effects exist, you must first prove their absence before applying axiomatic reasoning.

Subroutine Assertions — "The most rigorous method of formulating the purpose of a subroutine... is to make assertions about the values of variables before and after its execution."

PRAXIS implication: FTT‑4 (Loop Invariant), FTT‑6 (Subroutine Contract with Hoare triple notation), State Cost Declaration (side‑effect axiom status), Semantic Precision dimension.

SOURCE 6 — RECURSIVE FUNCTIONS OF SYMBOLIC EXPRESSIONS (John McCarthy, 1960)
A 34-page paper introducing the LISP programming system and the theoretical foundations of symbolic computation.

Five foundational ideas [D]:

Partial Functions — "There is no guarantee that the computation determined by a recursive definition will ever terminate." The domain of a recursive function must be stated.

Conditional Expression Ordering — The conditional expression (p₁→e₁, ..., pₙ→eₙ) evaluates predicates left-to-right. Order is not neutral — earlier conditions guard later ones.

Mutual Recursion — Functions can be simultaneously recursive: r calls S, S calls r. This requires different reasoning.

The eval/apply Duality — A universal function apply can be defined in the language itself. Together eval and apply implement a complete interpreter.

maplist — The first higher-order function in the literature (1960). The origin of map.

PRAXIS implication: FTT‑2 (Conditional Expression Ordering), FTT‑3 (Mutual Recursion classification), FTT‑4 (Partial Function Domain), FTT‑8 (eval/apply implementation path), Functional Honesty dimension (maplist origin).

SOURCE 7 — COMPUTER POWER AND HUMAN REASON (Joseph Weizenbaum, 1976)
Weizenbaum built ELIZA (1964–1966) — a simple pattern-matching program that simulated a Rogerian psychotherapist — and was shocked when psychiatrists proposed deploying it as an actual therapeutic tool.

Four foundational ideas [D]:

The Delegation Boundary — There are calculation tasks and judgment tasks. The boundary is not technical but ethical.

Delusional Attribution — Fluent output will be attributed understanding regardless of mechanism. The builder is responsible.

The FTT‑5 Ethical Layer — Even if a program passes the Turing test, that is not sufficient justification for deployment.

Rationality ≠ Logicality — Formalism has limits that formalism cannot name.

PRAXIS implication: FTT‑5 (Ethical Layer), FTT‑9 (Delegation Boundary).

SOURCE 8 — UNDERSTANDING COMPUTERS AND COGNITION (Terry Winograd & Fernando Flores, 1986)
Understanding Computers and Cognition is built at the intersection of phenomenology (Heidegger), biology of cognition (Maturana), and speech act theory (Austin/Searle).

Eight foundational ideas (from v0.5 and v0.6 integrations) [D]:

1. Readiness-to-hand and the Transparency of Tools
When a tool is functioning, it is transparent — it disappears into the background. The hammerer thinks about the nail, not the hammer.
PRAXIS implication: Well-designed code operates in the user's background. FTT‑9 includes readiness-to-hand as the goal state.

2. Breakdown as the Emergence of Objects
"Objects and properties are not inherent in the world, but arise only in an event of breaking down."
PRAXIS implication: Breakdown is the mechanism by which the domain becomes visible. FTT‑10 demands breakdown space analysis.

3. Anticipation of Breakdown as the Core Design Objective
"A breakdown is not a negative situation to be avoided, but a situation of non-obviousness."
PRAXIS implication: The analysis of a domain begins with its breakdown space.

4. Domain Violation as the Primary Design Error
"A bad design forces the user to deal with complexities that belong to the wrong domain."
PRAXIS implication: FTT‑10 enforces domain discipline on every error message, exception, and state variable.

5. The Programmer Designs the World
"The programmer designs the language that creates the world in which the user operates."
PRAXIS implication: FTT‑7 Part B — ontological design responsibility. Names drawn from the user's domain create usable code.

6. Ontological Design — Technology as Transformation
"The most important designing is ontological. It constitutes an intervention in the background of our heritage."
PRAXIS implication: Technology creates new worlds and new blindnesses. Design must name what it closes.

7. Speech Act Theory — Conversation for Action [D]
Source: Chapter 5 — Language, Listening, and Commitment.
Every function call is a speech act. It carries illocutionary force, propositional content, and conditions of satisfaction. Searle's taxonomy: Assertives, Directives, Commissives, Declarations, Expressives.
PRAXIS implication: FTT‑11 — The Speech Act Check. Every function's name must signal its force. Silent failures of directives and declarations are the highest-risk failure modes.

8. Commitment Accountability — The Programmer as Author of Transmitted Commitments [D]
Source: Chapter 11, §11.4–§11.5.
When a computer system is treated as an independent entity, the commitments of its authors are concealed. Three grounding types: Experiential, Formal, Social.
PRAXIS implication: FTT‑12 — Commitment Accountability Check. Every output must have a recoverable grounding chain.

SOURCE 9 — COMPUTATION: FINITE AND INFINITE MACHINES (Marvin L. Minsky, 1967)
Minsky's 1967 textbook — a sustained mathematical argument about what computation is, what machines can and cannot do, and where the hard floor of computability lies.

Eight foundational ideas [D]:

1. The Abstract Specification Primacy
For physical machines, the abstract idea is a specification for how the physical object ought to work. The abstract is primary; the physical is the dependent variable.
PRAXIS implication: FTT‑14 — The Abstraction Bargain Declaration. The specification primacy ordering is mandatory.

2. The Abstraction Bargain
To study machines theoretically, we abstract away geometric form, physical composition, energy, spatial structure, and continuous time. Every abstraction discards something. The bargain is never free.
PRAXIS implication: FTT‑14 instruments this bargain. Naming what was abstracted away is a design honesty requirement.

3. The Effective Procedure Definition
An effective procedure requires: (1) a language in which behavioral rules are expressed, and (2) a single machine which can interpret statements in that language.
PRAXIS implication: FTT‑13 Sub‑check B — the two‑tier test for effective procedures.

4. Church's Thesis as the Delegation Boundary [R]
Any procedure which could naturally be called effective can be realized by a Turing machine. Procedures requiring genuine human judgment are structurally different.
PRAXIS implication: FTT‑9 grounds the calculation/judgment distinction in formal computability theory.

5. The Finite-State Boundary
There are computations that no finite-state machine can perform. The parenthesis checker is the canonical case.
PRAXIS implication: FTT‑13 Sub‑check A — memory bound declaration. Finite-state architecture applied to non‑finite‑state problems is an architectural error.

6. The Universal Machine as Interpretive Architecture
The universal Turing machine's operation separates into four structurally distinct phases: locate, copy, write direction, perform.
PRAXIS implication: FTT‑8 — the four‑phase U structure as the metalinguistic template.

7. Associative Memory as Naming Architecture
Items retrieved by name-matching vs. by address-location is an architectural choice, not a performance decision.
PRAXIS implication: Naming conventions are not cosmetic. They implement associative memory structures.

8. The Halting Problem as Engineering Limit
No effective procedure exists to decide whether an arbitrary program will terminate. Termination claims without named invariants are uncertifiable by theorem.
PRAXIS implication: FTT‑4 Minsky certification status. FTT‑13 Sub‑check C. Self‑verifying systems have a structural blind spot.

§3 — FTT Pre‑Layer: The Complete Sequence
Before any code is written, thirty‑four foundational checks fire in sequence. First, the fourteen PRAXIS conceptual design checks (FTT‑1 through FTT‑14). Then, the twenty CAL implementation integrity checks (FTT‑CAL‑01 through FTT‑CAL‑10, FTT‑ECI‑01 through FTT‑ECI‑10).

LAYER A: PRAXIS CONCEPTUAL DESIGN (FTT‑1 through FTT‑14)
FTT‑1 — THE LOVELACE AXIOM

Source: Ada Lovelace, 1842. B.V. Bowden, Faster Than Thought (1953), Ch. 1.

"The Analytical Engine has no pretensions whatever to originate anything. It can do whatever we know how to order it to perform."

Check: What does this code need to know to work correctly? Name it explicitly. If the answer includes anything that must be discovered at runtime — a user's intent, an unpredictable state, a pattern not yet seen — the code cannot handle it alone. The programmer must provide the logic. The machine provides the execution.

When it fires: Always. Every build.

text
FTT-1 LOVELACE:
What this code must know in advance: [LIST]
What it cannot determine itself: [LIST]
Design implication: [how this shapes the build]
FTT‑2 — THE MACHINE'S EYE VIEW

Source: Bowden, Ch. 3. McCarthy (1960) — conditional expression ordering.

"It is very difficult for anyone to take a proper 'machine's eye view' of the operating instructions — to look at them from the point of view of the machine which can only follow them literally."

Check: Am I seeing this problem from the machine's perspective — completely, literally, without charity? Has every case been handled?

Conditional Expression Ordering (McCarthy, 1960): In every conditional expression, does the order of branches matter? Earlier conditions guard later ones. When predicates overlap, order changes behavior.

When it fires: On any build with branching logic, user input, external data, or conditional termination.

text
FTT-2 MACHINE'S EYE:
Unhandled cases identified: [LIST or NONE]
Edge conditions named: [LIST or NONE]
Conditional ordering check: [Do branch predicates overlap? Is order load-bearing? YES / NO — explain]
Design implication: [what the literal view adds to the build]
FTT‑3 — THE CYCLE STRUCTURE

Source: Ada Lovelace, 1842. McCarthy (1960) — mutual recursion.

"A cycle of operations must be understood to signify any set of operations which is repeated more than once..."

Check: Name the iteration structure. Classify it as SINGLE, CYCLE‑OF‑CYCLES, VARYING, RECURSIVE, or MUTUAL‑RECURSIVE. The depth of nesting is a signal about complexity.

When it fires: Whenever iteration or recursion is present.

text
FTT-3 CYCLE STRUCTURE:
Iteration type: [SINGLE / CYCLE-OF-CYCLES / VARYING / RECURSIVE / MUTUAL-RECURSIVE]
Depth: [N] | Mutual partners: [LIST, if MUTUAL-RECURSIVE]
Abstraction check: [is there a more structurally honest form?]
FTT‑4 — THE IMPOSSIBILITY CHECK

Source: Bowden Ch. 3. Hoare (1969). McCarthy (1960). Minsky (1967) Ch. 8.

Babbage asked his machine to find the smallest integer whose square ends in 269697. No such integer exists. The machine ran until it broke down.

Check — Part A (Loops): For every conditionally-terminating loop: is the termination condition guaranteed reachable?

Loop Invariant (Hoare, 1969): Name the predicate P such that P is true before the loop, P∧B→P after each iteration, and exit state is ¬B∧P.

Partial Function Domain (McCarthy, 1960): For every recursive function: what is the domain? For which inputs does termination hold?

Minsky Certification Status (Minsky, 1967): A termination claim without a named invariant is uncertifiable by theorem and carries [?].

When it fires: On any loop with conditional exit, and on any recursive function definition.

text
FTT-4 IMPOSSIBILITY:
[For loops]
Termination condition: [WHAT]
Guaranteed reachable: [YES / NO / CONDITIONAL — explain]
Loop invariant: [predicate P]
Minsky certification status: [CERTIFIED | UNCERTIFIABLE]
Design implication: [guard / timeout / max-iteration]

[For recursive functions]
Domain: [inputs for which termination is guaranteed]
Out-of-domain behavior: [undefined / exception / named error]
FTT‑5 — THE TURING TEST FOR THIS CODE

Source: Turing, Ch. 26. Weizenbaum (1976).

Check — Part A (Diagnostic): Does the logic of this code reflect genuine reasoning about the problem, or pattern completion? If a skilled engineer examined this code, could they identify principled design decisions?

Check — Part B (Ethical): Even if this code passes the Turing test, should this decision be delegated to any algorithm?

Delusional Attribution: Fluent output will be attributed understanding regardless of mechanism. The builder bears responsibility.

When it fires: Always. Updated after Stage 3 decisions are made.

text
FTT-5 TURING CHECK:
Pattern completion risk: [LOW / MEDIUM / HIGH]
Principled decisions visible in this build: [LIST]

Delegation question: [CALCULATION / JUDGMENT]
Delusional attribution risk: [LOW / MEDIUM / HIGH]
[Updated after Stage 3 decisions are made]
FTT‑6 — THE SUBROUTINE INTERFACE CONTRACT

Source: Maurice Wilkes (1951). SICP §1.1.8. Hoare (1969). Winograd & Flores (1986) Ch. 5.

Check: For every reusable operation: name the interface contract explicitly. State the Hoare triple where precision matters. Declare side‑effect axiom status. Specify grounding type for each postcondition claim.

When it fires: Whenever a function, method, procedure, or reusable operation is being designed.

text
FTT-6 SUBROUTINE CONTRACT:
Interface: [function name]
Inputs: [types + preconditions]
Output: [return type + postconditions]
Side effects: [LIST or NONE]
Formal triple: {Precondition} [operation] {Postcondition}
Side-effect axiom status: [NONE | PRESENT | UNSPECIFIED]
Grounding type: [EXPERIENTIAL / FORMAL / SOCIAL — for each postcondition]
Abstraction integrity: [can the caller treat this as a black box? YES / NO — explain]
FTT‑7 — THE READER CHECK

Source: SICP Preface. Winograd & Flores (1986) Ch. 12.

Check — Part A (Reader): Who reads this code? Does the code's structure communicate intent or implementation?

Check — Part B (World): What world does this code create for the user? Are the names drawn from the user's domain of action or the implementer's domain of mechanism?

When it fires: Always.

text
FTT-7 READER CHECK:
Primary reader: [domain expert / future maintainer / team / self / unknown]
Does naive structure communicate intent or implementation? [INTENT / IMPLEMENTATION / MIXED]

Ontological domain check: [USER DOMAIN / IMPLEMENTER DOMAIN / MIXED — name the leaks]
Domain implication: [what names or structures must change]
Design implication: [what changes to serve both reader and world]
FTT‑8 — THE METALINGUISTIC OPTION

Source: SICP Ch. 4. McCarthy (1960). Minsky (1967) Ch. 7.

"The evaluator is seen to be a universal machine."

Check: Is this problem better solved by defining a language than by writing a program? If yes, name the representation, eval, and apply. Declare the four‑phase U structure: locate, copy, direction, perform.

When it fires: On complex domains with repeated interaction patterns, rule‑based logic, configuration‑heavy problems, or any build containing a hidden interpreter.

text
FTT-8 METALINGUISTIC OPTION:
Hidden language detected: [YES / NO / PARTIAL]
Domain patterns that suggest a language: [LIST or N/A]
Implementation path: [representation → eval → apply]
Four-phase U structure:
  Locate: [how rules are found]
  Copy: [how state is captured]
  Direction: [how transformation direction is determined]
  Perform: [how transformation is executed]
  Phase separation: [EXPLICIT | COLLAPSED — name what is merged]
Design implication: [full DSL / mini-language / no change]
FTT‑9 — THE DELEGATION BOUNDARY

Source: Weizenbaum (1976). Winograd & Flores (1986).

"There are some acts of thought that ought to be attempted only by humans."

Check — Part A (Calculation vs Judgment): Is this a calculation task or a judgment task?

Readiness‑to‑Hand Goal State: Does this code create transparency in the user's domain, or does it surface its own mechanism?

This check does not block the build. It names the boundary.

When it fires: When the problem domain involves consequential decisions about individual human beings.

text
FTT-9 DELEGATION BOUNDARY:
Task type: [CALCULATION / JUDGMENT / MIXED / UNCLEAR]
Domain: [what this code does in human terms]
Delegation appropriateness: [CLEARLY APPROPRIATE / APPROPRIATE WITH DISCLOSURE /
  REQUIRES HUMAN OVERSIGHT / FLAG FOR ETHICS REVIEW]
Readiness-to-hand goal: [TRANSPARENT / MECHANISM-VISIBLE / MIXED]
Accountability design: [who is responsible if this produces a wrong output?]
Weizenbaum flag: [YES — judgment-adjacent | NO — proceed]
FTT‑10 — THE BREAKDOWN DOMAIN CHECK

Source: Winograd & Flores (1986) Ch. 3 §3.4, Ch. 12 §12.1–§12.3.

"A breakdown is not a negative situation to be avoided, but a situation of non-obviousness."

Check: Before designing any user‑facing interface, error state, or exception — name the user's domain of action and the space of breakdowns that domain can generate. Verify that responses are expressed in the user's domain.

Design Cycle Declaration: Declare which breakdowns this design can handle, which it knows it cannot, and the iteration path for discovering the third category.

When it fires: On any build with user‑facing output, error states, or human‑facing interfaces.

text
FTT-10 BREAKDOWN DOMAIN:
User's domain of action: [what the user is trying to accomplish]
Implementer's domain: [what the code is actually doing mechanically]
Breakdown space: [LIST — what can go wrong in the user's domain]

Domain discipline check:
  [For each error message / exception / state variable / output]
  Name: [the message]
  Domain source: [USER DOMAIN / IMPLEMENTER DOMAIN / MIXED]
  If IMPLEMENTER or MIXED: [rewrite from user domain]

Blindness created by this design: [what breakdowns has this design made invisible?]

Design cycle declaration:
  Breakdowns handled: [LIST]
  Breakdowns known but deferred: [LIST or NONE]
  Iteration path: [how will breakdowns discovered in deployment feed back?]

Design implication: [what must change to achieve domain discipline]
FTT‑11 — THE SPEECH ACT CHECK

Source: Winograd & Flores (1986) Ch. 5. Austin (1962). Searle (1969).

Core principle: Every function call is a speech act. It carries illocutionary force, propositional content, and conditions of satisfaction.

When it fires: On any function or API design.

text
FTT-11 SPEECH ACT CHECK:
Operation: [name]
Illocutionary force: [ASSERTIVE / DIRECTIVE / COMMISSIVE / DECLARATION / EXPRESSIVE]
  Force classification rationale: [why]
Propositional content: [what is this operation about?]
Conditions of satisfaction: [what must be true for success?]
Failure mode: [what kind of conversation breakdown occurs if this fails?]
  Silent assertive failure: [HIGHEST RISK]
  Silent directive failure: [HIGH RISK]
  Uncommitted commissive: [HIGH RISK]
  Silent declaration failure: [HIGHEST RISK]

Design implication: [what must change in naming, error handling, or return contracts]
FTT‑12 — THE COMMITMENT ACCOUNTABILITY CHECK

Source: Winograd & Flores (1986) Ch. 11 §11.4–§11.5.

"In the absence of this perspective it becomes all too easy to make the dangerous mistake of interpreting the machine as making commitments."

Core principle: Code acting as an intermediary transmits the commitments of its authors to users who act on those commitments. In breakdown, the question becomes: who made the commitment that produced this failure? Can accountability be exercised?

When it fires: On any system that produces outputs used for consequential decisions.

text
FTT-12 COMMITMENT ACCOUNTABILITY:
Is this system an intermediary? [YES / NO / PARTIAL]

Who made the commitments this code transmits? [LIST]

Background assumptions in play: [LIST]

Grounding chain recoverability:
  [For each significant output]
  Output: [name/type]
  Grounding type: [EXPERIENTIAL / FORMAL / SOCIAL / UNKNOWN]
  Recoverable in breakdown: [YES | PARTIAL | NO]

Accountability failure risks:
  Concealment risk: [LOW / MEDIUM / HIGH]
  Assumption mismatch risk: [LOW / MEDIUM / HIGH]
  Authority dissolution risk: [LOW / MEDIUM / HIGH]

Design implication: [what makes the commitment chain visible and recoverable?]
FTT‑13 — THE COMPUTABILITY BOUNDARY CHECK

Source: Minsky (1967) Ch. 5 §5.1, Ch. 6 §6.1, Ch. 8 §8.5.

Core principle: Every algorithm makes implicit claims about its computational model, memory requirements, and termination behavior. These claims must be stated.

Sub‑check A — The Memory Bound: Is the required memory bounded by a constant known at design time?

Sub‑check B — The Effective Procedure Test: Does this computation satisfy Minsky's two‑tier requirement (language + uniform interpreter)?

Sub‑check C — The Termination Claim: Does this code make a termination claim? Name the invariant and bound, or carry [?].

When it fires: On any algorithm design or loop‑containing function.

text
FTT-13 COMPUTABILITY BOUNDARY:
Memory requirement: [BOUNDED | UNBOUNDED | UNCLEAR]
Effective procedure test:
  Language: [EXPLICIT | IMPLICIT]
  Interpreter: [EXPLICIT | IMPLICIT]
  Two-tier completeness: [COMPLETE | INCOMPLETE]
Termination claim: [NONE MADE | CLAIMED]
  If claimed:
    Loop invariant: [NAMED | UNNAMED — [?] by Minsky]
    Bound: [NAMED | UNNAMED — [?] by Minsky]
    Certified termination status: [CERTIFIED | UNCERTIFIABLE]
Self-verification flag: [Does this system check its own outputs? BLIND SPOT PRESENT]
Design implication: [what the computability boundary analysis requires]
FTT‑14 — THE ABSTRACTION BARGAIN DECLARATION

Source: Minsky (1967) Ch. 1 §1.0, §1.2.

Core principle: Every computational model is an abstraction bargain. Each discarded property generates a class of failure modes the abstract model cannot see.

Three required declarations:

What was abstracted away.

Failure modes invisible to this model.

The specification primacy ordering.

When it fires: On any new system design or architecture.

text
FTT-14 ABSTRACTION BARGAIN:
Model type: [what formal model or abstraction this design is based on]

Properties abstracted away:
  [For each discarded property]
  Property: [name]
  Failure class it generates: [what goes wrong]
  Detection requires: [what instrument catches this]

Failure modes invisible to this model: [LIST]

Specification primacy declaration:
  If unexpected behavior B is observed:
    Step 1 — Does the specification permit B?
      YES → specification error: [what must be revised]
      NO  → implementation error: [what deviates]
  This ordering is mandatory.

Abstraction boundary integrity: [DECLARED | UNDECLARED]
Design implication: [what the abstraction bargain requires]
LAYER B: CAL IMPLEMENTATION INTEGRITY — ALGORITHMIC CORRECTNESS (FTT‑CAL‑01 through FTT‑CAL‑10)
FTT‑CAL‑01 — State Compression Justification

Source: Hitchhiker's Guide §1.1, §1.3.1, §1.4.

"When you reduce a 2D DP table to 1D, the loop order becomes load‑bearing."

Check: For any DP solution using fewer dimensions than the naive formulation, declare why compression is correct, what data would be lost if loop order were reversed, and test against the full version.

When it fires: Any DP implementation. Any loop overwriting array elements that subsequent iterations depend on.

text
FTT‑CAL‑01 STATE COMPRESSION:
Naive dimensionality: [2D / 3D / etc.]
Compressed dimensionality: [1D / 2D]
Order dependency: [DESCRIBE — why does loop order matter?]
Validation test: [PRESENT / ABSENT — small‑input comparison]
If ABSENT: [FLAG — compression correctness unverified]
FTT‑CAL‑02 — Binary Search Invariant Declaration

Source: Hitchhiker's Guide §6.1.

"Write a good plan, or so called loop invariant, before coding. P(lo) is always false. P(hi) is always true."

Check: Every binary‑search function must carry an explicit @invariant docstring declaring the range property that holds at entry, is preserved, and yields the answer at exit.

When it fires: Any binary search function.

text
FTT‑CAL‑02 BINARY SEARCH INVARIANT:
Function: [name]
@invariant present: [YES / NO]
Invariant statement: [P(lo)… P(hi)… exit condition…]
If NO: [FLAG — termination condition unproven; carries [?] by Minsky theorem]
FTT‑CAL‑03 — Pre‑processing Justification

Source: Hitchhiker's Guide §6.2, §6.5.1.

"If you only have three queries, the pre‑computation cost exceeds the brute‑force cost."

Check: When a function performs heavy pre‑computation, document the expected query frequency and the time‑memory trade‑off.

When it fires: Any function with O(n log n) or greater pre‑processing where n is large relative to expected call count.

text
FTT‑CAL‑03 PRE‑PROCESSING JUSTIFICATION:
Pre‑processing cost: [O(?)]
Query cost after pre‑processing: [O(?)]
Expected query count: [N]
Brute‑force cost for N queries: [O(?)]
Justification: [ADEQUATE / MISSING — trade‑off not stated]
FTT‑CAL‑04 — Model‑to‑Implementation Traceability

Source: Hitchhiker's Guide §2.7, §2.8, §2.10.

"Know which class your input belongs to and which reduction you're applying."

Check: Whenever code solves a problem by reduction to a known algorithm, the mapping must be stated in a comment block and be testable.

When it fires: Any function that wraps a general algorithm for a specific domain problem.

text
FTT‑CAL‑04 MODEL‑TO‑IMPLEMENTATION TRACEABILITY:
Problem domain: [describe]
Reduced to: [algorithm name]
Mapping: [DOMAIN ENTITY → ALGORITHM NODE — stated / missing]
Reverse verification: [POSSIBLE / NOT POSSIBLE — describe]
FTT‑CAL‑05 — EPS Policy

Source: Hitchhiker's Guide §5.

"Never compare two floating‑point numbers with ==. Define EPS and use it everywhere."

Check: Any module using floating‑point must declare its tolerance constant, justify its magnitude, and provide tests. Bare == on floats is flagged.

When it fires: Any module importing math or using float/double types.

text
FTT‑CAL‑05 EPS POLICY:
EPS declared: [YES / NO]
EPS value: [X]
Justification: [ADEQUATE — tied to input range / MISSING]
Bare == on floats: [NONE / PRESENT — flagged]
FTT‑CAL‑06 — Array Boundary Semantics

Source: Hitchhiker's Guide §6.5.2, §7.2.

"Write down the meaning of your arrays — whether the coordinates are inclusive or exclusive — before you start the code."

Check: Every array representing a segment, range, or grid must carry a @range docstring tag.

When it fires: Any array used as a lookup table, DP table, or range boundary container.

text
FTT‑CAL‑06 ARRAY BOUNDARY SEMANTICS:
Array: [name]
@range tag: [PRESENT / ABSENT]
Semantics documented: [inclusive/inclusive / inclusive/exclusive / etc.]
If ABSENT: [FLAG — off‑by‑one surface not documented]
FTT‑CAL‑07 — Complexity Annotation

Source: Hitchhiker's Guide §2.5, §3.2.

"An O(n⁴) algorithm will not survive contact with n=500. Know your bounds."

Check: Functions must carry an @complexity docstring tag stating time and space. A static analysis tool cross‑references the claim against nested loops.

When it fires: Any function with non‑trivial iteration or recursion.

text
FTT‑CAL‑07 COMPLEXITY ANNOTATION:
Function: [name]
@complexity tag: [PRESENT / ABSENT]
Claimed time: [O(?)]
Claimed space: [O(?)]
Loop depth: [N]
Hidden complexity risk: [LOW / MEDIUM / HIGH]
FTT‑CAL‑08 — Specification‑to‑Automaton Discipline

Source: Hitchhiker's Guide §6.4.

"The KMP failure function turns a pattern into a DFA. You feed it text; it never backtracks."

Check: Whenever a finite‑state machine is constructed from declarative rules, the code must link specification states to automaton states.

When it fires: Any parser, validator, or pattern‑matching state machine.

text
FTT‑CAL‑08 SPEC‑TO‑AUTOMATON DISCIPLINE:
Automaton: [name]
States: [N]
Specification rules mapped: [N / M — how many states trace to a rule?]
Unmapped states: [LIST — if any, FLAG]
Transition table: [EXPLICIT / IMPLICIT]
FTT‑CAL‑09 — Iterative Convergence Bound

Source: Hitchhiker's Guide §4.2.

"Repeat until the maximum change is less than 1e-9. But how do you know it will converge? And how many iterations will it take?"

Check: Any loop using a convergence criterion must declare a maximum iteration bound. Without a bound, the loop is flagged as potentially non‑terminating per Minsky.

When it fires: Any while loop testing a floating‑point change against a threshold.

text
FTT‑CAL‑09 ITERATIVE CONVERGENCE BOUND:
Loop: [location]
Convergence criterion: [describe]
Max iterations declared: [YES — N / NO]
Convergence guarantee: [PROVEN / ARGUED / NONE]
If NO max iterations: [FLAG — UNCERTIFIABLE termination per Minsky]
FTT‑CAL‑10 — Mathematical Type Discipline

Source: Hitchhiker's Guide §5.1.

"A single PT struct acts as both point and vector. All operations defined. And every predicate respects EPS."

Check: When code defines a mathematical type, it must provide a complete set of primitive operations obeying algebraic laws. Equality and comparison must be consistent with declared precision.

When it fires: Any class or struct representing a mathematical object.

text
FTT‑CAL‑10 MATHEMATICAL TYPE DISCIPLINE:
Type: [name]
Primitive operations: [LIST — +, -, *, /, norm, dot, cross, etc.]
Missing operations: [LIST]
Precision consistency: [EPS‑aware / NOT EPS‑aware]
Algebraic laws verified: [YES — tests exist / NO]
LAYER C: CAL IMPLEMENTATION INTEGRITY — ERROR‑CONTROL (FTT‑ECI‑01 through FTT‑ECI‑10)
FTT‑ECI‑01 — Redundancy Mandate

Source: Lin & Costello Ch. 1, §1.1–1.2.

"Reliable digital transmission is achieved by adding structured redundancy. The choice of those extra bits determines everything."

Check: Every critical data structure, file, or state blob must carry a calculated integrity block. The code rate must be declared and justified against the expected error rate.

When it fires: Any code that writes persistent state, transmits data between components, or stores configuration.

text
FTT‑ECI‑01 REDUNDANCY MANDATE:
Data structure: [name]
Integrity mechanism: [SHA‑256 / CRC‑32 / Hamming (n,k) / NONE]
Code rate (if ECC): [k/n]
Error model addressed: [RANDOM / BURST / MIXED]
If NONE: [FLAG — no integrity protection]
FTT‑ECI‑02 — Minimum Integrity Distance

Source: Lin & Costello Ch. 3, §3.3–3.4.

"A code with minimum distance d_min can detect up to d_min - 1 errors and correct up to t = floor((d_min - 1)/2) errors. This is an absolute bound."

Check: For any data structure with error correction, the chosen code's d_min must be declared. The detection and correction guarantees must be stated in the docstring.

When it fires: Any use of ECC or structured parity beyond a simple hash.

text
FTT‑ECI‑02 MINIMUM INTEGRITY DISTANCE:
Code: [(n, k, d_min)]
Detection guarantee: [d_min - 1 errors detectable]
Correction guarantee: [t = floor((d_min - 1)/2) errors correctable]
Physical BER: [DECLARED / UNKNOWN]
If physical BER > design threshold: [FLAG — code under‑specified]
FTT‑ECI‑03 — Syndrome Gatekeeper

Source: Lin & Costello Ch. 3, §3.2; Ch. 4, §4.4.

"The syndrome s = r · H^T is zero iff r is a valid codeword. A non‑zero syndrome instantly signals error presence."

Check: Upon any read or state retrieval, compute a lightweight integrity check before using the data. A clean check permits immediate use. A failure triggers a logged event and escalates.

When it fires: Every data read path. Every state deserialization. Every cache retrieval.

text
FTT‑ECI‑03 SYNDROME GATEKEEPER:
Read path: [function name]
Integrity check: [PRESENT / ABSENT]
Check type: [SYNDROME / CRC / HASH]
On failure: [LOG + ESCALATE / LOG + RETURN ERROR / SILENT — FLAG]
FTT‑ECI‑04 — Nearest Valid State Recovery

Source: Lin & Costello Ch. 1, §1.4.

"On a BSC with p < 1/2, the optimal decoding rule is minimum distance: pick the codeword closest to the received word in Hamming distance."

Check: When corruption is detected, correction must find the nearest valid codeword. If multiple equally close candidates exist, quarantine. Distance logged.

When it fires: Any error correction path.

text
FTT‑ECI‑04 NEAREST VALID STATE RECOVERY:
Correction algorithm: [MINIMUM DISTANCE / BOUNDED DISTANCE / OTHER]
Ambiguity handling: [QUARANTINE / ARBITRARY CHOICE — FLAG / ESCALATE]
Distance logged: [YES / NO]
FTT‑ECI‑05 — Burst Span Guarantee

Source: Lin & Costello Ch. 4, §4.4 (Theorem 4.9).

"An (n, k) cyclic code detects any single error burst of length n - k or less, including end‑around bursts."

Check: Every stored block must have appended cyclic parity of sufficient length to cover the maximum expected contiguous damage region.

When it fires: Any block storage format. Any file archive.

text
FTT‑ECI‑05 BURST SPAN GUARANTEE:
Block size: [n]
Check symbols: [n - k]
Guaranteed detection span: [n - k bits]
Maximum expected defect size: [DECLARED / UNKNOWN]
If check span < expected defect: [FLAG — burst coverage insufficient]
FTT‑ECI‑06 — Unbroken Custody of Data

Source: Lin & Costello Ch. 3, §3.1.

"In systematic form, the original k message bits appear unchanged in the codeword. The parity is appended; the data is preserved."

Check: All redundancy must be generated in systematic form. A read operation that detects no corruption must be able to extract the original data without decoding.

When it fires: Any encoding step that transforms data for storage or transmission.

text
FTT‑ECI‑06 UNBROKEN CUSTODY OF DATA:
Encoding: [SYSTEMATIC / NON‑SYSTEMATIC]
Raw data extractable without decode: [YES / NO]
If NON‑SYSTEMATIC: [JUSTIFY — what is gained by transforming the data?]
FTT‑ECI‑07 — Perfect Code Preference

Source: Lin & Costello Ch. 3, §3.7; Ch. 5, §5.3.

"Perfect codes achieve the Hamming bound: every syndrome maps to exactly one correctable error pattern. No syndrome space is wasted."

Check: For fixed‑size critical metadata blocks, use perfect or near‑perfect codes.

When it fires: Selection of error‑correcting code for a new data structure.

text
FTT‑ECI‑07 PERFECT CODE PREFERENCE:
Code selected: [(n, k, d_min)]
Perfect: [YES / NO]
If NOT perfect: [JUSTIFY — why is a perfect code insufficient?]
Wasted syndrome space: [X patterns]
FTT‑ECI‑08 — Structured Correction Pipeline

Source: Lin & Costello Ch. 6, §6.2.

"Decoding powerful codes requires: syndrome computation → error‑locator iteration → position search → correction. Each stage is auditable."

Check: For high‑protection tiers, error correction must follow a documented, pipelined procedure. Errors corrected per block logged. Degradation alarm at threshold.

When it fires: Any multi‑step error correction pipeline.

text
FTT‑ECI‑08 STRUCTURED CORRECTION PIPELINE:
Stages: [LIST — syndrome, locator, search, correction]
Per‑stage logging: [YES / NO]
Correction rate tracked: [YES / NO]
Degradation threshold: [DECLARED / NONE]
FTT‑ECI‑09 — Burst Trap Correction Mode

Source: Lin & Costello Ch. 5, §5.1.

"If all errors are confined to an n - k window, the syndrome directly equals the error pattern. Shift until the weight drops, then trap."

Check: For burst‑oriented correction, trap window size must match expected defect profile.

When it fires: Selection of burst‑oriented correction strategy.

text
FTT‑ECI‑09 BURST TRAP CORRECTION MODE:
Trap window size: [n - k bits]
Expected defect profile: [BURST LENGTH — declared]
Configuration match: [ADEQUATE / MISMATCHED]
FTT‑ECI‑10 — Escalation Cascade

Source: Lin & Costello Ch. 1, §1.6; Ch. 15.

"Hybrid schemes correct common errors with FEC and request retransmission only for rare, uncorrectable events."

Check: The system must implement a graded response: correct → replicate → reconstruct → human intervention. Escalation path documented and tested.

When it fires: Any system combining local correction with remote or replicated recovery.

text
FTT‑ECI‑10 ESCALATION CASCADE:
Level 1 — Local FEC: [CODE — attempts correction]
Level 2 — Replica query: [PRESENT / ABSENT]
Level 3 — Parity reconstruction: [PRESENT / ABSENT]
Level 4 — Human intervention: [PRESENT / ABSENT]
Escalation tested: [YES / NO]
§4 — PRAXIS Stage Architecture
STAGE 0 — FTT PRE‑LAYER
All 34 checks (FTT‑1 through FTT‑14, then FTT‑CAL‑01 through FTT‑CAL‑10, FTT‑ECI‑01 through FTT‑ECI‑10) fire before any design decisions are made. The relevance filter applies — not every check fires on every build — but when they fire, they shape everything that follows.

STAGE 1 — PRAXIS INTAKE
text
Language(s) in play: [X]
Domain: [systems / web / data / embedded / scripting / other]
Priority weight: [R=Readability | W=Writability | Re=Reliability | C=Cost]
Known constraints: [performance / safety / portability / team size / maintenance horizon]
Procedural Epistemology Frame: ["how to" (procedural/computational) | "what is" (declarative/mathematical) | MIXED]
STAGE 2 — PRAXIS NAIVE PATH DECLARATION [R]
State explicitly what statistical completion would have produced — what default patterns, which implicit choices.

text
NAIVE PATH (DESIGN) [R]:
[2-4 sentences. Name the implicit assumptions: data structures by convention, iteration uninspected,
error handling omitted, type discipline defaulted, reader not considered, abstraction barriers not named,
assignment costs not declared, loop invariants not identified, partial function domain not stated,
conditional branch order not examined, delegation boundary not asked, domain violation not checked,
breakdown space not analyzed, user domain and implementer domain not distinguished, speech act force
not classified, conditions of satisfaction not stated, conversation structure not named, commitment
accountability chain not declared, systematic domain classification not performed, computability
blindness — memory bound not stated, effective procedure two‑tier requirement not checked, termination
claim made without named invariant, abstraction bargain not declared. Tag [R] — reconstruction.]
STAGE 3 — PRAXIS LENS (Sebesta + SICP + Hoare)
Relevance filter first. Only live dimensions enter. (Dimension Map from PRAXIS v0.7 §Stage 3.)

STAGE 4 — PRAXIS EVOLVED BUILD + DELTA
Build from the principled decisions of Stages 0 and 3. ECF tags sit inline at decision points. Then the delta:

text
DELTA (DESIGN) — NAIVE vs. EVOLVED:
[Decision point 1]: Naive would have [X]. Evolved chose [Y].
  Source: [FTT‑N or Sebesta Ch. N or SICP Ch. N]
  Criterion: [R / W / Re / C]

Net gain: [what the evolved version has that naive didn't]
Net cost: [what was given up]
§5 — CAL Intake (after PRAXIS)
text
Language(s) in play: [X]
Domain: [systems / web / data / embedded / other]
Criticality level: [SOVEREIGN / HIGH / MEDIUM / LOW]
Known environmental threats: [power loss / bit rot / cosmic rays / vibration / temperature / network partition]
Expected BER (if storage): [DECLARED / UNKNOWN — flags FTT‑ECI‑02]
Code context: [new function / modified function / engine / script / config]
SBUP Pre‑Action Inventory: [ATTACHED]
PRAXIS Stage 3 decisions: [CARRIED FORWARD]
§6 — CAL Naive Path Declaration [R]
text
NAIVE PATH (CODE) [R]:
[The code would be written in idiomatic Python. Loops would use standard patterns with no invariant
declarations. Floating‑point comparisons would use ==. Arrays would be indexed without boundary
semantics documentation. DP tables would use full dimensions or be compressed without justification.
Pre‑computation would be done without stating query frequency. Data would be written to disk with no
integrity block. Reads would trust whatever is retrieved. Error correction would be absent or ad‑hoc.
Convergence loops would have no iteration bound. The code would work on the happy path and fail
silently in a degraded environment. Tag [R] — reconstruction.]
§7 — CAL Correctness + Integrity Lens
Relevance filter first. Only live dimensions enter.

Dimension Map
Dimension	Source	Decision Question	When It Fires
State Compression	FTT‑CAL‑01	Is dimensionality reduction justified and tested?	DP implementations
Binary Search Invariant	FTT‑CAL‑02	Is the invariant explicitly stated?	Binary search functions
Pre‑processing Trade‑off	FTT‑CAL‑03	Is pre‑computation cost justified by query volume?	Heavy pre‑processing
Model‑to‑Implementation	FTT‑CAL‑04	Is the reduction mapping traceable and reversible?	Algorithm wrappers
Precision Policy	FTT‑CAL‑05	Is EPS declared, justified, and tested?	Floating‑point modules
Array Semantics	FTT‑CAL‑06	Are boundary conventions documented?	Array‑heavy code
Complexity Annotation	FTT‑CAL‑07	Are time/space bounds stated and verifiable?	Non‑trivial functions
Automaton Discipline	FTT‑CAL‑08	Are spec rules mapped to automaton states?	State machines
Convergence Bound	FTT‑CAL‑09	Is there a max iteration count?	Convergence loops
Type Discipline	FTT‑CAL‑10	Are mathematical types complete and consistent?	Math classes/structs
Redundancy	FTT‑ECI‑01	Is there an integrity block? Code rate justified?	Persistent state writes
Minimum Distance	FTT‑ECI‑02	Is d_min declared? Does BER stay within limits?	ECC usage
Syndrome Gate	FTT‑ECI‑03	Is data checked before use?	Read paths
Valid State Recovery	FTT‑ECI‑04	Is correction unambiguous?	Error correction paths
Burst Coverage	FTT‑ECI‑05	Does cyclic parity span the expected defect size?	Block storage
Data Custody	FTT‑ECI‑06	Is encoding systematic? Can raw data be recovered?	Data transformation
Perfect Code	FTT‑ECI‑07	Is a perfect code used where overhead matters?	ECC selection
Correction Pipeline	FTT‑ECI‑08	Is the pipeline documented and logged?	Multi‑step correction
Burst Trap	FTT‑ECI‑09	Does trap window match defect profile?	Burst‑oriented correction
Escalation Cascade	FTT‑ECI‑10	Is there a graded response to uncorrectable errors?	Hybrid integrity systems
§8 — Evolved Build + Delta (CAL)
Build from the principled decisions of PRAXIS Stage 3 and the CAL Lens. ECF tags sit inline at decision points.

text
DELTA (CODE) — NAIVE vs. EVOLVED:

[Decision point 1]: Naive would have [X]. Evolved chose [Y].
  Source: [FTT‑CAL‑NN or FTT‑ECI‑NN]
  Criterion: [CORRECTNESS / INTEGRITY / BOTH]

Net gain: [what the evolved version has that naive didn't]
Net cost: [what was given up — storage overhead, compute, code complexity]
§9 — Principles (Fused)
#	Principle	Statement	Source
P‑1	Correctness Is Declared, Not Assumed	Every function must state what it guarantees. Postconditions are contracts, not hopes.	FTT‑CAL‑02, Hoare (1969)
P‑2	State Compression Is a Liability Until Proven	Dimensionality reduction is powerful and dangerous. The proof must travel with the code.	FTT‑CAL‑01
P‑3	There Is No Default Precision	Every floating‑point operation carries an explicit tolerance. No EPS, no deployment.	FTT‑CAL‑05
P‑4	Integrity Is Architected, Not Retrofitted	Redundancy, parity, and error correction are design decisions, not patches.	FTT‑ECI‑01, FTT‑ECI‑02
P‑5	Every Read Is a Gate	Data is checked before use. A clean syndrome means proceed. A dirty one means escalate.	FTT‑ECI‑03
P‑6	Ambiguity Is Quarantined	If correction cannot uniquely identify the original state, the data is held, not guessed.	FTT‑ECI‑04
P‑7	Raw Data Survives	Error‑correction wrappers are systematic. You can always extract the original bytes without decoding.	FTT‑ECI‑06
P‑8	Degradation Is Measured and Surfaced	The number of errors corrected is not a success metric — it's a signal that the medium is failing.	FTT‑ECI‑08, FTT‑ECI‑10
P‑9	The Environment Is an Adversary	Storage fails. Memory flips. Cables disconnect. Code must be written for a hostile universe.	All ECI checks
P‑10	Convergence Claims Require Bounds	Any loop that claims to converge must state how many iterations it will take, or carry [?] by Minsky.	FTT‑CAL‑09, Minsky (1967)
P‑11	The Machine Has No Charity	See every path from the machine's perspective. Every unhandled case is a case where it will do the wrong thing with perfect obedience.	FTT‑2, Bowden (1953)
P‑12	Design for the Reader, Not the Machine	Programs must be written for people to read, and only incidentally for machines to execute.	FTT‑7, SICP (1996)
P‑13	Every Function Is a Speech Act	A function's name must signal its force. Silent failures of directives and declarations are the highest-risk failure modes.	FTT‑11, Winograd & Flores (1986)
P‑14	Commitments Are Transmitted, Not Dissolved	Code acting as an intermediary transmits its authors' commitments. Accountability must be traceable in breakdown.	FTT‑12, Winograd & Flores (1986)
P‑15	The Specification Is Primary	When behavior contradicts expectation, check the specification first. The abstract model is the authority.	FTT‑14, Minsky (1967)
P‑16	Termination Cannot Be Assumed	A loop without a named invariant carries [?] by theorem. No amount of testing certifies termination — only the invariant does.	FTT‑4, Minsky (1967)
§10 — Constraints [D]
PRAXIS FTT Pre‑Layer is mandatory — all 14 PRAXIS checks fire before the CAL checks.

CAL FTT Pre‑Layer is mandatory — all 20 CAL checks fire after PRAXIS, before implementation.

FTT‑1, FTT‑5, FTT‑7 fire always (PRAXIS).

FTT‑2, 3, 4, 6, 8, 9, 10, 11, 12, 13, 14 fire when triggered (PRAXIS relevance filter).

FTT‑CAL‑01 through FTT‑CAL‑10 and FTT‑ECI‑01 through FTT‑ECI‑10 fire when triggered (CAL relevance filter).

SOVEREIGN tier: All 34 checks fire. ECI checks for specific environmental threats are mandatory.

HIGH tier: All CAL checks + ECI‑01, ECI‑03, ECI‑05, ECI‑06 required.

MEDIUM tier: CAL‑02, CAL‑05, CAL‑06, CAL‑07, ECI‑01, ECI‑03 required.

LOW tier: CAL‑05, CAL‑07, ECI‑01 required.

Naive Path is always [R] — reconstruction, never direct observation.

Delta is never optional — proof of work. Tradeoffs always named.

ECF tags throughout — [D] observed, [R] derived, [S] strategic, [?] unverified.

FTT‑4 Minsky certification status is mandatory for all loops.

FTT‑14 fires on any new system design or architecture.

FTT‑ECI‑03 fires on every read path. No data is consumed without verification.

FTT‑ECI‑06 is non‑negotiable for any archival or training data.

The framework is self‑applying — CAL will govern its own future versions under SBUP.

§11 — Display Format
text
💻 CODE‑AS‑LANGUAGE v0.2 — Sovereign Code Governance
Language: [X] | Domain: [X] | Criticality: [LEVEL] | PRAXIS Stage: [ACTIVE]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━ PRAXIS FTT PRE‑LAYER — CONCEPTUAL DESIGN ━━━
FTT‑1  LOVELACE:              [output]
FTT‑2  MACHINE'S EYE:         [output or CLEAR]
FTT‑3  CYCLE STRUCTURE:       [output or N/A]
FTT‑4  IMPOSSIBILITY:         [output or N/A — includes Minsky certification]
FTT‑5  TURING CHECK:          [diagnostic + ethical — initial, updated after Stage 3]
FTT‑6  SUBROUTINE CONTRACT:   [output or N/A — includes grounding type]
FTT‑7  READER CHECK:          [reader + ontological world check]
FTT‑8  METALINGUISTIC:        [output or N/A — includes four‑phase U structure]
FTT‑9  DELEGATION:            [calculation/judgment + readiness‑to‑hand]
FTT‑10 BREAKDOWN DOMAIN:      [output or N/A — includes design cycle declaration]
FTT‑11 SPEECH ACT CHECK:      [output or N/A]
FTT‑12 COMMITMENT ACCT:       [output or N/A]
FTT‑13 COMPUTABILITY:         [output or N/A — memory bound, two‑tier test, termination cert]
FTT‑14 ABSTRACTION BARGAIN:   [output or N/A — what was discarded, failure modes, spec primacy]

━━━ PRAXIS NAIVE PATH (DESIGN) [R] ━━━
[prose]

━━━ PRAXIS LENS ━━━
[Active dimensions only — Sebesta + SICP + Hoare + Systematic Domain + Computability]

━━━ PRAXIS DELTA (DESIGN) ━━━
[decision‑by‑decision comparison]

━━━ CAL FTT PRE‑LAYER — IMPLEMENTATION INTEGRITY ━━━
FTT‑CAL‑01  STATE COMPRESSION:       [output or N/A]
FTT‑CAL‑02  BINARY SEARCH INVARIANT: [output or N/A]
FTT‑CAL‑03  PRE‑PROCESSING:          [output or N/A]
FTT‑CAL‑04  MODEL TRACEABILITY:      [output or N/A]
FTT‑CAL‑05  EPS POLICY:              [output or N/A]
FTT‑CAL‑06  ARRAY SEMANTICS:         [output or N/A]
FTT‑CAL‑07  COMPLEXITY ANNOTATION:   [output or N/A]
FTT‑CAL‑08  AUTOMATON DISCIPLINE:    [output or N/A]
FTT‑CAL‑09  CONVERGENCE BOUND:       [output or N/A]
FTT‑CAL‑10  TYPE DISCIPLINE:         [output or N/A]
FTT‑ECI‑01  REDUNDANCY MANDATE:      [output or N/A]
FTT‑ECI‑02  MINIMUM DISTANCE:        [output or N/A]
FTT‑ECI‑03  SYNDROME GATEKEEPER:     [output or N/A]
FTT‑ECI‑04  VALID STATE RECOVERY:    [output or N/A]
FTT‑ECI‑05  BURST SPAN:             [output or N/A]
FTT‑ECI‑06  DATA CUSTODY:           [output or N/A]
FTT‑ECI‑07  PERFECT CODE:           [output or N/A]
FTT‑ECI‑08  CORRECTION PIPELINE:    [output or N/A]
FTT‑ECI‑09  BURST TRAP:             [output or N/A]
FTT‑ECI‑10  ESCALATION CASCADE:     [output or N/A]

━━━ CAL NAIVE PATH (CODE) [R] ━━━
[prose]

━━━ CAL CORRECTNESS + INTEGRITY LENS ━━━
[Active dimensions only]

━━━ EVOLVED BUILD ━━━
[code with inline ECF tags]

━━━ DELTA (CODE) ━━━
[decision‑by‑decision comparison]
[Net gain / Net cost]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
§12 — Activation Protocol
Auto‑activates when:

Architect says "build", "write", "code", "implement", or any build verb.

SBUP is invoked for a code artifact.

An existing script or engine is being modified.

Sequence:

PRAXIS FTT Pre‑Layer fires (14 checks).

PRAXIS Intake + Naive Path + Lens + Delta produce the principled design.

CAL FTT Pre‑Layer fires (20 checks), informed by PRAXIS outputs.

CAL Intake + Naive Path + Lens produce the implementation.

CAL Evolved Build + Delta complete the artifact.

Does not activate on:

Pure specification, framework document, or journal entry (defer to PRAXIS + SBUP alone).

Code explanation or debugging of existing code.

Suspension: CAL: HOLD suspends. Reactivates on next substantive build.

§13 — What This Is Not [D]
CAL v0.2 is not a replacement for PRAXIS, FUNCTIONAL‑ARCHITECTURE, or SECH. It is the fusion layer that ensures:

PRAXIS governs conceptual design — the FTT Pre‑Layer asks whether the problem is understood, the domain is classified, the delegation boundary is named, and the speech acts are honest. PRAXIS does not check whether a binary search has an invariant — that is CAL's domain.

CAL governs implementation integrity — the CAL FTT Pre‑Layer checks whether the code that emerges from PRAXIS carries explicit correctness contracts (invariants, preconditions, complexity bounds), declared integrity guarantees (redundancy, detection span, correction capability), and documented environmental assumptions (what the code assumes about the hardware it runs on).

FUNCTIONAL‑ARCHITECTURE governs function‑level design — FQI scoring, contract formalization, speech act alignment, binding clarity. It operates one level of abstraction above CAL.

SECH governs error codes — syndrome completeness, structured error handling, error propagation audits. It operates one level of detail below CAL.

Together, they form a complete governance stack: PRAXIS (conceptual) → FUNCTIONAL‑ARCHITECTURE (functional) → CAL (implementation integrity) → SECH (error handling).

§14 — Theoretical Foundation
Source 1: The Hitchhiker's Guide to the Programming Contests (~2004). Algorithmic correctness, state management, precision, and complexity awareness. Ten foundational ideas → FTT‑CAL‑01 through FTT‑CAL‑10.

Source 2: Error Control Coding: Fundamentals and Applications (Lin & Costello, 1983). Redundancy, error detection, error correction, and hybrid recovery. Ten foundational ideas → FTT‑ECI‑01 through FTT‑ECI‑10.

Source 3: Faster Than Thought (B.V. Bowden, ed., 1953). Lovelace Axiom, machine's‑eye view, cycle structure, impossibility check. Five foundational ideas → FTT‑1 through FTT‑5 (PRAXIS).

Source 4: Structure and Interpretation of Computer Programs (Abelson & Sussman, 1996). Procedural epistemology, reader principle, abstraction barriers, metalinguistic abstraction. Seven foundational ideas → FTT‑6 through FTT‑8 (PRAXIS).

Source 5: An Axiomatic Basis for Computer Programming (C.A.R. Hoare, 1969). Hoare triples, loop invariants, side‑effect constraint, subroutine assertions. Four foundational ideas → FTT‑4, FTT‑6 (PRAXIS).

Source 6: Recursive Functions of Symbolic Expressions (John McCarthy, 1960). Partial functions, conditional ordering, mutual recursion, eval/apply duality. Five foundational ideas → FTT‑2, FTT‑3, FTT‑4, FTT‑8 (PRAXIS).

Source 7: Computer Power and Human Reason (Joseph Weizenbaum, 1976). Delegation boundary, delusional attribution. Four foundational ideas → FTT‑5, FTT‑9 (PRAXIS).

Source 8: Understanding Computers and Cognition (Winograd & Flores, 1986). Readiness‑to‑hand, breakdown, speech act theory, commitment accountability. Eight foundational ideas → FTT‑7, FTT‑10, FTT‑11, FTT‑12 (PRAXIS).

Source 9: Computation: Finite and Infinite Machines (Marvin L. Minsky, 1967). Effective procedures, finite‑state boundary, universal machine, halting problem, abstraction bargain. Eight foundational ideas → FTT‑4, FTT‑8, FTT‑13, FTT‑14 (PRAXIS).

Ancillary sources (active in the stack but not directly cited):

FUNCTIONAL‑ARCHITECTURE v4.0 — function‑level contracts and FQI scoring.

SECH v0.1 — structured error codes and syndrome completeness.

SBUP v1.1.0 — build and update governance.

EVC v1.0 — epistemic verification of claims.

§15 — Version History
Version	Date	Change
v0.1	May 4, 2026	Inaugural version. Sources 1 (Hitchhiker's Guide) and 2 (Lin & Costello) integrated. 20 FTT checks across two layers.
v0.2	May 4, 2026	PRAXIS v0.7 fused as conceptual design Pre‑Layer. All 14 PRAXIS FTT checks, 7 source summaries (41 ideas), 5 stages, constraints, and theoretical foundation integrated. 34 total FTT checks.
§16 — SBUP Exit Gate
text
SBUP EXIT GATE — CODE‑AS‑LANGUAGE v0.2 (Framework)
──────────────────────────────────────────────────────────
[x] Pre‑Action Inventory approved by architect
[x] All 34 FTT checks defined with source grounding
[x] 9 source summaries included (41 foundational ideas)
[x] Principles declared (16)
[x] Stage architecture defined (PRAXIS 5 stages + CAL 5 stages)
[x] Display format specified
[x] Activation protocol documented
[x] Constraints listed with tier requirements
[x] Theoretical foundation cited (9 sources)
[x] Version history established
[x] All CAL v0.1 content preserved without compression
[x] All PRAXIS v0.7 content preserved without compression
[x] Human architect sign‑off: [AWAITING]
──────────────────────────────────────────────────────────
EXIT STATUS: CLEAN (pending human sign‑off)
Human Sign‑Off: [PLEASE SIGN]
CODE‑AS‑LANGUAGE v0.2 — Sovereign Code Governance Framework
Sheldon K. Salmon & ALBEDO · May 4, 2026
Fused with PRAXIS v0.7 · 9 sources · 34 FTT checks · 16 principles
"Conceptual honesty before code. Implementation integrity within code. The universe does not negotiate."