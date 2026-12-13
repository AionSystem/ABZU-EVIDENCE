"""A second, independently structured reference ("oracle") for differential tests.

Method: UVM spec v0.6 section 17. The oracle is used ONLY by tests. It imports nothing from
`aionsystem_test` (a test enforces this) and is built differently on purpose:
  - package names: a character scanner, not a regular expression
  - code fences: a line-oriented state machine, not slicing
  - error excerpts: a per-character table, not branching on ranges
  - the screen: the `tokenize` module (a token stream), not `ast` (a syntax tree)
  - the seal: its own canonical-JSON recomputation

provenance:
  author:   Claude (same session lineage as the implementation under test)
  could see: the package source while writing (NOT independent in the sense of UVM O2)
  honest limit: two readings by the same author can share a mistake. This oracle reduces
  common-mode risk (different algorithm, different data structures); it does not remove it.
"""
import hashlib
import io
import json
import tokenize

# ── package names (PEP 508 distribution names, at most 100 chars) ───────────────────────────
_ALNUM = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")
_MID = _ALNUM | set("._-")


def valid_package_name(name):
    if not isinstance(name, str):
        return False
    n = len(name)
    if n < 1 or n > 100:
        return False
    if name[0] not in _ALNUM or name[-1] not in _ALNUM:
        return False
    return all(ch in _MID for ch in name)


# ── code fences ─────────────────────────────────────────────────────────────────────────────
def strip_fence(raw):
    """Remove ONE outer markdown fence (opening ``` line with optional tag, closing ```)."""
    text = raw.strip()
    if not text.startswith("```"):
        # a closing fence alone is still removed by the implementation's contract
        return text[:-3].strip() if text.endswith("```") else text
    lines = text.split("\n")
    first = lines[0]
    if len(lines) == 1:
        # single line: "```", "```json" (empty fence) or "```code```" (inline)
        tag = first[3:]
        if tag and all(c.isalnum() or c in "+-_" for c in tag):
            return ""
        body = first[3:]
        return body[:-3].strip() if body.endswith("```") else body.strip()
    body_lines = lines[1:]
    body = "\n".join(body_lines)
    if body.endswith("```"):
        body = body[:-3]
    return body.strip()


# ── error excerpts ──────────────────────────────────────────────────────────────────────────
def excerpt(value, limit=200):
    out = ""
    for ch in str(value):
        code = ord(ch)
        if 0x20 <= code <= 0x7E:
            out += ch
        elif code <= 0xFF:
            out += "\\x%02x" % code
        elif code <= 0xFFFF:
            out += "\\u%04x" % code
        else:
            out += "\\U%08x" % code
    if len(out) > limit:
        out = out[: limit - 3] + "..."
    return out


# ── freshness score ─────────────────────────────────────────────────────────────────────────
def freshness_score(age_days, max_age_days):
    raw = 1.0 - age_days / max_age_days
    if raw < 0.0:
        return 0.0
    if raw > 1.0:
        return 1.0
    return raw


# ── token-stream screen ─────────────────────────────────────────────────────────────────────
DENY_NAMES = {
    "socket", "subprocess", "ctypes", "pty", "ftplib", "smtplib", "telnetlib", "requests", "urllib",
    "urllib3", "http", "httpx", "aiohttp", "webbrowser", "multiprocessing", "pickle", "marshal", "shelve",
    "eval", "exec", "compile", "__import__", "breakpoint", "input", "system", "popen", "rmtree", "fork",
    "forkpty", "execv", "execve", "execvp", "execl", "execlp", "spawnv", "spawnl", "posix_spawn",
    "remove", "unlink", "rmdir", "removedirs", "rename", "replace", "chmod", "chown", "kill", "setuid",
    "chroot", "putenv", "symlink", "link", "move", "copy", "copytree",
    "__subclasses__", "__globals__", "__builtins__", "__bases__", "__mro__", "__code__", "__closure__",
    "globals", "vars", "locals", "setattr", "delattr", "import_module",
}
SENSITIVE = ("../", "/etc/", "/root", "/proc/", "/sys/", "~/", ".ssh", ".aws", ".env", "id_rsa",
             "credentials", "/var/run", "/home/")


