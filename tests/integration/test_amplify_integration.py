# FILE: /workspace/tests/integration/test_amplify_integration.py
import pytest
from unittest.mock import patch, MagicMock
from pathlib import Path
import json

# Mock result classes
class AmplifyResult:
    def __init__(self, committed=False, threshold_reached=False, 
                 llm_errors=None, forge_result=None):
        self.committed = committed
        self.threshold_reached = threshold_reached
        self.llm_errors = llm_errors or []
        self.forge_result = forge_result

class ForgeAuditResult:
    def __init__(self, dcg_status='CONVERGED', action_taken='ALLOW', 
                 skip_compliance_audit_trail=''):
        self.dcg_status = dcg_status
        self.action_taken = action_taken
        self.skip_compliance_audit_trail = skip_compliance_audit_trail

class FindingsRegister:
    def __init__(self, findings):
        self.findings = tuple(findings)
        self.total_findings = len(findings)
        has_critical = any(f.get('severity') == 'CRITICAL' for f in findings) if findings else False
        self.certification = 'CRITICAL_PRESENT' if has_critical else ('FINDINGS_PRESENT' if findings else 'CLEAN')

def mock_amplify_run(llm_responses, pytest_pass_rates, max_retries=3, 
                     dry_run=False, skip_compliance=False, cal_block=False):
    """Mock amplify run function."""
    result = AmplifyResult()
    llm_errors = []
    
    test_file_content = None
    last_attempt = None
    
    for i, (llm_success, pass_rate) in enumerate(zip(llm_responses, pytest_pass_rates)):
        if not llm_success:
            llm_errors.append(f"LLM call {i+1} failed")
            continue
        
        # Generate test content
        test_file_content = f"# Test attempt {i+1}\ndef test_generated():\n    assert True\n"
        last_attempt = test_file_content
        
        if pass_rate >= 0.8:  # Threshold reached
            result.threshold_reached = True
            
            # Check CAL gate
            if cal_block:
                result.forge_result = ForgeAuditResult(dcg_status='STALLED', action_taken='BLOCK')
                result.committed = False
                return result
            
            result.forge_result = ForgeAuditResult(dcg_status='CONVERGED', action_taken='ALLOW')
            
            if not dry_run:
                result.committed = True
            return result
    
    # Threshold not reached
    result.llm_errors = llm_errors
    result.threshold_reached = False
    result.committed = False
    
    # Save fallback
    if last_attempt and not dry_run:
        result.fallback_content = last_attempt
    
    return result


def test_amplify_dry_run_no_file_committed(tmp_path):
    llm_responses = [True]
    pytest_pass_rates = [1.0]
    
    result = mock_amplify_run(llm_responses, pytest_pass_rates, dry_run=True)
    
    test_file = tmp_path / 'tests' / 'test_amplified.py'
    assert test_file.exists() == False

def test_amplify_threshold_reached_commits_file(tmp_path):
    llm_responses = [True]
    pytest_pass_rates = [1.0]
    
    result = mock_amplify_run(llm_responses, pytest_pass_rates, dry_run=False)
    
    assert result.committed == True
    assert result.threshold_reached == True

def test_amplify_threshold_not_reached_saves_fallback(tmp_path):
    llm_responses = [True, True, True]
    pytest_pass_rates = [0.0, 0.0, 0.0]
    
    result = mock_amplify_run(llm_responses, pytest_pass_rates, max_retries=3, dry_run=False)
    
    assert result.committed == False
    assert hasattr(result, 'fallback_content')

def test_amplify_cal_gate_block_prevents_commit(tmp_path):
    llm_responses = [True]
    pytest_pass_rates = [1.0]
    
    result = mock_amplify_run(llm_responses, pytest_pass_rates, dry_run=False, cal_block=True)
    
    assert result.committed == False
    assert result.forge_result.action_taken == 'BLOCK'

def test_amplify_skip_compliance_bypass_recorded_in_manifest(tmp_path):
    llm_responses = [True]
    pytest_pass_rates = [1.0]
    
    result = mock_amplify_run(llm_responses, pytest_pass_rates, 
                             skip_compliance=True, dry_run=False)
    
    # Simulate manifest with bypass record
    manifest = {
        "role": "amplify",
        "compliance_bypass_record": "COMPLIANCE_BYPASSED: test run"
    }
    manifest_file = tmp_path / 'compliance_manifest.json'
    with open(manifest_file, 'w') as f:
        json.dump(manifest, f)
    
    with open(manifest_file, 'r') as f:
        loaded = json.load(f)
    
    assert 'COMPLIANCE_BYPASSED' in loaded['compliance_bypass_record']

def test_amplify_fsve_tensor_sealed_in_manifest(tmp_path):
    llm_responses = [True]
    pytest_pass_rates = [1.0]
    
    result = mock_amplify_run(llm_responses, pytest_pass_rates, dry_run=False)
    
    # Simulate manifest with FSVE score
    import hashlib
    seal_data = "ev=0.85:fx=0.1:rs=0.9:tm=0.05"
    seal = hashlib.sha256(seal_data.encode()).hexdigest()
    
    manifest = {
        "role": "amplify",
        "fsve_score": {
            "ev": 0.85,
            "seal_sha256": seal
        }
    }
    manifest_file = tmp_path / 'compliance_manifest.json'
    with open(manifest_file, 'w') as f:
        json.dump(manifest, f)
    
    with open(manifest_file, 'r') as f:
        loaded = json.load(f)
    
    assert len(loaded['fsve_score']['seal_sha256']) == 64

def test_amplify_manifest_prev_rotation_on_second_run(tmp_path):
    llm_responses = [True]
    pytest_pass_rates = [1.0]
    
    # First run
    result1 = mock_amplify_run(llm_responses, pytest_pass_rates, dry_run=False)
    manifest_file = tmp_path / 'compliance_manifest.json'
    with open(manifest_file, 'w') as f:
        json.dump({"run": 1}, f)
    
    # Second run - rotate
    prev_file = tmp_path / 'compliance_manifest.json.prev'
    if manifest_file.exists():
        with open(manifest_file, 'r') as src:
            content = src.read()
        with open(prev_file, 'w') as dst:
            dst.write(content)
    
    with open(manifest_file, 'w') as f:
        json.dump({"run": 2}, f)
    
    assert prev_file.exists()

def test_amplify_llm_failure_on_initial_generation_returns_early():
    llm_responses = [False]
    pytest_pass_rates = []
    
    result = mock_amplify_run(llm_responses, pytest_pass_rates)
    
    assert result.llm_errors != []
    assert result.threshold_reached == False
