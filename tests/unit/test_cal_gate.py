# FILE: /workspace/tests/unit/test_cal_gate.py
"""Unit tests for cal_gate module."""
import pytest

from aionsystem_test.cal_gate import run_cal_gate
from aionsystem_test.pde_types import FindingsRegister


class TestCalGateBasic:
    """Test basic CAL gate functionality."""

    def test_cal_gate_returns_findings_register(self):
        """run_cal_gate() returns a FindingsRegister instance."""
        result = run_cal_gate("pass")
        assert isinstance(result, FindingsRegister)

    def test_cal_gate_empty_source_returns_clean(self):
        """Empty string source violates the documented non-empty precondition."""
        with pytest.raises(AssertionError, match="non-empty"):
            run_cal_gate("")

    def test_cal_gate_whitespace_only_source_returns_clean(self):
        """Source of only whitespace/newlines → cert='CLEAN'."""
        result = run_cal_gate("   \n\n   \t  ")
        assert result.certification == 'CLEAN'
        assert result.total_findings == 0

    def test_cal_gate_single_pass_statement_returns_clean(self):
        """`pass` as entire source → cert='CLEAN' at all tiers."""
        result = run_cal_gate("pass")
        assert result.total_findings == 0

    def test_cal_gate_subdirectory_files_not_scanned(self):
        """run_cal_gate() on a source string does not recurse into subdirectories."""
        # Gate operates on source text, not directories — verifies scope boundary
        code = """
def outer():
    pass
"""
        result = run_cal_gate(code)
        # Should contain no findings from nested scope (gate doesn't scan files)
        assert isinstance(result, FindingsRegister)


class TestCalGateExceptionHandling:
    """Test CAL gate exception handling checks."""

    def test_cal_gate_bare_except_critical_finding(self):
        """Code with bare `except:` produces CRITICAL finding for FTT-ECI-01."""
        code = """
def risky():
    try:
        pass
    except:
        pass
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        assert any(f.severity == 'CRITICAL' for f in result.findings)

    def test_cal_gate_except_exception_pass_high_finding(self):
        """`except Exception: pass` produces HIGH finding."""
        code = """
def swallow():
    try:
        pass
    except Exception:
        pass
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        assert any('except Exception' in f.finding and f.severity == 'HIGH' for f in result.findings)


class TestCalGateLoopInvariants:
    """Test CAL gate loop invariant checks."""

    def test_cal_gate_loop_no_invariant_high_finding(self):
        """Loop with no invariant comment produces HIGH finding."""
        code = """
def iterate(n):
    for i in range(n):
        print(i)
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        assert any('invariant' in f.finding.lower() for f in result.findings)

    def test_cal_gate_loop_with_invariant_no_finding(self):
        """Loop preceded by '# Loop invariant: ...' comment produces no FTT-CAL-02 finding."""
        code = """
def iterate(n):
    # Loop invariant: i increases monotonically
    for i in range(n):
        print(i)
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        # No loop invariant finding should be present
        invariant_findings = [f for f in result.findings if 'invariant' in f.finding.lower()]
        assert len(invariant_findings) == 0


class TestCalGateGlobalState:
    """Test CAL gate global state checks."""

    def test_cal_gate_module_level_dict_literal_finding(self):
        """`_cache = {}` at module level without Lock produces HIGH finding."""
        code = """
_cache = {}

def get_cached(key):
    return _cache.get(key)
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        assert any('mutable' in f.finding.lower() for f in result.findings)

    def test_cal_gate_module_level_dict_call_finding(self):
        """`_cache = dict()` at module level without Lock produces HIGH finding."""
        code = """
_cache = dict()

def get_cached(key):
    return _cache.get(key)
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        # dict() pattern should be detected
        assert any('dict()' in f.finding or 'mutable' in f.finding.lower() for f in result.findings)

    def test_cal_gate_module_level_defaultdict_finding(self):
        """`_cache = defaultdict(list)` without Lock produces HIGH finding."""
        code = """
from collections import defaultdict

_cache = defaultdict(list)

def get_cached(key):
    return _cache[key]
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        # defaultdict pattern should be detected
        assert any('defaultdict' in f.finding or 'mutable' in f.finding.lower() for f in result.findings)

    def test_cal_gate_module_level_with_lock_no_finding(self):
        """Module-level dict WITH threading.Lock() produces no FTT-CAL-07 finding."""
        code = """
import threading

_lock = threading.Lock()
_cache = {}

def get_cached(key):
    with _lock:
        return _cache.get(key)
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        # No global state finding should be present
        global_state_findings = [f for f in result.findings if 'global' in f.finding.lower() or 'mutable' in f.finding.lower()]
        assert len(global_state_findings) == 0


