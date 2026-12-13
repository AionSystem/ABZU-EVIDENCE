# FUNCTIONAL-ARCHITECTURE v4.0

## A Framework for Function Design and Composition

**Architects:** Sheldon K. Salmon & ALBEDO
**Date:** April 2026
**Supersedes:** v3.0 (April 2026)
**Status:** M-NASCENT
**Purpose:** Establish a universal language for discussing, designing, assessing, and implementing functions in software — grounded in formal programming language theory and the PRAXIS v0.7 PL Theory Activation Layer.

---

## VERSION HEADER — VUP COMPLIANCE

**New version:** FUNCTIONAL-ARCHITECTURE v4.0
**Date:** April 16, 2026
**Supersedes:** FUNCTIONAL-ARCHITECTURE v3.0 (April 2026)
**Changelog summary:** PRAXIS v0.7 Minsky layer integrated. Two new FTT checks added (FTT-13 Computability Boundary, FTT-14 Abstraction Bargain). FTT-4 and FTT-8 upgraded. Two new principles (P-19, P-20). One principle upgraded (P-13). FQI sub-factors added (F, G) and Sub-factor A upgraded. Metadata schema extended. Two new anti-patterns (AP-18, AP-19). AP-10 upgraded. Two new testing patterns (14, 15). §14 Pre-Check upgraded to v1.2. §15 Metalinguistic Question upgraded with four-phase U structure.
**Preservation declaration:** All sections not listed in the changelog below transferred intact from FUNCTIONAL-ARCHITECTURE v3.0. No silent compressions. No summary replacements.

---

## CHANGELOG: v3.0 → v4.0

| Section | Change | Source |
|---|---|---|
| Version Header | **UPDATED** — v4.0, April 16 2026, supersedes v3.0 | VUP v1.0 |
| §0 | **UPDATED** — PRAXIS v0.7 reference; FTT-13 computability boundary and FTT-14 abstraction bargain added to purpose list; Minsky (1967) added to theoretical basis | PRAXIS v0.7 |
| §2 Axis 3 | **UPGRADED** — Minsky certification grounding added to tail-recursive, general recursive, and mutual-recursive row notes; loop invariant note upgraded with "uncertifiable by Minsky theorem" language | PRAXIS FTT-4 v0.7 upgrade, Minsky (1967) |
| §3 | **UPGRADED P-13** — Minsky certification status added: a loop invariant that cannot be named renders the termination claim UNCERTIFIABLE by theorem, not merely unproved. **ADDED P-19 Computability Boundary**. **ADDED P-20 Abstraction Bargain Declaration**. | PRAXIS FTT-13, FTT-14, Minsky (1967) |
| §5 | **UPGRADED Sub-factor A** — Minsky theorem language added: unnamed invariant = UNCERTIFIABLE, not merely unproved. Simplicity cap updated from 0.5 to 0.4 for uncertifiable claims. **ADDED Sub-factor F** — Computability Class Declaration. **ADDED Sub-factor G** — Abstraction Bargain Declaration, affecting Contract Completeness axis. Scoring axes table Simplicity guideline updated. | PRAXIS FTT-13, FTT-14, Minsky (1967) |
| §6 | **UPDATED** schema version to "4.0". **ADDED** `computability_boundary` block to `praxis:` metadata. **ADDED** `abstraction_bargain` block to `praxis:` metadata. | PRAXIS FTT-13, FTT-14 |
| §7 | **UPGRADED AP-10** — "loop correctness unproved" replaced with "termination claim UNCERTIFIABLE by Minsky theorem". FQI Simplicity cap tightened from 0.5 to 0.4. **ADDED AP-18 Uncertified Termination Claim**. **ADDED AP-19 Abstraction Bargain Concealment**. | PRAXIS FTT-13, FTT-14, Minsky (1967) |
| §8 | **ADDED Pattern 14** — Computability Boundary Testing. **ADDED Pattern 15** — Abstraction Bargain Audit. | PRAXIS FTT-13, FTT-14 |
| §12 | **UPDATED** PRAXIS integration row to v0.7 | PRAXIS v0.7 |
| §13 | **UPDATED** Summary — computability boundary and abstraction bargain bullets added; closing paragraph updated for v4.0 scope | v4.0 scope |
| §14 | **UPGRADED** PRAXIS Function Pre-Check to v1.2 — FTT-4 upgraded (Minsky certification field added), FTT-8 block added (was absent from v1.1), FTT-13 COMPUTABILITY BOUNDARY CHECK added, FTT-14 ABSTRACTION BARGAIN DECLARATION added. Naive path description updated. FTT Relevance Filter updated with FTT-8, FTT-13, FTT-14 rows. Pre-Check version → v1.2 | PRAXIS v0.7 |
| §15 | **UPGRADED** Implementation Path — Minsky four-phase U structure (locate / copy / write direction / perform) added as the architectural template for any metalinguistic option taken; four-phase separation declared as a required output | PRAXIS FTT-8 v0.7 upgrade, Minsky (1967) Ch. 7 |
| Footer | **UPDATED** — PRAXIS v0.7; Minsky (1967) added to source stack | v4.0 scope |

**All other sections preserved intact from v3.0.**

---

## CHANGELOG: v2.0 → v3.0

*Preserved as historical record.*

| Section | Change | Source |
|---|---|---|
| §0 | **UPDATED** — PRAXIS v0.6 reference; speech act classification, systematic domain classification, and commitment accountability added to purpose list | PRAXIS v0.6 |
| §2 Axis 1 | **ADDED** Illocutionary Force column — speech act classification for each function type | PRAXIS FTT-11, Winograd & Flores Ch. 5 |
| §2 Axis 5 | **ADDED** Systematic Domain sub-classification — systematic vs. background-dependent domain annotation | PRAXIS Systematic Domain Classification, Winograd & Flores Ch. 12 |
| §3 | **ADDED P-17 Speech Act Alignment**, **P-18 Commitment Accountability**. **UPGRADED P-15** — Systematic Domain sub-check added. **UPGRADED P-16** — Design Cycle Declaration added | PRAXIS FTT-11, FTT-12, FTT-10 v0.6 upgrade |
| §5 | **ADDED** Grounding Type sub-factor to Contract Completeness. **ADDED** Speech Act Clarity sub-factor to Clarity axis. | PRAXIS FTT-6 upgrade, FTT-11 |
| §6 | **ADDED** `speech_act`, `commitment_accountability`, and `systematic_domain` blocks to `praxis:` metadata | PRAXIS FTT-11, FTT-12, Winograd & Flores Ch. 12 |
| §7 | **ADDED AP-15 Force Mismatch**, **AP-16 Commitment Concealment**, **AP-17 Systematization Pretense** | PRAXIS FTT-11, FTT-12, Winograd & Flores Ch. 12 |
| §8 | **ADDED** Speech Act Verification and Commitment Accountability Audit testing patterns | PRAXIS FTT-11, FTT-12 |
| §12 | **UPDATED** PRAXIS integration row to v0.6 | PRAXIS v0.6 |
| §13 | **UPDATED** Summary — speech act alignment, systematic domain, and commitment accountability added | v3.0 scope |
| §14 | **UPDATED** PRAXIS Function Pre-Check — FTT-6 upgraded (grounding type added), FTT-10 upgraded (design cycle declaration added), FTT-11 SPEECH ACT CHECK added, FTT-12 COMMITMENT ACCOUNTABILITY CHECK added. FTT Relevance Filter updated. Pre-Check version → v1.1 | PRAXIS v0.6 |

**All other sections preserved intact from v2.0.**

---

## §0 — Purpose

A function is the atomic unit of behavior in code. Yet most developers learn functions implicitly and lack a formal vocabulary for discussing their properties. This framework provides:

- A taxonomy of function types by purpose, purity, structure, binding mode, epistemic claim, and **illocutionary force**.
- Design principles for robust, maintainable functions — including referential transparency, closure discipline, contract formalization, ontological name discipline, the calculation/judgment boundary, **speech act alignment, commitment accountability, computability boundary discipline, and abstraction bargain declaration**.
- Composition patterns for building complex systems from simple functions, annotated with scoping risk, binding behavior, and HOF abstraction pattern.
- A scoring rubric (Function Quality Index v2.0) with enhanced side effect scoring, binding clarity, contract completeness — including **grounding type, speech act clarity, computability class, and abstraction bargain** sub-factors.
- A formal Side Effect Taxonomy (7 tiers) replacing the prior binary model.
- A Binding Time Reference grounding function properties in programming language theory.
- Language-Specific Calibration Notes — because "purity" in Haskell, Python, and C mean fundamentally different things.
- **The PRAXIS Function Design Protocol** — a pre-write instrument adapting PRAXIS v0.7's FTT Pre-Layer to function-level design.
- **The Metalinguistic Question** — a test for when a function should not be written, and a language should be defined instead — including the Minsky four-phase universal machine architecture as the implementation template.
- Guidance for function-level documentation and testing.

**Theoretical basis for v4.0 additions:**
PRAXIS v0.7 — PL Theory Activation Layer (Sheldon K. Salmon & ALBEDO, April 2026).
Additional source: Minsky (1967), *Computation: Finite and Infinite Machines* — Ch. 1, 5, 6, 7, 8. Key additions: computability boundary (FTT-13), abstraction bargain (FTT-14), four-phase universal machine structure (FTT-8 upgrade), Minsky termination certification (FTT-4 upgrade).

**Theoretical basis for v3.0 additions (preserved):**
PRAXIS v0.6 — PL Theory Activation Layer (Sheldon K. Salmon & ALBEDO, April 2026).
Source stack: Bowden/FTT (1953) · Abelson & Sussman/SICP (1996) · Hoare (1969) · McCarthy (1960) · Weizenbaum (1976) · Winograd & Flores (1986) [full read — Ch. 5 speech act theory and Ch. 11 commitment accountability integrated].

---

## §1 — Fundamental Definition

A function is a named, reusable block of code that:

1. Accepts zero or more inputs (arguments/parameters).
2. Performs a computation or action.
3. Optionally returns an output.
4. May produce side effects (changes to external state).

**Mathematical model:**
A pure function is a mapping from input domain to output codomain: `f: X → Y`
In software, functions often deviate from mathematical purity for practical reasons.

**Referential Transparency (formal definition — v1.1):**
A function exhibits referential transparency if and only if: any two calls to the function with identical arguments can be substituted for one another anywhere in the program without affecting the program's behavior. This is stronger than determinism: a referentially transparent function's result depends *solely* on its explicit parameters, with no dependency on accessible external state — even external state that happens to be constant during execution.

> **Practical test:** If you can replace every call `f(x)` with its computed value without changing program behavior, the function is referentially transparent.

Referential transparency enables caching, parallel execution, formal reasoning, and reliable testing. Its absence is the primary source of difficult-to-diagnose bugs.

---

## §2 — Taxonomy of Functions

Functions are classified along five orthogonal axes.

---

### Axis 1: By Purpose (What the function does)

*v3.0: Illocutionary Force column added. Source: PRAXIS FTT-11, Winograd & Flores Ch. 5, Austin (1962), Searle (1969).*

Every function call is a speech act. It carries illocutionary force — the kind of act it performs — propositional content (what it is about), and conditions of satisfaction (what must be true for it to complete correctly). The Illocutionary Force column names the force each function type typically exerts. Mismatches between named force and actual behavior are the subject of AP-15.

| Type | Description | Example | Illocutionary Force |
|------|-------------|---------|---------------------|
| Query | Returns information without changing state. | `getUserById(id)` | **ASSERTIVE** — commits to a truth claim about current state. The caller is entitled to treat the return value as grounded. If wrong, grounding is owed. |
| Command | Performs an action that changes state (side effect). | `saveUser(user)` | **DIRECTIVE** — attempts to cause the system to perform an action. Condition of satisfaction: the state change occurs as intended. Failure without signalling is a directive not heard. |
| Transformation | Takes input and produces new output without side effects. | `formatDate(timestamp)` | **ASSERTIVE** — claims the output is the correct transformation of the input. The caller trusts this claim. |
| Validation | Checks input against rules; returns boolean or error. | `isValidEmail(email)` | **ASSERTIVE** — declares the input satisfies or fails the stated conditions. The caller acts on this declaration. Grounding type must be declared (formal, experiential, or social). |
| Factory | Creates and returns new objects or functions. | `createLogger(config)` | **DECLARATION** — brings a new entity into existence by being called. A silent declaration failure (returns an object that does not function as declared) is the highest-risk failure mode. |
| Handler | Responds to events or callbacks. | `onClick(event)` | **DIRECTIVE (received)** — executes in response to a received request from an event source. The handler is the direction target; the event is the directive. |
| Orchestrator | Coordinates multiple other functions. | `processOrder(order)` | **COMMISSIVE** — commits to completing a multi-step action. Opens a conversation that must be completed. Timeout, partial failure, and rollback are the breakdown space of commissive functions. |

> **The force naming rule:** The function's name should signal its force unambiguously. A Query name (`get`, `find`, `fetch`, `check`, `is`, `has`) signals assertive force. A Command name (`save`, `send`, `create`, `delete`, `update`) signals directive force. A Factory name (`create`, `build`, `make`, `initialize`) signals declaration force. An Orchestrator name (`process`, `run`, `execute`, `handle`) signals commissive force. When name and force diverge — AP-15 has fired.

---

### Axis 2: By Purity (How the function interacts with external state)

*Refined in v1.1: side effects and non-determinism are now formally separated.*

