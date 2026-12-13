"""Contract tests: every public return type carries a semver schema_version."""
import re

import pytest

from aionsystem_test.forge_audit import ForgeAuditResult, merge_gate_registers
from aionsystem_test.fsve_score import build_score_tensor
from aionsystem_test.manifest import write_manifest
from aionsystem_test.pde_types import FindingsRegister, PDEFinding
from aionsystem_test.scanner import ScanResult, scan_test_dir
from helpers import build_finding, build_register

SEMVER = re.compile(r"^\d+\.\d+(\.\d+)?$")


def _instances(tmp_path):
    forge = merge_gate_registers(build_register(), build_register(), skip_compliance=False)
    return {
        "ScanResult": scan_test_dir(str(tmp_path)),
        "PDEFinding": build_finding(),
        "FindingsRegister": build_register(),
        "ScoreTensor": build_score_tensor(0.8, 0.9, 0, 1, None),
        "ForgeAuditResult": forge,
        "manifest": write_manifest(role="r", input_task_hash="h", forge_result=forge, dry_run=True),
    }


@pytest.mark.parametrize("name", ["ScanResult", "PDEFinding", "FindingsRegister",
                                  "ScoreTensor", "ForgeAuditResult"])
def test_public_return_types_carry_schema_version(tmp_path, name):
    obj = _instances(tmp_path)[name]
    assert isinstance(obj.schema_version, str) and obj.schema_version


def test_scan_result_schema_version_is_1_3(tmp_path):
    assert scan_test_dir(str(tmp_path)).schema_version == "1.3"


def test_manifest_dict_has_schema_version(tmp_path):
    m = _instances(tmp_path)["manifest"]
    assert isinstance(m["schema_version"], str) and m["schema_version"]


def test_coverage_report_schema_version_present(tmp_path):
    assert scan_test_dir(str(tmp_path)).coverage_report.schema_version


def test_all_schema_versions_are_semver(tmp_path):
    objs = _instances(tmp_path)
    versions = [objs[k].schema_version for k in
                ("ScanResult", "PDEFinding", "FindingsRegister", "ScoreTensor", "ForgeAuditResult")]
    versions.append(objs["manifest"]["schema_version"])
    for v in versions:
        assert SEMVER.match(v), v


def test_schema_version_is_covered_by_manifest_seal(tmp_path):
    import hashlib, json
    m = _instances(tmp_path)["manifest"]
    body = {k: v for k, v in m.items() if k != "integrity_seal"}
    assert "schema_version" in body
    assert hashlib.sha256(json.dumps(body, sort_keys=True, default=str).encode()).hexdigest() == m["integrity_seal"]
