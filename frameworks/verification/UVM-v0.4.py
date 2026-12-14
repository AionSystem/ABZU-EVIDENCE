#!/usr/bin/env python3
"""Universal Bytecode VM v0.4

Design goals
  * TOTAL semantics: every byte string (<= 16 bytes) is a valid program and
    every machine state has exactly one successor. run() never raises.
  * PURE step function: step(state, program, inp) -> (state, output).
    Input is an explicit argument, never hidden inside an iterator.
  * ONE SOURCE OF TRUTH: the ISA table below drives the assembler, the
    disassembler, the validator, the generated spec tables, the generated C
    port and the exported conformance vectors. Nothing is maintained twice.
  * PROOF, NOT SAMPLING: the machine is small enough to explore EXHAUSTIVELY
    over ALL possible inputs. model_check() decides termination, finds the
    shortest counterexample to any stated property, and reports which code
    and which branches are dead given the DATA, not just the control flow.
  * CAUSAL EXPLANATION: explain() reports, for every output byte, exactly
    which executed instructions it depends on.
  * SELF-VERIFYING: the tools check each other (witness replay, perturbation
    tests, a second implementation in C, spec-vs-code drift detection).
  * INVARIANTS: symmetry, irrelevance, run-shape and checker-consistency laws
    (spec section 10) are stated and checked by the self-test.

Requires Python 3.8+, standard library only.
"""
import argparse
import ast
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, asdict

VERSION = "0.4"
PROG_SIZE = 16
MEM_SIZE = 16
HALT_BYTE = 0x60
SPEC_NAME = "universal_vm_spec_v0_4.md"


# ==========================================================================
# 1. The ISA table: the single source of truth
# ==========================================================================
@dataclass(frozen=True)
class Op:
    code: int        # 4-bit opcode
    name: str        # mnemonic
    operand: str     # "imm" (immediate), "addr" (memory), "target" (jump), "none"
    effect: str      # spec text (markdown)
    c: str           # the same semantics as a C statement, for the generated port


ISA = (
    Op(0x0, "NOP",   "none",   "nothing", ""),
    Op(0x1, "LOAD",  "imm",    "`acc = n`", "acc = arg;"),
    Op(0x2, "ADD",   "imm",    "`acc = (acc + n) mod 256`", "acc = (acc + arg) & 0xFF;"),
    Op(0x3, "STORE", "addr",   "`mem[a] = acc`", "mem[arg] = acc;"),
    Op(0x4, "JMP",   "target", "`pc = a`", "pc = arg;"),
    Op(0x5, "JZ",    "target", "`if acc == 0: pc = a`", "if (acc == 0) pc = arg;"),
    Op(0x6, "HALT",  "none",   "halt; `pc` stays on the HALT", "s->halted = 1; pc = cur;"),
    Op(0x7, "LDM",   "addr",   "`acc = mem[a]`", "acc = mem[arg];"),
    Op(0x8, "ADDM",  "addr",   "`acc = (acc + mem[a]) mod 256`", "acc = (acc + mem[arg]) & 0xFF;"),
    Op(0x9, "SUB",   "imm",    "`acc = (acc - n) mod 256`", "acc = (acc - arg + 256) & 0xFF;"),
    Op(0xA, "OUT",   "none",   "emit `acc`", "*out = acc; emitted = 1;"),
    Op(0xB, "IN",    "none",   "`acc = input mod 256` (the environment supplies `0` once input is exhausted)",
       "acc = ((inp % 256) + 256) % 256;"),
)

# Opcode numbers as plain names so step() reads like the spec.
NOP, LOAD, ADD, STORE, JMP, JZ, HALT, LDM, ADDM, SUB, OUT, IN = range(12)
assert [o.code for o in ISA] == list(range(12)), "ISA table must be dense and ordered"
assert [o.name for o in ISA] == [
    "NOP", "LOAD", "ADD", "STORE", "JMP", "JZ", "HALT", "LDM", "ADDM", "SUB", "OUT", "IN"
], "ISA table order must match the opcode constants"

OPCODES = {o.name: o.code for o in ISA}
NAMES = {o.code: o.name for o in ISA}
NO_OPERAND = frozenset(o.name for o in ISA if o.operand == "none")
JUMPS = frozenset(o.name for o in ISA if o.operand == "target")


def decode(byte):
    return byte >> 4, byte & 0xF


def is_canonical(byte):
    """Canonical = the shortest spelling of a behaviour: operand bits of
    NOP/HALT/OUT/IN are zero and reserved opcodes are not used."""
    op, arg = decode(byte)
    if op > IN:
        return False
    if NAMES[op] in NO_OPERAND:
        return arg == 0
    return True


def canonical_byte(byte):
    op, arg = decode(byte)
    if op > IN:
        return 0x00                      # reserved opcode: exactly a NOP
    if NAMES[op] in NO_OPERAND:
        return op << 4                   # operand bits are don't-care
    return byte


def canonicalize(program):
    """Rewrite a program into canonical form. Behaviour is identical (this is
    one of the properties the self-test checks)."""
    return bytes(canonical_byte(b) for b in program)


def instr_text(byte):
    op, arg = decode(byte)
    if op > IN:
        return f"RSV 0x{byte:02X}"
    name = NAMES[op]
    return name if name in NO_OPERAND else f"{name} {arg}"


def isa_markdown():
    """The instruction table exactly as it appears in the spec."""
    sym = {"imm": " n", "addr": " a", "target": " a", "none": ""}
    rows = ["| Bits | Mnemonic | Effect |", "|---|---|---|"]
    for o in ISA:
        rows.append(f"| `{o.code:04b}` | `{o.name}{sym[o.operand]}` | {o.effect} |")
    rows.append("| `1100`-`1111` | reserved | acts as `NOP` |")
    return "\n".join(rows)


# ==========================================================================
# 2. Assembler / disassembler (tooling: may raise on bad source; the VM may not)
# ==========================================================================
class AsmError(Exception):
    pass


_LABEL_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*")
_IDENT_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def assemble(source):
    """Assemble text to bytes.

    Syntax: one instruction per line, `label:` prefixes, `;` comments, jump
    targets by label or number, and `.byte 0xNN` for any raw byte (reserved
    opcodes, non-canonical encodings). A label placed after the last
    instruction resolves to the first padding byte (a HALT), which is valid
    while the program is shorter than 16 bytes.
    """
    items, labels = [], {}
    for lineno, raw in enumerate(source.splitlines(), 1):
        line = raw.split(";", 1)[0].strip()
        while True:
            m = _LABEL_RE.match(line)
            if not m:
                break
            name = m.group(1).upper()
            if name in OPCODES or name == "BYTE":
                raise AsmError(f"line {lineno}: label '{name}' collides with a mnemonic")
            if name in labels:
                raise AsmError(f"line {lineno}: duplicate label '{name}' "
                               f"(first defined on line {labels[name][1]})")
            labels[name] = (len(items), lineno)
            line = line[m.end():]
        if line:
            items.append((lineno, line.split()))
    if len(items) > PROG_SIZE:
        raise AsmError(f"program too long: {len(items)} > {PROG_SIZE}")

    out = bytearray()
    for lineno, parts in items:
        mnem = parts[0].upper()
        if mnem == ".BYTE":
            if len(parts) != 2:
                raise AsmError(f"line {lineno}: .byte needs one value")
            try:
                v = int(parts[1], 0)
            except ValueError:
                raise AsmError(f"line {lineno}: bad value '{parts[1]}'")
            if not 0 <= v <= 0xFF:
                raise AsmError(f"line {lineno}: .byte value {v} out of range 0-255")
            out.append(v)
            continue
        if mnem not in OPCODES:
            raise AsmError(f"line {lineno}: unknown mnemonic '{mnem}'")
        if mnem in NO_OPERAND:
            if len(parts) != 1:
                raise AsmError(f"line {lineno}: {mnem} takes no operand")
            operand = 0
        else:
            if len(parts) != 2:
                raise AsmError(f"line {lineno}: {mnem} needs one operand")
            tok = parts[1]
            if mnem in JUMPS and tok.upper() in labels:
                operand = labels[tok.upper()][0]
                if operand > 0xF:
                    raise AsmError(f"line {lineno}: label '{tok}' resolves to {operand}; "
                                   f"jump targets must be 0-15 (a full 16-byte program "
                                   f"has no padding byte to jump to)")
            else:
                try:
                    operand = int(tok, 0)
                except ValueError:
                    hint = ""
                    if _IDENT_RE.match(tok):
                        hint = (" (undefined label)" if mnem in JUMPS
                                else " (labels can only be used by JMP and JZ)")
                    raise AsmError(f"line {lineno}: bad operand '{tok}'{hint}")
                if not 0 <= operand <= 0xF:
                    raise AsmError(f"line {lineno}: operand {operand} out of range 0-15")
        out.append((OPCODES[mnem] << 4) | operand)
    return bytes(out)


def to_asm(program):
    """Disassemble to assembler source that assembles back to the same bytes.
    Reserved and non-canonical bytes become `.byte`, so the round trip is exact."""
    prog = bytes(program)
    targets = set()
    for b in prog:
        op, arg = decode(b)
        if op in (JMP, JZ) and arg < len(prog):
            targets.add(arg)
    lines = []
    for i, b in enumerate(prog):
        op, arg = decode(b)
        if not is_canonical(b):
            text = f".byte 0x{b:02X}"
        else:
            name = NAMES[op]
            if name in NO_OPERAND:
                text = name
            elif name in JUMPS and arg < len(prog):
                text = f"{name} L{arg}"
            else:
                text = f"{name} {arg}"
        lines.append((f"L{i}: " if i in targets else "") + text)
    return "\n".join(lines) + ("\n" if lines else "")


def disassemble(program):
    """Human-readable listing."""
    lines = []
    for i, b in enumerate(program):
        op, arg = decode(b)
        if op > IN:
            text = "RSV (acts as NOP)"
        elif NAMES[op] in NO_OPERAND:
            text = NAMES[op] + ("" if arg == 0 else f"  (operand bits {arg:04b} ignored)")
        else:
            text = f"{NAMES[op]} {arg}"
        lines.append(f"{i:2d}: {b:08b}  {text}")
    return "\n".join(lines)


# ==========================================================================
# 3. Formal semantics: a pure, total step function
# ==========================================================================
@dataclass(frozen=True)
class State:
    acc: int = 0
    pc: int = 0
    mem: tuple = (0,) * MEM_SIZE
    halted: bool = False


def load(program):
    """Loader precondition: len <= 16. Unused program bytes become HALT."""
    if len(program) > PROG_SIZE:
        raise ValueError(f"program exceeds {PROG_SIZE} bytes")
    return bytes(program) + bytes([HALT_BYTE]) * (PROG_SIZE - len(program))


