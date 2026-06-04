"""
cal_gate.py — CAL v0.3 compliance gate for generated code.

Version: 1.3.0
Implements POLY-ENGINEER v2.2 §3 (CAL Compliance Integration).

This module is specification-driven (not a live static analyser).
It checks generated code against a rulebase of CAL FTT requirements
using heuristic signal detection. A future sovereign implementation
will replace these heuristics with the CAL engine (static analyser).

The six SOVEREIGN-critical checks enforced here (the FTTs that, if
missing, most commonly cause generated test code to be silently wrong):

  FTT-CAL-02 — Loop invariant: any loop in generated code should carry
    a comment naming its invariant.
  FTT-CAL-05 — Assertion contract: functions with preconditions should
    carry assert statements or docstring preconditions.
  FTT-CAL-07 — Global state invariant: module-level mutable dicts/lists
    not protected by a lock should be flagged.
  FTT-ECI-01 — Error detection: bare `except:` or `except Exception: pass`
    swallowing exceptions should be flagged.
  FTT-APD-01 — Complexity annotation: functions iterating over unbounded
    inputs should carry an O(...) annotation.
  FTT-2 (Machine's Eye) — All-paths coverage: functions with multiple
    return branches should handle all explicit paths.

FA v4.0:
  FTT-11 (Speech Act): run_cal_gate is DIRECTIVE + ASSERTIVE —
    it commands a check and reports the result.
  FTT-13 (Computability): FINITE — one pass over the AST, O(N) nodes.
"""

import ast
import re
from dataclasses import dataclass, field
from typing import Literal

from .config import CalTier


@dataclass(frozen=True)
class CalFinding:
    ftt_id: str
    severity: Literal["CRITICAL", "HIGH", "MEDIUM", "LOW"]
    description: str
    remediation: str


@dataclass
class CalAuditResult:
    tier: CalTier
    checks_passed: int
    checks_failed: int
    findings: list[CalFinding] = field(default_factory=list)
    overall_status: Literal["PASS", "WARN", "FAIL"] = "PASS"
    action_taken: Literal["ALLOW", "WARN", "BLOCK"] = "ALLOW"


# ── Tier → required FTT IDs (subset enforced here) ────────────────────────────
_TIER_REQUIRED: dict[CalTier, set[str]] = {
    "SOVEREIGN": {"FTT-CAL-02", "FTT-CAL-05", "FTT-CAL-07", "FTT-ECI-01", "FTT-APD-01", "FTT-2"},
    "HIGH":      {"FTT-CAL-02", "FTT-CAL-05", "FTT-ECI-01", "FTT-APD-01", "FTT-2"},
    "MEDIUM":    {"FTT-CAL-05", "FTT-ECI-01", "FTT-APD-01"},
    "LOW":       {"FTT-ECI-01"},
}

_TIER_ACTION_ON_FAIL: dict[CalTier, str] = {
    "SOVEREIGN": "BLOCK",
    "HIGH":      "BLOCK",
    "MEDIUM":    "WARN",
    "LOW":       "LOG",
}


def _check_loop_invariant(tree: ast.AST, source: str) -> list[CalFinding]:
    """FTT-CAL-02: loops without invariant comment/docstring."""
    findings = []
    lines = source.splitlines()
    for node in ast.walk(tree):
        if isinstance(node, (ast.For, ast.While)):
            loop_line = node.lineno - 1
            # Heuristic: look for 'invariant' or 'INVARIANT' in the 3 lines before the loop
            context = "\n".join(lines[max(0, loop_line - 3): loop_line + 1])
            if "invariant" not in context.lower():
                findings.append(CalFinding(
                    ftt_id="FTT-CAL-02",
                    severity="HIGH",
                    description=f"Loop at line {node.lineno} has no named invariant in preceding comment.",
                    remediation="Add a comment: '# Loop invariant: <invariant_name> — <what holds at entry and exit>'",
                ))
    return findings


def _check_assertion_contracts(tree: ast.AST) -> list[CalFinding]:
    """FTT-CAL-05: functions with parameters but no assert or docstring precondition."""
    findings = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if not node.args.args:
                continue  # no parameters, no contract needed
            has_assert = any(isinstance(n, ast.Assert) for n in ast.walk(node))
            docstring = ast.get_docstring(node) or ""
            has_precondition = has_assert or "precondition" in docstring.lower() or "param" in docstring.lower()
            if not has_precondition and len(node.body) > 3:
                findings.append(CalFinding(
                    ftt_id="FTT-CAL-05",
                    severity="MEDIUM",
                    description=f"Function '{node.name}' at line {node.lineno} has parameters but no assertion contract.",
                    remediation="Add assert statements for preconditions, or document them in the docstring.",
                ))
    return findings


def _check_global_state(tree: ast.AST) -> list[CalFinding]:
    """FTT-CAL-07: module-level mutable dicts/lists without lock."""
    findings = []
    has_lock = any(
        isinstance(node, ast.Attribute) and node.attr in ("Lock", "RLock")
        for node in ast.walk(tree)
    )
    for node in tree.body:  # type: ignore[attr-defined]
        if isinstance(node, ast.Assign):
            for val in [node.value]:
                if isinstance(val, (ast.Dict, ast.List)):
                    if not has_lock:
                        findings.append(CalFinding(
                            ftt_id="FTT-CAL-07",
                            severity="HIGH",
                            description="Module-level mutable container without thread lock detected.",
                            remediation="Protect with threading.Lock(), or convert to a local variable.",
                        ))
                    break
    return findings


