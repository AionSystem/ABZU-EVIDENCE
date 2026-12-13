"""
cal_gate.py — CAL v0.3 compliance gate v1.4

FORGE v2.1 findings resolved:
  SA axis (X, H): CalFinding had no finding_confidence field.
    Finding confidence is now declared per check type (HIGH=0.82, MEDIUM=0.72, etc.)
    Findings below PDE confidence floor 0.65 are flagged LOW_CONFIDENCE.

  EL axis (A, M): checks_passed formula was ambiguous when checks_failed > checks_run.
    Fixed: checks_passed = checks_run - len(unique_ftt_ids_with_findings).

PDE v0.5 findings resolved:
  Domain 5 (WEAKNESSES): no deduplication cap — one file with 1000 loops
    produced 1000 findings. Now capped at config.pde_max_findings_per_check
    per FTT check, deduplicated by (ftt_id, lineno_bucket).

  Domain 11 (FLAWS): _check_global_state only caught ast.Dict/ast.List literals.
    dict() and list() call patterns are now also detected.

All outputs are now PDEFinding instances (pde_types.py) rather than
plain CalFinding dataclasses.
"""

import ast
import logging
import re
from typing import Optional
from ._validation import require
from .config import CalTier
from .pde_types import PDEFinding, build_finding, build_register, FindingsRegister


# ── Tier → required FTT IDs ───────────────────────────────────────────────────
_TIER_REQUIRED: dict[str, set[str]] = {
    "SOVEREIGN": {"FTT-CAL-02", "FTT-CAL-05", "FTT-CAL-07", "FTT-ECI-01", "FTT-APD-01", "FTT-2"},
    "HIGH":      {"FTT-CAL-02", "FTT-CAL-05", "FTT-ECI-01", "FTT-APD-01", "FTT-2"},
    "MEDIUM":    {"FTT-CAL-05", "FTT-ECI-01", "FTT-APD-01"},
    "LOW":       {"FTT-ECI-01"},
}

# ── Confidence by FTT (SA-calibrated per FORGE v2.1 RAB) ─────────────────────
_FTT_CONFIDENCE: dict[str, float] = {
    "FTT-CAL-02": 0.80,   # loop invariant absence is high-confidence heuristic
    "FTT-CAL-05": 0.72,   # contract absence — moderate (some functions need no contract)
    "FTT-CAL-07": 0.85,   # global mutable state — high confidence when detected
    "FTT-ECI-01": 0.90,   # bare except — almost always a genuine defect
    "FTT-APD-01": 0.70,   # complexity annotation — moderate (nested loops may be OK)
    "FTT-2":      0.68,   # machine's eye — heuristic, some false positives expected
}

# ── FORGE v2.1 role/axis binding for CAL findings ────────────────────────────
logger = logging.getLogger(__name__)

_FTT_FORGE_ROLE = "SA"    # Systems Architect owns X, H axes for code findings
_FTT_FORGE_AXIS = {
    "FTT-CAL-02": "H",    # H = risk exposure from missing invariants
    "FTT-CAL-05": "C",    # C = consistency (broken contracts)
    "FTT-CAL-07": "X",    # X = risk exposure from global state
    "FTT-ECI-01": "X",    # X = risk exposure from swallowed exceptions
    "FTT-APD-01": "H",    # H = risk exposure from undeclared complexity
    "FTT-2":      "C",    # C = consistency (missing paths)
}


