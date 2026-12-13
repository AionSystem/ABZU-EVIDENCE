"""Seeded generators for invariant tests. Pure Python, no mocks."""
import random
import re

NAME_POOL_A = ["alpha", "bravo", "charlie", "delta", "echo", "foxtrot", "golf", "hotel", "india", "juliet"]
NAME_POOL_B = ["w1", "w2", "w3", "w4", "w5", "w6", "w7", "w8", "w9", "w10"]

# (template, uses names) - {f} function name, {a} {b} variable names. Mix of clean and dirty code.
TEMPLATES = [
    "def {f}({a}):\n    return {a} + 1\n",
    "def {f}({a}, {b}):\n    '''add'''\n    return {a} + {b}\n",
    "def {f}({a}):\n    try:\n        return {a}\n    except:\n        pass\n",
    "def {f}({a}, items=[]):\n    items.append({a})\n    return items\n",
    "def {f}({a}):\n    if {a}:\n        if {a} > 1:\n            if {a} > 2:\n                if {a} > 3:\n                    return 1\n    return 0\n",
    "def {f}({a}, {b}, c, d, e, g, h, i):\n    return {a}\n",
    "COUNTER = 0\n\ndef {f}():\n    global COUNTER\n    COUNTER += 1\n    return COUNTER\n",
    "def {f}({a}):\n    for {b} in range({a}):\n        print({b})\n",
    "class {F}:\n    def {f}(self, {a}):\n        return {a}\n",
    "def {f}({a}):\n    assert {a} > 0\n    return {a}\n",
    "def {f}({a}):\n    return eval({a})\n",
]


def render(rng_state, names_a, names_b):
    """rng_state: list of template indices. Returns python source."""
    out = []
    for k, t in enumerate(rng_state):
        out.append(TEMPLATES[t].format(f=f"{names_a[k % len(names_a)]}_{k}", F=f"C{names_a[k % len(names_a)]}{k}",
                                       a=names_b[k % len(names_b)], b=names_b[(k + 3) % len(names_b)]))
    return "\n".join(out)


def program(seed, n=None):
    r = random.Random(seed)
    n = n or r.randint(1, 6)
    return [r.randrange(len(TEMPLATES)) for _ in range(n)]


def signature(register, names=()):
    """Order-free multiset of findings, ignoring uuids, line numbers and chosen identifiers."""
    sig = []
    for f in register.findings:
        text = f.finding
        for nm in names:
            text = text.replace(nm, "ID")
        text = re.sub(r"\d+", "N", text)
        region = f.artifact_region
        for nm in names:
            region = region.replace(nm, "ID")
        region = re.sub(r"\d+", "N", region)
        sig.append((f.domain, f.severity, f.variant, f.channel, text, region))
    return sorted(sig)
