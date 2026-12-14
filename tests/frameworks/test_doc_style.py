"""Style guards for the repo's navigation docs: front matter, tags, and map completeness."""
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
FW = ROOT / "frameworks"
DOCS = [ROOT / "README.md", ROOT / "STRUCTURE.md", ROOT / "SUMMARIES.md", FW / "README.md",
        *sorted(FW.glob("*/README.md"))]
REQUIRED = ("title", "doc_type", "scope", "status", "updated", "tags", "related")


def front_matter(path):
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n"), f"{path.relative_to(ROOT)} has no front matter"
    block = text.split("---\n", 2)[1]
    return dict(re.findall(r"^([a-z_]+):\s*(.*)$", block, re.M))


@pytest.mark.parametrize("doc", DOCS, ids=lambda p: str(p.relative_to(ROOT)))
def test_front_matter_has_required_keys_and_tags(doc):
    fm = front_matter(doc)
    for key in REQUIRED:
        assert key in fm and fm[key].strip(), f"{doc.relative_to(ROOT)} missing {key}"
    tags = [t.strip() for t in fm["tags"].strip("[]").split(",") if t.strip()]
    assert len(tags) >= 3, f"{doc.relative_to(ROOT)} needs at least 3 tags"
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", fm["updated"].strip())


def test_domain_readmes_declare_their_domain():
    for readme in FW.glob("*/README.md"):
        assert front_matter(readme).get("domain") == readme.parent.name


def test_old_structure_file_is_gone():
    assert not (ROOT / "STRUCTURE.mf").exists()


def test_structure_map_lists_every_package_module_and_framework_file():
    text = (ROOT / "STRUCTURE.md").read_text(encoding="utf-8")
    for module in (ROOT / "src" / "aionsystem_test").glob("*.py"):
        assert module.name in text, f"{module.name} missing from STRUCTURE.md"
    for spec in FW.glob("*/*"):
        if spec.suffix in {".md", ".pdf"} and spec.name != "README.md":
            assert spec.name in text, f"{spec.relative_to(ROOT)} missing from STRUCTURE.md"


def test_summaries_mention_every_framework_file():
    text = (ROOT / "SUMMARIES.md").read_text(encoding="utf-8")
    for spec in FW.glob("*/*"):
        if spec.suffix in {".md", ".pdf"} and spec.name != "README.md":
            assert spec.name in text, f"{spec.relative_to(ROOT)} missing from SUMMARIES.md"


def test_readme_badge_numbers_match_their_alt_text_and_the_real_spec_count():
    """Found by an outside review: the alt text said one number and the badge URL rendered another."""
    import re
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    for alt_num, url_num in re.findall(r"!\[[A-Z ]+ (\d+)_[A-Z_]+\]\(https://img\.shields\.io/badge/[A-Z]+-(\d+)__", text):
        assert alt_num == url_num, f"badge alt {alt_num} != url {url_num}"
    specs = [p for p in FW.glob("*/*") if p.is_file() and p.name != "README.md"]
    m = re.search(r"FRAMEWORKS-(\d+)__SPECS", text)
    assert m and int(m.group(1)) == len(specs), f"spec badge {m and m.group(1)} != {len(specs)} files"
