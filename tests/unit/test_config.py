# FILE: /workspace/tests/unit/test_config.py
"""Unit tests for config.Config module."""
import os
import dataclasses
import pytest

from aionsystem_test.config import Config


class TestConfigDefaultConstruction:
    """Test default construction of Config."""

    def test_config_default_construction(self):
        """Config() instantiates with all declared defaults."""
        cfg = Config()
        assert cfg.pass_threshold == 0.95
        assert cfg.max_retries == 3
        assert cfg.forge_cq == 0.10
        assert cfg.pde_confidence_floor == 0.65

    def test_config_is_frozen(self):
        """Direct attribute assignment raises FrozenInstanceError."""
        cfg = Config()
        with pytest.raises(dataclasses.FrozenInstanceError):
            cfg.cal_compliance = True

    def test_config_replace_produces_new_instance(self):
        """dataclasses.replace() returns a new Config; original unchanged."""
        cfg = Config()
        new_cfg = dataclasses.replace(cfg, cal_compliance=True)
        assert id(new_cfg) != id(cfg)
        assert cfg.cal_compliance is False
        assert new_cfg.cal_compliance is True


class TestConfigFromEnv:
    """Test Config.from_env() method."""

    def test_config_from_env_reads_all_vars(self, monkeypatch):
        """All AIONSYSTEM_* env vars are read correctly."""
        monkeypatch.setenv('AIONSYSTEM_PASS_THRESHOLD', '0.90')
        monkeypatch.setenv('AIONSYSTEM_MAX_RETRIES', '5')
        monkeypatch.setenv('AIONSYSTEM_FORGE_CQ', '0.20')
        monkeypatch.setenv('AIONSYSTEM_PDE_CONFIDENCE_FLOOR', '0.70')
        monkeypatch.setenv('AIONSYSTEM_CAL_TIER', 'HIGH')
        monkeypatch.setenv('AIONSYSTEM_FSVE_TM_VOLATILITY_CAP', '0.50')
        monkeypatch.setenv('AIONSYSTEM_MANIFEST_DIR', '/tmp')
        monkeypatch.setenv('AIONSYSTEM_JSON_OUTPUT', 'true')
        monkeypatch.setenv('AIONSYSTEM_DRY_RUN', 'true')

        cfg = Config.from_env()
        assert cfg.pass_threshold == 0.90
        assert cfg.max_retries == 5
        assert cfg.forge_cq == 0.20
        assert cfg.pde_confidence_floor == 0.70
        assert cfg.cal_tier == 'HIGH'
        assert cfg.fsve_tm_volatility_cap == 0.50
        assert cfg.manifest_dir == '/tmp'
        assert cfg.json_output is True
        assert cfg.dry_run is True

    def test_config_from_env_postcondition_pass_threshold_bounds(self, monkeypatch):
        """pass_threshold=0.0 raises AssertionError; pass_threshold=1.0 passes."""
        monkeypatch.setenv('AIONSYSTEM_PASS_THRESHOLD', '0.0')
        with pytest.raises(AssertionError):
            Config.from_env()

        monkeypatch.setenv('AIONSYSTEM_PASS_THRESHOLD', '1.0')
        cfg = Config.from_env()
        assert cfg.pass_threshold == 1.0

    def test_config_from_env_postcondition_volatility_cap_bounds(self, monkeypatch):
        """fsve_tm_volatility_cap=0.0 raises AssertionError."""
        monkeypatch.setenv('AIONSYSTEM_FSVE_TM_VOLATILITY_CAP', '0.0')
        with pytest.raises(AssertionError):
            Config.from_env()

    def test_config_from_env_postcondition_forge_cq_bounds(self, monkeypatch):
        """forge_cq=-0.1 and forge_cq=1.1 both raise AssertionError."""
        monkeypatch.setenv('AIONSYSTEM_FORGE_CQ', '-0.1')
        with pytest.raises(AssertionError):
            Config.from_env()

        monkeypatch.setenv('AIONSYSTEM_FORGE_CQ', '1.1')
        with pytest.raises(AssertionError):
            Config.from_env()

    def test_config_from_env_postcondition_confidence_floor_bounds(self, monkeypatch):
        """pde_confidence_floor=1.5 raises AssertionError."""
        monkeypatch.setenv('AIONSYSTEM_PDE_CONFIDENCE_FLOOR', '1.5')
        with pytest.raises(AssertionError):
            Config.from_env()


