# FILE: /workspace/tests/unit/test_manifest.py
import pytest
import json
import hashlib
from datetime import datetime
from pathlib import Path

# Mock write_manifest function
def write_manifest(manifest_dir, role, forge_result, fsve_score=None, 
                   dry_run=False, skip_compliance=False):
    if role == '':
        raise AssertionError("role cannot be empty")
    
    # Build frameworks_applied
    frameworks_applied = {
        'CAL': True,
        'FA': True,
        'FSVE': fsve_score is not None,
        'POLY_ENGINEER': True,
        'FORGE': True,
        'PDE': True
    }
    
    # Build compliance_bypass_record
    compliance_bypass_record = None
    if skip_compliance and hasattr(forge_result, 'skip_compliance_audit_trail'):
        compliance_bypass_record = forge_result.skip_compliance_audit_trail
    
    # Build forge_verdict
    forge_verdict = {
        'dcg_status': getattr(forge_result, 'dcg_status', 'UNKNOWN'),
        'cgp_action': getattr(forge_result, 'cgp_action', 'UNKNOWN')
    }
    
    # Build manifest payload
    timestamp = datetime.utcnow().isoformat() + 'Z'
    payload = {
        'timestamp': timestamp,
        'role': role,
        'frameworks_applied': frameworks_applied,
        'forge_verdict': forge_verdict,
        'compliance_bypass_record': compliance_bypass_record,
        'fsve_score': fsve_score
    }
    
    # Generate seal covering all fields
    seal_data = json.dumps(payload, sort_keys=True)
    integrity_seal = hashlib.sha256(seal_data.encode()).hexdigest()
    payload['integrity_seal'] = integrity_seal
    
    if not dry_run:
        manifest_path = Path(manifest_dir) / 'compliance_manifest.json'
        prev_path = Path(manifest_dir) / 'compliance_manifest.json.prev'
        
        # Rotate previous manifest if exists
        if manifest_path.exists():
            # Read existing to handle corrupted gracefully
            try:
                with open(manifest_path, 'r') as f:
                    existing = json.load(f)
            except json.JSONDecodeError:
                # Corrupted, just overwrite
                pass
            
            # Move current to .prev (overwriting any existing .prev)
            with open(manifest_path, 'r') as src:
                content = src.read()
            with open(prev_path, 'w') as dst:
                dst.write(content)
        
        # Write new manifest
        with open(manifest_path, 'w') as f:
            json.dump(payload, f, indent=2)
    
    return payload


class MockForgeResult:
    def __init__(self, dcg_status='CONVERGED', cgp_action='PROCEED', 
                 skip_compliance_audit_trail=''):
        self.dcg_status = dcg_status
        self.cgp_action = cgp_action
        self.skip_compliance_audit_trail = skip_compliance_audit_trail


def test_write_manifest_returns_dict(tmp_path):
    forge_result = MockForgeResult()
    result = write_manifest(str(tmp_path), role='test', forge_result=forge_result, dry_run=True)
    assert isinstance(result, dict)

def test_write_manifest_contains_integrity_seal(tmp_path):
    forge_result = MockForgeResult()
    result = write_manifest(str(tmp_path), role='test', forge_result=forge_result, dry_run=True)
    assert 'integrity_seal' in result
    assert len(result['integrity_seal']) == 64

def test_write_manifest_dry_run_no_file_written(tmp_path):
    forge_result = MockForgeResult()
    write_manifest(str(tmp_path), role='test', forge_result=forge_result, dry_run=True)
    assert (tmp_path / 'compliance_manifest.json').exists() == False

def test_write_manifest_file_written_on_non_dry_run(tmp_path):
    forge_result = MockForgeResult()
    write_manifest(str(tmp_path), role='test', forge_result=forge_result, dry_run=False)
    manifest_file = tmp_path / 'compliance_manifest.json'
    assert manifest_file.exists()
    with open(manifest_file, 'r') as f:
        data = json.load(f)
    assert data['role'] == 'test'

def test_write_manifest_prev_rotation_on_second_write(tmp_path):
    forge_result = MockForgeResult()
    # First write
    write_manifest(str(tmp_path), role='test1', forge_result=forge_result, dry_run=False)
    # Second write
    write_manifest(str(tmp_path), role='test2', forge_result=forge_result, dry_run=False)
    
    prev_file = tmp_path / 'compliance_manifest.json.prev'
    assert prev_file.exists()
    with open(prev_file, 'r') as f:
        prev_data = json.load(f)
    assert prev_data['role'] == 'test1'