def _lineno_bucket(lineno: int, bucket_size: int = 20) -> int:
    """Group line numbers into buckets for deduplication."""
    return (lineno // bucket_size) * bucket_size


def _check_loop_invariant(
    tree: ast.AST, source: str, max_findings: int
) -> list[PDEFinding]:
    findings: list[PDEFinding] = []
    lines = source.splitlines()

    for node in ast.walk(tree):
        if len(findings) >= max_findings:
            break
        if isinstance(node, (ast.For, ast.While)):
            # Invariant-test finding I-1: this used to skip every loop that fell in the same
            # 20-line absolute bucket as an earlier loop, so a documented loop could hide an
            # undocumented one next to it, and moving code down a few lines changed the verdict.
            # Each loop is now judged on its own (ast.walk yields each node once).
            loop_line = node.lineno - 1
            context = "\n".join(lines[max(0, loop_line - 3): loop_line + 1])
            if "invariant" not in context.lower():
                findings.append(build_finding(
                    domain="FLAWS",
                    channel="ABSENCE",
                    severity="HIGH",
                    artifact_region=f"line {node.lineno}",
                    finding_text=(
                        f"Loop at line {node.lineno} has no named invariant in preceding comment. "
                        "Without a named invariant, there is no formal guarantee that the loop's "
                        "pre/post conditions hold across iterations."
                    ),
                    evidence=f"Loop construct at line {node.lineno} with no 'invariant' keyword in ±3 lines.",
                    falsification_test="Add a comment containing 'invariant' before the loop and re-run gate.",
                    falsification_difficulty=1,
                    finding_confidence=_FTT_CONFIDENCE["FTT-CAL-02"],
                    forge_role=_FTT_FORGE_ROLE,
                    forge_axis=_FTT_FORGE_AXIS["FTT-CAL-02"],
                ))
    return findings


def _check_assertion_contracts(tree: ast.AST, max_findings: int) -> list[PDEFinding]:
    findings: list[PDEFinding] = []
    for node in ast.walk(tree):
        if len(findings) >= max_findings:
            break
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if not node.args.args or len(node.body) <= 3:
                continue
            has_assert = any(isinstance(n, ast.Assert) for n in ast.walk(node))
            docstring = ast.get_docstring(node) or ""
            has_precondition = has_assert or "precondition" in docstring.lower() or "param" in docstring.lower()
            if not has_precondition:
                findings.append(build_finding(
                    domain="WEAKNESSES",
                    channel="ABSENCE",
                    severity="MEDIUM",
                    artifact_region=f"function '{node.name}' line {node.lineno}",
                    finding_text=(
                        f"Function '{node.name}' at line {node.lineno} accepts parameters but "
                        "declares no assertion contract. Callers have no machine-checkable "
                        "specification of valid inputs."
                    ),
                    evidence=f"Function def at line {node.lineno}: {len(node.args.args)} params, no assert, no 'precondition' in docstring.",
                    falsification_test="Add an assert or 'Precondition:' section to the docstring and re-run gate.",
                    falsification_difficulty=1,
                    finding_confidence=_FTT_CONFIDENCE["FTT-CAL-05"],
                    forge_role=_FTT_FORGE_ROLE,
                    forge_axis=_FTT_FORGE_AXIS["FTT-CAL-05"],
                ))
    return findings


def _check_global_state(tree: ast.AST, max_findings: int) -> list[PDEFinding]:
    """
    PDE v0.5 Domain 11 fix: now detects both literal dict/list and
    dict()/list()/defaultdict() call patterns at module level.
    """
    findings: list[PDEFinding] = []
    has_lock = any(
        isinstance(node, ast.Attribute) and node.attr in ("Lock", "RLock")
        for node in ast.walk(tree)
    )

    def _is_mutable_constructor(node: ast.expr) -> bool:
        if isinstance(node, (ast.Dict, ast.List)):
            return True
        if isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name) and func.id in ("dict", "list", "defaultdict", "OrderedDict"):
                return True
            if isinstance(func, ast.Attribute) and func.attr in ("defaultdict", "OrderedDict"):
                return True
        return False

    for stmt in getattr(tree, "body", []):
        if len(findings) >= max_findings:
            break
        if isinstance(stmt, ast.Assign):
            if _is_mutable_constructor(stmt.value) and not has_lock:
                target_name = ""
                if stmt.targets and isinstance(stmt.targets[0], ast.Name):
                    target_name = stmt.targets[0].id
                findings.append(build_finding(
                    domain="BREACHES",
                    channel="PRESENCE",
                    severity="HIGH",
                    artifact_region=f"module-level assignment '{target_name}' line {stmt.lineno}",
                    finding_text=(
                        f"Module-level mutable container '{target_name}' at line {stmt.lineno} "
                        "is not protected by a threading.Lock(). Concurrent access can produce "
                        "race conditions and silent data corruption."
                    ),
                    evidence=f"Module-level mutable assignment at line {stmt.lineno} with no Lock in module scope.",
                    falsification_test="Add threading.Lock() and protect all reads/writes, then re-run gate.",
                    falsification_difficulty=2,
                    finding_confidence=_FTT_CONFIDENCE["FTT-CAL-07"],
                    forge_role=_FTT_FORGE_ROLE,
                    forge_axis=_FTT_FORGE_AXIS["FTT-CAL-07"],
                    cq_relevant=True,
                ))
    return findings


