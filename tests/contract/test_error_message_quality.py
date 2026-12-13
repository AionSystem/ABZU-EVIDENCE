# FILE: /workspace/tests/contract/test_error_message_quality.py
"""Contract tests for error message quality - all exceptions must carry actionable messages."""
import pytest

from aionsystem_test.config import Config
from aionsystem_test.llm import call_llm
from aionsystem_test.manifest import write_manifest
from aionsystem_test.pypi_checker import get_freshness
from helpers import build_finding


def PDEFinding(finding="Test finding.", finding_confidence=0.7):
    """Build a real finding via the builder (the real validation lives there)."""
    return build_finding(finding=finding, finding_confidence=finding_confidence)


def test_config_invalid_tier_error_names_the_field():
    """Config(cal_tier='INVALID') raises; error message contains 'cal_tier' or 'tier'."""
    with pytest.raises((ValueError, TypeError, AssertionError)) as exc_info:
        Config(cal_tier='INVALID')
    
    error_msg = str(exc_info.value).lower()
    assert 'cal_tier' in error_msg or 'tier' in error_msg


def test_config_out_of_range_threshold_error_names_the_value():
    """Config(pass_threshold=1.5) raises; error contains '1.5' or 'pass_threshold'."""
    with pytest.raises(AssertionError) as exc_info:
        Config(pass_threshold=1.5)
    
    error_msg = str(exc_info.value)
    assert '1.5' in error_msg or 'pass_threshold' in error_msg.lower()


def test_build_finding_empty_string_error_is_descriptive():
    """build_finding(finding='') raises; error references 'finding' or 'empty'."""
    with pytest.raises(AssertionError) as exc_info:
        PDEFinding(finding='')
    
    error_msg = str(exc_info.value).lower()
    assert len(error_msg) > 0
    assert 'finding' in error_msg or 'empty' in error_msg


def test_build_finding_out_of_range_confidence_error_names_value():
    """build_finding(finding_confidence=1.5) raises; error contains '1.5' or 'confidence'."""
    with pytest.raises(AssertionError) as exc_info:
        PDEFinding(finding_confidence=1.5)
    
    error_msg = str(exc_info.value)
    assert '1.5' in error_msg or 'confidence' in error_msg.lower()


def test_call_llm_empty_prompt_error_is_descriptive():
    """call_llm('', 'user') raises; error references 'system_prompt' or 'empty'."""
    with pytest.raises(AssertionError) as exc_info:
        call_llm('', 'user')
    
    error_msg = str(exc_info.value).lower()
    assert len(error_msg) > 0
    assert 'system_prompt' in error_msg or 'empty' in error_msg


def test_write_manifest_empty_role_error_is_descriptive():
    """write_manifest(role='') raises; error references 'role'."""
    with pytest.raises(AssertionError) as exc_info:
        write_manifest(role='', input_task_hash='h')
    
    error_msg = str(exc_info.value).lower()
    assert 'role' in error_msg


def test_get_freshness_empty_package_name_error_is_descriptive():
    """get_freshness('') raises; error references 'package' or 'name' or 'empty'."""
    with pytest.raises(AssertionError) as exc_info:
        get_freshness('')
    
    error_msg = str(exc_info.value).lower()
    assert len(error_msg) > 0
    assert 'package' in error_msg or 'name' in error_msg or 'empty' in error_msg


@pytest.mark.parametrize("callable_func,bad_input", [
    (lambda: Config(cal_tier='INVALID'), {'expected_in_error': ['tier']}),
    (lambda: Config(pass_threshold=1.5), {'expected_in_error': ['threshold', '1.5']}),
    (lambda: PDEFinding(finding=''), {'expected_in_error': ['finding', 'empty']}),
    (lambda: PDEFinding(finding_confidence=1.5), {'expected_in_error': ['confidence', '1.5']}),
    (lambda: call_llm('', 'user'), {'expected_in_error': ['system_prompt', 'empty']}),
    (lambda: write_manifest(role='', input_task_hash='h'), {'expected_in_error': ['role']}),
    (lambda: get_freshness(''), {'expected_in_error': ['package', 'name', 'empty']}),
])
def test_all_assertion_errors_carry_message_text(callable_func, bad_input):
    """For all public APIs that raise AssertionError on bad input: str(exc) != ''."""
    with pytest.raises((AssertionError, ValueError, TypeError)) as exc_info:
        callable_func()
    
    error_text = str(exc_info.value)
    assert len(error_text) > 0, "AssertionError must carry a non-empty message"
    
    # Verify at least one expected term appears in the error
    expected_terms = bad_input.get('expected_in_error', [])
    error_lower = error_text.lower()
    
    found_term = any(term.lower() in error_lower for term in expected_terms)
    assert found_term, f"Error message '{error_text}' should contain one of {expected_terms}"
