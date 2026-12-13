"""Policy tests: CRITICAL-blocks default, relaxation, bypass wording, validation errors (no asserts)."""
import subprocess
import sys

import pytest

from aionsystem_test.config import Config
from aionsystem_test.forge_audit import merge_gate_registers
from helpers import build_finding, build_register

CRIT = lambda: build_register([build_finding(severity="CRITICAL", finding_confidence=0.2)])  # noqa: E731


def test_critical_blocks_by_default_even_with_tiny_pdes():
    r = CRIT()
    assert r.pdes < 0.1 and r.forge_cgp_action == "BLOCK"


def test_critical_policy_can_be_relaxed_at_register_level():
    r = build_register([build_finding(severity="CRITICAL", finding_confidence=0.2)], block_on_critical=False)
    assert r.forge_cgp_action != "BLOCK"


def test_merge_blocks_on_critical_by_default():
    r = merge_gate_registers(CRIT(), build_register())
    assert r.action_taken == "BLOCK" and r.cgp_action == "BLOCK"


def test_merge_relaxed_policy_escalates_to_human_review():
    r = merge_gate_registers(CRIT(), build_register(), block_on_critical=False)
    assert (r.dcg_status, r.cgp_action, r.action_taken) == ("STALLED", "HUMAN_REVIEW", "WARN")


def test_non_critical_never_blocked_by_policy():
    r = build_register([build_finding(severity="HIGH", finding_confidence=0.2)])
    assert r.forge_cgp_action != "BLOCK"


def test_config_block_on_critical_default_and_env(monkeypatch):
    assert Config().block_on_critical is True
    monkeypatch.setenv("AIONSYSTEM_BLOCK_ON_CRITICAL", "false")
    assert Config.from_env().block_on_critical is False


def test_bypassed_register_verdict_says_bypassed():
    r = merge_gate_registers(None, None, skip_compliance=True)
    v = r.merged_register.forge_council_verdict
    assert "BYPASSED" in v and "NOT evidence" in v and r.merged_register.forge_cgp_action == "HUMAN_REVIEW"


def test_verdict_declares_council_weighting():
    v = merge_gate_registers(build_register(), build_register()).merged_register.forge_council_verdict
    assert "Council weighting" in v and "polymath" in v.lower()


def test_validation_survives_python_O():
    """Preconditions must still fire with asserts stripped (python -O)."""
    code = ("from aionsystem_test.llm import call_llm\n"
            "try:\n    call_llm('', 'x')\nexcept ValueError:\n    print('OK')\n")
    out = subprocess.run([sys.executable, "-O", "-c", code], capture_output=True, text=True)
    assert out.stdout.strip() == "OK", out.stderr


def test_no_assert_statements_left_in_package():
    import ast
    import pathlib
    import aionsystem_test
    for py in pathlib.Path(aionsystem_test.__file__).parent.glob("*.py"):
        assert not [n for n in ast.walk(ast.parse(py.read_text())) if isinstance(n, ast.Assert)], py.name