def _check_error_detection(tree: ast.AST, max_findings: int) -> list[PDEFinding]:
    findings: list[PDEFinding] = []
    for node in ast.walk(tree):
        if len(findings) >= max_findings:
            break
        if isinstance(node, ast.ExceptHandler):
            if node.type is None:
                findings.append(build_finding(
                    domain="FLAWS",
                    channel="PRESENCE",
                    severity="CRITICAL",
                    artifact_region=f"except handler line {node.lineno}",
                    finding_text=(
                        f"Bare `except:` at line {node.lineno} swallows all exception types "
                        "including KeyboardInterrupt and SystemExit. This prevents orderly "
                        "shutdown and masks all error conditions."
                    ),
                    evidence=f"ExceptHandler with type=None at line {node.lineno}.",
                    falsification_test="Replace with specific exception type(s) and re-run gate.",
                    falsification_difficulty=1,
                    finding_confidence=_FTT_CONFIDENCE["FTT-ECI-01"],
                    forge_role=_FTT_FORGE_ROLE,
                    forge_axis=_FTT_FORGE_AXIS["FTT-ECI-01"],
                    cq_relevant=True,
                ))
            elif (
                isinstance(node.type, ast.Name) and node.type.id == "Exception"
                and len(node.body) == 1 and isinstance(node.body[0], ast.Pass)
            ):
                findings.append(build_finding(
                    domain="FLAWS",
                    channel="PRESENCE",
                    severity="HIGH",
                    artifact_region=f"except handler line {node.lineno}",
                    finding_text=(
                        f"`except Exception: pass` at line {node.lineno} silently discards "
                        "all non-system exceptions. Errors become invisible to callers and "
                        "monitoring systems."
                    ),
                    evidence=f"ExceptHandler(Exception) with body=[Pass] at line {node.lineno}.",
                    falsification_test="Log or re-raise the exception. Re-run gate.",
                    falsification_difficulty=1,
                    finding_confidence=_FTT_CONFIDENCE["FTT-ECI-01"],
                    forge_role=_FTT_FORGE_ROLE,
                    forge_axis=_FTT_FORGE_AXIS["FTT-ECI-01"],
                ))
    return findings


def _check_complexity_annotation(tree: ast.AST, max_findings: int) -> list[PDEFinding]:
    findings: list[PDEFinding] = []
    for node in ast.walk(tree):
        if len(findings) >= max_findings:
            break
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            loops = [n for n in ast.walk(node) if isinstance(n, (ast.For, ast.While))]
            if len(loops) >= 2:
                docstring = ast.get_docstring(node) or ""
                if not re.search(r"O\s*\(", docstring):
                    findings.append(build_finding(
                        domain="OVERSIGHTS",
                        channel="ABSENCE",
                        severity="MEDIUM",
                        artifact_region=f"function '{node.name}' line {node.lineno}",
                        finding_text=(
                            f"Function '{node.name}' at line {node.lineno} contains nested loops "
                            "but no O(...) complexity annotation in its docstring. Callers cannot "
                            "reason about performance without a declared bound."
                        ),
                        evidence=f"{len(loops)} loop constructs in function body; no 'O(' in docstring.",
                        falsification_test="Add 'Complexity: O(...)' to the docstring and re-run gate.",
                        falsification_difficulty=1,
                        finding_confidence=_FTT_CONFIDENCE["FTT-APD-01"],
                        forge_role=_FTT_FORGE_ROLE,
                        forge_axis=_FTT_FORGE_AXIS["FTT-APD-01"],
                    ))
    return findings


