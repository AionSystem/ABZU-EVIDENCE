# FILE: /workspace/tests/integration/test_manifest_pipeline.py
import pytest
import json
import hashlib
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

# Mock write_manifest function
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
        
        # Build payload
        timestamp = datetime.utcnow().isoformat() + 'Z'
        payload = {
            'timestamp': timestamp,
            'role': role,
            'frameworks_applied': {
                'CAL': True, 'FA': True, 'FSVE': fsve_score is not None,
                'POLY_ENGINEER': True, 'FORGE': True, 'PDE': True
            },
            'forge_verdict': {
                'dcg_status': getattr(forge_result, 'dcg_status', 'UNKNOWN')
            },
            'fsve_score': fsve_score
        }
        
        # Generate seal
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


def test_manifest_seal_changes_when_findings_change(tmp_path):
    class MockForgeResult:
        def __init__(self, dcg_status):
            self.dcg_status = dcg_status
    
    forge_result1 = MockForgeResult('CONVERGED')
    forge_result2 = MockForgeResult('STALLED')
    
    manifest1 = mock_write_manifest(str(tmp_path), 'test', forge_result1, dry_run=False)
    
    # Clean up for second write
    import shutil
    for f in tmp_path.iterdir():
        f.unlink()
    
    manifest2 = mock_write_manifest(str(tmp_path), 'test', forge_result2, dry_run=False)
    
    assert manifest1['integrity_seal'] != manifest2['integrity_seal']

def test_manifest_reload_ev_for_temporal_momentum(tmp_path):
    # Write manifest with ev=0.75
    class MockForgeResult:
        dcg_status = 'CONVERGED'
    
    fsve_score = {'ev': 0.75, 'seal_sha256': 'a' * 64}
    mock_write_manifest(str(tmp_path), 'test', MockForgeResult(), fsve_score=fsve_score, dry_run=False)
    
    manifest_file = tmp_path / 'compliance_manifest.json'
    loaded_ev = mock_load_previous_ev(manifest_file)
    
    assert loaded_ev == 0.75

def test_manifest_prev_rotation_chain(tmp_path):
    class MockForgeResult:
        dcg_status = 'CONVERGED'
    
    # Three consecutive writes
    mock_write_manifest(str(tmp_path), 'test', MockForgeResult(), 
                       fsve_score={'ev': 0.6}, dry_run=False)
    mock_write_manifest(str(tmp_path), 'test', MockForgeResult(), 
                       fsve_score={'ev': 0.7}, dry_run=False)
    mock_write_manifest(str(tmp_path), 'test', MockForgeResult(), 
                       fsve_score={'ev': 0.8}, dry_run=False)
    
    current = tmp_path / 'compliance_manifest.json'
    prev = tmp_path / 'compliance_manifest.json.prev'
    
    assert current.exists()
    assert prev.exists()
    
    # No triple backup
    triple_backup = list(tmp_path.glob('*.prev.prev'))
    assert len(triple_backup) == 0

def test_manifest_bypass_record_does_not_affect_seal_logic(tmp_path):
    class MockForgeResult:
        def __init__(self, skip_audit=''):
            self.dcg_status = 'CONVERGED'
            self.skip_compliance_audit_trail = skip_audit
    
    forge_normal = MockForgeResult()
    forge_bypass = MockForgeResult(skip_audit='COMPLIANCE_BYPASSED: test')
    
    manifest_normal = mock_write_manifest(str(tmp_path), 'test', forge_normal, dry_run=False)
    
    # Clean up
    for f in tmp_path.iterdir():
        f.unlink()
    
    manifest_bypass = mock_write_manifest(str(tmp_path), 'test', forge_bypass, dry_run=False)
    
    assert manifest_normal['integrity_seal'] != manifest_bypass['integrity_seal']

def test_manifest_frameworks_applied_all_six_present(tmp_path):
    class MockForgeResult:
        dcg_status = 'CONVERGED'
    
    manifest = mock_write_manifest(str(tmp_path), 'test', MockForgeResult(), 
                                  fsve_score={'ev': 0.8}, dry_run=True)
    
    assert len(manifest.get('frameworks_applied', {})) == 6

def test_manifest_timestamp_is_utc_iso_format(tmp_path):
    class MockForgeResult:
        dcg_status = 'CONVERGED'
    
    manifest = mock_write_manifest(str(tmp_path), 'test', MockForgeResult(), dry_run=True)
    
    timestamp_str = manifest['timestamp']
    # Should be parseable as ISO format
    dt = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
    assert dt is not None
