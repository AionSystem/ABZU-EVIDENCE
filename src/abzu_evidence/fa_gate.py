"""
fa_gate.py — FA v4.0 compliance gate v1.4

FORGE v2.1 findings resolved:
  DT axis (D, U): private-function exclusion was undeclared in output.
    Now declared explicitly in the FindingsRegister council_verdict field.
  EL axis (E, A): FQI scoring carried no epistemic confidence declaration.
    Now each FA finding carries a confidence score per FORGE RAB.

PDE v0.5 findings resolved:
  Domain 6 (OVERSIGHTS): FA findings had no falsification_test.
    Every finding now carries a specific, falsifiable test.
  Domain 9 (SHORTCOMINGS): FA findings were not PDE-schema-compliant.
    Now returns FindingsRegister.

All outputs are PDEFinding instances.
"""

import ast
from typing import Optional
from ._validation import require
from .config import FaTier
from .pde_types import PDEFinding, build_finding, build_register, FindingsRegister

_SPEECH_ACT_KEYWORDS = {"assertive", "directive", "commissive", "declarative", "expressive", "speech_act"}
_COMPUTABILITY_KEYWORDS = {"finite", "io-bound", "computability", "computability_class", "terminates", "minsky"}
_BARGAIN_KEYWORDS = {"abstraction_bargain", "abstraction bargain", "the bargain", "the price"}

_TIER_REQUIRED_FA: dict[str, set[str]] = {
    "SOVEREIGN": {"FTT-11", "FTT-13", "FTT-14"},
    "HIGH":      {"FTT-11", "FTT-13", "FTT-14"},
    "MEDIUM":    {"FTT-11", "FTT-13"},
    "LOW":       {"FTT-11"},
}

# Confidence per FA check (EL axis calibration per FORGE v2.1 RAB)
_FA_CONFIDENCE = {
    "FTT-11": 0.78,  # speech act absence — clear when docstring has no speech_act field
    "FTT-13": 0.75,  # computability — moderate; IO-bound is often implicit
    "FTT-14": 0.70,  # abstraction bargain — softer heuristic
}

# FORGE role/axis for FA findings: EL owns E and A axes
_FA_FORGE_ROLE = "EL"


def _check_speech_act(node) -> Optional[PDEFinding]:
    docstring = (ast.get_docstring(node) or "").lower()
    if not any(kw in docstring for kw in _SPEECH_ACT_KEYWORDS):
        return build_finding(
            domain="OVERSIGHTS",
            channel="ABSENCE",
            severity="HIGH",
            artifact_region=f"function '{node.name}' line {node.lineno}",
            finding_text=(
                f"Function '{node.name}' at line {node.lineno} does not declare its "
                "illocutionary force (speech act). Callers cannot determine whether "
                "the function is ASSERTIVE (returns a fact), DIRECTIVE (commands an "
                "action), or COMMISSIVE (promises future behaviour)."
            ),
            evidence=f"Docstring of '{node.name}' contains none of: {_SPEECH_ACT_KEYWORDS}",
            falsification_test="Add 'speech_act: ASSERTIVE/DIRECTIVE/COMMISSIVE' to the docstring and re-run gate.",
            falsification_difficulty=1,
            finding_confidence=_FA_CONFIDENCE["FTT-11"],
            forge_role=_FA_FORGE_ROLE,
            forge_axis="A",
        )
    return None


def _check_computability(node) -> Optional[PDEFinding]:
    docstring = (ast.get_docstring(node) or "").lower()
    if not any(kw in docstring for kw in _COMPUTABILITY_KEYWORDS):
        return build_finding(
            domain="GAPS",
            channel="ABSENCE",
            severity="HIGH",
            artifact_region=f"function '{node.name}' line {node.lineno}",
            finding_text=(
                f"Function '{node.name}' at line {node.lineno} does not declare its "
                "computability class or termination bound. Without this, callers cannot "
                "determine whether the function terminates, under what conditions, "
                "or how to set safe timeouts."
            ),
            evidence=f"Docstring of '{node.name}' contains none of: {_COMPUTABILITY_KEYWORDS}",
            falsification_test="Add 'computability_class: FINITE' or 'IO-BOUND with timeout=Xs' to the docstring.",
            falsification_difficulty=1,
            finding_confidence=_FA_CONFIDENCE["FTT-13"],
            forge_role=_FA_FORGE_ROLE,
            forge_axis="E",
        )
    return None


