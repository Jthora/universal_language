#!/usr/bin/env python3
"""Run every exercise in learn/exercises.json again and compare its answer.

    python3 -I learn/exercises.py [FILE]

Each exercise names a command of this folder as a list of arguments (a script's path from the
folder's root, then its arguments), where its answer sits in the command's JSON output (a path of
keys and list places joined by dots), and the answer. Each command runs as python3 -I in a child
process from the folder's root; the exit each one expects is 0 unless the exercise gives another.
Prints one JSON object; exit 0 when every answer comes back as written, 1 when one does not, 2 when
the file cannot be read. It writes only to standard output.
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import json  # noqa: E402
import subprocess  # noqa: E402
from pathlib import Path  # noqa: E402

PACK = Path(__file__).resolve().parent.parent


def at(doc, path: str):
    for step in path.split("."):
        doc = doc[int(step)] if isinstance(doc, list) else doc[step]
    return doc


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    try:
        path = Path(argv[0]) if argv else PACK / "learn" / "exercises.json"
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, IndexError, json.JSONDecodeError) as e:
        print(json.dumps({"error": f"{type(e).__name__}: {e}"}))
        return 2
    rows = []
    for ex in doc["exercises"]:
        script, *args = ex["run"]
        p = subprocess.run([sys.executable, "-I", str(PACK / script), *args], cwd=str(PACK),
                           capture_output=True, text=True, timeout=600)
        try:
            got = at(json.loads(p.stdout), ex["answer_at"])
        except (ValueError, KeyError, IndexError, TypeError):
            got = None
        same = got == ex["answer"] and p.returncode == ex.get("exit", 0)
        rows.append({"exercise": ex["id"], "answer": "as written" if same else "other than written",
                     **({} if same else {"got": got, "exit": p.returncode, "written": ex["answer"]})})
    held = sum(r["answer"] == "as written" for r in rows)
    print(json.dumps({"exercises": len(rows), "answers_as_written": held, "rows": rows}, indent=1, ensure_ascii=False))
    return 0 if held == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
