"""Contract tests for seal tamper detection — against the real seal implementations."""
import hashlib
import json

import pytest
from freezegun import freeze_time

from aionsystem_test.forge_audit import merge_gate_registers
from aionsystem_test.fsve_score import build_score_tensor
from aionsystem_test.manifest import write_manifest
from helpers import build_finding, build_register


def tensor(cov=0.8, pr=0.8, fragile=0, total=5, prev=None):
    return build_score_tensor(cov, pr, fragile, total, prev)


def forge(skip=False, cal=None, fa=None):
    return merge_gate_registers(cal or build_register(), fa or build_register(), skip_compliance=skip)


def manifest(fr, role="r"):
    return write_manifest(role=role, input_task_hash="h", forge_result=fr, dry_run=True)


def recompute(m):
    body = {k: v for k, v in m.items() if k != "integrity_seal"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, default=str).encode()).hexdigest()


@freeze_time("2024-01-01T12:00:00Z")
class TestScoreTensorSeal:
    def test_changes_on_ev(self):
        assert tensor(0.7, 0.7).seal_sha256 != tensor(0.8, 0.8).seal_sha256

    def test_changes_on_fx(self):
        assert tensor(fragile=1).seal_sha256 != tensor(fragile=2).seal_sha256

    def test_changes_on_tm(self):
        assert tensor(prev=0.7).seal_sha256 != tensor(prev=0.75).seal_sha256

    def test_changes_on_validity_status(self):
        assert tensor(0.8, 0.8).validity_status != tensor(0.5, 0.5).validity_status
        assert tensor(0.8, 0.8).seal_sha256 != tensor(0.5, 0.5).seal_sha256

    def test_stable_on_identical_inputs(self):
        assert tensor().seal_sha256 == tensor().seal_sha256

    def test_is_full_sha256(self):
        s = tensor().seal_sha256
        assert len(s) == 64 and all(c in "0123456789abcdef" for c in s)


class TestFindingsRegisterHash:
    def test_changes_when_finding_added(self):
        f = build_finding()
        assert build_register([]).findings_register_hash != build_register([f]).findings_register_hash

    def test_deterministic_for_same_findings(self):
        f = build_finding()
        assert build_register([f]).findings_register_hash == build_register([f]).findings_register_hash

    def test_changes_when_finding_replaced(self):
        assert (build_register([build_finding(severity="HIGH")]).findings_register_hash
                != build_register([build_finding(severity="CRITICAL")]).findings_register_hash)


@freeze_time("2024-01-01T12:00:00Z")
class TestManifestSeal:
    def test_seal_changes_on_dcg_status(self):
        crit = build_register([build_finding(severity="CRITICAL")])
        a, b = forge(), forge(cal=crit)
        assert a.dcg_status != b.dcg_status or a.merged_register.pdes != b.merged_register.pdes
        assert manifest(a)["integrity_seal"] != manifest(b)["integrity_seal"]

    def test_seal_changes_on_bypass_record(self):
        assert manifest(forge(skip=False))["integrity_seal"] != manifest(forge(skip=True))["integrity_seal"]

    def test_seal_stable_on_identical_inputs(self):
        fr = forge()
        assert manifest(fr)["integrity_seal"] == manifest(fr)["integrity_seal"]

    def test_seal_changes_on_role(self):
        fr = forge()
        assert manifest(fr, "a")["integrity_seal"] != manifest(fr, "b")["integrity_seal"]

    def test_seal_verifies_untampered_manifest(self):
        m = manifest(forge())
        assert recompute(m) == m["integrity_seal"]

    @pytest.mark.parametrize("path", [("role",), ("forge_verdict", "action_taken"),
                                      ("forge_verdict", "dcg_status"), ("compliance_bypass_record",)])
    def test_tampering_any_field_breaks_seal(self, path):
        m = json.loads(json.dumps(manifest(forge(skip=True)), default=str))
        node = m
        for k in path[:-1]:
            node = node[k]
        node[path[-1]] = "TAMPERED"
        assert recompute(m) != m["integrity_seal"]