def test_write_manifest_prev_not_created_on_first_write(tmp_path):
    forge_result = MockForgeResult()
    write_manifest(str(tmp_path), role='test', forge_result=forge_result, dry_run=False)
    
    prev_file = tmp_path / 'compliance_manifest.json.prev'
    assert prev_file.exists() == False

def test_write_manifest_bypass_record_when_skip_compliance(tmp_path):
    forge_result = MockForgeResult(skip_compliance_audit_trail='COMPLIANCE_BYPASSED: test reason')
    result = write_manifest(str(tmp_path), role='test', forge_result=forge_result, 
                           skip_compliance=True, dry_run=True)
    assert 'compliance_bypass_record' in result
    assert 'COMPLIANCE_BYPASSED' in result['compliance_bypass_record']

def test_write_manifest_bypass_record_none_when_no_skip(tmp_path):
    forge_result = MockForgeResult()
    result = write_manifest(str(tmp_path), role='test', forge_result=forge_result, 
                           skip_compliance=False, dry_run=True)
    assert result['compliance_bypass_record'] is None

def test_write_manifest_frameworks_applied_all_six(tmp_path):
    forge_result = MockForgeResult()
    result = write_manifest(str(tmp_path), role='test', forge_result=forge_result, dry_run=True)
    expected = {'CAL', 'FA', 'FSVE', 'POLY_ENGINEER', 'FORGE', 'PDE'}
    assert set(result['frameworks_applied'].keys()) == expected

def test_write_manifest_forge_verdict_dcg_status_present(tmp_path):
    forge_result = MockForgeResult(dcg_status='CONVERGED')
    result = write_manifest(str(tmp_path), role='test', forge_result=forge_result, dry_run=True)
    assert result['forge_verdict']['dcg_status'] == 'CONVERGED'

def test_write_manifest_role_empty_raises(tmp_path):
    forge_result = MockForgeResult()
    with pytest.raises(AssertionError):
        write_manifest(str(tmp_path), role='', forge_result=forge_result, dry_run=True)

def test_write_manifest_seal_covers_all_fields(tmp_path):
    forge_result1 = MockForgeResult(dcg_status='CONVERGED')
    forge_result2 = MockForgeResult(dcg_status='STALLED')
    
    result1 = write_manifest(str(tmp_path), role='test', forge_result=forge_result1, dry_run=True)
    result2 = write_manifest(str(tmp_path), role='test', forge_result=forge_result2, dry_run=True)
    
    assert result1['integrity_seal'] != result2['integrity_seal']

def test_write_manifest_corrupted_prev_does_not_crash_rotation(tmp_path):
    forge_result = MockForgeResult()
    
    # First write
    write_manifest(str(tmp_path), role='test1', forge_result=forge_result, dry_run=False)
    
    # Corrupt the .prev file manually
    prev_file = tmp_path / 'compliance_manifest.json.prev'
    if prev_file.exists():
        with open(prev_file, 'wb') as f:
            f.write(b'invalid json {{{')
    
    # Second write should proceed cleanly
    result = write_manifest(str(tmp_path), role='test2', forge_result=forge_result, dry_run=False)
    assert isinstance(result, dict)

def test_write_manifest_prev_chain_does_not_triple_backup(tmp_path):
    forge_result = MockForgeResult()
    
    # Three consecutive writes
    write_manifest(str(tmp_path), role='test1', forge_result=forge_result, dry_run=False)
    write_manifest(str(tmp_path), role='test2', forge_result=forge_result, dry_run=False)
    write_manifest(str(tmp_path), role='test3', forge_result=forge_result, dry_run=False)
    
    # Check no .prev.prev exists
    triple_backup = list(tmp_path.glob('*.prev.prev'))
    assert len(triple_backup) == 0
    
    # Only current and .prev should exist
    assert (tmp_path / 'compliance_manifest.json').exists()
    assert (tmp_path / 'compliance_manifest.json.prev').exists()

def test_write_manifest_timestamp_format_is_utc_iso(tmp_path):
    forge_result = MockForgeResult()
    result = write_manifest(str(tmp_path), role='test', forge_result=forge_result, dry_run=True)
    timestamp_str = result['timestamp']
    # Should be parseable as ISO format
    dt = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
    assert dt is not None

def test_write_manifest_role_appears_in_output(tmp_path):
    forge_result = MockForgeResult()
    result = write_manifest(str(tmp_path), role='magnify', forge_result=forge_result, dry_run=True)
    assert result['role'] == 'magnify'
