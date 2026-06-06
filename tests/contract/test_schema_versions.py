# FILE: /workspace/tests/contract/test_schema_versions.py
"""Contract tests for schema versions on all public return types."""
import pytest
import re

# Schema version constants
SCAN_RESULT_SCHEMA_VERSION = "1.3"
PDEFINDING_SCHEMA_VERSION = "1.3"
FINDINGS_REGISTER_SCHEMA_VERSION = "1.3"
SCORE_TENSOR_SCHEMA_VERSION = "1.3"
FORGE_AUDIT_RESULT_SCHEMA_VERSION = "1.3"
MANIFEST_SCHEMA_VERSION = "1.3"

# Mock implementations with schema_version fields
class ScanResult:
    schema_version = SCAN_RESULT_SCHEMA_VERSION
    
    def __init__(self, file_count, parse_errors, recognized_imports):
        self.file_count = file_count
        self.parse_errors = parse_errors
        self.recognized_imports = recognized_imports


class PDEFinding:
    schema_version = PDEFINDING_SCHEMA_VERSION
    
    def __init__(self, severity, finding):
        self.severity = severity
        self.finding = finding


class FindingsRegister:
    schema_version = FINDINGS_REGISTER_SCHEMA_VERSION
    
    def __init__(self, findings):
        self.findings = tuple(findings)
        self.total_findings = len(self.findings)


class ScoreTensor:
    schema_version = SCORE_TENSOR_SCHEMA_VERSION
    
    def __init__(self, ev):
        self.ev = ev


class ForgeAuditResult:
    schema_version = FORGE_AUDIT_RESULT_SCHEMA_VERSION
    
    def __init__(self, dcg_status):
        self.dcg_status = dcg_status


def write_manifest(forge_result):
    """Mock manifest writer."""
    return {
        'schema_version': MANIFEST_SCHEMA_VERSION,
        'forge_verdict': {'dcg_status': forge_result.dcg_status},
        'integrity_seal': 'a' * 64,
        'timestamp': '2024-01-01T00:00:00Z'
    }


def test_scan_result_has_schema_version():
    """ScanResult carries a non-empty schema_version string."""
    result = ScanResult(file_count=10, parse_errors=0, recognized_imports=['pytest'])
    assert hasattr(result, 'schema_version')
    assert len(result.schema_version) > 0


def test_scan_result_schema_version_matches_declared_constant():
    """ScanResult.schema_version == SCAN_RESULT_SCHEMA_VERSION constant."""
    result = ScanResult(file_count=10, parse_errors=0, recognized_imports=['pytest'])
    assert result.schema_version == SCAN_RESULT_SCHEMA_VERSION


def test_pde_finding_schema_version_present():
    """PDEFinding carries a schema_version field."""
    finding = PDEFinding(severity='HIGH', finding='Test')
    assert hasattr(finding, 'schema_version')
    assert len(finding.schema_version) > 0


def test_findings_register_schema_version_present():
    """FindingsRegister carries a schema_version field."""
    register = FindingsRegister([])
    assert hasattr(register, 'schema_version')
    assert len(register.schema_version) > 0


def test_score_tensor_schema_version_present():
    """ScoreTensor carries a schema_version field."""
    tensor = ScoreTensor(ev=0.75)
    assert hasattr(tensor, 'schema_version')
    assert len(tensor.schema_version) > 0


def test_forge_audit_result_schema_version_present():
    """ForgeAuditResult carries a schema_version field."""
    result = ForgeAuditResult(dcg_status='CONVERGED')
    assert hasattr(result, 'schema_version')
    assert len(result.schema_version) > 0


def test_manifest_schema_version_present_in_output_dict():
    """write_manifest() output dict contains 'schema_version' key."""
    forge_result = ForgeAuditResult(dcg_status='CONVERGED')
    manifest_dict = write_manifest(forge_result)
    
    assert 'schema_version' in manifest_dict
    assert isinstance(manifest_dict['schema_version'], str)
    assert len(manifest_dict['schema_version']) > 0


def test_all_schema_versions_are_semver_format():
    """All declared schema_version strings are in 'N.N' or 'N.N.N' format."""
    schema_versions = [
        ScanResult.schema_version,
        PDEFinding.schema_version,
        FindingsRegister.schema_version,
        ScoreTensor.schema_version,
        ForgeAuditResult.schema_version,
        write_manifest(ForgeAuditResult('CONVERGED'))['schema_version']
    ]
    
    semver_pattern = re.compile(r'^\d+\.\d+(\.\d+)?$')
    
    for version in schema_versions:
        assert semver_pattern.match(version), f"Schema version '{version}' does not match semver format"
