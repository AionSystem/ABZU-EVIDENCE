"""
container.py — optional OS-level sandbox: run generated tests inside a locked-down container.

Version: 0.1.0

Why: ``safety_screen`` is a static check and the venv "sandbox" isolates packages, not the machine
(see tests/README.md, known limits). A container gives the kernel-enforced boundary those cannot:
no network, read-only root and source, no capabilities, an unprivileged user, and hard caps on
memory, CPU and processes. The flag set follows UVM spec v0.6 section 18.6 and the AION_SANDBOX
design (Part 7: fail closed; Path A and Path B never degrade silently into each other).

Fail-closed rule: if ``sandbox_mode="container"`` is requested and no usable runtime is found,
amplify REFUSES to run the generated code; it never falls back to the venv.

Honest state [S]: ``build_run_argv`` and the fail-closed behaviour are covered by real tests. An
end-to-end container run is covered by a test that is SKIPPED where no container daemon exists
(it is skipped in the cloud session this was written in). Until that test has run on a machine with
Docker or Podman, the end-to-end path is unverified.

FA v4.0: speech_act DIRECTIVE (it commands a runtime), computability_class FINITE (every subprocess
has a timeout). No shell is ever used; argv is a list.
"""
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from ._validation import require

IMAGE_TAG = "abzu-evidence-sandbox:0.1.0"
DOCKERFILE = Path(__file__).resolve().parent / "data" / "Dockerfile.sandbox"   # shipped inside the wheel
RUNTIMES = ("docker", "podman")


@dataclass(frozen=True)
class ContainerLimits:
    """Hard caps. Defaults follow spec 18.6; the tool's own timeouts should be LOWER than these."""
    memory: str = "512m"
    cpus: float = 1.0
    pids: int = 64
    tmpfs_mb: int = 64
    user: str = "65534:65534"       # nobody:nogroup, never root
    wall_seconds: int = 120

    def __post_init__(self) -> None:
        require(isinstance(self.memory, str) and self.memory[:-1].isdigit() and self.memory[-1] in "kmg",
                f"memory must look like '512m', got {self.memory!r}")
        require(0.0 < self.cpus <= 64, f"cpus must be in (0, 64], got {self.cpus}")
        require(1 <= self.pids <= 4096, f"pids must be in [1, 4096], got {self.pids}")
        require(1 <= self.tmpfs_mb <= 4096, f"tmpfs_mb must be in [1, 4096], got {self.tmpfs_mb}")
        parts = self.user.split(":")
        require(len(parts) == 2 and all(x.isascii() and x.isdigit() for x in parts) and int(parts[0]) != 0,
                f"user must be a non-root numeric uid:gid, got {self.user!r}")
        require(1 <= self.wall_seconds <= 3600, f"wall_seconds must be in [1, 3600], got {self.wall_seconds}")


def detect_runtime(timeout: int = 8) -> Optional[str]:
    """Return 'docker' or 'podman' if the CLI exists AND its daemon answers; else None."""
    for rt in RUNTIMES:
        if shutil.which(rt) is None:
            continue
        try:
            r = subprocess.run([rt, "info"], capture_output=True, timeout=timeout)
        except (OSError, subprocess.SubprocessError):
            continue
        if r.returncode == 0:
            return rt
    return None


def hardening_flags(lim: ContainerLimits, network: str = "none") -> list:
    """The flags every run gets (spec 18.6). ``network`` is "none" unless a profile declares an exception."""
    require(network in ("none", "bridge"), f"network must be none or bridge, got {network!r}")
    return [
        "--network", network,
        "--read-only",
        "--cap-drop", "ALL",
        "--security-opt", "no-new-privileges",
        "--pids-limit", str(lim.pids),
        "--memory", lim.memory,
        "--memory-swap", lim.memory,
        "--cpus", str(lim.cpus),
        "--user", lim.user,
        "--tmpfs", f"/tmp:rw,noexec,nosuid,size={lim.tmpfs_mb}m",   # nosec B108 - a path INSIDE the container
    ]


def build_run_argv(runtime: str, image: str, work_dir: str, report_dir: str, command: list,
                   limits: Optional[ContainerLimits] = None) -> list:
    """
    The exact argv for a locked-down run. Pure: it touches nothing, which is why it is testable anywhere.

    work_dir   : mounted READ-ONLY at /work (tests + source copy)
    report_dir : mounted read-write at /report (the only writable persistent path)
    """
    require(runtime in RUNTIMES, f"unknown runtime {runtime!r}")
    require(isinstance(image, str) and image and not image.startswith("-"), f"bad image {image!r}")
    require(isinstance(command, list) and command and all(isinstance(c, str) for c in command),
            "command must be a non-empty list of strings")
    for d in (work_dir, report_dir):
        require(isinstance(d, str) and d.startswith("/") and ":" not in d and "," not in d and "\n" not in d,
                f"mount path must be absolute and free of ':' ',' newline, got {d!r}")
    lim = limits or ContainerLimits()
    return [
        runtime, "run", "--rm",
        *hardening_flags(lim),
        "-e", "HOME=/tmp", "-e", "PYTHONDONTWRITEBYTECODE=1", "-e", "PYTHONNOUSERSITE=1",  # nosec B108
        "-e", "PYTHONPATH=/work:/work/src",
        "-v", f"{work_dir}:/work:ro",
        "-v", f"{report_dir}:/report:rw",
        "-w", "/work",
        image, *command,
    ]


def ensure_image(runtime: str, timeout: int = 600) -> bool:
    """Build the sandbox image if it is missing. The build needs network (pip); the RUN never does."""
    have = subprocess.run([runtime, "image", "inspect", IMAGE_TAG], capture_output=True, timeout=30)
    if have.returncode == 0:
        return True
    if not DOCKERFILE.exists():
        return False
    built = subprocess.run([runtime, "build", "-t", IMAGE_TAG, "-f", str(DOCKERFILE), str(DOCKERFILE.parent)],
                           capture_output=True, timeout=timeout)
    return built.returncode == 0


def run_pytest_in_container(runtime: str, test_dir: Path, report_dir: Path,
                            limits: Optional[ContainerLimits] = None) -> dict:
    """Run pytest on *test_dir* (relative to its parent, mounted read-only) inside the container."""
    lim = limits or ContainerLimits()
    work = test_dir.parent
    argv = build_run_argv(
        runtime, IMAGE_TAG, str(work.resolve()), str(report_dir.resolve()),
        ["python", "-m", "pytest", test_dir.name, "--tb=short", "-q", "--no-header",
         "-p", "no:cacheprovider", "--json-report", "--json-report-file=/report/pytest_report.json"],
        lim,
    )
    fallback = {"passed": 0, "failed": 0, "pass_rate": 0.0}
    try:
        r = subprocess.run(argv, capture_output=True, text=True, timeout=lim.wall_seconds)
    except subprocess.TimeoutExpired:
        return {**fallback, "output": "container run timed out"}
    except OSError as e:
        return {**fallback, "output": f"container runtime failed to start: {e}"}
    from .amplify import _parse_pytest_json   # local import: amplify imports this module
    parsed = _parse_pytest_json(report_dir / "pytest_report.json")
    parsed["output"] = r.stdout[-4000:] + r.stderr[-1000:]
    return parsed
