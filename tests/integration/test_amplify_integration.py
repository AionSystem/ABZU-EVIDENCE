"""Integration: real amplify() end to end.

Stubbed at the edges only: the LLM (`call_llm`), the sandbox venv/pip subprocesses and the
sandbox pytest run. Source gates, FORGE merge, FSVE tensor, manifest and file commits are real.
"""
import json

import pytest

from aionsystem_test import amplify as amp
from aionsystem_test.llm import LLMResult

from conftest_data import GOOD_TESTS, BARE_EXCEPT_TESTS


@pytest.fixture
def env(amplify_env):
    return amplify_env


def run(env, **kw):
    cfg = kw.pop("config", None) or env.cfg()
    return amp.amplify(target_dir="src", test_dir="tests", config=cfg, **kw)


def test_llm_failure_on_initial_generation_returns_early(env):
    env.llm_ok = False
    r = run(env)
    assert r.attempts == 0 and r.llm_errors and not r.committed and r.manifest is None


def test_dry_run_commits_nothing_and_never_runs_sandbox(env):
    r = run(env, dry_run=True)
    assert r.dry_run and not r.committed and env.pytest_calls == 0
    assert not (env.tmp / "tests" / "test_amplified.py").exists()
    assert r.forge_result is not None


def test_threshold_reached_commits_generated_tests(env):
    r = run(env)
    assert r.threshold_reached and r.committed
    assert (env.tmp / "tests" / "test_amplified.py").read_text() == GOOD_TESTS


def test_markdown_fences_are_stripped_before_commit(env):
    env.llm_text = "```python\n" + GOOD_TESTS + "```"
    run(env)
    assert (env.tmp / "tests" / "test_amplified.py").read_text() == GOOD_TESTS


def test_threshold_not_reached_saves_fallback_not_commit(env):
    env.pass_rates = [0.2]
    r = run(env)
    assert not r.threshold_reached and not r.committed
    assert (env.tmp / "out" / "last_amplified_attempt.py").exists()
    assert not (env.tmp / "last_amplified_attempt.py").exists()  # nothing written to the cwd
    assert not (env.tmp / "tests" / "test_amplified.py").exists()
    assert env.pytest_calls == 3  # max_retries
    assert r.manifest is not None  # the manifest is still written for failed runs


def test_fix_loop_improves_then_commits(env):
    env.pass_rates = [0.3, 0.97]
    r = run(env)
    assert r.threshold_reached and r.committed and env.pytest_calls == 2
    assert r.best_pass_rate == 0.97 and env.llm_calls == 2  # generate + one fix


def test_fix_llm_failure_stops_loop_and_is_recorded(env, monkeypatch):
    env.pass_rates = [0.3]
    calls = {"n": 0}
    orig = amp.call_llm

    def flaky(*a, **k):
        calls["n"] += 1
        return orig(*a, **k) if calls["n"] == 1 else LLMResult(success=False, text=None, error="fix down")

    monkeypatch.setattr(amp, "call_llm", flaky)
    r = run(env)
    assert any("Fix attempt 1" in e for e in r.llm_errors) and env.pytest_calls == 1


def test_cal_block_prevents_commit_even_when_tests_pass(env):
    env.llm_text = BARE_EXCEPT_TESTS
    r = run(env)
    assert r.threshold_reached and r.forge_result.action_taken == "BLOCK"
    assert not r.committed and not (env.tmp / "tests" / "test_amplified.py").exists()


def test_skip_compliance_bypass_is_recorded_in_manifest(env):
    env.llm_text = BARE_EXCEPT_TESTS
    r = run(env, config=env.cfg(skip_compliance=True))
    assert r.committed  # bypass lets it through...
    assert r.manifest["compliance_bypass_record"]  # ...but never silently
    assert r.manifest["forge_verdict"]["dcg_status"] == "BYPASSED"


def test_fsve_tensor_is_sealed_and_in_manifest(env):
    r = run(env)
    assert len(r.fsve_tensor.seal_sha256) == 64
    assert r.manifest["fsve_score"]["seal_sha256"] == r.fsve_tensor.seal_sha256


def test_manifest_written_to_configured_dir_and_rotated_on_second_run(env):
    run(env)
    run(env)
    d = env.tmp / "out"
    assert (d / "compliance_manifest.json").exists() and (d / "compliance_manifest.json.prev").exists()


def test_temporal_momentum_comes_from_prior_manifest(env):
    first = run(env)
    second = run(env)
    assert first.fsve_tensor.t_m == 0.0
    assert second.fsve_tensor.t_m == pytest.approx(second.fsve_tensor.ev - first.fsve_tensor.ev, abs=1e-4)


def test_manifest_seal_is_valid_after_run(env):
    import hashlib
    run(env)
    m = json.loads((env.tmp / "out" / "compliance_manifest.json").read_text())
    body = {k: v for k, v in m.items() if k != "integrity_seal"}
    assert hashlib.sha256(json.dumps(body, sort_keys=True, default=str).encode()).hexdigest() == m["integrity_seal"]


def test_sandbox_venv_failure_returns_smoke_issue(env, monkeypatch):
    def bad_run(*a, **k):
        raise OSError("no venv")
    monkeypatch.setattr(amp.subprocess, "run", bad_run)
    r = run(env)
    assert r.attempts == 0 and any("venv creation failed" in s for s in r.smoke_issues) and not r.committed


def test_fragility_axis_counts_failed_sandbox_installs(env, monkeypatch):
    calls = {"n": 0}

    def run(cmd, *a, **k):
        calls["n"] += 1
        if "install" in [str(c) for c in cmd]:
            raise OSError("pip failed")
        return types_ns(stdout="", stderr="", returncode=0)

    from types import SimpleNamespace as types_ns
    monkeypatch.setattr(amp.subprocess, "run", run)
    r = run_amp(env)
    assert r.fsve_tensor.f_x == 1.0 and any("sandbox install" in s for s in r.smoke_issues)


def run_amp(env):
    return amp.amplify(target_dir="src", test_dir="tests", config=env.cfg())


def test_committed_file_ends_with_newline(env):
    run_amp(env)
    assert (env.tmp / "tests" / "test_amplified.py").read_text().endswith("\n")


def test_fragility_zero_when_all_sandbox_installs_succeed(env):
    assert run_amp(env).fsve_tensor.f_x == 0.0
