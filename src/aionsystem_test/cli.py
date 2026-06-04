"""
cli.py — Command-line interface for aionsystem-test v1.3.

Version: 1.3.0
New flags (POLY-ENGINEER v2.2):
  --cal-compliance, --fa-compliance, --cal-tier, --fa-tier
  --skip-compliance, --dry-run-compliance
  --pypi-fragility-mode (STRICT / CONDITIONAL / PERMISSIVE)

FA praxis for main():
  speech_act: DIRECTIVE — parses args and delegates to magnify/amplify.
  computability_class: FINITE — argument parsing is O(1).
  abstraction_bargain: callers (the shell) receive an exit code.
    The price: the structured AmplifyResult / MagnifyResult is not
    forwarded to the shell — use Python API for programmatic access.
"""

import argparse
import sys

from .amplify import amplify
from .config import Config
from .magnify import magnify


def main() -> None:
    """
    CLI entry point.

    Precondition: sys.argv is populated by the shell.
    Postcondition: exits with code 0 on success, 1 on any blocked/failed run.

    speech_act: DIRECTIVE
    computability_class: FINITE
    abstraction_bargain: exit code signals success/failure to the shell.
    """
    parser = argparse.ArgumentParser(
        description="aionsystem-test v1.3 — AI-powered test magnifier & amplifier",
        epilog=(
            "CAL v0.3 · FA v4.0 · FSVE v4.3 · POLY-ENGINEER v2.2\n"
            "Compliance gates are optional but truth is not."
        ),
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # ── Shared compliance flags ────────────────────────────────────────────────
    def add_compliance_flags(p: argparse.ArgumentParser) -> None:
        cg = p.add_argument_group("Compliance gates (POLY-ENGINEER v2.2)")
        cg.add_argument("--cal-compliance", action="store_true",
                        help="Enable CAL v0.3 checks on generated code")
        cg.add_argument("--fa-compliance", action="store_true",
                        help="Enable FA v4.0 checks on function design")
        cg.add_argument("--cal-tier", default="HIGH",
                        choices=["SOVEREIGN", "HIGH", "MEDIUM", "LOW"],
                        help="CAL strictness tier (default: HIGH)")
        cg.add_argument("--fa-tier", default="HIGH",
                        choices=["SOVEREIGN", "HIGH", "MEDIUM", "LOW"],
                        help="FA strictness tier (default: HIGH)")
        cg.add_argument("--skip-compliance", action="store_true",
                        help="Bypass all compliance checks (logs warning)")
        cg.add_argument("--dry-run-compliance", action="store_true",
                        help="Simulate compliance checks without writing output")

    # ── magnify ────────────────────────────────────────────────────────────────
    mag = subparsers.add_parser("magnify", help="Discover and install missing testing packages")
    mag.add_argument("--test-dir", default="tests")
    mag.add_argument("--max", type=int, default=20, dest="max_packages")
    mag.add_argument("--dry-run", action="store_true")
    mag.add_argument(
        "--pypi-fragility-mode", default="CONDITIONAL",
        choices=["STRICT", "CONDITIONAL", "PERMISSIVE"],
        help="How to handle packages with unreachable PyPI metadata (FSVE v4.3 F_x)"
    )
    add_compliance_flags(mag)

    # ── amplify ────────────────────────────────────────────────────────────────
    amp = subparsers.add_parser("amplify", help="Generate and calibrate new tests (sandboxed)")
    amp.add_argument("--target", default="src", dest="target_dir")
    amp.add_argument("--test-dir", default="tests")
    amp.add_argument("--num", type=int, default=200, dest="num_tests")
    amp.add_argument("--threshold", type=float, default=None,
                     help="Pass rate target (default: config.pass_threshold)")
    amp.add_argument("--dry-run", action="store_true")
    add_compliance_flags(amp)

    args = parser.parse_args()

    # ── Build config from env + CLI overrides ─────────────────────────────────
    config = Config.from_env()
    if hasattr(args, "cal_compliance"):
        config.cal_compliance = args.cal_compliance or config.cal_compliance
        config.fa_compliance = args.fa_compliance or config.fa_compliance
        config.cal_tier = args.cal_tier
        config.fa_tier = args.fa_tier
        config.skip_compliance = args.skip_compliance or config.skip_compliance
        config.dry_run_compliance = args.dry_run_compliance or config.dry_run_compliance
        if config.skip_compliance:
            print("⚠️  WARNING: --skip-compliance active. All compliance gates bypassed.")

    if args.command == "magnify":
        config.pypi_fragility_mode = args.pypi_fragility_mode
        result = magnify(
            test_dir=args.test_dir,
            max_packages=args.max_packages,
            dry_run=args.dry_run,
            config=config,
        )
        if result.install_failures:
            print(f"\n❌ {len(result.install_failures)} install failure(s):")
            for f in result.install_failures:
                print(f"   {f}")
            sys.exit(1)

    elif args.command == "amplify":
        result = amplify(
            target_dir=args.target_dir,
            test_dir=args.test_dir,
            num_tests=args.num_tests,
            threshold=args.threshold,
            dry_run=args.dry_run,
            config=config,
        )
        if result.commit_blocked_by:
            print(f"\n🚫 Amplify blocked by {result.commit_blocked_by} gate. Review compliance_manifest.json.")
            sys.exit(1)
        if not result.threshold_reached and not result.dry_run:
            print(f"\n⚠️  Threshold not reached. Best pass rate: {result.best_pass_rate:.1%}")
            sys.exit(1)

        # Print FSVE summary
        if result.fsve_tensor:
            t = result.fsve_tensor
            print(f"\n📊 FSVE v4.3 ScoreTensor (MVS Basic):")
            print(f"   EV={t.ev} | T_m={t.t_m} | F_x={t.f_x} | R_s={t.r_s}")
            print(f"   Status: {t.validity_status} | FMIA: {t.fmia_status}")
            print(f"   Seal: {t.seal_sha256[:16]}...")


if __name__ == "__main__":
    main()
