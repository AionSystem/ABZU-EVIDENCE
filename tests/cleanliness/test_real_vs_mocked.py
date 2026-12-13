"""Guards for the real/mocked split (see tests/README.md)."""
import pathlib
import subprocess
import sys

from helpers import MOCK_RE

ROOT = pathlib.Path(__file__).resolve().parents[2]


def _collect(*args):
    out = subprocess.run(
        [sys.executable, "-m", "pytest", "tests", "--collect-only", "-q", "-p", "no:cacheprovider",
         "--ignore=tests/cleanliness", *args],
        cwd=ROOT, capture_output=True, text=True,
    ).stdout
    return {ln.split(" ")[0] for ln in out.splitlines() if "::" in ln}


def test_every_test_is_exactly_one_of_real_or_mocked():
    allt, real, mocked = _collect(), _collect("-m", "real"), _collect("-m", "mocked")
    assert allt and real and mocked
    assert real | mocked == allt
    assert not (real & mocked)


def test_redteam_tests_contain_no_mocks_at_all():
    """A red-team test that patches the thing it attacks proves nothing."""
    offenders = [str(p) for p in (ROOT / "tests" / "redteam").glob("*.py") if MOCK_RE.search(p.read_text())]
    assert offenders == []


def test_redteam_tests_are_all_classified_real():
    red = {t for t in _collect("-m", "redteam")}
    assert red and red <= _collect("-m", "real")


def test_real_tests_are_the_majority():
    allt, real = _collect(), _collect("-m", "real")
    assert len(real) / len(allt) >= 0.75
