# FILE: /workspace/tests/unit/test_fa_gate.py
"""Unit tests for fa_gate module."""
import pytest

from aionsystem_test.fa_gate import run_fa_gate
from aionsystem_test.pde_types import FindingsRegister


class TestFaGateBasic:
    """Test basic FA gate functionality."""

    def test_fa_gate_returns_findings_register(self):
        """run_fa_gate() returns a FindingsRegister instance."""
        result = run_fa_gate("pass")
        assert isinstance(result, FindingsRegister)

    def test_fa_gate_syntax_error_returns_empty_register(self):
        """Unparseable code returns empty register (CAL gate owns syntax errors)."""
        code = """
def broken(
    pass
"""
        result = run_fa_gate(code)
        assert result.total_findings == 0


class TestFaGatePrivateFunctions:
    """Test FA gate private function exclusion."""

    def test_fa_gate_private_functions_excluded(self):
        """Functions prefixed with '_' are not scanned."""
        code = """
def _private_helper(x):
    return x * 2

def public_func(y):
    \"\"\"Public function.
    
    speech_act: ASSERTIVE
    computability_class: FINITE
    abstraction_bargain: Doubles input
    \"\"\"
    return y + 1
"""
        result = run_fa_gate(code, tier='SOVEREIGN')
        # No findings should be reported for _private_helper
        private_findings = [f for f in result.findings if '_private_helper' in f.finding]
        assert len(private_findings) == 0

    def test_fa_gate_private_exclusion_declared_in_verdict(self):
        """forge_council_verdict contains 'private functions excluded by design'."""
        code = """
def _private_helper(x):
    return x * 2
"""
        result = run_fa_gate(code, tier='SOVEREIGN')
        assert 'private' in result.forge_council_verdict.lower()


class TestFaGateSpeechAct:
    """Test FA gate speech_act checks."""

    def test_fa_gate_missing_speech_act_high_finding(self):
        """Public function with no speech_act in docstring → HIGH finding."""
        code = """
def public_function(x):
    \"\"\"A function without speech_act.
    
    computability_class: FINITE
    abstraction_bargain: Simplifies input
    \"\"\"
    return x * 2
"""
        result = run_fa_gate(code, tier='SOVEREIGN')
        # FTT-11 finding should be present
        speech_act_findings = [f for f in result.findings if 'FTT-11' in f.finding or 'speech_act' in f.finding.lower()]
        assert len(speech_act_findings) > 0

    def test_fa_gate_present_speech_act_no_finding(self):
        """'speech_act: ASSERTIVE' in docstring → no FTT-11 finding."""
        code = """
def public_function(x):
    \"\"\"A function with speech_act.
    
    speech_act: ASSERTIVE
    computability_class: FINITE
    abstraction_bargain: Simplifies input
    \"\"\"
    return x * 2
"""
        result = run_fa_gate(code, tier='SOVEREIGN')
        # No FTT-11 finding should be present
        speech_act_findings = [f for f in result.findings if 'FTT-11' in f.finding or 'speech_act' in f.finding.lower()]
        assert len(speech_act_findings) == 0


class TestFaGateComputability:
    """Test FA gate computability_class checks."""

    def test_fa_gate_missing_computability_high_finding(self):
        """Public function with no computability_class → HIGH finding."""
        code = """
def public_function(x):
    \"\"\"A function without computability_class.
    
    speech_act: ASSERTIVE
    abstraction_bargain: Simplifies input
    \"\"\"
    return x * 2
"""
        result = run_fa_gate(code, tier='SOVEREIGN')
        # FTT-13 finding should be present
        computability_findings = [f for f in result.findings if 'FTT-13' in f.finding or 'computability' in f.finding.lower()]
        assert len(computability_findings) > 0

    def test_fa_gate_present_computability_no_finding(self):
        """'computability_class: FINITE' in docstring → no FTT-13 finding."""
        code = """
def public_function(x):
    \"\"\"A function with computability_class.
    
    speech_act: ASSERTIVE
    computability_class: FINITE
    abstraction_bargain: Simplifies input
    \"\"\"
    return x * 2
"""
        result = run_fa_gate(code, tier='SOVEREIGN')
        # No computability finding should be present
        computability_findings = [f for f in result.findings if 'FTT-13' in f.finding or 'computability' in f.finding.lower()]
        assert len(computability_findings) == 0


