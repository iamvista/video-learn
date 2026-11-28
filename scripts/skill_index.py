#!/usr/bin/env python3
"""List installed agent skills (name, description, path), optionally filtered by keywords.

Usage:
    python3 skill_index.py [keyword ...]

Scans the usual skill locations for SKILL.md files and prints one tab-separated
line per skill: name, first 220 characters of the description, path. With
keywords, only skills whose name or description matches at least one keyword are
printed. ASCII keywords match whole words, case-insensitively ("frame" does not
match "framework"); non-ASCII keywords (e.g. Chinese) match as substrings.

Extra roots can be added with the VIDEO_LEARN_SKILL_ROOTS environment variable
(os.pathsep-separated). Read-only: this script never writes anything.
"""
import os
import pathlib
import re
import sys

FRONTMATTER = re.compile(r"---\s*\n(.*?)---", re.S)  # closing --- may share a line with the description
NAME = re.compile(r"^name:\s*(.+)$", re.M)
DESC = re.compile(r"^description:\s*(.+?)(?=^\w[\w-]*:|\Z)", re.M | re.S)
SKIP_PARTS = {"node_modules", ".venv", ".git"}


def default_roots():
    home = pathlib.Path.home()
    roots = [
        pathlib.Path.cwd() / ".claude" / "skills",
        home / ".claude" / "skills",
        home / ".agents" / "skills",
        home / ".claude" / "plugins",
    ]
    extra = os.environ.get("VIDEO_LEARN_SKILL_ROOTS", "")
    roots += [pathlib.Path(p).expanduser() for p in extra.split(os.pathsep) if p]
    return roots


def parse_skill(path):
    """Return (name, description) for a SKILL.md, or None if it has no frontmatter."""
    try:
        head = path.read_text(errors="ignore")[:4000]
    except OSError:
        return None
    m = FRONTMATTER.match(head)
    if not m:
        return None
    fm = m.group(1)
    name = NAME.search(fm)
    desc = DESC.search(fm)
    n = name.group(1).strip().strip("\"'") if name else path.parent.name
    d = re.sub(r"\s+", " ", desc.group(1)).strip().strip("\"'") if desc else ""
    return n, d


def keyword_pattern(k):
    if k.isascii():
        return re.compile(r"\b" + re.escape(k) + r"\b", re.I)
    return re.compile(re.escape(k))


def collect(roots):
    seen = {}
    for root in roots:
        if not root.is_dir():
            continue
        for f in sorted(root.rglob("SKILL.md")):
            if SKIP_PARTS & set(f.parts):
                continue
            parsed = parse_skill(f)
            if parsed and parsed[0] not in seen:  # first root wins: project > personal > plugin
                seen[parsed[0]] = (parsed[1][:220], str(f))
    return seen


def main(argv):
    patterns = [keyword_pattern(k) for k in argv]
    seen = collect(default_roots())
    for n, (d, p) in sorted(seen.items()):
        if patterns and not any(pt.search(n + " " + d) for pt in patterns):
            continue
        print(f"{n}\t{d}\t{p}")
    print(f"# scanned {len(seen)} skills", file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1:])