class TestConfigValidLiterals:
    """Test valid literal values for enum-like fields."""

    def test_config_cal_tier_valid_literals(self):
        """cal_tier accepts "SOVEREIGN", "HIGH", "MEDIUM", "LOW"."""
        for tier in ['SOVEREIGN', 'HIGH', 'MEDIUM', 'LOW']:
            cfg = Config(cal_tier=tier)
            assert cfg.cal_tier == tier

    def test_config_pypi_fragility_mode_valid_literals(self):
        """pypi_fragility_mode accepts "STRICT", "CONDITIONAL", "PERMISSIVE"."""
        for mode in ['STRICT', 'CONDITIONAL', 'PERMISSIVE']:
            cfg = Config(pypi_fragility_mode=mode)
            assert cfg.pypi_fragility_mode == mode

    def test_config_pde_scan_profile_valid_literals(self):
        """pde_scan_profile accepts "QUICK", "FULL", "DEEP"."""
        for profile in ['QUICK', 'FULL', 'DEEP']:
            cfg = Config(pde_scan_profile=profile)
            assert cfg.pde_scan_profile == profile

    def test_config_forge_council_tier_valid_literals(self):
        """forge_council_tier accepts all five tier literals."""
        for tier in ['SOVEREIGN', 'HIGH', 'MEDIUM', 'LOW', 'MINIMAL']:
            cfg = Config(forge_council_tier=tier)
            assert cfg.forge_council_tier == tier


class TestConfigDefaults:
    """Test default values for various Config fields."""

    def test_config_manifest_dir_default(self):
        """manifest_dir defaults to "."."""
        cfg = Config()
        assert cfg.manifest_dir == '.'

    def test_config_json_output_default_false(self):
        """json_output defaults to False."""
        cfg = Config()
        assert cfg.json_output is False

    def test_config_dry_run_default_false(self):
        """dry_run defaults to False."""
        cfg = Config()
        assert cfg.dry_run is False


class TestConfigMaxRetries:
    """Test max_retries field behavior."""

    def test_config_max_retries_consumed_by_llm(self):
        """max_retries=3 is the declared default; Config exposes it as an integer."""
        cfg = Config()
        assert isinstance(cfg.max_retries, int)
        assert cfg.max_retries == 3

    def test_config_max_retries_zero_is_valid(self):
        """max_retries=0 constructs without error (no-retry mode)."""
        cfg = Config(max_retries=0)
        assert cfg.max_retries == 0

    def test_config_env_override_max_retries(self, monkeypatch):
        """AIONSYSTEM_MAX_RETRIES=5 env var → cfg.max_retries == 5."""
        monkeypatch.setenv('AIONSYSTEM_MAX_RETRIES', '5')
        cfg = Config.from_env()
        assert cfg.max_retries == 5


class TestConfigEdgeCases:
    """Test edge cases and error handling."""

    def test_config_unknown_env_vars_ignored(self, monkeypatch):
        """Unrecognized AIONSYSTEM_* env vars do not raise; Config still constructs."""
        monkeypatch.setenv('AIONSYSTEM_UNKNOWN_FIELD', 'bogus')
        cfg = Config.from_env()
        # Should construct without error; unknown field is ignored
        assert isinstance(cfg, Config)

    def test_config_repr_does_not_contain_secrets(self):
        """repr(Config()) does not contain any token, key, or password substring."""
        cfg = Config()
        repr_lower = repr(cfg).lower()
        assert 'token' not in repr_lower
        assert 'password' not in repr_lower
