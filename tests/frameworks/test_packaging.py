"""First-upload readiness: metadata is consistent and the built wheel is complete. The wheel build is slow-marked."""
import re
import shutil
import subprocess
import sys
import tomllib
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
META = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]


def test_version_matches_the_package_and_the_readme_front_matter():
    import abzu_evidence
    assert META["version"] == abzu_evidence.__version__
    assert re.search(rf"^version: {re.escape(META['version'])}$", (ROOT / "README.md").read_text(), re.M)


def test_pypi_readme_is_plain_markdown_without_front_matter_or_relative_links():
    text = (ROOT / META["readme"]["file"]).read_text()
    assert not text.startswith("---")
    assert not re.findall(r"\]\((?!https?://|#|mailto:)[^)]+\)", text), "PyPI cannot resolve relative links"


def test_license_file_is_plain_text_and_matches_the_declared_license():
    text = (ROOT / "LICENSE").read_text()
    assert "Apache License" in text[:80] and "Version 2.0, January 2004" in text[:200] and "```" not in text
    assert "END OF TERMS AND CONDITIONS" in text
    assert META["license"] == "Apache-2.0"                      # SPDX expression, not the deprecated table
    assert META["license-files"] == ["LICENSE", "NOTICE", "LICENSE-DOCS.md"]
    for name in ("NOTICE", "LICENSE-DOCS.md", "TRADEMARK.md"):
        assert (ROOT / name).exists(), name
    assert "CC BY 4.0" in (ROOT / "LICENSE-DOCS.md").read_text()


def test_alpha_status_is_declared():
    assert "Development Status :: 3 - Alpha" in META["classifiers"]


@pytest.mark.slow
def test_built_wheel_contains_the_profiles_dockerfile_licence_and_entry_point(tmp_path):
    out = tmp_path / "dist"
    r = subprocess.run([sys.executable, "-m", "build", "--wheel", "--outdir", str(out), str(ROOT)],
                       capture_output=True, text=True, timeout=300)
    if r.returncode != 0 and any(m in r.stderr + r.stdout for m in ("No module named build", "Could not find a version", "Connection", "ProxyError")):
        pytest.skip("the 'build' package or the package index is not reachable")
    assert r.returncode == 0, r.stderr[-800:]
    names = zipfile.ZipFile(next(out.glob("*.whl"))).namelist()
    assert any(n.endswith("sandbox/data/profiles/amplify.generated_tests.json") for n in names)
    assert any(n.endswith("data/Dockerfile.sandbox") for n in names)
    assert any(n.endswith("licenses/LICENSE") for n in names)
    assert not any(n.startswith(("tests/", "frameworks/")) for n in names)
    ep = zipfile.ZipFile(next(out.glob("*.whl"))).read(next(n for n in names if n.endswith("entry_points.txt"))).decode()
    assert "abzu-evidence = abzu_evidence.cli:main" in ep


def test_citation_file_matches_the_package_and_is_valid_yaml():
    import yaml
    cff = yaml.safe_load((ROOT / "CITATION.cff").read_text())
    assert cff["version"] == META["version"] and cff["license"] == META["license"]
    assert cff["repository-code"].endswith("/ABZU-EVIDENCE") and cff["doi"].startswith("10.5281/zenodo.")
    assert cff["authors"][0]["family-names"] and cff["cff-version"] == "1.2.0"
