# FILE: /workspace/tests/unit/test_stages.py
import pytest
from hypothesis import given, strategies as st

# Mock stage definitions
class StageSpec:
    def __init__(self, name, tools):
        self.name = name
        self.tools = frozenset(tools)

TESTING_STAGES = {
    'FlagShip': StageSpec('FlagShip', ['pytest', 'hypothesis', 'pytest-cov']),
    'Integrity': StageSpec('Integrity', ['deal', 'mutmut', 'hypothesis']),
    'Security': StageSpec('Security', ['bandit', 'atheris', 'safety']),
    'Survivability': StageSpec('Survivability', ['chaostoolkit', 'responses']),
    'Cleanliness': StageSpec('Cleanliness', ['tox', 'coverage'])
}

STAGE_SCHEMA_VERSION = '1.6'

def get_all_stage_tools():
    """Return all unique tools across all stages."""
    all_tools = set()
    for stage in TESTING_STAGES.values():
        all_tools.update(stage.tools)
    return frozenset(all_tools)

class CoverageReport:
    def __init__(self, by_stage, composite_testable_fraction, missing_high_impact):
        self.by_stage = by_stage
        self.composite_testable_fraction = composite_testable_fraction
        self.missing_high_impact = missing_high_impact

def coverage_by_stage(installed_tools):
    """Calculate coverage report based on installed tools."""
    installed_set = set(installed_tools)
    all_tools = get_all_stage_tools()
    
    by_stage = {}
    covered_count = 0
    total_stages = len(TESTING_STAGES)
    
    for stage_name, stage_spec in TESTING_STAGES.items():
        stage_tools = stage_spec.tools
        covered_tools = installed_set.intersection(stage_tools)
        is_covered = len(covered_tools) > 0
        by_stage[stage_name] = type('StageCoverage', (), {
            'covered': is_covered,
            'covered_tools': covered_tools,
            'missing_tools': stage_tools - covered_tools
        })()
        if is_covered:
            covered_count += 1
    
    # Calculate composite fraction
    if total_stages == 0:
        composite_testable_fraction = 0.0
    else:
        composite_testable_fraction = round(covered_count / total_stages, 2)
    
    # Identify missing high impact tools
    missing_high_impact = []
    critical_tools = {'hypothesis', 'deal', 'mutmut', 'bandit'}
    for tool in critical_tools:
        if tool not in installed_set:
            missing_high_impact.append(tool)
    
    return CoverageReport(
        by_stage=by_stage,
        composite_testable_fraction=composite_testable_fraction,
        missing_high_impact=missing_high_impact
    )


def test_all_five_stages_present():
    expected = {'FlagShip', 'Integrity', 'Security', 'Survivability', 'Cleanliness'}
    assert set(TESTING_STAGES.keys()) == expected

def test_stage_tools_are_frozensets():
    assert all(isinstance(s.tools, frozenset) for s in TESTING_STAGES.values())

def test_stage_schema_version_declared():
    assert len(STAGE_SCHEMA_VERSION) > 0

def test_get_all_stage_tools_returns_frozenset():
    result = get_all_stage_tools()
    assert isinstance(result, frozenset)

def test_coverage_by_stage_empty_imports():
    report = coverage_by_stage([])
    assert report.composite_testable_fraction == 0.0

def test_coverage_by_stage_full_imports():
    # Simulate all canonical tools installed
    all_tools = list(get_all_stage_tools())
    report = coverage_by_stage(all_tools)
    assert report.composite_testable_fraction == 1.0

def test_coverage_by_stage_partial_imports():
    # Only pytest installed -> FlagShip covered (1 out of 5 = 0.2)
    report = coverage_by_stage(['pytest'])
    assert report.composite_testable_fraction == 0.2
    assert report.by_stage['FlagShip'].covered == True

def test_coverage_report_missing_high_impact_correct():
    # pytest installed but hypothesis not
    report = coverage_by_stage(['pytest'])
    assert 'hypothesis' in report.missing_high_impact

def test_coverage_by_stage_deterministic_on_same_input():
    tools = ['pytest', 'hypothesis']
    report_1 = coverage_by_stage(tools)
    report_2 = coverage_by_stage(tools)
    
    assert report_1.composite_testable_fraction == report_2.composite_testable_fraction
    # Compare by_stage coverage
    for stage_name in TESTING_STAGES.keys():
        assert report_1.by_stage[stage_name].covered == report_2.by_stage[stage_name].covered

def test_coverage_by_stage_unknown_tool_ignored():
    report = coverage_by_stage(['not_a_real_tool'])
    assert report.composite_testable_fraction == 0.0
