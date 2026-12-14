"""
stages.py — Testing stage taxonomy and coverage analysis.

Version: 0.1.0
CAL FTT-APD-23 (Data Structure Dossier): TESTING_STAGES is a dict[str, StageSpec].
  Access pattern: O(1) key lookup.
  Update pattern: append-only at new schema versions.
  Memory: O(k) where k = number of stages (currently 5, bounded by schema).
  Concurrency: read-only after module load; safe for concurrent access.

CAL FTT-APD-01 (Worst-case guarantee): coverage_by_stage is O(n·k) where
  n = len(installed_imports), k = number of stages (5). Worst case: O(n).
  No polynomial blow-up. No sorting.

FA praxis for coverage_by_stage:
  speech_act: ASSERTIVE — reports coverage state as a fact.
  computability_class: FINITE — terminates after one pass over installed_imports × stages.
  abstraction_bargain: callers receive a structured CoverageReport, not raw strings.
    The price: the report is a snapshot; it does not track changes in installed_imports.

SCHEMA_VERSION: bump when a stage is added, removed, or its tool list changes.
"""

from dataclasses import dataclass
from typing import FrozenSet

STAGE_SCHEMA_VERSION = "1.1"   # v1.0 = original five stages; v1.1 = tool list frozen, dossier added


@dataclass(frozen=True)
class StageSpec:
    """
    Immutable specification for one testing stage.

    CAL FTT-APD-23 dossier:
      tools is a frozenset — O(1) membership test, O(k) iteration.
      Using frozenset over list prevents accidental mutation and enables set operations
      (intersection, difference) used in coverage_by_stage.
    """
    description: str
    tools: FrozenSet[str]
    rationale: str    # why this stage is considered high-impact (FTT-1 Lovelace: knowledge explicit)


TESTING_STAGES: dict[str, StageSpec] = {
    "FlagShip": StageSpec(
        description="Verifies bedrock functions via property-based and unit testing.",
        tools=frozenset({"pytest", "hypothesis"}),
        rationale=(
            "pytest is the de facto Python test runner; hypothesis provides generative "
            "property-based testing that surfaces edge cases not reachable by example-based tests. "
            "Together they cover the largest share of correctness claims per line of test code."
        ),
    ),
    "Integrity": StageSpec(
        description="Proves code is mutation-resilient and contract-bound.",
        tools=frozenset({"mutmut", "deal"}),
        rationale=(
            "mutmut performs mutation testing — it verifies that your tests can detect "
            "small code changes (killed mutants). deal enforces runtime contracts. "
            "Both address the gap between 'tests exist' and 'tests actually constrain behaviour'."
        ),
    ),
    "Security": StageSpec(
        description="Hardens code against hostile inputs and static vulnerabilities.",
        tools=frozenset({"atheris", "bandit"}),
        rationale=(
            "atheris is a coverage-guided fuzzer for Python. bandit performs static "
            "analysis for common security issues. Neither substitutes for the other: "
            "fuzzing finds runtime vulnerabilities; static analysis finds structural ones."
        ),
    ),
    "Survivability": StageSpec(
        description="Ensures async/IO core survives real-world failure injection.",
        tools=frozenset({"chaostoolkit"}),
        rationale=(
            "Chaos engineering validates that a system degrades gracefully under "
            "network partitions, latency spikes, and dependency failures. "
            "Without it, pass_threshold=0.95 is only a measure of the happy path."
        ),
    ),
    "Cleanliness": StageSpec(
        description="Guarantees clean build environment and dependency safety.",
        tools=frozenset({"tox", "safety"}),
        rationale=(
            "tox ensures tests pass in isolated virtualenvs (catches import-order and "
            "dependency-pollution bugs). safety checks for known CVEs in the dependency tree."
        ),
    ),
}


@dataclass(frozen=True)
class StageCoverage:
    """
    Coverage report for a single stage.
    Immutable — a snapshot of coverage at a point in time.
    """
    stage_name: str
    covered: bool
    installed: frozenset
    missing: frozenset


@dataclass(frozen=True)
class CoverageReport:
    """
    Complete coverage report across all stages.

    FSVE v4.3 hook: composite_testable_fraction feeds CCP (Coverage Cartography Protocol).
    A stage is 'testable' when at least one of its canonical tools is installed.
    """
    by_stage: dict[str, StageCoverage]
    composite_testable_fraction: float   # testable_stages / total_stages
    missing_high_impact: frozenset       # all tools across all stages not installed
    schema_version: str


def coverage_by_stage(installed_imports: list[str]) -> CoverageReport:
    """
    Compute stage coverage from the list of test imports found in the project.

    Loop invariant (CAL FTT-CAL-02 analogue for dict iteration):
      At the start of each iteration, `by_stage` contains correct coverage entries
      for all stages processed so far. The invariant holds at entry (empty dict)
      and at exit (all stages processed).
      Invariant name: STAGE_ACCUMULATION_INVARIANT.

    Precondition: installed_imports is a list of strings (may be empty).
    Postcondition: result.composite_testable_fraction in [0.0, 1.0].
    """
    installed_set = frozenset(installed_imports)
    by_stage: dict[str, StageCoverage] = {}
    covered_count = 0

    # STAGE_ACCUMULATION_INVARIANT holds here: by_stage = {}, covered_count = 0
    for stage_name, spec in TESTING_STAGES.items():
        installed_in_stage = spec.tools & installed_set
        missing = spec.tools - installed_set
        covered = len(installed_in_stage) > 0
        if covered:
            covered_count += 1
        by_stage[stage_name] = StageCoverage(
            stage_name=stage_name,
            covered=covered,
            installed=installed_in_stage,
            missing=missing,
        )
    # STAGE_ACCUMULATION_INVARIANT holds here: by_stage has all stages

    total_stages = len(TESTING_STAGES)
    composite_testable_fraction = covered_count / total_stages if total_stages > 0 else 0.0

    all_tools = frozenset().union(*[s.tools for s in TESTING_STAGES.values()])
    missing_high_impact = all_tools - installed_set

    return CoverageReport(
        by_stage=by_stage,
        composite_testable_fraction=composite_testable_fraction,
        missing_high_impact=missing_high_impact,
        schema_version=STAGE_SCHEMA_VERSION,
    )


def get_all_stage_tools() -> frozenset:
    """Return all canonical tool names across all stages."""
    return frozenset().union(*[s.tools for s in TESTING_STAGES.values()])
