"""Guards for the frameworks/ library: the index cannot drift and the README line anchors stay true."""
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
FW = ROOT / "frameworks"


def domain_dirs():
    return sorted(p for p in FW.iterdir() if p.is_dir())


def spec_files(domain):
    return sorted(p for p in domain.glob("*.md") if p.name.lower() != "readme.md")


def test_frameworks_readme_and_domain_readmes_exist():
    assert (FW / "README.md").exists()
    assert domain_dirs(), "no domain folders"
    for d in domain_dirs():
        assert (d / "README.md").exists(), f"{d.name} has no README.md"


@pytest.mark.parametrize("domain", domain_dirs(), ids=lambda d: d.name)
def test_every_spec_file_is_indexed_in_both_readmes(domain):
    top = (FW / "README.md").read_text()
    local = (domain / "README.md").read_text()
    for spec in spec_files(domain):
        assert spec.name in top, f"{spec.name} missing from frameworks/README.md index"
        assert spec.name in local, f"{spec.name} missing from {domain.name}/README.md"


@pytest.mark.parametrize("readme", [FW / "README.md", *[d / "README.md" for d in domain_dirs()]],
                         ids=lambda p: str(p.relative_to(FW)))
def test_relative_links_resolve(readme):
    for target in re.findall(r"\]\((?!https?://|#|mailto:)([^)\s]+)\)", readme.read_text()):
        path = (readme.parent / target.split("#")[0]).resolve()
        assert path.exists(), f"{readme.relative_to(ROOT)} links to missing {target}"


# Line anchors quoted in frameworks/coding/README.md. The spec files are verbatim copies and never
# edited, so these must stay true; if a spec is legitimately replaced, update the README and this table.
ANCHORS = [
    ("CAL-v0.3.md", 56, "§0 — Core Thesis"),
    ("CAL-v0.3.md", 82, "§2 — Source Summaries"),
    ("CAL-v0.3.md", 570, "§3 — FTT Pre"),
    ("CAL-v0.3.md", 573, "LAYER A"),
    ("CAL-v0.3.md", 606, "LAYER B"),
    ("CAL-v0.3.md", 1109, "LAYER C"),
    ("CAL-v0.3.md", 1123, "LAYER D"),
    ("CAL-v0.3.md", 1180, "§9 — Principles"),
    ("CAL-v0.3.md", 1210, "§10 — Constraints"),
    ("CAL-v0.3.md", 1239, "§11 — Display Format"),
    ("CAL-v0.3.md", 1331, "§12 — Activation Protocol"),
    ("CAL-v0.3.md", 1362, "§13 — What This Is Not"),
    ("FUNCTIONAL-ARCHITECTURE-v4.0.md", 114, "## §2 — Taxonomy"),
    ("FUNCTIONAL-ARCHITECTURE-v4.0.md", 243, "## §3 — Function Design Principles"),
    ("FUNCTIONAL-ARCHITECTURE-v4.0.md", 290, "## §5 — The Function Quality Index"),
    ("FUNCTIONAL-ARCHITECTURE-v4.0.md", 397, "## §6 — Function Metadata Schema"),
    ("FUNCTIONAL-ARCHITECTURE-v4.0.md", 572, "## §7 — Function Anti-Patterns"),
    ("FUNCTIONAL-ARCHITECTURE-v4.0.md", 600, "## §8 — Function Testing Patterns"),
    ("FUNCTIONAL-ARCHITECTURE-v4.0.md", 624, "## §9 — Side Effect Taxonomy"),
    ("FUNCTIONAL-ARCHITECTURE-v4.0.md", 680, "## §11 — Language-Specific"),
    ("FUNCTIONAL-ARCHITECTURE-v4.0.md", 803, "### The PRAXIS Function Pre-Check v1.2"),
    ("FUNCTIONAL-ARCHITECTURE-v4.0.md", 1152, "## §15 — The Metalinguistic Question"),
    ("POLY-ENGINEER-v2.2.md", 32, "§2 — Invocation Syntax"),
    ("POLY-ENGINEER-v2.2.md", 55, "§3 — CAL Compliance Integration"),
    ("POLY-ENGINEER-v2.2.md", 100, "§4 — FA Compliance Integration"),
    ("POLY-ENGINEER-v2.2.md", 192, "§6 — Output Manifest"),
    ("POLY-ENGINEER-v2.2.md", 210, "§7 — Dry"),
]


@pytest.mark.parametrize("name,line,prefix", ANCHORS, ids=lambda v: str(v)[:34])
def test_readme_line_anchor_is_accurate(name, line, prefix):
    lines = (FW / "coding" / name).read_text(encoding="utf-8").splitlines()
    assert lines[line - 1].startswith(prefix), f"{name}:{line} is {lines[line-1][:60]!r}"


def test_spec_files_are_not_empty_and_keep_their_version_headers():
    expected = {"CAL-v0.3.md": "CODE‑AS‑LANGUAGE v0.3", "FUNCTIONAL-ARCHITECTURE-v4.0.md": "FUNCTIONAL-ARCHITECTURE v4.0",
                "POLY-ENGINEER-v2.2.md": "POLY-ENGINEER v2.2"}
    for name, header in expected.items():
        text = (FW / "coding" / name).read_text(encoding="utf-8")
        assert len(text) > 10_000 and header in text.splitlines()[0] + text.splitlines()[1]


def test_framework_task_file_exists_and_is_linked():
    tasks = FW / "FRAMEWORK-TASKS.md"
    assert tasks.exists()
    assert "FRAMEWORK-TASKS.md" in (FW / "README.md").read_text()
    text = tasks.read_text()
    for needle in ("CAL v0.4", "FSVE", "standalone", "S1", "S8", "Q1", "Q9"):
        assert needle in text, needle


def test_framework_task_file_audits_every_supplied_spec():
    text = (FW / "FRAMEWORK-TASKS.md").read_text()
    for spec in (p for d in domain_dirs() for p in spec_files(d)):
        stem = re.sub(r"-v[\d.]+\.md$", "", spec.name)
        assert stem.split("-")[0] in text, f"{spec.name} not covered in FRAMEWORK-TASKS.md"