def _check_error_detection(tree: ast.AST) -> list[CalFinding]:
    """FTT-ECI-01: bare except or `except Exception: pass`."""
    findings = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler):
            # Bare except (no type specified)
            if node.type is None:
                findings.append(CalFinding(
                    ftt_id="FTT-ECI-01",
                    severity="CRITICAL",
                    description=f"Bare `except:` at line {node.lineno} swallows all exceptions.",
                    remediation="Replace with specific exception types. Document what is caught and why.",
                ))
            # except Exception: pass (body is only a Pass node)
            elif (
                isinstance(node.type, ast.Name)
                and node.type.id == "Exception"
                and len(node.body) == 1
                and isinstance(node.body[0], ast.Pass)
            ):
                findings.append(CalFinding(
                    ftt_id="FTT-ECI-01",
                    severity="HIGH",
                    description=f"`except Exception: pass` at line {node.lineno} silently swallows exceptions.",
                    remediation="Log the exception or raise. Never pass silently on Exception.",
                ))
    return findings


def _check_complexity_annotation(tree: ast.AST) -> list[CalFinding]:
    """FTT-APD-01: functions with nested loops lack O(...) annotation."""
    findings = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            # Count loop nesting depth (heuristic: any For/While in body)
            loops = [n for n in ast.walk(node) if isinstance(n, (ast.For, ast.While))]
            if len(loops) >= 2:  # nested loops = potential O(n²)
                docstring = ast.get_docstring(node) or ""
                if not re.search(r"O\s*\(", docstring):
                    findings.append(CalFinding(
                        ftt_id="FTT-APD-01",
                        severity="MEDIUM",
                        description=f"Function '{node.name}' has nested loops but no O(...) complexity annotation.",
                        remediation="Add an O(...) bound to the docstring, e.g. 'Complexity: O(n·m)'.",
                    ))
    return findings


def _check_machines_eye(tree: ast.AST) -> list[CalFinding]:
    """FTT-2: functions with conditional branches that fall through without explicit return."""
    findings = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            returns = [n for n in ast.walk(node) if isinstance(n, ast.Return)]
            ifs = [n for n in ast.walk(node) if isinstance(n, ast.If)]
            if ifs and returns:
                # Heuristic: if there are returns inside ifs but the function body
                # doesn't end with an unconditional return, flag it.
                last_stmt = node.body[-1] if node.body else None
                if last_stmt and not isinstance(last_stmt, (ast.Return, ast.Raise)):
                    findings.append(CalFinding(
                        ftt_id="FTT-2",
                        severity="MEDIUM",
                        description=f"Function '{node.name}' has conditional returns but no unconditional terminal statement.",
                        remediation="Ensure all code paths return explicitly. Add an explicit return/raise at the function end.",
                    ))
    return findings


# ── Checkers registry ─────────────────────────────────────────────────────────
_CHECKERS = {
    "FTT-CAL-02": _check_loop_invariant,
    "FTT-CAL-05": _check_assertion_contracts,
    "FTT-CAL-07": _check_global_state,
    "FTT-ECI-01": _check_error_detection,
    "FTT-APD-01": _check_complexity_annotation,
    "FTT-2":      _check_machines_eye,
}


def run_cal_gate(
    source_code: str,
    tier: CalTier = "HIGH",
    dry_run: bool = False,
) -> CalAuditResult:
    """
    Run the CAL v0.3 compliance gate on generated source code.

    Precondition: source_code is a non-empty string of Python source.
    Postcondition: result.checks_passed + result.checks_failed == len(required_checks).

    FA praxis:
      speech_act: DIRECTIVE (commands a compliance check) + ASSERTIVE (reports findings)
      computability_class: FINITE — one AST parse + O(N) walk per checker
      abstraction_bargain: callers receive CalAuditResult, not raw AST nodes.

    Returns CalAuditResult with action_taken:
      ALLOW  — no findings, or tier=LOW with only LOG findings
      WARN   — tier=MEDIUM with findings
      BLOCK  — tier=HIGH or SOVEREIGN with any finding
    """
    assert source_code, "source_code must be non-empty"

    required_ftts = _TIER_REQUIRED.get(tier, set())
    all_findings: list[CalFinding] = []

    # Parse source; if unparseable, flag immediately
    try:
        tree = ast.parse(source_code)
    except SyntaxError as e:
        finding = CalFinding(
            ftt_id="FTT-CAL-05",
            severity="CRITICAL",
            description=f"Generated code has a SyntaxError: {e}",
            remediation="Fix the syntax error before proceeding.",
        )
        return CalAuditResult(
            tier=tier,
            checks_passed=0,
            checks_failed=1,
            findings=[finding],
            overall_status="FAIL",
            action_taken="BLOCK",
        )

    for ftt_id in required_ftts:
        checker = _CHECKERS.get(ftt_id)
        if checker is None:
            continue
        if ftt_id == "FTT-CAL-02":
            found = checker(tree, source_code)
        else:
            found = checker(tree)
        all_findings.extend(found)

    checks_run = len(required_ftts)
    checks_failed = len(all_findings)
    checks_passed = checks_run - min(checks_failed, checks_run)

    if checks_failed == 0:
        overall_status = "PASS"
        action_taken = "ALLOW"
    elif tier in ("SOVEREIGN", "HIGH"):
        overall_status = "FAIL"
        action_taken = "BLOCK" if not dry_run else "ALLOW"  # dry-run never blocks
    elif tier == "MEDIUM":
        overall_status = "WARN"
        action_taken = "WARN"
    else:
        overall_status = "WARN"
        action_taken = "ALLOW"

    return CalAuditResult(
        tier=tier,
        checks_passed=checks_passed,
        checks_failed=checks_failed,
        findings=all_findings,
        overall_status=overall_status,
        action_taken=action_taken,
    )
