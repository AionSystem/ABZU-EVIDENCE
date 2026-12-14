"""python -m aionsystem_test.sandbox <command>   (operator tools; exit codes: 0 ok, 1 negative result, 2 typed error)

  audit verify DATE        verify a sealed day (VALID / INVALID / INCOMPLETE)
  audit verify-open DATE   verify a day without needing a seal
  audit rotate DATE        seal a day
  audit resolve halt|declare|fork --operator NAME [--note TEXT]
  profile validate FILE... validate profile files (V-1..V-12)
  status                   backend availability and registered profiles
Use --root DIR (default ./.aionsandbox)."""
import argparse
import json
import sys
from pathlib import Path

from .._text import safe_excerpt
from .audit import AuditChain
from .backends import ContainerBackend, ProcessBackend
from .errors import SandboxError
from .profile import load_file, validate
from .registry import ProfileRegistry
from .sandbox import BUILTIN_PROFILES, Runtime


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aionsystem_test.sandbox")
    ap.add_argument("--root", default=".aionsandbox")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit")
    a.add_argument("action", choices=["verify", "verify-open", "rotate", "resolve"])
    a.add_argument("arg")
    a.add_argument("--operator", default="")
    a.add_argument("--note", default="")
    pr = sub.add_parser("profile")
    pr.add_argument("action", choices=["validate"])
    pr.add_argument("files", nargs="+")
    sub.add_parser("status")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "audit":
            ch = AuditChain(args.root)
            ch.base.mkdir(parents=True, exist_ok=True)
            for d in (ch.chain, ch.seals, ch.genesis_dir, ch.breaks, ch.secondary):
                d.mkdir(parents=True, exist_ok=True)
            ch._opened = True
            if args.action == "verify":
                v = ch.verify(args.arg)
            elif args.action == "verify-open":
                v = ch.verify_open(args.arg)
            elif args.action == "rotate":
                seal = ch.rotate(args.arg)
                print(json.dumps({"sealed": args.arg, "seal_hash": seal["seal_hash"], "event_count": seal["event_count"]}))
                return 0
            else:
                if not args.operator:
                    print("error E_USAGE: --operator is required", file=sys.stderr)
                    return 2
                print(json.dumps(ch.resolve_break(args.arg, args.operator, args.note), sort_keys=True))
                return 0
            print(json.dumps({"status": v.status, "reason": v.reason, "first_break_seq": v.first_break_seq,
                              "declared": v.declared, "event_count": v.event_count}))
            return 0 if v.valid else 1
        if args.cmd == "profile":
            bad = 0
            reg = ProfileRegistry([ContainerBackend(), ProcessBackend()])
            for f in args.files:
                try:
                    p = validate(load_file(f))
                    reg._check_capabilities(p)
                    print(f"OK        {f}  {p.name} {p.version}  needs={sorted(p.implied_capabilities())}")
                except (SandboxError, OSError, UnicodeDecodeError) as e:
                    bad += 1
                    print(f"REJECTED  {safe_excerpt(f, 100)}  {getattr(e, 'code', type(e).__name__)}: {safe_excerpt(e, 160)}")
            return 1 if bad else 0
        with Runtime(args.root) as rt:
            print(json.dumps({"backends": {k: {"available": v.available, "reason": v.reason} for k, v in rt.availability.items()},
                              "profiles": rt.registry.names(), "rejected": rt.load_report.rejected}, indent=2))
        return 0
    except SandboxError as e:
        print(f"error {e.code}: {safe_excerpt(e)}", file=sys.stderr)
        return 2
    except OSError as e:
        print(f"error E_IO: {safe_excerpt(e)}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
