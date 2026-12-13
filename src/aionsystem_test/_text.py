"""Small text helpers shared by magnify and amplify."""
import re


def strip_code_fence(raw: str) -> str:
    """Remove ONE outermost markdown code fence (``` or ```lang) and surrounding whitespace.

    Inner fences (e.g. a docstring containing a code example) are preserved. Text without an
    outer fence is returned stripped. (A character-set ``lstrip("```json")`` would also eat leading
    letters such as the "j" of "jsonschema", hence this helper.)
    """
    s = raw.strip()
    if s.startswith("```"):
        first_newline = s.find("\n")
        if first_newline != -1:
            s = s[first_newline + 1:]
        else:  # single line: "```" / "```json" (empty) or "```code```" (inline)
            s = "" if re.fullmatch(r"```[\w+-]*", s) else s[3:]
    if s.endswith("```"):
        s = s[:-3]
    return s.strip()


def safe_excerpt(value: object, limit: int = 200) -> str:
    """
    Make untrusted or arbitrary text safe to print in one line (UVM spec W9).

    Keeps printable ASCII, writes every other character as ``\\xNN`` / ``\\uNNNN`` / ``\\UNNNNNNNN``
    (so a file or an LLM cannot inject terminal escape sequences or fake log lines through an error
    message), and cuts the result to *limit* characters.
    """
    out = []
    for ch in str(value):
        o = ord(ch)
        if 32 <= o < 127:
            out.append(ch)
        elif o < 256:
            out.append(f"\\x{o:02x}")
        elif o < 0x10000:
            out.append(f"\\u{o:04x}")
        else:
            out.append(f"\\U{o:08x}")
    s = "".join(out)
    return s if len(s) <= limit else s[: limit - 3] + "..."
