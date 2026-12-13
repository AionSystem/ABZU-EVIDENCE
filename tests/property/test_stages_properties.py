"""Property tests for stages — real module."""
from hypothesis import given, strategies as st

from aionsystem_test.stages import TESTING_STAGES, coverage_by_stage, get_all_stage_tools

ALL = sorted(get_all_stage_tools())
tools_st = st.lists(st.sampled_from(ALL + ["unknown_a", "unknown_b"]), max_size=20)


@given(tools=tools_st)
def test_prop_fraction_bounded(tools):
    assert 0.0 <= coverage_by_stage(tools).composite_testable_fraction <= 1.0


@given(tools=tools_st)
def test_prop_fraction_equals_covered_stage_share(tools):
    r = coverage_by_stage(tools)
    covered = sum(1 for s in r.by_stage.values() if s.covered)
    assert r.composite_testable_fraction == covered / len(TESTING_STAGES)


@given(tools=tools_st, extra=st.sampled_from(ALL))
def test_prop_monotone_adding_tool_never_lowers_coverage(tools, extra):
    assert (coverage_by_stage(tools + [extra]).composite_testable_fraction
            >= coverage_by_stage(tools).composite_testable_fraction)


@given(tools=tools_st)
def test_prop_order_and_duplicates_irrelevant(tools):
    a = coverage_by_stage(tools)
    b = coverage_by_stage(list(reversed(tools)) + tools)
    assert a.composite_testable_fraction == b.composite_testable_fraction
    assert a.missing_high_impact == b.missing_high_impact


@given(tools=tools_st)
def test_prop_installed_missing_partition_each_stage(tools):
    for name, cov in coverage_by_stage(tools).by_stage.items():
        assert cov.installed | cov.missing == TESTING_STAGES[name].tools
        assert not (cov.installed & cov.missing)
        assert cov.covered == bool(cov.installed)


@given(tools=tools_st)
def test_prop_missing_high_impact_is_complement_of_installed(tools):
    r = coverage_by_stage(tools)
    assert r.missing_high_impact == get_all_stage_tools() - frozenset(tools)


def test_prop_all_tools_means_full_coverage():
    assert coverage_by_stage(ALL).composite_testable_fraction == 1.0
    assert coverage_by_stage(ALL).missing_high_impact == frozenset()


@given(tools=st.lists(st.text(min_size=1, max_size=8).filter(lambda t: t not in ALL), max_size=10))
def test_prop_unknown_tools_ignored(tools):
    assert coverage_by_stage(tools).composite_testable_fraction == 0.0
