"""
config.py — Configuration dataclass for abzu-evidence v1.4

FORGE v2.1 / PDE v0.5 findings resolved:
  - Config was mutable post-construction (cli.py mutated it directly).
    Now frozen=True. CLI uses dataclasses.replace() for overrides.
  - forge_cq, forge_uq, forge_council_tier added for FORGE v2.1 integration.
  - pde_scan_profile, pde_confidence_floor, pde_max_findings_per_check added for PDE v0.5.
  - json_output flag added for CI/CD structured stdout (PDE Domain 9 Shortcomings fix).
  - manifest_dir made explicit (T_m path resolution fix — amplify no longer
    guesses cwd for previous manifest location).
"""

import os
from dataclasses import dataclass
from typing import Literal, Optional

from ._validation import require

CalTier = Literal["SOVEREIGN", "HIGH", "MEDIUM", "LOW"]
FaTier = Literal["SOVEREIGN", "HIGH", "MEDIUM", "LOW"]
FragilityMode = Literal["STRICT", "CONDITIONAL", "PERMISSIVE"]
ForgeCouncilTier = Literal["CORE", "STANDARD", "FULL", "DEEP", "FULL_SWEEP"]


_LITERAL_FIELDS = {
    "cal_tier": frozenset({"SOVEREIGN", "HIGH", "MEDIUM", "LOW"}),
    "fa_tier": frozenset({"SOVEREIGN", "HIGH", "MEDIUM", "LOW"}),
    "pypi_fragility_mode": frozenset({"STRICT", "CONDITIONAL", "PERMISSIVE"}),
    "forge_council_tier": frozenset({"CORE", "STANDARD", "FULL", "DEEP", "FULL_SWEEP"}),
    "pde_scan_profile": frozenset({"QUICK", "FULL", "DEEP"}),
    "sandbox_mode": frozenset({"venv", "container"}),
    "provenance_policy": frozenset({"BLOCK_HIGH", "WARN", "OFF"}),
}


