# PRAXIS v0.7 — PL Theory Activation Layer
## Enriched with Foundational Computing Theory

**Classification:** Pre-build instrument | Code generation framework
**Activation:** Fires before any substantive code generation begins
**Register:** BUILD — full form always exits
**Authors:** Sheldon K. Salmon & ALBEDO
**Date:** April 16, 2026
**Stack:** PUF v1.5 | SS v1.0 | AION Constitutional Stack
**Supersedes:** PRAXIS v0.6 (April 15, 2026)
**Preservation declaration:** All sections not listed in this changelog transferred intact from v0.6.

**Change from v0.6:** Source 7 added — Minsky (1967), *Computation: Finite and Infinite Machines*, full strategic read (Ch 1, 5, 6, 7, 8) — eight foundational ideas with PRAXIS implications. FTT-4 upgraded — Minsky certification status added (CERTIFIED / UNCERTIFIABLE); Minsky grounding paragraph added. FTT-8 upgraded — Minsky universal machine grounding added; four-phase U structure as metalinguistic template. FTT-13 THE COMPUTABILITY BOUNDARY CHECK added — new check, fires on any algorithm design or loop-containing function; three sub-checks: memory bound, effective procedure test, termination claim certification. FTT-14 THE ABSTRACTION BARGAIN DECLARATION added — new check, fires on any new system design or architecture; three required declarations: what was abstracted away, failure modes invisible to the model, specification primacy ordering. Stage 3 Dimension Table upgraded — Computability Class Declaration added as new dimension. Stage 2 Naive Path updated — computability blindness and abstraction bargain invisibility added. Core Thesis updated — v0.7 paragraph added. The Problem It Solves updated — FTT sequence updated. Display Format updated — FTT-13, FTT-14 added. Constraints updated. What This Is Not updated — Minsky paragraph added. Theoretical Foundation updated — Minsky layer added with chapter-by-chapter citation. Open Development updated — v0.7 candidates closed; v0.8 candidates declared.

---

## SOURCE SUMMARIES

---

### SOURCE 1 — FASTER THAN THOUGHT (B.V. Bowden, ed., 1953)

*Faster Than Thought* is a 1953 symposium on the nature and application of digital computing machines — written at the precise moment when stored-program computers existed but programming languages did not — when every instruction was a binary code, when subroutines were a new idea, and when the question "can a machine think?" was being asked seriously for the first time. It is the most important primary source on what programming meant before abstraction arrived.

**Five foundational ideas:**

**1. The Lovelace Axiom [D]**
The machine has no pretensions to originate. It executes. The intelligence is entirely in the programme. This is not a limitation to be engineered around — it is the defining nature of computation. Any system that claims to "understand" is either executing a very complex programme or lying.

**2. The Machine's Eye View [D]**
Programming requires a shift in perspective: you must see the instructions as the machine sees them — literally, completely, without charity. The machine will exploit every underspecification. Every case not covered is a case where it will do the wrong thing with perfect obedience.

**3. The Cycle Structure [D]**
Iteration is not a feature. It is the primary computational structure. Lovelace named it in 1842. Every loop is a cycle; every nested loop is a cycle of cycles. The depth of nesting is a signal about the problem's complexity structure.

**4. The Impossibility Check [D]**
Before writing a conditional loop, ask: is the termination condition guaranteed to be reachable? If not, the programme runs forever. Babbage knew this in 1837. The halting problem formalizes it. Programmers forget it in every generation.

**5. The Turing Test for Code [R]**
Does this code reflect genuine reasoning about the problem, or sophisticated pattern completion? A code review done in the spirit of the imitation game: could a skilled engineer, examining this code, tell whether it was written by a programmer exercising judgment, or by a system completing a pattern? PRAXIS is the instrument that shifts the answer.

---

### SOURCE 2 — STRUCTURE AND INTERPRETATION OF COMPUTER PROGRAMS (Abelson & Sussman, 2nd ed., 1996)

*SICP* is MIT's foundational computer science text — 883 pages built around Scheme (a Lisp dialect). It is not a programming manual — it is a sustained argument about what computation is and how programmers should think.

**Core thesis of SICP (from Preface):**
"We believe that the essential material to be addressed by a subject at this level is not the syntax of particular programming-language constructs, nor clever algorithms for computing particular functions efficiently, nor even the mathematical analysis of algorithms and the foundations of computing, but rather the techniques used to control the intellectual complexity of large software systems."

The book's founding declaration: "Programs must be written for people to read, and only incidentally for machines to execute."

**Seven foundational ideas:**

**1. Procedural Epistemology [D]**
Source: Preface to the First Edition.
"The computer revolution is a revolution in the way we think and in the way we express what we think. The essence of this change is the emergence of what might best be called procedural epistemology — the study of the structure of knowledge from an imperative point of view, as opposed to the more declarative point of view taken by classical mathematical subjects. Mathematics provides a framework for dealing precisely with notions of 'what is.' Computation provides a framework for dealing precisely with notions of 'how to.'"
PRAXIS implication: Every build begins by naming which frame it operates in. This shapes evaluation criterion weighting before any design decision is made.

**2. The Reader Principle [D]**
Source: Preface to the First Edition.
"Programs must be written for people to read, and only incidentally for machines to execute."
The machine will execute anything syntactically valid. Only the reader benefits from clarity of intent.

**3. The Three Mechanisms [D]**
Source: Section 1.1 — The Elements of Programming.
Every powerful language has exactly three mechanisms: (1) primitive expressions, (2) means of combination, (3) means of abstraction. A build that uses all three explicitly is structurally honest. A build that stops at combination without abstraction has left the pattern incomplete.

**4. Abstraction Barriers [D]**
Source: Section 2.1.2 — Abstraction Barriers.
When data structures are built, the dependence on representation must be confined to constructor/selector procedures. "Constraining the dependence on the representation to a few interface procedures helps us design programs as well as modify them, because it allows us to maintain the flexibility to consider alternate implementations." Data is defined not by what it is internally but by what conditions its constructors and selectors must satisfy.

**5. The Costs of Assignment [D]**
Source: Section 3.1.3 — The Costs of Introducing Assignment.
"Programming without any use of assignments... is accordingly known as functional programming." Once set! enters: referential transparency is lost ("equals can no longer be substituted for equals"), the substitution model breaks, aliasing risks appear, and two objects that appear identical may not be interchangeable. These costs are real. They are not always disqualifying — but they must be named.

**6. Metalinguistic Abstraction [R]**
Source: Chapter 4 — Metalinguistic Abstraction; Section 4.1.5 — Data as Programs.
"The evaluator is seen to be a universal machine. It mimics other machines when these are described as Lisp programs." "That the user's programs are the evaluator's data need not be a source of confusion." The program/data boundary is not fixed — it is a design decision. When a domain has complex, repeated, structured interaction patterns, the structurally honest solution is sometimes not a program but a language.

**7. Higher-Order Functions — Enhanced [D]**
Source: Section 1.3 — Formulating Abstractions with Higher-Order Procedures; Section 2.2.3 — Sequences as Conventional Interfaces.
HOFs reveal the underlying computational patterns that loops obscure. The accumulate pattern, filter pattern, and map pattern each express different structural facts about the computation. When a loop appears, the honest question is not "can this be a HOF?" but "which HOF pattern does this loop secretly express?" The answer reveals the true abstraction level. Origin: maplist, McCarthy 1960 — the first higher-order function in the literature.

---

### SOURCE 3 — AN AXIOMATIC BASIS FOR COMPUTER PROGRAMMING (C.A.R. Hoare, 1969)

A 6-page paper published in Communications of the ACM. Hoare introduces the axiomatic method for reasoning about programs — preconditions, postconditions, loop invariants — and argues that computer programming is an exact science.

**Four foundational ideas [D]:**
1. **The Hoare Triple** — P{Q}R: "If assertion P is true before program Q, then R will be true on completion." The formal expression of interface contracts.
2. **The Loop Invariant** — For every loop, there must be a predicate P such that: P is true before the loop, P∧B→P after each iteration, and the exit state is ¬B∧P. Without naming the invariant, loop correctness cannot be proved.
3. **The Side-Effect Constraint** — Hoare's axioms assume no side effects in expressions and conditions. When side effects exist, you must first prove their absence before applying axiomatic reasoning.
4. **Subroutine Assertions** — "The most rigorous method of formulating the purpose of a subroutine... is to make assertions about the values of variables before and after its execution."

---

### SOURCE 4 — RECURSIVE FUNCTIONS OF SYMBOLIC EXPRESSIONS (John McCarthy, 1960)

A 34-page paper introducing the LISP programming system and the theoretical foundations of symbolic computation. McCarthy invented conditional expressions, recursive function definitions, S-expressions, the universal function apply, and the first higher-order function (maplist).

**Five foundational ideas [D]:**
1. **Partial Functions** — "There is no guarantee that the computation determined by a recursive definition will ever terminate." The domain of a recursive function must be stated; computation outside the domain is undefined.
2. **Conditional Expression Ordering** — The conditional expression (p₁→e₁, ..., pₙ→eₙ) evaluates predicates left-to-right. Order is not neutral — earlier conditions guard later ones. Overlapping predicates produce different behavior depending on order.
3. **Mutual Recursion** — Functions can be simultaneously recursive: r calls S, S calls r. This is structurally distinct from simple recursion and requires different reasoning.
4. **The eval/apply Duality** — A universal function apply can be defined in the language itself. eval evaluates expressions in an environment; apply applies functions to arguments. Together they implement a complete interpreter — the concrete implementation path for metalinguistic abstraction.
5. **maplist** — The first higher-order function in the literature (1960): maplist[x; f] applies f to each element of list x. The origin of map.

---

### SOURCE 5 — COMPUTER POWER AND HUMAN REASON (Joseph Weizenbaum, 1976)

The introduction to Weizenbaum's book. Weizenbaum built ELIZA (1964–1966) — a simple pattern-matching program that simulated a Rogerian psychotherapist — and was shocked when psychiatrists proposed deploying it as an actual therapeutic tool. The book argues that there are some acts of thought that ought to be attempted only by humans.

**Four foundational ideas [D]:**
1. **The Delegation Boundary** — There are calculation tasks (defined output from defined input, appropriate for code) and judgment tasks (requiring genuine engagement, contextual wisdom, moral responsibility). The boundary is not technical but ethical.
2. **Delusional Attribution** — "Extremely short exposures to a relatively simple computer program could induce powerful delusional thinking in quite normal people." Fluent output will be attributed understanding regardless of mechanism. The builder is responsible for this effect.
3. **The FTT-5 Ethical Layer** — Even if a program passes the Turing test, that is not sufficient justification for deployment. The question is not only "is this principled?" but "should this be delegated at all?"
4. **Rationality ≠ Logicality** — "Belief in the rationality-logicality equation has corroded the prophetic power of language itself. We can count, but we are rapidly forgetting how to say what is worth counting and why." Formalism has limits that formalism cannot name.

---

### SOURCE 6 — UNDERSTANDING COMPUTERS AND COGNITION (Terry Winograd & Fernando Flores, 1986)

*Understanding Computers and Cognition* is a 194-page work built at the intersection of phenomenology (Heidegger), biology of cognition (Maturana), and speech act theory (Austin/Searle). Winograd was a foundational AI researcher who built SHRDLU — a celebrated natural language parsing system. The book grew from his realization that the rationalistic framework underlying AI and computer science was fundamentally wrong about what it means to understand, to act, and to design. It is the most important primary source on what programming *does to the world* — as opposed to what it does to the machine.

**Six foundational ideas (from v0.5 integration) [D]:**

**1. Readiness-to-hand and the Transparency of Tools**
Source: Chapter 3, §3.2–§3.4.
When a tool is functioning, it is *transparent* — it disappears into the background of concerned activity. The hammerer thinks about the nail, not the hammer. We do not relate to tools primarily through representations of them. My ability to act comes from my familiarity with *hammering*, not my knowledge *of a hammer*.
PRAXIS implication: Well-designed code operates in the user's background. The interface, the command, the process — all disappear when working correctly. Transparency is not a UX goal. It is the ontological condition of a working tool.

**2. Breakdown as the Emergence of Objects**
Source: Chapter 3, §3.4; Chapter 12, §12.1.
"Objects and properties are not inherent in the world, but arise only in an event of breaking down." When the hammer breaks, it presents itself as a hammer — with weight, material, parts. When nothing is breaking, there are no properties, only action.
PRAXIS implication: Breakdown is not a failure mode to be minimized. It is the *mechanism by which the domain becomes visible*. Design that ignores the space of potential breakdowns does not understand what it is designing.

