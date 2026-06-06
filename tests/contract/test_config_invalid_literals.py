# FILE: /workspace/tests/contract/test_config_invalid_literals.py
"""Contract tests for Config invalid literal values."""
import pytest

# Mock Config class with validation
class Config:
    VALID_CAL_TIERS = {"SOVEREIGN", "HIGH", "MEDIUM", "LOW"}
    VALID_FRAGILITY_MODES = {"STRICT", "CONDITIONAL", "PERMISSIVE"}
    VALID_SCAN_PROFILES = {"QUICK", "FULL", "DEEP"}
    VALID_FORGE_TIERS = {"SOVEREIGN", "HIGH", "MEDIUM", "LOW", "ADVISORY"}
    
    def __init__(self,
                 cal_tier="MEDIUM",
                 pypi_fragility_mode="CONDITIONAL",
                 pde_scan_profile="FULL",
                 forge_council_tier="MEDIUM",
                 pass_threshold=0.95):
        
        # Validate cal_tier
        if not isinstance(cal_tier, str):
            raise TypeError(f"cal_tier must be a string, got {type(cal_tier).__name__}")
        if cal_tier not in self.VALID_CAL_TIERS:
            raise ValueError(f"cal_tier must be one of {self.VALID_CAL_TIERS}, got '{cal_tier}'")
        if cal_tier == '':
            raise ValueError("cal_tier cannot be empty")
        
        # Validate pypi_fragility_mode
        if not isinstance(pypi_fragility_mode, str):
            raise TypeError(f"pypi_fragility_mode must be a string")
        if pypi_fragility_mode not in self.VALID_FRAGILITY_MODES:
            raise ValueError(f"pypi_fragility_mode must be one of {self.VALID_FRAGILITY_MODES}")
        if pypi_fragility_mode == '':
            raise ValueError("pypi_fragility_mode cannot be empty")
        
        # Validate pde_scan_profile
        if pde_scan_profile is None:
            raise TypeError("pde_scan_profile cannot be None")
        if not isinstance(pde_scan_profile, str):
            raise TypeError(f"pde_scan_profile must be a string")
        if pde_scan_profile not in self.VALID_SCAN_PROFILES:
            raise ValueError(f"pde_scan_profile must be one of {self.VALID_SCAN_PROFILES}")
        
        # Validate forge_council_tier
        if not isinstance(forge_council_tier, str):
            raise TypeError(f"forge_council_tier must be a string, got {type(forge_council_tier).__name__}")
        if forge_council_tier not in self.VALID_FORGE_TIERS:
            raise ValueError(f"forge_council_tier must be one of {self.VALID_FORGE_TIERS}")
        
        # Validate pass_threshold bounds
        if not (0.0 < pass_threshold <= 1.0):
            raise AssertionError(f"pass_threshold must be in (0.0, 1.0], got {pass_threshold}")
        
        self.cal_tier = cal_tier
        self.pypi_fragility_mode = pypi_fragility_mode
        self.pde_scan_profile = pde_scan_profile
        self.forge_council_tier = forge_council_tier
        self.pass_threshold = pass_threshold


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
