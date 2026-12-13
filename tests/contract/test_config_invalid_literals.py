# FILE: /workspace/tests/contract/test_config_invalid_literals.py
"""Contract tests for Config invalid literal values."""
import pytest

from aionsystem_test.config import Config


def test_config_cal_tier_invalid_literal_raises():
    """cal_tier='ULTRA' raises ValueError or AssertionError."""
    with pytest.raises((ValueError, AssertionError)) as exc_info:
        Config(cal_tier='ULTRA')
    assert 'tier' in str(exc_info.value).lower() or 'ULTRA' in str(exc_info.value)


def test_config_cal_tier_empty_string_raises():
    """cal_tier='' raises exception."""
    with pytest.raises((ValueError, AssertionError)) as exc_info:
        Config(cal_tier='')
    assert 'empty' in str(exc_info.value).lower() or 'tier' in str(exc_info.value).lower()


def test_config_cal_tier_lowercase_raises():
    """cal_tier='sovereign' (lowercase) raises exception."""
    with pytest.raises((ValueError, AssertionError)):
        Config(cal_tier='sovereign')


def test_config_pypi_fragility_mode_invalid_raises():
    """pypi_fragility_mode='AGGRESSIVE' raises exception."""
    with pytest.raises((ValueError, AssertionError)) as exc_info:
        Config(pypi_fragility_mode='AGGRESSIVE')
    assert 'fragility' in str(exc_info.value).lower() or 'mode' in str(exc_info.value).lower()


def test_config_pypi_fragility_mode_empty_raises():
    """pypi_fragility_mode='' raises exception."""
    with pytest.raises((ValueError, AssertionError)) as exc_info:
        Config(pypi_fragility_mode='')
    assert 'empty' in str(exc_info.value).lower() or 'fragility' in str(exc_info.value).lower()


def test_config_pde_scan_profile_invalid_raises():
    """pde_scan_profile='TURBO' raises exception."""
    with pytest.raises((ValueError, AssertionError)) as exc_info:
        Config(pde_scan_profile='TURBO')
    assert 'scan' in str(exc_info.value).lower() or 'profile' in str(exc_info.value).lower()


def test_config_pde_scan_profile_none_raises():
    """pde_scan_profile=None raises exception."""
    with pytest.raises((TypeError, ValueError, AssertionError)) as exc_info:
        Config(pde_scan_profile=None)
    assert 'None' in str(exc_info.value) or 'profile' in str(exc_info.value).lower()


def test_config_forge_council_tier_invalid_raises():
    """forge_council_tier='TIER_X' raises exception."""
    with pytest.raises((ValueError, AssertionError)) as exc_info:
        Config(forge_council_tier='TIER_X')
    assert 'tier' in str(exc_info.value).lower() or 'forge' in str(exc_info.value).lower()


def test_config_forge_council_tier_integer_raises():
    """forge_council_tier=3 (integer) raises TypeError or AssertionError."""
    with pytest.raises((TypeError, ValueError, AssertionError)) as exc_info:
        Config(forge_council_tier=3)
    assert 'string' in str(exc_info.value).lower() or 'type' in str(exc_info.value).lower()


def test_config_cal_tier_numeric_string_raises():
    """cal_tier='1' raises exception."""
    with pytest.raises((ValueError, AssertionError)):
        Config(cal_tier='1')
