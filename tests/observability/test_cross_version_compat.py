"""load_previous_ev must tolerate manifests from other versions / hand-edited files."""
import json

import pytest

from aionsystem_test.fsve_score import load_previous_ev


def write(tmp_path, content, name="manifest.json"):
    p = tmp_path / name
    p.write_text(content if isinstance(content, str) else json.dumps(content))
    return p


def test_reads_ev_from_current_schema(tmp_path):
    assert load_previous_ev(write(tmp_path, {"fsve_score": {"ev": 0.75}})) == 0.75


def test_missing_fsve_score_returns_none(tmp_path):
    assert load_previous_ev(write(tmp_path, {"other": 1})) is None


def test_null_fsve_score_returns_none(tmp_path):
    """amplify runs with no tensor write fsve_score: null."""
    assert load_previous_ev(write(tmp_path, {"fsve_score": None})) is None


def test_missing_ev_returns_none(tmp_path):
    assert load_previous_ev(write(tmp_path, {"fsve_score": {}})) is None


def test_future_schema_with_unknown_fields_does_not_crash(tmp_path):
    p = write(tmp_path, {"schema_version": "99.0", "fsve_score": {"ev": 0.8}, "unknown": [1, 2]})
    assert load_previous_ev(p) == 0.8


def test_prev_file_is_readable_directly(tmp_path):
    assert load_previous_ev(write(tmp_path, {"fsve_score": {"ev": 0.8}}, "compliance_manifest.json.prev")) == 0.8


@pytest.mark.parametrize("content", ["", "not json", "[]", "null", '"str"', "{", '{"fsve_score": []}'])
def test_garbage_manifests_return_none(tmp_path, content):
    assert load_previous_ev(write(tmp_path, content)) is None


@pytest.mark.parametrize("ev", ['"0.8"', "true", "null", "[0.8]", "{}"])
def test_non_numeric_ev_returns_none(tmp_path, ev):
    assert load_previous_ev(write(tmp_path, '{"fsve_score": {"ev": %s}}' % ev)) is None


def test_integer_ev_is_accepted_as_float(tmp_path):
    r = load_previous_ev(write(tmp_path, {"fsve_score": {"ev": 1}}))
    assert r == 1.0 and isinstance(r, float)


def test_real_written_manifest_round_trips(tmp_path):
    from aionsystem_test.fsve_score import build_score_tensor
    from aionsystem_test.manifest import write_manifest
    t = build_score_tensor(0.8, 0.9, 0, 1, None)
    write_manifest(role="r", input_task_hash="h", fsve_tensor=t, manifest_dir=str(tmp_path))
    assert load_previous_ev(tmp_path / "compliance_manifest.json") == t.ev
