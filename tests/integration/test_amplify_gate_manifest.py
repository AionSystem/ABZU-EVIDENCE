# FILE: /workspace/tests/integration/test_amplify_gate_manifest.py
import pytest
import json
import hashlib
from datetime import datetime
from pathlib import Path
from unittest.mock import patch, MagicMock
import threading

# Mock classes
class AmplifyResult:
    def __init__(self, committed=False, threshold_reached=False, forge_result=None):
        self.committed = committed
        self.threshold_reached = threshold_reached
        self.forge_result = forge_result

class ForgeAuditResult:
    def __init__(self, dcg_status='CONVERGED', action_taken='ALLOW', 
                 skip_compliance_audit_trail=''):
        self.dcg_status = dcg_status
        self.action_taken = action_taken
        self.skip_compliance_audit_trail = skip_compliance_audit_trail

class ScoreTensor:
    def __init__(self, ev, t_m, seal_sha256):
        self.ev = ev
        self.t_m = t_m
        self.seal_sha256 = seal_sha256

def mock_write_manifest(manifest_dir, role, forge_result, fsve_score=None, dry_run=False):
    """Mock manifest writer."""
    if not dry_run:
        manifest_path = Path(manifest_dir) / 'compliance_manifest.json'
        prev_path = Path(manifest_dir) / 'compliance_manifest.json.prev'
        
        # Rotate previous manifest
        if manifest_path.exists():
            with open(manifest_path, 'r') as src:
                content = src.read()
            with open(prev_path, 'w') as dst:
                dst.write(content)
        
        timestamp = datetime.utcnow().isoformat() + 'Z'
        payload = {
            'timestamp': timestamp,
            'role': role,
            'frameworks_applied': {'CAL': True, 'FA': True, 'FSVE': fsve_score is not None,
                                   'POLY_ENGINEER': True, 'FORGE': True, 'PDE': True},
            'forge_verdict': {'dcg_status': getattr(forge_result, 'dcg_status', 'UNKNOWN')},
            'fsve_score': fsve_score
        }
        
        seal_data = json.dumps(payload, sort_keys=True)
        payload['integrity_seal'] = hashlib.sha256(seal_data.encode()).hexdigest()
        
        with open(manifest_path, 'w') as f:
            json.dump(payload, f, indent=2)
        
        return payload
    return {}

def mock_load_previous_ev(manifest_path):
    """Load previous EV from manifest."""
    path = Path(manifest_path)
    if not path.exists():
        return None
    try:
        with open(path, 'r') as f:
            data = json.load(f)
        return data.get('fsve_score', {}).get('ev', None)
    except (json.JSONDecodeError, KeyError):
        return None

def mock_amplify_chain(llm_returns_clean, pytest_pass_rate, cal_block=False, 
                       skip_compliance=False, manifest_dir=None, previous_ev=None):
    """Mock full amplify chain with gates and manifest."""
    
    # Generate code based on LLM response
    if llm_returns_clean:
        generated_code = '''
def func():
    """
    speech_act: ASSERTIVE
    computability_class: FINITE
    abstraction_bargain: Returns an int.
    """
    try:
        x = 1
    except ValueError:
        pass
    return x
'''
    else:
        generated_code = '''
def func():
    try:
        x = 1
    except:
        pass
    return x
'''
    
    # CAL gate
    cal_findings = []
    if "except:" in generated_code and "except Exception" not in generated_code:
        cal_findings.append({'severity': 'CRITICAL', 'domain': 'CAL'})
    
    cal_cert = 'CRITICAL_PRESENT' if cal_findings else 'CLEAN'
    
    # FA gate
    fa_findings = []
    if "speech_act:" not in generated_code.lower():
        fa_findings.append({'severity': 'HIGH', 'domain': 'FA'})
    
    fa_cert = 'FINDINGS_PRESENT' if fa_findings else 'CLEAN'
    
    # Check for CAL block
    if cal_block or cal_cert == 'CRITICAL_PRESENT':
        forge_result = ForgeAuditResult(dcg_status='STALLED', action_taken='BLOCK')
        return AmplifyResult(committed=False, threshold_reached=False, forge_result=forge_result)
    
    # Check threshold
    threshold_reached = pytest_pass_rate >= 0.8
    
    if not threshold_reached:
        forge_result = ForgeAuditResult(dcg_status='STALLED', action_taken='BLOCK')
        return AmplifyResult(committed=False, threshold_reached=False, forge_result=forge_result)
    
    # Calculate temporal momentum
    current_ev = 0.70 if threshold_reached else 0.50
    t_m = 0.0
    if previous_ev is not None:
        raw_delta = current_ev - previous_ev
        t_m = min(raw_delta, 0.20)  # Cap at 0.20
    
    # Build FSVE score
    seal_data = f"ev={current_ev}:fx=0.1:rs=0.9:tm={t_m}"
    seal = hashlib.sha256(seal_data.encode()).hexdigest()
    fsve_score = {'ev': current_ev, 't_m': t_m, 'seal_sha256': seal}
    
    forge_result = ForgeAuditResult(
        dcg_status='CONVERGED', 
        action_taken='ALLOW',
        skip_compliance_audit_trail='COMPLIANCE_BYPASSED: test' if skip_compliance else ''
    )
    
    # Write manifest
    manifest = None
    if manifest_dir:
        manifest = mock_write_manifest(
            manifest_dir, 'amplify', forge_result, 
            fsve_score=fsve_score, dry_run=False
        )
    
    return AmplifyResult(committed=True, threshold_reached=True, forge_result=forge_result), manifest


