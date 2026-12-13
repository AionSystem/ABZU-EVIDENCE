"""The mutation table must track the code: every pattern still occurs exactly once (else it silently tests nothing)."""
import importlib.util
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("mutation_check", ROOT / "tools" / "mutation_check.py")
mc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mc)


def test_every_mutation_pattern_occurs_exactly_once():
    bad = [r for _, ok, r in mc.pattern_status() if not ok]
    assert bad == []


def test_every_mutation_changes_the_code():
    assert all(old != new for _, _, old, new in mc.MUTANTS)


def test_the_table_is_substantial_and_spans_the_package():
    files = {f for f, *_ in mc.MUTANTS}
    assert len(mc.MUTANTS) >= 25
    assert {"pypi_checker.py", "magnify.py", "llm.py", "safety_screen.py", "amplify.py", "fsve_score.py",
            "config.py", "cal_gate.py", "cli.py", "manifest.py"} <= files
