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
    # PRAXIS v0.7
    ("PRAXIS-v0.7.md", 17, "## SOURCE SUMMARIES"),
    ("PRAXIS-v0.7.md", 252, "## CORE THESIS"),
    ("PRAXIS-v0.7.md", 290, "### STAGE 0"),
    ("PRAXIS-v0.7.md", 296, "**FTT-1 "),
    ("PRAXIS-v0.7.md", 318, "**FTT-2 "),
    ("PRAXIS-v0.7.md", 341, "**FTT-3 "),
    ("PRAXIS-v0.7.md", 369, "**FTT-4 "),
    ("PRAXIS-v0.7.md", 410, "**FTT-5 "),
    ("PRAXIS-v0.7.md", 445, "**FTT-6 "),
    ("PRAXIS-v0.7.md", 487, "**FTT-7 "),
    ("PRAXIS-v0.7.md", 525, "**FTT-8 "),
    ("PRAXIS-v0.7.md", 560, "**FTT-9 "),
    ("PRAXIS-v0.7.md", 598, "**FTT-10 "),
    ("PRAXIS-v0.7.md", 645, "**FTT-11 "),
    ("PRAXIS-v0.7.md", 702, "**FTT-12 "),
    ("PRAXIS-v0.7.md", 763, "**FTT-13 "),
    ("PRAXIS-v0.7.md", 813, "**FTT-14 "),
    ("PRAXIS-v0.7.md", 863, "### STAGE 1"),
    ("PRAXIS-v0.7.md", 906, "### STAGE 3"),
    ("PRAXIS-v0.7.md", 931, "#### Systematic Domain Classification"),
    ("PRAXIS-v0.7.md", 976, "#### Computability Class Declaration"),
    ("PRAXIS-v0.7.md", 1022, "### STAGE 4"),
    ("PRAXIS-v0.7.md", 1102, "## CONSTRAINTS"),
    ("PRAXIS-v0.7.md", 1196, "## OPEN DEVELOPMENT"),
    # CAL v0.2
    ("CAL-v0.2.md", 24, "§0 — Core Thesis"),
    ("CAL-v0.2.md", 343, "§3 — FTT Pre"),
    ("CAL-v0.2.md", 346, "LAYER A"),
    ("CAL-v0.2.md", 673, "LAYER B"),
    ("CAL-v0.2.md", 674, "FTT‑CAL‑01"),
    ("CAL-v0.2.md", 841, "LAYER C"),
    ("CAL-v0.2.md", 1003, "§4 — PRAXIS Stage Architecture"),
    ("CAL-v0.2.md", 1062, "§7 — CAL Correctness"),
    ("CAL-v0.2.md", 1117, "§10 — Constraints"),
    ("CAL-v0.2.md", 1142, "FTT‑4 Minsky certification status is mandatory for all loops"),
    ("CAL-v0.2.md", 1148, "FTT‑ECI‑06 is non"),
    # SBUP
    ("SBUP-v1.1.0.md", 29, "## §0 — Purpose"),
    ("SBUP-v1.1.0.md", 42, "## §1 — Foundational Principles"),
    ("SBUP-v1.1.0.md", 54, "## §2 — The Unified Gates"),
    ("SBUP-v1.1.0.md", 114, "## §3 — Depth Tiers"),
    ("SBUP-v1.1.0.md", 139, "## §4 — Version Update Protocol"),
    ("SBUP-v1.1.0.md", 189, "## §6 — SBUP Exit Gate"),
    ("SBUP-v1.1.0.md", 209, "## §7 — Integration"),
    # SCORING BEDROCK
    ("SCORING-BEDROCK-v0.6.md", 8, "§0 — What this is"),
    ("SCORING-BEDROCK-v0.6.md", 54, "§0.4 FSVE disposition"),
    ("SCORING-BEDROCK-v0.6.md", 59, "§0.5 Declared sources"),
    ("SCORING-BEDROCK-v0.6.md", 76, "§1 — The subject"),
    ("SCORING-BEDROCK-v0.6.md", 106, "§2 — The scale"),
    ("SCORING-BEDROCK-v0.6.md", 153, "§3 — The purpose"),
    ("SCORING-BEDROCK-v0.6.md", 196, "§4 — The three checks"),
    ("SCORING-BEDROCK-v0.6.md", 238, "§4.2 Fixed consequence-class list"),
    ("SCORING-BEDROCK-v0.6.md", 322, "§5.1 The complete score"),
    ("SCORING-BEDROCK-v0.6.md", 504, "§6 — The invariant"),
    ("SCORING-BEDROCK-v0.6.md", 769, "§15 — SB Default Registry"),
    # USR
    ("USR-v1.0.md", 7, "## SECTION 0"),
    ("USR-v1.0.md", 19, "## SECTION 1"),
    ("USR-v1.0.md", 118, "## SECTION 6"),
    ("USR-v1.0.md", 188, "## SECTION 9"),
    # FSVE v4.4
    ("FSVE-v4.4.md", 268, "## §0 — System Classification"),
    ("FSVE-v4.4.md", 935, "## §6 — Score Object"),
    ("FSVE-v4.4.md", 1331, "## §6-A"),
    ("FSVE-v4.4.md", 1367, "## §7 — Epistemic Cartography"),
    ("FSVE-v4.4.md", 4034, "## §39 — Execution Trace"),
    # FSVE-EXTENSIONS
    ("FSVE-EXTENSIONS-v2.0.md", 22, "## §EXT-0"),
    ("FSVE-EXTENSIONS-v2.0.md", 171, "## §EXT-1"),
    ("FSVE-EXTENSIONS-v2.0.md", 326, "## §EXT-2"),
    ("FSVE-EXTENSIONS-v2.0.md", 387, "## §EXT-3"),
    ("FSVE-EXTENSIONS-v2.0.md", 1205, "## §EXT-9"),
    # RMF
    ("RMF-v0.6.md", 80, "§1 — PURPOSE"),
    ("RMF-v0.6.md", 117, "§2 — FOUNDATIONAL PRINCIPLES"),
    ("RMF-v0.6.md", 288, "§4 — ENUMERATION LAYER"),
    ("RMF-v0.6.md", 991, "§7 — VERIFICATION LAYER"),
    ("RMF-v0.6.md", 1476, "§8 — CONSTITUTIONAL LAYER"),
    ("RMF-v0.6.md", 2082, "§11 — NBP ENTRIES"),
    ("RMF-v0.6.md", 2380, "§14 — DECLARED LIMITATIONS"),
    ("RMF-v0.6.md", 2694, "§16 — INTEGRITY SEAL"),
    # DUAL-HELIX
    ("DUAL-HELIX-v2.0.md", 16, "## THE ARCHITECTURE"),
    ("DUAL-HELIX-v2.0.md", 30, "## THE PROMPT"),
    ("DUAL-HELIX-v2.0.md", 64, "## WHAT CHANGED FROM v1.2"),
    ("DUAL-HELIX-v2.0.md", 78, "## USAGE NOTE"),
    # review/
    ("TEF-v0.3.md", 56, "Section 1 — The Components"),
    ("TEF-v0.3.md", 65, "Section 2 — The Tag Set"),
    ("TEF-v0.3.md", 160, "Section 4 — The Fracture Detector"),
    ("TEF-v0.3.md", 385, "Section 8 — How to Run"),
    ("TEF-v0.3.md", 655, "Section 15 — Migration Table"),
    ("TEF-v0.3.md", 686, "Appendix A — Defect Register"),
    ("PKPF-v0.6.md", 54, "Section 1 — The Components"),
    ("PKPF-v0.6.md", 73, "Section 2 — Mode Selection"),
    ("PKPF-v0.6.md", 222, "Section 4 — Trajectory REPERTOIRE"),
    ("PKPF-v0.6.md", 548, "Section 5 — Fusion Findings"),
    ("PKPF-v0.6.md", 730, "Section 6 — Worked Examples"),
    ("PKPF-v0.6.md", 1482, "Section 7 — Harvest Block"),
    ("PKPF-v0.6.md", 1556, "Section 8 — Limitations"),
    ("PKPF-v0.6.md", 1700, "PROTOCOL INTEGRITY RECORD"),
    # batch 5
    ("BUILD-PROTOCOL-v1.0.md", 43, "§P — PURPOSE AND τ"),
    ("BUILD-PROTOCOL-v1.0.md", 88, "§B — BUILD PROTOCOL"),
    ("BUILD-PROTOCOL-v1.0.md", 171, "§F — STANDING FRAMEWORKS"),
    ("BUILD-PROTOCOL-v1.0.md", 478, "TIER 7"),
    ("BUILD-PROTOCOL-v1.0.md", 531, "§M — MIGRATION TABLE"),
    ("BUILD-PROTOCOL-v1.0.md", 613, "BUILD PROTOCOL INTEGRITY RECORD"),
    ("BEDROCK-PROMPTING-PROTOCOL-v1.0.md", 25, "## 1. Confident fabrication"),
    ("BEDROCK-PROMPTING-PROTOCOL-v1.0.md", 111, "## Core directive block"),
    ("BEDROCK-PROMPTING-PROTOCOL-v1.0.md", 123, "## Sources"),
    ("CURRENT-RIDER-PROTOCOL-v3.1.md", 35, "§0 — THE TWO SOURCE"),
    ("CURRENT-RIDER-PROTOCOL-v3.1.md", 147, "§5 — THE SCOPE BOUNDARY"),
    ("CURRENT-RIDER-PROTOCOL-v3.1.md", 222, "§7 — THE PASTE-READY BLOCK"),
    ("CURRENT-RIDER-PROTOCOL-v3.1.md", 276, "§8 — THE FALSIFIABILITY TEST"),
    ("CURRENT-RIDER-PROTOCOL-v3.1.md", 434, "§13 — STATUS"),
    ("BEDROCK-RED-TEAM-PROTOCOL-v3.1.md", 40, "§0 — CROSS-FRAMEWORK"),
    ("BEDROCK-RED-TEAM-PROTOCOL-v3.1.md", 110, "§4 — THE SIX CHECKS"),
    ("BEDROCK-RED-TEAM-PROTOCOL-v3.1.md", 273, "§8 — THE DIRECTIVE BLOCK"),
    ("BEDROCK-RED-TEAM-PROTOCOL-v3.1.md", 395, "§12 — INTEGRITY RECORD"),
    ("ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md", 55, "## Checks"),
    ("ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md", 118, "## Operating sequence"),
    ("ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md", 162, "## Output format"),
    ("ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md", 256, "## Open findings"),
    ("ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md", 274, "## Independent Demonstration"),
    ("ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md", 458, "## Directive block"),
    # batch 6
    ("LUDIC-v5.1.md", 16, "§P — PURPOSE"),
    ("LUDIC-v5.1.md", 187, "§5 — PRE-FLIGHT ROUTING"),
    ("LUDIC-v5.1.md", 413, "§13 — HARVEST"),
    ("LUDIC-v5.1.md", 472, "§14 — SYNTHESIS"),
    ("LUDIC-v5.1.md", 515, "§16 — MIGRATION TABLE"),
    ("RESEARCH-v3.1.md", 10, "§P — PURPOSE"),
    ("RESEARCH-v3.1.md", 120, "§4 — THE THREE-PHASE ENGINE"),
    ("RESEARCH-v3.1.md", 223, "§6 — THE CONFIDENCE FORMULA"),
    ("RESEARCH-v3.1.md", 263, "§7 — THE RESEARCH ARTIFACT"),
    ("RESEARCH-v3.1.md", 521, "§11 — MIGRATION"),
    ("WHY-PROTOCOL-v0.4.md", 25, "# GAP-HUNT RECORD"),
    ("WHY-PROTOCOL-v0.4.md", 169, "# §3 — The Split"),
    ("WHY-PROTOCOL-v0.4.md", 270, "# §5 — The Descent Protocol"),
    ("WHY-PROTOCOL-v0.4.md", 324, "# §6 — The Stopping Rule"),
    ("WHY-PROTOCOL-v0.4.md", 548, "# §14 — PASTE-READY"),
    ("WHY-PROTOCOL-v0.4.md", 629, "# PROTOCOL INTEGRITY RECORD"),
    # batch 7
    ("PDE-v0.6.md", 84, "## §S — EXECUTION SUBSTRATE"),
    ("PDE-v0.6.md", 247, "## §4 — Scoring Architecture"),
    ("PDE-v0.6.md", 302, "## §5 — Scan Execution"),
    ("PDE-v0.6.md", 1019, "## §13 — ScoreTensor"),
    ("PDE-v0.6.md", 1093, "## §20 — Diff-Scan"),
    ("PDE-v0.6.md", 1502, "## §M — MIGRATION TABLE"),
    ("MPTE-v1.2.md", 258, "## §2 — META-DOMAIN TAXONOMY"),
    ("MPTE-v1.2.md", 695, "## §5 — BRANCHING ENGINE"),
    ("MPTE-v1.2.md", 988, "## §7 — META-SEVERITY MODEL"),
    ("MPTE-v1.2.md", 1315, "## §10 — SELF-APPLICATION"),
    ("MPTE-v1.2.md", 1654, "## §M — RECONCILIATION"),
    ("PCE-v0.1.md", 22, "WHAT PCE IS"),
    ("PCE-v0.1.md", 188, "PRE-ENGAGEMENT GATE"),
    ("PCE-v0.1.md", 259, "INSTRUMENTS"),
    ("PCE-v0.1.md", 578, "PROTOCOL INTEGRITY RECORD"),
    ("OCTOPUS-v1.3.md", 39, "2. Framework DNA"),
    ("OCTOPUS-v1.3.md", 144, "3. The Five Stages"),
    ("OCTOPUS-v1.3.md", 311, "5. OCTOPUS Verdict"),
    ("OCTOPUS-v1.3.md", 504, "10. Handoff Block"),
    ("PLIMSOLL-v1.1.0.md", 26, "## 0. The Failures"),
    ("PLIMSOLL-v1.1.0.md", 144, "## 2. The Cardinal Rule"),
    ("PLIMSOLL-v1.1.0.md", 397, "## 5. The Verifier"),
    ("PLIMSOLL-v1.1.0.md", 651, "## 8. Self-Application"),
    ("PLIMSOLL-v1.1.0.md", 847, "## 12. Glossary"),
    # batch 8
    ("STRUCTURAL-GRAMMAR-v1.0.md", 165, "## PREAMBLE"),
    ("STRUCTURAL-GRAMMAR-v1.0.md", 652, "## IV. PLAN PRIMITIVES"),
    ("STRUCTURAL-GRAMMAR-v1.0.md", 1343, "## XXV. THE READ RULES"),
    ("STRUCTURAL-GRAMMAR-v1.0.md", 2425, "## XXII. EPISTEMIC LAYER"),
    ("STRUCTURAL-GRAMMAR-v1.0.md", 3350, "## XXX. THE HONEST STATE"),
    ("STRUCTURAL-GRAMMAR-v1.0.md", 3819, "## XXXIII. THE PURPOSE METRIC"),
    ("UAIRF-v1.1.md", 47, "## §0 — Purpose"),
    ("UAIRF-v1.1.md", 776, "## §7 — Operational Property Record"),
    ("UAIRF-v1.1.md", 1950, "## §16 — Result Status"),
    ("UAIRF-v1.1.md", 2487, "## §24 — Relationship to Structural Grammar"),
    ("UAIRF-v1.1.md", 2600, "## §26 — Stopping and Version Control"),
    ("LEGAL-v3.1.md", 98, "## §2: The Fifteen"),
    ("LEGAL-v3.1.md", 608, "## §3: The LEGAL"),
    ("LEGAL-v3.1.md", 670, "## §4: The LEGAL Verdict"),
    ("LEGAL-v3.1.md", 737, "## §5: On S4"),
    ("LEGAL-v3.1.md", 833, "## §9: Validation"),
    # sandbox and verification
    ("AION-SANDBOX-PART-4-AUDIT-CHAIN.md", 257, "4.8 Verification Procedure"),
    ("AION-SANDBOX-PART-4-AUDIT-CHAIN.md", 213, "4.6 Daily Seals"),
    ("AION-SANDBOX-PART-3-POLICY-SCHEMA.md", 438, "3.5 Validation Rules"),
    ("AION-SANDBOX-PART-5-LIFECYCLE.md", 129, "5.4 Phase 3"),
    ("AION-SANDBOX-PART-7-HONEST-STATE.md", 126, "7.4 The First Build"),
    ("UNIVERSAL-VM-SPEC-v0.6.md", 211, "## 10. Invariants"),
    ("UNIVERSAL-VM-SPEC-v0.6.md", 913, "## 16. Tool totality"),
    ("UNIVERSAL-VM-SPEC-v0.6.md", 976, "## 17. The second oracle"),
]


