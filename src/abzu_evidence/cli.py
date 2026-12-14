"""
cli.py — v1.4

FORGE v2.1 / PDE v0.5 findings resolved:
  DT axis (D, U — PDE Domain 9 Shortcomings): no structured machine-readable
    summary on stdout for CI/CD. Now: --json-output flag writes AmplifyResult
    / MagnifyResult as JSON to stdout.

Exit codes: 0 ok · 1 blocked / threshold not reached / failure · 2 typed error ·
  3 not a clean pass (a gate was BYPASSED or the verdict is HUMAN_REVIEW) · 70 internal · 130 interrupted.

  CL / Config (Domain 11 FLAWS): Config was mutable; cli.py mutated it directly.
    Now uses dataclasses.replace() to produce override instances.

  FORGE v2.1 council verdict displayed on amplify runs.
  PDES score displayed in ForgeAuditResult summary.
"""

import argparse
import contextlib
import dataclasses
import json
import os
import sys

from . import __version__
from ._text import safe_excerpt
from .amplify import amplify
from .config import Config
from .magnify import magnify
from .manifest import gate_status_for, needs_human_review


def _print_forge_summary(forge_result) -> None:
    if forge_result is None:
        return
    r = forge_result
    print(f"\n🔨 FORGE v2.1 DCG: {r.dcg_status} | CGP: {r.cgp_action} | Action: {r.action_taken}")
    if r.dcg_status in ("BYPASSED", "NOT_ASSESSED", "NOT_APPLICABLE"):
        print("   No findings were evaluated; there is no score to show (certification: UNCERTIFIED).")
        if r.skip_compliance_audit_trail:
            print("   📋 Compliance bypass recorded in manifest.")
        return
    print(f"   EV_proxy={r.ev_proxy:.3f} vs Cq-threshold={r.cq_adjusted_threshold:.3f}")
    mr = r.merged_register
    print(f"   PDES={mr.pdes:.3f} | Cert={mr.certification} | "
          f"C={mr.findings_by_severity['CRITICAL']} H={mr.findings_by_severity['HIGH']} "
          f"M={mr.findings_by_severity['MEDIUM']} L={mr.findings_by_severity['LOW']}")
    if r.inter_domain_findings:
        print(f"   ⚠️  {len(r.inter_domain_findings)} inter-domain finding(s)")
    if r.skip_compliance_audit_trail:
        print(f"   📋 Compliance bypass recorded in manifest.")


def _to_json_safe(obj) -> dict:
    """Recursively convert result objects to JSON-safe dicts."""
    if obj is None or isinstance(obj, (str, int, float, bool)):
        return obj
    if isinstance(obj, (list, tuple, frozenset, set)):
        return [_to_json_safe(i) for i in obj]
    if isinstance(obj, dict):
        return {k: _to_json_safe(v) for k, v in obj.items()}
    if hasattr(obj, "__dataclass_fields__"):
        return {k: _to_json_safe(v) for k, v in dataclasses.asdict(obj).items()}
    return str(obj)


# Exit codes (modelled on UVM spec v0.6 section 16.1). 3 is deliberately unused: nothing here is "unproven".
EXIT_OK = 0
EXIT_NEGATIVE = 1      # BLOCK, failure of the requested work
EXIT_ERROR = 2         # typed error: bad usage / configuration / input (argparse also uses 2)
EXIT_REVIEW = 3        # not a clean pass: a gate was BYPASSED or the verdict escalates to HUMAN_REVIEW
EXIT_INTERNAL = 70     # a bug in this tool, caught at the top level
EXIT_INTERRUPT = 130


def main() -> None:
    """Entry point: run the CLI and turn every failure into a typed error and an exit code, never a traceback."""
    try:
        _main()
    except SystemExit:
        raise
    except KeyboardInterrupt:
        sys.exit(EXIT_INTERRUPT)
    except BrokenPipeError:
        sys.exit(EXIT_OK)
    except (ValueError, TypeError) as e:     # failed preconditions and invalid configuration
        print(f"abzu-evidence: error E_USAGE: {safe_excerpt(e)}", file=sys.stderr)
        sys.exit(EXIT_ERROR)
    except MemoryError:
        print("abzu-evidence: error E_LIMIT_MEMORY: out of memory", file=sys.stderr)
        sys.exit(EXIT_ERROR)
    except OSError as e:
        print(f"abzu-evidence: error E_IO: {safe_excerpt(e)}", file=sys.stderr)
        sys.exit(EXIT_ERROR)
    except Exception as e:                   # noqa: BLE001 - last-resort handler, by design
        if os.environ.get("ABZU_DEBUG") == "1":
            raise
        print(f"abzu-evidence: error E_INTERNAL: {type(e).__name__}: {safe_excerpt(e)} "
              "(this is a bug; please report it)", file=sys.stderr)
        sys.exit(EXIT_INTERNAL)


