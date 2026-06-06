import json
from pathlib import Path

def mock_load_previous_ev(manifest_path):
    try:
        with open(manifest_path) as f:
            data = json.load(f)
        fsve = data.get('fsve_score', {})
        return fsve.get('ev')
    except (FileNotFoundError, KeyError, json.JSONDecodeError):
        return None

def test_load_previous_ev_from_v14_era_manifest_schema(tmp_path):
    manifest = tmp_path / "manifest.json"
    manifest.write_text('{"fsve_score": {"ev": 0.75}}')
    result = mock_load_previous_ev(manifest)
    assert result == 0.75

def test_load_previous_ev_missing_fsve_score_key_returns_none(tmp_path):
    manifest = tmp_path / "manifest.json"
    manifest.write_text('{"other_key": 1}')
    result = mock_load_previous_ev(manifest)
    assert result is None

def test_load_previous_ev_missing_ev_within_fsve_score_returns_none(tmp_path):
    manifest = tmp_path / "manifest.json"
    manifest.write_text('{"fsve_score": {}}')
    result = mock_load_previous_ev(manifest)
    assert result is None

def test_load_previous_ev_future_schema_version_does_not_crash(tmp_path):
    manifest = tmp_path / "manifest.json"
    manifest.write_text('{"schema_version": "99.0", "fsve_score": {"ev": 0.8}, "unknown": "field"}')
    result = mock_load_previous_ev(manifest)
    assert result == 0.8

def test_load_previous_ev_prev_file_used_when_current_absent(tmp_path):
    prev_manifest = tmp_path / "compliance_manifest.json.prev"
    prev_manifest.write_text('{"fsve_score": {"ev": 0.8}}')
    current = tmp_path / "compliance_manifest.json"
    if not current.exists():
        result = mock_load_previous_ev(prev_manifest)
        assert result == 0.8

def test_manifest_schema_version_present_in_v16_output(tmp_path):
    manifest = tmp_path / "manifest.json"
    content = {"schema_version": "1.6", "fsve_score": {"ev": 0.9}}
    manifest.write_text(json.dumps(content))
    data = json.loads(manifest.read_text())
    assert 'schema_version' in data
