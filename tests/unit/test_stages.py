# FILE: /workspace/tests/unit/test_stages.py
import pytest
from hypothesis import given, strategies as st

from aionsystem_test.stages import (
    TESTING_STAGES, STAGE_SCHEMA_VERSION, StageSpec, CoverageReport,
    coverage_by_stage, get_all_stage_tools,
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


def test_stage_spec_is_frozen():
    import dataclasses
    with pytest.raises(dataclasses.FrozenInstanceError):
        TESTING_STAGES['FlagShip'].description = 'x'


def test_report_carries_schema_version():
    assert coverage_by_stage([]).schema_version == STAGE_SCHEMA_VERSION


def test_installed_and_missing_partition_stage_tools():
    report = coverage_by_stage(['pytest'])
    fs = report.by_stage['FlagShip']
    assert fs.installed == frozenset({'pytest'})
    assert fs.installed | fs.missing == TESTING_STAGES['FlagShip'].tools
