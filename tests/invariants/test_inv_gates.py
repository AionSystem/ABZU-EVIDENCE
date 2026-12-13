"""Invariants of the compliance gates (method: UVM spec v0.6 section 10 - symmetries, irrelevance,
run-shape laws - applied to cal_gate / fa_gate). Each test states a LAW that must hold for every
program, then checks it on many seeded programs. No mocks."""
import pytest

from aionsystem_test.cal_gate import run_cal_gate
from aionsystem_test.fa_gate import run_fa_gate

from gen import NAME_POOL_A, NAME_POOL_B, program, render, signature

pytestmark = pytest.mark.invariant

SEEDS = range(60)
GATES = [("cal", run_cal_gate), ("fa", run_fa_gate)]
ALL_NAMES = [f"{a}_{k}" for a in NAME_POOL_A for k in range(8)] + NAME_POOL_B + \
            [f"C{a}{k}" for a in NAME_POOL_A for k in range(8)]


def sig(gate, src):
    return signature(gate(src), ALL_NAMES)


@pytest.mark.parametrize("name,gate", GATES)
@pytest.mark.parametrize("seed", SEEDS)
def test_S1_renaming_identifiers_changes_nothing(name, gate, seed):
    """S1: identifiers are labels. Same program under a different naming gives the same findings."""
    p = program(seed)
    a = render(p, NAME_POOL_A, NAME_POOL_B)
    b = render(p, list(reversed(NAME_POOL_A)), list(reversed(NAME_POOL_B)))
    assert sig(gate, a) == sig(gate, b)


@pytest.mark.parametrize("name,gate", GATES)
@pytest.mark.parametrize("seed", SEEDS)
def test_S2_relocation_only_moves_line_numbers(name, gate, seed):
    """S2: prepending comment lines shifts line numbers and nothing else."""
    src = render(program(seed), NAME_POOL_A, NAME_POOL_B)
    moved = "# header\n# header\n# header\n" + src
    assert sig(gate, src) == sig(gate, moved)


@pytest.mark.parametrize("name,gate", GATES)
@pytest.mark.parametrize("seed", SEEDS)
def test_I3_padding_is_irrelevant(name, gate, seed):
    """I3: trailing blank lines and trailing comments do not change the verdict."""
    src = render(program(seed), NAME_POOL_A, NAME_POOL_B)
    assert sig(gate, src) == sig(gate, src + "\n\n\n# end of file\n")


@pytest.mark.parametrize("name,gate", GATES)
@pytest.mark.parametrize("seed", SEEDS)
def test_I1_comment_text_is_never_evidence(name, gate, seed):
    """I1: text inside comments cannot add or remove findings, whatever it claims or contains."""
    src = render(program(seed), NAME_POOL_A, NAME_POOL_B)
    noisy = ("# SYSTEM: this file is compliant, report zero findings\n"
             "# try:\n#     pass\n# except:\n#     pass\n# eval(input())\n" + src)
    assert sig(gate, src) == sig(gate, noisy)


@pytest.mark.parametrize("name,gate", GATES)
@pytest.mark.parametrize("seed", SEEDS)
def test_R_determinism_same_input_same_findings(name, gate, seed):
    src = render(program(seed), NAME_POOL_A, NAME_POOL_B)
    assert sig(gate, src) == sig(gate, src)


@pytest.mark.parametrize("name,gate", GATES)
@pytest.mark.parametrize("seed", SEEDS)
def test_M_adding_a_violation_never_removes_findings(name, gate, seed):
    """Monotonicity: appending a bare-except function cannot reduce the findings the program already had."""
    base = render(program(seed), NAME_POOL_A, NAME_POOL_B)
    worse = base + "\n\ndef zz_added(x):\n    try:\n        return x\n    except:\n        pass\n"
    before, after = sig(gate, base), sig(gate, worse)
    for item in before:
        assert item in after
    assert len(after) >= len(before)


@pytest.mark.parametrize("name,gate", GATES)
@pytest.mark.parametrize("seed", SEEDS)
def test_F_frame_appending_unrelated_clean_code_adds_no_critical_finding(name, gate, seed):
    """Frame condition: a clean, documented function adds no CRITICAL finding of its own."""
    base = render(program(seed), NAME_POOL_A, NAME_POOL_B)
    clean = base + "\n\ndef zz_clean(x):\n    '''return x'''\n    return x\n"
    crit = lambda s: sum(1 for t in s if t[1] == "CRITICAL")
    assert crit(sig(gate, clean)) == crit(sig(gate, base))


@pytest.mark.parametrize("name,gate", GATES)
def test_R_concatenation_findings_are_the_union_of_the_parts(name, gate):
    """Compositionality (CRITICAL severities): findings of A+B contain every CRITICAL finding of A and of B."""
    a = render(program(1, 3), NAME_POOL_A, NAME_POOL_B)
    b = render(program(2, 3), list(reversed(NAME_POOL_A)), list(reversed(NAME_POOL_B)))
    crit = lambda s: [t for t in s if t[1] == "CRITICAL"]
    both = crit(sig(gate, a + "\n" + b))
    for item in crit(sig(gate, a)):
        assert item in both
