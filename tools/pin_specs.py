#!/usr/bin/env python3
"""Regenerate src/abzu_evidence/data/spec_pins.json from the filed specifications.

The gates cite specification versions; this table pins each cited version to the SHA-256 of the file in
`frameworks/` that is (or is not) that version, so a manifest can say which text the checks were written
against. `--check` exits 1 if the committed table no longer matches the files."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "src" / "abzu_evidence" / "data" / "spec_pins.json"

# gate -> (version the code cites, filed file or None, version of that file)
CITED = {
    "CAL": ("v0.3", "coding/CAL-v0.3.md", "v0.3"),
    "FA": ("v4.0", "coding/FUNCTIONAL-ARCHITECTURE-v4.0.md", "v4.0"),
    "POLY_ENGINEER": ("v2.2", "coding/POLY-ENGINEER-v2.2.md", "v2.2"),
    "PDE": ("v0.5", "diagnostics/PDE-v0.6.md", "v0.6"),
    "FSVE": ("v4.3", "scoring/FSVE-v4.4.md", "v4.4"),
    "FORGE": ("v2.1", None, None),
}


def build() -> dict:
    pins = {}
    for gate, (cited, rel, ver) in CITED.items():
        if rel is None:
            pins[gate] = {"cited": cited, "file": None, "file_version": None, "sha256": None, "relation": "NOT_SUPPLIED"}
            continue
        data = (ROOT / "frameworks" / rel).read_bytes()
        pins[gate] = {"cited": cited, "file": f"frameworks/{rel}", "file_version": ver,
                      "sha256": hashlib.sha256(data).hexdigest(),
                      "relation": "EXACT" if cited == ver else "DIFFERENT_VERSION"}
    return {"schema": "spec-pins-1", "pins": pins,
            "note": "relation: EXACT = the pinned file is the cited version; DIFFERENT_VERSION = the code cites an older or "
                    "shelved version and only a different version is filed; NOT_SUPPLIED = no file."}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    text = json.dumps(build(), indent=2, sort_keys=True) + "\n"
    if a.check:
        return 0 if OUT.exists() and OUT.read_text() == text else 1
    OUT.write_text(text)
    print(f"wrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
