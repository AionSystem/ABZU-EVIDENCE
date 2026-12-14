"""The threat model must keep its promises: defined terms exist, every cited test path exists, ids are unique."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXT = (ROOT / "THREAT-MODEL.md").read_text(encoding="utf-8")


def test_front_matter_and_version_match_the_package():
    import abzu_evidence
    assert TEXT.startswith("---\n") and f"version: {abzu_evidence.__version__}" in TEXT.split("---\n", 2)[1]


def test_the_three_contested_terms_are_defined():
    for term in ("**Sealed (S0)**", "**Sealed (S1)**", "**Sealed (S2)**", "**Sandboxed, level L1**", "**Sandboxed, level L2**",
                 "**STRICT / CONDITIONAL / PERMISSIVE**", "**BYPASSED**"):
        assert term in TEXT, term


def test_every_cited_test_file_exists():
    cited = set(re.findall(r"`(tests/[A-Za-z0-9_/.\-]+\.py)`", TEXT))
    assert len(cited) >= 8
    missing = sorted(p for p in cited if not (ROOT / p).exists())
    assert missing == []


def test_guarantee_non_guarantee_and_gap_ids_are_unique_and_contiguous():
    for prefix, n in (("G", 11), ("N", 12), ("K", 9)):
        ids = re.findall(rf"^\| ({prefix}\d+) \|", TEXT, re.M)
        assert ids == [f"{prefix}{i}" for i in range(1, n + 1)], (prefix, ids)


def test_no_unverified_claim_slipped_in():
    """The container end to end must stay declared unverified until a test has run it."""
    assert "has not been verified" in TEXT and "S2" in TEXT and "Not implemented" in TEXT or "**Not implemented.**" in TEXT


def test_readme_and_tasks_point_to_it():
    assert "THREAT-MODEL.md" in (ROOT / "README.md").read_text()
    assert "THREAT-MODEL" in (ROOT / "TASKS.md").read_text()
