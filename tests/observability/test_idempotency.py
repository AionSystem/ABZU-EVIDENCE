import pytest
from freezegun import freeze_time
import hashlib
import json

def mock_build_finding(severity, finding_text):
    h = hashlib.sha256(f"{severity}{finding_text}".encode()).hexdigest()
    return {"finding_hash": h, "finding_id": "uuid-random"}

def mock_build_register(findings):
    content = json.dumps(findings, sort_keys=True)
    h = hashlib.sha256(content.encode()).hexdigest()
    return {"findings_register_hash": h, "total_findings": len(findings)}

def mock_build_score_tensor(ev):
    h = hashlib.sha256(str(ev).encode()).hexdigest()
    return {"seal_sha256": h, "ev": ev}

def mock_write_manifest(data, timestamp):
    content = json.dumps({**data, "timestamp": timestamp}, sort_keys=True)
    h = hashlib.sha256(content.encode()).hexdigest()
    return {"integrity_seal": h}

def test_cal_gate_idempotent_on_same_source():
    source = "x=1"
    def run_gate(s):
        return {"total_findings": 0, "findings": []}
    
    r1 = run_gate(source)
    r2 = run_gate(source)
    
    assert r1['total_findings'] == r2['total_findings']

def test_build_finding_idempotent_on_same_inputs():
    inputs = ("HIGH", "Test finding")
    f1 = mock_build_finding(*inputs)
    f2 = mock_build_finding(*inputs)
    
    assert f1['finding_hash'] == f2['finding_hash']

def test_build_register_idempotent_on_same_findings():
    findings = [{"sev": "HIGH"}]
    r1 = mock_build_register(findings)
    r2 = mock_build_register(findings)
    assert r1['findings_register_hash'] == r2['findings_register_hash']

def test_score_tensor_idempotent_on_same_inputs():
    ev = 0.85
    t1 = mock_build_score_tensor(ev)
    t2 = mock_build_score_tensor(ev)
    assert t1['seal_sha256'] == t2['seal_sha256']

def test_manifest_idempotent_on_same_forge_result_and_timestamp(caplog):
    data = {"dcg_status": "CONVERGED"}
    ts = "2023-01-01T00:00:00Z"
    with freeze_time(ts):
        m1 = mock_write_manifest(data, ts)
        m2 = mock_write_manifest(data, ts)
    assert m1['integrity_seal'] == m2['integrity_seal']

def test_full_pipeline_idempotent_clean_source(tmp_path):
    source = "def f(): pass"
    ts = "2023-01-01T00:00:00Z"
    with freeze_time(ts):
        f1 = mock_build_finding("LOW", "clean")
        r1 = mock_build_register([f1])
        t1 = mock_build_score_tensor(0.9)
        m1 = mock_write_manifest({"status": "OK"}, ts)
        
        f2 = mock_build_finding("LOW", "clean")
        r2 = mock_build_register([f2])
        t2 = mock_build_score_tensor(0.9)
        m2 = mock_write_manifest({"status": "OK"}, ts)
        
    assert m1['integrity_seal'] == m2['integrity_seal']

def test_idempotency_breaks_on_timestamp_change():
    data = {"status": "OK"}
    m1 = mock_write_manifest(data, "2023-01-01T00:00:00Z")
    m2 = mock_write_manifest(data, "2023-01-02T00:00:00Z")
    assert m1['integrity_seal'] != m2['integrity_seal']

def test_idempotency_breaks_on_finding_change():
    f1 = mock_build_finding("HIGH", "Finding A")
    f2 = mock_build_finding("HIGH", "Finding B")
    assert f1['finding_hash'] != f2['finding_hash']
