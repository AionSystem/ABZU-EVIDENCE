"""Idempotency: same inputs → same outputs, on the real modules."""
from freezegun import freeze_time

from aionsystem_test.cal_gate import run_cal_gate
from aionsystem_test.fa_gate import run_fa_gate
from aionsystem_test.forge_audit import merge_gate_registers
from aionsystem_test.fsve_score import build_score_tensor
from aionsystem_test.manifest import write_manifest
from aionsystem_test.pde_types import _compute_finding_hash
from helpers import build_finding, build_register

SRC = "def f(x):\n    try:\n        return x\n    except:\n        pass\n"


def shape(reg):
    return sorted((f.severity, f.domain, f.artifact_region, f.finding) for f in reg.findings)


def test_cal_gate_idempotent_on_same_source():
    a, b = run_cal_gate(SRC), run_cal_gate(SRC)
    assert a.total_findings == b.total_findings and shape(a) == shape(b)


def test_fa_gate_idempotent_on_same_source():
    assert shape(run_fa_gate(SRC)) == shape(run_fa_gate(SRC))


def test_finding_hash_function_is_idempotent():
    args = ("id-1", 1, "FLAWS", "V1", "region", "HIGH", "text", "evidence")
    assert _compute_finding_hash(*args) == _compute_finding_hash(*args)


def test_build_finding_is_not_idempotent_by_design():
    """Each finding gets a fresh UUID, so identical inputs yield distinct ids and hashes."""
    a, b = build_finding(finding="same"), build_finding(finding="same")
    assert a.finding_id != b.finding_id and a.finding_hash != b.finding_hash


def test_build_register_idempotent_on_same_finding_objects():
    fs = [build_finding(severity="HIGH"), build_finding(severity="LOW")]
    assert build_register(fs).findings_register_hash == build_register(fs).findings_register_hash


@freeze_time("2023-01-01T00:00:00Z")
def test_score_tensor_idempotent_on_same_inputs_and_time():
    assert build_score_tensor(0.8, 0.9, 1, 4, 0.7).seal_sha256 == build_score_tensor(0.8, 0.9, 1, 4, 0.7).seal_sha256


@freeze_time("2023-01-01T00:00:00Z")
def test_merge_idempotent_on_same_registers():
    cal, fa = run_cal_gate(SRC), run_fa_gate(SRC)
    a, b = merge_gate_registers(cal, fa), merge_gate_registers(cal, fa)
    assert (a.dcg_status, a.action_taken, a.ev_proxy) == (b.dcg_status, b.action_taken, b.ev_proxy)
    assert shape(a.merged_register) == shape(b.merged_register)


def _manifest(forge, tensor):
    return write_manifest(role="r", input_task_hash="h", forge_result=forge, fsve_tensor=tensor, dry_run=True)


@freeze_time("2023-01-01T00:00:00Z")
def test_full_pipeline_manifest_seal_idempotent_under_frozen_time():
    cal, fa = run_cal_gate(SRC), run_fa_gate(SRC)
    forge = merge_gate_registers(cal, fa)
    tensor = build_score_tensor(0.8, 0.8, 0, 1, None)
    assert _manifest(forge, tensor)["integrity_seal"] == _manifest(forge, tensor)["integrity_seal"]


def test_manifest_seal_breaks_on_timestamp_change():
    forge = merge_gate_registers(build_register(), build_register())
    with freeze_time("2023-01-01"):
        a = _manifest(forge, None)["integrity_seal"]
    with freeze_time("2023-01-02"):
        b = _manifest(forge, None)["integrity_seal"]
    assert a != b


def test_seal_breaks_on_finding_change():
    a = merge_gate_registers(build_register([build_finding(severity="HIGH")]), build_register())
    b = merge_gate_registers(build_register([build_finding(severity="CRITICAL")]), build_register())
    with freeze_time("2023-01-01"):
        assert _manifest(a, None)["integrity_seal"] != _manifest(b, None)["integrity_seal"]
