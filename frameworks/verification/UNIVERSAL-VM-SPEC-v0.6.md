# Universal Bytecode VM: Spec v0.6 (design draft)

> **Status: v0.6 is a design spec, and it replaces v0.5, which can be retired.** Everything in v0.5 is carried forward here. The machine (sections 2 to 4), the assembler, the validator, the exact analysis, `explain` and the 13 invariants (sections 6 to 10) are unchanged from v0.4 and are implemented and verified by `uvm_v0_4.py`. **Not yet implemented:** section 11 (paired strands, now complete as a design) and the new sections 15 to 18 (host hardening, tool totality, second oracle, threat model). The next code step, `uvm_v0_6.py`, implements them. Until then, check the generated tables in this file with `python uvm_v0_4.py spec-sync universal_vm_spec_v0_6.md --check`.

Reference implementation: `uvm_v0_6.py` (planned; the current code is `uvm_v0_4.py`). Python 3.8+, standard library only. Once it exists, `python uvm_v0_6.py selftest` verifies everything in this document. The second oracle (section 17) is a separate file, `uvm_oracle.py`, used only by tests.

Four tables in this file are **generated from the code** and checked by the self-test: the instruction set (section 3), the conformance vectors (section 12), the limits table (section 15.4) and the error-code registry (section 15.7). The last two are marked `PLANNED-GENERATED` until `uvm_v0_6.py` exists; from then on they use the ordinary `GENERATED` markers. If this spec and the code ever disagree, the self-test fails. Regenerate with `python uvm_v0_6.py spec-sync`.

## 1. What changed

### v0.5 to v0.6 (design)

| Area | v0.5 (draft) | v0.6 (this document) |
|---|---|---|
| Section 11 | Idea and outline, with open details | **Complete.** Formal grammar and evaluation rules for `;@` clauses (11.2), a deterministic sampling generator (11.6), exact seal canonicalisation and file schema (11.9), `check-seal` outcomes, a report format (11.14), 28 parser rejection vectors and 4 seal vectors with real hashes |
| Host side | Not specified | **Section 15.** Strict whitelist parsing, no `eval` and no `ast`, a limits table (input size, depth, output length, stored states, accounted memory, wall-clock time), and a typed error registry |
| What "no crashing" covers | The machine only (section 5) | Section 5 now has two claims: the machine, and the **tools**. Tools return a verdict or a typed error, never a traceback (section 16, invariants T1 to T6) |
| Fuzzing | None | Six fuzz targets: assembler, promise parser, expression parser, seal reader, CLI, spec-sync reader (16.3) |
| Second oracle | Roadmap item | **Section 17.** Independence rules, six differential tests (D1 to D6), and a mutation-kill criterion |
| Threat model | One list of non-claims (11.10) | **Section 18**, a standalone page: guarantees, non-guarantees, attack scenarios, and a recommendation to run inside an OS-level sandbox |
| Seal canonical form | Hex of the canonical program; whitespace-normalised clauses | Also strips trailing padding-equivalent `HALT` bytes, writes integer literals in decimal and spaces tokens. Equivalent pairs now share a seal. No seal was ever issued under the v0.5 draft, so the prefix stays `UVM-SEAL-1` |
| Invariants | 13 (section 10) plus B1 to B8 | The same, plus T1 to T6: **27**. Differential tests D1 to D6 are separate |
| Planned tests | 24 groups implemented | 54 groups planned (section 13) |
| Planned injected bugs | 23 implemented | 35 planned: the 23, plus 4 for bonds and 8 for the host side |
| Status | Design | **Design.** No code was written for this step |

### v0.4 to v0.5 (design, now folded into this document)

| Area | v0.4 | v0.5 |
|---|---|---|
| Unit of trust | A program on its own | A **pair**: a program and its **promise**, accepted only when the exact analysis proves the program keeps the promise for every allowed input (section 11) |
| Promises | `--always` and `--out` flags typed on a command line | `;@` clauses written in the same source file as the program: `assume`, `always`, `emit`, `halts`, `reaches` |
| Input constraints | None: all 256 values are always possible | `assume inp ...` limits what the environment may supply. It also cuts the cost of the analysis (section 11.4) |
| Verdict | A list of property results | One verdict for the pair: **BONDED**, **BROKEN**, **UNPROVEN** or **ERROR**, each with its own exit code |
| Self-check | Offline test suite only | Every bond replays its own counterexamples and samples the real machine as a smoke alarm (section 11.6) |
| Vacuity | Not checked | Four vacuity checks and an observed-range profile, so a promise that cannot fail is noticed (sections 11.7, 11.8) |
| Fingerprint | None | A reproducible **seal** that anyone can re-check from scratch (section 11.9) |
| Invariants | 13 (section 10) | The same 13, plus 8 bond invariants B1 to B8 (section 11.12) |

### v0.3 to v0.4

| Area | v0.3 | v0.4 |
|---|---|---|
| Invariants | Implied by the design, never stated | **13 invariants stated** in section 10 (2 symmetries, 5 irrelevance laws, 4 run-shape laws, 2 checker-consistency laws), each checked by the self-test |
| Cost model | "Each `IN` can multiply states by 256; three `IN`s usually exceed the budget" | **Corrected.** Cost follows the bytes the program *holds* in `acc` and memory, not the `IN`s it executes (section 8). Eight unsaved `IN`s take 2,561 states; three saved ones exceed the default budget |
| Self-test | 14 property groups | **24 property groups** (10 new: nine invariant groups and a hand-derived cost-model check) |
| Mutation check | 20 injected bugs | **23 injected bugs**; the new ones are caught by the new invariant tests |
| Names | `uvm.py`, spec v0.3 | `uvm_v0_4.py`, `universal_vm_spec_v0_4.md`. Behaviour of the machine, the encoding and the 24 conformance vectors are **unchanged** from v0.3 |

### v0.2 to v0.3

| Area | v0.2 | v0.3 |
|---|---|---|
| Step function | Described as pure, but took a `read_input` callable that consumed an iterator | **Truly pure**: `step(state, program, inp) -> (state, output)`. Input is an explicit argument |
| Encoding | Only `0x60` named as `HALT`; operand bits on `NOP`/`OUT`/`IN`/`HALT` undocumented | Any `0x6X` halts. Operand bits of `NOP`, `HALT`, `OUT`, `IN` are **don't-care**. 256 byte values collapse to **132 distinct behaviours**; a canonical form is defined |
| Assembler | Duplicate labels silently overwrote each other; a trailing label was undefined; no way to write reserved bytes | Duplicate labels and mnemonic-named labels are errors; a trailing label is defined; `.byte 0xNN` writes any byte; `to_asm` round-trips exactly |
| Wrap-around warning | Looked only at the last byte | Fires only if `pc = 15` is **reachable** and falls through |
| Validator | Control flow only | **Data-aware**: reports code that control flow reaches but no input can execute, and branches that never or always jump |
| Termination | Exact only for programs that never read `IN`; otherwise `UNKNOWN` | **Exact over every possible input stream**: `ALWAYS_HALTS`, `CAN_LOOP` (with a witness), or `UNKNOWN` (budget) |
| Verdict names | `HALTS` / `LOOPS_FOREVER` / `UNKNOWN` | `ALWAYS_HALTS` / `CAN_LOOP` / `UNKNOWN`. Note the meaning is now about *all* inputs, not one fixed run |
| Properties | None | `verify` proves state and output properties over all inputs and returns the **shortest** counterexample |
| Explanation | None | `explain` reports which executed instructions each output depends on |
| Conformance | Checked status and output only | Checks **status, step count, outputs, final `acc`, `pc` and all 16 memory cells**; 24 vectors; exported as JSON |
| Portability | Claimed | A **C port is generated from the ISA table** and differential-tested against Python |
| Spec drift | Manual | Generated blocks, verified by the self-test |
| Tests | 9 vectors, one fuzz loop | 24 vectors, 14 property groups, a C differential test, and a mutation check that proves the tests can fail (section 13) |

## 2. Machine

- **State:** `acc` (8 bits), `pc` (0-15), `mem` (16 cells x 8 bits), `halted` flag.
- **Program:** at most 16 bytes, padded to 16 with `HALT` (`0x60`). Longer programs are rejected by the loader.
- **Instruction:** high nibble is the opcode, low nibble is the operand (immediate or address).
- **`pc`** advances modulo 16. A full 16-byte program with no `HALT` wraps to 0.

## 3. Instruction set

<!-- BEGIN GENERATED: ISA TABLE -->
| Bits | Mnemonic | Effect |
|---|---|---|
| `0000` | `NOP` | nothing |
| `0001` | `LOAD n` | `acc = n` |
| `0010` | `ADD n` | `acc = (acc + n) mod 256` |
| `0011` | `STORE a` | `mem[a] = acc` |
| `0100` | `JMP a` | `pc = a` |
| `0101` | `JZ a` | `if acc == 0: pc = a` |
| `0110` | `HALT` | halt; `pc` stays on the HALT |
| `0111` | `LDM a` | `acc = mem[a]` |
| `1000` | `ADDM a` | `acc = (acc + mem[a]) mod 256` |
| `1001` | `SUB n` | `acc = (acc - n) mod 256` |
| `1010` | `OUT` | emit `acc` |
| `1011` | `IN` | `acc = input mod 256` (the environment supplies `0` once input is exhausted) |
| `1100`-`1111` | reserved | acts as `NOP` |
<!-- END GENERATED: ISA TABLE -->

Encoding rules:

- **`HALT` is any byte `0x6X`.** The operand bits are ignored and `pc` stays on that byte.
- **Operand bits of `NOP`, `HALT`, `OUT` and `IN` are don't-care.** `0x0F` is a `NOP`; `0xAF` is an `OUT`; `0xB9` is an `IN`.
- **Reserved opcodes `1100`-`1111` execute as `NOP`.**
- Counting the classes: 8 operand-taking opcodes x 16 operands = 128, plus `NOP`, `HALT`, `OUT`, `IN` = **132 distinct behaviours** across 256 byte values.
- **Canonical form** rewrites reserved opcodes to `0x00` and clears the don't-care operand bits. `canonicalize(p)` always behaves exactly like `p` (checked by the self-test).

## 4. Execution semantics

```
step(state, program, inp) -> (state, output or None)
```

- `step` is a pure, total function. Its result depends only on its three arguments. `inp` is the value an `IN` would consume and is ignored by every other instruction. `needs_input(state, program)` tells a caller whether the next transition is an `IN`.
- An `IN` sets `acc = inp mod 256` (mathematical mod: `300` gives `44`, `-1` gives `255`). **Exhausted input reads as `0`**: this is the caller's job (`run` does it), which keeps `step` pure.
- `run(program, inputs, fuel)` applies `step` until the machine halts or `fuel` steps have executed.
  - `steps` counts executed instructions, **including the `HALT` that stops the run**.
  - A run that halts on exactly its last unit of fuel reports `HALTED`.
  - `fuel <= 0` executes nothing and reports `OUT_OF_FUEL`.
  - `run` calls an interactive `input_fn` lazily, only when an `IN` is about to execute.

## 5. Totality guarantees

v0.6 makes two separate claims. The first is about the machine. The second is about the tools around it (assembler, parser, analysis, seal reader, command line), which read untrusted files and can fail in ways the machine cannot. Different tests check them.

### 5.1 The machine

Checked on every `selftest` run:

1. **No crashes.** Every byte string of length 0-16 runs to `HALTED` or `OUT_OF_FUEL`, for any integer inputs (including very large and negative ones).
2. **No out-of-bounds access.** Operands are 4 bits and memory has 16 cells, so every address is valid by construction.
3. **Determinism.** The same program and inputs always give the same result.
4. **Bounded values.** `acc`, every memory cell and every output stay in 0-255, and `pc` in 0-15.
5. **Bounded time.** A run never exceeds its fuel.

### 5.2 The tools (new in v0.6)

Claim 1 does **not** cover the tools. Before v0.6 a bad file, a huge integer or an out-of-memory condition could still raise a Python exception. The tool claim is:

> **Every tool command, on every input, ends with a verdict or a typed error and a documented exit code. It never ends with a traceback.**

Precisely (invariants T1 to T6, section 16):

- **No traceback.** Failures are typed errors from a fixed registry (section 15.7). A bug in the tool itself is also reported as a typed error (`E_INTERNAL`, exit 70), and the fuzz harness treats every `E_INTERNAL` as a test failure.
- **Bounded work.** Input size, nesting depth, output length, stored states, accounted memory and wall-clock time all have limits (section 15.4). Hitting an analysis limit gives `UNPROVEN`, never a pass.
- **No code from data.** Nothing read from a file, an argument or a seal is ever executed or evaluated as Python.
- **No surprise side effects.** Each command writes only the files it documents.