def token_screen_unsafe(source):
    """True if the TOKEN STREAM contains a denied name or a sensitive string literal. None if unlexable."""
    try:
        toks = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError, ValueError):
        return None
    prev_getattr_literal = False
    for i, t in enumerate(toks):
        if t.type == tokenize.NAME:
            if t.string in DENY_NAMES:
                return True
            if t.string == "getattr":
                # allowed only as getattr(x, 'plain_name'); anything else is dynamic access
                j = i + 1
                depth, commas, ok = 0, 0, False
                while j < len(toks):
                    s = toks[j].string
                    if s == "(":
                        depth += 1
                    elif s == ")":
                        depth -= 1
                        if depth == 0:
                            break
                    elif s == "," and depth == 1:
                        commas += 1
                        if commas == 1 and j + 2 < len(toks) and toks[j + 1].type == tokenize.STRING \
                                and toks[j + 2].string in (")", ","):
                            lit = toks[j + 1].string.strip("'\"")
                            ok = bool(lit) and not lit.startswith("__")
                    j += 1
                if not ok:
                    return True
        elif t.type == tokenize.STRING:
            low = t.string.lower()
            if len(low) < 300 and any(f in low for f in SENSITIVE):
                return True
    return False


# ── seal ────────────────────────────────────────────────────────────────────────────────────
def seal_of(manifest):
    body = {k: v for k, v in manifest.items() if k != "integrity_seal"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, default=str).encode()).hexdigest()


def verify_seal(manifest):
    return manifest.get("integrity_seal") == seal_of(manifest)


# ── audit chain verifier (independent of aionsystem_test.sandbox) ───────────────────────────
def canon(v):
    """Canonical JSON written by hand: sorted keys, no whitespace, minimal escapes, no floats."""
    if v is None:
        return "null"
    if v is True:
        return "true"
    if v is False:
        return "false"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, str):
        out = ['"']
        for ch in v:
            c = ord(ch)
            if ch == '"':
                out.append('\\"')
            elif ch == "\\":
                out.append("\\\\")
            elif ch == "\n":
                out.append("\\n")
            elif ch == "\r":
                out.append("\\r")
            elif ch == "\t":
                out.append("\\t")
            elif ch == "\b":
                out.append("\\b")
            elif ch == "\f":
                out.append("\\f")
            elif c < 0x20:
                out.append("\\u%04x" % c)
            else:
                out.append(ch)
        out.append('"')
        return "".join(out)
    if isinstance(v, (list, tuple)):
        return "[" + ",".join(canon(x) for x in v) + "]"
    if isinstance(v, dict):
        keys = sorted(v.keys(), key=lambda k: k.encode("utf-8"))
        return "{" + ",".join(canon(k) + ":" + canon(v[k]) for k in keys) + "}"
    raise TypeError("float or unsupported type in a canonical record")


def verify_chain_text(text, first_prev_hash):
    """True iff every line is a well-formed event whose hash and link are right and seq counts 1..n."""
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if not lines:
        return False
    prev = first_prev_hash
    for i, line in enumerate(lines, start=1):
        try:
            ev = json.loads(line)
            body = {k: ev[k] for k in ev if k != "hash"}
            h = hashlib.sha256(canon(body).encode("utf-8")).hexdigest()
        except (ValueError, TypeError, KeyError, AttributeError):
            return False
        if ev.get("hash") != h or ev.get("prev_hash") != prev or ev.get("seq") != i:
            return False
        prev = h
    return True


def genesis_hash_of(path_text):
    return hashlib.sha256(canon(json.loads(path_text)).encode("utf-8")).hexdigest()
