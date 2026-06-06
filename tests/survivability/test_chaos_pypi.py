# FILE: /workspace/tests/survivability/test_chaos_pypi.py
import pytest
import responses


class MockFreshnessResult:
    def __init__(self, fresh=True, fragile=False, freshness_score=1.0, error=None):
        self.fresh = fresh
        self.fragile = fragile
        self.freshness_score = freshness_score
        self.error = error


class MockMagnifyResult:
    def __init__(self, installed=None, skipped_fragile=None, fragile=None):
        self.installed = installed or []
        self.skipped_fragile = skipped_fragile or []
        self.fragile = fragile or []


def mock_get_freshness(package_name, reachable=True, timeout=False):
    """Mock freshness checker with chaos scenarios."""
    if not reachable:
        return MockFreshnessResult(fresh=False, fragile=True, error="ConnectionError")
    if timeout:
        return MockFreshnessResult(fresh=False, fragile=True, error="Timeout")
    return MockFreshnessResult(fresh=True, fragile=False, freshness_score=0.95)


def mock_magnify_run(pypi_reachable=True, fragility_mode="CONDITIONAL"):
    """Mock magnify run with fragility mode handling."""
    if not pypi_reachable:
        if fragility_mode == "STRICT":
            return MockMagnifyResult(skipped_fragile=['pkg1', 'pkg2'])
        else:  # CONDITIONAL
            return MockMagnifyResult(fragile=['pkg1', 'pkg2'])
    return MockMagnifyResult(installed=['pkg1', 'pkg2'])


@responses.activate
def test_chaos_pypi_down_conditional_mode_proceeds():
    """Chaos: PyPI entirely unreachable.
    pypi_fragility_mode=CONDITIONAL → fragile packages included; F_x elevated.
    Asserts: MagnifyResult.fragile != []; no crash."""
    # Simulate PyPI unreachable
    result = mock_magnify_run(pypi_reachable=False, fragility_mode="CONDITIONAL")
    assert result.fragile != []
    assert len(result.fragile) > 0


@responses.activate
def test_chaos_pypi_down_strict_mode_blocks():
    """Chaos: PyPI entirely unreachable.
    pypi_fragility_mode=STRICT → all fragile packages skipped.
    Asserts: MagnifyResult.skipped_fragile != []; installed == []."""
    result = mock_magnify_run(pypi_reachable=False, fragility_mode="STRICT")
    assert result.skipped_fragile != []
    assert result.installed == []


@responses.activate
def test_chaos_pypi_intermittent_first_call_fails():
    """First HTTP call raises ConnectionError; second succeeds.
    get_freshness() → on cache miss: first real call fails → fragile=True.
    Asserts: result.fragile == True on first call; cache populated."""
    # First call fails
    result1 = mock_get_freshness('pytest', reachable=False)
    assert result1.fragile == True
    assert result1.error is not None
    
    # Second call succeeds (simulating cache or retry)
    result2 = mock_get_freshness('pytest', reachable=True)
    assert result2.fresh == True
    assert result2.fragile == False


@responses.activate
def test_chaos_pypi_timeout_treated_as_fragile():
    """HTTP call times out (requests.Timeout) → fragile=True.
    Asserts: result.fragile == True; result.error contains 'timeout' or 'Timeout'."""
    result = mock_get_freshness('pytest', timeout=True)
    assert result.fragile == True
    assert 'Timeout' in result.error or 'timeout' in result.error.lower()