def _main() -> None:
    """
    CLI body.

    Precondition: sys.argv populated.
    Postcondition: exits 0 on success/warning, 1 on BLOCK or failure.

    FA praxis:
      speech_act: DIRECTIVE
      computability_class: FINITE — argument parsing O(1)
      abstraction_bargain: exit code signals success/failure to shell.
        --json-output provides structured output for programmatic consumers.
    """
    parser = argparse.ArgumentParser(
        description=f"abzu-evidence v{__version__} — CAL·FA·FSVE·POLY-ENGINEER·FORGE·PDE",
        epilog="Build sovereign. Compliance is optional but truth is not.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    def add_compliance_flags(p: argparse.ArgumentParser) -> None:
        cg = p.add_argument_group("Compliance (POLY-ENGINEER v2.2 + FORGE v2.1 + PDE v0.5)")
        cg.add_argument("--cal-compliance", action="store_true")
        cg.add_argument("--fa-compliance", action="store_true")
        # default=None so that ABZU_*_TIER env vars are honoured unless the flag is given
        cg.add_argument("--cal-tier", default=None,
                        choices=["SOVEREIGN", "HIGH", "MEDIUM", "LOW"])
        cg.add_argument("--fa-tier", default=None,
                        choices=["SOVEREIGN", "HIGH", "MEDIUM", "LOW"])
        cg.add_argument("--skip-compliance", action="store_true",
                        help="Bypass gates (audit trail still written)")
        cg.add_argument("--dry-run-compliance", action="store_true")
        cg.add_argument("--forge-cq", type=float, default=None,
                        help="FORGE Consequence Severity [0.0-1.0]")
        cg.add_argument("--pde-profile", default=None,
                        choices=["QUICK", "FULL", "DEEP"])
        cg.add_argument("--pde-confidence-floor", type=float, default=None)
        cg.add_argument("--manifest-dir", default=None,
                        help="Directory for compliance_manifest.json")
        cg.add_argument("--json-output", action="store_true",
                        help="Write structured JSON summary to stdout (CI/CD)")

    # magnify
    mag = subparsers.add_parser("magnify", help="Discover missing testing packages")
    mag.add_argument("--test-dir", default="tests")
    mag.add_argument("--max", type=int, default=20, dest="max_packages")
    mag.add_argument("--dry-run", action="store_true")
    mag.add_argument("--provenance-policy", default=None, choices=["BLOCK_HIGH", "WARN", "OFF"],
                     help="HIGH-risk package names (look-alikes, very new projects): block (default), warn, or off")
    mag.add_argument("--pypi-fragility-mode", default=None,
                     choices=["STRICT", "CONDITIONAL", "PERMISSIVE"])
    add_compliance_flags(mag)

    # amplify
    amp = subparsers.add_parser("amplify", help="Generate and calibrate tests (sandboxed)")
    amp.add_argument("--target", default="src", dest="target_dir")
    amp.add_argument("--test-dir", default="tests")
    amp.add_argument("--num", type=int, default=200, dest="num_tests")
    amp.add_argument("--threshold", type=float, default=None)
    amp.add_argument("--dry-run", action="store_true")
    amp.add_argument("--sandbox", choices=["venv", "container"], default=None, dest="sandbox_mode",
                     help="where generated tests run: venv (default) or container (Docker/Podman; fails closed)")
    add_compliance_flags(amp)

    args = parser.parse_args()

    # Build frozen Config via dataclasses.replace() — no mutation
    base_config = Config.from_env()
    overrides: dict = {}

    if getattr(args, "cal_compliance", False):
        overrides["cal_compliance"] = True
    if getattr(args, "fa_compliance", False):
        overrides["fa_compliance"] = True
    if getattr(args, "cal_tier", None):
        overrides["cal_tier"] = args.cal_tier
    if getattr(args, "fa_tier", None):
        overrides["fa_tier"] = args.fa_tier
    if getattr(args, "skip_compliance", False):
        overrides["skip_compliance"] = True
    if getattr(args, "dry_run_compliance", False):
        overrides["dry_run_compliance"] = True
    if getattr(args, "forge_cq", None) is not None:
        overrides["forge_cq"] = args.forge_cq
    if getattr(args, "pde_profile", None):
        overrides["pde_scan_profile"] = args.pde_profile
    if getattr(args, "pde_confidence_floor", None) is not None:
        overrides["pde_confidence_floor"] = args.pde_confidence_floor
    if getattr(args, "manifest_dir", None):
        overrides["manifest_dir"] = args.manifest_dir
    if getattr(args, "json_output", False):
        overrides["json_output"] = True
    if args.command == "magnify" and getattr(args, "provenance_policy", None):
        overrides["provenance_policy"] = args.provenance_policy
    if getattr(args, "sandbox_mode", None):
        overrides["sandbox_mode"] = args.sandbox_mode
    if args.command == "magnify" and getattr(args, "pypi_fragility_mode", None):
        overrides["pypi_fragility_mode"] = args.pypi_fragility_mode

    config = dataclasses.replace(base_config, **overrides) if overrides else base_config

    # --json-output: stdout carries ONLY the JSON document; all human text goes to stderr.
    real_stdout = sys.stdout
    human = contextlib.redirect_stdout(sys.stderr) if config.json_output else contextlib.nullcontext()
    with human:
        result, exit_code = _dispatch(args, config)
    if config.json_output:
        print(json.dumps(_to_json_safe(result), indent=2), file=real_stdout)
    if exit_code:
        sys.exit(exit_code)


def _dispatch(args, config: Config):
    """Run the chosen command, printing human-readable output. Returns (result, exit_code)."""
    exit_code = 0
    if config.skip_compliance:
        print("⚠️  --skip-compliance active. Bypass audit trail will be written to manifest.")

    if args.command == "magnify":
        result = magnify(
            test_dir=args.test_dir,
            max_packages=args.max_packages,
            dry_run=args.dry_run,
            config=config,
        )
        # Silent-failure finding T-4: an unreachable LLM or an unparseable answer used to exit 0 with no output.
        if result.llm_error:
            print(f"\n❌ LLM call failed: {safe_excerpt(result.llm_error)}", file=sys.stderr)
            exit_code = 1
        elif result.parse_error and not result.recommended:
            print(f"\n❌ No usable package names in the LLM answer: {safe_excerpt(result.parse_error)}", file=sys.stderr)
            exit_code = 1
        if result.rejected:
            print(f"\n⚠️  {len(result.rejected)} suggested name(s) rejected as not plain package names: "
                  f"{[safe_excerpt(n, 60) for n in result.rejected[:5]]}")
        if result.install_failures:
            print(f"\n❌ {len(result.install_failures)} install failure(s):")
            for f in result.install_failures:
                print(f"   {f}")
            exit_code = 1

    elif args.command == "amplify":
        result = amplify(
            target_dir=args.target_dir,
            test_dir=args.test_dir,
            num_tests=args.num_tests,
            threshold=args.threshold,
            dry_run=args.dry_run,
            config=config,
        )

        for msg in list(result.llm_errors) + list(result.smoke_issues):
            print(f"\n❌ {safe_excerpt(msg, 300)}", file=sys.stderr)
        if (result.llm_errors or result.smoke_issues) and not result.forge_result:
            exit_code = 1

        _print_forge_summary(result.forge_result)

        if result.fsve_tensor:
            t = result.fsve_tensor
            print(f"\n📊 FSVE v4.3 ScoreTensor:")
            print(f"   EV={t.ev} | T_m={t.t_m:+.4f} | F_x={t.f_x} | R_s={t.r_s}")
            print(f"   Status: {t.validity_status} | FMIA: {t.fmia_status}")
            if t.volatility_cap_applied:
                print(f"   ⚡ Volatility cap applied (cap={config.fsve_tm_volatility_cap})")
            print(f"   Seal: {t.seal_sha256[:16]}...")

        if result.forge_result and result.forge_result.action_taken == "BLOCK":
            print(f"\n🚫 FORGE BLOCK. Review compliance_manifest.json.")
            exit_code = 1
        elif not result.threshold_reached and not result.dry_run:
            print(f"\n⚠️  Threshold not reached. Best: {result.best_pass_rate:.1%}")
            exit_code = 1

        gates = gate_status_for("amplify", config.cal_compliance, config.fa_compliance, config.skip_compliance,
                                result.forge_result, result.fsve_tensor)
        print("\n🧾 Gate status: " + " | ".join(f"{k}={v}" for k, v in gates.items()), file=sys.stderr if config.json_output else sys.stdout)
        if exit_code == 0 and needs_human_review(result.forge_result):
            print("\n🙋 NEEDS HUMAN REVIEW: a gate was bypassed or the verdict escalates to a person. "
                  "This is NOT a clean pass (exit code 3).")
            exit_code = EXIT_REVIEW
    return result, exit_code


if __name__ == "__main__":
    main()