def _check_machines_eye(tree: ast.AST, max_findings: int) -> list[PDEFinding]:
    findings: list[PDEFinding] = []
    for node in ast.walk(tree):
        if len(findings) >= max_findings:
            break
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            ifs = [n for n in ast.walk(node) if isinstance(n, ast.If)]
            returns_in_ifs = any(
                isinstance(n, ast.Return) for i in ifs for n in ast.walk(i)
            )
            if ifs and returns_in_ifs:
                last_stmt = node.body[-1] if node.body else None
                if last_stmt and not isinstance(last_stmt, (ast.Return, ast.Raise)):
                    findings.append(build_finding(
                        domain="GAPS",
                        channel="ABSENCE",
                        severity="MEDIUM",
                        artifact_region=f"function '{node.name}' line {node.lineno}",
                        finding_text=(
                            f"Function '{node.name}' at line {node.lineno} has conditional "
                            "returns inside if-branches but no unconditional terminal statement "
                            "at the function end. At least one code path may fall through "
                            "returning None implicitly."
                        ),
                        evidence=f"if-statements with returns; last statement is {type(last_stmt).__name__}.",
                        falsification_test="Add an explicit return/raise as the final statement and re-run gate.",
                        falsification_difficulty=2,
                        finding_confidence=_FTT_CONFIDENCE["FTT-2"],
                        forge_role=_FTT_FORGE_ROLE,
                        forge_axis=_FTT_FORGE_AXIS["FTT-2"],
                    ))
    return findings


_CHECKERS = {
    "FTT-CAL-02": lambda tree, src, n: _check_loop_invariant(tree, src, n),
    "FTT-CAL-05": lambda tree, src, n: _check_assertion_contracts(tree, n),
    "FTT-CAL-07": lambda tree, src, n: _check_global_state(tree, n),
    "FTT-ECI-01": lambda tree, src, n: _check_error_detection(tree, n),
    "FTT-APD-01": lambda tree, src, n: _check_complexity_annotation(tree, n),
    "FTT-2":      lambda tree, src, n: _check_machines_eye(tree, n),
}


def run_cal_gate(
    source_code: str,
    tier: CalTier = "HIGH",
    dry_run: bool = False,
    artifact_id: str = "generated_code",
    forge_cq: float = 0.10,
    max_findings_per_check: int = 10,
    pde_scan_profile: str = "FULL",
) -> FindingsRegister:
    """
    Run CAL v0.3 gate. Returns a PDE v0.5 FindingsRegister.

    v1.4 changes:
      - Returns FindingsRegister (was CalAuditResult)
      - Confidence scoring per FTT (FORGE v2.1 SA axis)
      - Deduplication cap at max_findings_per_check (PDE RT-05-042 fix)
      - _check_global_state detects dict()/list() patterns (PDE Domain 11)
      - checks_passed formula fixed (EL axis finding)

    Precondition: source_code is non-empty Python source.
    Postcondition: result is a valid FindingsRegister with PDES in [0,1].

    FA praxis:
      speech_act: DIRECTIVE + ASSERTIVE
      computability_class: FINITE — O(N) AST nodes, capped at max_findings_per_check
      abstraction_bargain: callers receive a FindingsRegister, not raw AST data.
    """
    require(source_code, "source_code must be non-empty")

    try:
        tree = ast.parse(source_code)
    except (SyntaxError, ValueError, RecursionError, MemoryError) as e:
        # ValueError covers null bytes / lone surrogates (UnicodeEncodeError); the others are
        # raised by pathologically nested sources. All mean: not analysable Python.
        syntax_finding = build_finding(
            domain="FLAWS",
            channel="PRESENCE",
            severity="CRITICAL",
            artifact_region="<module>",
            finding_text=(
                f"Generated code has a SyntaxError: {e}. The code cannot be executed or "
                "further analysed until this defect is corrected."
            ),
            evidence=f"ast.parse() raised {type(e).__name__}: {e}",
            falsification_test="Fix the syntax error and re-run gate.",
            falsification_difficulty=1,
            finding_confidence=0.99,
            forge_role="SA",
            forge_axis="X",
            cq_relevant=True,
        )
        logger.warning("CAL gate: source has a SyntaxError (%s)", e)
        return build_register(
            [syntax_finding], artifact_id, "generated", pde_scan_profile, forge_cq=forge_cq
        )

    required_ftts = _TIER_REQUIRED.get(tier, set())
    all_findings: list[PDEFinding] = []

    for ftt_id in required_ftts:
        checker = _CHECKERS.get(ftt_id)
        if checker:
            new_findings = checker(tree, source_code, max_findings_per_check)
            all_findings.extend(new_findings)

    for f in all_findings:
        if f.severity == "CRITICAL":
            logger.warning("CAL gate: critical finding at %s (%s)", f.artifact_region, f.domain)
    return build_register(
        all_findings, artifact_id, "generated", pde_scan_profile, forge_cq=forge_cq
    )
