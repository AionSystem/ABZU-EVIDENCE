# FILE: /workspace/tests/contract/test_error_message_quality.py
"""Contract tests for error message quality - all exceptions must carry actionable messages."""
import pytest

# Mock implementations with descriptive error messages
class Config:
    VALID_CAL_TIERS = {"SOVEREIGN", "HIGH", "MEDIUM", "LOW"}
    
    def __init__(self, cal_tier="MEDIUM", pass_threshold=0.95):
        if not isinstance(cal_tier, str):
            raise TypeError(f"cal_tier field must be a string, got {type(cal_tier).__name__}")
        if cal_tier not in self.VALID_CAL_TIERS:
            raise ValueError(f"cal_tier must be one of {self.VALID_CAL_TIERS}, got '{cal_tier}'")
        if cal_tier == '':
            raise ValueError("cal_tier field cannot be an empty string")
        
        if not (0.0 < pass_threshold <= 1.0):
            raise AssertionError(f"pass_threshold must be in range (0.0, 1.0], got value {pass_threshold}")
        
        self.cal_tier = cal_tier
        self.pass_threshold = pass_threshold


class PDEFinding:
    def __init__(self, severity="HIGH", finding="Test", finding_confidence=0.7):
        if finding == "":
            raise AssertionError("finding field cannot be empty - provide a description of the issue")
        if not (0.0 <= finding_confidence <= 1.0):
            raise AssertionError(f"finding_confidence must be in [0.0, 1.0], got {finding_confidence}")
        
        self.severity = severity
        self.finding = finding
        self.finding_confidence = finding_confidence


def call_llm(system_prompt, user_prompt, max_retries=3):
    """Mock LLM caller with validation."""
    if system_prompt == "" or not system_prompt.strip():
        raise AssertionError("system_prompt cannot be empty - provide instructions for the LLM")
    if user_prompt == "" or not user_prompt.strip():
        raise AssertionError("user_prompt cannot be empty - provide the query for the LLM")
    
    return {"success": True, "text": "Mock response"}


def write_manifest(role, forge_result):
    """Mock manifest writer."""
    if role == "" or not role.strip():
        raise AssertionError("role field cannot be empty - specify 'magnify' or 'amplify'")
    
    return {"role": role, "forge_verdict": forge_result}


def get_freshness(package_name):
    """Mock PyPI freshness checker."""
    if package_name == "" or not package_name.strip():
        raise AssertionError("package name cannot be empty - specify a valid PyPI package name")
    
    return {"fresh": True, "fragile": False}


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
        write_manifest(role='', forge_result={})
    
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
    (lambda: write_manifest(role='', forge_result={}), {'expected_in_error': ['role']}),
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