@dataclass(frozen=True)
class Config:
    # LLM
    llm_url: str = "http://localhost:11434/v1/chat/completions"
    llm_model: str = "qwen2.5-coder:7b"
    llm_api_key: Optional[str] = None
    # Amplify
    max_retries: int = 3
    pass_threshold: float = 0.95
    # PyPI
    max_package_age_days: int = 365
    pypi_cache_ttl: int = 86400
    # Off by default: suggesting obscure names is where look-alike packages hide (threat model N5).
    enable_diamond_hunt: bool = False
    # What magnify does with a package whose provenance looks HIGH risk (see pkg_provenance.py):
    # BLOCK_HIGH never installs it; WARN installs after confirmation and records a declared bypass; OFF skips the check.
    provenance_policy: str = "BLOCK_HIGH"
    # POLY-ENGINEER v2.2
    cal_compliance: bool = False
    fa_compliance: bool = False
    cal_tier: CalTier = "HIGH"
    fa_tier: FaTier = "HIGH"
    skip_compliance: bool = False
    dry_run_compliance: bool = False
    # FSVE v4.3
    pypi_fragility_mode: FragilityMode = "CONDITIONAL"
    fsve_tm_volatility_cap: float = 0.20
    # FORGE v2.1
    forge_council_tier: ForgeCouncilTier = "STANDARD"
    forge_cq: float = 0.10   # Consequence Severity: 0.0=low, 1.0=catastrophic
    forge_uq: Optional[float] = None  # Uncertainty Quantification; None=not scored
    # PDE v0.5
    pde_scan_profile: Literal["QUICK", "FULL", "DEEP"] = "FULL"
    pde_confidence_floor: float = 0.65
    pde_max_findings_per_check: int = 10
    # Policy: a CRITICAL finding blocks (CGP action BLOCK) regardless of the aggregate score.
    block_on_critical: bool = True
    # Where generated tests run: "venv" (throw-away virtualenv; isolates packages only) or
    # "container" (Docker/Podman; no network, read-only, capped; fails CLOSED if unavailable).
    sandbox_mode: str = "venv"
    # Output
    json_output: bool = False
    manifest_dir: str = "."

    def __post_init__(self) -> None:
        """Enforce the Literal-typed fields at runtime (typing alone does not).

        Raises TypeError for non-string values, ValueError for empty or
        unrecognised values, AssertionError for out-of-range pass_threshold.
        """
        for name, allowed in _LITERAL_FIELDS.items():
            value = getattr(self, name)
            if not isinstance(value, str):
                raise TypeError(f"{name} must be a string, got {type(value).__name__}")
            if value == "":
                raise ValueError(f"{name} cannot be empty")
            if value not in allowed:
                raise ValueError(f"{name} must be one of {sorted(allowed)}, got '{value}'")
        require(0.0 < self.pass_threshold <= 1.0,
                f"pass_threshold must be in (0.0, 1.0], got {self.pass_threshold}")
        # Ranges are enforced HERE (not only in from_env) so that dataclasses.replace(), the CLI
        # overrides and direct construction cannot smuggle in NaN or out-of-range values
        # (tool-totality finding T-1). NaN fails every comparison below, so it is rejected too.
        require(self.max_retries >= 0, f"max_retries must be >= 0, got {self.max_retries}")
        require(self.max_package_age_days > 0, f"max_package_age_days must be > 0, got {self.max_package_age_days}")
        require(self.pypi_cache_ttl > 0, f"pypi_cache_ttl must be > 0, got {self.pypi_cache_ttl}")
        require(0.0 < self.fsve_tm_volatility_cap <= 1.0,
                f"fsve_tm_volatility_cap must be in (0, 1], got {self.fsve_tm_volatility_cap}")
        require(0.0 <= self.forge_cq <= 1.0, f"forge_cq must be in [0, 1], got {self.forge_cq}")
        require(self.forge_uq is None or 0.0 <= self.forge_uq <= 1.0,
                f"forge_uq must be in [0, 1] or None, got {self.forge_uq}")
        require(0.0 <= self.pde_confidence_floor <= 1.0,
                f"pde_confidence_floor must be in [0, 1], got {self.pde_confidence_floor}")
        require(self.pde_max_findings_per_check >= 1,
                f"pde_max_findings_per_check must be >= 1, got {self.pde_max_findings_per_check}")

    @classmethod
    def from_env(cls) -> "Config":
        cfg = cls(
            llm_url=os.getenv("ABZU_LLM_URL", cls.llm_url),
            llm_model=os.getenv("ABZU_LLM_MODEL", cls.llm_model),
            llm_api_key=os.getenv("ABZU_LLM_API_KEY"),
            max_retries=int(os.getenv("ABZU_MAX_RETRIES", str(cls.max_retries))),
            pass_threshold=float(os.getenv("ABZU_PASS_THRESHOLD", str(cls.pass_threshold))),
            max_package_age_days=int(os.getenv("ABZU_MAX_PACKAGE_AGE_DAYS", str(cls.max_package_age_days))),
            pypi_cache_ttl=int(os.getenv("ABZU_PYPI_CACHE_TTL", str(cls.pypi_cache_ttl))),
            enable_diamond_hunt=os.getenv("ABZU_ENABLE_DIAMOND_HUNT", "false").lower() == "true",
            cal_compliance=os.getenv("ABZU_CAL_COMPLIANCE", "false").lower() == "true",
            fa_compliance=os.getenv("ABZU_FA_COMPLIANCE", "false").lower() == "true",
            cal_tier=os.getenv("ABZU_CAL_TIER", cls.cal_tier),            # type: ignore[arg-type]
            fa_tier=os.getenv("ABZU_FA_TIER", cls.fa_tier),               # type: ignore[arg-type]
            skip_compliance=os.getenv("ABZU_SKIP_COMPLIANCE", "false").lower() == "true",
            dry_run_compliance=os.getenv("ABZU_DRY_RUN_COMPLIANCE", "false").lower() == "true",
            pypi_fragility_mode=os.getenv("ABZU_PYPI_FRAGILITY_MODE", cls.pypi_fragility_mode),  # type: ignore[arg-type]
            fsve_tm_volatility_cap=float(os.getenv("ABZU_FSVE_TM_VOLATILITY_CAP", str(cls.fsve_tm_volatility_cap))),
            forge_cq=float(os.getenv("ABZU_FORGE_CQ", str(cls.forge_cq))),
            pde_scan_profile=os.getenv("ABZU_PDE_SCAN_PROFILE", cls.pde_scan_profile),   # type: ignore[arg-type]
            pde_confidence_floor=float(os.getenv("ABZU_PDE_CONFIDENCE_FLOOR", str(cls.pde_confidence_floor))),
            pde_max_findings_per_check=int(os.getenv("ABZU_PDE_MAX_FINDINGS", str(cls.pde_max_findings_per_check))),
            block_on_critical=os.getenv("ABZU_BLOCK_ON_CRITICAL", "true").lower() == "true",
            sandbox_mode=os.getenv("ABZU_SANDBOX_MODE", cls.sandbox_mode),
            provenance_policy=os.getenv("ABZU_PROVENANCE_POLICY", cls.provenance_policy),
            json_output=os.getenv("ABZU_JSON_OUTPUT", "false").lower() == "true",
            manifest_dir=os.getenv("ABZU_MANIFEST_DIR", cls.manifest_dir),
        )
        require(0.0 < cfg.pass_threshold <= 1.0, f"pass_threshold must be in (0.0, 1.0], got {cfg.pass_threshold}")
        require(cfg.max_retries >= 1, f"max_retries must be >= 1, got {cfg.max_retries}")
        require(cfg.max_package_age_days > 0, f"max_package_age_days must be > 0, got {cfg.max_package_age_days}")
        require(0.0 < cfg.fsve_tm_volatility_cap <= 1.0,
                f"fsve_tm_volatility_cap must be in (0, 1], got {cfg.fsve_tm_volatility_cap}")
        require(0.0 <= cfg.forge_cq <= 1.0, f"forge_cq must be in [0, 1], got {cfg.forge_cq}")
        require(0.0 <= cfg.pde_confidence_floor <= 1.0,
                f"pde_confidence_floor must be in [0, 1], got {cfg.pde_confidence_floor}")
        return cfg