@pytest.mark.parametrize("name,line,prefix", ANCHORS, ids=lambda v: str(v)[:34])
def test_readme_line_anchor_is_accurate(name, line, prefix):
    path = next(FW.glob(f"*/{name}"))
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines[line - 1].startswith(prefix), f"{name}:{line} is {lines[line-1][:60]!r}"


def test_spec_files_are_not_empty_and_keep_their_version_headers():
    expected = {"CAL-v0.3.md": "CODE‑AS‑LANGUAGE v0.3", "FUNCTIONAL-ARCHITECTURE-v4.0.md": "FUNCTIONAL-ARCHITECTURE v4.0",
                "POLY-ENGINEER-v2.2.md": "POLY-ENGINEER v2.2", "PRAXIS-v0.7.md": "PRAXIS v0.7",
                "SBUP-v1.1.0.md": "(SBUP) v1.1.0", "DUAL-HELIX-v2.0.md": "DUAL-HELIX v2.0",
                "SCORING-BEDROCK-v0.6.md": "SCORING BEDROCK v0.6", "FSVE-v4.4.md": "FSVE v4.4",
                "FSVE-EXTENSIONS-v2.0.md": "FSVE-EXTENSIONS v2.0", "RMF-v0.6.md": "(RMF) v0.6",
                "TEF-v0.3.md": "Evidential Framework — v0.3", "PKPF-v0.6.md": "(PKPF) — v0.6",
                "BUILD-PROTOCOL-v1.0.md": "BUILD PROTOCOL v1.0", "BEDROCK-PROMPTING-PROTOCOL-v1.0.md": "Bedrock Prompting Protocol",
                "CURRENT-RIDER-PROTOCOL-v3.1.md": "CURRENT RIDER PROTOCOL v3.1", "BEDROCK-RED-TEAM-PROTOCOL-v3.1.md": "BEDROCK RED-TEAM PROTOCOL v3.1",
                "ADVOCATUS-DIABOLI-PROTOCOL-v0.9.md": "Advocatus Diaboli Protocol",
                "LUDIC-v5.1.md": "LUDIC v5.1", "RESEARCH-v3.1.md": "RESEARCH v3.1", "WHY-PROTOCOL-v0.4.md": "WHY PROTOCOL v0.4",
                "PDE-v0.6.md": "PELLUCID DIAGNOSTIC ENGINE v0.6", "MPTE-v1.2.md": "(MPTE) v1.2", "PCE-v0.1.md": "PCE v0.1",
                "OCTOPUS-v1.3.md": "OCTOPUS v1.3", "PLIMSOLL-v1.1.0.md": "PLIMSOLL v1.1.0",
                "STRUCTURAL-GRAMMAR-v1.0.md": "THE STRUCTURAL GRAMMAR", "UAIRF-v1.1.md": "UNIVERSAL ADVERSARIAL INVARIANT REVIEW FRAMEWORK", "LEGAL-v3.1.md": "LEGAL v3.1",
                "UNIVERSAL-VM-SPEC-v0.6.md": "Universal Bytecode VM", "AION-SANDBOX-PART-1-STRUCTURAL-READ.md": "AION_SANDBOX"}
    for name, header in expected.items():
        text = next(FW.glob(f"*/{name}")).read_text(encoding="utf-8")
        assert len(text) > 4_000 and header in "\n".join(text.splitlines()[:3]), name
    # USR has a title but no version header block
    assert "USR v1.0" in "\n".join((FW / "scoring" / "USR-v1.0.md").read_text(encoding="utf-8").splitlines()[:2])
    # CAL v0.2 is supplied without a title line; its version is stated in the header block instead.
    v02 = (FW / "coding" / "CAL-v0.2.md").read_text(encoding="utf-8").splitlines()
    assert "Version: 0.2" in "\n".join(v02[:8])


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


def test_every_domain_folder_is_in_the_top_level_layout_diagram():
    top = (FW / "README.md").read_text()
    for d in domain_dirs():
        assert f"{d.name}/" in top, f"{d.name}/ missing from the layout diagram in frameworks/README.md"


def test_discrepancy_ids_are_unique_and_referenced_ids_exist():
    rows = []
    for d in domain_dirs():
        rows += re.findall(r"^\| (D\d+) \|", (d / "README.md").read_text(), re.M)
    assert len(rows) == len(set(rows)) and len(rows) >= 95
    tasks = (FW / "FRAMEWORK-TASKS.md").read_text()
    for ref in set(re.findall(r"\bD(\d+)\b", tasks)):
        assert f"D{ref}" in rows, f"FRAMEWORK-TASKS.md cites D{ref} which is not in coding/README.md"


def test_pdf_specs_are_present_and_indexed():
    pdf = FW / "review" / "KEYSTONE-DESCENT-v1.6.pdf"
    assert pdf.read_bytes()[:5] == b"%PDF-", "Keystone Descent must be stored verbatim as a PDF"
    assert pdf.name in (FW / "review" / "README.md").read_text()
    assert pdf.name in (FW / "README.md").read_text()
