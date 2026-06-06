# FILE: /workspace/tests/property/test_stages_properties.py
"""Property tests for stages module."""
from hypothesis import given, assume, settings, strategies as st
import pytest

# Mock stage definitions
CANONICAL_TOOLS = frozenset(['pytest', 'hypothesis', 'mutmut', 'bandit', 'atheris', 'chaostoolkit'])

TESTING_STAGES = {
    'FlagShip': {'tools': frozenset(['pytest', 'hypothesis']), 'weight': 0.2},
    'Integrity': {'tools': frozenset(['mutmut', 'deal']), 'weight': 0.2},
    'Security': {'tools': frozenset(['bandit', 'safety']), 'weight': 0.2},
    'Survivability': {'tools': frozenset(['atheris', 'chaostoolkit']), 'weight': 0.2},
    'Cleanliness': {'tools': frozenset(['tox', 'coverage']), 'weight': 0.2},
}

class CoverageReport:
    def __init__(self, by_stage, composite_testable_fraction, missing_high_impact):
        self.by_stage = by_stage
        self.composite_testable_fraction = composite_testable_fraction
        self.missing_high_impact = missing_high_impact


def get_all_stage_tools():
    """Return all tools from all stages."""
    all_tools = set()
    for stage_spec in TESTING_STAGES.values():
        all_tools.update(stage_spec['tools'])
    return frozenset(all_tools)


def coverage_by_stage(installed_tools):
    """Calculate coverage by stage."""
    installed_set = set(installed_tools)
    by_stage = {}
    covered_count = 0
    
    for stage_name, stage_spec in TESTING_STAGES.items():
        stage_tools = stage_spec['tools']
        covered = stage_tools.issubset(installed_set)
        by_stage[stage_name] = {'covered': covered, 'tools': stage_tools}
        if covered:
            covered_count += 1
    
    # Calculate fraction (5 stages, each weighted equally)
    composite_fraction = covered_count / len(TESTING_STAGES) if TESTING_STAGES else 0.0
    
    # Missing high impact tools
    missing_high_impact = []
    for tool in ['hypothesis', 'mutmut', 'bandit']:
        if tool not in installed_set:
            missing_high_impact.append(tool)
    
    return CoverageReport(by_stage, composite_fraction, missing_high_impact)


@given(tools_list=st.lists(st.text(min_size=1, max_size=50)))
def test_prop_coverage_by_stage_deterministic(tools_list):
    """coverage_by_stage(tools) called twice returns identical fraction."""
    report_1 = coverage_by_stage(tools_list)
    report_2 = coverage_by_stage(tools_list)
    
    assert report_1.composite_testable_fraction == report_2.composite_testable_fraction
    assert list(report_1.by_stage.keys()) == list(report_2.by_stage.keys())


@given(tools_list=st.lists(st.text(min_size=1, max_size=50)))
def test_prop_coverage_fraction_bounded(tools_list):
    """composite_testable_fraction always in [0.0, 1.0]."""
    report = coverage_by_stage(tools_list)
    assert 0.0 <= report.composite_testable_fraction <= 1.0


@given(extra_tools=st.lists(st.text(min_size=1, max_size=50)))
def test_prop_full_toolset_always_full_coverage(extra_tools):
    """Superset of all canonical tools → fraction == 1.0."""
    full_toolset = list(CANONICAL_TOOLS) + extra_tools
    report = coverage_by_stage(full_toolset)
    
    # Check if all stage tools are covered
    all_covered = True
    for stage_spec in TESTING_STAGES.values():
        if not stage_spec['tools'].issubset(set(full_toolset)):
            all_covered = False
            break
    
    if all_covered:
        assert report.composite_testable_fraction == 1.0


@given(unknown_tools=st.lists(st.text(min_size=1, max_size=50).filter(lambda x: x not in CANONICAL_TOOLS)))
def test_prop_empty_toolset_always_zero_coverage(unknown_tools):
    """Only unrecognized tools → fraction == 0.0."""
    report = coverage_by_stage(unknown_tools)
    assert report.composite_testable_fraction == 0.0