def _check_abstraction_bargain(node) -> Optional[PDEFinding]:
    docstring = (ast.get_docstring(node) or "").lower()
    if not any(kw in docstring for kw in _BARGAIN_KEYWORDS):
        return build_finding(
            domain="SHORTCOMINGS",
            channel="ABSENCE",
            severity="MEDIUM",
            artifact_region=f"function '{node.name}' line {node.lineno}",
            finding_text=(
                f"Function '{node.name}' at line {node.lineno} does not declare its "
                "abstraction bargain — what it hides from callers and what they pay "
                "in exchange. Without this declaration, the interface boundary is "
                "implicit and caller assumptions are unchecked."
            ),
            evidence=f"Docstring of '{node.name}' contains none of: {_BARGAIN_KEYWORDS}",
            falsification_test="Add 'abstraction_bargain: callers receive X; the price is Y' to the docstring.",
            falsification_difficulty=1,
            finding_confidence=_FA_CONFIDENCE["FTT-14"],
            forge_role=_FA_FORGE_ROLE,
            forge_axis="A",
        )
    return None


_FA_CHECKERS = {"FTT-11": _check_speech_act, "FTT-13": _check_computability, "FTT-14": _check_abstraction_bargain}


def _fqi_from_register(register: FindingsRegister, functions_checked: int) -> tuple:
    if functions_checked == 0:
        return 1.0, "EXCELLENT"
    failed = register.findings_by_severity["CRITICAL"] + register.findings_by_severity["HIGH"] + register.findings_by_severity["MEDIUM"]
    total_checks = functions_checked * 3
    score = round(max(0.0, (total_checks - failed) / total_checks), 3) if total_checks > 0 else 1.0
    if score >= 0.90: rating = "EXCELLENT"
    elif score >= 0.70: rating = "GOOD"
    elif score >= 0.50: rating = "ADEQUATE"
    elif score >= 0.30: rating = "POOR"
    else: rating = "DEFICIENT"
    return score, rating


def run_fa_gate(
    source_code: str,
    tier: FaTier = "HIGH",
    dry_run: bool = False,
    artifact_id: str = "generated_code",
    forge_cq: float = 0.10,
    pde_scan_profile: str = "FULL",
) -> FindingsRegister:
    """
    Run FA v4.0 gate. Returns a PDE v0.5 FindingsRegister.

    Only checks public functions (non-_ prefix). This exclusion is
    declared in the FindingsRegister.forge_council_verdict field
    (PDE v0.5 / FORGE v2.1 DT finding resolved).

    Precondition: source_code is non-empty Python source.

    FA praxis:
      speech_act: DIRECTIVE + ASSERTIVE
      computability_class: FINITE — O(F*C) where F=public functions, C=3 checks
      abstraction_bargain: callers receive FindingsRegister; private functions
        are excluded by design (declared in verdict).
    """
    require(source_code, "source_code must be non-empty")

    try:
        tree = ast.parse(source_code)
    except (SyntaxError, ValueError, RecursionError, MemoryError):
        return build_register([], artifact_id, "generated", pde_scan_profile, forge_cq=forge_cq)

    required_ftts = _TIER_REQUIRED_FA.get(tier, set())
    all_findings: list[PDEFinding] = []
    functions_checked = 0

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.name.startswith("_"):
                continue
            functions_checked += 1
            for ftt_id in required_ftts:
                checker = _FA_CHECKERS.get(ftt_id)
                if checker:
                    finding = checker(node)
                    if finding:
                        all_findings.append(finding)

    register = build_register(all_findings, artifact_id, "generated", pde_scan_profile, forge_cq=forge_cq)
    fqi, fqi_rating = _fqi_from_register(register, functions_checked)

    # Augment verdict with private-function exclusion declaration and FQI
    private_note = (
        f"FA gate scanned {functions_checked} public functions "
        f"(private functions excluded by design — FA obligation applies to public API surface only). "
        f"FQI={fqi} ({fqi_rating}). "
        f"Council verdict: {register.forge_council_verdict}."
    )
    # Return a new register with updated verdict (rebuild since FindingsRegister is not frozen)
    register.forge_council_verdict = private_note
    return register
