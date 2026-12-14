#!/usr/bin/env python3
"""Give every sub-folder README the repository's header/TOC/footer style (see README.md for the root one).

Idempotent: a README that already starts with the centered header is left alone. The body is never rewritten,
only the header (logo, title, subtitle, badges, links), a generated table of contents and the footer.
Front matter is kept but wrapped in an HTML comment so GitHub does not render it as a table."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORCID = "0009-0005-8057-5115"
DOI = "10.5281/zenodo.25175272"


def github_anchor(text: str) -> str:
    t = re.sub(r"`|\*|_(?=\S)|\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", text).strip().lower()
    t = re.sub(r"[^\w\- ]", "", t, flags=re.UNICODE)
    return t.replace(" ", "-")


def toc(body: str) -> str:
    seen, out, in_code = {}, [], False
    for line in body.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        if in_code or not line.startswith("## "):
            continue
        title = line[3:].strip()
        a = github_anchor(title)
        n = seen.get(a, 0)
        seen[a] = n + 1
        out.append(f"- [{title}](#{a if n == 0 else f'{a}-{n}'})")
    return "\n".join(out)


def split_front_matter(text: str):
    if text.startswith("<!--\n---\n"):
        end = text.index("\n-->\n")
        return text[: end + 5], text[end + 5:].lstrip("\n")
    if text.startswith("---\n"):
        end = text.index("\n---\n", 4)
        return "<!--\n" + text[: end + 5] + "-->\n", text[end + 5:].lstrip("\n")
    return "", text


def restyle(path: Path) -> bool:
    path = path.resolve()
    text = path.read_text(encoding="utf-8")
    fm, rest = split_front_matter(text)
    if rest.lstrip().startswith("<div align=\"center\">"):
        return False
    depth = len(path.relative_to(ROOT).parents) - 1          # 1 for frameworks/README.md, 2 for frameworks/x/README.md
    up = "../" * depth
    lines = rest.splitlines()
    h1 = next(l for l in lines if l.startswith("# "))
    i = lines.index(h1)
    head_text = h1[2:].strip()
    parts = re.split(r"\s+—\s+", head_text, maxsplit=1)
    label = parts[0]
    sub = parts[1] if len(parts) > 1 else ""
    title = label.replace("/", " / ").upper().replace("  ", " ").strip(" /")
    # old banner + tagline directly under the H1
    j = i + 1
    badges, tagline = "", ""
    while j < len(lines) and (not lines[j].strip() or lines[j].lstrip().startswith(("[![", "![", "> ", "---"))):
        s = lines[j].strip()
        if s.startswith(("[![", "![")):
            badges = s.replace("style=for-the-badge", "style=flat-square")
        elif s.startswith("> *"):
            tagline = s[2:].strip().strip("*")
        elif s.startswith("---") and j > i + 1 and (badges or tagline) and lines[j + 1:j + 3] and any(l.strip() for l in lines[j + 1:j + 3]) and not lines[j + 1].lstrip().startswith(("> ", "---")):
            break
        j += 1
    body_lines = lines[j:]
    body = "\n".join(body_lines).strip("\n")
    body = re.sub(r"\A(?:\s*(?:---|> .*))+\s*", "", body)
    # drop the old footer (badge row + sign-off) if present
    m = re.search(r"\n---\n\n\[!\[LIBRARY[\s\S]*$", "\n" + body)
    if m:
        body = ("\n" + body)[: m.start()].strip("\n")
    body = re.sub(r"\n---\s*$", "", body).strip("\n")
    top = {1: "[Library index](README.md)", 2: "[Library index](../README.md)"}
    nav = (f"[Repository]({up}README.md) · [Threat model]({up}THREAT-MODEL.md) · [Open tasks]({up}TASKS.md)"
           + ("" if path.parts[-2] == "tests" else f" · [Spec tasks]({'FRAMEWORK-TASKS.md' if depth == 1 else '../FRAMEWORK-TASKS.md'})")
           + ("" if depth != 2 else " · [Library index](../README.md)"))
    header = f'''<div align="center">

<img src="{up}assets/img/abzu-logo.svg" alt="ABZU-EVIDENCE" width="110"/>

<br/>

# {title}

{f"### {sub[0].upper() + sub[1:]}" if sub else ""}
{f"### {tagline}" if tagline else ""}

<br/>

{badges}

---

{nav}

</div>

---
'''
    header = re.sub(r"\n{3,}", "\n\n", header)
    toc_md = toc(body)
    footer = f'''
---

<div align="center">

| Field | Value |
|---|---|
| **Author** | Sheldon K. Salmon, AionSystem |
| **ORCID** | [{ORCID}](https://orcid.org/{ORCID}) |
| **Repository** | [ABZU-EVIDENCE](https://github.com/AionSystem/ABZU-EVIDENCE) |
| **DOI** | [{DOI}](https://doi.org/{DOI}) |

*Every claim tagged. Every bypass declared.*

[↑ Back to top](#{github_anchor(title)})

</div>
'''
    new = f"{fm}{header}\n## Table of Contents\n\n{toc_md}\n\n---\n\n{body}\n{footer}"
    path.write_text(new, encoding="utf-8")
    return True


def main() -> int:
    paths = sorted((ROOT / "frameworks").glob("*/README.md")) + [ROOT / "frameworks" / "README.md", ROOT / "tests" / "README.md"]
    changed = [p for p in paths if restyle(p)]
    print(f"restyled {len(changed)} of {len(paths)} README files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