def needs_input(s, prog):
    """True when the next transition is an IN, i.e. the caller must supply `inp`."""
    return (not s.halted) and (prog[s.pc] >> 4) == IN


def step(s, prog, inp=0):
    """One transition. `prog` must be a loaded (16-byte) program.

    PURE: the result depends only on (s, prog, inp). `inp` is the value an IN
    instruction would consume; it is ignored by every other instruction. The
    caller decides what exhausted input means (the spec says: 0).
    Returns (next_state, output_or_None). Defined for every state.
    """
    if s.halted:
        return s, None
    byte = prog[s.pc]
    op, arg = byte >> 4, byte & 0xF
    pc = (s.pc + 1) & 0xF
    acc, mem, halted, out = s.acc, s.mem, False, None

    if op == LOAD:
        acc = arg
    elif op == ADD:
        acc = (acc + arg) & 0xFF
    elif op == STORE:
        mem = mem[:arg] + (acc,) + mem[arg + 1:]
    elif op == JMP:
        pc = arg
    elif op == JZ:
        if acc == 0:
            pc = arg
    elif op == HALT:
        halted, pc = True, s.pc          # pc stays on the HALT (any 0x6X byte)
    elif op == LDM:
        acc = mem[arg]
    elif op == ADDM:
        acc = (acc + mem[arg]) & 0xFF
    elif op == SUB:
        acc = (acc - arg) & 0xFF
    elif op == OUT:
        out = acc
    elif op == IN:
        acc = inp & 0xFF                 # Python's & is a true mod 256, also for negatives
    # NOP (0x0) and the reserved opcodes 0xC-0xF change nothing but pc.
    return State(acc, pc, mem, halted), out


@dataclass
class Result:
    status: str      # "HALTED" or "OUT_OF_FUEL"
    state: State
    output: list
    steps: int       # instructions executed, INCLUDING the HALT that stops the run

    def to_dict(self):
        return {"status": self.status, "steps": self.steps, "output": list(self.output),
                "acc": self.state.acc, "pc": self.state.pc, "mem": list(self.state.mem)}


def run(program, inputs=(), fuel=10_000, input_fn=None, on_output=None):
    """Run with a fuel budget. Never raises for a program of valid length.

    Inputs are integers; each is reduced mod 256 when consumed, and exhausted
    input reads as 0. `input_fn`, if given, is called lazily, only when an IN
    is about to execute (this is what makes interactive use possible).
    fuel <= 0 executes nothing and reports OUT_OF_FUEL.
    """
    prog = load(program)
    it = iter(inputs)
    read = input_fn or (lambda: next(it, 0))
    s, out, steps = State(), [], 0
    while steps < fuel and not s.halted:
        v = read() if needs_input(s, prog) else 0
        s, o = step(s, prog, v)
        steps += 1
        if o is not None:
            out.append(o)
            if on_output:
                on_output(o)
    return Result("HALTED" if s.halted else "OUT_OF_FUEL", s, out, steps)


def _simulate(program, inputs, fuel):
    """Test helper: the full trail of states. Returns (states, [(steps_done, out)], [pcs executed])."""
    prog = load(program)
    it = iter(inputs)
    s = State()
    trail, outs, pcs = [s], [], []
    for _ in range(fuel):
        if s.halted:
            break
        v = next(it, 0) if needs_input(s, prog) else 0
        pcs.append(s.pc)
        s, o = step(s, prog, v)
        trail.append(s)
        if o is not None:
            outs.append((len(trail) - 1, o))
    return trail, outs, pcs


# ==========================================================================
# 4. Control-flow reachability
# ==========================================================================
def reachable(prog):
    """Control-flow reachability from pc=0 on a loaded program (data ignored)."""
    seen, todo = set(), [0]
    while todo:
        pc = todo.pop()
        if pc in seen:
            continue
        seen.add(pc)
        op, arg = prog[pc] >> 4, prog[pc] & 0xF
        if op == HALT:
            continue
        nxt = {(pc + 1) & 0xF}
        if op == JMP:
            nxt = {arg}
        elif op == JZ:
            nxt = {arg, (pc + 1) & 0xF}
        todo.extend(nxt)
    return seen


# ==========================================================================
# 5. Safe predicates for property checking
# ==========================================================================
class PredicateError(ValueError):
    pass


_OK_NODES = (
    ast.Expression, ast.BoolOp, ast.And, ast.Or, ast.UnaryOp, ast.Not, ast.USub, ast.Invert,
    ast.BinOp, ast.Add, ast.Sub, ast.Mult, ast.FloorDiv, ast.Mod, ast.BitAnd, ast.BitOr,
    ast.BitXor, ast.RShift, ast.Compare, ast.Eq, ast.NotEq, ast.Lt, ast.LtE, ast.Gt,
    ast.GtE, ast.Constant, ast.Name, ast.Load,
)
STATE_NAMES = ("acc", "pc") + tuple(f"m{i}" for i in range(MEM_SIZE))
OUT_NAMES = ("out", "pc")


def compile_predicate(expr, names):
    """Compile a tiny boolean expression language (comparisons, arithmetic,
    and/or/not over integers and the given variable names). Anything else is
    rejected before evaluation: no calls, attributes, shifts left or powers."""
    try:
        tree = ast.parse(expr.strip(), mode="eval")
    except SyntaxError as e:
        raise PredicateError(f"cannot parse '{expr}': {e.msg}")
    for node in ast.walk(tree):
        if not isinstance(node, _OK_NODES):
            raise PredicateError(f"'{expr}': {type(node).__name__} is not allowed")
        if isinstance(node, ast.Constant) and not isinstance(node.value, (int, bool)):
            raise PredicateError(f"'{expr}': only integer constants are allowed")
        if isinstance(node, ast.Name) and node.id not in names:
            raise PredicateError(f"'{expr}': unknown name '{node.id}' "
                                 f"(allowed: {', '.join(names)})")
    code = compile(tree, "<predicate>", "eval")

    def pred(env):
        try:
            return bool(eval(code, {"__builtins__": {}}, env))
        except (ZeroDivisionError, ValueError) as e:
            raise PredicateError(f"'{expr}': {e}")
    return pred


# ==========================================================================
# 6. Exact all-input model checking
# ==========================================================================
@dataclass
class Violation:
    kind: str          # "always" (state property) or "out" (emitted-value property)
    expr: str
    inputs: list       # input values consumed along the SHORTEST violating path
    steps: int         # instructions executed when the violation is observed
    pcs: list          # pc visited at each step along that path
    state: dict        # the violating state (for "out": the state that executes OUT)
    value: object = None


@dataclass
class ModelCheck:
    complete: bool       # True = every reachable state was explored (results are exact)
    verdict: str         # ALWAYS_HALTS | CAN_LOOP | UNKNOWN
    nodes: int
    edges: int
    can_halt: bool
    executed_pcs: list   # instructions that execute on some input (exact iff complete)
    branches: dict       # JZ pc -> {"taken": bool, "fell": bool}
    out_values: list     # every value OUT can emit (exact iff complete)
    loop: object         # None, or a witness: inputs that make the program run forever
    violations: list


def model_check(program, max_edges=500_000, always=None, out_always=None, max_violations=3):
    """Explore every state reachable under EVERY possible input stream.

    The machine state is (acc, pc, mem); `IN` branches 256 ways, once per value
    it can read (exhausted input is just the value 0, so it is covered). The
    reachable graph is finite, so this is a decision procedure, not a heuristic:

      ALWAYS_HALTS  every input stream halts (the reachable graph has no cycle)
      CAN_LOOP      some input stream runs forever; `loop` holds a witness
      UNKNOWN       the budget (`max_edges` transitions) ran out first

    A reported CAN_LOOP witness, violation or coverage fact is always real; the
    "never" facts (dead code, never-taken branch, can't halt) need `complete`.

    `always` is a predicate over (acc, pc, m0..m15) that must hold in every
    reachable state; `out_always` is a predicate over (out, pc) that must hold
    for every emitted value. Violations come with the shortest input sequence
    that triggers them (BFS order).
    """
    prog = load(program)
    p_always = compile_predicate(always, STATE_NAMES) if always else None
    p_out = compile_predicate(out_always, OUT_NAMES) if out_always else None

    init = State()
    ids = {init: 0}
    states = [init]
    parent = [(-1, None)]            # (parent id, input consumed on that edge or None)
    succ = []                        # successor ids of each EXPANDED node, in node order
    executed, taken, fell, outs = set(), set(), set(), set()
    violations = []
    can_halt = False
    edges = 0
    complete = True

    def path_to(node):
        chain = []
        while node != -1:
            chain.append(node)
            node = parent[node][0]
        chain.reverse()
        return chain

    def record(kind, expr, node, extra, value=None):
        if sum(1 for x in violations if x.kind == kind) >= max_violations:
            return                      # the cap applies per kind, so one kind cannot hide the other
        chain = path_to(node)
        st = states[node]
        violations.append(Violation(
            kind, expr,
            [parent[k][1] for k in chain[1:] if parent[k][1] is not None],
            len(chain) - 1 + extra,
            [states[k].pc for k in chain],
            {"acc": st.acc, "pc": st.pc, "mem": list(st.mem), "halted": st.halted},
            value))

    def state_env(s):
        env = {"acc": s.acc, "pc": s.pc}
        for i, m in enumerate(s.mem):
            env[f"m{i}"] = m
        return env

    if p_always and not p_always(state_env(init)):
        record("always", always, 0, 0)

    i = 0
    while i < len(states):
        s = states[i]
        executed.add(s.pc)
        if s.halted:
            can_halt = True
            succ.append(())
            i += 1
            continue
        op = prog[s.pc] >> 4
        if op == JZ:
            (taken if s.acc == 0 else fell).add(s.pc)
        values = range(256) if op == IN else (0,)
        nxt = []
        truncated = False
        for v in values:
            if edges >= max_edges:
                truncated = True
                break
            edges += 1
            ns, o = step(s, prog, v)
            j = ids.get(ns)
            if j is None:
                j = len(states)
                ids[ns] = j
                states.append(ns)
                parent.append((i, v if op == IN else None))
                if p_always and not p_always(state_env(ns)):
                    record("always", always, j, 0)
            nxt.append(j)
            if o is not None:
                outs.add(o)
                if p_out and not p_out({"out": o, "pc": s.pc}):
                    record("out", out_always, i, 1, o)
        if truncated:
            complete = False
            break
        succ.append(tuple(nxt))
        i += 1

    # --- cycle search over the explored graph (iterative DFS, white/grey/black) ---
    loop = None
    color = bytearray(len(states))
    stack = [(0, 0)]
    color[0] = 1
    while stack and loop is None:
        u, k = stack[-1]
        edges_u = succ[u] if u < len(succ) else None
        if edges_u is None or k >= len(edges_u):
            color[u] = 2
            stack.pop()
            continue
        stack[-1] = (u, k + 1)
        v = edges_u[k]
        if color[v] == 0:
            color[v] = 1
            stack.append((v, 0))
        elif color[v] == 1:
            pos = next(p for p, (node, _) in enumerate(stack) if node == v)
            cyc = [node for node, _ in stack[pos:]]
            chain = path_to(v)
            seq = cyc + [v]
            cyc_inputs = [states[b].acc for a, b in zip(seq, seq[1:])
                          if needs_input(states[a], prog)]
            loop = {
                "prefix_inputs": [parent[k2][1] for k2 in chain[1:] if parent[k2][1] is not None],
                "prefix_steps": len(chain) - 1,
                "cycle_inputs": cyc_inputs,
                "cycle_steps": len(cyc),
                "cycle_pcs": [states[node].pc for node in cyc],
            }

    if loop is not None:
        verdict = "CAN_LOOP"
    elif complete:
        verdict = "ALWAYS_HALTS"
    else:
        verdict = "UNKNOWN"

    jz_pcs = taken | fell
    return ModelCheck(
        complete=complete, verdict=verdict, nodes=len(states), edges=edges,
        can_halt=can_halt, executed_pcs=sorted(executed),
        branches={pc: {"taken": pc in taken, "fell": pc in fell} for pc in sorted(jz_pcs)},
        out_values=sorted(outs), loop=loop, violations=violations)


