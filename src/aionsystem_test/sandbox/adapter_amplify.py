"""Layer 4 adapter for amplify (AION_SANDBOX Part 6 section 6.2): a thin mapping, no policy.

It names the profile, supplies the per-invocation host paths (bindings), and translates the pytest report
back into the dict amplify already understands. It never retries and never substitutes a weaker profile:
if the runtime refuses, the error propagates and amplify refuses to run the generated code."""
from pathlib import Path

from .sandbox import Runtime
from .version import SANDBOX_API_VERSION, require_api

require_api("1.0", SANDBOX_API_VERSION)          # import-time handshake (Part 6 section 6.5)

PROFILE = "amplify.generated_tests"
CONSUMER = "amplify"


def open_runtime(manifest_dir) -> Runtime:
    return Runtime(Path(manifest_dir) / "sandbox", consumer=CONSUMER).start()


def run_generated_tests(rt: Runtime, test_dir: Path, report_dir: Path) -> dict:
    """Run pytest on *test_dir* (read-only mount of its parent) inside the sandbox; report goes to *report_dir*."""
    from ..amplify import _parse_pytest_json
    work = test_dir.parent.resolve()
    cmd = ["python", "-m", "pytest", test_dir.name, "--tb=short", "-q", "--no-header", "-p", "no:cacheprovider",
           "--json-report", "--json-report-file=/report/pytest_report.json"]
    with rt.sandbox(PROFILE, consumer="amplify.generated_tests",
                    bindings={"work": str(work), "report": str(Path(report_dir).resolve())}) as sb:
        res = sb.run(cmd)
    parsed = _parse_pytest_json(Path(report_dir) / "pytest_report.json")
    parsed["output"] = (res.stdout[-4000:] + res.stderr[-1000:]).decode("utf-8", "replace")
    if res.killed_by:
        parsed["output"] = f"killed by {res.killed_by}\n" + parsed["output"]
    return parsed