The limits are checked inside the process. They are not a sandbox (section 18).

## 6. Assembly language

One instruction per line, `label:` prefixes, `;` comments, jump targets by label or number, labels case-insensitive.

- `.byte 0xNN` emits any raw byte (0-255). This is the only way to write reserved opcodes and non-canonical encodings.
- A label may only be used as the operand of `JMP` or `JZ`.
- A label after the last instruction resolves to the first padding byte (a `HALT`). That is valid while the program is shorter than 16 bytes, and an error for a full program ("no padding byte to jump to").
- Errors: duplicate labels, labels named like a mnemonic, undefined labels, operands outside 0-15, operands on `NOP`/`HALT`/`OUT`/`IN`, programs longer than 16 bytes.
- `to_asm(program)` produces source that assembles back to the identical bytes (checked by the self-test).

## 7. Validator

`validate(program)` reports:

| Level | Findings |
|---|---|
| **ERROR** | Program too long. No `HALT` reachable by control flow. No input at all can make the program halt (proved by exhaustive exploration) |
| **WARN** | Dead code by control flow. **Code control flow reaches but no input can execute.** Reserved opcodes. A reachable last byte that falls through and wraps. Some inputs make the program run forever |
| **INFO** | Non-canonical bytes, backward jumps (loops), `JZ` that never or always jumps, the exact set of values `OUT` can emit, the termination verdict |

`python uvm_v0_6.py check prog.asm` exits non-zero on any ERROR. `--allow-nonterminating` downgrades the "no input can make it halt" ERROR to a WARN, for programs that are meant to run forever.

## 8. Exact analysis over all inputs

The state of the machine is `(acc, pc, mem)`. This is finite, so the set of states reachable under *every possible input stream* can be explored completely. An `IN` branches 256 ways, once per value it can read. Exhausted input is the value `0`, which is already one of the branches, so every stream is covered.

`model_check(program)` explores that graph breadth-first and reports:

| Result | Meaning |
|---|---|
| `ALWAYS_HALTS` | Every input stream halts. The reachable graph has no cycle |
| `CAN_LOOP` | Some input stream runs forever. A **witness** is returned: `prefix_inputs`, then `cycle_inputs` repeated forever |
| `UNKNOWN` | A limit ran out first: transitions (`--max-edges`, default 500,000), stored states, accounted memory or wall-clock time (section 15.5) |
| `can_halt` | Some input makes the program halt |
| `executed_pcs` | The instructions that execute on some input |
| `branches` | For every `JZ`, whether it ever jumps and whether it ever falls through |
| `out_values` | Every value `OUT` can emit |

**What is exact.** A reported witness, violation or coverage fact is always real, even if exploration was cut short. The "never" facts (dead code, never-jumps, cannot halt) are only claimed when `complete` is true, meaning every reachable state was explored. `UNKNOWN` is honest, never a guess.

**Properties.** `verify` accepts two kinds of property, written in a small safe expression language (integers, `+ - * // % & | ^ >>`, comparisons including chains, `and`, `or`, `not`; no calls, attributes, powers or left shifts; the exact grammar is in section 11.2.2 and the parser is the hardened one of section 15):

- `--always EXPR` must hold in every reachable state. Names: `acc`, `pc`, `m0`..`m15`.
- `--out EXPR` must hold for every emitted value. Names: `out`, `pc`.

A violation comes with the **shortest** input sequence that triggers it (breadth-first order), which can be replayed with `run`. Up to 3 violations are kept per kind. If nothing is violated and exploration was complete, the property is **proved** for every possible input.

**Cost.** What costs time is the number of independent bytes the program *holds at once* in `acc` and memory, not the number of `IN` instructions. An `IN` overwrites `acc`, so inputs that are not kept collapse straight back to 256 states: `IN` repeated eight times and then `OUT; HALT` explores only 2,561 states, and a loop that reads `IN` forever explores 512. States multiply (by up to 256 per held byte) only when earlier inputs stay alive, for example by `STORE`: `IN; STORE 0; IN; STORE 1; OUT; HALT` reaches 262,657 states, and three such pairs exceed the default budget and return `UNKNOWN`. The budget counts transitions: every state about to execute an `IN` costs 256, every other non-halted state costs 1 (section 10, C2). All four numbers are hand-derived and checked by the self-test.

## 9. Causal explanation

`explain(program, inputs)` runs the program and tracks, for the accumulator and every memory cell, the set of executed steps its value depends on:

| Instruction | Effect on dependence |
|---|---|
| `LOAD n`, `IN` | `acc` depends on this step only (the old value is overwritten) |
| `ADD n`, `SUB n` | `acc` depends on its old causes plus this step |
| `STORE a` | `mem[a]` gets `acc`'s causes plus this step |
| `LDM a` | `acc` gets `mem[a]`'s causes plus this step |
| `ADDM a` | `acc` gets its old causes, `mem[a]`'s causes, plus this step |
| `OUT` | the emitted byte depends on `acc`'s causes plus this step |
| `JZ` | recorded in `decisions` (jumped or fell through); it controls *which* instructions run rather than what value they compute |

