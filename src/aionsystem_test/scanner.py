"""
scanner.py — Test directory scanner with CAL-compliant AST traversal.

Version: 1.4.0
CAL v0.3 compliance:
  FTT-CAL-01 (State Compression): no DP. Single-pass accumulation into a set.
  FTT-CAL-02 (Loop Invariant): see IMPORT_ACCUMULATION_INVARIANT below.
  FTT-APD-01 (Worst-case guarantee): O(F·N) where F = number of .py files,
    N = average AST nodes per file. Linear scan, no hidden quadratic.
    No hash collision amplification — using Python's built-in set (amortized O(1) add).
  FTT-CAL-07 (Global State Invariant): no module-level mutable state.
  FTT-ECI-01 (Error detection): per-file parse failures are caught, counted, and
    reported in ScanResult — not silently swallowed.

FA v4.0:
  FTT-11 (Speech Act): scan_test_dir is ASSERTIVE — it reports facts about the filesystem.
  FTT-12 (Commitment): it commits to reporting ALL .py files reachable via rglob.
    Failure condition: ScanResult.parse_errors > 0 means some files were not fully scanned.
  FTT-13 (Computability): terminates iff rglob terminates (bounded by filesystem size).
    No self-reference, no recursion in this module.

FSVE v4.3 hook:
  ScanResult.coverage_report.composite_testable_fraction feeds CCP §32 in the manifest.
"""

import ast
from dataclasses import dataclass
from pathlib import Path
from typing import FrozenSet

from ._validation import require
from .stages import CoverageReport, coverage_by_stage

KNOWN_TEST_IMPORTS: FrozenSet[str] = frozenset({
    "pytest",
    "hypothesis",
    "coverage",
    "mutmut",
    "pytest_cov",     # import name differs from package name; both included
    "pytest_asyncio",
    "crosshair",
    "deal",
    "faker",
    "factory_boy",
    "tox",
    "nox",
    "atheris",
    "bandit",
    "chaostoolkit",
    "safety",
})


@dataclass(frozen=True)
class ScanResult:
    """
    Immutable snapshot of a test directory scan.

    FSVE v4.3: coverage_report.composite_testable_fraction is the CCP input.
    """
    file_count: int
    recognized_imports: frozenset
    coverage_report: CoverageReport
    parse_errors: int           # files that could not be parsed (FTT-ECI-01)
    schema_version: str = "1.3"


def scan_test_dir(test_dir: str) -> ScanResult:
    """
    Scan a test directory and return a structured ScanResult.

    Precondition (CAL FTT-CAL-05): test_dir is a non-empty string.
    Postcondition: result.file_count >= 0 and result.parse_errors >= 0.

    Loop invariant — IMPORT_ACCUMULATION_INVARIANT:
      At the start of each file iteration, `all_imports` contains the union of
      all top-level import names successfully parsed from every previously visited
      file. The invariant holds at entry (empty frozenset) and at exit (all files
      visited). File parse errors do not violate the invariant — they increment
      `parse_error_count` and leave `all_imports` unchanged for that file.

    Complexity: O(F·N) where F = .py file count, N = avg AST nodes per file.
      No sorting, no quadratic operation.

    FA praxis:
      speech_act: ASSERTIVE
      computability_class: IO-BOUND + CPU-BOUND, linear in filesystem size
      abstraction_bargain: returns ScanResult (typed, immutable), not raw strings
    """
    require(test_dir, "test_dir must be non-empty")

    test_path = Path(test_dir)
    if not test_path.exists():
        return ScanResult(
            file_count=0,
            recognized_imports=frozenset(),
            coverage_report=coverage_by_stage([]),
            parse_errors=0,
        )

    all_imports: set[str] = set()
    parse_error_count = 0
    file_count = 0

    # IMPORT_ACCUMULATION_INVARIANT holds: all_imports = {}, parse_error_count = 0
    for py_file in test_path.rglob("*.py"):
        file_count += 1
        try:
            source = py_file.read_text(encoding="utf-8", errors="replace")
            tree = ast.parse(source, filename=str(py_file))
        except (SyntaxError, ValueError, OSError):
            parse_error_count += 1
            # IMPORT_ACCUMULATION_INVARIANT preserved: all_imports unchanged for this file
            continue

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    all_imports.add(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom) and node.module:
                all_imports.add(node.module.split(".")[0])
        # IMPORT_ACCUMULATION_INVARIANT holds: all_imports updated with this file's imports

    # IMPORT_ACCUMULATION_INVARIANT holds at exit: all_imports = union of all files' imports

    recognized = frozenset(imp for imp in all_imports if imp in KNOWN_TEST_IMPORTS)
    report = coverage_by_stage(list(recognized))

    return ScanResult(
        file_count=file_count,
        recognized_imports=recognized,
        coverage_report=report,
        parse_errors=parse_error_count,
    )
