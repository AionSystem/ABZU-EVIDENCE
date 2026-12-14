"""
safety_screen.py — static pre-execution screen for LLM-generated Python.

Version: 0.1.1

Why this exists (red-team finding R-A1): ``amplify`` executes code written by an LLM.
The "sandbox" is a throw-away virtualenv, which isolates *packages*, not the *machine*:
generated code can still delete files, read secrets, open sockets or spawn processes.
This screen runs BEFORE any generated code is executed and refuses code that reaches
for those capabilities.

Honest limits (tag [S]): this is a static AST screen. It raises the cost of an attack and
catches the common and accidental cases; it is NOT a security boundary. A determined
attacker can obfuscate. Real isolation needs an OS-level sandbox (container, seccomp,
no-network namespace). ``screen_generated_code`` therefore also flags dynamic
attribute access and dynamic imports, which are the usual evasion routes.

FA v4.0: speech_act ASSERTIVE (reports what it found), computability_class FINITE
(one AST walk, O(N) in nodes, no recursion beyond ast.walk).
"""

import ast
from dataclasses import dataclass
from typing import Dict, List

# Modules whose import gives network / process / memory-level reach.
DENIED_MODULES = frozenset({
    "socket", "subprocess", "ctypes", "pty", "ftplib", "smtplib", "telnetlib",
    "requests", "urllib", "urllib3", "http", "httpx", "aiohttp", "webbrowser",
    "multiprocessing", "asyncio.subprocess", "pickle", "marshal", "shelve",
})

# Fully-qualified call names that destroy, execute or escape.
DENIED_CALLS = frozenset({
    "os.system", "os.popen", "os.remove", "os.unlink", "os.rmdir", "os.removedirs",
    "os.rename", "os.replace", "os.chmod", "os.chown", "os.kill", "os.fork",
    "os.setuid", "os.chroot", "os.putenv", "os.symlink", "os.link",
    "shutil.rmtree", "shutil.move", "shutil.copy", "shutil.copytree",
    "pathlib.Path.unlink", "pathlib.Path.rmdir",
})
DENIED_CALL_PREFIXES = ("os.exec", "os.spawn", "os.posix_spawn")

DENIED_BUILTINS = frozenset({"eval", "exec", "compile", "__import__", "breakpoint", "input"})
DYNAMIC_BUILTINS = frozenset({"getattr", "setattr", "delattr", "globals", "vars", "locals"})
DENIED_ATTRS = frozenset({"__subclasses__", "__globals__", "__builtins__", "__bases__",
                          "__mro__", "__code__", "__closure__"})

# Attribute names dangerous on ANY receiver (catches ``path.os.system`` style re-exports).
DENIED_ATTR_NAMES = frozenset({"system", "popen", "rmtree", "fork", "forkpty", "execv", "execve",
                               "execvp", "execl", "execlp", "spawnv", "spawnl", "posix_spawn"})

SENSITIVE_FRAGMENTS = (
    "../", "/etc/", "/root", "/proc/", "/sys/", "~/", ".ssh", ".aws", ".env", "id_rsa",
    "credentials", "/var/run", "/home/",
)


@dataclass(frozen=True)
class ScreenFinding:
    rule: str       # short stable id, e.g. "DENIED_IMPORT"
    line: int
    detail: str


@dataclass(frozen=True)
class ScreenResult:
    parsed: bool
    findings: tuple

    @property
    def safe(self) -> bool:
        """True iff the code parsed and no rule fired."""
        return self.parsed and not self.findings


def _dotted(node: ast.AST, aliases: Dict[str, str]) -> str:
    """Resolve ``a.b.c`` through import aliases; '' when it is not a plain dotted name."""
    parts: List[str] = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if not isinstance(node, ast.Name):
        return ""
    head = aliases.get(node.id, node.id)
    return ".".join([head] + list(reversed(parts)))


def screen_generated_code(source: str) -> ScreenResult:
    """
    Statically screen *source*. Never executes it.

    Precondition: source is a str. Postcondition: returns a ScreenResult; never raises on
    arbitrary text (a SyntaxError or ValueError from the parser becomes ``parsed=False``).
    """
    if not isinstance(source, str):
        raise ValueError("source must be a str")
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError, RecursionError, MemoryError) as e:
        return ScreenResult(parsed=False, findings=(ScreenFinding("UNPARSEABLE", 0, type(e).__name__),))

    aliases: Dict[str, str] = {}
    findings: List[ScreenFinding] = []

    def add(rule: str, node: ast.AST, detail: str) -> None:
        findings.append(ScreenFinding(rule, getattr(node, "lineno", 0), detail))

    # Pass 1: aliases (import os as o; from os import system as s)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                aliases[(a.asname or a.name).split(".")[0]] = a.name if a.asname else a.name.split(".")[0]
        elif isinstance(node, ast.ImportFrom) and node.module:
            for a in node.names:
                aliases[a.asname or a.name] = f"{node.module}.{a.name}"

    # Pass 2: rules
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split(".")[0] in DENIED_MODULES or a.name in DENIED_MODULES:
                    add("DENIED_IMPORT", node, a.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if mod.split(".")[0] in DENIED_MODULES or mod in DENIED_MODULES:
                add("DENIED_IMPORT", node, mod)
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name):
                resolved = aliases.get(fn.id, fn.id)
                if resolved in DENIED_BUILTINS or fn.id in DENIED_BUILTINS:
                    add("DENIED_BUILTIN", node, fn.id)
                if fn.id in DYNAMIC_BUILTINS and not (
                    fn.id == "getattr" and len(node.args) >= 2
                    and isinstance(node.args[1], ast.Constant) and isinstance(node.args[1].value, str)
                    and not node.args[1].value.startswith("__")
                ):
                    add("DYNAMIC_ACCESS", node, fn.id)
            name = _dotted(fn, aliases)
            if name in DENIED_CALLS or name.startswith(DENIED_CALL_PREFIXES):
                add("DENIED_CALL", node, name)
            elif name.split(".")[0] in DENIED_MODULES:
                add("DENIED_CALL", node, name)
            if name.endswith((".unlink", ".rmdir", ".rmtree")):
                add("DENIED_CALL", node, name)
            if name in ("importlib.import_module", "importlib.__import__"):
                add("DYNAMIC_IMPORT", node, name)
        elif isinstance(node, ast.Attribute) and node.attr in DENIED_ATTRS:
            add("DENIED_ATTRIBUTE", node, node.attr)
        elif isinstance(node, ast.Attribute) and node.attr in DENIED_ATTR_NAMES:
            add("DENIED_CALL", node, node.attr)
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            low = node.value.lower()
            if any(f in low for f in SENSITIVE_FRAGMENTS) and len(low) < 300:
                add("SENSITIVE_PATH", node, node.value[:80])
    return ScreenResult(parsed=True, findings=tuple(findings))