The state transitions come from `step()` itself, so explanation and execution cannot disagree about values. The dependence sets are **sound** (an instruction outside the set cannot change that output's value by changing its immediate operand; checked by perturbation tests) and **precise** for overwrites (checked against hand-derived sets). They are not minimal in every case: an instruction such as `ADD 0` is listed as a cause even though it changes nothing. Control dependence is reported separately, not folded in.

## 10. Invariants

These laws hold for every program and every input. None is an assumption: the self-test checks each one (apart from the by-construction remark in R3) on thousands of random programs, and `mutation_check.py` shows that the tests can fail. The names (S1, I1, ...) are used in the self-test output.

### 10.1 Symmetries (a different picture of the same program)

- **S1. Memory renaming.** Apply any permutation of the 16 cell numbers to the operand of every `STORE`, `LDM` and `ADDM`. Status, step count, outputs, final `acc` and final `pc` are identical, and the value that ended in cell `a` now ends in the renamed cell. The exact analysis agrees too (same verdict, state count and transition count). Cell numbers are labels, not locations with meaning.
- **S2. Relocation.** For a program of at most 14 bytes with no jump to address 15, put a `NOP` in front and add 1 to the target of every `JMP` and `JZ`. With one more unit of fuel the new program ends with the same status, outputs, `acc` and memory, one step later and with `pc` one higher. Position in the tape does not matter once jumps are rebased.

### 10.2 Irrelevance (what can never matter)

- **I1. Unreachable bytes.** Rewriting any byte that control flow cannot reach changes nothing about any run.
- **I2. Never-executed bytes.** When the exact analysis is complete, rewriting any byte at a `pc` that no input executes leaves the verdict, state and transition counts, `OUT` values, executed set and `can_halt` unchanged.
- **I3. Padding.** Appending bytes of the form `0x6X` behaves exactly like the implicit `HALT` padding.
- **I4. Inputs.** Inputs the program never reads, extra trailing zeros, and adding any multiple of 256 to an input all change nothing.
- **I5. Unwritten cells.** If no control-flow-reachable `STORE` targets cell `a`, then `m_a` is 0 in every reachable state. A `LDM a` or `ADDM a` on such a cell reads a constant zero.

### 10.3 Shape of a run

- **R1. Fuel only extends.** A run that halts within `f1` fuel gives the identical result for every larger fuel. A run that does not halt executes exactly `f1` steps, and its outputs are a prefix of the outputs under any larger fuel.
- **R2. The halt is parked and absorbing.** A halted machine sits on a `0x6X` byte, and stepping it returns the same state and no output, whatever `inp` is.
- **R3. Frame conditions.** Only `STORE` changes memory. Only `LOAD`, `ADD`, `SUB`, `LDM`, `ADDM` and `IN` change `acc`. Only `OUT` emits. The program itself is never changed: `step` receives it read-only (true by construction, not tested), which is why the state of the exact analysis can omit it.
- **R4. Counts.** A run never emits more outputs, or reads more inputs, than it has steps.

### 10.4 Consistency of the exact analysis

- **C1. Fields never contradict each other.** `ALWAYS_HALTS` implies `can_halt`. A complete analysis with `can_halt` false has verdict `CAN_LOOP`. The executed set is inside the control-flow-reachable set, the `JZ` branch facts are inside the executed set, and a loop witness stays inside the executed set.
- **C2. Accounting.** When the analysis is complete, its state and transition counts equal a recount that uses only `step()`. Transitions equal the number of non-halted `IN` states times 256, plus the number of other non-halted states.

## 11. Paired strands: a program and its promise (design complete, not yet implemented)

### 11.1 The idea

A program on its own says what it **does**. A promise says what it must **never fail to do**. v0.6 ties the two into one **pair**, like the two strands of a double helix. Neither strand is accepted alone, and the pair is accepted only when the exact analysis (section 8) proves that the program keeps its promise for every input the promise allows. A pair that passes is **bonded**. A bonded pair can be **sealed**: given a fingerprint that anyone can re-check from scratch.

The two strands are written separately. The promise states the intent and the program states the mechanism. The checker is the base-pairing rule: it decides whether they match. A mismatch shows up as a gap exactly where a copying error would show up in DNA, and it comes with the shortest input that exposes it.

### 11.2 One file, two strands

Promise lines live in the same source file as the program, as comments that start with `;@`. The assembler already ignores comments, so every v0.4 tool reads the file unchanged, and the two strands cannot be separated by accident.

```
        LOAD 5
loop:   OUT
        SUB 1
        JZ done
        JMP loop
done:   HALT

;@ stops:    halts
;@ small:    emit out >= 1 and out <= 5
;@ bounded:  always acc <= 5
;@ finishes: reaches pc == 5
```

#### 11.2.1 Line rules

Because this text is read from untrusted files, the rules are strict and there is no "best effort" reading:

1. **A promise line** is a line whose first non-blank characters are `;@`. Its content is everything after the `;@`.
2. **No promise after code.** A comment that starts with `;@` on a line that also holds an instruction or directive is an error (`E_PROMISE_PLACEMENT`). A promise that is silently ignored is the worst failure a promise language can have, so it is refused instead.
3. **Every other comment is ordinary.** `; @ halts`, `;; @ halts` and `; note ;@ halts` are ordinary comments, ignored by the promise reader.
4. **ASCII only.** A promise line may contain only bytes `0x20` to `0x7E` and the tab. Anything else is `E_PROMISE_CHARSET`. This blocks look-alike letters and digits. Ordinary comments are covered by the file-level rules of section 15.2 (UTF-8, no control characters, no bidirectional-control characters).
5. **One clause per line.** There are no continuation lines.
6. **Limits:** at most 64 clauses per file and 200 characters per clause (section 15.4).

A promise line has this shape (keywords are case-insensitive; labels are case-insensitive for the duplicate check):

```
promise_line = ";@" , [ label , ":" ] , keyword , [ expr ] ;
label        = letter , { letter | digit | "_" } ;          (* at most 32 characters *)
keyword      = "assume" | "always" | "emit" | "halts" | "reaches" ;
```

`halts` takes no expression. Every other keyword takes exactly one. Labels are for reports only. A label may not be spelled like a keyword. These are errors, and the verdict is `ERROR`:

- an unknown keyword, a missing expression, or an expression on `halts`
- a name that the keyword does not allow, or a duplicate label
- an expression outside the predicate language, or beyond its limits
- **an empty promise**. A file with no `;@` clause at all is not a pair.
- an expression that fails when evaluated (for example division by zero)
- an `assume` set that is empty (section 11.4)

All malformed clauses in a file are reported together, up to 10, each with its line and column. The assembler's own errors (section 6) are reported first and alone.

#### 11.2.2 The predicate language

One language serves `assume`, `always`, `emit`, `reaches`, and the `--always` and `--out` flags of `verify`. It is read by a hand-written tokenizer and parser (section 15.3), never by Python's own parser or `eval`.

```
expr     = or_e ;
or_e     = and_e , { "or" , and_e } ;
and_e    = not_e , { "and" , not_e } ;
not_e    = "not" , not_e | cmp ;
cmp      = bor , { cmpop , bor } ;               (* a chain *)
cmpop    = "==" | "!=" | "<" | "<=" | ">" | ">=" ;
bor      = bxor , { "|" , bxor } ;
bxor     = band , { "^" , band } ;
band     = shift , { "&" , shift } ;
shift    = sum , { ">>" , sum } ;
sum      = term , { ( "+" | "-" ) , term } ;
term     = unary , { ( "*" | "//" | "%" ) , unary } ;
unary    = "-" , unary | atom ;
atom     = INT | NAME | "(" , expr , ")" ;
INT      = digit , { digit } | ( "0x" | "0X" ) , hexdigit , { hexdigit } ;
NAME     = "acc" | "pc" | "inp" | "out" | "m0" | "m1" | ... | "m15" ;
```

Precedence, lowest to highest, is the same as Python's: `or`, `and`, `not`, comparisons, `|`, `^`, `&`, `>>`, `+ -`, `* // %`, unary `-`. In particular `a | b == c` means `(a | b) == c`, which is **not** the C reading. When in doubt, use parentheses.

Meaning:

- **Values are integers.** Literals are 0 to 65,535 (`E_LIMIT_INT` above that). Every intermediate result must have an absolute value of at most 2^64, or the evaluation fails.
- `//` is floor division and `%` takes the sign of the divisor (Python's rules). A zero divisor fails the evaluation.
- `>>` is an arithmetic shift. A negative shift count fails the evaluation. `&`, `|` and `^` act on infinite two's-complement integers.
- A comparison chain `a < b <= c` means `a < b and b <= c`, with `b` evaluated once. Evaluation is left to right and **short-circuits**, so `x != 0 and 10 // x > 1` never divides by zero.
- Comparisons, `and`, `or` and `not` produce 1 or 0. A predicate **holds** when its value is not 0.
- **Names** are lowercase and exact. `ACC`, `m16` and `m01` are unknown names. Which names a clause may use is in section 11.3.
- **Not in the language:** calls, attributes, subscripts, strings, floats, `**`, `<<`, `~`, `=`, `if`, lambdas, anything else. A number must not touch letters or underscores (`1_0` and `0x` are errors).
- A predicate is limited to 80 tokens and a nesting depth of 32. Nesting counts parentheses, `not` and unary `-`.

An evaluation error is not "false". It is an `ERROR` verdict (`E_PROMISE_EVAL`) that names the clause and the assignment that triggered it. For `assume`, the check runs over all 256 values of `inp` before exploration, so an `assume` error never depends on the budget. For other clauses it appears as soon as the explorer evaluates the clause on a state that causes it.

#### 11.2.3 Rejection vectors

The promise reader must give exactly these results. They are hand-derived. Line numbers are omitted; every error also carries a line and a column.

| # | Source | Result |
|---|---|---|
| 1 | `;@` | `E_PROMISE_SYNTAX` (no keyword) |
| 2 | `;@ forever acc == 0` | `E_PROMISE_KEYWORD` |
| 3 | `;@ halts acc == 0` | `E_PROMISE_SYNTAX` (expression on `halts`) |
| 4 | `;@ always` | `E_PROMISE_SYNTAX` (missing expression) |
| 5 | `;@ always acc == 0 and` | `E_PROMISE_SYNTAX` |
| 6 | `;@ always (acc == 0` | `E_PROMISE_SYNTAX` |
| 7 | `;@ always acc ** 2 == 0` | `E_PROMISE_SYNTAX` |
| 8 | `;@ always acc << 1 == 0` | `E_PROMISE_SYNTAX` |
| 9 | `;@ always acc == 1_0` | `E_PROMISE_SYNTAX` |
| 10 | `;@ always acc == 0x` | `E_PROMISE_SYNTAX` |
| 11 | `;@ always f(acc) == 0` | `E_PROMISE_SYNTAX` |
| 12 | `;@ always acc.real == 0` | `E_PROMISE_SYNTAX` |
| 13 | `;@ always acc = 0` | `E_PROMISE_SYNTAX` |
| 14 | `;@ always out == 0` | `E_PROMISE_NAME` (`out` is not allowed in `always`) |
| 15 | `;@ emit acc == 0` | `E_PROMISE_NAME` |
| 16 | `;@ assume acc == 0` | `E_PROMISE_NAME` |
| 17 | `;@ always m16 == 0` | `E_PROMISE_NAME` |
| 18 | `;@ always m01 == 0` | `E_PROMISE_NAME` |
| 19 | `;@ always ACC == 0` | `E_PROMISE_NAME` |
| 20 | `;@ always acc == 99999` | `E_LIMIT_INT` |
| 21 | `;@ always acc == ` followed by the Arabic-Indic digit three (U+0663) | `E_PROMISE_CHARSET` |
| 22 | `;@ halts: halts` | `E_PROMISE_LABEL` (label spelled like a keyword) |
| 23 | `;@ a: halts` then `;@ A: always acc == 0` | `E_PROMISE_LABEL` (duplicate, case-insensitive) |
| 24 | `LOAD 1 ;@ halts` | `E_PROMISE_PLACEMENT` |
| 25 | `;@ always acc // 0 == 0` | `E_PROMISE_EVAL` (verdict `ERROR`; fails on the initial state, where `acc` is 0) |
| 26 | `;@ assume inp > 255` | `E_PROMISE_ASSUME_EMPTY` |
| 27 | A file whose only comments are ordinary, such as `; @ halts` | `E_PROMISE_EMPTY` |
| 28 | 65 valid `always` clauses | `E_LIMIT_CLAUSES` |

Accepted for contrast: `;@ halts`, `;@ stops: halts`, `;@ HALTS`, `;@ always acc <= 0xFF`, and `;@ assume inp != 5 and 10 // (inp - 5) > 0` (short-circuit makes the division safe).

### 11.3 The clauses

| Keyword | Names allowed | Meaning | The clause fails when |
|---|---|---|---|
| `assume` | `inp` | Which values the environment may supply to `IN` | It never fails. It narrows the world, and it must admit at least one value |
| `always` | `acc`, `pc`, `m0`..`m15` | True in every reachable state | Some reachable state makes it false. A shortest counterexample is returned |
| `emit` | `out`, `pc` | True for every value `OUT` emits (`pc` is the address of that `OUT`) | Some emission makes it false. A shortest counterexample is returned |
| `halts` | none | Every allowed input stream halts | A loop witness exists |
| `reaches` | `acc`, `pc`, `m0`..`m15` | Some reachable state makes it true | Exploration is complete and no reachable state does |

"Reachable state" means any state in the explored graph under A: the initial state (`acc = 0`, `pc = 0`, all cells 0), every state after a step, and the parked states of a halted machine (section 10, R2). For `emit`, `out` is the emitted value (0 to 255) and `pc` is the address of the `OUT` instruction.

### 11.4 Assumptions (the "given")

Let **A** be the set of values 0 to 255 for which every `assume` clause holds (all clauses together, as one `and`, evaluated for each value of `inp`). With no `assume`, A is all 256 values. The exact analysis of section 8 then runs with one change: an `IN` branches only over A instead of over all 256 values.

- **Every value the environment supplies is in A**, including the implicit `0` that an exhausted input reads as. If `0` is not in A, then a stream that conforms to the promise has to be infinite. Counterexamples are replayed with only the inputs on their own path, so they always conform.
- **A must not be empty.** An empty A is a contradiction, so the verdict is `ERROR` (`E_PROMISE_ASSUME_EMPTY`).
- **Inputs outside 0 to 255 add nothing.** By invariant I4 they are the same as their residues.
- **Assumptions can only help the proof.** A smaller A means fewer branches, so a pair can be BONDED under a small A and BROKEN under a larger one (invariant B3).
- **A bond covers only inputs in A.** `run --require-bond` therefore refuses a stream with a value whose residue mod 256 is outside A, and refuses to run past the end of the input when `0` is not in A (`E_INPUT_OUTSIDE_ASSUMPTION`). Without this, a sealed pair could be run in a world its proof never covered.

An assumption is a statement about the world that the bond takes on faith. It is the most dangerous part of a promise. The report therefore prints the assumed set next to the verdict, and the seal records it (section 11.9).

### 11.5 Verdicts

Each clause ends in one of four states:

| State | Meaning |
|---|---|
| `HOLDS` | Proved (exploration complete), or for `reaches`, a witness was found |
| `FAILS` | A counterexample, loop witness or (for `reaches`) a complete exploration with no match. Counterexamples and witnesses are real even if exploration was cut short |
| `UNPROVEN` | A limit stopped the exploration before the clause could be decided |
| `ERROR` | The clause is malformed or failed to evaluate |

How each clause is decided under a limit:

| Clause | FAILS when | HOLDS when | Otherwise |
|---|---|---|---|
| `always`, `emit` | A violation is found (real, even if partial) | Exploration is complete and no violation exists | UNPROVEN |
| `halts` | A loop witness is found (real, even if partial) | Exploration is complete and the graph has no cycle | UNPROVEN |
| `reaches` | Exploration is complete and nothing matches | A matching state is found (real, even if partial) | UNPROVEN |

The pair takes the first of these that applies: **ERROR** if any clause is ERROR, else **BROKEN** if any clause FAILS, else **UNPROVEN** if any clause is UNPROVEN, else **BONDED**. Exit codes: BONDED 0, BROKEN 1, ERROR 2, UNPROVEN 3 (the full table is in section 16.1). **UNPROVEN is never a pass.** A pair that is not BONDED is never sealed.

**Two kinds of limit, two kinds of outcome.** A limit on the *input* (file too big, expression too deep, section 15.4) is a typed error: the pair is never analysed, and the verdict is `ERROR`. A limit on the *analysis* (transitions, stored states, accounted memory, wall-clock time) gives `UNPROVEN` with a reason code: `R_EDGES`, `R_STATES`, `R_MEMORY` or `R_TIME`, the first one reached. Facts found before the stop stay real: a counterexample found before a time-out still makes the pair BROKEN.

### 11.6 Self-check on every bond

A bond is only as good as the checker, so every bond makes the checker check itself:

1. **Replay.** Every counterexample and witness is replayed on the real `run`, using `step()` states and not the explorer's own states. A BROKEN verdict is reported only if the replay confirms it. If the replay disagrees, the result is `ERROR` with `E_DISAGREE` (checker disagreement), never a verdict.
2. **Sampling.** For a BONDED pair, 200 input streams are drawn from A and run on the real machine. Every `always`, `emit` and `halts` clause is evaluated on those runs. Any violation is `E_DISAGREE`.

Sampling is a smoke alarm, not a proof. It exists to catch a checker bug at the moment of use, not months later. `--samples N` changes the count (0 turns it off, and the report then says so).

**The generator is fixed so that results are reproducible and a second implementation can repeat them.** It is SplitMix64, seeded with the first 8 bytes of the fingerprint (big-endian), shared by all samples in order:

```
next():  state = (state + 0x9E3779B97F4A7C15) mod 2^64
         z = state
         z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) mod 2^64
         z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) mod 2^64
         return z ^ (z >> 31)
```

Let `Asorted` be A in increasing order. Every time an `IN` is about to execute, the value supplied is `Asorted[next() mod |A|]`. Draws are therefore lazy and follow the execution. Each sample runs with fuel `F = min(states + 1, 100,000)`, where `states` is the number of reachable states. A sampled `halts` check is made only when `F = states + 1`, because in an acyclic graph no run can take more steps than there are states; otherwise the report says `halts: not sampled`. All sampling together is capped at 2,000,000 machine steps and counts against the wall-clock limit. If a cap stops it early, the report states `samples_done`, and that is a note, not a failure.

### 11.7 Vacuity checks (a promise that cannot fail proves nothing)

These warnings never change a verdict by themselves. With `--strict`, any warning makes the pair BROKEN (reason: vacuous promise).

| Code | Raised when |
|---|---|
| V1 | An `emit` clause exists but no `OUT` ever executes under A, so the clause holds only because there is nothing to check |
| V2 | A predicate is true for every assignment of its names (a tautology). This is checked exactly when the predicate uses at most two names (at most 65,536 assignments: `acc`, `m0`..`m15`, `out` and `inp` range over 0..255, `pc` over 0..15). Predicates with more names are reported as "not checked". An evaluation error on an assignment means "not a tautology". An `assume` such as `inp >= 0` is caught here |
| V3 | An `assume` clause exists but no `IN` is ever executed, so the assumption does nothing |
| V4 | A `reaches` clause is already true in the initial state, so it needs no run at all |

### 11.8 Profile (how tight is the promise?)

When exploration is complete, the report includes the exact facts the analysis already knows, under A: the termination verdict, the set of executed addresses, the minimum and maximum of `acc`, `pc` and every cell over all reachable states, and the set of emitted values. Next to each clause the report prints the observed range of every name the clause mentions. A promise that says `acc <= 200` while the observed range is `0..5` is visibly loose, and a surprise in either direction is visible before anything is sealed. If exploration is partial, the profile is labelled "observed so far".

### 11.9 The seal

`seal` bonds the pair and, only if the verdict is BONDED, writes a file next to the source (`prog.asm.seal`, JSON). The fingerprint is:

```
sha256( "UVM-SEAL-1\n" + canonical_program_hex + "\n" + canonical_promise + "\n" )
```

**`canonical_program_hex`** is built in three steps. (1) Canonicalise every byte (section 3). (2) Drop every trailing `0x60` byte, because trailing `HALT` bytes behave exactly like the implicit padding (invariant I3) and every jump target still lands on a `HALT`. (3) Write the remaining bytes as lowercase hex with no separators. An empty program is the empty string.

**`canonical_promise`** is every clause turned into one line, `keyword expression`, where:

- the keyword is lowercase and the label is dropped;
- the expression is its token sequence, with integer literals written in decimal and every token separated by exactly one space (so `inp<=0xFE` becomes `inp <= 254`, and unary minus reads `- 1`);
- parentheses are kept as written. The seal does not simplify expressions. Two predicates that mean the same but are written differently have different seals;
- `halts` is the single word `halts`.

The lines are sorted by byte value, de-duplicated, and joined with `\n` (no newline after the last line; the formula above adds it). The hash input is therefore the prefix line, the program line, and one line per clause, each ending in `\n`, encoded as ASCII. Reordering clauses, relabelling them, changing whitespace or hex-versus-decimal literals does not change the seal. Any change to a canonical program byte, a clause or an assumption does.

**Seal vectors.** These are produced by following the rules above and must be reproduced by `uvm_v0_6.py` and by the second oracle (section 17):

| Name | Source of the pair | Canonical program | Canonical promise lines | Fingerprint |
|---|---|---|---|---|
| `seal_countdown` | the program of 11.2 (`15a091554160`) with its four clauses | `15a0915541` | `always acc <= 5`, `emit out >= 1 and out <= 5`, `halts`, `reaches pc == 5` | `93645510bfc652bd14dc751721eda4a51662c35e36fc84d4f1b9597d075b3f48` |
| `seal_assume` | `b021a060` with `assume inp <= 254` and `emit out != 0` | `b021a0` | `assume inp <= 254`, `emit out != 0` | `641fe7a425fecf1492e32ab1939a3d06f17c03824b890326cd7705e8851725b4` |
| `seal_assume_rewritten` | `.byte 0xBF`, `ADD 1`, `OUT`, `.byte 0x6F` with `;@ Z: EMIT out!=0`, `;@ A: Assume inp<=0xFE` and `;@ Y: emit  out != 0` | `b021a0` | the same two lines as `seal_assume` | `641fe7a425fecf1492e32ab1939a3d06f17c03824b890326cd7705e8851725b4` (**equal** to the row above) |
| `seal_empty` | an empty program with `halts` (a lone `HALT` gives the same) | (empty) | `halts` | `73143c3d37b2f98e8e744edebbe8dfedda7de5609eca058e0bd6d5415dad2695` |

A fifth check, not a vector: changing `254` to `255` in `seal_assume` gives `373a43033020a309f54540e459283eb8b69a67a0db8cf9605708c2d292ac1838`, a different seal.

**The seal file** (`seal_version` 1) is JSON with exactly these keys. The byte layout is not part of the fingerprint, and one verifier always writes byte-identical files for the same pair: a seal holds **no timestamp, path or host name**. The layout below is illustrative.

```
{
  "assumed": [[0, 255]],
  "budget": {
    "max_bytes": 268435456,
    "max_edges": 500000,
    "max_states": 600000,
    "timeout_s": 60
  },
  "clauses": [
    {
      "canonical": "halts",
      "label": "stops",
      "status": "HOLDS"
    },
    {
      "canonical": "emit out >= 1 and out <= 5",
      "label": "small",
      "status": "HOLDS"
    },
    {
      "canonical": "always acc <= 5",
      "label": "bounded",
      "status": "HOLDS"
    },
    {
      "canonical": "reaches pc == 5",
      "label": "finishes",
      "status": "HOLDS"
    }
  ],
  "complete": true,
  "fingerprint": "93645510bfc652bd14dc751721eda4a51662c35e36fc84d4f1b9597d075b3f48",
  "profile": {
    "acc": [0, 5],
    "emitted": [1, 2, 3, 4, 5],
    "executed_pcs": [0, 1, 2, 3, 4, 5],
    "mem": [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0]],
    "pc": [0, 5],
    "termination": "ALWAYS_HALTS"
  },
  "program_hex": "15a0915541",
  "promise": ["always acc <= 5", "emit out >= 1 and out <= 5", "halts", "reaches pc == 5"],
  "seal_version": 1,
  "states": 22,
  "transitions": 21,
  "verdict": "BONDED",
  "verifier": {
    "name": "uvm",
    "version": "0.6"
  },
  "warnings": []
}
```

- `program_hex` and `promise` repeat the two canonical strings, and the reader checks that they hash to `fingerprint` (a mismatch inside the file is `E_SEAL_SCHEMA`).
- `assumed` is the set A as a list of `[low, high]` ranges.
- `profile` is the profile of 11.8; `mem` has 16 `[low, high]` pairs.
- A seal is read only by the strict reader of section 15.6. Unknown keys, wrong types, duplicate keys, a `seal_version` other than 1 and anything beyond the limits are errors. A new field needs a new `seal_version`.

**`check-seal`** never trusts what the seal says about itself. It reads the seal, recomputes the fingerprint from the current source, and re-runs the bond from scratch:

| Outcome | Meaning | Exit |
|---|---|---|
| `VALID` | The seal is well-formed, the recomputed fingerprint equals the recorded one, the re-run is BONDED, and (when verifier versions are equal) the state and transition counts match. A different verifier version is accepted and reported | 0 |
| `STALE` | The recomputed fingerprint differs from the recorded one: the source changed after sealing | 1 |
| `FAILED` | The fingerprint matches but the re-run is BROKEN, or the counts differ under the same verifier version | 1 |
| `UNPROVEN` | The re-run hit a limit. Raise a limit with a flag, up to its hard maximum | 3 |
| `INVALID` | The seal file is malformed (`E_SEAL_*`), or the source is not a valid pair | 2 |

A seal is a **fingerprint, not a signature**. It detects accidental drift and makes a claim reproducible. It does not stop anyone who edits both the source and the seal.

### 11.10 What a bond does not prove (read this before trusting one)

- **That the promise is the right promise.** A bond proves that the program keeps the words that were written, not the intent behind them.
- **Anything outside the machine**: sensors, power, people, the wider system.
- **Anything beyond the assumptions.** The assumed inputs are taken on faith.
- **Anything beyond the limits.** UNPROVEN is not a pass.
- **That the verifier has no bugs.** It is tested (sections 12, 13, 16, 17), not proved.
- **That the file is untouched.** The seal is not a signature.
- **That running the verifier is safe.** The tools are hardened and bounded, but they are not a sandbox (section 18).

### 11.11 Failure-mode register for bonding

| How a bond can lie | Guard in this design | Residual risk |
|---|---|---|
| The promise is too weak or vacuous | V1 to V4; the profile prints observed ranges | An author can still write a weak promise |
| The promise is not what was meant | Worked examples; the profile makes surprises visible | Human error. No tool can fix this |
| An assumption is too strong | Printed with the verdict and recorded in the seal; empty and unused assumptions are flagged; `run --require-bond` refuses inputs outside A | Human error |
| A budget stop is mistaken for proof | UNPROVEN is its own verdict with its own exit code and is never sealed | None while this rule holds |
| The checker has a bug | Replay and sampling on every bond; the independent recount (C2); the mutation check; the second oracle (section 17) | A bug shared by the code, the oracle and the reader of the prose could survive all of these |
| The ISA table is wrong and both Python and C copy it | The 24 conformance vectors were derived by hand, independently of the table; the spec-drift check; the second oracle is written without the table | An error that also fools the hand-derived vectors, or a misreading of the prose by both authors |
| One fingerprint, two meanings | Canonical forms; versioned prefix; the hash covers the program and the normalised promise; seal vectors reproduced by two implementations | SHA-256 collisions (negligible) |
| A predicate does not mean what the reader thinks (precedence, division) | Evaluation failure is an ERROR; the language is small, has a fixed grammar and never runs Python; precedence is stated in 11.2.2 | Misreading precedence. Use parentheses |
| A promise is hidden or ignored (look-alike characters, hidden text direction, a `;@` after code) | ASCII-only promise lines; bidirectional-control characters rejected in the whole file; `;@` after code is an error; the report prints the canonical promise | A human can still misread an ordinary comment |
| A hostile seal claims BONDED | `check-seal` ignores the recorded verdict and re-runs the bond; the reader is strict (15.6) | Someone with write access can reseal (see below) |
| One strand is edited and the other is not | Single file; `check-seal` recomputes everything | Someone edits both and reseals |

### 11.12 Bond invariants and the planned acceptance tests

These are the laws the v0.6 self-test must check, in the same style as section 10.

- **B1. Counterexamples are real.** Every BROKEN verdict carries inputs that replay on the real machine, stay inside A, and reach the failing state or emission.
- **B2. BONDED survives sampling.** For a BONDED pair, no input stream drawn from A violates any clause on the real machine.
- **B3. Assumption monotonicity.** If A1 is a subset of A2 and the pair is BONDED under A2, it is BONDED under A1.
- **B4. Clause independence.** A pair is BONDED if and only if every clause is BONDED on its own (alongside the same `assume` clauses). Vacuity warnings are excluded.
- **B5. Seal determinism and sensitivity.** The same pair always gives the same seal. Non-canonical program bytes, trailing `HALT` bytes, labels, clause order, duplicate clauses, whitespace and hex-versus-decimal literals do not change it. Any change to a canonical program byte, a clause or an assumption does. The four seal vectors hold.
- **B6. Renaming extends to pairs.** Renaming memory cells in the program and in every `m<k>` name of the promise (invariant S1) gives the same verdict, the same state and transition counts and correspondingly renamed profile ranges.
- **B7. Vacuity warnings are sound.** V1 raised implies the program never emits under A. V2 raised implies the predicate is true for every assignment. V3 raised implies no `IN` executes. V4 raised implies the initial state satisfies the clause.
- **B8. No proof without completeness.** A BONDED verdict implies the exploration was complete. A tiny budget never produces BONDED unless exploration finished.

**Planned test groups for section 11 (10):** hand-derived clause verdicts (the examples in 11.13), the 28 rejection vectors of 11.2.3, B1, B2, B3, B4, B5, B6, B7 and B8.

**Planned injected bugs for section 11 (4, added to the mutation check):** the bond ignores `assume`; a budget stop is reported as BONDED; the seal leaves the promise out of the hash; a BROKEN verdict is reported without being replayed.

### 11.13 Worked examples (all numbers measured on the v0.4 machine)

**A. A bonded pair.** The countdown in 11.2: `stops` HOLDS, `small` HOLDS, `bounded` HOLDS, `finishes` HOLDS. 22 states, 21 transitions. Profile: `acc` 0..5, `pc` 0..5, emitted 1..5. The observed ranges equal the promised bounds, so the promise is tight.

**B. A broken pair, then an assumption.** `IN; ADD 1; OUT; HALT` with `;@ emit out != 0` is BROKEN. The shortest counterexample is the single input 255, after 3 steps (255 plus 1 wraps to 0). Adding `;@ assume inp <= 254` makes it BONDED: 1,021 states, 1,020 transitions, emitted values 1..255. The report prints the assumption next to the verdict, because the proof holds only in that world.

**C. A vacuous promise.** `LOAD 3; HALT` with `;@ emit out == 99` HOLDS, with warning V1: the program never emits, so the clause proves nothing.

**D. When the budget stops a proof, and how an assumption fixes it.** `IN; STORE 0; IN; STORE 1; IN; STORE 2; OUT; HALT` with `;@ halts` is UNPROVEN at the default budget (three held bytes, section 8). Adding `;@ assume inp <= 7` makes it BONDED with 2,193 states and 2,192 transitions, emitted values 0..7.

**E. A hidden promise is refused.** `LOAD 1 ;@ halts` is `ERROR` (`E_PROMISE_PLACEMENT`, rejection vector 24), not a pair with an empty promise. The author meant a promise and wrote it where the assembler would swallow it.

### 11.14 Report format

`bond` prints text for people and, with `--json`, a JSON object (`"schema": "uvm-bond-report-1"`) for programs. The JSON has `verdict`, `exit_code`, `reason` (for UNPROVEN), `complete`, `states`, `transitions`, `budget`, `assumed`, `clauses` (label, canonical text, status, counterexample or witness, observed ranges), `warnings`, `profile`, `self_check` (replays done, `samples_requested`, `samples_done`, `disagreements`), `fingerprint`, `errors` (typed, section 15.7) and `timing`. `timing` is the only part that varies between runs and is never hashed. The text report for example A:

```
pair      countdown.asm   program 15a0915541   fingerprint 93645510bfc652bd14dc751721eda4a51662c35e36fc84d4f1b9597d075b3f48
assumed   inp in 0..255 (no assume clause)
verdict   BONDED   exploration complete: 22 states, 21 transitions
  stops      HOLDS
  small      HOLDS   observed out 1..5
  bounded    HOLDS   observed acc 0..5
  finishes   HOLDS   reached after 20 steps
self-check replays 0/0 ok, samples 200/200 ok
warnings  none
```

`finishes` is reached after 20 steps: `LOAD`, then four full passes of `OUT; SUB; JZ; JMP`, then the last `OUT; SUB; JZ`, which leaves `pc` at 5. The 21st step is the `HALT`, which matches the conformance vector `countdown` (21 steps).

## 12. Conformance and portability

A port is conformant only if it reproduces **every field of every vector**: status, step count, outputs, final `acc`, final `pc` and all memory cells.

<!-- BEGIN GENERATED: CONFORMANCE VECTORS -->
| Name | Program (hex) | Inputs | Fuel | Status | Steps | Output | acc | pc | Non-zero memory |
|---|---|---|---|---|---|---|---|---|---|
| `add` | `152130a060` | - | 1000 | HALTED | 5 | [6] | 6 | 4 | m0=6 |
| `countdown` | `15a091554160` | - | 1000 | HALTED | 21 | [5, 4, 3, 2, 1] | 0 | 5 | - |
| `wrap_sub` | `1091a060` | - | 1000 | HALTED | 4 | [255] | 255 | 3 | - |
| `memory` | `17337383a060` | - | 1000 | HALTED | 6 | [14] | 14 | 5 | m3=7 |
| `reserved_nop` | `c1f060` | - | 1000 | HALTED | 3 | - | 0 | 2 | - |
| `empty` | `(empty)` | - | 1000 | HALTED | 1 | - | 0 | 0 | - |
| `spin` | `40` | - | 100 | OUT_OF_FUEL | 100 | - | 0 | 0 | - |
| `input_eof` | `b0a060` | - | 1000 | HALTED | 3 | [0] | 0 | 2 | - |
| `input_wrap` | `b0a060` | [300] | 1000 | HALTED | 3 | [44] | 44 | 2 | - |
| `input_negative` | `b0a060` | [-1] | 1000 | HALTED | 3 | [255] | 255 | 2 | - |
| `input_sequence` | `b0a0b0a0b0a060` | [1, 2] | 1000 | HALTED | 7 | [1, 2, 0] | 0 | 6 | - |
| `halt_any_operand` | `6f` | - | 1000 | HALTED | 1 | - | 0 | 0 | - |
| `nop_operand_bits` | `0f` | - | 1000 | HALTED | 2 | - | 0 | 1 | - |
| `in_out_operand_bits` | `b9af60` | [7] | 1000 | HALTED | 3 | [7] | 7 | 2 | - |
| `fuel_exact` | `60` | - | 1 | HALTED | 1 | - | 0 | 0 | - |
| `fuel_zero` | `60` | - | 0 | OUT_OF_FUEL | 0 | - | 0 | 0 | - |
| `pc_wraps` | `110000000000000000000000000000a0` | - | 40 | OUT_OF_FUEL | 40 | [1, 1] | 1 | 8 | - |
| `jz_not_taken` | `1153a060` | - | 1000 | HALTED | 4 | [1] | 1 | 3 | - |
| `jz_taken` | `1053a060` | - | 1000 | HALTED | 3 | - | 0 | 3 | - |
| `add_wrap` | `109121a060` | - | 1000 | HALTED | 5 | [0] | 0 | 4 | - |
| `addm_wrap` | `1091301180a060` | - | 1000 | HALTED | 7 | [0] | 0 | 6 | m0=255 |
| `store_top_cell` | `193f7fa060` | - | 1000 | HALTED | 5 | [9] | 9 | 4 | m15=9 |
| `jmp_forward` | `426013a060` | - | 1000 | HALTED | 4 | [3] | 3 | 4 | - |
| `full_16_byte_halt` | `00000000000000000000000000000060` | - | 1000 | HALTED | 16 | - | 0 | 15 | - |
<!-- END GENERATED: CONFORMANCE VECTORS -->

- `python uvm_v0_6.py vectors` exports the same vectors as JSON (with all 16 memory cells spelled out) for ports in other languages.
- `python uvm_v0_6.py emit-c > uvm_ref.c` generates a complete C implementation **from the ISA table**, with a stdin/stdout harness.
- `python uvm_v0_6.py difftest` compiles it and compares it with the Python VM on every vector plus thousands of random programs, including inputs that are negative or larger than 255. `selftest` runs the same comparison when a C compiler is available and reports a skip otherwise.

## 13. Verification of the verifier

The self-test is built so that the tools check each other:

| Check | What it catches |
|---|---|
| 24 conformance vectors, with hand-derived expected values | Semantic drift in any instruction |
| Model checker vs brute-force simulation on random programs | Wrong verdicts, wrong dead-code or branch facts, wrong `can_halt` |
| Every `CAN_LOOP` witness is **replayed** on the real machine | A witness that does not actually loop |
| Every counterexample is **replayed**, and compared with simulation for shortest length | An invalid or non-minimal counterexample |
| Provenance perturbation test | A missing dependence in `explain` |
| Hand-derived dependence sets | Over-approximation in `explain` |
| Canonical form, assembler round trip | Encoding and tooling inconsistencies |
| Generated C port vs Python | Divergence between two implementations that share one ISA table |
| Spec-block drift check (ISA, vectors, limits, error codes) | This document going out of date |
| Invariants S1, S2 (rename and relocate a program, compare every field) | A machine or checker that depends on cell numbers or code position |
| Invariants I1 to I5 (rewrite what should not matter, compare) | Hidden dependence on dead code, padding, unread input or unwritten memory |
| Invariants R1 to R4 (fuel, parked halt, frame conditions) | A step function that leaks effects or a run that is not a clean prefix |
| Invariants C1, C2 (field consistency, independent recount from `step()`) | A checker whose parts disagree or whose counts drift from the machine |
| Cost-model units (hand-derived state counts) | A wrong claim about what makes analysis expensive |
| **New:** bond groups (10), invariants B1 to B8, rejection vectors, seal vectors | A bond that lies, a seal that means two things, a promise reader that accepts what it should refuse |
| **New:** limits table (one test per row), banned-construct lint | A limit that is not enforced, a use of `eval`, `exec`, `ast`, `pickle` or a shell |
| **New:** tool invariants T1 to T6 (section 16) | A traceback, a hang, unbounded memory, a surprise file write, nondeterministic output |
| **New:** six fuzz targets (section 16.3) | Inputs nobody thought of |
| **New:** differential tests D1 to D6 against the second oracle (section 17) | A mistake shared by the main code and the code generated from the same table |

**Planned test groups.** Counting every group in the self-test:

| Group | Count |
|---|---|
| Implemented in `uvm_v0_4.py` (machine, analysis, invariants, cost model) | 24 |
| Bonds: hand-derived verdicts, 28 rejection vectors, B1 to B8 | 10 |
| Limits table and banned-construct lint | 2 |
| Tool invariants T1 to T6 | 6 |
| Fuzz targets (one group each) | 6 |
| Differential tests against the oracle, D1 to D6 | 6 |
| **Total planned** | **54** |

`mutation_check.py` goes one step further: it injects deliberate bugs into copies of `uvm_v0_6.py`, one at a time, and reports whether the self-test notices each one. A passing test suite only means something if it can fail. Planned: **35 bugs** (23 existing, 4 for bonds from section 11.12, and 8 for the host side below). The report lists, for each bug, which test killed it.

| # | Host-side bug injected | Killed by |
|---|---|---|
| H-1 | The integer reader accepts `1_0` and non-ASCII digits | Rejection vectors 9 and 21; fuzz `expr` |
| H-2 | The expression depth limit is removed | Limits table; fuzz `expr` |
| H-3 | The file-size cap is removed (the whole file is read) | Limits table; fuzz `asm` |
| H-4 | The seal reader keeps the last of two duplicate keys | Fuzz `seal`; T2 |
| H-5 | Raw control characters from the input are echoed in error text | T2 (output hygiene) |
| H-6 | The wall-clock check is removed from the exploration loop | T3 with a tiny `--timeout` |
| H-7 | The stored-state cap is checked after insertion (off by one) | Limits table; T4 |
| H-8 | A `;@` after code is silently ignored | Rejection vector 24; fuzz `promise` |

One further criterion applies to the mutation check from v0.6 on: **the oracle differential (D1 and D2) alone must kill every mutant that changes machine semantics.** If a semantic mutant survives the oracle and is killed only by a test that uses the code under test, the oracle is not independent enough (section 17).

## 14. Usage

```
python uvm_v0_6.py selftest [--release] [--oracle-cases N]   # vectors + property tests + C differential test (+ oracle)
python uvm_v0_6.py demo                # guided tour of what the tools can prove
python uvm_v0_6.py run prog.asm        # run (IN prompts interactively; or --in 1 2 3)
python uvm_v0_6.py check prog.asm      # validator + exact termination analysis
python uvm_v0_6.py verify prog.asm --out "out != 0"      # prove a property over ALL inputs
python uvm_v0_6.py explain prog.asm --in 7               # which instructions caused each output
python uvm_v0_6.py dis prog.asm [--asm]                  # disassemble (--asm: re-assemblable)
python uvm_v0_6.py vectors             # conformance vectors as JSON
python uvm_v0_6.py isa [--json]        # the instruction table
python uvm_v0_6.py emit-c > uvm_ref.c  # generated C port
python uvm_v0_6.py difftest            # compile the C port and compare with Python
python uvm_v0_6.py spec-sync           # regenerate the generated blocks in this spec

# planned for v0.6 (sections 11, 15, 16)
python uvm_v0_6.py bond prog.asm [--max-edges N] [--max-states N] [--max-bytes N] [--timeout S] [--samples N] [--strict] [--json]
python uvm_v0_6.py seal prog.asm       # bond, and if BONDED write prog.asm.seal
python uvm_v0_6.py check-seal prog.asm # recompute the fingerprint and re-run the bond
python uvm_v0_6.py run prog.asm --require-bond   # refuse to run a pair that is not BONDED, or an input outside A
python uvm_v0_6.py fuzz [--target asm|promise|expr|seal|cli|specsync|all] [--cases N] [--seed S] [--save-crashes]
python uvm_v0_6.py limits [--json]     # print the limits table of section 15.4
```

`run`, `check`, `verify`, `explain` and `bond` accept `--json` for machine-readable output, so another program (or another AI) can consume results without parsing text. `--max-edges`, `--max-states`, `--max-bytes` and `--timeout` also apply to `check`, `verify` and `check-seal`. A flag can lower a limit and can raise it only up to the hard maximum in section 15.4. `selftest --release` fails if the oracle (`uvm_oracle.py`) is missing; without `--release` a missing oracle is reported as `oracle: SKIPPED`, never as a pass.

Exit codes are the same for every command (section 16.1).

## 15. Host-side hardening (new in v0.6)

The machine cannot be attacked by a program: it has no instruction that touches anything outside its own 16 bytes, 16 cells and input stream. The **host** (the Python that assembles, parses, analyses and reads seals) is different. It reads text that someone else wrote, and the riskiest parts are the predicate language and the `;@` parser. This section is the rulebook for the host side. Section 16 states what is promised and how it is tested.

### 15.1 Where untrusted data enters

| Door | What comes in | Where it is read |
|---|---|---|
| Assembly source | Text of a `.asm` file, including `;@` lines | Assembler (section 6), promise reader (11.2) |
| Predicate text | Clause expressions, and the `--always` and `--out` flags | Expression parser (11.2.2) |
| Seal file | JSON | Seal reader (15.6) |
| Command line and standard input | Flags, numbers, `--in` values, interactive `IN` values | Argument reader (15.6) |
| Spec file | This document, when `spec-sync` runs | Spec-sync reader (15.6) |

Everything that arrives through these doors is **data**. None of it is ever executed, evaluated as Python, passed to a shell, or used to build a file name other than the one named on the command line.

### 15.2 Rules

**W1. No dynamic code.** The host never calls `eval`, `exec`, `compile`, `__import__`, `pickle`, `marshal`, `shelve` or a YAML loader, never uses `shell=True`, `os.system` or `os.popen`, and never imports `ast` on the parsing path. Python's own parser is not used for predicates, even for "safe" subsets: it accepts a much larger language than 11.2.2, and it can itself fail with `RecursionError` or `MemoryError` on hostile nesting. A test scans the source of every module on the parsing path for these names and fails the self-test if any appears (the scan itself, being trusted test code, may use `ast`). The only sanctioned subprocess calls are the C compiler and the generated test binary in `difftest` (15.9).

**W2. Strict whitelist.** The tokenizer accepts a fixed list of ASCII characters and rejects everything else with a typed error that carries a line and column. There is no "skip what you do not understand".

**W3. Numbers are read by one function.** `int()` is never applied to text taken from a file or an argument, because `int("1_000")`, Unicode digits, surrounding spaces and long digit strings all behave surprisingly (and Python 3.11 and later refuse digit strings above a configurable length with an exception). One function, `parse_ascii_uint`, scans ASCII `0` to `9` (or `0x` hex digits) with a length limit, and is the only code that turns text into integers. A test scans for other uses.

**W4. Bounded recursion.** The expression parser is recursive descent over about a dozen grammar levels, with an explicit nesting counter that stops at depth 32 and reports `E_LIMIT_EXPR`. That is far below Python's default recursion limit, and the test suite runs with the default. The evaluator walks the finished tree with an explicit stack or the same bounded depth.

**W5. Bounded numbers.** Evaluation results are checked against the 2^64 bound after every operation (11.2.2). Literals are at most 65,535. Shifts only go right.

**W6. No backtracking pattern matching on untrusted text.** The parsing path does not use the `re` module. (Hand-written scanners are linear. Regular expressions with nested repetition can take exponential time.)

**W7. Files are read, not trusted.** A file is opened, checked with `fstat` to be a regular file (a directory, FIFO, socket or device is `E_IO`), and read for at most `limit + 1` bytes. The size reported by the file system is never believed. Standard input (`-`) has the same cap.

**W8. Text must be clean.** Source files are decoded as UTF-8 with errors **rejected** (`E_ENCODING`), never replaced and never decoded with the system locale. NUL and other control characters (apart from tab, line feed and carriage return) are rejected anywhere in the file. So are the bidirectional-control characters U+202A to U+202E and U+2066 to U+2069, because they let a comment *display* in a different order from its bytes, and a comment is exactly where a reader looks for a promise. CRLF and CR line ends are treated as line ends. A leading byte-order mark is `E_ENCODING`.

**W9. Errors do not echo raw input.** Any untrusted text placed in a message is first passed through one function that keeps printable ASCII, writes every other character as `\xNN` or `\uNNNN`, and cuts the result to 80 characters. A file cannot inject terminal escape sequences or log lines through an error message. All tool output is ASCII, so a terminal with an unusual locale cannot cause `UnicodeEncodeError`; JSON is written with `ensure_ascii`, sorted keys and `allow_nan=False`.

**W10. Same input, same output.** Output never depends on dictionary or set order, hash randomisation, the clock (except the `timing` field), the machine name or the working directory.

### 15.3 The tokenizer and parser

The tokenizer reads a promise or expression one character at a time from this whitelist and nothing else:

```
letters   a-z A-Z          (identifiers and keywords)
digits    0-9              (integers, and hex digits a-f A-F after 0x)
operators + - * // % & | ^ >> == != < <= > >=
grouping  ( )
space and tab
```

A character class outside this list, or an operator not in the table, is `E_PROMISE_SYNTAX` (or `E_PROMISE_CHARSET` for bytes beyond ASCII). Words are matched against the fixed keyword and name lists by exact comparison, not by pattern. The parser builds a tree of tuples. It does not produce Python source, a Python code object or a callable. The evaluator is a plain function over that tree, with the checks of W5.

### 15.4 Limits

Every limit has a default, a hard maximum that a flag cannot exceed, and a defined result when it is hit. Limits on the **input** produce a typed error. Limits on the **analysis** produce `UNPROVEN` with a reason code, never a pass.

<!-- BEGIN PLANNED-GENERATED: LIMITS TABLE -->
| Limit | Default | Hard maximum | When it is hit |
|---|---|---|---|
| Source file size | 65,536 bytes | 65,536 | `E_LIMIT_INPUT_SIZE` |
| Seal file size | 65,536 bytes | 65,536 | `E_LIMIT_INPUT_SIZE` |
| Spec file size (`spec-sync`) | 1,048,576 bytes | 1,048,576 | `E_LIMIT_INPUT_SIZE` |
| Standard input size | 65,536 bytes | 65,536 | `E_LIMIT_INPUT_SIZE` |
| Lines per source file | 2,000 | 2,000 | `E_LIMIT_LINES` |
| Line length | 512 characters | 512 | `E_LIMIT_LINE_LEN` |
| Promise clauses per file | 64 | 64 | `E_LIMIT_CLAUSES` |
| Clause length (after `;@`) | 200 characters | 200 | `E_LIMIT_EXPR` |
| Tokens per expression | 80 | 80 | `E_LIMIT_EXPR` |
| Expression nesting depth | 32 | 32 | `E_LIMIT_EXPR` |
| Integer literal in a predicate | 65,535 | 65,535 | `E_LIMIT_INT` |
| Digits in a `--in` value | 40 | 40 | `E_LIMIT_INT` |
| Values given with `--in` | 10,000 | 100,000 | `E_LIMIT_INPUT_SIZE` |
| `--fuel` | 1,000 | 1,000,000 | `E_LIMIT_FUEL` |
| Rendered output (text or JSON) | 1,048,576 bytes | 1,048,576 | Output is cut and marked `truncated`; the exit code is unchanged |
| Input values listed in a counterexample or witness | 4,096 | 4,096 | Listing is cut; `full_length` gives the true length; the replay uses the full path |
| Seal JSON nesting depth | 8 | 8 | `E_SEAL_SCHEMA` |
| Seal string length | 4,096 | 4,096 | `E_SEAL_SCHEMA` |
| Transitions explored (`--max-edges`) | 500,000 | 20,000,000 | `UNPROVEN`, reason `R_EDGES` |
| States stored (`--max-states`) | 600,000 | 5,000,000 | `UNPROVEN`, reason `R_STATES` |
| Accounted memory (`--max-bytes`) | 268,435,456 | 1,073,741,824 | `UNPROVEN`, reason `R_MEMORY` |
| Wall-clock time (`--timeout`) | 60 s | 3,600 s | `UNPROVEN`, reason `R_TIME` |
| Samples (`--samples`) | 200 | 10,000 | Above the maximum: `E_USAGE` |
| Total sampling steps | 2,000,000 | 2,000,000 | Sampling stops early and says so |
<!-- END PLANNED-GENERATED: LIMITS TABLE -->

A flag above its hard maximum is `E_USAGE`. A flag below it simply lowers the limit. `python uvm_v0_6.py limits --json` prints the table the code actually uses, and the self-test compares it with this one.

### 15.5 Accounting for the model checker

The 500,000-transition budget limits time but not memory: a program can reach many states with few transitions per state, and each stored state costs memory. v0.6 therefore bounds **stored states and memory directly**, and checks the bounds *before* a state is stored.

- **Compact states.** A state is stored as one 18-byte `bytes` value (`acc`, `pc`, `m0` to `m15`) in a hash set, with a parent index and the input value that led to it in two parallel arrays. The BFS queue holds indices, not copies.
- **Accounting.** Each stored state is charged **160 bytes** for the key, the set slot and the two parent entries. That constant is an upper bound for 64-bit CPython 3.8 to 3.12 and is **measured, not assumed**: a test builds a large graph, reads the peak resident set size of the process, and fails if the peak exceeds 2 x (accounted bytes) + 64 MiB.
- **Order of checks.** Before inserting a new state the explorer checks, in this order: wall-clock time (read every 1,024 transitions and before every 256-way `IN` expansion, using a monotonic clock), the transition budget, `stored_states + 1 > max_states`, then `(stored_states + 1) x 160 > max_bytes`. The first limit reached is the reason code. Because the check precedes the insertion, stored states never exceed the cap (mutation H-7 tests this).
- **Everything else is small by construction.** Violations kept are at most 3 per kind. `out_values` has at most 256 members, `executed_pcs` at most 16. The profile is 16 + 3 ranges. Vacuity check V2 evaluates at most 65,536 assignments and counts against the wall-clock limit.
- **If memory runs out anyway.** A `MemoryError` inside the explorer is caught, the structures are dropped, and the result is `UNPROVEN` with reason `R_MEMORY`. A `MemoryError` anywhere else is `E_LIMIT_MEMORY`. Neither is a traceback.
- **The time check is cooperative.** It runs inside the loops that can take time. It cannot interrupt a single long operation in the interpreter, which is why the bounds on integer size and input size exist. It is not a replacement for an OS time limit (section 18).

### 15.6 Strict readers

**Seal reader.** (1) Read at most 65,537 bytes; refuse more. (2) Decode as ASCII; refuse anything else. (3) Pre-scan the bracket depth, ignoring string contents, and refuse more than 8 levels *before* calling the JSON decoder, because CPython's decoder can raise `RecursionError` on deep nesting. (4) Decode with duplicate keys rejected, `NaN`, `Infinity` and floats rejected, and integers limited to 12 digits. (5) Validate against the exact schema of 11.9: exact key set, exact types (a boolean is not an integer), value ranges, string and list lengths. (6) Recompute the fingerprint from `program_hex` and `promise` and compare it with the recorded one. Any failure is `E_SEAL_SYNTAX`, `E_SEAL_SCHEMA` or `E_SEAL_VERSION`.

**Argument reader.** The command line is parsed by a parser whose error method is replaced so that it raises `E_USAGE` (with W9 applied to the echoed text) instead of printing Python's usage text and exiting. Numbers use `parse_ascii_uint` or its signed twin, never `type=int`. Unknown flags are errors. A repeated flag is an error.

**Spec-sync reader.** The file must be at most 1 MiB, valid UTF-8, and hold each `BEGIN` and `END` marker pair exactly once, in order, not nested. Anything else is `E_SPEC_MARKERS`. `spec-sync` rewrites only the text between marker lines. `--check` writes nothing.

### 15.7 Typed errors

Every failure of a tool is one of these. A message may name a line and column and a short, sanitised excerpt (W9). The set of codes is closed: a code that is not in this table is a test failure.

<!-- BEGIN PLANNED-GENERATED: ERROR CODES -->
| Code | Exit | Meaning |
|---|---|---|
| `E_USAGE` | 2 | Bad command line: unknown or repeated flag, bad number, value above a hard maximum |
| `E_IO` | 2 | A file cannot be read or written, or is not a regular file |
| `E_ENCODING` | 2 | Not valid UTF-8, a control or bidirectional-control character, a byte-order mark |
| `E_LIMIT_INPUT_SIZE` | 2 | A file, standard input or a list of values is larger than its limit |
| `E_LIMIT_LINES` | 2 | Too many lines |
| `E_LIMIT_LINE_LEN` | 2 | A line is too long |
| `E_LIMIT_CLAUSES` | 2 | More than 64 promise clauses |
| `E_LIMIT_EXPR` | 2 | A clause is too long, has too many tokens or nests too deeply |
| `E_LIMIT_INT` | 2 | An integer is too large |
| `E_LIMIT_FUEL` | 2 | `--fuel` above its hard maximum |
| `E_LIMIT_MEMORY` | 2 | Memory ran out outside the explorer |
| `E_ASM_SYNTAX` | 2 | Assembler: unknown mnemonic or malformed line |
| `E_ASM_LABEL` | 2 | Assembler: duplicate, undefined or mnemonic-named label, or a label used as a non-jump operand |
| `E_ASM_OPERAND` | 2 | Assembler: operand outside 0 to 15, or an operand on `NOP`, `HALT`, `OUT` or `IN` |
| `E_ASM_LENGTH` | 2 | Assembler: program longer than 16 bytes, or no padding byte to jump to |
| `E_PROMISE_PLACEMENT` | 2 | A `;@` comment after code on the same line |
| `E_PROMISE_SYNTAX` | 2 | Malformed clause or expression |
| `E_PROMISE_KEYWORD` | 2 | Unknown keyword |
| `E_PROMISE_NAME` | 2 | Unknown name, or a name the keyword does not allow |
| `E_PROMISE_LABEL` | 2 | Duplicate label, or a label spelled like a keyword |
| `E_PROMISE_CHARSET` | 2 | A non-ASCII or control character on a promise line |
| `E_PROMISE_EMPTY` | 2 | No promise clause in the file |
| `E_PROMISE_EVAL` | 2 | A clause failed when evaluated (division by zero, negative shift, value above 2^64) |
| `E_PROMISE_ASSUME_EMPTY` | 2 | The `assume` clauses admit no value |
| `E_SEAL_SYNTAX` | 2 | The seal file is not valid JSON or is malformed at the byte level |
| `E_SEAL_SCHEMA` | 2 | The seal has the wrong keys, types, sizes, or is inconsistent with itself |
| `E_SEAL_VERSION` | 2 | `seal_version` is not 1 |
| `E_SPEC_MARKERS` | 2 | The spec file's generated-block markers are missing, repeated or nested |
| `E_INPUT_OUTSIDE_ASSUMPTION` | 2 | `run --require-bond` was given an input outside A |
| `E_DISAGREE` | 2 | The checker disagreed with the real machine (replay or sampling). This is a bug report, not a verdict |
| `E_INTERNAL` | 70 | A bug in the tool: an unexpected exception was caught at the top level |
<!-- END PLANNED-GENERATED: ERROR CODES -->

An error is printed as `uvm: error CODE file:line:col: message` on standard error, or, with `--json`, as `{"error": {"code": ..., "message": ..., "line": ..., "col": ...}}` on standard output. For a `bond`, errors are listed in the report's `errors` array and the verdict is `ERROR`.

### 15.8 The last-resort handler

The program's entry point wraps everything. It turns `KeyboardInterrupt` into exit 130, `MemoryError` into `E_LIMIT_MEMORY`, `BrokenPipeError` into a quiet exit, and any other exception into `E_INTERNAL` (exit 70) with a one-line message that asks for a bug report. The traceback is printed only when the environment variable `UVM_DEBUG=1` is set, and then only to standard error. `E_INTERNAL` exists so that a bug in the tool is still a typed error; it is **never acceptable in a test run**. The fuzz harness and the self-test fail on a single one.

### 15.9 Files the tools write

| Command | Writes | How |
|---|---|---|
| `seal` | `<source>.seal` | A temporary file in the same directory, then an atomic rename. Refused (`E_IO`) if the target exists and is a symbolic link or not a regular file |
| `spec-sync` | The spec file | Only between the marker lines, by the same temporary-file-and-rename method. `--check` writes nothing |
| `emit-c` | Standard output | Nothing on disk |
| `difftest` | A private temporary directory | Created with a random name, removed afterwards. The C compiler and the generated binary are run with a fixed argument list (no shell) and a 60-second time-out. **This runs code that was generated and compiled on your machine**: it is a development command and belongs in a sandbox (section 18) |
| `fuzz` | `./fuzz-crashes/` | Only with `--save-crashes` |
| Everything else | Nothing | |

## 16. Tool totality and fuzzing (new in v0.6)

Section 5.1 says the machine cannot crash. This section makes the equivalent promise for everything around it, says exactly what it means, and describes how it is tested.

### 16.1 Exit codes

One table for every command:

| Exit | Meaning |
|---|---|
| 0 | Success: the command did its job, or the result is BONDED, `VALID`, `ALWAYS_HALTS` or a property proved |
| 1 | A negative result: BROKEN, a property violated, an ERROR-level validator finding, `STALE` or `FAILED` |
| 2 | A typed error from section 15.7 (the verdict `ERROR`), except `E_INTERNAL` |
| 3 | `UNPROVEN` or `UNKNOWN`: a limit stopped the analysis. **Not a pass** |
| 70 | `E_INTERNAL`: a bug in the tool, caught at the top level |
| 130 | Interrupted from the keyboard |

Earlier versions said only "non-zero". Scripts that treat 3 as success are wrong by definition; that is why it has its own number.

### 16.2 Tool invariants

The claim in section 5.2 is made precise as six invariants, in the style of section 10. Each is tested on the hand-written corpus of 16.3 and on every fuzz case.

- **T1. No traceback.** For every command and every input, the exit code is in {0, 1, 2, 3} (never 70 in a test), and neither standard output nor standard error contains a Python traceback.
- **T2. Typed.** Every failure is a typed error whose code is in the registry (15.7) and whose exit code matches the registry. Output is ASCII only, contains no raw control characters, and stays within the output limit.
- **T3. Bounded time.** With `--timeout T`, an exploring command ends within `T` plus a grace period (default 3 s on the test machine). A non-exploring command on a maximum-size input ends within 5 s.
- **T4. Bounded memory.** At default limits the peak resident set size of the process stays below 512 MiB, and below 2 x (accounted bytes) + 64 MiB at any other setting (15.5). Measured in a child process on systems that report it; on others the test says `skipped`, not `passed`.
- **T5. Deterministic.** Two runs on the same input and flags, in separate processes with different `PYTHONHASHSEED` values, give byte-identical output apart from the `timing` object.
- **T6. No surprise side effects.** After any command, the directory holds exactly the files that section 15.9 allows for that command, and the input files are unchanged.

### 16.3 The fuzz harness

`python uvm_v0_6.py fuzz` drives six targets. Each target feeds generated input to a real entry point and checks T1 to T6 plus the target's own correctness rule.

| Target | Entry point | Correctness rule beyond T1 to T6 |
|---|---|---|
| `asm` | The assembler, from text | Accepted: re-assembling `to_asm` gives identical bytes. Rejected: an `E_ASM_*` or `E_LIMIT_*` code |
| `promise` | The promise reader, from a whole source file | Accepted: canonical text is a fixed point (reading the canonical promise again gives the same canonical text). Rejected: the code the rejection vectors of 11.2.3 predict, where a vector applies |
| `expr` | The expression parser and evaluator | Accepted: the same value as the oracle's parser (D4) on sampled assignments, or both fail |
| `seal` | The seal reader, from bytes | Accepted: re-writing the seal gives a seal that reads back equal. Rejected: an `E_SEAL_*` or `E_LIMIT_*` code |
| `cli` | The whole command line, in-process, with a file system sandbox in a temporary directory | Every flag and every combination of flags ends in an exit code from 16.1 |
| `specsync` | The spec-sync marker reader | Accepted: a second sync changes nothing. Rejected: `E_SPEC_MARKERS` or `E_LIMIT_INPUT_SIZE` |

**Where inputs come from.**

1. **Grammar-based generation.** Valid programs, promises, expressions and seals made from the grammars of this document, then damaged by one random edit (delete, insert, swap, repeat).
2. **Mutation of the corpus.** Every example in this document: the 24 conformance programs, the 28 rejection vectors, the countdown pair, the four seal vectors, and a real seal file.
3. **A hand-written nasty list**, fixed in the test file and run first:
   - integers with 5, 40, 41 and 5,000 digits; `1_000`; `0x`; `0b1`; `-0`; Unicode digits (U+0663, U+00B2); full-width digits
   - parentheses nested 31, 32, 33 and 10,000 deep; 100,000 `not not not`; 79, 80 and 81 tokens
   - files of exactly 65,535, 65,536 and 65,537 bytes; a 10 MB file; a file with no newline; lines of 511, 512 and 513 characters
   - NUL bytes; lone CR; CRLF; a byte-order mark; invalid UTF-8; every bidirectional-control character; the escape character in a comment and in an error excerpt
   - 64, 65 and 10,000 clauses; duplicate labels differing only in case; `;@` inside a string-like comment; `;@` after code
   - a seal with duplicate keys, `NaN`, `1e999`, 1,000 nested arrays, a 100 KB string, a wrong `seal_version`, extra keys, `true` where a number belongs
   - a directory, a FIFO, a missing file, an unreadable file and a symbolic link given as the source or as the `.seal` target
   - `--fuel -1`, `--fuel 10**30` (written out), `--timeout 0`, `--timeout -5`, `--max-edges 0`, a repeated flag, an unknown flag, an empty argument, a 1 MB argument

**Tiers and reproducibility.** `selftest` runs 2,000 seeded cases per target (12,000 in all) within about a minute. `fuzz --cases N --seed S` runs the long tier, for example nightly. Every case is identified by seed and index, so a failure prints one line that reproduces it, and with `--save-crashes` the failing input is written to `./fuzz-crashes/`. A **pass** means zero `E_INTERNAL`, zero tracebacks, zero timeouts, zero unregistered codes, zero memory-cap breaches and zero correctness-rule failures. A run that stops early because of its own time limit reports the number of cases done and is not a pass.

### 16.4 The library contract

The public functions of `uvm_v0_6.py` follow the same rule as the command line. They either return a result or raise `UvmError`, a single exception class carrying a registry code, a message, and an optional line and column. They raise no other exception type for any input within the limits. `step` and `run` stay total, as in section 5.1, and accept any Python `int` as an input value; a value that is not an `int` (a `bool`, a `float`, a string, `None`) is `UvmError(E_USAGE)`. Only the command-line layer turns `UvmError` into text and an exit code.

## 17. The second oracle (new in v0.6)

### 17.1 Why a second oracle

Look at what the current checks share. The C port is **generated from the same instruction table** as the Python machine. The brute-force simulation used to test the model checker runs on the same `run`. Replay uses the same machine. The invariants compare the code with itself. Against a wrong reading of the prose, only the 24 hand-derived conformance vectors stand, and 24 vectors cannot cover 132 behaviours times every operand and input. If the code's author misunderstood a sentence of this document, every other check can pass anyway. This is the "common-mode" risk named in 11.11.

A **second oracle** is a second implementation, written separately from the prose of this document, that is used only to cross-check the first. When two independent readings agree on thousands of cases, a shared mistake becomes much less likely. It is not a proof, and section 17.6 says what it does not cover.

### 17.2 What it is

`uvm_oracle.py`: standard library only, under about 500 lines, readable before fast. It contains five things: a machine, a brute-force explorer, an expression parser and evaluator, a bond decider, and the seal canonicaliser with the SplitMix64 generator. It is used only by tests. The command line never imports it.

### 17.3 Independence rules

- **O1. Prose only.** It is written from this document: sections 2 to 4 (the rendered instruction table counts as prose), 8, 11, 11.2.2 and 11.9. It is not written from the code.
- **O2. A different author.** The author has not read `uvm_v0_4.py`, `uvm_v0_6.py`, the C generator or the code's instruction table. This means a different person, or a different AI session that has not been given those files. The oracle's header records who wrote it and what they could see (`provenance:` lines). The tools cannot check this. It is a disclosure, and it is the weakest link: two sessions of the same kind of AI can make the same mistake.
- **O3. No shared imports.** The oracle imports only standard-library modules from a short allowed list, and nothing named `uvm_*`. A test checks this.
- **O4. Different on purpose.** The oracle keeps a state as a list of integers (not a packed value); decodes with `//` and `%` (not shifts and masks); chooses the instruction by an `if` chain on numbers typed from the prose (not a table); detects cycles by depth-first colouring with an explicit stack (not the main code's method); and parses expressions with precedence climbing (not recursive descent).
- **O5. Typed by hand.** It never reads this document's generated blocks as data. Its constants and vectors are typed by its author.
- **O6. Small instances only.** Differential runs use programs whose exploration stays under 20,000 states. Speed does not matter.
- **O7. Disagreements go to the prose.** When the two disagree, nobody edits the oracle to match the code, or the reverse. Re-read the prose. If it is clear, fix the one that is wrong. If it is ambiguous, **fix this document first**, add a conformance vector or rejection vector for the case, and then fix the code or the oracle. Each disagreement and its resolution is logged in `ORACLE_LOG.md`.

### 17.4 Differential tests

| Id | What is compared | Cases | Must agree on |
|---|---|---|---|
| D1 | Machine runs on random programs of 0 to 16 bytes (reserved opcodes and non-canonical bytes included), random inputs (negative, above 255, around 10^30) and random fuel 0 to 200 | `--oracle-cases`, default 20,000 | Status, steps, outputs, final `acc`, `pc` and all 16 cells |
| D2 | Exhaustive small programs: all 256 one-byte and all 65,536 two-byte programs, each with inputs `[]`, `[5]`, `[255, 1]`, `[-1]` and fuel 20 | 263,168 runs (65,792 programs x 4 input lists) | The same fields as D1 |
| D3 | The exact analysis on random programs that fit under 20,000 states | `--oracle-cases` | Verdict, `can_halt`, executed addresses, `JZ` branch facts, `OUT` values, and the number of states and transitions (section 10, C2) |
| D4 | The predicate language: random and damaged expressions, then random and boundary assignments | `--oracle-cases` | Acceptance versus rejection, the error family where 11.2.3 fixes one, and the value of every accepted expression (or both fail) |
| D5 | Bonds: random small programs with random clauses | `--oracle-cases` | The state of each clause, the pair verdict, the set A, the **length** of the shortest counterexample, the profile ranges and the warnings V1 to V4. Each side replays the other's counterexample on its own machine |
| D6 | Seals: the four seal vectors, then random pairs | `--oracle-cases` | Canonical program, canonical promise, fingerprint, and the first 1,000 outputs of the SplitMix64 generator for random seeds |

D2 is exhaustive over its domain, so for those programs it checks equality, not a sample.

### 17.5 How it is used

`selftest` runs D1 to D6 when `uvm_oracle.py` is present and prints `oracle: ok`, `oracle: FAILED` or `oracle: SKIPPED`. A missing oracle is never a pass. `selftest --release` fails when the oracle is missing. The mutation check (section 13) must show that D1 and D2 alone kill every mutant that changes machine semantics. If one survives, the oracle is not testing what it should.

### 17.6 What the oracle does not cover

- A **misreading shared by both authors**, because both read the same prose. O2 reduces this and cannot remove it.
- A mistake in this document itself. The oracle can show that the prose is ambiguous. It cannot show that the prose says the wrong thing.
- Host hardening, time and memory (sections 15 and 16). These are covered by the fuzz harness, not by the oracle, apart from the D4 acceptance comparison.
- Bugs in Python, in the C compiler or in `hashlib`.

A hand-written (not generated) C port, or an oracle in another language, would add a further independent reading. It is on the roadmap.

## 18. Threat model (new in v0.6)

*This section is written to be read on its own. A copy may be kept as `THREAT_MODEL.md`; if it exists, the self-test checks that it equals this section.*

### 18.1 In one paragraph

This is a small research and teaching tool. It checks tiny programs for properties over every possible input, and it checks its own work in several ways. The **virtual machine** is safe by construction: a program running on it cannot touch files, the network or anything else on your computer. The **tools** that read your files are written to refuse bad input with a clear error, to stay within fixed limits, and never to run what they read. But they are Python programs running with your privileges, and their limits are checked from inside the process. **If you run files you did not write, run the tools inside an operating-system sandbox.** The rest of this page says what that means.

### 18.2 What it protects, and from whom

- **Trusted:** the Python interpreter and standard library, the operating system, and the code of this project as you reviewed it.
- **Untrusted:** assembly files (including `;@` promises), seal files, command-line arguments, standard input, and any spec file given to `spec-sync`. Whoever wrote them may be hostile, careless or simply wrong.
- **The asset:** your machine and its resources, and the meaning of a verdict (a BONDED result should mean what it says).

### 18.3 What the project guarantees

| # | Guarantee | How it is backed |
|---|---|---|
| G1 | **A program on the VM cannot escape or crash it.** It can read only its own 16 bytes, 16 cells and input values, and write only its own cells and output values. It always ends in `HALTED` or `OUT_OF_FUEL`. | Section 5.1; tested on every self-test run |
| G2 | **A verdict means what section 11.5 says.** BONDED means the exploration finished, every clause held for every input in A, and the self-check found no disagreement. BROKEN comes with a counterexample that was replayed on the real machine. UNPROVEN is never a pass. | Sections 8, 11; invariants B1 to B8 |
| G3 | **Tools return a verdict or a typed error, never a traceback.** | Section 16; invariants T1 and T2; fuzzing |
| G4 | **Input is never executed.** No `eval`, `exec`, `ast`, `pickle` or shell on anything read from a file or argument. Predicates are read by a fixed grammar. | Rule W1, W2; the banned-construct scan |
| G5 | **Input has limits.** File size, lines, expression length and depth, integer size and output length are bounded. Analysis is bounded in transitions, stored states, accounted memory and wall-clock time. | Section 15.4, 15.5; invariants T3, T4 |
| G6 | **Writes are limited to what is documented.** At most the `.seal` file, the spec file between its markers, and a temporary directory for `difftest`. No network access and no telemetry. | Section 15.9; invariant T6 |
| G7 | **A seal is reproducible.** Anyone can recompute its fingerprint from the source and re-run the bond. | Section 11.9; seal vectors; second oracle |

### 18.4 What it does not guarantee

| # | Not guaranteed | What to do about it |
|---|---|---|
| N1 | **It is not a sandbox.** The tools run as an ordinary Python process with your user's rights. A bug in this code, or in the Python interpreter or its libraries, is outside every claim above. | Run untrusted input in an OS-level sandbox (18.6) |
| N2 | **The limits are cooperative.** Time and memory are checked by the tool, inside its own loops. They are accounted, not enforced by the kernel. A single long operation inside the interpreter, an unusual platform, or a bug could exceed them. | Set limits in the OS as well (18.6) |
| N3 | **Denial of service is bounded, not prevented.** A hostile file can still use the whole configured time (60 s by default) and a few hundred megabytes. | In a service, set smaller limits, run one process per job, and kill it on a deadline |
| N4 | **A seal is not a signature.** It carries no identity, no timestamp and no revocation. Anyone who can edit both the source and the seal can reseal. | Store seals where only trusted people can write, or sign them yourself outside this project |
| N5 | **A bond proves the promise that was written, not the promise that was meant.** Assumptions are taken on faith. | Read the printed assumed set and the profile before trusting a seal (11.10) |
| N6 | **The verifier can still be wrong.** It is tested heavily and cross-checked against a second implementation, not proved. A mistake shared by both authors could survive. | Treat BONDED as strong evidence, not as a certificate. Keep the oracle and the mutation check running |
| N7 | **People can still be misled.** Ordinary comments can be written to look like something else, and the tools cannot stop a human from misreading them. The tools do refuse hidden text direction, non-ASCII promise lines and promises placed where they would be ignored. | Read the canonical promise that the report prints, not the comment text |
| N8 | **Output is data.** Text output is sanitised and JSON is escaped, but a program that consumes the output must still treat every field as untrusted. | Parse `--json`; never pass output to a shell or an `eval` |
| N9 | **`difftest` and `emit-c` involve compiled code.** `difftest` compiles generated C and runs it. | Treat it as running software you built: sandbox it, or skip it |
| N10 | **Supply chain and platform.** The Python install, the C compiler, a forked copy of this code and the machine it runs on are not covered. Side channels such as timing are not considered. | Pin the Python version, review your fork, check file hashes |

### 18.5 Attack scenarios

| Scenario | What an attacker tries | Defence | Residual risk |
|---|---|---|---|
| Hostile `.asm` file | Crash or hang the assembler with huge or odd input | Limits, whitelist, typed errors, fuzzing (15, 16) | Time and memory up to the configured limits |
| Hostile predicate | Run code through the expression language, or exhaust recursion or memory | No `eval`, no `ast`, fixed grammar, depth 32, bounded integers (W1 to W5) | A bug in the parser. Fuzzed and compared with the oracle, not proved |
| Hostile seal | Claim BONDED without proof, or crash the reader | `check-seal` ignores the recorded verdict and re-runs; strict reader (15.6) | A forged seal that matches a genuinely bonded pair is simply a valid seal |
| Forged seal | Edit the source and the seal together | None. A seal is not a signature (N4) | Full |
| Hidden or ignored promise | Make a weak promise look strong, using look-alike characters, hidden text direction, or a `;@` after code | ASCII-only promise lines, bidirectional controls rejected, placement rule, canonical promise printed (11.2.1, W8) | A human can still misread an ordinary comment |
| Terminal or log injection | Put escape codes or fake log lines in a file so they appear in an error | Untrusted text is escaped and cut before printing (W9) | None known |
| File-system tricks | Make `seal` overwrite another file through a symbolic link or a race | Refuse links and non-regular targets; write a temporary file and rename (15.9) | Races on a hostile shared directory. Do not seal in a directory others can write |
| Resource exhaustion by a legitimate-looking program | A program with a huge reachable state space | Limits give `UNPROVEN`, never a pass; `assume` clauses narrow the space | Time and memory up to the limits |
| Tampered spec | Change a generated table so code and spec appear to agree | `spec-sync --check`; hand-derived vectors; second oracle | An attacker who edits spec, code and tests together |

### 18.6 Run it in an OS-level sandbox

If the input is not yours, do not rely on the tool's own limits alone. The simple rule: **give the process no network, no write access except one scratch directory, a memory cap, a CPU limit and a deadline, and run it as an unprivileged user.** Examples (adapt the details to your system; they show the idea, not a tested recipe):

```
# In a container: no network, read-only files, capped memory and processes
docker run --rm --network none --read-only --cap-drop ALL \
  --security-opt no-new-privileges --pids-limit 64 \
  --memory 512m --cpus 1 --user 65534:65534 \
  -v "$PWD/work":/work:ro \
  python:3.12-slim python /work/uvm_v0_6.py bond /work/prog.asm --timeout 20 --json

# On Linux without a container: kernel-enforced CPU and memory limits and a deadline
timeout 90 prlimit --cpu=60 --as=1073741824 python3 uvm_v0_6.py bond prog.asm
```

- `seal` writes a file next to the source, so for `seal` mount that one directory read-write and nothing else.
- Use one process per job. Do not reuse a process for different people's files.
- Keep secrets out of the environment and out of the working directory.
- Pin the Python version and check the hashes of the files you run.
- Do not run as root.
- If you operate this as a service, set the tool's own limits **lower** than the sandbox's, so that the polite stop (`UNPROVEN`, `R_TIME`) happens before the hard kill.

### 18.7 Reporting a problem

State a contact for security reports in `SECURITY.md` (the maintainer fills this in; this document does not name one). A report should include the input, the command, the exit code and the output. A tool that ends with a traceback or exit 70 is a bug and a valid report.

## 19. Known limits

- 16-byte programs, 16 memory cells, 8-bit values.
- An `assume` constrains one input value at a time. It cannot relate inputs to each other (for example "the second input is larger than the first").
- Promises talk about single states and single emissions. They cannot yet say anything about the order of outputs or about "within N steps".
- A bond is only as meaningful as its promise: see section 11.10.
- Exhaustive analysis grows with the number of independent bytes held in `acc` and memory at once (up to 256 states per held byte, multiplying). Reading many inputs without keeping them is cheap; keeping three or more alive at once exceeds the default budget unless an `assume` narrows the inputs.
- The older `verify --always` and `--out` flags still consider all 256 input values. Input constraints exist only as `assume` clauses in a `;@` pair (section 11.4). (v0.5 listed this limit without saying so.)
- A `CAN_LOOP` witness is a valid witness, not necessarily the shortest one.
- `explain` reports data dependence; control dependence is listed separately as decisions rather than merged in.
- The predicate language is deliberately small (11.2.2), and a seal does not simplify expressions: two predicates that mean the same thing but are written differently have different seals.
- **Host limits are accounted, not enforced by the kernel** (15.5, 18.4 N2). The 160-byte-per-state figure is an upper bound that the code step must measure.
- **The second oracle reduces common-mode risk but cannot remove it** (17.6). Its independence rests on how it was written, which the tools cannot check.
- **The tools are not a sandbox** (section 18).

## 20. Roadmap

Each item builds on machinery that already exists in v0.4 or is specified in this document.

- **Implement v0.6** (the next step, and the next code). Build order, chosen because each layer is used by the next:
  1. The host layer of section 15: `UvmError`, the registry, the limits table, the file and argument readers, the tokenizer and expression parser, and the banned-construct scan. Nothing else may read untrusted text before this exists.
  2. Section 11: the promise reader, `bond`, the self-check, vacuity checks, profile, `seal`, `check-seal` and `run --require-bond`, with the 28 rejection vectors and 4 seal vectors as tests.
  3. The tool invariants T1 to T6 and the six fuzz targets of section 16.
  4. The second oracle of section 17, written by a different author **before** that author reads step 1 to 3, then the differential tests D1 to D6.
  5. The mutation check: the 35 bugs of section 13, and the criterion that D1 and D2 kill every semantic mutant.
  6. `spec-sync` for the limits and error blocks, and the optional `THREAT_MODEL.md` equality check.
- **A hand-written C port** (not generated), as a third independent reading of the prose, to sit beside the oracle.
- **Composition of bonds.** Let one sealed pair's `emit` promise become the `assume` of the next pair, so that sealed parts can be assembled into bigger programs. This needs modules and a call stack, and it is the route from "a proved toy" to "build anything from proved parts".
- **Temporal promises.** Output ordering ("outputs never decrease") and bounded response ("halts within N steps").
- **Cheaper certificates.** Store an inductive invariant in the seal so that re-checking a pair does not need a full re-exploration.
- **Signed seals.** Add identity and authenticity to the fingerprint (N4).
- **SUBLEQ core with proved macros.** Define a one-instruction universal core and express every ISA opcode as a macro over it, then *prove* each expansion equivalent to the opcode by exhaustive check over every `acc`, memory value and operand. The trusted base shrinks to one instruction.
- **Abstraction beyond `assume`.** What remains is abstraction that avoids the growth per held byte, so that programs holding many unconstrained bytes become tractable.
- **Program equivalence.** Decide whether two programs behave identically on every input, using a product of two explored state graphs.
- **Synthesis.** Search for the shortest program that meets an input/output specification, using the C port for speed and the model checker to verify each candidate.
- **Memory-renaming normal form.** Invariant S1 says cell numbers are only labels, so renumbering cells by first use gives a canonical form that makes more programs compare equal. This is the natural first step for program equivalence, and a way to make seals equal for renamed programs.
- **Unwritten and write-only cell lint.** Invariant I5 lets the validator warn when `LDM` or `ADDM` reads a cell that nothing writes (always 0), and when a `STORE` is never read.
- **Structured control flow** (v0.2 option A) in place of raw jumps, then widen to 16-bit instructions, a call stack and a flags register.
