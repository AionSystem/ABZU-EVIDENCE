#!/usr/bin/env python3
"""Mutation check for uvm_v0_4.py: does the test suite notice when the code is wrong?

A passing test suite proves little unless it can also FAIL. This script copies
uvm_v0_4.py, injects one deliberate bug at a time, runs `uvm_v0_4.py selftest` on the
copy, and reports whether the suite caught it. A mutant that SURVIVES means a
hole in the tests (or an equivalent mutant), and the script exits non-zero.

Usage:  python mutation_check.py [--n 600]
Needs uvm_v0_4.py next to this file. Takes roughly a minute.
"""
import argparse
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

# (description, text to find in uvm_v0_4.py, replacement, needs the C compiler test)
MUTANTS = [
    # --- the machine itself ---
    ("step: SUB loses its mod 256",
     "acc = (acc - arg) & 0xFF\n    elif op == OUT:", "acc = (acc - arg)\n    elif op == OUT:", False),
    ("step: ADD loses its mod 256",
     "        acc = (acc + arg) & 0xFF\n    elif op == STORE:", "        acc = (acc + arg)\n    elif op == STORE:", False),
    ("step: JZ jumps when acc != 0",
     "        if acc == 0:\n            pc = arg", "        if acc != 0:\n            pc = arg", False),
    ("step: reserved opcodes act as HALT",
     "    elif op == HALT:\n        halted, pc", "    elif op == HALT or op > IN:\n        halted, pc", False),
    ("step: HALT lets pc advance",
     "halted, pc = True, s.pc ", "halted = True ", False),
    ("step: IN does not reduce mod 256",
     "acc = inp & 0xFF ", "acc = inp ", False),
    # --- the exact model checker ---
    ("model_check: IN only explores 0..127",
     "values = range(256) if op == IN", "values = range(128) if op == IN", False),
    ("model_check: never detects cycles",
     "        elif color[v] == 1:\n            pos =", "        elif False:\n            pos =", False),
    ("model_check: ignores which way JZ went",
     "(taken if s.acc == 0 else fell).add(s.pc)", "fell.add(s.pc)", False),
    ("model_check: violation cap shared across kinds",
     "sum(1 for x in violations if x.kind == kind) >= max_violations", "len(violations) >= max_violations", False),
    ("model_check: halted state gets a self-loop",
     "            succ.append(())\n            i += 1\n            continue",
     "            succ.append((i,))\n            i += 1\n            continue", False),
    # --- causal explanation ---
    ("explain: ADD forgets earlier causes",
     "acc_c = acc_c | here\n        elif op == STORE", "acc_c = here\n        elif op == STORE", False),
    ("explain: LDM forgets memory causes",
     "acc_c = mem_c[arg] | here\n        elif op == ADDM", "acc_c = here\n        elif op == ADDM", False),
    ("explain: STORE forgets accumulator causes",
     "mem_c[arg] = acc_c | here", "mem_c[arg] = here", False),
    ("explain: IN keeps stale causes",
     "        elif op == IN:\n            acc_c = here", "        elif op == IN:\n            acc_c = acc_c | here", False),
    ("explain: OUT omits its own step",
     '"caused_by": sorted(acc_c | here)})', '"caused_by": sorted(acc_c)})', False),
    # --- tooling ---
    ("to_asm drops .byte",
     'text = f".byte 0x{b:02X}"', 'text = "NOP"', False),
    ("canonical form keeps HALT operand bits",
     "        return op << 4                   # operand bits are don't-care", "        return byte", False),
    ("validate: wrap warning ignores reachability",
     "if 15 in reach and prog[15] >> 4 not in (JMP, HALT):", "if prog[15] >> 4 not in (JMP, HALT):", False),
    # --- invariants (v0.4) ---
    ("step: a halted machine does not stay put",
     "    if s.halted:\n        return s, None\n    byte = prog[s.pc]",
     "    if s.halted:\n        return State(s.acc, (s.pc + 1) & 0xF, s.mem, True), None\n    byte = prog[s.pc]", False),
    ("model_check: counts one transition twice",
     "            edges += 1\n            ns, o = step(s, prog, v)", "            edges += 2\n            ns, o = step(s, prog, v)", False),
    ("reachable: JZ ignores its fall-through",
     "        elif op == JZ:\n            nxt = {arg, (pc + 1) & 0xF}", "        elif op == JZ:\n            nxt = {arg}", False),
    # --- the generated C port ---
    ("C port: ADD loses its mask",
     '"acc = (acc + arg) & 0xFF;"),', '"acc = (acc + arg);"),', True),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=600, help="random cases per property group")
    a = ap.parse_args()
    with open(os.path.join(HERE, "uvm_v0_4.py")) as fh:
        src = fh.read()

    survived, skipped = [], []
    with tempfile.TemporaryDirectory() as d:
        mutant_path = os.path.join(d, "uvm_v0_4.py")
        for desc, old, new, needs_c in MUTANTS:
            if src.count(old) != 1:
                skipped.append(desc)
                print(f"SKIP      {desc}  (pattern not found exactly once; uvm_v0_4.py has changed)")
                continue
            with open(mutant_path, "w") as fh:
                fh.write(src.replace(old, new, 1))
            cmd = [sys.executable, mutant_path, "selftest", "--n", str(a.n)]
            if not needs_c:
                cmd.append("--no-c")
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
            first = next((ln.strip() for ln in p.stdout.splitlines()
                          if "FAIL" in ln and "FAILURES" not in ln), "")
            if p.returncode != 0:
                print(f"CAUGHT    {desc}\n            by: {first[5:90]}")
            else:
                survived.append(desc)
                print(f"SURVIVED  {desc}")
    total = len(MUTANTS) - len(skipped)
    print(f"\n{total - len(survived)} of {total} injected bugs were caught"
          + (f"; {len(skipped)} skipped" if skipped else ""))
    return 1 if survived else 0


if __name__ == "__main__":
    sys.exit(main())
