"""Tests for cli.main(): argument parsing, Config overrides, exit codes, JSON output."""
import json
import sys
from types import SimpleNamespace

import pytest

from aionsystem_test import cli
from aionsystem_test.forge_audit import merge_gate_registers
from aionsystem_test.fsve_score import build_score_tensor
from aionsystem_test.magnify import MagnifyResult
from aionsystem_test.amplify import AmplifyResult
from helpers import build_finding, build_register


def magnify_result(**kw):
    base = dict(recommended=["hypothesis"], fresh=[], fragile=[], stale=[], installed=[], install_failures=[],
                skipped_fragile=[], llm_error=None, parse_error=None, dry_run=False)
    return MagnifyResult(**{**base, **kw})


def amplify_result(**kw):
    forge = kw.pop("forge", merge_gate_registers(build_register(), build_register()))
    base = dict(attempts=1, best_pass_rate=1.0, threshold_reached=True, committed=True, forge_result=forge,
                fsve_tensor=build_score_tensor(0.8, 0.9, 0, 1, None), llm_errors=[], smoke_issues=[], dry_run=False)
    return AmplifyResult(**{**base, **kw})


@pytest.fixture
def run(monkeypatch, capsys):
    """run(argv, magnify=..., amplify=...) → (exit_code, stdout, calls)."""
    for k in list(__import__("os").environ):
        if k.startswith("AIONSYSTEM_"):
            monkeypatch.delenv(k)

    def _run(*argv, mag=None, amp=None):
        calls = SimpleNamespace(magnify=None, amplify=None)

        def fake_mag(**kw):
            calls.magnify = kw
            return mag or magnify_result()

        def fake_amp(**kw):
            calls.amplify = kw
            return amp or amplify_result()

        monkeypatch.setattr(cli, "magnify", fake_mag)
        monkeypatch.setattr(cli, "amplify", fake_amp)
        monkeypatch.setattr(sys, "argv", ["aionsystem-test", *argv])
        code = 0
        try:
            cli.main()
        except SystemExit as e:
            code = e.code
        cap = capsys.readouterr()
        calls.err = cap.err
        return code, cap.out, calls
    return _run


# ── parsing ────────────────────────────────────────────────────────────────
def test_command_is_required(run):
    assert run()[0] == 2


def test_unknown_command_rejected(run):
    assert run("explode")[0] == 2


@pytest.mark.parametrize("flag,val", [("--cal-tier", "ULTRA"), ("--pde-profile", "TURBO"), ("--forge-cq", "abc")])
def test_invalid_flag_values_rejected(run, flag, val):
    assert run("amplify", flag, val)[0] == 2


def test_magnify_defaults_forwarded(run):
    code, _, calls = run("magnify")
    assert code == 0
    assert (calls.magnify["test_dir"], calls.magnify["max_packages"], calls.magnify["dry_run"]) == ("tests", 20, False)


def test_magnify_flags_forwarded(run):
    _, _, calls = run("magnify", "--test-dir", "t", "--max", "5", "--dry-run")
    assert (calls.magnify["test_dir"], calls.magnify["max_packages"], calls.magnify["dry_run"]) == ("t", 5, True)


def test_amplify_flags_forwarded(run):
    _, _, calls = run("amplify", "--target", "pkg", "--test-dir", "t", "--num", "7", "--threshold", "0.5", "--dry-run")
    a = calls.amplify
    assert (a["target_dir"], a["test_dir"], a["num_tests"], a["threshold"], a["dry_run"]) == ("pkg", "t", 7, 0.5, True)


# ── config overrides ────────────────────────────────────────────────────────
def test_cli_flags_override_config(run):
    _, _, calls = run("amplify", "--cal-compliance", "--fa-compliance", "--cal-tier", "SOVEREIGN",
                      "--fa-tier", "LOW", "--forge-cq", "0.5", "--pde-profile", "DEEP",
                      "--pde-confidence-floor", "0.8", "--manifest-dir", "/m", "--skip-compliance",
                      "--dry-run-compliance", "--json-output")
    c = calls.amplify["config"]
    assert (c.cal_compliance, c.fa_compliance, c.cal_tier, c.fa_tier) == (True, True, "SOVEREIGN", "LOW")
    assert (c.forge_cq, c.pde_scan_profile, c.pde_confidence_floor, c.manifest_dir) == (0.5, "DEEP", 0.8, "/m")
    assert c.skip_compliance and c.dry_run_compliance and c.json_output


def test_env_config_is_used_when_flag_absent(run, monkeypatch):
    monkeypatch.setenv("AIONSYSTEM_CAL_TIER", "LOW")
    monkeypatch.setenv("AIONSYSTEM_FA_TIER", "MEDIUM")
    monkeypatch.setenv("AIONSYSTEM_PYPI_FRAGILITY_MODE", "STRICT")
    _, _, a = run("amplify")
    assert (a.amplify["config"].cal_tier, a.amplify["config"].fa_tier) == ("LOW", "MEDIUM")
    _, _, m = run("magnify")
    assert m.magnify["config"].pypi_fragility_mode == "STRICT"