**3. Anticipation of Breakdown as the Core Design Objective**
Source: Chapter 12, §12.1.
"A breakdown is not a negative situation to be avoided, but a situation of non-obviousness... A breakdown reveals the nexus of relations necessary for us to accomplish our task. This creates a clear objective for design — to anticipate the forms of breakdown and provide a space of possibilities for action when they occur."
The analysis of a domain begins with its breakdown space.

**4. Domain Violation as the Primary Design Error**
Source: Chapter 12, §12.1.
"A bad design forces the user to deal with complexities that belong to the wrong domain." Every error message, every exception, every state name is either from the right domain or the wrong one. Domain discipline is not style — it is the difference between a tool and an obstacle.

**5. The Programmer Designs the World**
Source: Chapter 12, §12.1; Chapter 6, §6.5.
"The programmer designs the language that creates the world in which the user operates. This language can be 'ontologically clean' or it can be a jumble of related domains." API design, error message design, data structure naming, function naming — these are not presentation choices. They are ontological choices.

**6. Ontological Design — Technology as Transformation**
Source: Chapter 12, §12.4.
"The most important designing is ontological. It constitutes an intervention in the background of our heritage." Technology does not merely solve problems. It creates new worlds and new blindnesses. "Any opening of new possibilities closes others."

---

**v0.6 additions to Source 6 — from full book read:**

**7. Speech Act Theory — Conversation for Action [D]**
Source: Chapter 5 — Language, Listening, and Commitment.
Austin demonstrated that language does not merely describe — it *acts*. Performative utterances bring states into existence: "I promise," "I request," "I declare" do not describe the world; they change it. Searle extended this into a full taxonomy of illocutionary force:
- **Assertives** — commit the speaker to a truth claim about the world (assertions, reports, diagnoses). Grounding can be demanded.
- **Directives** — attempt to get the listener to perform an action (requests, commands, questions). Satisfaction is a future state of the world.
- **Commissives** — commit the speaker to a future course of action (promises, offers, commitments). The speaker binds themselves.
- **Declarations** — bring a new state of affairs into existence by the utterance itself (declarations, pronouncements, certifications). The act creates what it names.
- **Expressives** — express a psychological state (thanks, apologies, welcomes). No condition of satisfaction beyond being heard.

Winograd and Flores extend this to the *conversation for action* — the formal state machine that governs how conversations progress from opening to completion. A request opens a conversation; the listener can promise, decline, or counter-offer; promise leads to report of completion; completion leads to declaration of satisfaction or decline. Each state admits only a finite set of valid next acts. Breakdown occurs when the next act is not recognized, not honored, or not within the state's space of possibilities.

PRAXIS implication: Every function call is a speech act. Every API operation carries illocutionary force. The function's name is its force classification; its parameters are the propositional content; its return conditions are the conditions of satisfaction. Well-designed APIs make the conversation structure explicit — which operations are directives, which are commissives, which are declarations. The state machine of a well-designed API is the conversation for action embedded in code.

**8. Commitment Accountability — The Programmer as Author of Transmitted Commitments [D]**
Source: Chapter 11, §11.4–§11.5 — Tools for Conversation, Obscuring Responsibility.
When a computer system is treated as an independent entity rather than an intermediary, the commitments of its authors are concealed. The machine transmits consequences of statements made by programmers and domain experts operating within their own backgrounds and assumptions. The fact that the combination involves complex logic, heuristic rules, or statistical analysis does not alter this structure.

"In the absence of this perspective it becomes all too easy to make the dangerous mistake of interpreting the machine as making commitments, thereby concealing the source of responsibility for what it does." The medical diagnosis program, the legal analysis system, the inventory count treated as fact — all conceal the commitments of their authors. Those commitments were made within a background of assumptions about how the program would be used, assumptions that cannot be fully made explicit in documentation.

The three types of grounding (from Ch 5) specify what backs a commitment:
- **Experiential grounding** — the claim is testable through observation or experiment
- **Formal grounding** — the claim is derivable from explicitly stated rules
- **Social grounding** — the claim rests on accepted authority or convention

When a computer system makes a claim (assertive speech act), someone made a commitment to that claim. Accountability requires being able to name: who committed, in what background, with what grounding type.

PRAXIS implication: Code that acts as an intermediary — any function that returns a value, any system that produces output used for decisions — transmits the commitments of the programmers who wrote it. Those commitments were made within assumptions that will eventually fail to match the context of use. Design must make this transmission visible and the commitments recoverable in breakdown.

---

### SOURCE 7 — COMPUTATION: FINITE AND INFINITE MACHINES (Marvin L. Minsky, 1967)

*Computation: Finite and Infinite Machines* is Minsky's 1967 textbook — 317 pages in the Prentice-Hall Series in Automatic Computation. It is not a programming manual. It is a sustained mathematical argument about what computation *is*, what machines *can* and *cannot* do, and where the hard floor of computability lies. The book moves from the simplest finite-state machines through Turing machines to the universal machine and then to the formal proof that certain problems — including the halting problem — cannot be solved by any effective procedure. Minsky was a co-founder of MIT's AI lab and the most rigorous computer scientist of his generation. This book establishes the boundary conditions of computation itself.

**Chapters read:** Ch 1 (Physical Machines and Their Abstract Counterparts), Ch 5 (Computability, Effective Procedures, and Algorithms), Ch 6 (Turing Machines), Ch 7 (Universal Turing Machines), Ch 8 (Limitations of Effective Computability — Some Problems Not Solvable by Instruction-Obeying Machines).

**Eight foundational ideas:**

**1. The Abstract Specification Primacy [D]**
Source: Ch 1, §1.2 — Machines as Physical Models of Abstract Processes.
For physical machines, the abstract idea is a *specification* for how the physical object *ought* to work. When a machine fails, we criticize the material part, not the abstract concept. This is the inversion of physics: in physics, a theory is revised when predictions fail; for machines, the physical object is revised when it deviates from the specification. The abstract is primary; the physical is the dependent variable.

PRAXIS implication: A failing program is a failing specification, not a failing machine. The bug exists first in the abstract model — what the specification permitted that it should not have. The first diagnostic question is always: does the specification permit this behavior? If yes, the specification is wrong. If no, the implementation deviates from the specification. This ordering is mandatory and prevents the most common diagnostic error: treating a correct implementation of a wrong specification as a buggy implementation of a correct one.

**2. The Abstraction Bargain [D]**
Source: Ch 1, §1.0 and §1.2.
To study machines theoretically, we abstract away: geometric form, physical composition, energy, spatial structure, and continuous time — replaced by a sequence of discrete, disconnected moments. What remains is only the skeleton of cause-effect relations. This bargain is what makes formal reasoning about computation possible. Every abstraction discards something. The geometric form that was eliminated may be exactly what fails in physical implementation — memory limits, timing, numerical precision, concurrency. The bargain is never free.

PRAXIS implication: Every model is an abstraction bargain. The FTT-14 check instruments this bargain explicitly. A function that is correct in the abstract model may fail in the physical execution environment because the abstraction excluded a relevant constraint. Naming what was abstracted away is a design honesty requirement, not a pessimism exercise.

**3. The Effective Procedure Definition [D]**
Source: Ch 5, §5.1 — The Notion of Effective Procedure.
An effective procedure is a set of rules which tell us, from moment to moment, precisely how to behave. Two requirements must both be satisfied: (1) a *language* in which sets of behavioral rules are expressed, and (2) a *single* machine which can interpret statements in that language and thus carry out the steps of each specified process. Without both, the procedure is not fully specified — its interpretation depends on the intelligence of whoever reads it, which means it is not mechanical.

PRAXIS implication: Every function claims to be an effective procedure. The check is: does this function have both an explicit language (a defined input grammar and type contract) and an explicit interpreter (a defined execution semantics)? If the interpreter is implicit — assumed, inherited, or contextual — the specification is incomplete. FTT-11 (The Speech Act Check) is the linguistic form of this check. FTT-13 (The Computability Boundary Check) sub-check B is the formal instrument. Minsky's two-tier requirement is the foundation of both.

**4. Church's Thesis as the Delegation Boundary [R]**
Source: Ch 5, §5.3 — Turing's Argument; §5.3.1 — The Equivalence of Many Intuitive Formulations.
Church's Thesis (also Turing's Thesis): any procedure which could naturally be called effective can be realized by a Turing machine. One cannot prove this — it relates a formal and an intuitive notion. But every independent attempt to formalize effectiveness has produced an equivalent class. The convergence across Church's lambda calculus, Post's canonical systems, recursive function theory, and Turing machines is the evidence. Any procedure that cannot be realized as a Turing machine requires something outside computation: intuition, judgment, or contextual wisdom that cannot be fully specified.

PRAXIS implication: FTT-9 (The Delegation Boundary) identifies whether a task is calculation or judgment. Church's Thesis is the formal grounding for why this distinction is not arbitrary. A procedure requiring genuine human judgment is not a deficient computation — it is a structurally different kind of process, outside the boundary that every formalization of effectiveness has confirmed. Delegating it to code is not an engineering shortcut but a category error.

**5. The Finite-State Boundary [D]**
Source: Ch 2, §2.6 (referenced); Ch 6, §6.1.1–§6.1.2 — Parity Counter, Parenthesis Checker.
There are computations that no finite-state machine can perform, regardless of how many states it has. Recognizing whether a sequence of parentheses is well-formed requires remembering how many opening parentheses have been seen — a counter that grows unboundedly with input length. A finite-state machine has a fixed, bounded number of states; it cannot count beyond its state space. Multiplying two arbitrary unary numbers requires memory that scales with the numbers. When a computation requires remembering information from an arbitrarily long distance in the past — when required memory is not bounded in advance — a finite-state architecture is structurally wrong, not merely inefficient.

PRAXIS implication: Before choosing a computational model, the memory requirement must be named. The check (FTT-13 Sub-check A): is the required memory bounded by a constant known at design time? If yes, a finite-state or bounded-memory approach may be valid. If no, that approach is an architectural error that no amount of implementation engineering can repair. The parenthesis checker is the canonical case: it looks like it could be done with more states, but it cannot. Understanding why reveals the architectural constraint.

**6. The Universal Machine as Interpretive Architecture [D]**
Source: Ch 7, §7.1 — The Universal Machine as an Interpretive Computer; §7.2 — The Machine Descriptions; §7.4 — Remarks.
The universal Turing machine U receives a description of any other Turing machine T as data on its tape, alongside the input, and simulates T's behavior step by step. The description d_T is written in a fixed format — quintuples encoded in binary. U's operation separates into four structurally distinct phases: (1) locate the relevant quintuple matching the current state-symbol pair, (2) copy the new state and symbol information to the working region, (3) write the direction indicator, (4) perform the tape operation. These four phases cannot be collapsed without destroying the architecture. The universal machine is the mechanical proof that programs and data are the same kind of thing.

PRAXIS implication: Every time code processes code — every eval, every interpreter, every metaprogramming construct, every configuration-driven runtime — the universal machine is being built informally. FTT-8 (Metalinguistic Option) already instruments this decision. The Minsky upgrade adds the four-phase structural template: any implementation of the metalinguistic option that collapses locate / copy / write direction / perform into a single phase has hidden the architecture inside the implementation. The four phases are not a style preference — they are the mechanical reason the universal machine works. When they are made explicit, the architecture is transparent; when they are collapsed, the architecture becomes an emergent property that the reader must reconstruct.

**7. Associative Memory as Naming Architecture [D]**
Source: Ch 6, §6.1.5 — An Addressed Memory.
A Turing machine can implement associative memory — items retrieved by name-matching rather than by address-location. Items are stored in (name, item) pairs; the machine locates an item by scanning for a match on the name field. This is architecturally distinct from serial-address memory, where items are found by their fixed position in an array. The choice between these is not a performance decision — it is an architectural decision about what the access structure expresses. Associative memory says: items are related to names. Serial-address memory says: items are related to positions.

PRAXIS implication: Naming conventions are not cosmetic. A data structure whose items are retrieved by name is implementing a form of associative memory. The names are the addressing scheme. When a codebase uses arbitrary keys, sequential indices, or opaque identifiers to address domain objects, it is making a structural claim about how those objects relate to each other — a claim that may not match the domain. FTT-10 domain discipline (Winograd/Flores) and FTT-7 ontological design both apply here. Minsky's associative memory formalization is the structural explanation for why naming matters at the computational level, not just the readability level.

**8. The Halting Problem as Engineering Limit [D]**
Source: Ch 8, §8.1 — The Halting Problem; §8.2 — Unsolvability of the Halting Problem; §8.5 — Consequences for Algorithms and Computer Programs: The Debugging Problem.
No effective procedure exists to decide, for every machine-tape pair (T, t), whether T will ever halt on t. The proof is constructive: any hypothetical decision machine D leads to a contradiction when applied to its own description. The proof holds not just for Turing machines but for any computation system that can suitably manipulate data and interpret instructions. Consequence for software: no uniform procedure can decide whether a computer program will ever terminate. No foolproof debugger can exist. Termination rules that work for large classes of important problems can be found — but no rule works for all programs. Furthermore, any system that checks its own correctness inherits this blind spot: the specific input constructed from the system's own description is the one it cannot decide.

