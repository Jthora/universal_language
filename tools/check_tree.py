#!/usr/bin/env python3
"""Two checks that read the tree and only report: its file layout, and the formatting of its pages.

    python3 tools/check_tree.py layout     # where files are, what git tracks, what fields hold
    python3 tools/check_tree.py format     # the Markdown pages: headings, tables, fences, links
    python3 tools/check_tree.py all

Each finding is printed with its file and line and what to try next. Both always exit 0: they
report, and the reader decides what to change. Standard library and git only.

layout reads:
  - each path the map in AGENTS.md ("Where things are") names exists;
  - git tracks no build output (out/, dist/, target/, node_modules/, __pycache__/, *.vsix, *.pyc);
  - no tracked text file names a path under a home folder of one machine (/home/<user>/, /Users/<user>/);
  - no JSON or YAML record, index or front matter carries a field named stage, status, tier or level
    holding a word, which would be a value from a fixed set of levels (research/notes/ is history, and
    is read past; a number, as a game's level, passes);
  - fluency/index.json's SHA-256 for every file it lists matches the file;
  - FOR-AI.md and index.json are current with tools/entry_points.py.
format reads every tracked Markdown page outside research/notes/:
  - the page opens with one level-1 heading, and holds no second one (a front-matter block before
    it, as an Agent Skills SKILL.md has, is read past);
  - every row of a table has as many cells as the table's header;
  - every code fence is closed;
  - every relative link names a file or folder that exists.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HISTORY = ("research/notes/",)
BUILD_OUTPUT = re.compile(r"(^|/)(out|dist|target|node_modules|__pycache__)/|\.vsix$|\.pyc$")
MACHINE_PATH = re.compile(r"(/home/[a-z_][a-z0-9_-]*/|/Users/[A-Za-z][A-Za-z0-9_-]*/)")
LEVEL_FIELDS = {"stage", "status", "tier", "level"}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".jsonl", ".yaml", ".yml", ".toml", ".rs", ".py", ".rb",
                 ".ts", ".js", ".cff", ".html", ".css", ".sh"}


def tracked() -> list[str]:
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"], capture_output=True, check=True)
    return [p for p in out.stdout.decode("utf-8").split("\0") if p]


def say(findings: list, path: str, line: int, what: str, next_step: str) -> None:
    findings.append(f"{path}:{line}: {what}. Next: {next_step}")


def walk_keys(obj, trail=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield k, f"{trail}.{k}" if trail else k, v
            yield from walk_keys(v, f"{trail}.{k}" if trail else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk_keys(v, f"{trail}[{i}]")


def layout(files: list[str]) -> list[str]:
    f: list[str] = []
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    m = re.search(r"^## Where things are\n(.*?)(?=^## )", agents, re.S | re.M)
    if m:
        for n, row in enumerate(m.group(1).splitlines(), 1):
            for path in re.findall(r"`([^`]+)`", row.split("|")[1] if row.startswith("|") else ""):
                if not (ROOT / path).exists():
                    say(f, "AGENTS.md", 0, f"the map names `{path}`, which the tree does not hold",
                        "add the file, or take the row out of the map")
    for p in files:
        if BUILD_OUTPUT.search(p):
            say(f, p, 0, "git tracks a build output", "git rm --cached it and add its pattern to .gitignore")
    for p in files:
        if Path(p).suffix not in TEXT_SUFFIXES or p.startswith(HISTORY) or p == "tools/check_tree.py":
            continue
        try:
            lines = (ROOT / p).read_text(encoding="utf-8").splitlines()
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        for i, line in enumerate(lines, 1):
            if MACHINE_PATH.search(line):
                say(f, p, i, "a path under one machine's home folder", "write it relative to the repository root")
                break
    for p in files:
        if p.startswith(HISTORY) or Path(p).suffix not in {".json", ".yaml", ".yml"}:
            continue
        text = (ROOT / p).read_text(encoding="utf-8", errors="replace")
        if Path(p).suffix == ".json":
            try:
                doc = json.loads(text)
            except json.JSONDecodeError:
                continue
            for key, where, value in walk_keys(doc):
                if key in LEVEL_FIELDS and isinstance(value, str):
                    say(f, p, 0, f"field `{where}` names a level", "write what the construction produces, or what was chosen")
                    break
        else:
            for i, line in enumerate(text.splitlines(), 1):
                mm = re.match(r"\s*-?\s*([A-Za-z_]+):\s*(\S.*)?$", line)
                value = (mm.group(2) or "").strip("'\" ") if mm else ""
                if mm and mm.group(1) in LEVEL_FIELDS and value and not re.fullmatch(r"[0-9.]+", value):
                    say(f, p, i, f"field `{mm.group(1)}` names a level", "write what the construction produces, or what was chosen")
                    break
    idx = ROOT / "fluency" / "index.json"
    if idx.exists():
        doc = json.loads(idx.read_text(encoding="utf-8"))
        for name, want in doc.get("file_sha256", {}).items():
            path = ROOT / name if name.startswith("ONTOLOGY") else ROOT / "fluency" / name
            got = hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else "missing"
            if got != want:
                say(f, "fluency/index.json", 0, f"the SHA-256 it gives for {name} does not match the file",
                    "carry the bundle in again, or recompute the hash")
    gen = subprocess.run([sys.executable, str(ROOT / "tools" / "entry_points.py"), "check"],
                         capture_output=True, text=True)
    if gen.returncode:
        for line in gen.stdout.splitlines():
            say(f, "tools/entry_points.py", 0, line, "python3 tools/entry_points.py build")
    return f


def fmt(files: list[str]) -> list[str]:
    f: list[str] = []
    for p in files:
        if not p.endswith(".md") or p.startswith(HISTORY) or "/node_modules/" in p:
            continue
        lines = (ROOT / p).read_text(encoding="utf-8", errors="replace").splitlines()
        if lines and lines[0].strip() == "---" and "---" in (x.strip() for x in lines[1:]):
            # a front-matter block (an Agent Skills SKILL.md opens with one) is read past
            close = next(i for i, x in enumerate(lines[1:], 1) if x.strip() == "---")
            lines = [""] * (close + 1) + lines[close + 1:]
        fenced, h1, first = False, [], None
        header_cells = None
        for i, line in enumerate(lines, 1):
            if line.startswith("```") or line.startswith("~~~"):
                fenced = not fenced
                header_cells = None
                continue
            if fenced:
                continue
            if first is None and line.strip() and not line.startswith("<!--"):
                first = (i, line)
            if re.match(r"# ", line):
                h1.append(i)
            if line.startswith("|"):
                cells = len(re.split(r"(?<!\\)\|", line.strip().strip("|")))
                if header_cells is None:
                    header_cells = cells
                elif cells != header_cells:
                    say(f, p, i, f"a table row of {cells} cells under a header of {header_cells}",
                        "add or merge cells; a literal bar in a cell is written \\|")
            else:
                header_cells = None
            for target in re.findall(r"\]\(([^)\s]+)\)", line):
                if re.match(r"[a-z]+:", target) or target.startswith("#"):
                    continue
                path = target.split("#")[0]
                if path and not (ROOT / Path(p).parent / path).exists() and not (ROOT / path.lstrip("/")).exists():
                    say(f, p, i, f"the link `{target}` names nothing in the tree", "point it at the file's path from this page")
        if fenced:
            say(f, p, len(lines), "a code fence is left open", "close it with ```")
        if first is not None and not first[1].startswith("# "):
            say(f, p, first[0], "the page does not open with a level-1 heading", "open it with '# <what the page is>'")
        for i in h1[1:]:
            say(f, p, i, "a second level-1 heading", "make it a level-2 heading")
    return f


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    cmd = argv[0] if argv else "all"
    files = tracked()
    runs = {"layout": [layout], "format": [fmt], "all": [layout, fmt]}.get(cmd)
    if runs is None:
        print(__doc__)
        return 0
    total = 0
    for run in runs:
        found = run(files)
        total += len(found)
        print(f"== {run.__name__ if run is not fmt else 'format'}: {len(found)} findings over {len(files)} tracked files")
        for line in found:
            print("  " + line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
