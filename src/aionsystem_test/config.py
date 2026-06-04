"""
config.py — Configuration dataclass for aionsystem-test v1.3

CAL FTT-1 (Lovelace): All configuration parameters declared explicitly.
  Knowledge: every env-var key, its type, and its default is stated here —
  not inferred from usage at call sites.

CAL FTT-6 (Contract): Config.from_env() postcondition:
  all numeric fields satisfy their declared bounds (see assertions in body).

FA praxis:
  speech_act: DECLARATION
  computability_class: FINITE — no loops, no recursion, pure dataclass construction
  abstraction_bargain: Config is a value object. It does not execute side effects.
    The bargain: callers trade runtime flexibility for a guaranteed-complete snapshot
    of all settings at construction time. The price: env-vars are read once; later
    changes to the environment are invisible.
"""

import os
from dataclasses import dataclass
from typing import Literal, Optional


CalTier = Literal["SOVEREIGN", "HIGH", "MEDIUM", "LOW"]
FaTier = Literal["SOVEREIGN", "HIGH", "MEDIUM", "LOW"]
FragilityMode = Literal["STRICT", "CONDITIONAL", "PERMISSIVE"]


@dataclass
class Config:
    # ── LLM connection ────────────────────────────────────────────────────────
    llm_url: str = "http://localhost:11434/v1/chat/completions"
    llm_model: str = "qwen2.5-coder:7b"
    llm_api_key: Optional[str] = None

    # ── Amplify calibration ───────────────────────────────────────────────────
    max_retries: int = 3
    pass_threshold: float = 0.95

    # ── PyPI freshness gate ───────────────────────────────────────────────────
    max_package_age_days: int = 365
    pypi_cache_ttl: int = 86400

    # ── Diamond hunt ─────────────────────────────────────────────────────────
    enable_diamond_hunt: bool = True

    # ── Compliance gates (POLY-ENGINEER v2.2 §2) ─────────────────────────────
    cal_compliance: bool = False          # --cal-compliance flag
    fa_compliance: bool = False           # --fa-compliance flag
    cal_tier: CalTier = "HIGH"
    fa_tier: FaTier = "HIGH"
    skip_compliance: bool = False         # --skip-compliance flag (logs warning)
    dry_run_compliance: bool = False      # --dry-run-compliance flag

    # ── FSVE v4.3 fragility gate ──────────────────────────────────────────────
    # STRICT: if PyPI is unreachable, block all package installs
    # CONDITIONAL: allow installs but mark ScoreTensor fragility F_x = 1.0
    # PERMISSIVE: allow installs, log warning only (legacy v1.2 behaviour)
    pypi_fragility_mode: FragilityMode = "CONDITIONAL"

    # ── FSVE temporal momentum ────────────────────────────────────────────────
    # Maximum EV delta permitted between consecutive amplify runs before
    # FMIA-G17 (Volatility Inhibition) fires.
    fsve_tm_volatility_cap: float = 0.20

    @classmethod
    def from_env(cls) -> "Config":
        cfg = cls(
            llm_url=os.getenv("AIONSYSTEM_LLM_URL", cls.llm_url),
            llm_model=os.getenv("AIONSYSTEM_LLM_MODEL", cls.llm_model),
            llm_api_key=os.getenv("AIONSYSTEM_LLM_API_KEY"),
            max_retries=int(os.getenv("AIONSYSTEM_MAX_RETRIES", str(cls.max_retries))),
            pass_threshold=float(os.getenv("AIONSYSTEM_PASS_THRESHOLD", str(cls.pass_threshold))),
            max_package_age_days=int(os.getenv("AIONSYSTEM_MAX_PACKAGE_AGE_DAYS", str(cls.max_package_age_days))),
            pypi_cache_ttl=int(os.getenv("AIONSYSTEM_PYPI_CACHE_TTL", str(cls.pypi_cache_ttl))),
            enable_diamond_hunt=os.getenv("AIONSYSTEM_ENABLE_DIAMOND_HUNT", "true").lower() == "true",
            cal_compliance=os.getenv("AIONSYSTEM_CAL_COMPLIANCE", "false").lower() == "true",
            fa_compliance=os.getenv("AIONSYSTEM_FA_COMPLIANCE", "false").lower() == "true",
            cal_tier=os.getenv("AIONSYSTEM_CAL_TIER", cls.cal_tier),            # type: ignore[arg-type]
            fa_tier=os.getenv("AIONSYSTEM_FA_TIER", cls.fa_tier),               # type: ignore[arg-type]
            skip_compliance=os.getenv("AIONSYSTEM_SKIP_COMPLIANCE", "false").lower() == "true",
            dry_run_compliance=os.getenv("AIONSYSTEM_DRY_RUN_COMPLIANCE", "false").lower() == "true",
            pypi_fragility_mode=os.getenv("AIONSYSTEM_PYPI_FRAGILITY_MODE", cls.pypi_fragility_mode),  # type: ignore[arg-type]
            fsve_tm_volatility_cap=float(os.getenv("AIONSYSTEM_FSVE_TM_VOLATILITY_CAP", str(cls.fsve_tm_volatility_cap))),
        )
        # CAL FTT-6 postcondition assertions
        assert 0.0 < cfg.pass_threshold <= 1.0, "pass_threshold must be in (0, 1]"
        assert cfg.max_retries >= 1, "max_retries must be >= 1"
        assert cfg.max_package_age_days > 0, "max_package_age_days must be positive"
        assert 0.0 < cfg.fsve_tm_volatility_cap <= 1.0, "volatility_cap must be in (0, 1]"
        return cfg