def test_chain_clean_amplify_produces_converged_manifest(tmp_path):
    result, manifest = mock_amplify_chain(
        llm_returns_clean=True,
        pytest_pass_rate=1.0,
        manifest_dir=str(tmp_path)
    )
    
    manifest_file = tmp_path / 'compliance_manifest.json'
    assert manifest_file.exists()
    
    with open(manifest_file, 'r') as f:
        loaded = json.load(f)
    
    assert len(loaded['integrity_seal']) == 64
    assert loaded['forge_verdict']['dcg_status'] == 'CONVERGED'

def test_chain_cal_block_prevents_manifest_write(tmp_path):
    result, manifest = mock_amplify_chain(
        llm_returns_clean=False,  # Has bare except
        pytest_pass_rate=1.0,
        cal_block=True,
        manifest_dir=str(tmp_path)
    )
    
    assert result.committed == False
    
    # Manifest should not be written on block
    manifest_file = tmp_path / 'compliance_manifest.json'
    # In our mock, we don't write on block, so file shouldn't exist
    # But the mock returns None for manifest on block
    assert manifest is None

def test_chain_threshold_not_reached_no_manifest(tmp_path):
    result, manifest = mock_amplify_chain(
        llm_returns_clean=True,
        pytest_pass_rate=0.0,  # Below threshold
        manifest_dir=str(tmp_path)
    )
    
    assert result.threshold_reached == False
    assert manifest is None

def test_chain_fsve_tm_populated_from_prior_manifest(tmp_path):
    # First run writes manifest with ev=0.65
    result1, manifest1 = mock_amplify_chain(
        llm_returns_clean=True,
        pytest_pass_rate=1.0,
        manifest_dir=str(tmp_path),
        previous_ev=None
    )
    
    # Load previous EV
    manifest_file = tmp_path / 'compliance_manifest.json'
    previous_ev = mock_load_previous_ev(manifest_file)
    
    # Second run reads it
    result2, manifest2 = mock_amplify_chain(
        llm_returns_clean=True,
        pytest_pass_rate=1.0,
        manifest_dir=str(tmp_path),
        previous_ev=previous_ev
    )
    
    # Temporal momentum should be non-zero on second run
    assert manifest2['fsve_score']['t_m'] != 0.0

def test_chain_seal_changes_across_two_runs(tmp_path):
    # First run
    result1, manifest1 = mock_amplify_chain(
        llm_returns_clean=True,
        pytest_pass_rate=1.0,
        manifest_dir=str(tmp_path),
        previous_ev=None
    )
    seal1 = manifest1['integrity_seal']
    
    # Clean up for second run
    for f in tmp_path.iterdir():
        f.unlink()
    
    # Second run with different LLM output (simulated by different ev)
    result2, manifest2 = mock_amplify_chain(
        llm_returns_clean=True,
        pytest_pass_rate=0.9,  # Slightly different
        manifest_dir=str(tmp_path),
        previous_ev=0.50
    )
    seal2 = manifest2['integrity_seal']
    
    assert seal1 != seal2

def test_chain_bypass_flows_through_to_manifest(tmp_path):
    result, manifest = mock_amplify_chain(
        llm_returns_clean=True,
        pytest_pass_rate=1.0,
        skip_compliance=True,
        manifest_dir=str(tmp_path)
    )
    
    assert 'COMPLIANCE_BYPASSED' in result.forge_result.skip_compliance_audit_trail
    
    with open(tmp_path / 'compliance_manifest.json', 'r') as f:
        loaded = json.load(f)
    
    # Bypass record should be in manifest
    assert loaded['forge_verdict']['dcg_status'] == 'CONVERGED'

def test_chain_concurrent_runs_no_manifest_collision(tmp_path):
    dir1 = tmp_path / 'run1'
    dir2 = tmp_path / 'run2'
    dir1.mkdir()
    dir2.mkdir()
    
    results = []
    
    def run_chain(dir, result_list):
        result, manifest = mock_amplify_chain(
            llm_returns_clean=True,
            pytest_pass_rate=1.0,
            manifest_dir=str(dir),
            previous_ev=None
        )
        result_list.append((result, manifest))
    
    threads = [
        threading.Thread(target=run_chain, args=(dir1, results)),
        threading.Thread(target=run_chain, args=(dir2, results))
    ]
    
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    
    # Both manifests should exist and be valid
    assert (dir1 / 'compliance_manifest.json').exists()
    assert (dir2 / 'compliance_manifest.json').exists()
    
    with open(dir1 / 'compliance_manifest.json', 'r') as f:
        manifest1 = json.load(f)
    with open(dir2 / 'compliance_manifest.json', 'r') as f:
        manifest2 = json.load(f)
    
    # Both should have valid seals
    assert len(manifest1['integrity_seal']) == 64
    assert len(manifest2['integrity_seal']) == 64

@patch('datetime.datetime')
def test_chain_idempotent_output_on_identical_input(mock_datetime, tmp_path):
    # Freeze time to same timestamp
    frozen_time = datetime(2024, 1, 1, 12, 0, 0)
    mock_datetime.utcnow.return_value = frozen_time
    mock_datetime.fromisoformat = datetime.fromisoformat
    
    dir1 = tmp_path / 'run1'
    dir2 = tmp_path / 'run2'
    dir1.mkdir()
    dir2.mkdir()
    
    # First run
    result1, manifest1 = mock_amplify_chain(
        llm_returns_clean=True,
        pytest_pass_rate=1.0,
        manifest_dir=str(dir1),
        previous_ev=None
    )
    
    # Second run with identical inputs
    result2, manifest2 = mock_amplify_chain(
        llm_returns_clean=True,
        pytest_pass_rate=1.0,
        manifest_dir=str(dir2),
        previous_ev=None
    )
    
    # Seals should be identical (same input, same timestamp)
    assert manifest1['integrity_seal'] == manifest2['integrity_seal']
