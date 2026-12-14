"""The project is ABZU-EVIDENCE (PyPI: abzu-evidence, import: abzu_evidence). The old name must not creep back."""
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OLD = re.compile(r"aionsystem[_-]test|AIONSYSTEM_", re.I)


def test_distribution_import_and_command_names():
    meta = tomllib.loads((ROOT / "pyproject.toml").read_text())
    assert meta["project"]["name"] == "abzu-evidence"
    assert meta["project"]["scripts"] == {"abzu-evidence": "abzu_evidence.cli:main"}
    assert (ROOT / "src" / "abzu_evidence" / "__init__.py").exists()
    assert not (ROOT / "src" / "aionsystem_test").exists()


def test_old_name_is_gone_from_code_tests_and_current_docs():
    skip = {"CHANGELOG.md"}             # history keeps the old name on purpose
    offenders = []
    for p in list((ROOT / "src").rglob("*.py")) + list((ROOT / "tests").rglob("*.py")) + [
            ROOT / "README.md", ROOT / "pyproject.toml", ROOT / "STRUCTURE.md", ROOT / "SUMMARIES.md", ROOT / "TASKS.md"]:
        if p.name in skip or p.name == "test_naming.py" or "__pycache__" in p.parts:
            continue
        if OLD.search(p.read_text(encoding="utf-8", errors="replace")):
            offenders.append(str(p.relative_to(ROOT)))
    assert offenders == []
