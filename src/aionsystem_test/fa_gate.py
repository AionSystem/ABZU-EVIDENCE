"""
fa_gate.py — FA v4.0 compliance gate for generated function metadata.

Version: 1.3.0
Implements POLY-ENGINEER v2.2 §4 (FA Compliance Integration).

Checks that generated code's function docstrings carry the FA praxis
metadata block: speech_act, computability_class, abstraction_bargain.
These are the three FTT checks most material for generated test code:

  FTT-11 (Speech Act): the generated test function's illocutionary force
    must be declared — is it ASSERTIVE (returns a value), DIRECTIVE
    (triggers a side effect), or COMMISSIVE (promises future behaviour)?

  FTT-13 (Computability Boundary): does the function terminate?
    If it calls LLM APIs, network calls, or spawns processes, the
    termination bound must be declared (e.g., "IO-BOUND, timeout=60s").

  FTT-14 (Abstraction Bargain): what does the function trade in exchange
    for hiding its implementation? The bargain must be named.

These checks fire after CAL gate. A BLOCK from CAL gate skips FA gate.

FA v4.0 on this module itself:
  FTT-11: run_fa_gate is DIRECTIVE + ASSERTIVE.
  FTT-13: FINITE — O(F) where F = number of function defs in the AST.
  FTT-14: callers receive FaAuditResult, not raw docstrings or AST nodes.
"""

import ast
from dataclasses import dataclass, field
from typing import Literal

from .config import FaTier


@dataclass(frozen=True)
class FaFinding:
    ftt_id: str
    severity: Literal["CRITICAL", "HIGH", "MEDIUM", "LOW"]
    function_name: str
    description: str
    remediation: str


@dataclass
class FaAuditResult:
    tier: FaTier
    praxis_checks_passed: int
    praxis_checks_failed: int
    fqi_score: float          # estimated 0–1; 1.0 if all checks pass
    fqi_rating: str
    findings: list[FaFinding] = field(default_factory=list)
    overall_status: Literal["PASS", "WARN", "FAIL"] = "PASS"
    action_taken: Literal["ALLOW", "WARN", "BLOCK"] = "ALLOW"


_TIER_REQUIRED_FA: dict[FaTier, set[str]] = {
    "SOVEREIGN": {"FTT-11", "FTT-13", "FTT-14"},
    "HIGH":      {"FTT-11", "FTT-13", "FTT-14"},
    "MEDIUM":    {"FTT-11", "FTT-13"},
    "LOW":       {"FTT-11"},
}

_SPEECH_ACT_KEYWORDS = {"assertive", "directive", "commissive", "declarative", "expressive", "speech_act"}
_COMPUTABILITY_KEYWORDS = {"finite", "io-bound", "computability", "computability_class", "terminates", "minsky"}
_BARGAIN_KEYWORDS = {"abstraction_bargain", "abstraction bargain", "the bargain", "the price"}


def _check_speech_act(node: ast.FunctionDef | ast.AsyncFunctionDef) -> FaFinding | None:
    """FTT-11: illocutionary force declared in docstring."""
    docstring = (ast.get_docstring(node) or "").lower()
    if not any(kw in docstring for kw in _SPEECH_ACT_KEYWORDS):
        return FaFinding(
            ftt_id="FTT-11",
            severity="HIGH",
            function_name=node.name,
            description=f"Function '{node.name}' at line {node.lineno}: illocutionary force not declared.",
            remediation="Add 'speech_act: ASSERTIVE/DIRECTIVE/COMMISSIVE' to the docstring praxis block.",
        )
    return None


def _check_computability(node: ast.FunctionDef | ast.AsyncFunctionDef) -> FaFinding | None:
    """FTT-13: computability class / termination bound declared."""
    docstring = (ast.get_docstring(node) or "").lower()
    if not any(kw in docstring for kw in _COMPUTABILITY_KEYWORDS):
        return FaFinding(
            ftt_id="FTT-13",
            severity="HIGH",
            function_name=node.name,
            description=f"Function '{node.name}' at line {node.lineno}: computability class not declared.",
            remediation="Add 'computability_class: FINITE/IO-BOUND/...' and termination bound to docstring.",
        )
    return None


