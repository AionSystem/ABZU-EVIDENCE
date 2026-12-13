"""Unit tests for manifest.write_manifest — exercises the real module with real gate output."""
import hashlib
import json
from datetime import datetime

import pytest
from freezegun import freeze_time

from aionsystem_test.forge_audit import merge_gate_registers
from aionsystem_test.manifest import write_manifest
from helpers import build_register


def forge(skip=False):
    return merge_gate_registers(build_register(), build_register(), skip_compliance=skip)


def write(tmp_path, role="test", fr=None, dry_run=False, **kw):
    return write_manifest(role=role, input_task_hash="h", forge_result=fr if fr is not None else forge(),
                          manifest_dir=str(tmp_path), dry_run=dry_run, **kw)


def test_returns_dict(tmp_path):
    assert isinstance(write(tmp_path, dry_run=True), dict)


def test_contains_64_char_seal(tmp_path):
    assert len(write(tmp_path, dry_run=True)["integrity_seal"]) == 64


def test_seal_matches_recomputation(tmp_path):
    m = write(tmp_path, dry_run=True)
    body = {k: v for k, v in m.items() if k != "integrity_seal"}
    assert hashlib.sha256(json.dumps(body, sort_keys=True, default=str).encode()).hexdigest() == m["integrity_seal"]


def test_dry_run_writes_no_file(tmp_path):
    write(tmp_path, dry_run=True)
    assert not (tmp_path / "compliance_manifest.json").exists()


def test_file_written_and_valid_json(tmp_path):
    m = write(tmp_path)
    on_disk = json.loads((tmp_path / "compliance_manifest.json").read_text())
    assert on_disk["integrity_seal"] == m["integrity_seal"]


def test_prev_not_created_on_first_write(tmp_path):
    write(tmp_path)
    assert not (tmp_path / "compliance_manifest.json.prev").exists()


def test_prev_rotation_on_second_write(tmp_path):
    write(tmp_path, role="first")
    write(tmp_path, role="second")
    prev = json.loads((tmp_path / "compliance_manifest.json.prev").read_text())
    cur = json.loads((tmp_path / "compliance_manifest.json").read_text())
    assert prev["role"] == "first" and cur["role"] == "second"


def test_prev_chain_does_not_triple_backup(tmp_path):
    for r in ("a", "b", "c"):
        write(tmp_path, role=r)
    assert list(tmp_path.glob("*.prev.prev")) == []
    assert json.loads((tmp_path / "compliance_manifest.json.prev").read_text())["role"] == "b"


def test_corrupted_prev_does_not_break_rotation(tmp_path):
    write(tmp_path, role="a")
    write(tmp_path, role="b")
    (tmp_path / "compliance_manifest.json.prev").write_bytes(b"invalid json {{{")
    assert write(tmp_path, role="c")["role"] == "c"


def test_bypass_record_when_skip_compliance(tmp_path):
    m = write(tmp_path, fr=forge(skip=True), dry_run=True)
    assert m["compliance_bypass_record"]


def test_bypass_record_none_when_no_skip(tmp_path):
    assert write(tmp_path, dry_run=True)["compliance_bypass_record"] is None


def test_frameworks_applied_lists_all_six(tmp_path):
    fw = write(tmp_path, dry_run=True)["frameworks_applied"]
    assert set(fw) == {"CAL", "FA", "FSVE", "POLY_ENGINEER", "FORGE", "PDE"}


def test_forge_verdict_present(tmp_path):
    v = write(tmp_path, dry_run=True)["forge_verdict"]
    assert v["dcg_status"] and v["cgp_action"] and v["forge_version"] == "2.1"


def test_forge_verdict_none_without_forge_result(tmp_path):
    m = write_manifest(role="r", input_task_hash="h", manifest_dir=str(tmp_path), dry_run=True)
    assert m["forge_verdict"] is None and m["cal_audit"] is None


def test_empty_role_raises(tmp_path):
    with pytest.raises(AssertionError):
        write(tmp_path, role="")


def test_seal_covers_role(tmp_path):
    with freeze_time("2024-01-01"):
        a = write(tmp_path, role="a", dry_run=True)["integrity_seal"]
        b = write(tmp_path, role="b", dry_run=True)["integrity_seal"]
    assert a != b


def test_timestamp_is_utc_iso(tmp_path):
    ts = write(tmp_path, dry_run=True)["timestamp"]
    assert datetime.fromisoformat(ts).utcoffset().total_seconds() == 0


def test_role_in_output(tmp_path):
    assert write(tmp_path, role="my-role", dry_run=True)["role"] == "my-role"


def test_fsve_tensor_serialised(tmp_path):
    from aionsystem_test.fsve_score import build_score_tensor
    t = build_score_tensor(0.8, 0.9, 0, 3, None)
    m = write(tmp_path, dry_run=True, fsve_tensor=t)
    assert m["fsve_score"]["seal_sha256"] == t.seal_sha256