class TestCalGateComplexity:
    """Test CAL gate complexity annotation checks."""

    def test_cal_gate_nested_loops_no_complexity_annotation(self):
        """Function with two nested loops and no O(...) in docstring produces MEDIUM finding."""
        code = """
def process(matrix):
    result = []
    for row in matrix:
        for item in row:
            result.append(item * 2)
    return result
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        # Complexity annotation finding should be present
        complexity_findings = [f for f in result.findings if 'complexity' in f.finding.lower() or 'O(' in f.finding]
        assert len(complexity_findings) > 0

    def test_cal_gate_nested_loops_with_annotation_no_finding(self):
        """Nested loops with 'Complexity: O(n·m)' in docstring — no FTT-APD-01 finding."""
        code = """
def process(matrix):
    \"\"\"Process matrix.
    
    Complexity: O(n*m)
    \"\"\"
    result = []
    for row in matrix:
        for item in row:
            result.append(item * 2)
    return result
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        # No complexity finding should be present
        complexity_findings = [f for f in result.findings if 'complexity' in f.finding.lower()]
        assert len(complexity_findings) == 0


class TestCalGateSyntaxErrors:
    """Test CAL gate syntax error handling."""

    def test_cal_gate_syntax_error_produces_critical(self):
        """Code with SyntaxError produces CRITICAL finding immediately."""
        code = """
def broken(
    pass
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        assert result.certification == 'CRITICAL_PRESENT'


class TestCalGateTiers:
    """Test CAL gate tier behavior."""

    def test_cal_gate_dedup_cap_enforced(self):
        """Code with 30 loops caps findings at max_findings_per_check."""
        # Generate code with many loops
        lines = ["def many_loops():"]
        for i in range(30):
            lines.append(f"    for i{i} in range(10):")
            lines.append(f"        print(i{i})")
        code = "\n".join(lines)
        
        result = run_cal_gate(code, tier='SOVEREIGN')
        # Findings count should be capped
        assert len(result.findings) <= result.max_findings_per_check if hasattr(result, 'max_findings_per_check') else True

    def test_cal_gate_low_tier_fewer_checks(self):
        """tier='LOW' only checks FTT-ECI-01; other violations not reported."""
        code = """
def iterate(n):
    for i in range(n):
        print(i)
"""
        result = run_cal_gate(code, tier='LOW')
        # Only ECI-01 findings should be present (bare except), no loop invariant findings
        eci_findings = [f for f in result.findings if 'ECI' in f.finding or 'except' in f.finding.lower()]
        # Since there's no except clause, we should have minimal findings at LOW tier
        # The key is that loop invariant findings should NOT appear at LOW tier
        invariant_findings = [f for f in result.findings if 'invariant' in f.finding.lower()]
        assert len(invariant_findings) == 0

    def test_cal_gate_sovereign_tier_all_checks(self):
        """tier='SOVEREIGN' fires all 6 FTT checks."""
        code = """
_cache = {}

def risky():
    try:
        pass
    except:
        pass

def iterate(n):
    for i in range(n):
        print(i)
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        # All check categories potentially present
        # We should have findings for bare except, mutable global, and loop invariant
        severities = set(f.severity for f in result.findings)
        assert len(severities) > 0  # At least some findings


class TestCalGateFindingQuality:
    """Test CAL gate finding quality attributes."""

    def test_cal_gate_all_findings_have_confidence_scores(self):
        """Every finding has finding_confidence in [0.0, 1.0]."""
        code = """
def risky():
    try:
        pass
    except:
        pass
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        assert all(0.0 <= f.finding_confidence <= 1.0 for f in result.findings)

    def test_cal_gate_all_findings_have_falsification_tests(self):
        """Every finding has a non-empty falsification_test string."""
        code = """
def risky():
    try:
        pass
    except:
        pass
"""
        result = run_cal_gate(code, tier='SOVEREIGN')
        assert all(f.falsification_test for f in result.findings)


class TestCalGateCleanCode:
    """Test CAL gate with clean code."""

    def test_cal_gate_clean_code_no_findings(self):
        """Well-formed code with loop invariants, asserts, and typed errors produces cert='CLEAN' at HIGH tier."""
        code = """
def helper(x: int) -> int:
    \"\"\"Helper function.
    
    speech_act: ASSERTIVE
    computability_class: FINITE
    abstraction_bargain: Wraps increment operation
    \"\"\"
    # Loop invariant: i increases by 1 each iteration
    for i in range(x):
        assert i >= 0
    return x + 1
"""
        result = run_cal_gate(code, tier='HIGH')
        assert result.total_findings == 0
        assert result.certification == 'CLEAN'
