"""Integration: gates → forge merge → ScoreTensor → write_manifest → reload previous EV."""
import json
from datetime import datetime

from aionsystem_test.cal_gate import run_cal_gate
from aionsystem_test.fa_gate import run_fa_gate
from aionsystem_test.forge_audit import merge_gate_registers
from aionsystem_test.fsve_score import build_score_tensor, load_previous_ev
from aionsystem_test.manifest import write_manifest

GOOD = 'def f():\n    """speech_act: ASSERTIVE\n    computability_class: FINITE\n    abstraction_bargain: x"""\n    return 1\n'
BAD = "def f():\n    try:\n        pass\n    except:\n        pass\n"


def run(tmp_path, code=GOOD, ev=(0.8, 0.8), skip=False, dry_run=False, prev=None):
    forge = merge_gate_registers(run_cal_gate(code), run_fa_gate(code), skip_compliance=skip)
    tensor = build_score_tensor(ev[0], ev[1], 0, 2, prev)
    return write_manifest(role="amplify", input_task_hash="h", forge_result=forge,
                          fsve_tensor=tensor, manifest_dir=str(tmp_path), dry_run=dry_run)


def test_seal_differs_between_clean_and_failing_runs(tmp_path):
    a = run(tmp_path, GOOD, dry_run=True)
    b = run(tmp_path, BAD, dry_run=True)
    assert a["forge_verdict"]["dcg_status"] != b["forge_verdict"]["dcg_status"]
    assert a["integrity_seal"] != b["integrity_seal"]


def test_reload_ev_gives_temporal_momentum_on_next_run(tmp_path):
    first = run(tmp_path)
    loaded = load_previous_ev(tmp_path / "compliance_manifest.json")
    assert loaded == first["fsve_score"]["ev"] == 0.8
    second = build_score_tensor(0.9, 0.9, 0, 2, loaded)
    assert second.t_m == 0.1


def test_missing_manifest_gives_no_previous_ev(tmp_path):
    assert load_previous_ev(tmp_path / "compliance_manifest.json") is None


def test_prev_rotation_chain_keeps_exactly_one_backup(tmp_path):
    for ev in (0.6, 0.7, 0.8):
        run(tmp_path, ev=(ev, ev))
    assert (tmp_path / "compliance_manifest.json").exists()
    assert (tmp_path / "compliance_manifest.json.prev").exists()
    assert list(tmp_path.glob("*.prev.prev")) == []
    assert load_previous_ev(tmp_path / "compliance_manifest.json.prev") == 0.7


def test_bypass_changes_seal_and_records_trail(tmp_path):
    normal = run(tmp_path, dry_run=True)
    bypass = run(tmp_path, dry_run=True, skip=True)
    assert normal["integrity_seal"] != bypass["integrity_seal"]
    assert bypass["compliance_bypass_record"] and normal["compliance_bypass_record"] is None


def test_all_six_frameworks_declared(tmp_path):
    assert len(run(tmp_path, dry_run=True)["frameworks_applied"]) == 6


def test_timestamp_is_utc_iso(tmp_path):
    ts = run(tmp_path, dry_run=True)["timestamp"]
    assert datetime.fromisoformat(ts).utcoffset().total_seconds() == 0


def test_written_file_matches_returned_manifest(tmp_path):
    m = run(tmp_path)
    assert json.loads((tmp_path / "compliance_manifest.json").read_text())["integrity_seal"] == m["integrity_seal"]