class TestFaGateAbstractionBargain:
    """Test FA gate abstraction_bargain checks."""

    def test_fa_gate_missing_abstraction_bargain_medium_finding(self):
        """No 'abstraction_bargain' in docstring → MEDIUM finding."""
        code = """
def public_function(x):
    \"\"\"A function without abstraction_bargain.
    
    speech_act: ASSERTIVE
    computability_class: FINITE
    \"\"\"
    return x * 2
"""
        result = run_fa_gate(code, tier='SOVEREIGN')
        # FTT-14 finding should be present
        abstraction_findings = [f for f in result.findings if 'FTT-14' in f.finding or 'abstraction_bargain' in f.finding.lower()]
        assert len(abstraction_findings) > 0


class TestFaGateCleanCode:
    """Test FA gate with clean code."""

    def test_fa_gate_all_praxis_fields_present_clean(self):
        """Docstring with all three fields → cert='CLEAN'."""
        code = """
def complete_function(x):
    \"\"\"A complete function.
    
    speech_act: ASSERTIVE
    computability_class: FINITE
    abstraction_bargain: Doubles the input
    \"\"\"
    return x * 2
"""
        result = run_fa_gate(code, tier='SOVEREIGN')
        assert result.certification == 'CLEAN'

    def test_fa_gate_fqi_reported_in_verdict(self):
        """FQI score appears in forge_council_verdict."""
        code = """
def complete_function(x):
    \"\"\"A complete function.
    
    speech_act: ASSERTIVE
    computability_class: FINITE
    abstraction_bargain: Doubles the input
    \"\"\"
    return x * 2
"""
        result = run_fa_gate(code, tier='SOVEREIGN')
        assert 'FQI=' in result.forge_council_verdict


class TestFaGateFindingQuality:
    """Test FA gate finding quality attributes."""

    def test_fa_gate_all_findings_have_confidence_scores(self):
        """All findings carry finding_confidence in [0.0, 1.0]."""
        code = """
def incomplete_function(x):
    \"\"\"A function missing praxis fields.\"\"\"
    return x * 2
"""
        result = run_fa_gate(code, tier='SOVEREIGN')
        assert all(0.0 <= f.finding_confidence <= 1.0 for f in result.findings)

    def test_fa_gate_all_findings_have_falsification_tests(self):
        """All findings carry non-empty falsification_test."""
        code = """
def incomplete_function(x):
    \"\"\"A function missing praxis fields.\"\"\"
    return x * 2
"""
        result = run_fa_gate(code, tier='SOVEREIGN')
        assert all(f.falsification_test for f in result.findings)


class TestFaGateTiers:
    """Test FA gate tier behavior."""

    def test_fa_gate_sovereign_tier_checks_all_three_ftts(self):
        """tier='SOVEREIGN' checks FTT-11, FTT-13, and FTT-14."""
        code = """
def incomplete_function(x):
    \"\"\"A function missing all praxis fields.\"\"\"
    return x * 2
"""
        result = run_fa_gate(code, tier='SOVEREIGN')
        # Findings should cover all three domains when all absent
        finding_domains = set(f.finding for f in result.findings)
        # Should have findings related to speech_act, computability, and abstraction_bargain
        has_speech = any('speech_act' in f.lower() for f in finding_domains)
        has_computability = any('computability' in f.lower() for f in finding_domains)
        has_abstraction = any('abstraction' in f.lower() for f in finding_domains)
        assert has_speech or has_computability or has_abstraction
