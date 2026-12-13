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
