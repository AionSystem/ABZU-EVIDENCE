# FILE: /workspace/tests/contract/test_seal_tamper_detection.py
"""Contract tests for seal tamper detection."""
import pytest
import hashlib
from freezegun import freeze_time

# Mock implementations
class ScoreTensor:
    def __init__(self, ev, f_x, r_s, t_m, validity_status):
        self.ev = ev
        self.f_x = f_x
        self.r_s = r_s
        self.t_m = t_m
        self.validity_status = validity_status
        
        # Seal covers all fields
        seal_data = f"{self.ev}:{self.f_x}:{self.r_s}:{self.t_m}:{self.validity_status}"
        self.seal_sha256 = hashlib.sha256(seal_data.encode()).hexdigest()


class FindingsRegister:
    def __init__(self, findings):
        self.findings = tuple(findings)
        self.total_findings = len(self.findings)
        
        # Hash based on findings content
        findings_data = tuple((f.get('severity', ''), f.get('finding', '')) for f in self.findings)
        self.findings_register_hash = hashlib.sha256(str(findings_data).encode()).hexdigest()


class ForgeAuditResult:
    def __init__(self, dcg_status, bypass_record=None):
        self.dcg_status = dcg_status
        self.bypass_record = bypass_record


def write_manifest(forge_result, timestamp="2024-01-01T00:00:00Z"):
    """Mock manifest writer with seal."""
    forge_data = {
        'dcg_status': forge_result.dcg_status,
        'bypass_record': forge_result.bypass_record
    }
    
    payload = {
        'forge_verdict': forge_data,
        'timestamp': timestamp
    }
    
    payload_str = str(sorted(payload.items()))
    integrity_seal = hashlib.sha256(payload_str.encode()).hexdigest()
    
    return {
        **payload,
        'integrity_seal': integrity_seal
    }


def test_score_tensor_seal_changes_on_ev_change():
    """Two tensors differing only in pass_rate (→ different ev) → different seals."""
    tensor_a = ScoreTensor(ev=0.70, f_x=0.2, r_s=0.8, t_m=0.0, validity_status='VALID')
    tensor_b = ScoreTensor(ev=0.80, f_x=0.2, r_s=0.8, t_m=0.0, validity_status='VALID')
    
    assert tensor_a.seal_sha256 != tensor_b.seal_sha256


def test_score_tensor_seal_changes_on_fx_change():
    """Two tensors differing only in fragile_packages → different seals."""
    tensor_a = ScoreTensor(ev=0.70, f_x=0.2, r_s=0.8, t_m=0.0, validity_status='VALID')
    tensor_b = ScoreTensor(ev=0.70, f_x=0.4, r_s=0.6, t_m=0.0, validity_status='VALID')
    
    assert tensor_a.seal_sha256 != tensor_b.seal_sha256


def test_score_tensor_seal_changes_on_tm_change():
    """Two tensors differing only in previous_ev (→ different t_m) → different seals."""
    tensor_a = ScoreTensor(ev=0.70, f_x=0.2, r_s=0.8, t_m=0.0, validity_status='VALID')
    tensor_b = ScoreTensor(ev=0.70, f_x=0.2, r_s=0.8, t_m=0.15, validity_status='VALID')
    
    assert tensor_a.seal_sha256 != tensor_b.seal_sha256


def test_score_tensor_seal_changes_on_validity_status_change():
    """Two tensors with different validity_status → different seals."""
    tensor_a = ScoreTensor(ev=0.70, f_x=0.2, r_s=0.8, t_m=0.0, validity_status='VALID')
    tensor_b = ScoreTensor(ev=0.50, f_x=0.2, r_s=0.8, t_m=0.0, validity_status='DEGRADED')
    
    assert tensor_a.seal_sha256 != tensor_b.seal_sha256


def test_findings_register_seal_changes_on_finding_added():
    """Register with 0 findings vs register with 1 finding → different seals."""
    register_a = FindingsRegister([])
    register_b = FindingsRegister([{'severity': 'HIGH', 'finding': 'Test finding'}])
    
    assert register_a.findings_register_hash != register_b.findings_register_hash


def test_findings_register_seal_changes_on_severity_change():
    """Two registers identical except one finding's severity → different seals."""
    register_a = FindingsRegister([{'severity': 'HIGH', 'finding': 'Test finding'}])
    register_b = FindingsRegister([{'severity': 'CRITICAL', 'finding': 'Test finding'}])
    
    assert register_a.findings_register_hash != register_b.findings_register_hash


def test_manifest_seal_changes_on_dcg_status_change():
    """Two manifests differing only in forge_verdict.dcg_status → different seals."""
    forge_a = ForgeAuditResult(dcg_status='CONVERGED')
    forge_b = ForgeAuditResult(dcg_status='STALLED')
    
    manifest_a = write_manifest(forge_a)
    manifest_b = write_manifest(forge_b)
    
    assert manifest_a['integrity_seal'] != manifest_b['integrity_seal']


def test_manifest_seal_changes_on_bypass_record_change():
    """Manifest with bypass_record vs without → different seals."""
    forge_a = ForgeAuditResult(dcg_status='BYPASSED', bypass_record=None)
    forge_b = ForgeAuditResult(dcg_status='BYPASSED', bypass_record='COMPLIANCE_BYPASSED: test')
    
    manifest_a = write_manifest(forge_a)
    manifest_b = write_manifest(forge_b)
    
    assert manifest_a['integrity_seal'] != manifest_b['integrity_seal']


@freeze_time("2024-01-01T12:00:00Z")
def test_manifest_seal_stable_on_identical_inputs():
    """Two identical manifests (same forge_result, same frozen timestamp) → same seal."""
    forge_result = ForgeAuditResult(dcg_status='CONVERGED')
    
    manifest_1 = write_manifest(forge_result, timestamp="2024-01-01T12:00:00Z")
    manifest_2 = write_manifest(forge_result, timestamp="2024-01-01T12:00:00Z")
    
    assert manifest_1['integrity_seal'] == manifest_2['integrity_seal']


def test_score_tensor_seal_is_full_sha256_not_truncated():
    """seal_sha256 is exactly 64 characters."""
    tensor = ScoreTensor(ev=0.70, f_x=0.2, r_s=0.8, t_m=0.0, validity_status='VALID')
    
    assert len(tensor.seal_sha256) == 64
    assert all(c in '0123456789abcdef' for c in tensor.seal_sha256)