def witness_inputs(loop, length):
    """Expand a CAN_LOOP witness into a concrete input stream of at least `length` values."""
    pre, cyc = list(loop["prefix_inputs"]), list(loop["cycle_inputs"])
    if not cyc:
        return pre
    return pre + cyc * (length // len(cyc) + 2)


# ==========================================================================
# 7. Validator
# ==========================================================================
@dataclass
class Finding:
    level: str   # ERROR | WARN | INFO
    pc: object
    msg: str

    def __str__(self):
        where = "-" if self.pc is None else f"pc={self.pc}"
        return f"[{self.level}] {where}: {self.msg}"


def _fmt_list(xs, limit=12):
    xs = list(xs)
    if len(xs) <= limit:
        return "[" + ", ".join(map(str, xs)) + "]"
    return "[" + ", ".join(map(str, xs[:limit])) + f", ... +{len(xs) - limit} more]"


def _fmt_values(vals):
    vals = list(vals)
    if len(vals) >= 3 and vals == list(range(vals[0], vals[-1] + 1)):
        return f"{vals[0]}..{vals[-1]}"
    return _fmt_list(vals, 10)


def _loop_text(loop):
    if loop["cycle_inputs"]:
        need = (f"send {_fmt_list(loop['prefix_inputs'])} then repeat "
                f"{_fmt_list(loop['cycle_inputs'])} forever")
    elif loop["prefix_inputs"]:
        need = f"send {_fmt_list(loop['prefix_inputs'])}; the loop then needs no more input"
    else:
        need = "no particular input is needed"
    return (f"{need} (enters a {loop['cycle_steps']}-step cycle after "
            f"{loop['prefix_steps']} steps, through pcs {_fmt_list(loop['cycle_pcs'])})")


def validate_full(program, max_edges=500_000, allow_nonterminating=False):
    """Returns (findings, ModelCheck-or-None).

    ERROR: too long; no HALT reachable by control flow; or (when exploration is
           complete) no input at all can make the program halt.
    WARN : dead code (by control flow, and by data); reserved opcodes; a
           reachable last byte that falls through and wraps; some input loops.
    INFO : non-canonical bytes, loops, branch facts, output range, termination.
    """
    if len(program) > PROG_SIZE:
        return [Finding("ERROR", None, f"program is {len(program)} bytes, max {PROG_SIZE}")], None
    prog = load(program)
    reach = reachable(prog)
    f = []

    no_halt_cf = not any(prog[pc] >> 4 == HALT for pc in reach)
    if no_halt_cf:
        f.append(Finding("ERROR", None, "no HALT is reachable: program cannot terminate"))
    for pc in range(len(program)):
        b = prog[pc]
        op = b >> 4
        if pc not in reach:
            f.append(Finding("WARN", pc, "unreachable (dead) code"))
        elif op > IN:
            f.append(Finding("WARN", pc, "reserved opcode (executes as NOP)"))
        else:
            if not is_canonical(b):
                f.append(Finding("INFO", pc, f"non-canonical byte 0x{b:02X}: "
                                             f"operand bits of {NAMES[op]} are ignored"))
            if op in (JMP, JZ) and (b & 0xF) <= pc:
                f.append(Finding("INFO", pc, f"backward jump to {b & 0xF} (loop)"))
    if 15 in reach and prog[15] >> 4 not in (JMP, HALT):
        f.append(Finding("WARN", 15, "last byte is reachable and falls through: wraps to pc=0"))

    mc = model_check(program, max_edges=max_edges)
    stats = f"{mc.nodes} states, {mc.edges} transitions"
    if mc.verdict == "ALWAYS_HALTS":
        f.append(Finding("INFO", None, f"termination: ALWAYS_HALTS on every possible input "
                                       f"(exact; {stats})"))
    elif mc.verdict == "CAN_LOOP":
        f.append(Finding("INFO", None, f"termination: CAN_LOOP: {_loop_text(mc.loop)}"))
        if mc.complete and not mc.can_halt and not no_halt_cf:
            f.append(Finding("WARN" if allow_nonterminating else "ERROR", None,
                             "no input makes this program halt (proved by exhaustive "
                             "exploration), although a HALT is reachable by control flow"))
        elif mc.can_halt or not mc.complete:
            f.append(Finding("WARN", None, "some inputs make this program run forever"))
    else:
        f.append(Finding("INFO", None, f"termination: UNKNOWN (budget exhausted after "
                                       f"{stats}; raise --max-edges to continue)"))

    if mc.complete:
        executed = set(mc.executed_pcs)
        for pc in range(len(program)):
            if pc in reach and pc not in executed:
                f.append(Finding("WARN", pc, "reachable by control flow but never executes "
                                             "on any input (dead given the data)"))
        for pc, br in mc.branches.items():
            if not br["taken"]:
                f.append(Finding("INFO", pc, "JZ never jumps (acc is never 0 here)"))
            elif not br["fell"]:
                f.append(Finding("INFO", pc, "JZ always jumps (acc is always 0 here)"))
        if mc.out_values:
            f.append(Finding("INFO", None, f"OUT can emit exactly: {_fmt_values(mc.out_values)} "
                                           f"({len(mc.out_values)} distinct)"))
    return f, mc


def validate(program, **kw):
    return validate_full(program, **kw)[0]


# ==========================================================================
# 8. Causal explanation (provenance)
# ==========================================================================
def explain(program, inputs=(), fuel=10_000, keep_trace=False):
    """Run the program and report, for every emitted byte, exactly which
    executed instructions its value depends on (data dependence through the
    accumulator and memory). Every executed JZ decision is listed separately
    because it controls WHICH instructions run, not what value they compute.

    The real state transitions come from step(); the provenance is tracked
    alongside, so the two can never disagree about values.
    """
    prog = load(program)
    it = iter(inputs)
    s = State()
    acc_c = frozenset()                       # steps the accumulator's value depends on
    mem_c = [frozenset()] * MEM_SIZE          # same, per memory cell
    log, trace, outputs, decisions, consumed = [], [], [], [], []
    t = 0
    while t < fuel and not s.halted:
        pc = s.pc
        byte = prog[pc]
        op, arg = byte >> 4, byte & 0xF
        v = next(it, 0) if needs_input(s, prog) else 0
        if op == IN:
            consumed.append(v & 0xFF)
        ns, o = step(s, prog, v)
        here = frozenset((t,))
        log.append((pc, byte))
        if op == LOAD:
            acc_c = here
        elif op in (ADD, SUB):
            acc_c = acc_c | here
        elif op == STORE:
            mem_c[arg] = acc_c | here
        elif op == LDM:
            acc_c = mem_c[arg] | here
        elif op == ADDM:
            acc_c = acc_c | mem_c[arg] | here
        elif op == IN:
            acc_c = here
        elif op == OUT:
            outputs.append({"index": len(outputs), "value": o, "step": t, "pc": pc,
                            "caused_by": sorted(acc_c | here)})
        elif op == JZ:
            decisions.append({"step": t, "pc": pc, "taken": s.acc == 0})
        if keep_trace:
            trace.append({"step": t, "pc": pc, "instr": instr_text(byte),
                          "acc_before": s.acc, "acc_after": ns.acc, "out": o})
        s = ns
        t += 1
    for o in outputs:
        o["caused_by"] = [{"step": k, "pc": log[k][0], "instr": instr_text(log[k][1])}
                          for k in o["caused_by"]]
    res = {"status": "HALTED" if s.halted else "OUT_OF_FUEL", "steps": t,
           "inputs_consumed": consumed, "outputs": outputs, "decisions": decisions,
           "final": {"acc": s.acc, "pc": s.pc, "mem": list(s.mem)}}
    if keep_trace:
        res["trace"] = trace
    return res


# ==========================================================================
# 9. Conformance vectors (any port must reproduce every field)
# ==========================================================================
def _v(name, hexprog, inputs, fuel, status, steps, output, acc, pc, mem=None):
    return {"name": name, "program": hexprog, "inputs": inputs, "fuel": fuel,
            "status": status, "steps": steps, "output": output,
            "acc": acc, "pc": pc, "mem": dict(mem or {})}


VECTORS = [
    _v("add",               "152130a060",       [],      1000, "HALTED",      5,  [6],           6,   4, {0: 6}),
    _v("countdown",         "15a091554160",     [],      1000, "HALTED",      21, [5, 4, 3, 2, 1], 0, 5),
    _v("wrap_sub",          "1091a060",         [],      1000, "HALTED",      4,  [255],         255, 3),
    _v("memory",            "17337383a060",     [],      1000, "HALTED",      6,  [14],          14,  5, {3: 7}),
    _v("reserved_nop",      "c1f060",           [],      1000, "HALTED",      3,  [],            0,   2),
    _v("empty",             "",                 [],      1000, "HALTED",      1,  [],            0,   0),
    _v("spin",              "40",               [],      100,  "OUT_OF_FUEL", 100, [],           0,   0),
    _v("input_eof",         "b0a060",           [],      1000, "HALTED",      3,  [0],           0,   2),
    _v("input_wrap",        "b0a060",           [300],   1000, "HALTED",      3,  [44],          44,  2),
    _v("input_negative",    "b0a060",           [-1],    1000, "HALTED",      3,  [255],         255, 2),
    _v("input_sequence",    "b0a0b0a0b0a060",   [1, 2],  1000, "HALTED",      7,  [1, 2, 0],     0,   6),
    _v("halt_any_operand",  "6f",               [],      1000, "HALTED",      1,  [],            0,   0),
    _v("nop_operand_bits",  "0f",               [],      1000, "HALTED",      2,  [],            0,   1),
    _v("in_out_operand_bits", "b9af60",         [7],     1000, "HALTED",      3,  [7],           7,   2),
    _v("fuel_exact",        "60",               [],      1,    "HALTED",      1,  [],            0,   0),
    _v("fuel_zero",         "60",               [],      0,    "OUT_OF_FUEL", 0,  [],            0,   0),
    _v("pc_wraps",          "11" + "00" * 14 + "a0", [], 40,   "OUT_OF_FUEL", 40, [1, 1],        1,   8),
    _v("jz_not_taken",      "1153a060",         [],      1000, "HALTED",      4,  [1],           1,   3),
    _v("jz_taken",          "1053a060",         [],      1000, "HALTED",      3,  [],            0,   3),
    _v("add_wrap",          "109121a060",       [],      1000, "HALTED",      5,  [0],           0,   4),
    _v("addm_wrap",         "1091301180a060",   [],      1000, "HALTED",      7,  [0],           0,   6, {0: 255}),
    _v("store_top_cell",    "193f7fa060",       [],      1000, "HALTED",      5,  [9],           9,   4, {15: 9}),
    _v("jmp_forward",       "426013a060",       [],      1000, "HALTED",      4,  [3],           3,   4),
    _v("full_16_byte_halt", "00" * 15 + "60",   [],      1000, "HALTED",      16, [],            0,   15),
]


def _vector_mem(v):
    return [v["mem"].get(i, 0) for i in range(MEM_SIZE)]


def run_vectors(verbose=True):
    bad = 0
    for v in VECTORS:
        r = run(bytes.fromhex(v["program"]), v["inputs"], v["fuel"])
        got = (r.status, r.steps, r.output, r.state.acc, r.state.pc, list(r.state.mem))
        want = (v["status"], v["steps"], v["output"], v["acc"], v["pc"], _vector_mem(v))
        ok = got == want
        bad += not ok
        if verbose or not ok:
            print(f"  {'ok  ' if ok else 'FAIL'} {v['name']}" + ("" if ok else f"\n       got  {got}\n       want {want}"))
    return bad


def vectors_json():
    """Conformance vectors as JSON for ports in other languages."""
    out = []
    for v in VECTORS:
        w = dict(v)
        w["mem"] = _vector_mem(v)
        out.append(w)
    return json.dumps({"uvm_version": VERSION, "vectors": out}, indent=2)


def vectors_markdown():
    rows = ["| Name | Program (hex) | Inputs | Fuel | Status | Steps | Output | acc | pc | Non-zero memory |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for v in VECTORS:
        hx = v["program"] if v["program"] else "(empty)"
        mem = ", ".join(f"m{k}={x}" for k, x in sorted(v["mem"].items())) or "-"
        rows.append(f"| `{v['name']}` | `{hx}` | {v['inputs'] or '-'} | {v['fuel']} | {v['status']} | "
                    f"{v['steps']} | {v['output'] or '-'} | {v['acc']} | {v['pc']} | {mem} |")
    return "\n".join(rows)


# ==========================================================================
# 10. Generated C port + differential testing
# ==========================================================================
def emit_c():
    """A complete C implementation generated from the ISA table, plus a
    stdin/stdout harness so it can be differential-tested against Python."""
    cases = []
    for o in ISA:
        body = o.c if o.c else "/* nothing */"
        cases.append(f"    case 0x{o.code:X}: /* {o.name} */\n        {body}\n        break;")
    src = r'''/* uvm_ref.c - Universal Bytecode VM v@@VERSION@@
 * GENERATED by uvm_v0_4.py from its ISA table. Do not edit by hand:
 *     python uvm_v0_4.py emit-c > uvm_ref.c
 *
 * Harness protocol. Each stdin line is one case:
 *     <program hex, or - for the empty program> <fuel> <n_inputs> <input values...>
 * Each stdout line is one result:
 *     <HALTED|OUT_OF_FUEL> <steps> <acc> <pc> <mem0..mem15> <n_out> <outputs...>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define PROG_SIZE 16
#define MEM_SIZE 16
#define HALT_BYTE 0x60
#define OP_IN 0x@@INCODE@@

typedef struct { int acc; int pc; int halted; int mem[MEM_SIZE]; } uvm_state;

/* One total transition. Returns 1 and sets *out when an OUT executes. */
static int uvm_step(uvm_state *s, const unsigned char *prog, int inp, int *out) {
    int cur, byte, op, arg, acc, pc, emitted = 0;
    int *mem = s->mem;
    if (s->halted) return 0;
    cur = s->pc;
    byte = prog[cur];
    op = byte >> 4;
    arg = byte & 0xF;
    acc = s->acc;
    pc = (cur + 1) & 0xF;
    switch (op) {
@@CASES@@
    default:
        break; /* 0xC-0xF reserved: acts as NOP */
    }
    s->acc = acc;
    s->pc = pc;
    return emitted;
}

int main(void) {
    char hex[128];
    long fuel;
    int nin;
    while (scanf("%127s %ld %d", hex, &fuel, &nin) == 3) {
        int *ins = (int *)malloc(sizeof(int) * (size_t)(nin > 0 ? nin : 1));
        int *outs = (int *)malloc(sizeof(int) * (size_t)(fuel > 0 ? fuel : 1));
        unsigned char prog[PROG_SIZE];
        uvm_state s;
        int ip = 0, nout = 0, i, m;
        long steps = 0;
        size_t n, k;
        if (!ins || !outs) return 2;
        for (i = 0; i < nin; i++) if (scanf("%d", &ins[i]) != 1) return 2;
        memset(prog, HALT_BYTE, PROG_SIZE);
        n = (strcmp(hex, "-") == 0) ? 0 : strlen(hex) / 2;
        if (n > PROG_SIZE) n = PROG_SIZE;
        for (k = 0; k < n; k++) {
            unsigned v = 0;
            sscanf(hex + 2 * k, "%2x", &v);
            prog[k] = (unsigned char)v;
        }
        memset(&s, 0, sizeof s);
        while (steps < fuel && !s.halted) {
            int inp = 0, o = 0;
            if ((prog[s.pc] >> 4) == OP_IN) inp = (ip < nin) ? ins[ip++] : 0;
            if (uvm_step(&s, prog, inp, &o)) outs[nout++] = o;
            steps++;
        }
        printf("%s %ld %d %d", s.halted ? "HALTED" : "OUT_OF_FUEL", steps, s.acc, s.pc);
        for (m = 0; m < MEM_SIZE; m++) printf(" %d", s.mem[m]);
        printf(" %d", nout);
        for (i = 0; i < nout; i++) printf(" %d", outs[i]);
        printf("\n");
        free(ins);
        free(outs);
    }
    return 0;
}
'''
    return (src.replace("@@VERSION@@", VERSION)
               .replace("@@INCODE@@", f"{IN:X}")
               .replace("@@CASES@@", "\n".join(cases)))


def find_cc():
    return shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")


def random_program(rng, structured=None):
    """Half uniformly random bytes, half valid-looking instructions (more halts and loops)."""
    n = rng.randint(0, PROG_SIZE)
    if structured is None:
        structured = rng.random() < 0.5
    if structured:
        return bytes((rng.randrange(12) << 4) | rng.randrange(16) for _ in range(n))
    return bytes(rng.randrange(256) for _ in range(n))


def random_inputs(rng):
    pool = (0, 255, 1, 128)
    return [rng.choice(pool) if rng.random() < 0.5 else rng.randrange(-5, 1000)
            for _ in range(rng.randint(0, 6))]


def c_difftest(n=5000, seed=7, verbose=True):
    """Compile the generated C port and compare it to the Python VM on every
    vector plus n random cases. Returns None if no C compiler exists, else the
    number of mismatches."""
    cc = find_cc()
    if not cc:
        return None
    rng = random.Random(seed)
    cases = [(bytes.fromhex(v["program"]), list(v["inputs"]), v["fuel"]) for v in VECTORS]
    for _ in range(n):
        cases.append((random_program(rng), random_inputs(rng), rng.choice((50, 300, 2000))))
    lines = [f"{p.hex() or '-'} {fuel} {len(ins)}" + "".join(f" {x}" for x in ins)
             for p, ins, fuel in cases]
    with tempfile.TemporaryDirectory() as d:
        src, exe = os.path.join(d, "uvm_ref.c"), os.path.join(d, "uvm_ref")
        with open(src, "w") as fh:
            fh.write(emit_c())
        cp = subprocess.run([cc, "-O2", "-Wall", "-Wextra", "-o", exe, src],
                            capture_output=True, text=True)
        if cp.returncode != 0:
            print("  C compile failed:\n" + cp.stderr)
            return 1
        rp = subprocess.run([exe], input="\n".join(lines) + "\n", capture_output=True,
                            text=True, timeout=300)
    got = rp.stdout.splitlines()
    bad = 0
    if len(got) != len(cases):
        print(f"  C output has {len(got)} lines, expected {len(cases)}")
        return 1
    for (p, ins, fuel), line in zip(cases, got):
        r = run(p, ins, fuel)
        want = " ".join(map(str, [r.status, r.steps, r.state.acc, r.state.pc, *r.state.mem,
                                  len(r.output), *r.output]))
        if want != line:
            bad += 1
            if bad <= 3:
                print(f"  MISMATCH prog={p.hex()} inputs={ins} fuel={fuel}\n    py: {want}\n    c : {line}")
    if verbose:
        print(f"  C port vs Python: {len(cases)} cases, {bad} mismatches ({os.path.basename(cc)})")
    return bad


# ==========================================================================
# 11. Spec generation and drift detection
# ==========================================================================
def spec_blocks():
    return {"ISA TABLE": isa_markdown(), "CONFORMANCE VECTORS": vectors_markdown()}


def _block_re(name):
    return re.compile(r"(<!-- BEGIN GENERATED: " + re.escape(name) + r" -->\n)(.*?)(\n<!-- END GENERATED: "
                      + re.escape(name) + r" -->)", re.S)


def spec_drift(path):
    """Names of generated spec blocks that are missing or differ from the code."""
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    stale = []
    for name, body in spec_blocks().items():
        m = _block_re(name).search(text)
        if not m or m.group(2) != body:
            stale.append(name)
    return stale


def spec_sync(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    for name, body in spec_blocks().items():
        if not _block_re(name).search(text):
            raise ValueError(f"{path}: missing marker block '{name}'")
        text = _block_re(name).sub(lambda m: m.group(1) + body + m.group(3), text)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


# ==========================================================================
# 12. Self-test: conformance vectors + properties that make the tools check each other
# ==========================================================================
def _has_reachable_in(program):
    prog = load(program)
    return any(prog[pc] >> 4 == IN for pc in reachable(prog))


def t_total(rng, n):
    """No crashes, determinism, bounded values, bounded time, any input values."""
    fails = []
    for i in range(n):
        p = random_program(rng)
        ins = random_inputs(rng) + [10 ** 30, -(10 ** 30)][: rng.randint(0, 2)]
        try:
            a, b = run(p, ins, 300), run(p, ins, 300)
            s = a.state
            assert (a.status, a.output, s, a.steps) == (b.status, b.output, b.state, b.steps), "nondeterministic"
            assert 0 <= s.acc <= 255 and 0 <= s.pc <= 15, "register out of range"
            assert len(s.mem) == MEM_SIZE and all(0 <= m <= 255 for m in s.mem), "memory invalid"
            assert a.steps <= 300, "fuel exceeded"
            assert all(0 <= o <= 255 for o in a.output), "output out of range"
            assert (a.status == "HALTED") == s.halted, "status/halted mismatch"
            disassemble(p)
        except Exception as e:
            fails.append(f"prog={p.hex()}: {type(e).__name__}: {e}")
    return fails


def t_canonical(rng, n):
    """Don't-care bits really are don't-care: canonical form behaves identically."""
    fails = []
    for _ in range(n):
        p, ins = random_program(rng), random_inputs(rng)
        c = canonicalize(p)
        a, b = run(p, ins, 300), run(c, ins, 300)
        if (a.status, a.output, a.state, a.steps) != (b.status, b.output, b.state, b.steps):
            fails.append(f"prog={p.hex()} canonical={c.hex()}")
        if not all(is_canonical(x) for x in c) or canonicalize(c) != c:
            fails.append(f"canonicalize not idempotent/canonical for {p.hex()}")
    return fails


def t_asm_roundtrip(rng, n):
    fails = []
    for _ in range(n):
        p = random_program(rng)
        try:
            if assemble(to_asm(p)) != p:
                fails.append(f"round trip changed {p.hex()}")
        except Exception as e:
            fails.append(f"{p.hex()}: {type(e).__name__}: {e}")
    return fails


def t_asm_units(_rng, _n):
    """Assembler error handling and syntax corner cases."""
    fails = []

    def expect_err(src, frag):
        try:
            assemble(src)
            fails.append(f"no error for {src!r}")
        except AsmError as e:
            if frag not in str(e):
                fails.append(f"{src!r}: error {e!s} lacks {frag!r}")

    expect_err("a: HALT\na: HALT", "duplicate label")
    expect_err("halt: HALT", "collides with a mnemonic")
    expect_err("JMP nowhere", "undefined label")
    expect_err("LOAD foo", "labels can only be used by JMP and JZ")
    expect_err("LOAD 16", "out of range")
    expect_err("OUT 3", "takes no operand")
    expect_err(".byte 256", "out of range")
    expect_err("NOP\n" * 17, "too long")
    expect_err("\n".join(["NOP"] * 16) + "\nend:\nJMP end", "too long")
    # A trailing label resolves to the first padding byte (a HALT) when the program is shorter than 16.
    if assemble("JMP end\nend:") != bytes([0x41]):
        fails.append("trailing label should resolve to the first padding byte")
    # ... and is an error when there is no padding left.
    try:
        assemble("\n".join(["NOP"] * 15) + "\nJMP end\nend:")
        fails.append("label past a full program must be rejected")
    except AsmError as e:
        if "no padding" not in str(e):
            fails.append(f"unexpected error text: {e}")
    if assemble(".byte 0xC1\n.BYTE 0x6f\nhalt") != bytes([0xC1, 0x6F, 0x60]):
        fails.append(".byte / case-insensitivity")
    if assemble("L: JMP l ; comment") != bytes([0x40]):
        fails.append("labels are case-insensitive and comments are stripped")
    return fails


def t_predicates_safe(_rng, _n):
    fails = []
    bad = ["__import__('os').system('true')", "acc.__class__", "(lambda: 0)()", "acc ** 2", "1 << 5",
           "[1]", "'a'", "acc if pc else 1", "open('x')", "unknown_name == 1", "acc ==", "m16 == 0"]
    for e in bad:
        try:
            compile_predicate(e, STATE_NAMES)
            fails.append(f"accepted unsafe predicate {e!r}")
        except PredicateError:
            pass
    good = {"acc != 255": ({"acc": 255, "pc": 0}, False), "0 <= acc <= 5": ({"acc": 3, "pc": 0}, True),
            "acc + 1 > m3 and not pc == 2": ({"acc": 3, "pc": 0, "m3": 1}, True)}
    for e, (env, want) in good.items():
        full = {name: 0 for name in STATE_NAMES}
        full.update(env)
        if compile_predicate(e, STATE_NAMES)(full) != want:
            fails.append(f"wrong value for {e!r}")
    return fails


def t_validator(rng, n):
    fails = []
    for _ in range(n):
        p, ins = random_program(rng), random_inputs(rng)
        try:
            findings = validate(p, max_edges=3000)
            if any(x.level == "ERROR" and "no HALT is reachable" in x.msg for x in findings):
                if run(p, ins, 300).status == "HALTED":
                    fails.append(f"validator says no HALT but {p.hex()} halted")
        except Exception as e:
            fails.append(f"{p.hex()}: {type(e).__name__}: {e}")
    return fails


def t_modelcheck(rng, n):
    """The exact analysis against brute-force simulation and witness replay."""
    fails = []
    for _ in range(n):
        p = random_program(rng)
        mc = model_check(p, max_edges=5000)
        horizon = mc.nodes + 10
        has_in = _has_reachable_in(p)
        # A CAN_LOOP witness must really loop, complete or not.
        if mc.loop is not None:
            fuel = max(2000, 3 * mc.nodes)
            r = run(p, witness_inputs(mc.loop, fuel), fuel)
            if r.status != "OUT_OF_FUEL":
                fails.append(f"witness for {p.hex()} did not loop: {mc.loop}")
            if mc.loop["cycle_steps"] < 1:
                fails.append(f"empty cycle for {p.hex()}")
        if not mc.complete:
            continue
        if not has_in:
            trail, outs, pcs = _simulate(p, [], horizon)
            halted = trail[-1].halted
            if (mc.verdict == "ALWAYS_HALTS") != halted:
                fails.append(f"verdict {mc.verdict} but halted={halted}: {p.hex()}")
            if mc.can_halt != halted:
                fails.append(f"can_halt={mc.can_halt} but halted={halted}: {p.hex()}")
            if set(pcs) != set(mc.executed_pcs):
                fails.append(f"executed pcs differ for {p.hex()}: {sorted(set(pcs))} vs {mc.executed_pcs}")
            if set(o for _, o in outs) != set(mc.out_values):
                fails.append(f"out values differ for {p.hex()}")
            prog = load(p)
            want = {}
            for k, pc in enumerate(pcs):
                if prog[pc] >> 4 == JZ:
                    d = want.setdefault(pc, {"taken": False, "fell": False})
                    d["taken" if trail[k].acc == 0 else "fell"] = True
            if want != mc.branches:
                fails.append(f"branch facts differ for {p.hex()}: {want} vs {mc.branches}")
        else:
            pool = (0, 255, 1, 2, 128)
            for _k in range(12):
                ins = [rng.choice(pool) if rng.random() < 0.6 else rng.randrange(256) for _ in range(horizon)]
                trail, outs, pcs = _simulate(p, ins, horizon)
                if mc.verdict == "ALWAYS_HALTS" and not trail[-1].halted:
                    fails.append(f"ALWAYS_HALTS violated by an input stream: {p.hex()} {ins[:8]}")
                if not mc.can_halt and trail[-1].halted:
                    fails.append(f"can_halt False but halted: {p.hex()}")
                if not set(pcs) <= set(mc.executed_pcs):
                    fails.append(f"pc outside executed set: {p.hex()}")
                if not set(o for _, o in outs) <= set(mc.out_values):
                    fails.append(f"output outside out_values: {p.hex()}")
    return fails


def t_predicates(rng, n):
    """Counterexamples must replay, be shortest, and 'no violation' must hold under sampling."""
    fails = []
    for _ in range(n):
        p = random_program(rng)
        K = rng.choice([0, 1, 2, 3, 5, 10, 15, 255, rng.randrange(256)])
        name = rng.choice(["acc", "acc", "m0", "m3", "pc"])
        K2 = rng.choice([0, 1, 2, 3, 5, 10, 255])
        mc = model_check(p, max_edges=5000, always=f"{name} != {K}", out_always=f"out != {K2}")
        # Every reported violation replays on the real machine.
        for v in mc.violations:
            r = run(p, v.inputs, v.steps)
            if r.steps != v.steps:
                fails.append(f"replay step count {r.steps} != {v.steps} for {p.hex()}")
                continue
            if v.kind == "always":
                st = {"acc": r.state.acc, "pc": r.state.pc, "mem": list(r.state.mem), "halted": r.state.halted}
                if st != v.state or not (st["acc"] == K if name == "acc" else
                                         st["pc"] == K if name == "pc" else st["mem"][int(name[1:])] == K):
                    fails.append(f"always-violation does not replay for {p.hex()} {name}!={K}")
            else:
                if not r.output or r.output[-1] != v.value or v.value != K2:
                    fails.append(f"out-violation does not replay for {p.hex()} out!={K2}")
        if not mc.complete:
            continue
        if not _has_reachable_in(p):
            horizon = mc.nodes + 10
            trail, outs, _pcs = _simulate(p, [], horizon)
            sel = {"acc": lambda s: s.acc, "pc": lambda s: s.pc,
                   "m0": lambda s: s.mem[0], "m3": lambda s: s.mem[3]}[name]
            first = next((t for t, s in enumerate(trail) if sel(s) == K), None)
            got = next((v.steps for v in mc.violations if v.kind == "always"), None)
            if first != got:
                fails.append(f"shortest always-violation for {p.hex()} {name}!={K}: sim {first} vs mc {got}")
            first_out = next((t for t, o in outs if o == K2), None)
            got_out = next((v.steps for v in mc.violations if v.kind == "out"), None)
            if first_out != got_out:
                fails.append(f"shortest out-violation for {p.hex()} out!={K2}: sim {first_out} vs mc {got_out}")
        else:
            horizon = mc.nodes + 10
            have_a = any(v.kind == "always" for v in mc.violations)
            have_o = any(v.kind == "out" for v in mc.violations)
            if not have_a or not have_o:
                for _k in range(8):
                    ins = [rng.randrange(256) for _ in range(horizon)]
                    trail, outs, _pcs = _simulate(p, ins, horizon)
                    sel = {"acc": lambda s: s.acc, "pc": lambda s: s.pc,
                           "m0": lambda s: s.mem[0], "m3": lambda s: s.mem[3]}[name]
                    if not have_a and any(sel(s) == K for s in trail):
                        fails.append(f"missed always-violation for {p.hex()} {name}!={K}")
                    if not have_o and any(o == K2 for _, o in outs):
                        fails.append(f"missed out-violation for {p.hex()} out!={K2}")
    return fails


def _flow_byte(rng, ops):
    """A random non-jumping instruction. Memory addresses are drawn from a tiny
    range so that STORE-then-LDM/ADDM flows through the same cell are common."""
    op = rng.choice(ops)
    arg = rng.randrange(3) if op in (STORE, LDM, ADDM) else rng.randrange(16)
    return (op << 4) | arg


def t_provenance(rng, n):
    """explain() agrees with run(), and changing an immediate that an output does
    NOT depend on never changes that output (straight-line programs, where
    every step is unconditional)."""
    fails = []
    flow_ops = (NOP, LOAD, ADD, STORE, LDM, ADDM, SUB, OUT, IN)
    for _ in range(n):
        p, ins = random_program(rng), random_inputs(rng)
        ex, r = explain(p, ins, 300), run(p, ins, 300)
        if (ex["status"], ex["steps"], [o["value"] for o in ex["outputs"]],
            ex["final"]["acc"], ex["final"]["pc"], ex["final"]["mem"]) != \
                (r.status, r.steps, r.output, r.state.acc, r.state.pc, list(r.state.mem)):
            fails.append(f"explain disagrees with run for {p.hex()}")
        # perturbation test on straight-line programs
        L = rng.randint(1, 14)
        sl = bytes(_flow_byte(rng, flow_ops) for _ in range(L))
        base = explain(sl, ins, 100)
        base_out = [o["value"] for o in base["outputs"]]
        for k, o in enumerate(base["outputs"]):
            cause_steps = {c["step"] for c in o["caused_by"]}
            for t in range(L):
                if t in cause_steps or (sl[t] >> 4) not in (LOAD, ADD, SUB):
                    continue
                mutated = bytearray(sl)
                mutated[t] = (mutated[t] & 0xF0) | (((mutated[t] & 0xF) + 1) & 0xF)
                out2 = [x["value"] for x in explain(bytes(mutated), ins, 100)["outputs"]]
                if len(out2) != len(base_out) or out2[k] != base_out[k]:
                    fails.append(f"output {k} of {sl.hex()} changed when non-cause step {t} was altered")
    return fails


def t_provenance_units(_rng, _n):
    """Hand-derived dependence sets (steps are numbered from 0)."""
    fails = []
    cases = [
        # LOAD 3; STORE 1; LDM 1; ADD 2; OUT        -> 5 depends on every step
        ("13317122a0", [], [0, 1, 2, 3, 4]),
        # LOAD 3; STORE 1; LOAD 9; OUT              -> LOAD 9 kills the old value
        ("133119a0", [], [2, 3]),
        # LOAD 4; STORE 0; LOAD 1; ADDM 0; OUT      -> value mixes acc and mem[0]
        ("14301180a0", [], [0, 1, 2, 3, 4]),
        # IN; STORE 2; LOAD 0; OUT                  -> the input never reaches the output
        ("b03210a0", [7], [2, 3]),
        # IN; STORE 2; LDM 2; OUT                   -> the input does reach it
        ("b03272a0", [7], [0, 1, 2, 3]),
        # LOAD 5; IN; OUT                           -> IN overwrites acc: the LOAD is NOT a cause
        ("15b0a0", [7], [1, 2]),
    ]
    for hx, ins, want in cases:
        ex = explain(bytes.fromhex(hx), ins)
        got = [c["step"] for c in ex["outputs"][0]["caused_by"]]
        if got != want:
            fails.append(f"{hx}: depends on {got}, expected {want}")
    return fails


def t_modelcheck_units(_rng, _n):
    """Deterministic, hand-checked facts about the exact analysis."""
    fails = []

    def need(cond, msg):
        if not cond:
            fails.append(msg)

    # countdown: halts on every input, emits exactly 1..5, both JZ outcomes occur
    mc = model_check(bytes.fromhex("15a091554160"))
    need(mc.verdict == "ALWAYS_HALTS" and mc.complete and mc.can_halt, "countdown verdict")
    need(mc.out_values == [1, 2, 3, 4, 5], f"countdown outputs {mc.out_values}")
    need(mc.branches == {3: {"taken": True, "fell": True}}, f"countdown branches {mc.branches}")
    # spin: provably never halts
    mc = model_check(bytes.fromhex("40"))
    need(mc.verdict == "CAN_LOOP" and mc.complete and not mc.can_halt, "spin verdict")
    need(mc.loop and mc.loop["cycle_steps"] == 1 and mc.loop["prefix_inputs"] == [], f"spin witness {mc.loop}")
    # guard loop: loops forever only if the input is 0 forever
    mc = model_check(bytes.fromhex("b05060"))
    need(mc.verdict == "CAN_LOOP" and mc.can_halt, "guard-loop verdict")
    need(mc.loop and mc.loop["cycle_inputs"] == [0] and mc.loop["prefix_inputs"] == [], f"guard witness {mc.loop}")
    # overflow: the SHORTEST way to make `ADD 1` emit 0 is the single input 255
    mc = model_check(bytes.fromhex("b021a060"), out_always="out != 0")
    v = mc.violations[0] if mc.violations else None
    need(v and v.kind == "out" and v.inputs == [255] and v.steps == 3, f"overflow counterexample {v}")
    mc = model_check(bytes.fromhex("b021a060"), out_always="out != 0 and pc != 99")
    need(mc.violations and mc.violations[0].inputs == [255], "and-expression")
    mc = model_check(bytes.fromhex("b021a060"), out_always="out != 0 or pc != 99")
    need(mc.complete and not mc.violations, "or-expression is true in every state")
    # the violation cap is per kind: many 'always' violations must not hide an 'out' violation
    mc = model_check(bytes.fromhex("b0a060"), always="acc == 0", out_always="out != 7")
    kinds = sorted(x.kind for x in mc.violations)
    need(kinds == ["always", "always", "always", "out"], f"per-kind cap {kinds}")
    need(any(x.kind == "out" and x.inputs == [7] and x.steps == 2 for x in mc.violations), "out violation details")
    # a true property is proved
    mc = model_check(bytes.fromhex("15a091554160"), always="acc <= 5", out_always="1 <= out <= 5")
    need(mc.complete and not mc.violations, "countdown properties should hold")
    # budget exhaustion is reported honestly
    mc = model_check(bytes.fromhex("15a091554160"), max_edges=5)
    need(mc.verdict == "UNKNOWN" and not mc.complete, "tiny budget must give UNKNOWN")
    return fails


def t_validator_units(_rng, _n):
    fails = []

    def msgs(hx, **kw):
        return [(x.level, x.pc, x.msg) for x in validate(bytes.fromhex(hx), **kw)]

    def has(items, level, frag, pc=None):
        return any(l == level and frag in m and (pc is None or p == pc) for l, p, m in items)

    # data-dead code: pc 2 is reachable by control flow but never runs
    m = msgs("1053a060")
    if not has(m, "WARN", "never executes", 2):
        fails.append(f"data-dead code not reported: {m}")
    if not has(m, "INFO", "JZ always jumps", 1):
        fails.append("always-jumps fact missing")
    # wrap-around warning needs a REACHABLE last byte
    m = msgs("60" + "00" * 14 + "a0")
    if has(m, "WARN", "wraps"):
        fails.append("wrap warning on an unreachable last byte")
    m = msgs("00" * 15 + "a0")
    if not has(m, "WARN", "wraps", 15):
        fails.append("wrap warning missing for a reachable falling-through last byte")
    # no HALT reachable; and the data-aware version of the same error
    if not has(msgs("40"), "ERROR", "no HALT is reachable"):
        fails.append("spin should be an ERROR")
    m = msgs("105060")
    if not has(m, "ERROR", "no input makes this program halt"):
        fails.append(f"provably-nonterminating program should be an ERROR: {m}")
    m = msgs("105060", allow_nonterminating=True)
    if has(m, "ERROR", "") or not has(m, "WARN", "no input makes this program halt"):
        fails.append("--allow-nonterminating should downgrade to WARN")
    # non-canonical and reserved bytes
    m = msgs("6f")
    if not has(m, "INFO", "non-canonical", 0):
        fails.append("non-canonical byte not reported")
    if not has(msgs("c160"), "WARN", "reserved opcode", 0):
        fails.append("reserved opcode not reported")
    # a clean program has no WARN/ERROR
    bad = [x for x in msgs("15a091554160") if x[0] in ("WARN", "ERROR")]
    if bad:
        fails.append(f"countdown should be clean, got {bad}")
    return fails


def t_spec(_rng, _n):
    """The spec's generated blocks must match the code exactly."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), SPEC_NAME)
    if not os.path.exists(path):
        return None   # skipped
    stale = spec_drift(path)
    return [f"spec block out of date: {name} (run: python uvm_v0_4.py spec-sync)" for name in stale]


def t_tables(_rng, _n):
    fails = []
    classes = {}
    for b in range(256):
        classes.setdefault((b >> 4 if (b >> 4) <= IN else NOP, b & 0xF if (b >> 4) <= IN and NAMES[b >> 4] not in NO_OPERAND else 0), []).append(b)
    if len(classes) != 132:
        fails.append(f"expected 132 distinct behaviours, found {len(classes)}")
    canon = {canonical_byte(b) for b in range(256)}
    if len(canon) != 132:
        fails.append(f"canonical form should have 132 values, has {len(canon)}")
    if set(OPCODES) != set(NAMES.values()) or len(OPCODES) != 12:
        fails.append("opcode tables inconsistent")
    return fails


# ==========================================================================
# 12b. Invariant tests (spec section 10): symmetries, irrelevance, shape, consistency
# ==========================================================================
def _sig(r):
    return (r.status, r.steps, tuple(r.output), r.state.acc, r.state.pc, r.state.mem)


def _mc_sig(mc):
    return (mc.verdict, mc.nodes, mc.edges, mc.out_values, mc.executed_pcs, mc.can_halt)


def t_fuel_prefix(rng, n):
    """R1: more fuel only extends a run; a run that halted is final."""
    fails = []
    for _ in range(n):
        p, ins = random_program(rng), random_inputs(rng)
        f1 = rng.randint(0, 60)
        f2 = f1 + rng.randint(0, 340)
        a, b = run(p, ins, f1), run(p, ins, f2)
        ok = (_sig(a) == _sig(b)) if a.status == "HALTED" else \
            (a.steps == f1 and b.output[:len(a.output)] == a.output)
        if not ok:
            fails.append(f"prog={p.hex()} inputs={ins} fuel {f1} vs {f2}")
    return fails


def t_input_independence(rng, n):
    """I4: inputs that are never read, zero-extension and values mod 256 change nothing."""
    fails = []
    for _ in range(n):
        p, ins = random_program(rng), random_inputs(rng)
        base = _sig(run(p, ins, 300))
        used = len(explain(p, ins, 300)["inputs_consumed"])
        variants = [list(ins[:used]), list(ins) + [0] * 5,
                    [x + 256 * rng.randint(-3, 3) for x in ins]]
        for v in variants:
            if _sig(run(p, v, 300)) != base:
                fails.append(f"prog={p.hex()} inputs={ins} variant={v}")
                break
    return fails


def t_padding(rng, n):
    """I3: explicit trailing 0x6X bytes behave exactly like the implicit HALT padding."""
    fails = []
    for _ in range(n):
        p, ins = random_program(rng), random_inputs(rng)
        k = rng.randint(0, PROG_SIZE - len(p))
        q = p + bytes(0x60 | rng.randrange(16) for _ in range(k))
        if _sig(run(q, ins, 300)) != _sig(run(p, ins, 300)):
            fails.append(f"prog={p.hex()} padded with {k} bytes")
    return fails


def t_dead_code(rng, n):
    """I1 and I2: bytes that control flow never reaches, and bytes that no input ever
    executes, are irrelevant."""
    fails = []
    for _ in range(n):
        p, ins = random_program(rng), random_inputs(rng)
        prog = load(p)
        dead = [i for i in range(PROG_SIZE) if i not in reachable(prog)]
        if dead:
            q = bytearray(prog)
            for i in dead:
                q[i] = rng.randrange(256)
            if _sig(run(bytes(q), ins, 300)) != _sig(run(p, ins, 300)):
                fails.append(f"I1: prog={p.hex()} rewritten={bytes(q).hex()}")
        mc = model_check(p, max_edges=4000)
        if mc.complete:
            never = [i for i in range(PROG_SIZE) if i not in set(mc.executed_pcs)]
            if never:
                q = bytearray(prog)
                for i in never:
                    q[i] = rng.randrange(256)
                if _mc_sig(model_check(bytes(q), max_edges=4000)) != _mc_sig(mc):
                    fails.append(f"I2: prog={p.hex()} rewritten={bytes(q).hex()}")
    return fails


def t_mem_rename(rng, n):
    """S1: renaming memory cells (a permutation applied to every STORE/LDM/ADDM operand)
    changes nothing but where the final values sit."""
    fails = []
    for _ in range(n):
        p, ins = random_program(rng), random_inputs(rng)
        perm = list(range(MEM_SIZE))
        rng.shuffle(perm)
        q = bytearray(p)
        for i, b in enumerate(q):
            if (b >> 4) in (STORE, LDM, ADDM):
                q[i] = (b & 0xF0) | perm[b & 0xF]
        a, b = run(p, ins, 300), run(bytes(q), ins, 300)
        ok = (a.status, a.steps, a.output, a.state.acc, a.state.pc) == \
             (b.status, b.steps, b.output, b.state.acc, b.state.pc) and \
            all(b.state.mem[perm[c]] == a.state.mem[c] for c in range(MEM_SIZE))
        m1, m2 = model_check(p, max_edges=3000), model_check(bytes(q), max_edges=3000)
        if m1.complete and m2.complete and _mc_sig(m1) != _mc_sig(m2):
            ok = False
        if not ok:
            fails.append(f"prog={p.hex()} renamed={bytes(q).hex()} perm={perm}")
    return fails


def t_relocation(rng, n):
    """S2: a NOP in front plus every jump target + 1 is the same program, one step later."""
    fails = []
    for _ in range(n):
        p, ins = random_program(rng), random_inputs(rng)
        if len(p) > PROG_SIZE - 2:
            continue
        if any((b >> 4) in (JMP, JZ) and (b & 0xF) == PROG_SIZE - 1 for b in p):
            continue
        q = bytearray([0x00])
        for b in p:
            q.append(((b >> 4) << 4) | ((b & 0xF) + 1) if (b >> 4) in (JMP, JZ) else b)
        f = rng.randint(0, 300)
        a, b = run(p, ins, f), run(bytes(q), ins, f + 1)
        if not ((a.status, a.output, a.state.acc, a.state.mem) == (b.status, b.output, b.state.acc, b.state.mem)
                and b.steps == a.steps + 1 and b.state.pc == (a.state.pc + 1) & 0xF):
            fails.append(f"prog={p.hex()} relocated={bytes(q).hex()} fuel={f}")
    return fails


def t_unwritten_cells(rng, n):
    """I5: a cell that no control-flow-reachable STORE targets is 0 in every reachable state."""
    fails = []
    for _ in range(n):
        p = random_program(rng)
        prog = load(p)
        stored = {prog[pc] & 0xF for pc in reachable(prog) if prog[pc] >> 4 == STORE}
        cells = [c for c in range(MEM_SIZE) if c not in stored]
        if not cells:
            continue
        mc = model_check(p, max_edges=4000, always=" and ".join(f"m{c} == 0" for c in cells))
        if mc.violations:
            fails.append(f"prog={p.hex()} unwritten cells {cells} became non-zero")
    return fails


def t_checker_consistency(rng, n):
    """C1 and C2: the checker's fields never contradict each other, and its state and
    transition counts equal a recount that uses only step()."""
    fails = []
    for _ in range(n):
        p = random_program(rng)
        mc = model_check(p, max_edges=4000)
        if not mc.complete:
            continue
        prog = load(p)
        ok = set(mc.executed_pcs) <= reachable(prog)
        ok = ok and (mc.verdict != "ALWAYS_HALTS" or mc.can_halt)
        ok = ok and (mc.can_halt or mc.verdict == "CAN_LOOP")
        ok = ok and set(mc.branches) <= set(mc.executed_pcs)
        ok = ok and (mc.loop is None or set(mc.loop["cycle_pcs"]) <= set(mc.executed_pcs))
        seen, todo, edges = {State()}, [State()], 0
        while todo:
            s = todo.pop()
            if s.halted:
                continue
            for v in (range(256) if prog[s.pc] >> 4 == IN else (0,)):
                edges += 1
                ns, _o = step(s, prog, v)
                if ns not in seen:
                    seen.add(ns)
                    todo.append(ns)
        if not ok or (len(seen), edges) != (mc.nodes, mc.edges):
            fails.append(f"prog={p.hex()} fields ok={ok} recount nodes/edges "
                         f"{len(seen)}/{edges} vs {mc.nodes}/{mc.edges}")
    return fails


def t_run_shape(rng, n):
    """R2, R3, R4: halted states are parked and absorbing; frame conditions; count bounds."""
    fails = []
    for _ in range(n):
        p, ins = random_program(rng), random_inputs(rng)
        r = run(p, ins, 300)
        prog = load(p)
        if r.status == "HALTED":
            s = r.state
            if prog[s.pc] >> 4 != HALT or step(s, prog, rng.randrange(256)) != (s, None):
                fails.append(f"halted state not parked/absorbing: {p.hex()}")
        used = len(explain(p, ins, 300)["inputs_consumed"])
        if len(r.output) > r.steps or used > r.steps:
            fails.append(f"count bound broken: {p.hex()}")
        s = State(rng.randrange(256), rng.randrange(PROG_SIZE),
                  tuple(rng.randrange(256) for _ in range(MEM_SIZE)), False)
        b = rng.randrange(256)
        ns, o = step(s, bytes([b]) * PROG_SIZE, rng.randrange(256))
        op = b >> 4
        if (ns.mem != s.mem and op != STORE) or \
           (ns.acc != s.acc and op not in (LOAD, ADD, SUB, LDM, ADDM, IN)) or \
           (o is not None and op != OUT):
            fails.append(f"frame condition broken by byte 0x{b:02X}")
    return fails


def t_cost_model(_rng, _n):
    """The exploration cost follows the bytes the program HOLDS, not the INs it executes."""
    fails = []

    def need(cond, msg):
        if not cond:
            fails.append(msg)

    for k in (3, 8):                      # k unsaved INs: 1 + 256 * (k + 2) states
        mc = model_check(assemble("\n".join(["IN"] * k) + "\nOUT\nHALT"))
        need(mc.complete and mc.nodes == 1 + 256 * (k + 2), f"{k} unsaved INs: {mc.nodes} nodes")
    two = assemble("IN\nSTORE 0\nIN\nSTORE 1\nOUT\nHALT")
    mc = model_check(two, max_edges=300_000)
    need(mc.complete and mc.nodes == 262_657 and mc.edges == 262_656, f"two kept bytes: {mc.nodes}/{mc.edges}")
    three = assemble("IN\nSTORE 0\nIN\nSTORE 1\nIN\nSTORE 2\nOUT\nHALT")
    mc = model_check(three, max_edges=300_000)
    need(mc.verdict == "UNKNOWN" and not mc.complete, "three kept bytes should exceed a 300k budget")
    return fails


def selftest(n=3000, seed=1, with_c=True):
    print(f"uvm v{VERSION} self-test")
    print("conformance vectors:")
    total_bad = run_vectors()
    print("properties:")
    rng = random.Random(seed)
    heavy = max(50, n // 3)
    plan = [
        ("ISA tables consistent (132 distinct behaviours)", t_tables, 1),
        ("assembler errors and syntax corners", t_asm_units, 1),
        ("predicate sandbox rejects unsafe expressions", t_predicates_safe, 1),
        ("totality, determinism, bounds, fuel", t_total, n),
        ("canonical form behaves identically", t_canonical, n),
        ("assembler/disassembler round trip", t_asm_roundtrip, n),
        ("validator facts (hand-checked)", t_validator_units, 1),
        ("validator never raises, agrees with run()", t_validator, heavy),
        ("exact model-check facts (hand-checked)", t_modelcheck_units, 1),
        ("model checker vs brute-force simulation + witness replay", t_modelcheck, heavy),
        ("counterexamples replay and are shortest", t_predicates, heavy),
        ("provenance: exact dependence sets (hand-derived)", t_provenance_units, 1),
        ("provenance: explain() vs run() + perturbation", t_provenance, heavy),
        ("invariant R1: fuel only extends a run", t_fuel_prefix, n),
        ("invariant I4: unread / zero-extended / mod-256 inputs are irrelevant", t_input_independence, heavy),
        ("invariant I3: trailing 0x6X bytes equal HALT padding", t_padding, n),
        ("invariant I1+I2: unreachable and never-executed bytes are irrelevant", t_dead_code, heavy),
        ("invariant S1: memory-cell renaming symmetry", t_mem_rename, heavy),
        ("invariant S2: relocation symmetry", t_relocation, n),
        ("invariant I5: unwritten cells stay 0", t_unwritten_cells, heavy),
        ("invariant C1+C2: checker fields consistent, independent recount", t_checker_consistency, heavy),
        ("invariant R2+R3+R4: parked halt, frame conditions, count bounds", t_run_shape, n),
        ("cost model: states follow bytes held, not INs executed (hand-derived)", t_cost_model, 1),
        ("spec tables match the code", t_spec, 1),
    ]
    for label, fn, count in plan:
        res = fn(rng, count)
        if res is None:
            print(f"  skip {label} ({SPEC_NAME} not next to uvm_v0_4.py)")
            continue
        total_bad += len(res)
        print(f"  {'ok  ' if not res else 'FAIL'} {label}" + (f"  [{count} cases]" if count > 1 else ""))
        for line in res[:5]:
            print("       " + line)
    if with_c:
        r = c_difftest(n=max(2000, n), seed=seed + 100)
        if r is None:
            print("  skip generated C port vs Python (no C compiler found)")
        else:
            total_bad += r
            print(f"  {'ok  ' if r == 0 else 'FAIL'} generated C port vs Python")
    print("ALL PASSED" if not total_bad else f"{total_bad} FAILURES")
    return 1 if total_bad else 0


# ==========================================================================
# 13. Command line
# ==========================================================================
DEMO_COUNTDOWN = """
    LOAD 5
loop: OUT
    SUB 1
    JZ done
    JMP loop
done: HALT
"""
DEMO_DATA_DEAD = """
    LOAD 0
    JZ end        ; acc is always 0 here, so this always jumps
    OUT           ; control flow says reachable; the data says never
end: HALT
"""
DEMO_OVERFLOW = """
    IN
    ADD 1
    OUT
    HALT
"""
DEMO_GUARD_LOOP = """
top: IN
    JZ top        ; spins while the input is 0
    HALT
"""


def _read_program(path):
    with open(path) as fh:
        return assemble(fh.read())


def _dump(obj):
    print(json.dumps(obj, indent=2, default=lambda o: asdict(o) if hasattr(o, "__dataclass_fields__") else str(o)))


def _print_findings(findings):
    for x in findings:
        print(x)


def _print_violations(mc):
    for v in mc.violations:
        what = f"state property '{v.expr}' fails" if v.kind == "always" else \
            f"emitted value breaks '{v.expr}' (OUT emits {v.value})"
        print(f"  VIOLATION: {what}")
        print(f"    shortest path: inputs {_fmt_list(v.inputs)} after {v.steps} steps, pcs {_fmt_list(v.pcs, 20)}")
        print(f"    at: acc={v.state['acc']} pc={v.state['pc']}")


def cmd_demo():
    def banner(t):
        print("\n" + "=" * 70 + "\n" + t + "\n" + "=" * 70)

    banner("1. Assemble, check, run: a countdown")
    prog = assemble(DEMO_COUNTDOWN)
    print(disassemble(prog))
    _print_findings(validate(prog))
    r = run(prog)
    print(f"output {r.output}, {r.status} in {r.steps} steps")

    banner("2. Why every output is what it is (causal explanation)")
    ex = explain(prog)
    last = ex["outputs"][-1]
    print(f"last output = {last['value']} (step {last['step']}); it depends on exactly these steps:")
    for c in last["caused_by"]:
        print(f"    step {c['step']:2d}  pc {c['pc']}  {c['instr']}")

    banner("3. Dead code that only the DATA reveals")
    prog = assemble(DEMO_DATA_DEAD)
    print("(a control-flow-only validator sees nothing wrong with this program)")
    _print_findings(validate(prog))

    banner("4. Proving a property over ALL 256 inputs, with the shortest counterexample")
    prog = assemble(DEMO_OVERFLOW)
    mc = model_check(prog, out_always="out != 0")
    print("claim: 'OUT never emits 0' for IN; ADD 1; OUT")
    print(f"explored {mc.nodes} states / {mc.edges} transitions, verdict {mc.verdict}")
    _print_violations(mc)

    banner("5. Termination for every input stream, with a witness when it can loop")
    prog = assemble(DEMO_GUARD_LOOP)
    _print_findings(validate(prog))
    return 0


def main(argv):
    ap = argparse.ArgumentParser(prog="uvm_v0_4.py", description=f"Universal Bytecode VM v{VERSION}")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("selftest", help="conformance vectors + property tests + C differential test")
    p.add_argument("--n", type=int, default=3000)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--no-c", action="store_true")
    sub.add_parser("demo", help="guided tour of what the tools can prove")
    p = sub.add_parser("run", help="run a program")
    p.add_argument("file")
    p.add_argument("--in", dest="inputs", type=int, nargs="*", default=None)
    p.add_argument("--fuel", type=int, default=10_000)
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("check", help="validator with exact all-input termination analysis")
    p.add_argument("file")
    p.add_argument("--allow-nonterminating", action="store_true")
    p.add_argument("--max-edges", type=int, default=500_000)
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("verify", help="prove properties over every possible input")
    p.add_argument("file")
    p.add_argument("--always", help="state property, e.g. \"acc != 255\" (names: acc pc m0..m15)")
    p.add_argument("--out", dest="out_always", help="emitted-value property, e.g. \"out <= 5\" (names: out pc)")
    p.add_argument("--max-edges", type=int, default=500_000)
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("explain", help="which instructions caused each output")
    p.add_argument("file")
    p.add_argument("--in", dest="inputs", type=int, nargs="*", default=[])
    p.add_argument("--fuel", type=int, default=10_000)
    p.add_argument("--trace", action="store_true")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("dis", help="disassemble")
    p.add_argument("file")
    p.add_argument("--asm", action="store_true", help="emit re-assemblable source")
    sub.add_parser("vectors", help="conformance vectors as JSON")
    p = sub.add_parser("isa", help="the instruction table")
    p.add_argument("--json", action="store_true")
    sub.add_parser("emit-c", help="generate the C port")
    p = sub.add_parser("difftest", help="compile the C port and compare it to Python")
    p.add_argument("--n", type=int, default=5000)
    p.add_argument("--seed", type=int, default=7)
    p = sub.add_parser("spec-sync", help="regenerate the generated tables inside the spec")
    p.add_argument("path", nargs="?", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), SPEC_NAME))
    p.add_argument("--check", action="store_true", help="only report drift")

    a = ap.parse_args(argv[1:])
    if not a.cmd:
        ap.print_help()
        return 0

    try:
        if a.cmd == "selftest":
            return selftest(a.n, a.seed, with_c=not a.no_c)
        if a.cmd == "demo":
            return cmd_demo()
        if a.cmd == "vectors":
            print(vectors_json())
            return 0
        if a.cmd == "isa":
            if a.json:
                _dump([asdict(o) for o in ISA])
            else:
                print(isa_markdown())
            return 0
        if a.cmd == "emit-c":
            sys.stdout.write(emit_c())
            return 0
        if a.cmd == "difftest":
            r = c_difftest(a.n, a.seed)
            if r is None:
                print("no C compiler found (looked for cc, gcc, clang)")
                return 2
            return 1 if r else 0
        if a.cmd == "spec-sync":
            if a.check:
                stale = spec_drift(a.path)
                print("spec is in sync" if not stale else "out of date: " + ", ".join(stale))
                return 1 if stale else 0
            spec_sync(a.path)
            print(f"updated {a.path}")
            return 0

        prog = _read_program(a.file)
        if a.cmd == "dis":
            print(to_asm(prog) if a.asm else disassemble(prog), end="" if a.asm else "\n")
            return 0
        if a.cmd == "run":
            if a.inputs is not None:
                r = run(prog, a.inputs, a.fuel)
                if a.json:
                    _dump(r.to_dict())
                else:
                    for o in r.output:
                        print(o)
                    print(f"[{r.status} after {r.steps} steps]", file=sys.stderr)
                return 0

            def ask():
                try:
                    return int(input("IN> "), 0)
                except (ValueError, EOFError):
                    return 0
            r = run(prog, fuel=a.fuel, input_fn=ask, on_output=print)
            print(f"[{r.status} after {r.steps} steps]", file=sys.stderr)
            return 0
        if a.cmd == "check":
            findings, mc = validate_full(prog, a.max_edges, a.allow_nonterminating)
            if a.json:
                _dump({"findings": findings, "model": mc})
            else:
                _print_findings(findings)
            return 1 if any(x.level == "ERROR" for x in findings) else 0
        if a.cmd == "verify":
            mc = model_check(prog, a.max_edges, a.always, a.out_always)
            if a.json:
                _dump(mc)
            else:
                exact = "exact" if mc.complete else "PARTIAL: budget exhausted"
                print(f"termination : {mc.verdict}  ({exact}; {mc.nodes} states, {mc.edges} transitions)")
                if mc.loop:
                    print(f"  witness   : {_loop_text(mc.loop)}")
                print(f"can halt    : {'yes' if mc.can_halt else ('no' if mc.complete else 'not observed')}")
                print(f"executes pcs: {_fmt_list(mc.executed_pcs, 16)}")
                for pc, br in mc.branches.items():
                    state = "both ways" if br["taken"] and br["fell"] else ("always jumps" if br["taken"] else "never jumps")
                    print(f"  JZ at pc {pc}: {state}")
                print(f"OUT emits   : {_fmt_values(mc.out_values) if mc.out_values else 'nothing'}")
                if a.always or a.out_always:
                    if mc.violations:
                        _print_violations(mc)
                    elif mc.complete:
                        print("properties  : HOLD on every reachable state (proved)")
                    else:
                        print("properties  : no violation found, but exploration was partial")
            return 1 if mc.violations else 0
        if a.cmd == "explain":
            ex = explain(prog, a.inputs, a.fuel, keep_trace=a.trace)
            if a.json:
                _dump(ex)
                return 0
            if a.trace:
                for t in ex["trace"]:
                    extra = f"  -> OUT {t['out']}" if t["out"] is not None else ""
                    print(f"step {t['step']:3d}  pc {t['pc']:2d}  {t['instr']:<8} acc {t['acc_before']:3d} -> {t['acc_after']:3d}{extra}")
                print()
            print(f"{ex['status']} after {ex['steps']} steps; inputs consumed {ex['inputs_consumed']}")
            for o in ex["outputs"]:
                print(f"out[{o['index']}] = {o['value']}  (step {o['step']}, pc {o['pc']})")
                print("    depends on: " + "; ".join(f"t{c['step']} pc{c['pc']} {c['instr']}" for c in o["caused_by"]))
            if ex["decisions"]:
                print("branch decisions: " + ", ".join(
                    f"t{d['step']} pc{d['pc']} {'jumped' if d['taken'] else 'fell through'}" for d in ex["decisions"]))
            return 0
    except (AsmError, PredicateError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