def _check_abstraction_bargain(node: ast.FunctionDef | ast.AsyncFunctionDef) -> FaFinding | None:
    """FTT-14: abstraction bargain declared."""
    docstring = (ast.get_docstring(node) or "").lower()
    if not any(kw in docstring for kw in _BARGAIN_KEYWORDS):
        return FaFinding(
            ftt_id="FTT-14",
            severity="MEDIUM",
            function_name=node.name,
            description=f"Function '{node.name}' at line {node.lineno}: abstraction bargain not declared.",
            remediation="Add 'abstraction_bargain: ...' to the docstring describing the trade-off.",
        )
    return None


_FA_CHECKERS = {
    "FTT-11": _check_speech_act,
    "FTT-13": _check_computability,
    "FTT-14": _check_abstraction_bargain,
}


def _fqi_rating(score: float) -> str:
    if score >= 0.90: return "EXCELLENT"
    if score >= 0.70: return "GOOD"
    if score >= 0.50: return "ADEQUATE"
    if score >= 0.30: return "POOR"
    return "DEFICIENT"


def run_fa_gate(
    source_code: str,
    tier: FaTier = "HIGH",
    dry_run: bool = False,
) -> FaAuditResult:
    """
    Run the FA v4.0 compliance gate on generated source code.

    Only checks public functions (not prefixed with `_`).
    Private functions and test helpers are excluded — they carry lower
    FA obligation because they are not in the public contract surface.

    Precondition: source_code is a non-empty string of Python source.
    Postcondition:
      result.fqi_score in [0.0, 1.0]
      result.praxis_checks_passed + result.praxis_checks_failed == total checks run

    FA praxis:
      speech_act: DIRECTIVE + ASSERTIVE
      computability_class: FINITE — O(F·C) where F = public functions, C = 3 checks
      abstraction_bargain: callers receive FaAuditResult typed summary, not AST details.
    """
    assert source_code, "source_code must be non-empty"

    required_ftts = _TIER_REQUIRED_FA.get(tier, set())
    all_findings: list[FaFinding] = []
    functions_checked = 0

    try:
        tree = ast.parse(source_code)
    except SyntaxError:
        # CAL gate should have caught this; return graceful degradation
        return FaAuditResult(
            tier=tier, praxis_checks_passed=0, praxis_checks_failed=1,
            fqi_score=0.0, fqi_rating="DEFICIENT",
            findings=[FaFinding(
                ftt_id="FTT-11", severity="CRITICAL",
                function_name="<module>",
                description="SyntaxError in source — FA gate cannot run.",
                remediation="Fix syntax errors first (CAL gate should have caught this).",
            )],
            overall_status="FAIL", action_taken="BLOCK",
        )

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.name.startswith("_"):
                continue  # skip private; focus FA checks on public API surface
            functions_checked += 1
            for ftt_id in required_ftts:
                checker = _FA_CHECKERS.get(ftt_id)
                if checker:
                    finding = checker(node)
                    if finding:
                        all_findings.append(finding)

    total_checks = functions_checked * len(required_ftts)
    checks_failed = len(all_findings)
    checks_passed = max(0, total_checks - checks_failed)
    fqi_score = checks_passed / total_checks if total_checks > 0 else 1.0

    if checks_failed == 0:
        overall_status, action_taken = "PASS", "ALLOW"
    elif tier in ("SOVEREIGN", "HIGH"):
        overall_status = "FAIL"
        action_taken = "BLOCK" if not dry_run else "ALLOW"
    elif tier == "MEDIUM":
        overall_status, action_taken = "WARN", "WARN"
    else:
        overall_status, action_taken = "WARN", "ALLOW"

    return FaAuditResult(
        tier=tier,
        praxis_checks_passed=checks_passed,
        praxis_checks_failed=checks_failed,
        fqi_score=round(fqi_score, 3),
        fqi_rating=_fqi_rating(fqi_score),
        findings=all_findings,
        overall_status=overall_status,
        action_taken=action_taken,
    )