| Purity Class | Definition | Properties |
|---|---|---|
| **Pure / Referentially Transparent** | Output depends only on explicit inputs. No side effects. Same input → same output always. No external state read or written. | Cacheable, parallelizable, formally provable, freely substitutable. |
| **Deterministic with Side Effects** | Same input → same output, but produces side effects on external state. | Predictable but not substitutable. Logging functions often fall here. |
| **Idempotent** | Repeated calls with same input produce the same *observable outcome* (not necessarily same effect). May have side effects. | `setStatus(id, "active")` — calling twice doesn't compound. Safer than arbitrary effectful functions. |
| **Effectful / Non-Idempotent** | Produces side effects; repeated calls change cumulative state. | Most command and handler functions. Requires careful orchestration. |
| **Non-Deterministic** | Output varies even with identical inputs. | `Math.random()`, `Date.now()`, network calls. Untestable without mocking. |

> **Key distinction:** A function can be *deterministic* without being *referentially transparent* if it reads external state that happens to be constant. Both properties must be verified independently.

---

### Axis 3: By Structure (How the function is written)

*Refined in v1.1: tail-recursive distinguished; closure capture types added. Refined in v2.0: HOF pattern identification and partial function domain annotation added. v4.0: Minsky certification grounding added to loop and recursive rows.*

| Structure | Description | Example | Notes |
|---|---|---|---|
| Simple | Single responsibility; shallow or no branching. | `add(a, b) { return a + b; }` | |
| Conditional | Contains if/else or switch logic. | `getDiscount(age)` | Conditional ordering is load-bearing when predicates overlap — earlier conditions guard later ones (McCarthy, 1960). |
| **Tail-Recursive** | Calls itself as its *last* operation; no pending work after return. Can be optimized to iteration by the runtime. | `sum(list, acc=0)` | Safe for large inputs; stack does not grow. Prefer over general recursive when possible. **Domain declaration required in v2.0 metadata. v4.0: Minsky certification applies — domain declaration + named termination bound = CERTIFIED; domain undeclared = UNCERTIFIABLE by Minsky theorem.** |
| **General Recursive** | Calls itself embedded within an expression; pending work remains after each call. Stack grows with depth. | `factorial(n)` | Stack overflow risk on deep inputs. **Domain declaration required: for which inputs does termination guarantee hold? (McCarthy, 1960). v4.0: Minsky certification — name the decreasing measure that guarantees termination or the claim is [?] by theorem.** |
| **Mutual-Recursive** | Two or more functions each calling the other. The call graph must be traced through all partners to identify termination conditions. | `isEven(n) → isOdd(n-1)` | **v2.0:** Distinct from simple recursion; requires joint domain declaration for all partners. (McCarthy, 1960). **v4.0: Minsky certification applies across the full mutual-recursive group — name the decreasing measure for the joint call graph.** |
| Higher-Order | Takes or returns other functions. | `map(array, fn)` | **HOF pattern check:** which of map / filter / reduce / accumulate / for-each does this implement? Name the pattern before choosing the form. |
| Async | Returns a Promise or uses async/await. | `fetchData(url)` | **Speech act note (v3.0):** Async functions are commissives — they commit to a future state. The commissive opens a conversation that must complete. Timeout and unhandled rejection are commissive breakdowns. |
| Generator | Yields multiple values over time. Coroutine model: symmetric control transfer. | `function* range(start, end)` | Based on coroutine semantics (Simula origin). |
| Curried | Takes arguments one at a time, returning intermediate functions. Each intermediate function is a closure. | `const add = a => b => a + b;` | Closure capture rules apply — see §2 Axis 4 and §3 Closure Discipline. |
| **Closure (by reference)** | Captures a *reference* to the outer scope variable — sees future changes to that variable. | `let x=1; const f = () => x;` then `x=2; f() // 2` | Source of the classic JavaScript loop bug. |
| **Closure (by value / snapshot)** | Captures the *current value* of the outer scope variable at definition time. | Python: `lambda x=x: x` | Explicit snapshot prevents mutation surprises. |

**HOF Pattern Identification (v2.0 — SICP 2.2.3, McCarthy maplist 1960):**
Every loop has a higher-order function it secretly expresses. Before choosing the loop form, identify the pattern:

| HOF Pattern | What it expresses | Honest form |
|---|---|---|
| **map** | Transform each element; same structure out | `array.map(fn)` |
| **filter** | Select elements meeting a predicate | `array.filter(predicate)` |
| **reduce / fold** | Accumulate from a sequence to a single value | `array.reduce(fn, initial)` |
| **accumulate** | Null value + combiner pattern (McCarthy's maplist origin, 1960) | `accumulate(combiner, nullValue, sequence)` |
| **for-each** | Side effects only; no return value | `array.forEach(fn)` |

Naming the pattern before choosing the form reveals the true abstraction level. A loop that secretly expresses `map` but is written as a `for` loop has chosen a lower abstraction level than the problem requires.

---

### Axis 4: By Binding Mode (How arguments are passed)

*Added in v1.1. Grounded in Sebesta Ch. 9 — Parameter Passing Methods.*

This axis is the most commonly omitted in function design vocabulary and the most consequential for correctness in many languages.

| Binding Mode | Semantics | Who Can Mutate? | Risk Profile | Common In |
|---|---|---|---|---|
| **Pass-by-Value** | A copy of the argument's value is passed. Callee operates on its own copy. | Callee only (its copy). | Safe. Large objects are expensive to copy. | C (primitives), Java (primitives), Python (immutable types) |
| **Pass-by-Reference** | The callee receives an access path (pointer/reference) to the caller's actual variable. Mutations are visible to caller. | Both caller and callee. | **Aliasing risk.** Two names for one memory cell. Unpredictable if caller doesn't expect mutation. | C++ (`&` params), Fortran, PHP `&` |
| **Pass-by-Value-Result** | Copy in at call; compute; copy out at return. No aliasing during execution. | Callee writes back on return. | Subtle differences from pass-by-reference when aliasing is present. | Ada `in out` scalars |
| **Pass-by-Name** (historical) | Textual substitution — the argument expression is re-evaluated on every access. | N/A — no copy, no reference. | Complex and rarely correct outside of specific patterns. Nearly unused in modern languages. | ALGOL 60 (historical reference only) |
| **Object Reference (Java/Python model)** | The reference to the heap object is passed by value. The reference itself cannot be rebound, but the object it points to can be mutated. | Callee can mutate object state; cannot rebind caller's reference. | Mutation of shared objects is visible. Common source of unexpected side effects. | Java, Python, Ruby, C# (class types) |
| **Closure Capture by Reference** | The function captures a reference to the outer scope's variable cell — sees all future changes. | Outer scope owner and any closure. | **Classic bug source.** Loop variable closures in JavaScript (`var`). | JavaScript (`var`), Python inner functions |
| **Closure Capture by Value** | The function captures a snapshot of the value at definition time. | Neither — snapshot is immutable. | Safe. Requires explicit mechanism in some languages. | Python (`lambda x=x:`), Swift capture lists |

**Practical decision rule:**
- Use pass-by-value for small, immutable inputs.
- Use pass-by-reference only when mutation is the explicit, documented intent.
- In JavaScript/Python, always identify whether a closure captures by reference or by value before writing the function.
- Document the binding mode in function metadata (§6).

---

### Axis 5: By Epistemic Claim (What knowledge claim the function makes)

*Added in v2.0. Systematic Domain sub-classification added in v3.0. Source: PRAXIS FTT-9, Weizenbaum (1976); Winograd & Flores (1986) Ch. 12.*

| Class | Definition | Design Implication |
|---|---|---|
| **Computation** | The function claims to produce a deterministic result derivable from its inputs by defined operations. Correctness depends only on correct implementation of those operations. | Appropriate for full delegation to code. FQI targets ≥ 0.85. Formal contract statable. |
| **Heuristic** | The function produces a useful approximation without claiming definitiveness. Outputs are best estimates under incomplete information. | Must be labeled as heuristic. Callers must not treat outputs as ground truth. FQI Contract Completeness penalized if labeled as Computation. |
| **Judgment-Adjacent** | The function makes or feeds a consequential decision about a human being. Even if implemented as a calculation, the *legitimacy* of the output depends on context, wisdom, empathy, or moral responsibility that the code cannot supply. | Requires the Weizenbaum flag. Requires human oversight mechanism. Must be disclosed to users. Cannot be deployed without accountability design. |

**Systematic Domain Sub-Classification (v3.0 — Winograd & Flores, 1986 Ch. 12):**

**Systematic domain:** A domain in which every relevant object, property, and operation can be completely specified by formal rules, and in which the rules are sufficient to determine correct behavior for all cases the system will encounter.

**Background-dependent domain:** A domain in which correct behavior requires judgment — the ability to assess relevance, weigh incommensurable factors, respond to context not captured in the formal specification, and recognize when the rules do not apply. Functions addressing background-dependent domains cannot be Computation — they are Judgment-Adjacent by definition, even if implemented as calculations.

**The critical error — partial systematization:** Most real-world domains contain both systematic sub-domains and background-dependent sub-domains. The error is treating the partially-formalized sub-domain as if it addressed the full domain. A creditworthiness function that computes over explicit financial metrics is *correctly computing over a systematic sub-domain*. It is *incorrectly presented* if labeled as assessing creditworthiness — which is a background-dependent judgment. AP-17 names this error.

**Sub-classification annotation:**

| Annotation | Meaning |
|---|---|
| `SYSTEMATIC` | The domain is fully specifiable; all relevant cases handled by formal rules |
| `BACKGROUND-DEPENDENT` | Domain requires judgment; function is inherently Judgment-Adjacent |
| `PARTIAL-[sub-domain name]` | Domain is background-dependent; function addresses the named systematic sub-domain only. Boundary must be declared in contract. |

> **Rule:** A Computation function in a `PARTIAL` domain must explicitly declare its boundary in the contract. Cases outside the systematic sub-domain must produce a defined non-answer (flag, escalation, or explicit refusal) — not a silently wrong answer calculated as if the case were within scope.

---

## §3 — Function Design Principles

*Principles P-1 through P-10 transferred intact from v1.1. Principles P-11 through P-16 added in v2.0. P-15 and P-16 upgraded in v3.0. Principles P-17 and P-18 added in v3.0. P-13 upgraded in v4.0. Principles P-19 and P-20 added in v4.0.*

| Principle | Statement | Violation Example | Source |
|---|---|---|---|
| **P-1 Single Responsibility** | A function should do one thing, and do it well. | `processAndSaveAndEmail()` — split into three functions. | |
| **P-2 Meaningful Naming** | Function name clearly describes what it does (verb or verb+noun). | `handle()` — bad. `calculateTax()` — good. | |
| **P-3 Explicit Inputs/Outputs** | Prefer arguments and return values over accessing global or outer-scope variables. | Using `window.userId` instead of passing `userId`. | |
| **P-4 Small Size** | Ideally under 20 lines; rarely over 50. | Giant 200-line functions are untestable and unreadable. | |
| **P-5 Avoid Flag Arguments** | Boolean flags often indicate the function does two different things. | `render(true)` — true for what? Prefer `renderEditable()` and `renderReadOnly()`. | |
| **P-6 Fail Fast** | Validate inputs early; throw meaningful errors immediately. | Accessing `user.name` without checking if `user` is null. | |
| **P-7 Command-Query Separation** | A function should either perform an action (command) or return data (query), not both. | `saveAndReturnUser()` — split into `saveUser()` and `getUser()`. | |
| **P-8 Referential Transparency** *(v1.1)* | Design functions to depend only on their explicit parameters. If a function reads external state, document it and ask whether it should be an explicit parameter instead. | A "pure" calculation function that secretly reads a global config object. Same inputs, different outputs depending on hidden state. | Sebesta Ch. 7 |
| **P-9 Closure Discipline** *(v1.1)* | When writing a closure, explicitly identify what it captures, whether by reference or by value, and whether that is the intended behavior. Never capture a loop variable by reference unless you specifically want all closures to share the final loop value. | `for (var i=0; i<3; i++) { arr.push(() => i); }` — all three closures return 3. Use `let` or an explicit snapshot. | Sebesta Ch. 5 |
| **P-10 Aliasing Awareness** *(v1.1)* | When passing objects or arrays, recognize that the callee may hold an alias to your data. If the function is a Query, it must never mutate its parameters. If it mutates, it is a Command and must be named and documented as such. | A function called `getFilteredList()` that also sorts the original array in place. Query name, Command behavior. | Sebesta Ch. 5, 9 |
| **P-11 Knowledge Explicitness** *(v2.0)* | A function must be able to declare what it needs to know in advance to operate correctly, and what it cannot determine itself. If correctness requires information only available at runtime through user intent, unpredictable state, or unseen patterns — that dependency must be named in the contract, not absorbed silently. What the code cannot know, the programmer must supply in design. | A function that calls itself "classifier" but whose correct behavior depends on context it has no access to. The knowledge gap is hidden, not handled. | PRAXIS FTT-1, Lovelace (1842) |
| **P-12 Machine's Eye Discipline** *(v2.0)* | Every function with branching logic must be examined from the machine's perspective — literally, completely, without charity. Every path must be handled. When predicate branches overlap, their order is load-bearing: earlier conditions guard later ones. This is not defensive programming — it is honest specification. | A function that handles the happy path and the most obvious error, with a silent failure for all remaining cases. The machine obeys the unhandled case perfectly. | PRAXIS FTT-2, McCarthy conditional ordering (1960) |
| **P-13 Contract Formalization** *(v2.0, upgraded v4.0)* | Every function that performs a reusable operation should have a statable interface contract: preconditions, postconditions, and side effect specification. Where precision matters, express it as a Hoare triple: `{Precondition} operation {Postcondition}`. If the interface cannot be formally stated, the abstraction is not yet real — it is an implementation dressed as an abstraction. **v4.0 addition — Minsky certification status:** For any function containing a loop, the loop invariant must be named. A loop whose invariant cannot be named does not merely have an unproved termination claim — the claim is UNCERTIFIABLE by Minsky theorem. "No effective procedure can decide whether an arbitrary program terminates." (Minsky, 1967, Ch. 8) The Minsky certification status must appear in the contract: CERTIFIED (invariant and bound named) or UNCERTIFIABLE (carries [?] by theorem — non-negotiable). | A "utility" function whose behavior changes depending on internal state that is never documented. Or: a loop-containing function whose termination is asserted as obvious — no invariant named — when the claim is uncertifiable by theorem. | PRAXIS FTT-6, FTT-4 v0.7, Hoare (1969), Minsky (1967) Ch. 8 |
| **P-14 Ontological Name Discipline** *(v2.0)* | Every name in a function — its name, its parameter names, its return type, its error types — specifies objects that will exist in someone's world. Names drawn from the user's domain of action create usable code. Names drawn from the implementer's domain of mechanism create obstacles. Choose which world your function names are building, and build that world deliberately. | An API function named `handleMailboxServerReloadException()` whose consumer is an end user trying to send a message to a colleague. | PRAXIS FTT-7 Part B, Winograd & Flores (1986) |
| **P-15 Calculation/Judgment Boundary** *(v2.0, upgraded v3.0)* | Before writing a function that makes a decision affecting a human being: name whether this is a calculation task (defined output from defined input) or a judgment task (requiring contextual wisdom, empathy, moral responsibility). Calculation is appropriate for delegation to code. Judgment is not — even when the outputs look identical. A correctly-implemented algorithm is not the same as a human judgment. **v3.0 sub-check — Systematic Domain:** Is the domain being formalized actually systematic (all relevant cases fully specifiable by formal rules) or background-dependent (requiring judgment, context, interpretation for which no complete rule set exists)? If background-dependent, identify and declare the systematic sub-domain. A function that computes over a systematic sub-domain while presenting itself as addressing the full background-dependent domain is systematic in form and judgment-adjacent in effect. Declare the boundary. Design the out-of-bounds response. | A function `recommendSentencing(crimeData)` presented as a utility with no disclosure that it makes a judgment-adjacent decision. Or: `assessCreditworthiness(financialData)` that calculates over explicit financial metrics and presents the result as creditworthiness — without declaring that creditworthiness is background-dependent and the function addresses only a systematic sub-domain. | PRAXIS FTT-9, FTT-12, Weizenbaum (1976), Winograd & Flores (1986) Ch. 12 |
| **P-16 Domain Discipline** *(v2.0, upgraded v3.0)* | Every error message, exception name, state variable, and output value a function produces belongs either to the user's domain of action or the implementer's domain of mechanism. Never mix them. Domain violation forces the user to become a programmer to understand their own failure. **v3.0 addition — Design Cycle Declaration:** No breakdown space analysis is complete. Functions deployed in user-facing contexts must be designed for iteration — breakdown discovery in deployment feeds back into design. Declare the iteration path: how will breakdowns encountered in deployment inform the next revision? A function with no iteration path is designed as if breakdown analysis were complete. It never is. | `throw new Error("ECONNREFUSED: socket hang up at 0.0.0.0:5432")` in a function whose caller is an end user trying to save a document. Or: a user-facing function with no mechanism for surfacing newly discovered breakdown categories to the design process. | PRAXIS FTT-10, Winograd & Flores (1986) |
| **P-17 Speech Act Alignment** *(v3.0)* | Every function name signals an illocutionary force — the kind of act it performs. That signal is a promise to callers. The function's actual behavior must match the force its name signals. Query names signal assertive force; Command names signal directive force; Factory names signal declarative force; Orchestrator names signal commissive force. When name and behavior diverge, the conversation breaks down. The caller's listening does not match the function's speaking. The worst form: a directive that signals success when it did not execute. The silent failure of an assertive that returns a plausible wrong value. The declaration that creates the appearance of a new state without the reality. | `getUserById()` that also writes an audit log entry (assertive name, side effects of a directive). `sendMessage()` that returns `null` on network failure without throwing (directive that silently fails its condition of satisfaction). `initializeSession()` that returns without completing initialization when configuration is missing (declaration that does not bring the state into existence). | PRAXIS FTT-11, Winograd & Flores (1986) Ch. 5, Austin (1962), Searle (1969) |
| **P-18 Commitment Accountability** *(v3.0)* | When a function acts as an intermediary — computing a result, applying rules, classifying input, or transmitting the output of a model — it transmits the commitments of its authors to callers who have no access to those commitments. Those commitments were made within assumptions (a background of pre-understanding about how the function would be used, what inputs it would see, what context it would operate in). Those assumptions will eventually fail to match actual context of use. In breakdown, the question becomes: who made the commitment that produced this failure? Can it be traced? A function that conceals this chain — presenting its output as a fact rather than as the consequence of authored commitments — has obscured accountability. Every output that a caller will act upon should have a recoverable grounding chain. | A `classifyLoanRisk(application)` function that returns a risk score with no indication that the score reflects a model trained on historical data selected by engineers operating within assumptions made by domain experts in a specific business context. In breakdown (a loan applicant harmed by a wrong classification), accountability dissolves into the function. | PRAXIS FTT-12, Winograd & Flores (1986) Ch. 11 |
| **P-19 Computability Boundary** *(v4.0)* | Before designing any algorithm or loop-containing function, declare its computability class. Is this function finite-state appropriate (constant memory, no unbounded loops), Turing-complete appropriate (unbounded computation, inputs determine depth), or is it claiming something beyond what computation can decide? Three required declarations: (1) **Memory bound** — does this algorithm's memory requirement grow with input size, or is it bounded by a constant? Undeclared memory bounds create invisible resource exhaustion in physical execution. (2) **Effective procedure status** — does this algorithm satisfy the two-tier requirement? The language (sequence of operations) must be explicit, and a uniform interpreter capable of executing that language must exist. Algorithms described in prose that cannot be executed by a uniform mechanical procedure are not effective procedures — they are specifications awaiting implementation. (3) **Termination certification** — name the loop invariant and the decreasing bound that guarantees termination. A termination claim without a named invariant is UNCERTIFIABLE by Minsky theorem. The [?] tag on an uncertifiable claim is non-negotiable. No amount of testing certifies termination — only the invariant does. | A function that processes user-generated graphs without declaring whether its algorithm has constant or input-proportional memory requirements. Or: a loop documented as "terminates when the condition is met" without naming the predicate that proves the condition is always reachable. Or: an effective procedure claimed for an algorithm whose interpreter is undefined. | PRAXIS FTT-13, Minsky (1967) Ch. 5, 6, 8 |
| **P-20 Abstraction Bargain Declaration** *(v4.0)* | Every computational model is an abstraction bargain. To reason formally about a function's behavior, physical properties are discarded: continuous time becomes discrete steps, memory limits become infinite, concurrency disappears, hardware failures vanish, numerical precision is exact. These discarded properties are not engineering oversights — they are the necessary cost of formal reasoning. But each discarded property generates a class of failure modes the abstract model cannot see. When a physical function fails to match its abstract specification, the specification is the authority: the first diagnostic act is always to ask whether the specification permits the observed behavior. If yes — the specification is wrong. If no — the implementation deviates. This ordering must be declared before debugging begins. Three required declarations: (1) what physical properties this function's model discards, (2) the failure classes invisible to this model that the discarded properties generate, (3) the specification primacy ordering for diagnostic use. | A function that performs floating-point arithmetic with a postcondition that holds exactly over the reals — without declaring that IEEE 754 floating-point arithmetic violates the postcondition for specific input combinations. In breakdown, debugging proceeds from the wrong direction: the implementation is blamed when the specification was wrong. | PRAXIS FTT-14, Minsky (1967) Ch. 1 |

---

## §4 — Function Composition Patterns

*Columns Scoping Risk and Binding Behavior added in v1.1. HOF Abstraction column and Accumulate/Fold pattern added in v2.0.*

| Pattern | Description | Code Example | Scoping Risk | Binding Behavior | HOF Abstraction |
|---|---|---|---|---|---|
| **Pipeline** | Output of one function becomes input of the next. | `pipe(f, g, h)(x) = h(g(f(x)))` | Low if functions are pure. Each function receives explicit input. | All static (lexical). Each function bound to its own scope. | Expresses a sequential map/transform over a value. |
| **Partial Application** | Fix some arguments of a function, returning a new function. | `const multiplyBy2 = multiply.bind(null, 2)` | Medium. The returned function is a closure capturing the fixed arguments. If those arguments are objects, mutation of the originals affects behavior. | Fixed args captured by reference to their values at bind time. | Expresses parameterization — creating a specialized version of a general function. |
| **Currying** | Transform a multi-argument function into a chain of single-argument functions. Each intermediate result is a closure. | `const add = a => b => a + b` | Medium. Each intermediate function captures its argument from outer scope. | Each step: closure capture of previous argument. In static-scoped languages, captures value (immutable primitives) or reference (objects). | Expresses function specialization — each application fixes one dimension of the computation. |
| **Memoization** | Cache results of pure functions for performance. Only correct for referentially transparent functions. | `const memoizedFib = memoize(fib)` | **High risk if applied to non-pure functions.** Cached results will be returned even when external state has changed, producing stale data. | Static. Cache stores value at first call time. Any subsequent state change is invisible to the memoized function. | Only valid for Computation epistemic class (Axis 5). Never apply to Heuristic or Judgment-Adjacent functions. |
| **Debounce/Throttle** | Limit the rate at which a function executes. | `const debouncedSearch = debounce(search, 300)` | Low-medium. Captures the target function by reference. If the target function is replaced after debounce is set up, the debounced version still calls the original. | Dynamic (calls target function at execution time via stored reference). | Wraps for-each / event-handler pattern with temporal control. |
| **Middleware Chain** | Functions that wrap a core behavior — logging, auth, validation. | `app.use(logger); app.use(auth); app.use(handler)` | Medium. Each middleware typically receives a shared request/response object — an alias passed through the chain. Any middleware can mutate state visible to all subsequent middleware. | Object reference passing. Shared mutable state by design. Document mutation contracts explicitly. | Expresses a sequential filter + transform pipeline over a context object. |
| **Observer / Pub-Sub** | Functions subscribe to events or state changes. | `store.subscribe(updateUI)` | **High risk.** Subscribers are closures that may capture stale outer-scope references. Unsubscription must be managed or memory leaks occur. | Deep binding: subscriber executes in its own lexical scope at definition time, not at the publisher's scope. | Expresses for-each over an event stream — side effects distributed to subscribers. |
| **Continuation** | Pass a function that represents "what to do next" as an explicit parameter. | `fetch(url, onSuccess, onError)` | Medium. Continuations are closures. Their captured scope determines what variables they can access when eventually called. | Deep binding. Continuation executes in its definition environment. | Explicitly names the next step in a computation — related to fold/accumulate when chained. |
| **Accumulate / Fold** *(v2.0)* | Combines a sequence of values into a single result using an initial (null) value and a combiner function. The structurally honest form of any loop that builds a result. | `array.reduce((acc, x) => acc + x, 0)` | Low when pure. The combiner function should be a pure Transformation (Axis 1). If the combiner has side effects, the fold accumulates unpredictably. | Static. Each application of the combiner is independent; accumulator threaded explicitly. | **This is the honest form of any loop with a running total, a growing list, or a merging result.** If you see `let result = []; for(...) result.push(x)` — that is secretly `reduce`. Name it. |

---

## §5 — The Function Quality Index (FQI) v2.0

*All v1.1 axes preserved. Contract Completeness axis added in v2.0. All weights rebalanced in v2.0. Two new Simplicity sub-factors added in v2.0. Grounding Type sub-factor added to Contract Completeness in v3.0. Speech Act Clarity sub-factor added to Clarity in v3.0. No weight changes in v3.0 — additions are sub-factors within existing axes. Sub-factor A upgraded in v4.0. Sub-factors F and G added in v4.0. No weight changes in v4.0.*

Scores range from 0.0 to 1.0 per axis.

### Scoring Axes

| Axis | Weight | What It Measures | Scoring Guideline |
|---|---|---|---|
| **Purity** | 18% | Degree of referential transparency and side effect containment. | Referentially transparent = 1.0; deterministic with contained side effects = 0.7; idempotent effectful = 0.5; non-idempotent effectful = 0.3; non-deterministic = 0.1 |
| **Clarity** | 18% | Naming precision, parameter count, readability of intent — **v3.0: including speech act force alignment.** | Verb+noun name with correctly signalled force, ≤3 params, clear return type = 1.0; vague name = 0.3; force mismatch detected (AP-15) = cap 0.5; >5 params = 0.2 |
| **Simplicity** | 18% | Cyclomatic complexity, recursion type, branching depth, loop invariant declaration, domain declaration, **v4.0: computability class certification.** | ≤2 branches, tail-recursive or non-recursive, invariant named and CERTIFIED, domain stated = 1.0; ≤5 branches = 0.7; general recursive without domain declaration = cap 0.6; invariant unnamed (UNCERTIFIABLE by Minsky theorem) = cap 0.4; >10 branches = 0.2 |
| **Testability** | 13% | Ease of unit testing — inversely related to side effects and external dependencies. | Pure/referentially transparent = 1.0; deterministic with mockable deps = 0.7; requires heavy mocking = 0.4; non-deterministic with no mock points = 0.1 |
| **Documentation** | 8% | Presence and quality of documentation (JSDoc/docstring). | Full doc with purpose, params, return, example = 1.0; partial = 0.5; none = 0.0 |
| **Binding Clarity** *(v1.1)* | 13% | Whether the parameter passing mode and closure capture behavior are explicit, correct, and appropriate for the function's purpose. | All params pass by value or documented reference intent; no surprise aliasing = 1.0; one undocumented reference param = 0.6; closure with unexamined capture = 0.4; aliasing mutation in a Query function = 0.0 |
| **Contract Completeness** *(v2.0)* | 12% | Whether the function has an explicit, statable interface contract — **v3.0: including grounding type and systematic domain boundary. v4.0: including abstraction bargain declaration.** | Formal Hoare triple with grounding type and abstraction bargain declared = 1.0; informal but complete contract = 0.8; partial contract (return type only) = 0.5; no contract = 0.2; contract cannot be stated = 0.0; background-dependent domain without sub-domain boundary declared = cap 0.6; abstraction bargain undeclared on new system design = cap 0.7 |

### FQI Formula v2.0

```
FQI = (Purity × 0.18) + (Clarity × 0.18) + (Simplicity × 0.18)
    + (Testability × 0.13) + (Documentation × 0.08)
    + (Binding Clarity × 0.13) + (Contract Completeness × 0.12)
```

*Weights sum to 1.00. Unchanged from v2.0. v3.0 and v4.0 additions are sub-factors within existing axes.*

### Simplicity Sub-Factors

**Sub-factor A — Loop Invariant Declaration** *(Hoare, 1969; upgraded v4.0 with Minsky theorem)*
For any conditionally-terminating loop:
- Invariant explicitly named in contract or comment, with decreasing bound → CERTIFIED; no cap applied
- Invariant named but bound not stated → CERTIFIED (partial); Simplicity × 0.9
- Invariant not named → UNCERTIFIABLE by Minsky theorem; Simplicity score capped at 0.4. This is not a style penalty — a termination claim without a named invariant is uncertifiable by theorem, not merely informal. The cap reflects the theorem, not preference.

**Sub-factor B — Recursive Domain Declaration** *(McCarthy, 1960)*
For any recursive or mutual-recursive function:
- Domain (inputs guaranteeing termination) explicitly declared → no cap applied
- Domain not declared → Simplicity score capped at 0.6

Both sub-factors apply simultaneously if a function contains both a loop and a recursive call.

### Clarity Sub-Factors

**Sub-factor C — Speech Act Force Alignment** *(Winograd & Flores, 1986; Searle, 1969 — PRAXIS FTT-11)*
For any function:
- Function name correctly signals illocutionary force; behavior matches named force → no cap applied
- Minor force ambiguity (e.g., name could signal either assertive or directive) → Clarity score × 0.8
- Clear force mismatch: name signals one force, behavior exerts another → Clarity score capped at 0.5
- Silent failure of directive or declaration — success signal returned when action did not complete → Clarity score capped at 0.3

### Contract Completeness Sub-Factors

**Sub-factor D — Grounding Type Declaration** *(Winograd & Flores, 1986 — PRAXIS FTT-6 upgrade)*
For any postcondition claim (assertive speech act made by the function):
- Grounding type declared (EXPERIENTIAL / FORMAL / SOCIAL) for each postcondition → Contract Completeness × 1.0 applied
- Grounding type omitted → Contract Completeness × 0.85 applied
- Grounding type declared but inaccurate (e.g., claims FORMAL but postcondition is not formally derivable) → Contract Completeness capped at 0.5

**Sub-factor E — Systematic Domain Boundary** *(Winograd & Flores, 1986 — PRAXIS Systematic Domain Classification)*
For any function addressing a non-trivially human domain:
- Domain classified as SYSTEMATIC or PARTIAL-[sub-domain] with boundary explicitly declared → no cap applied
- Background-dependent domain addressed without sub-domain boundary declared → Contract Completeness capped at 0.6
- Function presents as SYSTEMATIC but addresses background-dependent domain without acknowledgment (AP-17) → Contract Completeness = 0.0

**Sub-factor F — Computability Class Declaration** *(Minsky, 1967 — PRAXIS FTT-13; v4.0)*
For any function containing a loop or recursive call, or making termination or memory-bound claims:
- Computability class declared (FINITE-STATE APPROPRIATE / TURING-COMPLETE APPROPRIATE); memory bound stated; termination CERTIFIED with named invariant and bound → no cap applied
- Computability class declared but memory bound undeclared → Simplicity × 0.9
- Termination claimed without named invariant → UNCERTIFIABLE; Simplicity capped at 0.4 (see Sub-factor A)
- Function overclaims computability class (e.g., claims general termination detection) → Simplicity = 0.0

**Sub-factor G — Abstraction Bargain Declaration** *(Minsky, 1967 — PRAXIS FTT-14; v4.0)*
For any function constituting a new system design, architecture, or API specification:
- All three declarations present: properties discarded, failure modes invisible to the model, specification primacy ordering → Contract Completeness × 1.0 applied
- One or two declarations present but incomplete → Contract Completeness × 0.85 applied
- Abstraction bargain entirely undeclared on a new system design → Contract Completeness capped at 0.7

### Side Effect Sub-Scoring for Purity Axis

*Replaces the prior binary side-effect model. Uses the 7-tier taxonomy from §9.*

| Side Effect Class | Purity Score Ceiling |
|---|---|
| None — referentially transparent | 1.0 |
| Class 1 — accumulated result (explicit output param) | 0.8 |
| Class 2 — logging/tracing only | 0.7 |
| Class 3 — local mutable state (not visible externally) | 0.6 |
| Class 4 — shared mutable object mutation | 0.4 |
| Class 5 — global variable modification | 0.3 |
| Class 6 — I/O (file, network, console) | 0.3 |
| Class 7 — non-deterministic (random, clock, external event) | 0.1 |
| Multiple classes present | Use lowest applicable ceiling |

### Interpretation

| FQI | Rating | Action |
|---|---|---|
| ≥ 0.85 | EXCELLENT | Model function. Document as reference pattern. |
| 0.70–0.84 | GOOD | Minor improvements possible. Review Binding Clarity and Contract Completeness. |
| 0.50–0.69 | ADEQUATE | Technical debt. Refactor on next touch. |
| 0.30–0.49 | POOR | High priority refactor. Side effects and binding likely uncontrolled. |
| < 0.30 | CRITICAL | Do not extend this function. Rewrite. |

---

## §6 — Function Metadata Schema v4.0

*All v1.1 and v2.0 fields preserved intact. speech_act, commitment_accountability, and systematic_domain blocks added in v3.0. computability_boundary and abstraction_bargain blocks added in v4.0. Schema version updated to 4.0.*

```yaml
function:
  name: "calculateTotal"
  version: "4.0"
  signature: "(items: Item[], taxRate: number) => number"
  purpose: "Compute total price including tax."

  # Purity classification
  purity: "pure"
  referentially_transparent: true       # v1.1 — formally verified
  side_effect_class: "none"             # v1.1 — see §9 taxonomy

  # Structure classification
  structure: "simple"
  tail_recursive: false                 # v1.1 — N/A for non-recursive
  closure_captures: []                  # v1.1 — list captured variables with mode

  # Binding mode
  binding_mode:                         # v1.1 — per parameter
    - param: "items"
      mode: "object-reference"          # Passed by reference; callee must not mutate
      mutation_intent: false
    - param: "taxRate"
      mode: "pass-by-value"
      mutation_intent: false

  complexity:
    cyclomatic: 2
    lines: 12

  parameters:
    - name: "items"
      type: "Item[]"
      description: "Array of items with price and quantity. Treated as read-only by this function."
    - name: "taxRate"
      type: "number"
      description: "Tax rate as decimal (e.g., 0.08)."

  returns:
    type: "number"
    description: "Total price after tax."

  sideEffects: []
  throws:
    - condition: "taxRate < 0 or taxRate > 1"
      type: "RangeError"

  example: |
    calculateTotal([{price:10, qty:2}], 0.08) // returns 21.6

  # PRAXIS v0.5 fields — added in v2.0
  praxis:
    knowledge_requirements:             # FTT-1 Lovelace
      must_know_in_advance:
        - "Item prices and quantities are accurate and non-negative"
        - "taxRate is a valid decimal in [0, 1]"
      cannot_determine:
        - "Whether the tax rate is legally correct for this jurisdiction"
        - "Whether the item list is complete"

    epistemic_class: "computation"      # Axis 5: computation / heuristic / judgment-adjacent
    weizenbaum_flag: false              # FTT-9: true if judgment-adjacent

    contract:                           # FTT-6 Hoare
      precondition: "items is a non-empty array; each item has numeric price ≥ 0 and qty ≥ 0; 0 ≤ taxRate ≤ 1"
      postcondition: "returns sum of (item.price × item.qty) for all items, multiplied by (1 + taxRate)"
      formal_triple: "{items valid, taxRate ∈ [0,1]} calculateTotal {result = Σ(price×qty) × (1+taxRate)}"
      side_effect_axiom: "NONE"         # NONE / SPECIFIED / UNSPECIFIED
      # v3.0 — grounding type (FTT-6 upgrade, Sub-factor D)
      grounding_type: "FORMAL"          # FORMAL / EXPERIENTIAL / SOCIAL — per postcondition claim
      grounding_rationale: "Postcondition is derivable from the arithmetic operations; any input satisfying the precondition produces the stated result by construction."

    iteration:                          # FTT-3 + FTT-4
      type: "SINGLE"
      loop_invariant: "sum = Σ(price×qty) for all items processed so far"
      domain: "N/A — non-recursive"
      hof_pattern: "reduce"             # map / filter / reduce / accumulate / for-each / N/A
      # v4.0 — Minsky certification (FTT-4 upgrade)
      minsky_certification: "CERTIFIED" # CERTIFIED / UNCERTIFIABLE
      termination_bound: "items.length — decreases by 1 each iteration; reaches 0 at loop exit"

    ontological_domain:                 # FTT-7 Part B + FTT-10 Winograd/Flores
      names_from: "USER_DOMAIN"
      domain_violations: []
      breakdown_space:
        - "Tax rate is wrong for jurisdiction"
        - "Item list is missing items"
        - "Prices have not been updated"
      # v3.0 — design cycle declaration (FTT-10 upgrade)
      design_cycle:
        breakdowns_handled:
          - "Invalid taxRate — RangeError thrown"
          - "Empty items array — returns 0"
        breakdowns_known_deferred: []
        iteration_path: "New breakdown categories discovered in deployment are filed as issues in the FUNCTIONAL-ARCHITECTURE ledger and reviewed at next framework revision."

    # v3.0 — Speech Act block (FTT-11)
    speech_act:
      illocutionary_force: "ASSERTIVE"  # ASSERTIVE / DIRECTIVE / COMMISSIVE / DECLARATION / EXPRESSIVE
      force_rationale: "calculateTotal returns a truth claim about the computed total. Callers treat the return value as the correct total price. If wrong, grounding (FORMAL) is owed."
      propositional_content: "The total price of the given items at the given tax rate"
      conditions_of_satisfaction: "Result equals Σ(price×qty) × (1+taxRate) for all items in the array"
      silent_failure_risk: "LOW"        # LOW / MEDIUM / HIGH — risk of false success signal
      conversation_structure: "N/A — synchronous assertive; no conversation state machine required"

    # v3.0 — Commitment accountability block (FTT-12)
    commitment_accountability:
      is_intermediary: false            # true if function transmits authored commitments to callers
      who_committed: "N/A — pure arithmetic; no background assumptions"
      background_assumptions: []
      grounding_chain_recoverable: "YES"
      accountability_failure_risks:
        concealment_risk: "LOW"
        assumption_mismatch_risk: "LOW"
        authority_dissolution_risk: "LOW"

    # v3.0 — Systematic domain classification (Axis 5 sub-classification)
    systematic_domain:
      classification: "SYSTEMATIC"     # SYSTEMATIC / BACKGROUND-DEPENDENT / PARTIAL-[sub-domain]
      sub_domain_boundary: "N/A"       # required if PARTIAL — declare what is and is not in scope
      out_of_bounds_response: "N/A"    # how the function responds to out-of-scope inputs

    # v4.0 — Computability boundary block (FTT-13)
    computability_boundary:
      computability_class: "TURING-COMPLETE APPROPRIATE"
                                        # FINITE-STATE APPROPRIATE / TURING-COMPLETE APPROPRIATE /
                                        # OVERCLAIMS / UNDERDECLARED
      memory_bound: "BOUNDED"          # BOUNDED — constant: O(1) working memory beyond input |
                                        # UNBOUNDED — grows with input | UNDECLARED
      memory_bound_rationale: "Accumulates a running sum scalar only; input array is read-only. Working memory is constant regardless of input length."
      effective_procedure_status: "COMPLETE"
                                        # COMPLETE — language and uniform interpreter both explicit |
                                        # INCOMPLETE — name missing tier
      termination_certification: "CERTIFIED"
                                        # CERTIFIED — invariant and bound named |
                                        # UNCERTIFIABLE — no invariant named, claim carries [?] by Minsky theorem |
                                        # NOT CLAIMED
      self_verification_flag: false     # true if this function checks its own outputs — name the blind spot

    # v4.0 — Abstraction bargain block (FTT-14)
    abstraction_bargain:
      model_type: "Standard sequential computation — arithmetic over reals approximated by IEEE 754 floating-point"
      properties_abstracted_away:
        - property: "Floating-point precision"
          failure_class: "Numerical imprecision on large item counts or prices with many decimal places; result may diverge from exact arithmetic"
          detection_requires: "Property-based tests with large-value inputs; explicit precision tolerance in postcondition if required"
        - property: "Memory limits"
          failure_class: "OOM not applicable — O(1) working memory; input array size is caller's responsibility"
          detection_requires: "N/A for this function"
      specification_primacy_declaration: |
        If unexpected behavior B is observed:
          Step 1 — Does the specification permit B?
            YES → specification error: revise the formal_triple or precondition
            NO  → implementation error: the code deviates from the specification
        This ordering is mandatory before any diagnostic proceeds.
      abstraction_boundary_integrity: "DECLARED"

  fqi:
    purity: 1.0
    clarity: 1.0
    simplicity: 1.0
    testability: 1.0
    documentation: 1.0
    binding_clarity: 1.0
    contract_completeness: 1.0
    total: 1.0
    version: "FQI-v2.0"
```

---

## §7 — Function Anti-Patterns

*AP-1 through AP-9 transferred intact from v1.1. AP-10 through AP-14 added in v2.0. AP-15 through AP-17 added in v3.0. AP-10 upgraded in v4.0. AP-18 and AP-19 added in v4.0.*

| Anti-Pattern | Description | Why It's Bad |
|---|---|---|
| **AP-1 God Function** | Does too many unrelated things. | Hard to understand, test, and reuse. FQI: Clarity → 0.0, Simplicity → 0.0. |
| **AP-2 Magic Numbers** | Hard-coded literals with no explanation. | Obscures intent; use named constants. |
| **AP-3 Long Parameter List** | More than 3–4 arguments. | Hard to call correctly. Consider a parameter object. Clarity FQI degrades sharply above 5 params. |
| **AP-4 Output Arguments** | Modifying arguments passed by reference to return data. | Surprising to caller. Prefer explicit return values. Violates Command-Query Separation. |
| **AP-5 Side Effects in Getters** | A property accessor or Query function that mutates state. | Violates principle of least surprise. Binding Clarity → 0.0 (Query behavior, Command semantics). |
| **AP-6 Catching and Swallowing** | Empty catch block or logging without re-throwing. | Hides errors. Debugging becomes impossible. |
| **AP-7 Closure Capture Trap** *(v1.1)* | Closing over a loop variable declared with `var` in JavaScript, or any variable that will be mutated after the closure is created, without explicitly snapshotting it. All closures end up sharing the final value of the variable. | Classic JavaScript bug: `for (var i=0; i<3; i++) { arr.push(() => i); }` — all functions return 3. **Fix:** use `let`, or `(function(i){ return () => i; })(i)`. Closure Discipline principle violated. |
| **AP-8 Aliasing Mutation in a Query** *(v1.1)* | A function named and documented as a Query that also mutates one of its input objects through a pass-by-reference or object-reference parameter. | Caller does not expect mutation. Query contract is violated. Side effects are invisible at call site. FQI Binding Clarity → 0.0. **Fix:** Either return a new object (pure transformation) or rename and document as a Command. |
| **AP-9 Dynamic Dispatch Confusion** *(v1.1)* | Calling a method on an object in a polymorphic context without knowing whether it will resolve at compile time (static dispatch) or at runtime (dynamic dispatch), leading to unexpected override behavior. In Java, calling a virtual method in a constructor (before subclass initialization completes) can produce surprising results. In C++, calling a virtual method in a constructor dispatches to the base class version. | The same syntax, different semantics depending on context and language. **Fix:** understand the dispatch rules of your language and document dispatch expectations in the function metadata. |
| **AP-10 Unnamed Loop Invariant** *(v2.0, upgraded v4.0)* | A conditionally-terminating loop whose termination claim cannot be supported by a named loop invariant. Without the invariant, termination is not merely unproved — it is UNCERTIFIABLE by Minsky theorem. "No effective procedure can decide whether an arbitrary program terminates." (Minsky, 1967, Ch. 8) The halting problem is not a theoretical curiosity; it is the precise reason why a termination claim without a named invariant carries [?] by theorem, not just by convention. | FQI Simplicity capped at 0.4. **Fix:** State the predicate P such that: P is true before the loop, P is preserved through each iteration, and exit state is ¬B ∧ P. Name the decreasing bound. Record `minsky_certification: CERTIFIED` in metadata. |
| **AP-11 Undeclared Recursive Domain** *(v2.0)* | A recursive or mutual-recursive function with no declaration of which inputs guarantee termination. Computation outside the domain is undefined — the function either loops forever or crashes without a recoverable error path. | "There is no guarantee that the computation determined by a recursive definition will ever terminate." (McCarthy, 1960) FQI Simplicity capped at 0.6. **Fix:** Declare the domain in the contract; guard against out-of-domain inputs explicitly; state out-of-domain behavior (exception, error return, or explicit undefined). |
| **AP-12 Breakdown Domain Violation** *(v2.0)* | An error message, exception name, or state variable that exposes the implementer's domain to a user-facing context. The user's domain is people, tasks, and goals. The implementer's domain is sockets, memory, processes, and frameworks. | Forces the user to become a programmer to understand their own failure. "A bad design forces the user to deal with complexities that belong to the wrong domain." (Winograd & Flores, 1986) FQI Contract Completeness → 0.0 for error contract. **Fix:** Translate every user-facing error into the user's domain of action. "Cannot connect to server — try again in a moment" not "ECONNREFUSED". |
| **AP-13 Judgment Laundering** *(v2.0)* | A function that makes a consequential decision affecting a human being — creditworthiness, medical recommendation, content moderation, recidivism prediction — without declaring itself as Judgment-Adjacent (Axis 5). It presents as a Computation function. The delegation boundary was never asked. The Weizenbaum flag was never raised. | "There are some acts of thought that ought to be attempted only by humans." (Weizenbaum, 1976) A correctly-implemented algorithm producing appropriate-seeming outputs is not the same as a human judgment. The builder bears responsibility for the attribution of understanding that fluent outputs produce. FQI Epistemic Clarity → critical. **Fix:** Label the function Judgment-Adjacent; add human oversight mechanism; disclose to users. |
| **AP-14 Abstraction Pretense** *(v2.0)* | A function presented as a reusable abstraction whose interface cannot be formally stated. The caller cannot treat it as a black box because the contract does not exist or depends on internal state that is never documented. | "If the interface cannot be stated, the abstraction is not yet real — it is an implementation dressed as an abstraction." (Hoare, 1969 / Wilkes, 1951) FQI Contract Completeness → 0.0. **Fix:** State the contract. If it cannot be stated, the abstraction boundary is in the wrong place — reconsider the function's scope and dependencies before declaring it reusable. |
| **AP-15 Force Mismatch** *(v3.0)* | A function whose name signals one illocutionary force but whose actual behavior exerts another. The caller's listening does not match the function's speaking. Three primary forms: (1) **Assertive with hidden directive** — a Query function that also changes state; (2) **Silent directive** — a Command that returns a success signal when it did not execute; (3) **Phantom declaration** — a Factory or initializer that returns without bringing the named state into existence. The silent directive and phantom declaration are the highest-risk forms because the caller proceeds with a false model of the world. | `getUserById()` that writes an audit log (assertive with hidden directive). `sendMessage()` returning `undefined` on network failure without throwing (silent directive — the conversation for action was never completed). `initializeDatabase()` returning normally when the connection failed (phantom declaration — the declared state does not exist). FQI Clarity capped at 0.5 (force mismatch) or 0.3 (silent failure). **Fix:** Align name with force; throw or signal on failure of directives and declarations; document side effects in the contract. | PRAXIS FTT-11, Winograd & Flores (1986) Ch. 5 |
| **AP-16 Commitment Concealment** *(v3.0)* | A function that acts as an intermediary — computing a result from rules, models, or domain expert knowledge — and presents that result without making recoverable the commitments of the authors who built the underlying logic. The result is presented as a fact about the domain. It is actually the consequence of commitments made by specific people in a specific context with specific assumptions. In breakdown, accountability dissolves into the function. | `classifyLoanRisk(application)` that returns a score. The score reflects a model built from specific historical data by specific engineers under assumptions made in a specific business context. None of this is visible to the caller. When the model is wrong about a specific applicant, who made the commitment that produced the wrong classification? The function conceals the answer. FQI Contract Completeness penalized — grounding chain not recoverable. **Fix:** Document the commitment chain in metadata; declare background assumptions; make grounding type and authority explicit; ensure breakdown paths surface the assumption chain. | PRAXIS FTT-12, Winograd & Flores (1986) Ch. 11 |
| **AP-17 Systematization Pretense** *(v3.0)* | A function that formalizes a background-dependent domain as if it were systematic. The function is a correct calculation. The domain it claims to address requires judgment. The systematic sub-domain the function actually addresses is a fraction of the full domain — but the function's name, documentation, and deployment context present it as addressing the whole. | `assessCreditworthiness(financialData)` implemented as a computation over debt-to-income ratio, payment history, and account age. The calculation is correct. Creditworthiness — the domain named in the function — is background-dependent: it requires judgment about employment stability, industry risk, life circumstances, market conditions, and factors not in the input. The function addresses a systematic sub-domain while presenting itself as the full domain. FQI Contract Completeness = 0.0 (sub-domain boundary not declared). **Fix:** Rename to `computeCreditMetrics(financialData)` or `calculateDebtRatioScore(financialData)`. Declare `systematic_domain: PARTIAL-[debt ratio scoring]`. Implement an out-of-bounds response. Do not present the systematic sub-domain as creditworthiness. | PRAXIS FTT-12, Systematic Domain Classification, Winograd & Flores (1986) Ch. 12 |
| **AP-18 Uncertified Termination Claim** *(v4.0)* | A function that makes an explicit or implicit claim that it terminates — through its contract, its documentation, or simply by being deployed as production code — without a named loop invariant. This is distinct from AP-10 (which names the loop-level pattern) in that AP-18 fires at the function level: the function as a whole claims to terminate, but the mechanism that guarantees termination is not stated. The claim is uncertifiable by Minsky theorem regardless of how many test runs complete successfully. Testing demonstrates behavior on tested inputs; it does not certify termination over all possible inputs. | A function `processQueue(queue)` that contains a while-loop consuming items from a queue. The function is documented as "processes all items in the queue and returns." No loop invariant is named. No decreasing measure is stated. The termination claim rests on the assumption that the queue always drains — an assumption that is untested by theorem and unverifiable by any algorithm that is not itself susceptible to the same problem. FQI Simplicity capped at 0.4 for the loop; if the loop is the function's core structure, the cap propagates to function level. **Fix:** Name the invariant; state the decreasing measure; certify the termination claim. Record `minsky_certification: CERTIFIED` in the metadata. | PRAXIS FTT-13, Minsky (1967) Ch. 8 |
| **AP-19 Abstraction Bargain Concealment** *(v4.0)* | A new system design, API specification, or architectural function that does not declare what physical properties its model discards — and therefore does not name the classes of failure that are invisible to the model. The function or system is presented as complete. Its failure modes in physical execution are not documented. When failures occur at the abstraction boundary (out-of-memory, race condition, floating-point imprecision, network partition), maintainers diagnose from inside the abstract model — which cannot see the failure class — rather than at the boundary where the physical diverges from the abstract. The specification primacy ordering is unknown, so debugging proceeds in the wrong direction. | An API module designed against an abstract model of user state where sessions are always atomic. The abstraction discards concurrency — two simultaneous requests modifying the same session are not represented in the model. In deployment, a race condition causes corrupted session state. The abstract model shows no error path for this. Maintainers look for a bug in the implementation. The bug is in the specification — the model did not represent concurrency. The specification primacy ordering, if declared, would have directed the diagnostic correctly. FQI Contract Completeness capped at 0.7 (abstraction bargain undeclared on new system). **Fix:** Declare the abstraction bargain in the function or module metadata. Name what was discarded, what failures it generates, and the specification primacy ordering. | PRAXIS FTT-14, Minsky (1967) Ch. 1 |

---

## §8 — Function Testing Patterns

*Patterns 1–7 transferred intact from v1.1. Patterns 8–11 added in v2.0. Patterns 12–13 added in v3.0. Patterns 14–15 added in v4.0.*

| Pattern | Description |
|---|---|
| **Arrange-Act-Assert** | Structure tests into setup, execution, verification. |
| **Given-When-Then** | Behavior-driven style: Given context, When action, Then outcome. |
| **Property-Based Testing** | Generate random inputs and verify invariants hold. Ideal for referentially transparent functions. |
| **Mocking** | Replace dependencies with test doubles to isolate the function. Required when Purity < 0.7. |
| **Snapshot Testing** | Compare function output to a saved "golden" output. |
| **Referential Transparency Verification** *(v1.1)* | For any function claimed to be referentially transparent: call it twice with identical inputs, verify identical outputs, verify no observable external state change between calls. If it fails either check, the RT claim is false. |
| **Binding Mode Testing** *(v1.1)* | For functions that receive object or array parameters: verify after the call whether the input was mutated. If mutation was unintended, a bug exists. If mutation was intended (Command), verify it is documented in the metadata as `mutation_intent: true`. |
| **Loop Invariant Verification** *(v2.0)* | For any conditionally-terminating loop: write a test that verifies the declared invariant holds at loop entry, after at least one intermediate iteration, and at exit. If the invariant cannot be tested as stated, it was not formally specified. The test is the proof of the invariant's existence. Source: Hoare (1969). |
| **Domain Boundary Testing** *(v2.0)* | For recursive and mutual-recursive functions: test the largest valid input within the declared domain; test the smallest valid input; test one input at the boundary of the domain (edge of guarantee); test one input outside the declared domain and verify that defined behavior occurs (exception, error return) not undefined crash. Source: McCarthy (1960). |
| **Breakdown Space Coverage** *(v2.0)* | For any user-facing function: write at least one test per item in the `breakdown_space` declared in the function's metadata. For each breakdown, verify that the error response is expressed in the user's domain, not the implementer's domain. A test that verifies the error message text is not optional — it is the domain discipline verification. Source: Winograd & Flores (1986), FTT-10. |
| **Calculation/Judgment Audit** *(v2.0)* | For any function marked Judgment-Adjacent (Axis 5): verify that (a) a human oversight mechanism exists and can be triggered, (b) the oversight mechanism is documented in the function contract, (c) the function's output is presented to users as an input to human judgment, not as a final decision. A correctly-implemented Judgment-Adjacent function without a testable human oversight path is a deployment risk regardless of passing all other tests. Source: Weizenbaum (1976), PRAXIS FTT-9. |
| **Speech Act Verification** *(v3.0)* | For any function with a declared illocutionary force: (1) **Assertive verification** — test that on every code path, if the function returns, the postcondition holds. A return value that does not satisfy the postcondition is an assertive failure — grounding owed and not given. (2) **Directive verification** — test that on failure, the function signals explicitly. Pass failure inputs and verify an exception or error return fires, not a success signal. A directive must never return a success signal when the action did not complete. (3) **Declaration verification** — test that after the function returns, the declared state actually exists. Call the function, then verify that what was declared to have been created, initialized, or registered is operational. A phantom declaration is the highest-risk failure mode. (4) **Commissive verification** — test timeout, partial failure, and cancellation paths. The commissive has opened a conversation; all ways the conversation can fail to complete must have tested paths. Source: PRAXIS FTT-11, Winograd & Flores (1986) Ch. 5. |
| **Commitment Accountability Audit** *(v3.0)* | For any function marked `is_intermediary: true` in its metadata: (1) verify the `who_committed` field is non-empty and names specific people, teams, or processes — not "the system" or "the model"; (2) verify the `background_assumptions` field names assumptions that could fail to hold in deployment; (3) for each background assumption, write a test that demonstrates the function's behavior when that assumption is violated — does it signal the violation, or does it silently produce wrong output? (4) verify the `grounding_chain_recoverable` field is accurate — trace from the output back to the commitment, and confirm the chain can be reconstructed. Source: PRAXIS FTT-12, Winograd & Flores (1986) Ch. 11. |
| **Computability Boundary Testing** *(v4.0)* | For any function containing a loop or recursive call with a declared Minsky certification status: (1) **Invariant verification** — write a test (or assertion inserted into the loop body) that verifies the named invariant P holds at entry, at intermediate iterations, and at exit. If P cannot be tested, it was not formally specified. (2) **Bound verification** — write a test that verifies the declared decreasing bound strictly decreases on each iteration for representative inputs. If the bound cannot be observed, the termination certification rests on untested assertion. (3) **Memory bound verification** — if `memory_bound: BOUNDED`, write a test with large inputs and verify working memory does not grow proportionally. If `memory_bound: UNBOUNDED`, document the growth rate explicitly and test against resource limits. (4) **Effective procedure completeness** — verify that the algorithm's `effective_procedure_status: COMPLETE` claim holds: is there a running implementation (uniform interpreter) that can actually execute the described sequence of operations? If the algorithm is described but cannot be mechanically executed, the effective procedure claim is false. Source: PRAXIS FTT-13, Minsky (1967) Ch. 5, 8. |
| **Abstraction Bargain Audit** *(v4.0)* | For any function or module with an `abstraction_bargain` block in its metadata: (1) **Failure class coverage** — for each `failure_class` declared in `properties_abstracted_away`, write at least one test that demonstrates the failure occurring in physical execution when the abstracted property manifests. The test proves the failure class is real, not theoretical. (2) **Specification primacy verification** — when a test fails, apply the specification primacy ordering declared in the metadata before diagnosing. Step 1: does the specification permit the observed behavior? If yes, the specification test fails. If no, the implementation test fails. Verifying which diagnostic path the failing test falls into is itself a test of the ordering's correctness. (3) **Invisible failure detection** — for any failure class listed as invisible to the abstract model (e.g., race condition, OOM, precision loss), write an integration test or stress test that exercises the physical system at the boundary where the abstract model breaks down. These tests cannot be pure unit tests — they require physical execution conditions. Source: PRAXIS FTT-14, Minsky (1967) Ch. 1. |

---

## §9 — Side Effect Taxonomy

*Transferred intact from v1.1.*

Side effects are graded by their impact on referential transparency, testability, and reasoning complexity. Lower tier = less harmful. Use the lowest applicable tier to describe a function's side effects.

| Tier | Class | Definition | FQI Purity Ceiling | Test Strategy |
|---|---|---|---|---|
| 0 | **None** | No external state read or written. Output depends only on explicit inputs. Referentially transparent. | 1.0 | Direct assertion. No mocks needed. |
| 1 | **Accumulated Output** | Modifies an explicit output accumulator parameter passed in by the caller for this purpose. The mutation is expected and documented. | 0.8 | Verify accumulator state after call. |
| 2 | **Logging / Tracing** | Writes to a log, trace, or debug stream. Does not affect the function's return value. Does not modify program-visible state. | 0.7 | Ignore in unit tests or verify log output separately. |
| 3 | **Local Mutable State** | Modifies a variable local to the function or a contained data structure not visible outside the function. No caller-visible mutation. | 0.6 | Test output only; internal mutation is invisible. |
| 4 | **Shared Object Mutation** | Modifies the internal state of an object passed in by reference or captured via closure. Visible to any other code holding a reference to that object. | 0.4 | Test state of shared object after call. Aliasing risk. |
| 5 | **Global Variable Modification** | Reads from or writes to a variable defined outside the function's scope that is accessible from multiple unrelated call sites. | 0.3 | Test global state before and after. Isolate carefully. |
| 6 | **I/O Operations** | Writes to or reads from file system, network, console, database, or any external system. | 0.3 | Mock I/O layer. Integration tests for real I/O paths. |
| 7 | **Non-Deterministic** | Output or behavior varies even with identical inputs due to random number generation, clock/timer access, or external event dependency. | 0.1 | Mock non-deterministic sources. Property-based testing for invariants. |

**Multiple tiers:** If a function has side effects in multiple tiers, score it at the lowest tier present (highest impact).

---

## §10 — Binding Time Reference

*Transferred intact from v1.1. Grounded in Sebesta Ch. 5 — Names, Bindings, Scopes.*

The binding time of a function property determines when that property is fixed. Different binding times have different implications for correctness, performance, and testability.

| Property | Possible Binding Times | Implication |
|---|---|---|
| **Function name → implementation** | Compile time (static dispatch) or Runtime (dynamic dispatch) | Static: fast, not overridable at runtime. Dynamic: flexible, polymorphic, mockable, overhead. |
| **Parameter type** | Compile time (Java, C++, Ada) or Runtime (Python, JavaScript, Ruby) | Static type binding: errors caught early. Dynamic: flexible, higher testing burden. |
| **Return type** | Compile time or Runtime | Same implications as parameter type. |
| **Closure variable values** | At definition time (capture by value) or At call time (capture by reference, current value) | By-value snapshot: safe, predictable. By-reference: reflects mutations, source of bugs in loops. |
| **Default parameter values** | In Python: **at function definition time** (not at call time). In Ruby/C++: at call time. | Python `def f(x, items=[])`: the list `items` is created once and shared across all calls. A common bug. Use `None` and initialize inside the body. |
| **Virtual method dispatch** | Runtime (default for instance methods in Java/Ruby/Python) or Compile time (final/private methods in Java; non-virtual in C++) | Runtime dispatch enables polymorphism; static dispatch is faster and predictable. Constructor calls to virtual methods dispatch to *base class* in C++, *subclass* in Java — a frequent surprise. |

### Default Parameter Value Trap (Python)

```python
# BUG — items list is bound at definition time, shared across calls
def append_item(value, items=[]):
    items.append(value)
    return items

# CORRECT — bind at call time
def append_item(value, items=None):
    if items is None:
        items = []
    items.append(value)
    return items
```

This is a direct consequence of Python's binding time rules. The mutable default is created once when the function is *defined*, not when it is *called*.

---

## §11 — Language-Specific Calibration Notes

*Transferred intact from v1.1.*

The FQI and Purity classifications must be calibrated to the language in which the function is written. "Pure" in Haskell is formally enforced. "Pure" in Python is a naming convention. The FQI scoring guidance applies globally, but the following notes prevent misapplication.

---

### JavaScript / TypeScript

- **Default binding mode:** Primitives pass by value; objects/arrays pass by object reference (callee can mutate the referenced object).
- **Closure capture:** `var` declarations capture by reference to the variable *cell*; `let`/`const` capture by reference to the block-scoped cell. In loops, always use `let`.
- **`this` binding:** Dynamically bound in regular functions (call-site binding). Lexically bound in arrow functions (closure over enclosing `this`). Mismatched expectations are a primary source of handler bugs.
- **Async purity:** An `async` function that only awaits a pure computation is itself effectively pure. An `async` function that awaits I/O is Tier 6.
- **FQI note:** A JavaScript function that accesses `window`, `document`, or any global is not referentially transparent. Mark `referentially_transparent: false`.

---

### Python

- **Default binding mode:** Primitives (int, str, tuple) are immutable — effectively pass-by-value. Mutable objects (list, dict, set) are pass-by-object-reference.
- **Mutable default argument trap:** Default argument values are bound at *definition time*. Never use mutable defaults.
- **Closure capture:** Python closures capture variables by reference to the enclosing scope's cell. Use `x=x` in lambda or a local variable assignment to snapshot.
- **"Pure" functions:** Python has no enforcement of purity. Functions marked pure in documentation must be manually verified. Property-based testing (`hypothesis` library) is the best verification tool.
- **FQI note:** Python functions that read `global` variables or modify passed-in lists/dicts are not referentially transparent.

---

### Java

- **Default binding mode:** Primitives pass by value. Objects pass by object reference. The reference itself is passed by value — the callee cannot rebind the caller's reference, but can mutate the object.
- **Dynamic dispatch:** All instance methods dispatch dynamically by default. Mark methods `final` to force static dispatch. Do not call overridable methods from constructors — subclass override fires before subclass initialization completes.
- **Generics:** Java generics use type erasure — generic type information is unavailable at runtime. This affects reflection-based testing and serialization.
- **Checked exceptions:** Java forces callers to acknowledge checked exceptions in function signatures. This is a design contract mechanism. Treat checked exceptions as part of the function's output specification.
- **FQI note:** Java's `static` methods that take no parameters and return a computed value may be referentially transparent — verify they read no static mutable fields.

---

### C / C++

- **Default binding mode:** C passes all arguments by value. Pass-by-reference requires explicit pointer parameters. C++ adds reference parameters (`&`).
- **Aliasing:** C/C++ allow pointer aliasing. Two pointers to the same memory location create an alias. Mutation through one is visible via the other. Compilers may assume pointers do not alias (`restrict` keyword in C) for optimization.
- **`const` correctness:** Mark function parameters `const` when you do not intend to mutate them. This is both documentation and a compiler-enforced contract. Absence of `const` on a reference or pointer parameter signals mutation intent.
- **Inline functions and macros:** Macros evaluate their arguments multiple times. `max(a++, b++)` increments both arguments. Use `inline` functions instead.
- **FQI note:** A C function that modifies no global variables, takes no pointer/reference parameters (or takes only `const` pointer/reference parameters), and calls no non-pure functions is referentially transparent.

---

### Haskell

- **Purity is enforced by the type system.** A function returning `IO a` produces I/O; a function returning `a` is pure and referentially transparent by construction.
- **All functions are curried by default.** Every multi-parameter function is actually a chain of single-parameter functions.
- **Lazy evaluation:** Arguments are not evaluated until needed. This changes the meaning of "when a side effect occurs." A function that passes a computation as an argument may delay evaluation indefinitely.
- **FQI note:** In Haskell, FQI Purity = 1.0 for any function not in the `IO` monad. The type system guarantees it. FQI adds value here primarily in the Clarity, Simplicity, and Documentation axes.

---

### Ruby

- **Everything is an object.** All method calls are message sends. Operators are methods.
- **Blocks, Procs, and Lambdas:** Three closure types with different semantics for `return` and argument handling. Lambda: enforces arity, `return` exits the lambda. Proc: does not enforce arity, `return` exits the enclosing method.
- **Open classes:** Any class can be reopened and methods added or replaced at any time. A "pure" method can be overridden at runtime. FQI Purity claims in Ruby are weaker than in statically-typed languages.
- **`freeze`:** Call `.freeze` on objects to make them immutable at runtime.
- **FQI note:** Ruby's dynamic nature means Binding Clarity requires explicit discipline. Document mutation intent in all method signatures.

---

## §12 — Framework Integration

*PRAXIS row updated to v0.7. All other rows transferred intact.*

| Integration Point | Application |
|---|---|
| **FSVE** | Use FQI v2.0 as a code quality scoring axis. Purity, Testability, Binding Clarity, and Contract Completeness map to the Evidence and Validity dimensions. |
| **ANCHOR / GRAFT** | Function-level FQI scores can be included in reliability certification deliverables. A codebase's aggregate FQI distribution is a certifiable quality signal. |
| **VERITAS** | Functions implementing damage assessment computations should target FQI ≥ 0.85 with `referentially_transparent: true` and `epistemic_class: "computation"`. Certification credibility requires it. Any Judgment-Adjacent function in VERITAS must have a human oversight path documented and tested. |
| **PHYSICS-AS-UI** | Physics behavior functions must be pure (Tier 0) or at most Tier 2 (logging). Their outputs drive display; any uncontrolled side effects corrupt the render pipeline. |
| **PRAXIS v0.7** | FUNCTIONAL-ARCHITECTURE v4.0 is the function-level instrument for PRAXIS v0.7. PRAXIS fires at build time and shapes decisions. This framework provides the vocabulary, scoring, and metadata schema for documenting those decisions persistently. The §14 PRAXIS Function Pre-Check v1.2 is the integration point — it is the function-level execution of PRAXIS Stage 0 FTT Pre-Layer through FTT-14. The v4.0 additions (FTT-13 Computability Boundary, FTT-14 Abstraction Bargain) are fully instrumented in the Pre-Check, the metadata schema, the anti-pattern taxonomy, and the testing patterns. |
| **AI Codegen Context** | Deploy §9 (Side Effect Taxonomy), §10 (Binding Time Reference), and §14 (PRAXIS Function Pre-Check v1.2) as system-prompt constraints for any AI agent generating code. Forces systematic application of PL theory knowledge that otherwise fires only reactively. The Pre-Check in §14 is designed to be deployable as a standalone prompt block. |
| **FORGE Red-Team** | Run §7 Anti-Patterns as a structured red-team checklist against any codebase under audit. AP-12 (Breakdown Domain Violation) and AP-13 (Judgment Laundering) remain the two highest-consequence findings. AP-15 (Force Mismatch) and AP-17 (Systematization Pretense) are the two highest-consequence v3.0 additions. AP-18 (Uncertified Termination Claim) and AP-19 (Abstraction Bargain Concealment) are the two highest-consequence v4.0 additions. AP-10 and AP-11 remain the two highest-frequency correctness findings. |

---

## §13 — Summary

Functions are the atoms of software. A well-designed function is:

- **Pure or explicitly effectful** — with its side effect class documented using the 7-tier taxonomy.
- **Referentially transparent where possible** — formally: any call with identical inputs produces identical outputs and leaves no observable external state change.
- **Binding-aware** — its parameter passing mode is appropriate to its purpose, documented, and not creating unexpected aliases or closure capture bugs.
- **Structurally clear** — tail-recursive when recursion is needed; non-recursive when possible; closures with explicit capture documentation; loops with named invariants; recursive functions with declared domains.
- **Contractually specified** — preconditions, postconditions, side effect axiom status, and **grounding type** declared. Hoare triple stated where precision matters.
- **Epistemically honest** — its epistemic class declared: Computation, Heuristic, or Judgment-Adjacent. Its systematic domain sub-classification declared: SYSTEMATIC, BACKGROUND-DEPENDENT, or PARTIAL-[sub-domain]. The Weizenbaum flag raised where required.
- **Ontologically disciplined** — its names, error messages, and output values drawn from the user's domain of action, not the implementer's domain of mechanism.
- **Speech-act aligned** — its name correctly signals its illocutionary force; its behavior matches the force its name declares; its failure modes are named and not silently concealed.
- **Accountability-transparent** — when it acts as an intermediary, the commitments it transmits are named; the background assumptions behind those commitments are declared; the grounding chain is recoverable in breakdown.
- **Computability-certified** — its computability class is declared; its memory bound is stated; its termination claim is CERTIFIED with a named invariant and decreasing bound, or explicitly tagged [?] as UNCERTIFIABLE by Minsky theorem. Testing alone does not certify termination.
- **Abstraction-honest** — when it constitutes a new system or API design, the abstraction bargain is declared: what physical properties the model discards, what failure classes those discarded properties generate, and the specification primacy ordering for diagnostic use.
- **Measurable** — FQI ≥ 0.70 is the working standard; ≥ 0.85 is the model standard.

**The v4.0 upgrade installs the computability floor.**
v1.0 named the atoms. v1.1 described their charge and bonding rules. v2.0 asked the questions that must be asked before the atom is formed. v3.0 asked the questions that govern what the atom *says* — and who is responsible for what it says. v4.0 asks the questions that govern what the atom *can know about itself* — and where the limits of what code can decide, verify, or certify are absolute.

No effective procedure can decide whether an arbitrary program terminates. No model can see the failure modes generated by the physical properties it discarded to exist. A termination claim without a named invariant is not informal — it is uncertifiable by theorem. An architecture without a declared abstraction bargain is not merely incomplete — it is actively concealing the shape of its failure modes from the people who must maintain it.

The question is not only whether the function is correct, whether its force is honestly named, and whether its commitments are traceable. The question is whether its computability class is declared, its termination claim is certified or honestly tagged, and its abstraction bargain is visible. These are not style questions. They are the floor.

---

## §14 — The PRAXIS Function Design Protocol

*Updated in v4.0 to PRAXIS Function Pre-Check v1.2. FTT-4 upgraded (Minsky certification field added), FTT-8 added (was absent from v1.1 — metalinguistic option with four-phase U structure), FTT-13 COMPUTABILITY BOUNDARY CHECK added, FTT-14 ABSTRACTION BARGAIN DECLARATION added. FTT Relevance Filter updated. Preceding content (What This Is, Naive Path, concept description) transferred intact from v3.0.*

### What This Is

PRAXIS v0.7 is a pre-build reasoning instrument that fires before any substantive code generation begins. §14 adapts PRAXIS Stage 0 (FTT Pre-Layer) to the specific context of individual function design. It is the answer to the question: what must be asked before a function is written?

This section serves two purposes:
1. **Framework reference** — the conceptual grounding for all v2.0, v3.0, and v4.0 additions to §2–§8.
2. **Deployable prompt block** — copy and paste the Pre-Check block below into any AI coding context to force systematic application of PL theory before code exits.

---

### The PRAXIS Function Pre-Check v1.2

*Run this sequence before writing any non-trivial function. "Non-trivial" means: any function with branching, recursion, side effects, user-facing output, API-level interfaces, or decisions affecting humans.*

```
═══════════════════════════════════════════════════════════════
PRAXIS FUNCTION PRE-CHECK — v1.2
Based on PRAXIS v0.7 | FUNCTIONAL-ARCHITECTURE v4.0
═══════════════════════════════════════════════════════════════

Function under design: [NAME]
Language: [X] | Domain: [systems / web / data / embedded / other]
Epistemic class (Axis 5): [COMPUTATION / HEURISTIC / JUDGMENT-ADJACENT]
Systematic domain: [SYSTEMATIC / BACKGROUND-DEPENDENT / PARTIAL-[sub-domain name]]

───────────────────────────────────────────────────────────────
FTT-1  LOVELACE — KNOWLEDGE EXPLICITNESS
───────────────────────────────────────────────────────────────
What this function must know in advance to work correctly:
  [LIST]
What it cannot determine itself:
  [LIST]
Design implication:
  [How this shapes the contract — what must be pre-supplied vs. computed]

───────────────────────────────────────────────────────────────
FTT-2  MACHINE'S EYE — EVERY PATH HANDLED
───────────────────────────────────────────────────────────────
Unhandled cases identified:
  [LIST or NONE]
Edge conditions named:
  [LIST or NONE]
Conditional ordering check:
  [Do branch predicates overlap? Is order load-bearing? YES / NO — explain]
Design implication:
  [What the literal machine's view adds to the function design]

───────────────────────────────────────────────────────────────
FTT-3  CYCLE STRUCTURE — ITERATION / RECURSION TYPE
───────────────────────────────────────────────────────────────
Iteration type: [NONE / SINGLE / CYCLE-OF-CYCLES / VARYING /
                 RECURSIVE / MUTUAL-RECURSIVE / TAIL-RECURSIVE]
Mutual partners (if MUTUAL-RECURSIVE): [LIST]
HOF pattern this loop secretly expresses:
  [map / filter / reduce / accumulate / for-each / N/A]
Abstraction check:
  [Should the loop be replaced with the named HOF? YES / NO — explain]

───────────────────────────────────────────────────────────────
FTT-4  IMPOSSIBILITY + INVARIANT + DOMAIN + MINSKY CERTIFICATION
───────────────────────────────────────────────────────────────
[LOOPS — if present]
Termination condition: [WHAT]
Guaranteed reachable: [YES / NO / CONDITIONAL — explain]
Loop invariant (predicate P):
  P is true before loop: [statement]
  P is preserved through each iteration: [statement]
  Exit state is ¬B ∧ P: [statement]
Decreasing bound: [the measure that strictly decreases each iteration]
Minsky certification status:
  [CERTIFIED — invariant named, bound stated |
   UNCERTIFIABLE — no invariant named; termination claim carries [?]
   by Minsky theorem. Non-negotiable. Testing does not certify.]
If UNCERTIFIABLE: [FLAG — do not claim termination. Revise design or
  declare explicitly that termination is not guaranteed on all inputs.]

[RECURSIVE FUNCTIONS — if present]
Domain (inputs guaranteeing termination): [DECLARE]
Decreasing measure across recursive calls: [DECLARE]
Out-of-domain behavior: [exception / error return / undefined — which?]
Minsky certification status: [CERTIFIED / UNCERTIFIABLE — as above]
If domain cannot be stated: [FLAG — recursive function correctness unproved]

───────────────────────────────────────────────────────────────
FTT-6  CONTRACT — HOARE TRIPLE + GROUNDING TYPE
───────────────────────────────────────────────────────────────
Interface: [function name]
Precondition: [what must be true before this function executes]
Postcondition: [what is guaranteed to be true after]
Side effects: [LIST or NONE]
Formal triple (where precision warranted):
  {Precondition} [function] {Postcondition}
Side-effect axiom status:
  [NONE — axiomatic reasoning applies freely |
   PRESENT — side effects named, behavior specified |
   UNSPECIFIED — FLAG]
Abstraction integrity:
  [Can the caller treat this as a black box? YES / NO — explain]

Grounding type (v0.6 addition — for each postcondition claim):
  Postcondition: [restate]
  Grounding type: [FORMAL / EXPERIENTIAL / SOCIAL]
  Rationale: [why — what makes this postcondition testable/derivable/authoritative?]
  Challenge type: [What kind of challenge is appropriate if this postcondition fails?]

───────────────────────────────────────────────────────────────
FTT-7  READER + ONTOLOGICAL WORLD CHECK
───────────────────────────────────────────────────────────────
Primary reader: [domain expert / maintainer / team / unknown]
Does naive structure communicate intent or implementation?
  [INTENT / IMPLEMENTATION / MIXED]

Ontological domain check:
  Do the names, objects, and properties this function exposes
  belong to the user's domain of action or the implementer's
  domain of mechanism?
  [USER DOMAIN / IMPLEMENTER DOMAIN / MIXED — name the leaks]

Design implication:
  [What names or structures must change to serve the user's world]

───────────────────────────────────────────────────────────────
FTT-8  METALINGUISTIC OPTION [fires on rule-based logic, config-
        controlled behavior, repeated interaction patterns]
───────────────────────────────────────────────────────────────
Hidden language detected: [YES / NO / PARTIAL]
Domain patterns that suggest a language: [LIST or N/A]
Implementation path (if applicable):
  Representation: [how domain expressions are structured as data]
  eval: [how expressions are evaluated]
  apply: [how operations are applied to arguments]

Four-phase U structure (v0.7 addition — if metalinguistic option taken):
  This is the Minsky universal machine architecture (Ch. 7) applied
  to the proposed interpreter. All four phases must be named before
  implementation begins. Collapsed phases must be declared explicitly.
  Locate:    [how the system finds the rule/production for the current expression]
  Copy:      [how relevant state is captured for the transformation]
  Direction: [how the transformation direction is determined]
  Perform:   [how the transformation is executed]
  Phase separation: [EXPLICIT — each phase independently visible |
                     COLLAPSED — name which phases are merged and why]

Design implication:
  [FULL DSL / MINI-LANGUAGE / NAMED OPERATION SET / NO CHANGE — explain]

───────────────────────────────────────────────────────────────
FTT-9  DELEGATION BOUNDARY
───────────────────────────────────────────────────────────────
Task type: [CALCULATION / JUDGMENT / MIXED]
Domain (what this function does in human terms): [DESCRIBE]
Delegation appropriateness:
  [CLEARLY APPROPRIATE / APPROPRIATE WITH DISCLOSURE /
   REQUIRES HUMAN OVERSIGHT / FLAG FOR ETHICS REVIEW]
Readiness-to-hand goal:
  [Does this function achieve transparency in the user's domain,
   or does it surface its own mechanism?]
  [TRANSPARENT / MECHANISM-VISIBLE / MIXED — name what is visible]
Weizenbaum flag: [YES — judgment-adjacent | NO — calculation, proceed]

───────────────────────────────────────────────────────────────
FTT-10  BREAKDOWN DOMAIN CHECK + DESIGN CYCLE [fires on user-facing functions]
───────────────────────────────────────────────────────────────
User's domain of action:
  [What the user is trying to accomplish in their own terms]
Implementer's domain:
  [What this function is actually doing mechanically]
Breakdown space:
  [LIST — what can go wrong in the user's domain]

Domain discipline check (for each error / exception / output):
  Name: [the message, exception, state, or output]
  Domain source: [USER DOMAIN / IMPLEMENTER DOMAIN / MIXED]
  If wrong domain: [rewrite in user domain]

Blindness created by this design:
  [What breakdowns has this design made invisible?]

Design cycle declaration (v0.6 addition):
  Breakdowns handled: [LIST]
  Breakdowns known but deferred: [LIST or NONE]
  Iteration path: [How will breakdowns discovered in deployment inform the next revision?]

Design implication:
  [What must change to achieve domain discipline and cycle readiness]

───────────────────────────────────────────────────────────────
FTT-11  SPEECH ACT CHECK [fires on any function or API design]
───────────────────────────────────────────────────────────────
Illocutionary force: [ASSERTIVE / DIRECTIVE / COMMISSIVE / DECLARATION / EXPRESSIVE]
Force classification rationale:
  [Why — what kind of act does this function perform?]
Propositional content:
  [What is this function about, in the user's domain terms]
Conditions of satisfaction:
  [What must be true for this function to complete successfully?]
Failure mode:
  [What kind of conversation breakdown occurs if this fails?]
  Silent assertive failure risk: [LOW / MEDIUM / HIGH — returns wrong value without signalling]
  Silent directive failure risk: [LOW / MEDIUM / HIGH — action not completed, success returned]
  Uncommitted commissive risk: [LOW / MEDIUM / HIGH — async work fails without surfacing]
  Silent declaration failure risk: [LOW / MEDIUM / HIGH — state appears but does not exist]

Force-name alignment check:
  Does the function's name correctly signal its force? [YES / NO — explain]
  If NO: [what name would correctly signal the force?]

Design implication:
  [What must change in naming, error handling, or return contracts
   to make the illocutionary force explicit and the conditions of satisfaction grounded?]

───────────────────────────────────────────────────────────────
FTT-12  COMMITMENT ACCOUNTABILITY CHECK [fires on intermediary functions]
───────────────────────────────────────────────────────────────
Is this function an intermediary?
  [YES — transmits authored commitments to callers |
   NO — pure computation with no background commitments |
   PARTIAL — some outputs are authored commitments, some are pure computation]

[If YES or PARTIAL:]
Who made the commitments this function transmits?
  [programmer / domain expert / model training process / convention / unknown]
Background assumptions in play:
  [LIST — what context was assumed during construction that may not hold in deployment?]

Grounding chain recoverability:
  [For each significant output]
  Output: [name or type]
  Grounding type: [EXPERIENTIAL / FORMAL / SOCIAL / UNKNOWN]
  Recoverable in breakdown: [YES / PARTIAL / NO]

Accountability failure risks:
  Concealment risk: [LOW / MEDIUM / HIGH]
  Assumption mismatch risk: [LOW / MEDIUM / HIGH]
  Authority dissolution risk: [LOW / MEDIUM / HIGH]

Design implication:
  [What documentation, metadata, or structural choices make
   the commitment chain visible and recoverable?]

───────────────────────────────────────────────────────────────
FTT-13  COMPUTABILITY BOUNDARY CHECK [fires on algorithm design
         or any loop-containing code; also fires on self-verification claims]
───────────────────────────────────────────────────────────────
Computability class: [FINITE-STATE APPROPRIATE / TURING-COMPLETE APPROPRIATE /
  OVERCLAIMS / UNDERDECLARED]
Rationale: [why this classification — what is the computational structure?]

Memory bound:
  [BOUNDED — constant: [specify N or O(1)] |
   UNBOUNDED — grows with: [name the factor] |
   UNDECLARED — flag before proceeding]

Effective procedure two-tier status:
  Language (sequence of operations): [EXPLICIT / IMPLICIT — describe]
  Uniform interpreter: [PRESENT — name it | ABSENT — design required]
  Status: [COMPLETE / INCOMPLETE — name the missing tier]

Termination claim:
  Invariant named: [YES — state P | NO]
  Decreasing bound named: [YES — state B | NO]
  Certification status:
    [CERTIFIED — P named, B named, claim holds by invariant |
     UNCERTIFIABLE — invariant or bound not named; claim carries [?]
     by Minsky theorem (Ch. 8). Non-negotiable. |
     NOT CLAIMED — function may not terminate on all inputs; declared]
  General non-termination detection claim: [NONE | PRESENT]
    If PRESENT: [Is detection restricted to a named class? YES — name it |
                 NO — claim is false by halting theorem. Revise.]

Self-verification flag:
  [Does this function check its own outputs for correctness?
   YES — BLIND SPOT PRESENT: the input constructed from this function's
         own description is the one case it cannot decide. Name what it
         cannot see about itself.
   NO — proceed]

Design implication: [what the computability boundary analysis requires of this build]

───────────────────────────────────────────────────────────────
FTT-14  ABSTRACTION BARGAIN DECLARATION [fires on any new system
         design, architecture, or API specification]
───────────────────────────────────────────────────────────────
Model type: [what formal model or abstraction this design is based on]

Properties abstracted away:
  [For each discarded property]
  Property: [name — e.g., continuous time, memory limits, concurrency,
             hardware failures, floating-point precision, network partition]
  Failure class it generates: [what goes wrong in physical execution
                                that this model cannot see]
  Detection requires: [what instrument or monitoring catches this failure]

Failure modes invisible to this model:
  [LIST — each with: failure class | triggering conditions | detection instrument]

Specification primacy declaration:
  If unexpected behavior B is observed:
    Step 1 — Does the specification permit B?
      YES → specification error: [what in the specification must be revised]
      NO  → implementation error: [what in the code deviates from the specification]
  This ordering is mandatory before any diagnostic proceeds.

Abstraction boundary integrity:
  [DECLARED — bargain is explicit and model limits are named |
   UNDECLARED — proceed with caution; failure modes are invisible until encountered]

Design implication:
  [What the abstraction bargain requires of documentation,
   testing strategy, and maintenance instructions]

───────────────────────────────────────────────────────────────
PRE-CHECK RESULT
───────────────────────────────────────────────────────────────
CLEAR — proceed to build
FLAGS: [LIST any unresolved issues — do not build until resolved]
═══════════════════════════════════════════════════════════════
```

---

### The Naive Path

Before PRAXIS fires, the naive code generation sequence is:

> Pattern recognition across training distribution → most probable syntactic + semantic continuation → output

PL theory exists in the weights. None of it is *invoked* — it is dissolved into probability mass. The result is code that is usually idiomatic, usually correct, and entirely unreflective about *why* it made the choices it made.

The PRAXIS Function Pre-Check v1.2 changes the sequence:

> Function design begins → Pre-Check fires → Every path handled → Invariant named and Minsky-certified → Contract stated with grounding type → Domain discipline verified → Design cycle declared → Epistemic class and systematic domain declared → Speech act force named → Commitment accountability assessed → Computability class declared → Memory bound stated → Termination certified or [?] tagged by theorem → Abstraction bargain declared → Build from principled decisions

The Pre-Check does not add knowledge that isn't already present. It forces systematic application of knowledge that otherwise fires only reactively.

---

### FTT Relevance Filter

Not every check fires on every function. The relevance filter:

| Check | Fires when... | Skip when... |
|---|---|---|
| FTT-1 Lovelace | Always | Never |
| FTT-2 Machine's Eye | Branching, user input, external data | Pure computation with trivial logic |
| FTT-3 Cycle | Iteration or recursion present | No loops or recursion |
| FTT-4 Invariant/Domain | Any conditionally-terminating loop OR any recursive function | No loops, no recursion |
| FTT-6 Contract | Any reusable function | One-off, throwaway code |
| FTT-7 Reader | Always | Never |
| FTT-8 Metalinguistic | Rule-based logic, config-controlled behavior, repeated domain patterns, state machines in procedural code | Simple computation with no hidden language signals |
| FTT-9 Delegation | Decisions affecting humans | Pure computation, no human consequences |
| FTT-10 Breakdown | User-facing output, error states, human-facing interfaces | Internal utility functions with no user-facing output |
| FTT-11 Speech Act | Any function or API design — any significant function | One-off throwaway code with no callers beyond immediate use |
| FTT-12 Commitment Accountability | Function acts as intermediary, applies rules/model/domain expert knowledge, or FTT-9 flagged judgment-adjacent | Pure computation with no background commitments transmitted |
| FTT-13 Computability | Any algorithm design, loop-containing code, or self-verification claim | Pure data transformations with no iteration and no termination claims |
| FTT-14 Abstraction Bargain | Any new system design, architecture, or API specification | Trivial one-off code with no design surface and no maintainers |

---

## §15 — The Metalinguistic Question

*Transferred intact from v2.0 except Implementation Path section, which is upgraded in v4.0 with the Minsky four-phase U structure.*

---

### The Question

Before writing a function — or before a complex system of functions — ask:

> **Is this problem better solved by defining a language than by writing a program?**

This is not an abstract question. It has a concrete implementation path (McCarthy, 1960), known patterns of emergence (SICP, Chapter 4), a specific diagnostic signal (the presence of a hidden interpreter), and a precise architectural template from Minsky (1967, Ch. 7) — the four-phase universal machine structure.

---

### The Hidden Interpreter Signal

A hidden language is present when a codebase exhibits:

- **Rule-based logic** expressed as if-chains, switch statements, or nested conditionals that pattern-match against a set of known cases
- **Configuration objects** that control behavior through flags, strings, and values — effectively miniature programs being interpreted by surrounding code
- **State machines** embedded in procedural code, where state transitions are implicit in control flow rather than explicit in data
- **Repeated interaction patterns** across a domain where the same structural patterns appear in different functions with different content
- **A domain with a natural vocabulary** — when domain experts speak in terms that don't map cleanly to the primitives of the host language

When these signals appear, the structurally honest solution may not be another function — it may be a language with a defined vocabulary, evaluation semantics, and application rules.

---

### The Implementation Path (McCarthy, 1960; Minsky, 1967)

The metalinguistic option is not only a design question — it has a proven, concrete implementation path defined by McCarthy in 1960 and elaborated in SICP Chapter 4. In v4.0, the Minsky four-phase universal machine structure (Ch. 7) is added as the required architectural template for any interpreter built under the metalinguistic option.

**Step 1 — Representation**
Define how programs in your domain language are represented as data. This can be:
- S-expressions (LISP-style: `(validate email required max-length:255)`)
- JSON or YAML structures (`{ "type": "validate", "field": "email", "rules": [...] }`)
- Tagged objects in your host language
- A flat string with defined syntax

**Step 2 — eval**
Write `eval`: a function that takes an expression in your representation and evaluates it — determining what it means, what it does, and what value it produces.

**Step 3 — apply**
Write `apply`: a function that takes a function/operation in your language and applies it to its arguments — executing the operation defined by the representation.

Together, `eval` and `apply` constitute a complete interpreter for your domain language. This is the mechanism underlying every rule engine, every configuration system, every DSL, and every template engine ever built.

**Step 4 — Four-Phase U Structure (v4.0 addition — Minsky, 1967, Ch. 7)**

Every interpreter — from the simplest rule engine to a full DSL evaluator — executes through four structurally distinct phases. Minsky identified these in his analysis of the universal Turing machine. They apply unchanged to any interpreter at any abstraction level. Before implementing the metalinguistic option, name all four phases. Collapsed phases must be declared explicitly — merging phases silently creates interpreters that are difficult to debug, extend, or verify.

| Phase | Question it answers | What it does |
|---|---|---|
| **Locate** | What rule or production applies to this expression? | Finds the definition, rule, or operation that governs the current input — from a table, a dispatch structure, or an explicit lookup |
| **Copy** | What state is needed for this transformation? | Captures the relevant state — arguments, environment, context — that the transformation will operate on |
| **Direction** | Which way does this transformation go? | Determines the direction and nature of the transformation — which branch, which operation, which target state |
| **Perform** | What is the actual transformation? | Executes the transformation — writes the result, updates state, produces the output |

**Phase separation requirement:** When building an interpreter under the metalinguistic option, declare which of the four phases are EXPLICIT (independently visible in the code) and which are COLLAPSED (merged into a single operation). Collapsing phases is sometimes correct — but it must be declared, not silently assumed. The FTT-8 block in the §14 Pre-Check requires this declaration before implementation begins.

---

### The Design Question

When FTT-8 fires, the output is not "yes, build a language" or "no, don't." It is a named choice:

```
FTT-8 METALINGUISTIC OPTION:
Hidden language detected: [YES / NO / PARTIAL]
Domain patterns suggesting a language:
  [LIST — repeated patterns, rule-based logic, config-controlled behavior, etc.]
Implementation path (if applicable):
  Representation: [how domain expressions are structured]
  eval: [how expressions are evaluated]
  apply: [how operations are applied to arguments]
  Four-phase U structure:
    Locate:    [how rules are found for the current expression]
    Copy:      [how state is captured for the transformation]
    Direction: [how the transformation direction is determined]
    Perform:   [how the transformation is executed]
    Phase separation: [EXPLICIT — all four phases independently visible |
                       COLLAPSED — name which phases are merged and why]
Design implication:
  [FULL DSL — define a language with eval/apply |
   MINI-LANGUAGE — named operation set with consistent semantics |
   CONFIG SCHEMA — structured configuration with validation |
   NO CHANGE — function is the right unit — explain why]
```

---

### When a Function Is the Wrong Unit

A function is the wrong unit when:

- The same structural pattern appears in 5+ places with different domain content — the content should be data; the structure should be the interpreter
- Domain experts cannot read the code, not because of complexity, but because the vocabulary is wrong — the code's vocabulary is the host language's, not the domain's
- Adding a new "case" requires modifying core logic rather than adding a data entry — the hidden interpreter has no front door
- The code's correctness depends on the correct orchestration of many functions in a specific sequence — the orchestration protocol is itself a language waiting to be named

In these cases, the honest next step is not a better function. It is to name the language, specify its primitives, define its combination rules, write its interpreter — and name the four phases before the first line of the interpreter is written.

"That the user's programs are the evaluator's data need not be a source of confusion." — Abelson & Sussman, SICP, §4.1.5

---

```
VUP EXIT GATE — FUNCTIONAL-ARCHITECTURE v4.0
───────────────────────────────────────────────
[x] Version header present with preservation declaration
[x] All changelog items applied
[x] All non-changelog sections transferred intact
[x] No silent compressions (all compressions flagged — NONE required)
[x] Section inventory fully checked off (19 items)
[x] Code blocks complete and not truncated
[x] Tables complete and not abbreviated
[x] No "[continued]", "[truncated]", or "[...]" markers
───────────────────────────────────────────────
EXIT STATUS: CLEAR
```

---

*FUNCTIONAL-ARCHITECTURE v4.0 — Sheldon K. Salmon & ALBEDO — April 16, 2026*
*Supersedes: v3.0 (April 2026)*
*Theoretical basis: Sebesta (Ch. 5, 7, 9, 12) · PRAXIS v0.7 (Bowden/FTT 1953 · Abelson & Sussman/SICP 1996 · Hoare 1969 · McCarthy 1960 · Weizenbaum 1976 · Winograd & Flores 1986 [full read — Ch. 5 speech act theory, Ch. 11 commitment accountability, Ch. 12 systematic domains] · Minsky 1967 [Ch. 1, 5, 6, 7, 8 — abstraction bargain, computability boundary, four-phase U structure, Minsky certification])*
*M-NASCENT | ACTIVE BUILD*
*"Every function you write is a speech act — a claim about behavior, a commitment about the world, and a transmission of your assumptions to callers who have no other way to reach you. And no effective procedure can decide whether it terminates. Name the invariant or the claim is [?]."*