def test_flag_beats_env(run, monkeypatch):
    monkeypatch.setenv("AIONSYSTEM_CAL_TIER", "LOW")
    _, _, calls = run("amplify", "--cal-tier", "SOVEREIGN")
    assert calls.amplify["config"].cal_tier == "SOVEREIGN"


def test_magnify_fragility_flag(run):
    _, _, calls = run("magnify", "--pypi-fragility-mode", "PERMISSIVE")
    assert calls.magnify["config"].pypi_fragility_mode == "PERMISSIVE"


def test_skip_compliance_warns(run):
    assert "skip-compliance active" in run("amplify", "--skip-compliance")[1]


# ── exit codes ──────────────────────────────────────────────────────────────
def test_magnify_success_exit_zero(run):
    assert run("magnify")[0] == 0


def test_magnify_install_failure_exits_one(run):
    code, out, _ = run("magnify", mag=magnify_result(install_failures=["x: boom"]))
    assert code == 1 and "install failure" in out and "x: boom" in out


def test_amplify_success_exit_zero(run):
    assert run("amplify")[0] == 0


def test_amplify_forge_block_exits_one(run):
    crit = merge_gate_registers(build_register([build_finding(severity="CRITICAL")]), build_register())
    code, out, _ = run("amplify", amp=amplify_result(forge=crit))
    assert code == 1 and "FORGE BLOCK" in out


def test_amplify_threshold_not_reached_exits_one(run):
    code, out, _ = run("amplify", amp=amplify_result(threshold_reached=False, best_pass_rate=0.4, committed=False))
    assert code == 1 and "Threshold not reached" in out and "40.0%" in out


def test_amplify_dry_run_below_threshold_exits_zero(run):
    code, _, _ = run("amplify", "--dry-run",
                     amp=amplify_result(threshold_reached=False, dry_run=True, fsve_tensor=None, committed=False))
    assert code == 0


# ── output ──────────────────────────────────────────────────────────────────
def test_amplify_prints_forge_and_fsve_summaries(run):
    _, out, _ = run("amplify")
    assert "FORGE v2.1 DCG: CONVERGED" in out and "FSVE v4.3 ScoreTensor" in out and "Seal:" in out


def test_amplify_summary_mentions_bypass_and_inter_domain(run):
    bypass = merge_gate_registers(None, None, skip_compliance=True)
    assert "bypass recorded" in run("amplify", amp=amplify_result(forge=bypass))[1]
    cal = build_register([build_finding(severity="HIGH", region="line 3", forge_role="SA")])
    fa = build_register([build_finding(severity="HIGH", region="function 'g' line 3", forge_role="EL")])
    inter = merge_gate_registers(cal, fa)
    assert "inter-domain" in run("amplify", amp=amplify_result(forge=inter))[1]


def test_volatility_cap_message(run):
    t = build_score_tensor(1.0, 1.0, 0, 1, 0.5)
    assert "Volatility cap applied" in run("amplify", amp=amplify_result(fsve_tensor=t))[1]


def test_amplify_json_output_stdout_is_pure_json(run):
    _, out, calls = run("amplify", "--json-output")
    data = json.loads(out)  # the WHOLE stdout parses
    assert data["threshold_reached"] is True and data["fsve_tensor"]["seal_sha256"]
    assert data["forge_result"]["dcg_status"] == "CONVERGED"
    assert "FSVE v4.3 ScoreTensor" in calls.err and "FSVE v4.3 ScoreTensor" not in out  # human text went to stderr


def test_magnify_json_output_is_pure_json_and_keeps_nulls(run):
    _, out, _ = run("magnify", "--json-output", mag=magnify_result(llm_error=None))
    data = json.loads(out)
    assert data["recommended"] == ["hypothesis"] and data["llm_error"] is None


def test_json_output_still_sets_exit_code_and_reports_on_stderr(run):
    code, out, calls = run("amplify", "--json-output",
                           amp=amplify_result(threshold_reached=False, best_pass_rate=0.4, committed=False))
    assert code == 1 and json.loads(out)["threshold_reached"] is False and "Threshold not reached" in calls.err


def test_no_json_without_flag(run):
    code, out, calls = run("magnify")
    assert "{\n" not in out and calls.err == ""


def test_block_reports_block_only_not_threshold(run):
    crit = merge_gate_registers(build_register([build_finding(severity="CRITICAL")]), build_register())
    _, out, _ = run("amplify", amp=amplify_result(forge=crit, threshold_reached=False))
    assert "FORGE BLOCK" in out and "Threshold not reached" not in out


# ── helpers ─────────────────────────────────────────────────────────────────
def test_to_json_safe_handles_nested_types():
    out = cli._to_json_safe({"a": (1, 2), "b": frozenset({"x"}), "c": None, "d": object})
    assert out["a"] == [1, 2] and out["b"] == ["x"] and out["c"] is None and isinstance(out["d"], str)


def test_to_json_safe_dataclass_roundtrips_through_json():
    json.dumps(cli._to_json_safe(amplify_result()))