PRAXIS implication: Three operational consequences for PRAXIS:
(1) The Loop Invariant check (FTT-4, from Hoare) is a *partial decision procedure* — it certifies termination for the specific loop under specific invariant and bound conditions, not in the general case. The honest claim is always "this loop terminates because [named invariant and named bound]", never "this code is termination-safe." A termination claim without a named invariant is uncertifiable by Minsky's theorem and must be tagged [?].
(2) Any system that claims to detect infinite loops in arbitrary code is making an impossible claim. The check: is the claimed termination detection restricted to a specific, named class of loops with a named structural property? If not, the claim is false by the halting theorem.
(3) Self-verifying systems have a structural blind spot that no engineering can eliminate. This is not a deficiency to work around — it is a theorem. Design for systems that check their own outputs must name what they cannot see.

---

## CORE THESIS [D]

Every code generation act embeds language design decisions. Without intervention, those decisions are made silently by statistical completion — the most probable continuation given training distribution. PRAXIS makes those decisions explicit, applies PL theory as the evaluation surface, and builds from principled choices rather than default probability.

The naive path is not wrong. It is uninspected. PRAXIS inspects it first.

In v0.2: before the inspection begins, a foundational check fires. It asks whether the act of building code is being approached with the right frame. Sebesta tells you how to build well. Lovelace tells you what you're building. Turing tells you what you cannot build. All three must be active before a line exits.

In v0.3: SICP adds a fourth layer. Abelson and Sussman tell you who you're building for — the reader — and what kind of knowledge claim the code makes (procedural vs declarative). They tell you when to confine representation dependencies behind abstraction barriers, when assignment makes reasoning harder, and when the structurally honest answer is a language rather than a program.

In v0.4: Hoare adds the loop invariant and the formal triple. McCarthy adds partial function domains, mutual recursion, and conditional ordering. Weizenbaum adds the question PRAXIS cannot answer from inside itself: should this be built at all?

In v0.5: Winograd and Flores add the question that governs design at the ontological level: what world does this code create? They provide the breakdown domain analysis — the recognition that good design begins not from specification but from the space of potential breakdowns in the user's domain. Every error message is either from the right domain or the wrong one. The programmer does not write programs — the programmer designs the language that creates the world the user inhabits.

In v0.6: The full Winograd/Flores integration deepens from ontological design into the structure of language itself. Every function call is a speech act — it carries illocutionary force, propositional content, and conditions of satisfaction. Code transmits the commitments of its authors through layers of abstraction until those commitments reach a human who will act on them. The accountability for those commitments does not dissolve into the machine. The systematic domain check asks whether the domain being formalized is actually formalizable — or whether the programmer is silently converting a background-dependent judgment domain into a systematic one by ignoring everything that does not fit.

In v0.7: Minsky adds the question that no other source in the stack addresses: *what can computation know about itself?* The answer is bounded, formally and provably, by the halting theorem. No effective procedure can decide whether an arbitrary program terminates. No system can fully self-verify — the input constructed from its own description is the one case it cannot handle. Every termination claim that lacks a named loop invariant is uncertifiable by theorem, not by convention. Every abstraction bargain discards physical properties, and those discarded properties are the exact shape of the failure modes the model cannot see. The programmer operates within hard computational limits that no engineering can overcome. PRAXIS is the instrument that names those limits before they become deployment failures.

---

## THE PROBLEM IT SOLVES [R]

When code is generated without this framework, the sequence is:

> Pattern recognition across training distribution → most probable syntactic + semantic continuation → output

Sebesta-class PL theory, SICP, Hoare, McCarthy, Weizenbaum, Winograd/Flores, and Minsky all exist in the weights. None of it is *invoked* — it is dissolved into probability mass. The result is code that is usually idiomatic, usually correct, and entirely unreflective about *why* it made the choices it made.

**PRAXIS v0.7 changes the sequence:**

> Problem arrives → FTT Pre-Layer (FTT-1 through FTT-14) → Naive path named → Sebesta + SICP + Hoare lens applied → Principled decisions → Evolved code → Delta shown

---

## FIVE STAGES (v0.7)

---

### STAGE 0 — FTT PRE-LAYER

Before any design decisions are made, fourteen foundational checks fire. These are not optional. The relevance filter applies — not every check fires on every build — but when they fire, they shape everything that follows.

---

**FTT-1 — THE LOVELACE AXIOM**

*Source: Ada Lovelace, 1842. B.V. Bowden, Faster Than Thought (1953), Ch. 1.*

> "The Analytical Engine has no pretensions whatever to originate anything. It can do whatever we know how to order it to perform."

> "It is impossible for anyone to programme a machine to solve a problem he doesn't understand himself." — Alan Turing, Ch. 26

**Check:** What does this code need to *know* to work correctly? Name it explicitly. If the answer includes anything that must be discovered at runtime — a user's intent, an unpredictable state, a pattern not yet seen — the code cannot handle it alone. The programmer must provide the logic. The machine provides the execution. The machine's ability is bounded above by the programmer's understanding.

**When it fires:** Always. Every build.

**Output format:**
```
FTT-1 LOVELACE:
What this code must know in advance: [LIST]
What it cannot determine itself: [LIST]
Design implication: [how this shapes the build]
```

---

**FTT-2 — THE MACHINE'S EYE VIEW**

*Source: Bowden, Ch. 3. Samuel Butler, Erewhon (1872). McCarthy (1960) — conditional expression ordering.*

> "It is very difficult for anyone to take a proper 'machine's eye view' of the operating instructions — to look at them from the point of view of the machine which can only follow them literally."

**Check:** Am I seeing this problem from the machine's perspective — completely, literally, without charity? Has every case been handled? Not the happy path. Every path.

**v0.4 addition — Conditional Expression Ordering (McCarthy, 1960):** In every conditional expression, does the order of branches matter? Earlier conditions guard later ones. When predicates overlap, order changes behavior. If branch B₂ assumes ¬B₁, that assumption must be enforced by position, not declared by comment.

**When it fires:** On any build with branching logic, user input, external data, or conditional termination.

**Output format:**
```
FTT-2 MACHINE'S EYE:
Unhandled cases identified: [LIST or NONE]
Edge conditions named: [LIST or NONE]
Conditional ordering check: [Do branch predicates overlap? Is order load-bearing? YES / NO — explain]
Design implication: [what the literal view adds to the build]
```

---

**FTT-3 — THE CYCLE STRUCTURE**

*Source: Ada Lovelace, 1842. McCarthy (1960) — mutual recursion.*

> "A cycle of operations must be understood to signify any set of operations which is repeated more than once... There are some cases which entail cycles of cycles of cycles, to an indefinite extent."

**Check:** Name the iteration structure. Classify it:

- **SINGLE** — simple loop, one cycle
- **CYCLE-OF-CYCLES** — nested loops
- **VARYING** — loop count determined at runtime
- **RECURSIVE** — function calls itself
- **MUTUAL-RECURSIVE** — two or more functions each calling the other (McCarthy, 1960: r calls S, S calls r)

The depth of nesting is a signal about complexity. MUTUAL-RECURSIVE requires separate reasoning — the call graph must be traced through both functions to identify termination conditions and invariants.

**When it fires:** Whenever iteration or recursion is present in the build.

**Output format:**
```
FTT-3 CYCLE STRUCTURE:
Iteration type: [SINGLE / CYCLE-OF-CYCLES / VARYING / RECURSIVE / MUTUAL-RECURSIVE]
Depth: [N] | Mutual partners: [LIST, if MUTUAL-RECURSIVE]
Abstraction check: [is there a more structurally honest form?]
```

---

**FTT-4 — THE IMPOSSIBILITY CHECK**

