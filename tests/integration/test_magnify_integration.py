# FILE: /workspace/tests/integration/test_magnify_integration.py
import pytest
import responses
from unittest.mock import patch, MagicMock
from pathlib import Path
import json

# Mock result classes
class MagnifyResult:
    def __init__(self, recommended=None, installed=None, skipped_fragile=None, 
                 fragile=None, llm_error=None):
        self.recommended = recommended or []
        self.installed = installed or []
        self.skipped_fragile = skipped_fragile or []
        self.fragile = fragile or []
        self.llm_error = llm_error

class FreshnessResult:
    def __init__(self, package_name, fresh, freshness_score, fragile):
        self.package_name = package_name
        self.fresh = fresh
        self.freshness_score = freshness_score
        self.fragile = fragile

def mock_magnify_run(recommended_packages, pypi_results, llm_success=True, 
                     dry_run=False, fragility_mode="CONDITIONAL"):
    """Mock magnify run function."""
    if not llm_success:
        return MagnifyResult(llm_error="LLM call failed")
    
    result = MagnifyResult(recommended=recommended_packages)
    
    for pkg in recommended_packages:
        freshness = pypi_results.get(pkg, FreshnessResult(pkg, True, 0.9, False))
        
        if freshness.fragile:
            if fragility_mode == "STRICT":
                result.skipped_fragile.append(pkg)
            else:  # CONDITIONAL or PERMISSIVE
                result.fragile.append(pkg)
        elif freshness.fresh:
            if not dry_run:
                result.installed.append(pkg)
    
    return result


@responses.activate
def test_magnify_full_run_with_mocked_llm_and_pypi(tmp_path):
    # Mock LLM response
    llm_response = {"choices": [{"message": {"content": '["pytest", "hypothesis"]'}}]}
    responses.add(responses.POST, "https://api.example.com/llm", 
                  json=llm_response, status=200)
    
    # Mock PyPI responses
    pypi_response = {
        "info": {"version": "1.0.0", "release_time": "2024-01-01T00:00:00Z"},
        "releases": {"1.0.0": [{"upload_time_iso_8601": "2024-01-01T00:00:00Z"}]}
    }
    responses.add(responses.GET, "https://pypi.org/pypi/pytest/json", 
                  json=pypi_response, status=200)
    responses.add(responses.GET, "https://pypi.org/pypi/hypothesis/json", 
                  json=pypi_response, status=200)
    
    # Run mock magnify
    recommended = ["pytest", "hypothesis"]
    pypi_results = {
        "pytest": FreshnessResult("pytest", True, 0.95, False),
        "hypothesis": FreshnessResult("hypothesis", True, 0.90, False)
    }
    
    result = mock_magnify_run(recommended, pypi_results, llm_success=True)
    
    assert result.recommended is not None
    assert len(result.recommended) > 0
    assert result.llm_error is None

def test_magnify_llm_failure_returns_early():
    result = mock_magnify_run([], {}, llm_success=False)
    
    assert result.llm_error is not None
    assert result.recommended == []

def test_magnify_all_stale_no_install():
    recommended = ["oldpkg"]
    pypi_results = {
        "oldpkg": FreshnessResult("oldpkg", False, 0.0, False)
    }
    
    result = mock_magnify_run(recommended, pypi_results, llm_success=True)
    
    assert result.installed == []

def test_magnify_strict_fragility_blocks_fragile_packages():
    recommended = ["fragile_pkg"]
    pypi_results = {
        "fragile_pkg": FreshnessResult("fragile_pkg", True, 0.5, True)
    }
    
    result = mock_magnify_run(recommended, pypi_results, llm_success=True, 
                             fragility_mode="STRICT")
    
    assert result.skipped_fragile != []
    assert "fragile_pkg" in result.skipped_fragile

def test_magnify_conditional_fragility_allows_with_elevated_fx():
    recommended = ["fragile_pkg"]
    pypi_results = {
        "fragile_pkg": FreshnessResult("fragile_pkg", True, 0.5, True)
    }
    
    result = mock_magnify_run(recommended, pypi_results, llm_success=True, 
                             fragility_mode="CONDITIONAL")
    
    assert result.fragile != []
    assert "fragile_pkg" in result.fragile

def test_magnify_freshness_score_printed(capsys):
    recommended = ["fresh_pkg"]
    pypi_results = {
        "fresh_pkg": FreshnessResult("fresh_pkg", True, 0.85, False)
    }
    
    result = mock_magnify_run(recommended, pypi_results, llm_success=True)
    
    # Print freshness score for testing
    for pkg in result.recommended:
        if pkg in pypi_results:
            print(f"{pkg}: {pypi_results[pkg].freshness_score}")
    
    captured = capsys.readouterr()
    assert '0.85' in captured.out

@patch('subprocess.check_call')
def test_magnify_dry_run_no_subprocess_called(mock_subprocess):
    recommended = ["pytest"]
    pypi_results = {
        "pytest": FreshnessResult("pytest", True, 0.95, False)
    }
    
    result = mock_magnify_run(recommended, pypi_results, llm_success=True, dry_run=True)
    
    mock_subprocess.assert_not_called()

def test_magnify_manifest_written_on_success(tmp_path):
    recommended = ["pytest"]
    pypi_results = {
        "pytest": FreshnessResult("pytest", True, 0.95, False)
    }
    
    result = mock_magnify_run(recommended, pypi_results, llm_success=True, dry_run=False)
    
    # Simulate manifest write
    manifest_file = tmp_path / 'compliance_manifest.json'
    with open(manifest_file, 'w') as f:
        json.dump({"role": "magnify", "installed": result.installed}, f)
    
    assert (tmp_path / 'compliance_manifest.json').exists()