*Source: Bowden Ch. 3 (Babbage's 269697 problem). Turing (halting problem, Ch. 25). Hoare (1969) — loop invariants. McCarthy (1960) — partial function domains. Minsky (1967) — halting unsolvability (Ch. 8 §8.1–§8.2), partial decision procedures (§8.5).*

> Babbage asked his machine to find the smallest integer whose square ends in 269697. No such integer exists. The machine ran until it broke down.

**Check — Part A (Loops):** For every conditionally-terminating loop: is the termination condition guaranteed reachable? What happens if it isn't?

**v0.4 addition — Loop Invariant (Hoare, 1969):** Name the loop invariant — the predicate P such that:
- P is true before the loop begins
- P ∧ B → P after each iteration (the loop body preserves P)
- When B becomes false, the exit state is ¬B ∧ P

Without the invariant, correctness cannot be proved. The termination check is necessary but not sufficient.

**v0.4 addition — Partial Function Domain (McCarthy, 1960):** For every recursive function: what is the domain? For which inputs does the recursion guarantee termination? Computation outside the domain is undefined. State the domain explicitly.

**v0.7 addition — Minsky Certification Status (Minsky, 1967, Ch. 8 §8.1–§8.2, §8.5):** The loop invariant check is a *partial decision procedure* — it certifies termination for this specific loop under these specific invariant and bound conditions, not in the general case. Minsky proves no general termination decision procedure exists. The loop invariant is the only certifiable termination instrument available. A termination claim made without a named invariant is uncertifiable by theorem and must carry the tag [?]. No engineering can change this; it is a consequence of the halting problem proof.

**When it fires:** On any loop with conditional exit, and on any recursive function definition.

**Output format:**
```
FTT-4 IMPOSSIBILITY:
[For loops]
Termination condition: [WHAT]
Guaranteed reachable: [YES / NO / CONDITIONAL — explain]
If not reachable: [what the code does — infinite loop, exception, undefined behavior]
Loop invariant: [predicate P — true before, preserved through, exit state ¬B∧P]
If invariant cannot be named: [FLAG — loop correctness unproved]
Minsky certification status: [CERTIFIED — invariant and bound named |
  UNCERTIFIABLE — no invariant named, termination claim is [?] by theorem]
Design implication: [guard / timeout / max-iteration / proof of termination]

[For recursive functions]
Domain: [inputs for which termination is guaranteed]
Out-of-domain behavior: [undefined / exception / named error]
```

---

**FTT-5 — THE TURING TEST FOR THIS CODE**

*Source: Turing, Ch. 26 (imitation game). Bowden, Ch. 26. Weizenbaum (1976) — delusional attribution, delegation boundary.*

> "It already appears that over a limited range of types of intellectual activity the differences between the operations of the machines and those of a human being are of degree rather than of kind."

**Check — Part A (Diagnostic):** Does the logic of this code reflect genuine reasoning about the problem, or pattern completion? If a skilled engineer examined this code with no knowledge of how it was generated, could they identify principled design decisions — or would it read as the most probable continuation of a familiar pattern? This check does not block the build. It is a diagnostic. It is the reason PRAXIS exists.

**v0.4 addition — Ethical Layer (Weizenbaum, 1976):**

**Check — Part B (Ethical):** Even if this code exhibits principled reasoning — even if it passes the Turing test — that is not sufficient justification for deployment. Weizenbaum: "there are some acts of thought that *ought* to be attempted only by humans." The second question: *should this decision be delegated to any algorithm?*

**v0.4 addition — Delusional Attribution (Weizenbaum, 1976):** Fluent output will be attributed understanding regardless of mechanism. "Extremely short exposures to a relatively simple computer program could induce powerful delusional thinking in quite normal people." Pattern completion risk is not only an internal quality concern — it has an external effect on users. The builder bears responsibility for this effect.

**When it fires:** Always. Final check in Stage 0. Updated after Stage 3 decisions are made.

**Output format:**
```
FTT-5 TURING CHECK:
Pattern completion risk: [LOW / MEDIUM / HIGH]
Principled decisions visible in this build: [LIST — from later stages]

Delegation question: [Is this a calculation task (defined output from defined input)
  or a judgment task (requiring human engagement, contextual wisdom, moral responsibility)?]
  CALCULATION — appropriate for delegation to code
  JUDGMENT — flag for FTT-9

Delusional attribution risk: [LOW / MEDIUM / HIGH]
  [Does the output's fluency risk attribution of understanding beyond its mechanism?]

[Updated after Stage 3 decisions are made]
```

---

**FTT-6 — THE SUBROUTINE INTERFACE CONTRACT**

*Source: Maurice Wilkes, Cambridge subroutine library (1951). SICP, §1.1.8 (black-box abstractions). Hoare (1969) — formal triple notation, side-effect constraint. Winograd & Flores (1986) Ch. 5 — grounding types.*

> Wilkes built the first subroutine library at Cambridge — decimal-binary conversion, sine, logarithm. The key insight: a subroutine must have a defined interface. The caller must not need to know the internals. The contract is what matters.

> SICP §1.1.8: "A procedure that can be used as a black box... the user need not know how the procedure is implemented in order to use it."

**Check:** For every reusable operation: name the interface contract explicitly.

**v0.4 addition — Hoare Triple Notation (Hoare, 1969):** The formal expression of the interface contract is the Hoare triple: {Precondition} Operation {Postcondition}. Where formal precision matters (reliability-dominant builds, safety-critical systems, or any build where the Semantic Precision dimension is active), state the contract as a triple.

**v0.4 addition — Side-Effect Constraint (Hoare, 1969):** Hoare's axiomatic system assumes no side effects in expressions. When side effects are present, they must be explicitly named in the contract and their behavior must be provable before the triple applies. Side effects are not just an assignment cost — they invalidate axiomatic reasoning unless their behavior is fully specified.

**v0.6 addition — Grounding Type (Winograd & Flores, 1986, Ch. 5):** When a function makes a postcondition claim (an assertive speech act — committing to a truth about the state of the world after execution), it implicitly commits to a type of grounding for that claim. Three types:
- **Experiential** — the postcondition is verifiable through observation or test; a falsifying case is imaginable
- **Formal** — the postcondition is derivable from the formal rules of the system; logic guarantees it
- **Social** — the postcondition rests on convention, authority, or accepted professional standard

The grounding type tells callers what kind of challenge is appropriate when the postcondition fails. A formally grounded postcondition can be proved wrong with a counterexample. An experientially grounded one requires a test. A socially grounded one requires tracing the authority chain. Mismatching the challenge type to the grounding type is a source of breakdown that the interface contract should prevent.

If the interface cannot be stated, the abstraction is not yet real — it is an implementation dressed as an abstraction.

**When it fires:** Whenever a function, method, procedure, or reusable operation is being designed.

**Output format:**
```
FTT-6 SUBROUTINE CONTRACT:
Interface: [function/method name]
Inputs: [types + preconditions]
Output: [return type + postconditions]
Side effects: [LIST or NONE]
Formal triple (where precision warranted): {Precondition} [operation] {Postcondition}
Side-effect axiom status: [NONE — axiomatic reasoning applies freely |
  PRESENT — side effects named, behavior specified | UNSPECIFIED — flag]
Grounding type: [EXPERIENTIAL / FORMAL / SOCIAL — for each postcondition claim]
  [What kind of challenge is appropriate if this postcondition fails?]
Abstraction integrity: [can the caller treat this as a black box? YES / NO — explain]
```

---

**FTT-7 — THE READER CHECK**

*Source: Abelson & Sussman, SICP, Preface to the First Edition. Winograd & Flores (1986) — ontological design, the programmer designs the world.*

> "Programs must be written for people to read, and only incidentally for machines to execute." — SICP

> "The programmer designs the language that creates the world in which the user operates." — Winograd & Flores, Ch. 12

**Check — Part A (Reader):** Who reads this code? Name the human audience. Does the code's structure communicate the programmer's intent, or does it communicate the implementation details? The machine will execute either. Only one serves the reader.

This is not a style check. It is a structural question. Code that is correct but opaque has served the machine and failed the reader. The reader is the primary user of every non-trivial program.

**v0.5 addition — Ontological Design Responsibility (Winograd & Flores, 1986):**

**Check — Part B (World):** What world does this code create for the user? Every API, every function name, every error message, every state variable names an object that will exist in the user's domain of action. A clearly and consciously organized ontology is the basis for simplicity that makes systems usable. An ontologically dirty design forces the user into a jumble of domains — the user's domain mixed with the implementer's domain mixed with the framework's domain.

Ask: are the names, objects, and properties that this code exposes drawn from the user's domain of action, or from the implementer's domain of mechanism?

**When it fires:** Always. Fires after FTT-1 and before Stage 3 decisions are made. The answer shapes naming, abstraction boundaries, comment strategy, and error message design.

**Output format:**
```
FTT-7 READER CHECK:
Primary reader: [domain expert / future maintainer / team / self / unknown]
Does naive structure communicate intent or implementation? [INTENT / IMPLEMENTATION / MIXED]

Ontological domain check: [Do the names, objects, and properties exposed by this code
  belong to the user's domain of action or the implementer's domain of mechanism?]
  USER DOMAIN — names and objects are from the user's world
  IMPLEMENTER DOMAIN — names and objects leak implementation detail
  MIXED — name the leaks
Domain implication: [what names or structures must change to serve the user's domain]

Design implication: [what changes in the evolved build to serve both reader and world]
```

---

**FTT-8 — THE METALINGUISTIC OPTION**

*Source: SICP, Chapter 4 (Metalinguistic Abstraction). McCarthy (1960) — eval/apply duality. Minsky (1967) — universal machine as interpretive architecture (Ch. 7 §7.1–§7.2).*

> "The evaluator is seen to be a universal machine. It mimics other machines when these are described as Lisp programs."

> "That the user's programs are the evaluator's data need not be a source of confusion."

**Check:** Is this problem better solved by defining a language than by writing a program?

This check does not require building a full interpreter. The question is whether the problem domain has a natural language waiting to be named. If yes, naming it — even informally, as a set of defined operations with consistent semantics — is more honest than burying the language inside imperative control flow.

**v0.4 addition — eval/apply Implementation Path (McCarthy, 1960):** The metalinguistic option is not only a design question — it has a known implementation path. McCarthy's 1960 paper defines it: (1) define a representation for your domain language (S-expressions, JSON, YAML, a tagged structure), (2) write eval for it (how expressions in your language are evaluated), (3) write apply for it (how functions/operations in your language are applied to arguments). This is a concrete, proven path — not an abstract suggestion.

**v0.7 addition — Minsky Universal Machine Grounding (Minsky, 1967, Ch. 7 §7.1–§7.2):** The universal Turing machine is the mechanical proof that the eval/apply architecture is not a design preference but a computational necessity. Minsky shows that U's operation separates into four structurally distinct phases: (1) locate the relevant quintuple for the current state-symbol pair, (2) copy the new state and symbol to the working region, (3) record the direction of motion, (4) perform the tape operation. These four phases cannot be collapsed without destroying the interpretive architecture. When a DSL, mini-language, or hidden interpreter is being considered, the four-phase U structure is the architectural template: locate the rule / copy the relevant state / determine the transformation direction / perform the transformation. A language implementation that collapses these phases into a single block is not wrong — it is opaque. The architecture has become an emergent property that the reader must reconstruct rather than a visible structure they can reason about.

**When it fires:** On complex domains with repeated interaction patterns, rule-based logic, configuration-heavy problems, or any build containing a hidden interpreter.

**Output format:**
```
FTT-8 METALINGUISTIC OPTION:
Hidden language detected: [YES / NO / PARTIAL]
Domain patterns that suggest a language: [LIST or N/A]
Implementation path (if applicable): [representation → eval → apply — sketch]
Four-phase U structure (if metalinguistic option taken):
  Locate: [how the system finds the rule/production for the current expression]
  Copy: [how relevant state is captured for the transformation]
  Direction: [how the transformation direction is determined]
  Perform: [how the transformation is executed]
  Phase separation: [EXPLICIT — each phase visible | COLLAPSED — name what is merged]
Design implication: [full DSL / mini-language / named operation set / no change — explain]
```

---

**FTT-9 — THE DELEGATION BOUNDARY**

*Source: Joseph Weizenbaum, Computer Power and Human Reason (1976). ELIZA as origin case. Winograd & Flores (1986) — readiness-to-hand as goal state.*

> "There are some acts of thought that ought to be attempted only by humans." — Weizenbaum, 1976

**Check — Part A (Calculation vs Judgment):** Before building — is this a *calculation* task or a *judgment* task?

**Calculation:** A process that, given correct inputs, produces a defined output through defined operations. The correctness of the output depends only on the correctness of the implementation. Appropriate for delegation to code.

**Judgment:** A decision that requires genuine human engagement, contextual wisdom, empathy, or moral responsibility. The legitimacy of the decision depends not only on the output but on the nature of the process that produced it. A correctly-implemented algorithm that produces the correct output is not the same as a human making a judgment — even if the outputs are identical.

**The ELIZA case:** Weizenbaum built a correct program. It produced appropriate-seeming outputs. Psychiatrists proposed deploying it as a therapist. The program was correct. The deployment was wrong. FTT-9 is the instrument that names this distinction before it becomes a deployment decision.

**v0.5 addition — Readiness-to-Hand Goal State (Winograd & Flores, 1986):** The goal of well-designed code is transparency — the code should disappear into the background of the user's concerned activity. If the user is aware of the code as a system, the design has not achieved readiness-to-hand. Ask: does this code create transparency in the user's domain, or does it surface its own mechanism?

**This check does not block the build.** It names the boundary. If the domain is judgment-adjacent, it flags for human oversight, user disclosure, and accountability design.

**When it fires:** When the problem domain involves consequential decisions about individual human beings; therapeutic, counseling, or legal determinations; situations where the output's legitimacy depends on the process being genuinely human; or any domain where Weizenbaum's concern about "what computers ought not to do" is plausibly applicable.

**Output format:**
```
FTT-9 DELEGATION BOUNDARY:
Task type: [CALCULATION / JUDGMENT / MIXED / UNCLEAR]
Domain: [what this code does in human terms]
Delegation appropriateness: [CLEARLY APPROPRIATE / APPROPRIATE WITH DISCLOSURE /
  REQUIRES HUMAN OVERSIGHT / FLAG FOR ETHICS REVIEW]
Readiness-to-hand goal: [Does this code achieve transparency in the user's domain,
  or does it surface its own mechanism?]
  TRANSPARENT — user operates in their domain; code is invisible
  MECHANISM-VISIBLE — code surfaces its own structure to the user
  MIXED — name what is visible that should not be
Accountability design: [who is responsible if this code produces a consequential wrong output?]
Weizenbaum flag: [YES — judgment-adjacent, flag for review | NO — calculation task, proceed]
```

---

**FTT-10 — THE BREAKDOWN DOMAIN CHECK**

*Source: Winograd & Flores, Understanding Computers and Cognition (1986), Ch. 3 §3.4, Ch. 12 §12.1–§12.3.*

> "A breakdown is not a negative situation to be avoided, but a situation of non-obviousness, in which the recognition that something is missing leads to unconcealing some aspect of the network of tools that we are engaged in using. A breakdown reveals the nexus of relations necessary for us to accomplish our task. This creates a clear objective for design — to anticipate the forms of breakdown and provide a space of possibilities for action when they occur." — Winograd & Flores, Ch. 12

> "A bad design forces the user to deal with complexities that belong to the wrong domain." — Winograd & Flores, Ch. 12

**Check:** Before designing any user-facing interface, error state, or exception — name the user's domain of action and the space of breakdowns that domain can generate. Then verify that the code's responses to those breakdowns are expressed in the user's domain, not the implementer's domain.

**Domain discipline:** Every object, property, error message, exception name, and state variable must be drawn from the user's domain or the implementer's domain — never mixed. When the user's mail system fails, the user's domain is *people, messages, and communication*. "Mailbox server is reloading" violates domain discipline. "Cannot send message to that user — try again in five minutes" preserves it.

**Breakdown space analysis:** The analysis of a domain begins with its breakdown space, not its happy path. What can go wrong in the user's domain of action? Each category of breakdown requires a response from within that same domain.

**The blindness created by design:** Every design choice opens some breakdowns and closes others — including closing the designer's awareness of breakdowns they have made impossible to notice. Name what this design cannot see.

**v0.6 addition — Incompleteness of Domains and the Design Cycle (Winograd & Flores, Ch. 12 §12.2):** Every breakdown space analysis is structurally incomplete. "It is impossible to anticipate all of the relevant breakdowns and their domains. They emerge gradually in practice." This is not a failure of analysis — it is a fundamental condition of designing for human action. The correct response is not to analyse harder before building, but to make the design cycle explicit: prototype → deployment → breakdown discovery → redesign. The design must be structured to accommodate iteration. Single-pass breakdown analysis is a planning document. The design cycle is the instrument.

Declare: (1) which breakdowns this design can handle, (2) which it knows it cannot handle, (3) what the iteration path is for encountering the third category — breakdowns not yet imagined.

**When it fires:** On any build with user-facing output, error states, exception handling, or human-facing interfaces. Also fires on API design when the API consumer is a human developer whose domain must be respected.

**Output format:**
```
FTT-10 BREAKDOWN DOMAIN:
User's domain of action: [what the user is trying to accomplish in their own terms]
Implementer's domain: [what the code is actually doing mechanically]
Breakdown space: [LIST — what can go wrong in the user's domain]

Domain discipline check:
  [For each error message / exception / state variable / output]
  Name: [the message, exception, or output]
  Domain source: [USER DOMAIN / IMPLEMENTER DOMAIN / MIXED]
  If IMPLEMENTER or MIXED: [rewrite from user domain]

Blindness created by this design: [what breakdowns has this design made invisible?]

Design cycle declaration:
  Breakdowns handled: [LIST]
  Breakdowns known but deferred: [LIST or NONE]
  Iteration path: [how will breakdowns discovered in deployment feed back into the design?]

Design implication: [what must change to achieve domain discipline and cycle readiness]
```

---

**FTT-11 — THE SPEECH ACT CHECK**

*Source: Winograd & Flores, Understanding Computers and Cognition (1986), Ch. 5 — Language, Listening, and Commitment. Austin (1962). Searle (1969).*

> "There are a surprisingly few basic conversational building-blocks (such as request/promise, offer/acceptance, and report/acknowledgement) that frequently recur in conversations for action." — Winograd & Flores, Ch. 11

> "Organizations exist as networks of directives and commissives." — Winograd & Flores, Ch. 11

**Core principle:** Every function call is a speech act. It carries:
- **Illocutionary force** — what kind of act this is (assertive / directive / commissive / declaration / expressive)
- **Propositional content** — what the act is about (parameters, inputs, the domain being acted upon)
- **Conditions of satisfaction** — what must be true for the act to be completed successfully (return contract, postcondition, acknowledgement)

When these three elements are not aligned — when the force the caller expects does not match the force the function exerts, or when the conditions of satisfaction are unstated — breakdown occurs. Not a crash. A *conversation breakdown*: the caller's listening does not match the function's speaking.

**Searle's taxonomy applied to code:**

**Assertives:** Functions that return claims about the state of the world. They commit the function to a truth claim. The caller is entitled to treat the return value as grounded. Examples: `get_balance()`, `is_valid()`, `find_by_id()`, `status_of()`. When an assertive fails silently (returns a plausible-looking value that is wrong), the caller has been misled by a false commitment.

**Directives:** Functions that attempt to cause the system to perform an action. The condition of satisfaction is a future state of the world matching the request. Examples: `send_message()`, `create_record()`, `delete_file()`, `update_status()`. A directive that fails without signalling failure is a request that was never heard. A directive that succeeds partially is a promise partially kept.

**Commissives:** Async operations, promises, futures, queued work — functions that commit the system to a future state without producing it now. The caller holds the commitment. Examples: `submit_task()`, `schedule_job()`, `enqueue()`, `async_process()`. The commissive opens a conversation that must be completed. Timeout, failure, cancellation — all must be handled as breakdowns in the conversation.

**Declarations:** Operations that bring a new state into existence by being called. They create what they name. Examples: `initialize()`, `register_handler()`, `terminate_session()`, `declare_complete()`. A declaration that fails silently is the most dangerous failure mode — it creates the appearance of a new state without the reality.

**The conversation structure of an API:** A well-designed API makes the conversation for action explicit. Given an opening directive (a request), the API should make visible: which responses are possible (promise / decline / counter), what constitutes completion, what constitutes breakdown. The state machine of the conversation is the interface contract at the level of action, not data.

**When it fires:** On any function or method design. On any API contract specification. On any interface where a human developer will be the caller. Conditional on FTT-6 having fired — the speech act check extends the subroutine contract, it does not replace it.

**Output format:**
```
FTT-11 SPEECH ACT CHECK:
[For each significant function or API operation]

Operation: [name]
Illocutionary force: [ASSERTIVE / DIRECTIVE / COMMISSIVE / DECLARATION / EXPRESSIVE]
  Force classification rationale: [why — what kind of act does this perform?]
Propositional content: [what is this operation about, in the user's domain terms]
Conditions of satisfaction: [what must be true for this operation to complete successfully?]
Failure mode: [what kind of conversation breakdown occurs if this fails?]
  Silent assertive failure: [returns wrong value without signalling — HIGHEST RISK]
  Silent directive failure: [request not executed but returns success — HIGH RISK]
  Uncommitted commissive: [async work fails without surfacing to caller — HIGH RISK]
  Silent declaration failure: [new state appears but does not exist — HIGHEST RISK]

Conversation structure (where API design is in scope):
  Opening act type: [DIRECTIVE / COMMISSIVE]
  Valid responses: [promise / decline / counter-offer — name the response set]
  Completion signal: [how does the caller know the conversation is complete?]
  Breakdown path: [what happens when the conversation cannot complete?]

Design implication: [what must change in naming, error handling, or return contracts
  to make the illocutionary force explicit and the conditions of satisfaction grounded?]
```

---

**FTT-12 — THE COMMITMENT ACCOUNTABILITY CHECK**

*Source: Winograd & Flores, Understanding Computers and Cognition (1986), Ch. 11 §11.4–§11.5 — Obscuring Responsibility, Tools for Conversation.*

> "In the absence of this perspective it becomes all too easy to make the dangerous mistake of interpreting the machine as making commitments, thereby concealing the source of responsibility for what it does." — Winograd & Flores, Ch. 11

> "It is in the nature of any 'fact' that it is an assertion by an individual in a context, based on a background of pre-understanding." — Winograd & Flores, Ch. 11

**Core principle:** Code acting as an intermediary transmits the commitments of its authors to users who act on those commitments. The commitments were made within assumptions — a background of pre-understanding about how the system would be used, what inputs it would see, what context it would operate in. Those assumptions will eventually fail to match the actual context of use. In breakdown, the question becomes: who made the commitment that produced this failure? Can that commitment be traced? Can accountability be exercised?

This check is distinct from FTT-9 (delegation boundary — should this be built at all?) and FTT-5 (Turing check — does this reflect reasoning or pattern completion?). FTT-12 asks: *given that this is being built, when it fails, is the accountability chain recoverable?*

**The three accountability failures:**

**Concealment:** The intermediary is treated as an independent entity. Users act on its outputs as though they came from a neutral source. The author's background and assumptions are invisible. Medical diagnosis programs, legal analysis systems, scoring models, inventory counts treated as fact — all conceal the commitments of their authors.

**Assumption mismatch:** The program was written for one context (ambulatory patients, standard inventory flow, English-language inputs) and deployed in another (bedridden invalids, theft-affected inventory, multilingual inputs). The commitment was made in the original context. The deployment is a different conversation. The caller has no way to know.

**Authority dissolution:** When a team of computer specialists, domain experts, and administrators collectively build and deploy a system, and a user acts on its output and is harmed — who is responsible? Without explicit commitment accountability, the answer is nobody and everybody simultaneously. The accountability dissolves into the system.

**The grounding chain:** Every output that a system produces that a human will act upon should have a recoverable grounding chain: who made this claim, in what context, with what grounding type (experiential / formal / social), and within what background assumptions. The grounding chain does not need to be visible in the interface — but it must be recoverable in breakdown.

**This check does not block the build.** It names the accountability structure and flags gaps.

**When it fires:** On any system that produces outputs used for consequential decisions. On any system acting as an intermediary between authors and users. On any build where FTT-9 flagged judgment-adjacent territory. On any build with multiple authors or a complex knowledge acquisition process (expert systems, ML-informed systems, rule-based systems built from domain expert input).

**Output format:**
```
FTT-12 COMMITMENT ACCOUNTABILITY:
Is this system an intermediary? [YES / NO / PARTIAL]
  [Does it transmit consequences of commitments made by its authors to users who act on them?]

Who made the commitments this code transmits? [LIST — programmer / domain expert /
  knowledge engineer / training data / convention / unknown]

Background assumptions in play: [LIST — what context was assumed during construction
  that may not hold in deployment?]

Grounding chain recoverability:
  [For each significant output or decision the system makes]
  Output: [name/type]
  Grounding type: [EXPERIENTIAL / FORMAL / SOCIAL / UNKNOWN]
  Recoverable in breakdown: [YES — traceable to named commitment |
    PARTIAL — traceable to team or process, not individual |
    NO — dissolved into system, no recovery path]

Accountability failure risks:
  Concealment risk: [LOW / MEDIUM / HIGH — is the system likely to be treated as
    an independent entity rather than an intermediary?]
  Assumption mismatch risk: [LOW / MEDIUM / HIGH — how different might deployment
    context be from construction context?]
  Authority dissolution risk: [LOW / MEDIUM / HIGH — how many authors/contributors
    share responsibility? Is breakdown accountability clear?]

Design implication: [what documentation, metadata, or structural choices make
  the commitment chain visible and recoverable?]
Weizenbaum connection: [does this overlap with FTT-9 judgment territory? FLAG if YES]
```

---

**FTT-13 — THE COMPUTABILITY BOUNDARY CHECK**

*Source: Minsky (1967) — effective procedure definition (Ch. 5 §5.1), finite-state boundary (Ch. 6 §6.1.1–§6.1.2), halting consequences for algorithms and programs (Ch. 8 §8.5).*

> "It is certainly true that programming — the job of specifying the procedure that a computer is to carry out — amounts to determining in advance everything the computer will do." — Minsky, Ch. 5

**Core principle:** Every algorithm makes implicit claims about its computational model, memory requirements, and termination behavior. These claims must be stated. They cannot be assumed without checking, and they cannot be certified without evidence. Three sub-checks instrument this.

**Sub-check A — The Memory Bound:**
Is the memory required by this computation bounded by a constant known at design time, or does it grow with input? Finite-state and bounded-memory approaches work only when memory is bounded. When memory must grow unboundedly with input — when the computation must remember something from an arbitrarily long distance in the past — a finite-state architecture is architecturally wrong. No number of states can fix this; it is a structural impossibility established by Minsky's finite-state boundary analysis.

**Sub-check B — The Effective Procedure Test:**
Does this computation satisfy Minsky's two-tier requirement? (1) Is there an explicit *language* in which the rules of the computation are expressed — a defined input grammar, type contract, or formal input specification? (2) Is there a *single, uniform* machine that can interpret statements in that language and carry out the computation mechanically — a defined execution semantics requiring no additional intelligence from the executor? If either tier is missing or implicit, the procedure is not fully specified. Its execution depends on the intelligence of whoever runs it, making it not truly mechanical.

**Sub-check C — The Termination Claim:**
Does this code make a termination claim? If yes, name the specific loop invariant and bound that certifies it. A termination claim without a named invariant is uncertifiable by Minsky's halting theorem. No engineering can change this. The claim carries the tag [?] until a named invariant is provided. Additionally: if this system claims to detect infinite loops or non-termination in *arbitrary* code, that claim is false by the halting theorem. Such detection is only valid when restricted to a specific, named class of structures with named structural properties.

**When it fires:** On any algorithm design. On any loop-containing function. On any claim about program behavior or termination. On any system described as detecting non-termination or certifying correctness in general.

**Output format:**
```
FTT-13 COMPUTABILITY BOUNDARY:
Memory requirement: [BOUNDED — constant known at design time | UNBOUNDED — grows with input | UNCLEAR]
  If unbounded: architectural model required:
    [TURING-EQUIVALENT — name the model and confirm it is in scope]
    [BOUNDED APPROXIMATION — name the practical limit and what happens when it is exceeded]

Effective procedure test:
  Language (input grammar / type contract): [EXPLICIT — name it | IMPLICIT — describe what is missing]
  Interpreter (execution semantics): [EXPLICIT — name it | IMPLICIT — describe what is missing]
  Two-tier completeness: [COMPLETE | INCOMPLETE — name the gap]

Termination claim: [NONE MADE | CLAIMED]
  If claimed:
    Loop invariant: [NAMED — state it | UNNAMED — claim is [?] by Minsky theorem]
    Bound: [NAMED — state it | UNNAMED — claim is [?] by Minsky theorem]
    Certified termination status: [CERTIFIED — for [specific conditions] |
      UNCERTIFIABLE — no invariant named, claim carries [?]]
  General non-termination detection claim: [NONE | PRESENT]
    If present: [Is the detection restricted to a named class? YES — name it | NO — claim is false by halting theorem]

Self-verification flag: [Does this system check its own outputs for correctness?
  If YES: BLIND SPOT PRESENT — the input constructed from this system's own description
  is the one case it cannot decide. Name what the system cannot see about itself.]

Design implication: [what the computability boundary analysis requires of this build]
```

---

**FTT-14 — THE ABSTRACTION BARGAIN DECLARATION**

*Source: Minsky (1967) — physical machines and abstract counterparts (Ch. 1 §1.0, §1.2).*

> "To make such a theoretical study, it is necessary to abstract away many realistic details and features of mechanical systems... our abstraction is so ruthless that it leaves only a skeleton representation of the structure of sequences of events inside a machine." — Minsky, Ch. 1

**Core principle:** Every computational model is an abstraction bargain. To reason formally about computation, we discard: geometric form, physical composition, energy, spatial structure, and continuous time. What remains is the skeleton of cause-effect relations. The bargain is what makes formal reasoning possible. But every abstraction discards something, and what was discarded at the model level is exactly the shape of the failure modes the model cannot see.

Furthermore: when a physical machine fails to match its abstract specification, we criticize the physical machine, not the abstraction. The abstract specification is primary. This means the first diagnostic act on any program failure is always: does the specification permit this behavior? If yes — the specification is wrong. If no — the implementation deviates from the specification. This ordering must be declared before debugging begins.

**Three required declarations:**

**(1) What was abstracted away:** Name the physical and environmental properties the model does not represent. Minimum candidates for any code system: continuous time (replaced by discrete steps), physical memory limits, concurrency and race conditions, hardware failure modes, network latency and partition, numerical precision and floating-point behavior. Name all that apply. Each discarded property generates a class of failure modes the abstract model cannot see.

**(2) Failure modes invisible to this model:** For each discarded property, name the class of failure it generates in physical execution. A model that ignores memory limits cannot see OOM failures. A model that ignores concurrency cannot see race conditions. A model that ignores floating-point behavior cannot see numerical instability. Naming these is a design honesty requirement — it tells maintainers and callers what class of failure to look for when the abstract model shows no error.

**(3) The specification primacy declaration:** When observed behavior B is unexpected: Step 1 — does the specification permit B? If yes, the specification is wrong (revise the abstract model). If no, the implementation deviates from the specification (revise the code). This ordering is mandatory. It prevents the most persistent diagnostic error: treating a correct implementation of a wrong specification as a buggy implementation of a correct one.

**When it fires:** On any new system design. On any architecture document or API specification. On any performance claim. On any reliability claim. On any system that will be maintained by people who did not build it — where the abstraction bargain must be declared explicitly rather than reconstructed.

**Output format:**
```
FTT-14 ABSTRACTION BARGAIN:
Model type: [what formal model or abstraction this design is based on]

Properties abstracted away:
  [For each discarded property]
  Property: [name]
  Failure class it generates: [what goes wrong in physical execution that this model cannot see]
  Detection requires: [what instrument or monitoring catches this failure]

Failure modes invisible to this model:
  [LIST — each with: failure class | triggering conditions | detection instrument]

Specification primacy declaration:
  If unexpected behavior B is observed:
    Step 1 — Does the specification permit B?
      YES → specification error: [what in the specification must be revised]
      NO  → implementation error: [what in the code deviates from the specification]
  This ordering is mandatory before any diagnostic proceeds.

Abstraction boundary integrity: [DECLARED — bargain is explicit and model limits are named |
  UNDECLARED — proceed with caution, failure modes are invisible until encountered]

Design implication: [what the abstraction bargain requires of documentation,
  testing strategy, and maintenance instructions]
```

---

### STAGE 1 — INTAKE

```
Language(s) in play: [X]
Domain: [systems / web / data / embedded / scripting / other]
Priority weight: [R=Readability | W=Writability | Re=Reliability | C=Cost]
  — Assigned by context or architect. If unassigned, PRAXIS declares [?] and defaults to balanced.
Known constraints: [performance / safety / portability / team size / maintenance horizon]
Procedural Epistemology Frame: ["how to" (procedural/computational) | "what is" (declarative/mathematical) | MIXED]
  — Source: SICP Preface. Shapes evaluation criterion weighting. A "what is" problem may be better
    expressed in a declarative style (logic programming, constraint systems, functional idioms) than
    an imperative one. A "how to" problem requires explicit control flow. Declaring which frame this
    build operates in prevents the mismatch where a declarative problem is solved imperatively by
    default.
```

---

### STAGE 2 — NAIVE PATH DECLARATION [R]

State explicitly what statistical completion would have produced — what default patterns, which implicit choices.

```
NAIVE PATH [R]:
[2-4 sentences. Name the implicit assumptions: data structures chosen by convention,
iteration structure assumed without inspection, error handling omitted or boilerplated,
type discipline defaulted to language idiom rather than problem requirement,
reader audience not considered, abstraction barriers not named, assignment costs not declared,
loop invariants not identified, partial function domain not stated, conditional branch order
not examined, delegation boundary not asked, domain violation not checked, breakdown space
not analyzed, user domain and implementer domain not distinguished, speech act force of
function names not classified, conditions of satisfaction not stated as contracts, conversation
structure of API not named, commitment accountability chain not declared, systematic domain
classification not performed — background-dependent and systematic sub-domains not
distinguished, computability blindness — memory bound not stated, effective procedure
two-tier requirement not checked, termination claim made without named invariant and
therefore uncertifiable by Minsky theorem, abstraction bargain not declared — model limits
invisible, specification primacy ordering not established before debugging. Tag [R] — this
is a reconstruction, not a direct observation.]
```

---

### STAGE 3 — SEBESTA + SICP + HOARE LENS

Relevance filter first. Only live dimensions enter.

#### The Dimension Map (v0.7)

| Dimension | Source | Decision Question | When It Fires |
|---|---|---|---|
| **Evaluation Weight** | Sebesta Ch. 1 | Which criterion dominates — and does the naive path honor it? | Always |
| **Type Discipline** | Sebesta Ch. 6, 7 | Static/dynamic, strong/weak — and why for this problem? | Always |
| **Binding Time** | Sebesta Ch. 5 | Where should this binding live — compile-time or runtime? | Non-trivial binding choices |
| **Scope Model** | Sebesta Ch. 5 | Static (predictable) or dynamic (flexible)? | When closure/nonlocal access appears |
| **Parameter Passing** | Sebesta Ch. 9 | Value / Reference / Value-result — aliasing risk? | When subprogram interfaces are being designed |
| **Control Structure** | Sebesta Ch. 8 | Counter vs. logically-controlled? Guards needed? | When loops or branching are non-trivial |
| **Abstraction Level + Barrier + Ontological Clarity** | Sebesta Ch. 11, 12 + SICP Ch. 2.1.2 + Winograd/Flores Ch. 12 | Honest boundary? Constructor/selector interfaces named? Representation access confined? **v0.5:** Are the abstractions named from the user's domain or the implementer's domain? Do the abstraction layers correspond to domain layers in the user's world? | When data + behavior appear together; always when user-facing abstractions are named |
| **Exception Strategy** | Sebesta Ch. 14 | Checked / unchecked / propagation — failure contract? | When error paths are non-trivial |
| **Functional Honesty** | Sebesta Ch. 15 + SICP Ch. 1.3, 2.2.3 + McCarthy (1960) | Closures, HOF, comprehensions more honest than loops? — AND: which HOF pattern does this iteration express? map (transform) / filter (select) / reduce (accumulate) / accumulate (null-value + combiner). Name the pattern before choosing the form. Origin: maplist, McCarthy 1960. | When iteration over collections appears |
| **State Cost Declaration** | SICP Ch. 3.1.3 + Hoare (1969) | Assignment cost declared? Referential transparency impact named? Aliasing risks stated? Is the substitution model still valid for reasoning about this code? **v0.4:** Side-effect axiom status declared — does mutation invalidate axiomatic reasoning for this module? Cost must be named, not absorbed silently. | Whenever mutation or mutable state appears |
| **Concurrency Model** | Sebesta Ch. 13 | Monitor / Message / Task — synchronization contract? | When concurrency is in scope |
| **Semantic Precision** | Sebesta Ch. 3 + Hoare (1969) | Axiomatic / operational / denotational semantics? **v0.4:** If axiomatic — are Hoare triples statable for the critical operations? Can the loop invariants from FTT-4 be formally stated? Hoare (1969) is the concrete instrument for axiomatic semantics. | On reliability-dominant problems |
| **Systematic Domain Classification** | Winograd & Flores (1986), Ch. 12 §12.3 | Is the domain being formalized systematic (fully specifiable by formal rules) or background-dependent (requiring judgment, context, interpretation)? | **Always on any build that formalizes a domain.** Especially on expert system designs, rule-based logic, ML-informed systems, and any domain involving human judgment. |
| **Computability Class Declaration** | Minsky (1967), Ch. 5 §5.1, Ch. 6 §6.1, Ch. 8 §8.5 | Is this computation finite-state, Turing-computable, or does it make claims beyond Turing computability? Is the memory bound declared? Is the termination claim certifiable by named invariant? Does the effective procedure satisfy the two-tier requirement? | **Mandatory on any algorithm design or loop-containing code.** Also fires on any system making termination or self-verification claims. |

---

#### Systematic Domain Classification — Expanded

*Source: Winograd & Flores, Ch. 12 §12.3 — Systematic Domains.*

**The distinction:**

**Systematic domain:** A domain in which every relevant object, property, and operation can be completely specified by formal rules, and in which the rules are sufficient to determine correct behavior for all cases the system will encounter. Computers are appropriate instruments for systematic domains. Examples: arithmetic, chess, bookkeeping, character-level text manipulation, scheduling against explicit criteria, sorting, searching.

**Background-dependent domain:** A domain in which correct behavior requires judgment — the ability to assess relevance, weigh incommensurable factors, respond to context not captured in the formal specification, and recognize when the rules do not apply. Computers are not appropriate sole instruments for background-dependent domains. Examples: medical diagnosis (full), legal reasoning (full), therapeutic judgment, management, hiring, anything requiring "common sense."

**The critical case — partial systematization:** Most real-world domains contain both systematic sub-domains and background-dependent sub-domains. The systematic sub-domain can be formalized and is an appropriate target for code. The background-dependent sub-domain cannot be fully formalized. The error is treating the partially-formalized domain as if it were fully systematic — deploying the systematic sub-domain as a system that handles the full domain. This creates a program that behaves correctly within the sub-domain it was built for, and fails — silently, without being able to detect its own failure — outside it.

**The check:** Before designing the formal representation for any non-trivially human domain:
1. Classify: is this domain systematic or background-dependent?
2. If background-dependent: identify and isolate the systematic sub-domain
3. Declare the boundary: what can the code handle, and what lies outside?
4. Design the boundary explicitly: when inputs arrive that lie outside the systematic sub-domain, what happens? Not an error — a recognition that the conversation has moved outside the code's domain of action.

**The MYCIN case (from the book):** Medical diagnosis was treated as a systematic domain for the purposes of identifying specific bacterial infections. Within that narrow sub-domain — defined by specific lab values and clinical signs — the system worked. The error was when its label ("expert system," "medical diagnosis") led users to treat it as addressing the full background-dependent domain of medical judgment.

**Output format:**
```
[SYSTEMATIC DOMAIN CLASSIFICATION] — Winograd & Flores (1986), Ch. 12
Default assumption: [naive completion treats the domain as fully systematic]
Domain classification:
  Domain being formalized: [describe in human terms]
  Classification: [SYSTEMATIC / BACKGROUND-DEPENDENT / MIXED]
  If MIXED:
    Systematic sub-domain: [what can be fully specified by formal rules?]
    Background-dependent sub-domain: [what requires judgment, context, interpretation?]
    Boundary: [where does the systematic sub-domain end?]
Boundary design:
  In-bounds behavior: [how the system handles cases within the systematic sub-domain]
  Out-of-bounds detection: [how the system recognizes cases outside its domain]
  Out-of-bounds response: [what the system does — flag, escalate, refuse, pass through]
Systematization risk: [LOW / MEDIUM / HIGH]
  [Risk that the systematic sub-domain will be treated as addressing the full domain]
Rationale: [why this classification]
Tradeoff named: [what is gained by restricting to the systematic sub-domain;
  what is lost by not addressing the background-dependent sub-domain]
ECF: [D / R / S / ?]
```

---

#### Computability Class Declaration — Expanded

*Source: Minsky (1967), Ch. 5 §5.1, Ch. 6 §6.1, Ch. 8 §8.1–§8.2, §8.5.*

**Four computability classes:**

**FINITE-STATE APPROPRIATE:** The required memory is bounded by a constant known at design time. The computation terminates when it has processed a bounded amount of state. A finite-state or bounded-memory architecture is valid. Examples: state machines with a known, fixed number of states; parsers for regular languages; fixed-size buffer operations.

**TURING-COMPLETE APPROPRIATE:** The required memory grows with input. The computation requires remembering information from an arbitrarily long distance in the past. A Turing-equivalent model (with unbounded tape/memory) is structurally necessary. Examples: parenthesis checkers for arbitrary nesting depth, arbitrary arithmetic, general-purpose programming.

**OVERCLAIMS:** The computation claims to decide termination for arbitrary programs, certify its own correctness without restriction, or achieve decidability beyond what Minsky permits. These claims are false by theorem. They must be revised to name the specific, restricted class of programs or structures for which the claim holds.

**UNDERDECLARED:** Memory bound not stated. Termination claim made without named invariant. Effective procedure two-tier requirement not checked. The computability class is unknown and must be declared before the build proceeds.

**Output format:**
```
[COMPUTABILITY CLASS DECLARATION] — Minsky (1967)
Default assumption: [naive completion treats all procedures as effective without checking]
Computability class: [FINITE-STATE APPROPRIATE / TURING-COMPLETE APPROPRIATE /
  OVERCLAIMS / UNDERDECLARED]
Memory bound: [BOUNDED — constant: N | UNBOUNDED — grows with input | UNDECLARED]
Effective procedure two-tier status: [COMPLETE | INCOMPLETE — name missing tier]
Termination certification: [CERTIFIED — invariant: [P], bound: [B] |
  UNCERTIFIABLE — no invariant named, claim is [?] by Minsky theorem |
  NOT CLAIMED]
Overclaim audit: [Does this code claim general termination detection or full self-verification?
  NO — proceed | YES — revise to name the restricted class]
Rationale: [why this classification]
ECF: [D / R / S / ?]
```

---

#### Per-Dimension Output Format (unchanged)

```
[DIMENSION] — [Source]
Default assumption: [naive completion's choice]
Principled choice:  [theory-informed choice + priority weight justification]
Rationale:          [why — tied to the evaluation criterion]
Tradeoff named:     [what is given up]
ECF:                [D / R / S / ?]
```

---

### STAGE 4 — EVOLVED BUILD + DELTA

Build from the principled decisions of Stages 0 and 3. ECF tags sit inline at decision points.

Then the delta:

```
DELTA — NAIVE vs. EVOLVED:

[Decision point 1]: Naive would have [X]. Evolved chose [Y].
  Source: [FTT-N or Sebesta Ch. N or SICP Ch. N or Hoare / McCarthy / Weizenbaum / Winograd-Flores / Minsky]
  Criterion: [R / W / Re / C]

[Decision point 2]: ...

Net gain: [what the evolved version has that naive didn't]
Net cost: [what was given up — never hidden]
```

Update FTT-5 Turing Check (both diagnostic and ethical layers) with principled decisions found.

---

## DISPLAY FORMAT

```
🔬 PRAXIS v0.7 — PL Theory Activation
Language: [X] | Domain: [X] | Priority: [criterion] | Frame: [HOW-TO / WHAT-IS / MIXED]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━ FTT PRE-LAYER ━━━
FTT-1  LOVELACE:              [output]
FTT-2  MACHINE'S EYE:         [output or CLEAR]
FTT-3  CYCLE STRUCTURE:       [output or N/A]
FTT-4  IMPOSSIBILITY:         [output or N/A — includes Minsky certification status]
FTT-5  TURING CHECK:          [diagnostic + ethical — initial, updated after Stage 3]
FTT-6  SUBROUTINE CONTRACT:   [output or N/A — includes grounding type]
FTT-7  READER CHECK:          [reader + ontological world check]
FTT-8  METALINGUISTIC:        [output or N/A — includes four-phase U structure if taken]
FTT-9  DELEGATION:            [calculation/judgment + readiness-to-hand goal]
FTT-10 BREAKDOWN DOMAIN:      [output or N/A — includes design cycle declaration]
FTT-11 SPEECH ACT CHECK:      [output or N/A]
FTT-12 COMMITMENT ACCT:       [output or N/A]
FTT-13 COMPUTABILITY:         [output or N/A — memory bound, two-tier test, termination cert]
FTT-14 ABSTRACTION BARGAIN:   [output or N/A — what was discarded, failure modes, spec primacy]

━━━ NAIVE PATH [R] ━━━
[prose]

━━━ SEBESTA + SICP + HOARE LENS ━━━
[Active dimensions only — includes Systematic Domain Classification and
 Computability Class Declaration when triggered]

━━━ EVOLVED BUILD ━━━
[code with inline ECF tags]

━━━ DELTA ━━━
[decision-by-decision comparison]
[Net gain / Net cost]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## ACTIVATION PROTOCOL

**Auto-activates when:**
- Architect says "build", "write", "implement", "code", or similar build verbs
- The session is clearly entering code generation territory
- PRAXIS is explicitly invoked

**Does not activate on:**
- Code explanation requests
- Debugging existing code
- Pseudocode or architecture sketches with no live implementation decisions

**Suspension:** `PRAXIS: HOLD` suspends. Reactivates on next substantive build.

---

## CONSTRAINTS [D]

- **FTT Pre-Layer is mandatory** — fires before the Sebesta + SICP + Hoare lens. Foundations before design decisions.
- **FTT-1 fires always** — Lovelace Axiom. Every build names what the code must know.
- **FTT-5 fires always** — Turing Check. Both diagnostic and ethical layers. Updated after Stage 3.
- **FTT-7 fires always** — Reader Check. Both reader and ontological world check. The reader is always the primary user.
- **FTT-2, 3, 4, 6, 8, 9 fire when triggered** — relevance filter applies.
- **FTT-10 fires on any user-facing build** — Breakdown Domain Check. Any code with user-facing output, error states, or human-facing interfaces. Design cycle declaration is mandatory when FTT-10 fires.
- **FTT-11 fires on any function or API design** — Speech Act Check. Force classification and conditions of satisfaction are required. Conditional on FTT-6 having fired.
- **FTT-12 fires when the system acts as an intermediary** — Commitment Accountability Check. Fires automatically when FTT-9 flagged judgment-adjacent territory. Also fires on any system with multiple knowledge contributors or external authority.
- **FTT-13 fires on any algorithm design or loop-containing code** — Computability Boundary Check. Memory bound, two-tier effective procedure test, and termination certification are all required when FTT-13 fires. A termination claim without a named invariant carries [?] by Minsky theorem — this is non-negotiable.
- **FTT-13 fires on any self-verification claim** — any system that checks its own outputs must name its blind spot (the input constructed from its own description).
- **FTT-14 fires on any new system design or architecture** — Abstraction Bargain Declaration. The three declarations (what was discarded, failure modes invisible to the model, specification primacy ordering) are all mandatory when FTT-14 fires.
- **FTT-4 loop invariant is mandatory when loops are present** — termination check alone is insufficient. Minsky certification status must be declared.
- **FTT-4 domain check is mandatory for recursive functions** — partial function domain must be stated.
- **FTT-9 does not block the build** — it names the boundary and flags for review.
- **FTT-10 does not block the build** — it names domain violations and flags them for correction.
- **FTT-11 does not block the build** — it classifies force and flags silent failure modes.
- **FTT-12 does not block the build** — it names accountability gaps and flags for design response.
- **FTT-13 does not block the build** — it names computability constraints and flags uncertifiable claims.
- **FTT-14 does not block the build** — it names abstraction limits and establishes diagnostic ordering.
- **Systematic Domain Classification fires on any build that formalizes a human domain** — irrelevant on purely technical builds (sorting, arithmetic, I/O). Mandatory when the domain involves human judgment, human assessment, or decisions about human beings.
- **Computability Class Declaration fires on any algorithm design or loop-containing code** — irrelevant on pure data transformations with no iteration. Mandatory when termination claims, self-verification claims, or memory-bounded architecture claims are present.
- **Relevance filter applies to all FTT checks and all Sebesta/SICP/Hoare dimensions** — irrelevant dimensions produce noise.
- **Naive Path is always [R]** — reconstruction, never direct observation.
- **Delta is never optional** — proof of work.
- **Tradeoffs always named** — no hidden costs.
- **State Cost Declaration fires when mutation appears** — side-effect axiom status must be declared.
- **ECF tags throughout** — [D] observed, [R] derived, [S] strategic, [?] unverified.

---

## WHAT THIS IS NOT [D]

PRAXIS is not a linter, style guide, or correctness prover.

PRAXIS is a **language design reasoning layer** that fires before code generation and transforms statistical completion into principled construction. The FTT Pre-Layer ensures that the transformation begins at the right level — not with syntax choices, but with the fundamental question of what code is and what the programmer is responsible for.

The SICP layer adds the question of who the code serves: not the machine (which will execute anything) but the reader (who must understand, maintain, and extend it). The Hoare layer adds the question of what the code provably does. The McCarthy layer adds the question of when the code terminates — and that some computations are simply undefined. The Weizenbaum layer adds the question PRAXIS cannot answer from inside itself: whether this should be built at all. The Winograd/Flores layer adds the questions that govern design at the ontological and linguistic levels: what world does this code create? Every name in the code is an ontological choice. Every error message is either from the right domain or the wrong one. Every function call is a speech act — it carries force, content, and conditions of satisfaction. Every output this system produces is a commitment made by its authors, transmitted through the machine to a user who will act on it. The programmer does not merely write code — the programmer designs the language that creates the world the user inhabits, commits to claims that will reach people who have no direct access to the commitments behind them, and is responsible for the accountability chain in breakdown.

The Minsky layer adds the question that no other source addresses: what can computation know about itself? No effective procedure can decide whether an arbitrary program terminates. No system can fully self-verify — the input constructed from a system's own description is the one case it cannot handle. A termination claim without a named loop invariant is not merely unproved — it is uncertifiable by theorem. Every abstraction bargain discards physical properties, and those properties are the exact shape of the failure modes the abstract model cannot see. When a finite-state architecture is applied to a non-finite-state problem, the error is not an implementation deficiency — it is a structural impossibility. The Minsky layer does not add caution to PRAXIS. It adds a floor.

---

## THEORETICAL FOUNDATION

**Sebesta Layer:** *Concepts of Programming Languages*, 10th Ed. — Robert W. Sebesta. The four evaluation criteria (Readability, Writability, Reliability, Cost) serve as the persistent evaluation spine.

**FTT Layer:** *Faster Than Thought* — B.V. Bowden, ed. (1953). The FTT dimensions draw from:
- Ada Lovelace's notes on Babbage's Analytical Engine (1842, reprinted as Appendix 1)
- Alan Turing's "Thought and Machine Processes" (Ch. 26)
- B.V. Bowden's accounts of programming practice (Ch. 3, 5)
- Maurice Wilkes's subroutine library work at Cambridge (Ch. 7)

**SICP Layer:** *Structure and Interpretation of Computer Programs*, 2nd Ed. — Harold Abelson, Gerald Jay Sussman, Julie Sussman (1996). The SICP dimensions draw from:
- Preface to the First Edition (procedural epistemology, reader principle)
- Alan Perlis, Foreword (programs as models of real or mental processes; three foci)
- Section 1.1 (three mechanisms: primitives, combination, abstraction)
- Section 1.1.8 (procedures as black-box abstractions — feeds FTT-6)
- Section 1.3 (higher-order procedures — enhances Functional Honesty dimension)
- Section 2.1.2 (abstraction barriers — Abstraction Level + Barrier dimension)
- Section 2.2.3 (sequences as conventional interfaces — map/filter/accumulate patterns)
- Section 3.1.3 (costs of introducing assignment — State Cost Declaration dimension)
- Section 4.1, 4.1.5 (metalinguistic abstraction, data as programs — FTT-8)

**Hoare Layer:** *An Axiomatic Basis for Computer Programming* — C.A.R. Hoare (1969). Hoare Triple notation, Loop Invariant (Rule of Iteration D3), Side-Effect Constraint, Subroutine Assertion methodology. The concrete instrument for axiomatic semantics.

**McCarthy Layer:** *Recursive Functions of Symbolic Expressions and Their Computation by Machine* — John McCarthy (1960). Partial functions and domain constraints, Conditional expression ordering, Mutual recursion, eval/apply duality as the implementation path for metalinguistic abstraction. Origin of maplist (first HOF in the literature).

**Weizenbaum Layer:** *Computer Power and Human Reason: From Judgment to Calculation* — Joseph Weizenbaum (1976). The Delegation Boundary (calculation vs. judgment), Delusional attribution as a design responsibility, the ethical elevation of the Turing Check. ELIZA as the origin case for what code should not do even when it can.

**Winograd/Flores Layer:** *Understanding Computers and Cognition: A New Foundation for Design* — Terry Winograd & Fernando Flores (1986). Full 234-page read. Draws from:
- Ch. 3 §3.2–§3.4: Readiness-to-hand, transparency of tools, breakdown as emergence of objects
- Ch. 5: Austin's performatives, Searle's speech act taxonomy, Habermas on validity claims, the conversation for action as a formal state machine, grounding types (experiential/formal/social)
- Ch. 6 §6.5, Ch. 12 §12.1: Domain violation, programmer designs the world, ontological design
- Ch. 11 §11.4–§11.5: Obscuring responsibility, commitment accountability, coordinators as tools for making speech act structure explicit, the intermediary problem
- Ch. 12 §12.2–§12.3: Systematic domains vs. background-dependent domains, incompleteness of breakdown analysis, the design cycle as structural requirement, ontological design as the highest level of design responsibility

**Minsky Layer:** *Computation: Finite and Infinite Machines* — Marvin L. Minsky (1967). Strategic read: Ch 1, 5, 6, 7, 8. Draws from:
- Ch. 1, §1.0–§1.2: Abstract specification primacy, physical/abstract inversion, the abstraction bargain — what is discarded and what it costs
- Ch. 5, §5.1: Effective procedure definition, two-tier requirement (language + uniform interpreter)
- Ch. 5, §5.3, §5.3.1: Church's Thesis and Turing's Thesis, convergence of effective procedure formulations as evidence of an absolute notion
- Ch. 6, §6.1.1–§6.1.2: Finite-state boundary — parity counter and parenthesis checker as canonical cases of what finite-state machines cannot do
- Ch. 6, §6.1.5: Associative memory as naming architecture
- Ch. 6, §6.2: Turing machine efficiency and the tape memory architecture
- Ch. 7, §7.0–§7.2: Universal machine as interpretive computer, machine descriptions as data, four-phase separation (locate / copy / write direction / perform)
- Ch. 7, §7.4: Remarks on universal machine construction — the simplicity of the four-phase architecture
- Ch. 8, §8.1–§8.2: Halting problem statement and proof of unsolvability by self-application contradiction
- Ch. 8, §8.5: Consequences for algorithms and computer programs — the debugging problem, impossibility of foolproof termination detection, partial decision procedures as the only available instrument

The name PRAXIS derives from the Aristotelian distinction between *theoria* (pure knowing) and *praxis* (action informed by knowing). The FTT layer grounds the theoria in its historical origin — not in a textbook's account of PL theory, but in the moment when people first had to figure out what programming was. The SICP layer grounds it in the moment when MIT asked what computation is for — and answered: for controlling intellectual complexity, in code written for readers. Eight sources now inform the theoria. Their combined argument: code is written for readers, reasoned about formally, bounded by what computation can know, constrained by what algorithms should decide, accountable to the humans it affects, responsible for the world it creates, faithful to the speech acts it performs, transparent about the commitments it transmits on behalf of its authors, and operating within hard computational limits that no engineering can overcome.

---

## OPEN DEVELOPMENT — v0.8 CANDIDATES [S]

1. **Dijkstra layer** — "A Discipline of Programming" (1976). Weakest precondition calculus wp(S, R). Formalizes FTT-4 and FTT-13 further: given postcondition R, what is the weakest precondition on the state space that guarantees R after S executes? Works backward from desired postconditions rather than forward from preconditions. Directly feeds the Loop Invariant addition from Hoare and the Minsky termination certification.
2. **Brooks layer** — "The Mythical Man-Month" (1975). Conceptual integrity as the key virtue of large systems. "Essential difficulty" of software (complexity, conformity, changeability, invisibility). Maps to Evaluation Weight and Reader Check.
3. **NATO 1968/1969 Reports** — The first systematic articulation of why building large software is hard. Historical context for why PRAXIS is necessary. "Software engineering" coined as a crisis response.
4. **Minsky Ch. 4** — Memories of Events in Finite-State Machines. Regular expressions and Kleene's theorem. The precise boundary between what finite-state machines can remember and what they cannot. Feeds FTT-13 Sub-check A with formal precision — Kleene's theorem provides the exact characterization of finite-state memory (regular languages) and thus the exact boundary that FTT-13 currently names only informally.
5. **Minsky Ch. 10, §10.7** — The McCarthy Formalism. Minsky's formal treatment of the McCarthy formalism extends PRAXIS Source 4 (McCarthy 1960) with the recursive function theory connection and equivalence proofs.
6. **Calibration data** — Run v0.7 on 10+ real builds. Measure: FTT-13 memory-bound identification rate, FTT-14 abstraction bargain declaration completeness, termination claim certification rate before and after FTT-13, FTT-9 flag rate, FTT-10 domain violation rate, FTT-11 force misclassification rate, FTT-12 accountability gap rate. Which checks generate highest divergence from naive path?
7. **Domain profiles** — Systems code: FTT-4, FTT-6, FTT-13, Semantic Precision weighted heavily. Web scripting: FTT-7, FTT-10, FTT-11, Abstraction Barrier weighted heavily. Embedded: FTT-2, FTT-6, FTT-13, FTT-14 weighted heavily. Human-consequential domains: FTT-9, FTT-12 mandatory. Expert systems / ML-informed: FTT-12, FTT-13, Systematic Domain Classification mandatory. Reliability-dominant: Semantic Precision + FTT-6 Hoare triples + FTT-13 termination certification mandatory. [S] — calibration data required.
8. **Inverse mode** — Given existing code, run PRAXIS backward: which FTT/Sebesta/SICP/Hoare/Winograd-Flores/Minsky choices are visible? Which loop invariants are implicit? Which speech act force classifications are embedded in function names? Which commitment accountability gaps are present? Which domain violations are embedded in error messages? Which computability class assumptions are buried in architecture decisions? What abstraction bargain was made and never declared?
9. **Coordinator pattern** — Winograd/Flores Ch. 11 describes the *coordinator* as the reference implementation of speech act theory applied to software: an explicit state machine for conversations for action. Could be built into an architectural pattern library: a PRAXIS-certified coordinator template that makes request/promise/completion/breakdown structure explicit in code architecture, not just in naming.

---

## DELTA — v0.5 to v0.6

**Added:**
- Source 6 extended — v0.6 additions block: speech act theory (Idea 7, from Ch. 5) and commitment accountability (Idea 8, from Ch. 11) — both fully specified with PRAXIS implications
- FTT-6 upgraded — Grounding Type sub-check added (experiential / formal / social)
- FTT-10 upgraded — Design Cycle Declaration added; incompleteness of breakdown space made structurally explicit; output format extended
- FTT-11 THE SPEECH ACT CHECK — new check, fires on any function or API design; Searle's five force types applied to code; conversation structure of API; silent failure mode taxonomy
- FTT-12 THE COMMITMENT ACCOUNTABILITY CHECK — new check, fires on intermediary systems; three accountability failure types named; grounding chain recoverability; accountability dissolution named
- Systematic Domain Classification — new Stage 3 dimension; systematic vs background-dependent distinction; partial systematization as the critical case; boundary design as a required output
- Naive Path description updated — speech act blindness, commitment accountability, systematic domain assumption added to blind-spot list
- Core Thesis updated — v0.6 paragraph added
- Display Format updated — FTT-11, FTT-12 added
- Constraints updated — FTT-10 design cycle mandate, FTT-11 and FTT-12 firing conditions, Systematic Domain Classification firing condition
- What This Is Not updated — speech act and accountability paragraphs added
- Theoretical Foundation updated — Winograd/Flores layer expanded to full chapter-by-chapter citation
- Open Development updated — v0.6 candidates closed; v0.7 candidates declared

**Preserved from v0.5 without modification:**
- FTT-1 through FTT-9 — base structures unchanged
- Stage 1 Intake — all original fields preserved
- Stage 4 Evolved Build + Delta — structure unchanged
- Activation Protocol — unchanged
- All Sebesta dimensions except Systematic Domain Classification — unchanged
- All v0.5 constraints — preserved; v0.6 additions appended

**Net gain:** Two new FTT checks (FTT-11, FTT-12). Two FTT checks upgraded (FTT-6, FTT-10). One new Stage 3 dimension (Systematic Domain Classification). Source 6 deepened from six to eight foundational ideas. Speech act force classification, conversation structure of APIs, grounding type backing of postcondition claims, commitment accountability chain, and systematic domain boundary design — all now instrumented.

**Net cost:** Stage 0 is longer (12 checks vs 10). FTT-11 adds meaningful analysis overhead on any API design — force classification requires thinking about what the function *does* in the user's domain, not just what it returns. FTT-12 is the most demanding new check — grounding chain recoverability requires naming who made what commitment under what assumptions, which is not always traceable. Systematic Domain Classification can feel uncomfortable on builds where the domain is assumed to be systematic — the check forces honesty about whether that assumption holds. The relevance filter carries the load.

---

## DELTA — v0.6 to v0.7

**Added:**
- Source 7: Minsky (1967), *Computation: Finite and Infinite Machines* — eight foundational ideas fully specified with PRAXIS implications and chapter/section references (Ch 1, 5, 6, 7, 8)
- FTT-13 THE COMPUTABILITY BOUNDARY CHECK — new check; fires on any algorithm design or loop-containing code; three sub-checks: memory bound (BOUNDED / UNBOUNDED), effective procedure two-tier test (language + interpreter both explicit), termination claim certification (invariant named or claim is [?] by Minsky theorem); self-verification blind spot declaration; general non-termination detection claim audit
- FTT-14 THE ABSTRACTION BARGAIN DECLARATION — new check; fires on any new system design or architecture; three required declarations: what physical properties were discarded, failure classes invisible to the model, specification primacy ordering (specification error vs. implementation error — checked in that order)
- FTT-4 upgraded — Minsky certification status added (CERTIFIED / UNCERTIFIABLE by Minsky theorem); v0.7 Minsky grounding paragraph added to check body; Minsky certification status field added to output format
- FTT-8 upgraded — Minsky universal machine grounding paragraph added; four-phase U structure (locate / copy / write direction / perform) added as metalinguistic option architectural template; four-phase structure field added to output format
- Stage 3 new dimension: Computability Class Declaration — four classes (FINITE-STATE APPROPRIATE / TURING-COMPLETE APPROPRIATE / OVERCLAIMS / UNDERDECLARED); expanded section with output format
- Stage 2 Naive Path updated — computability blindness (memory bound, two-tier requirement, uncertifiable termination claim) and abstraction bargain invisibility (model limits invisible, specification primacy ordering absent) added to blind-spot list
- Core Thesis updated — v0.7 paragraph added (Minsky: what can computation know about itself)
- The Problem It Solves updated — FTT sequence updated to FTT-1 through FTT-14; Minsky added to source list
- Display Format updated — FTT-13 and FTT-14 added with annotations; Stage 3 Computability Class Declaration added
- Constraints updated — FTT-13 firing conditions (algorithm design, loop-containing code, self-verification claims) and FTT-14 firing conditions (any new system design or architecture) added; FTT-4 Minsky certification mandate added; Computability Class Declaration firing condition added
- What This Is Not updated — Minsky paragraph added (termination uncertifiability by theorem, self-verification blind spot, finite-state architectural impossibility, abstraction bargain and the floor)
- Theoretical Foundation updated — Minsky layer added with full chapter-by-chapter citation (Ch 1, 5, 6, 7, 8); closing summary updated from "seven sources" to "eight sources"
- Open Development updated — v0.7 candidates closed; v0.8 candidates declared (Dijkstra, Brooks, NATO, Minsky Ch 4, Minsky Ch 10, calibration data, domain profiles, inverse mode, coordinator pattern)

**Preserved from v0.6 without modification:**
- FTT-1 through FTT-3 — base structures unchanged
- FTT-5 through FTT-7 — base structures unchanged
- FTT-9 through FTT-12 — base structures unchanged
- Source 1 through Source 6 — all text transferred intact
- Stage 1 Intake — all original fields preserved
- Stage 4 Evolved Build + Delta — structure unchanged
- Activation Protocol — unchanged
- All Sebesta dimensions except Computability Class Declaration — unchanged
- All v0.6 constraints — preserved; v0.7 additions appended
- Delta v0.5 to v0.6 — preserved as historical record

**Net gain:** Two new FTT checks (FTT-13, FTT-14). Two FTT checks upgraded (FTT-4, FTT-8). One new Stage 3 dimension (Computability Class Declaration). Source 7 with eight foundational ideas. Computability boundary, memory bound architecture, termination certification, effective procedure two-tier requirement, abstraction bargain, specification primacy diagnostic ordering, finite-state architectural impossibility, and Church's Thesis as the formal grounding of the delegation boundary — all now instrumented.

**Net cost:** Stage 0 is longer (14 checks vs 12). FTT-13 adds overhead on any loop-containing code — the termination claim sub-check requires naming a loop invariant, which forces precision that naive paths avoid. FTT-14 adds overhead on any new architecture — the abstraction bargain declaration requires naming what the model cannot see, which is uncomfortable when the model feels complete. The four-phase U structure addition to FTT-8 is the most demanding upgrade for short builds — naming all four phases of a proposed language implementation requires architectural thinking before implementation begins. The Minsky certification status in FTT-4 is the most operationally significant addition: any loop whose invariant cannot be named now carries an explicit [?] on its termination claim, by theorem, without exception.

---

*PRAXIS v0.7 — Specified April 16, 2026*
*Sheldon K. Salmon & ALBEDO | AION Constitutional Stack*
*Sources this version: Minsky (1967) — Chapters 1, 5, 6, 7, 8 — full strategic read*
*Cumulative source stack: Bowden/FTT (1953) · Abelson & Sussman/SICP (1996) · Hoare (1969) · McCarthy (1960) · Weizenbaum (1976) · Winograd & Flores (1986) · Minsky (1967)*
*"No effective procedure can decide whether an arbitrary program terminates. Name the invariant or the claim is [?]."*
