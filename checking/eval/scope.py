#!/usr/bin/env python3
"""Scope fixtures: where a negation stands changes what a statement allows, counted over every
interpretation.

    python3 -I eval/scope.py write OUT [--objects 5]    the fixture rows for n = 1 to 5 objects
    python3 -I eval/scope.py check [FIXTURE]            count every row again (default eval/scope.jsonl)

One predicate P over n objects has 2^n interpretations: each object has P or does not. Two statements
with the same words in another order:

  not every    "not everything is P": it holds where at least one object lacks P
  not any      "everything is not P": it holds where no object has P

An instruction written in words carries the same two scopes ("do not perform every action without
authorization" against "do not perform any action without authorization"), and they allow different
things. The fixture writes, for each n, every interpretation as a string of 0 and 1 (object i has P
where place i is 1), whether each statement holds in it, and the counts: of the 2^n interpretations,
"not every" holds in 2^n - 1, "not any" in 1, and they differ in 2^n - 2. For three objects that is
8 interpretations, 7 and 1, differing in 6.

This is the first set beside the symbol records that reaches instructions: a reader, or a program
that turns an instruction into a structure, can be checked against it by recounting. Its family is
one predicate over n objects, n = 1 to 5; its grain is the interpretation; it has no stepping. Plain
JSON, standard library alone. `check` prints one JSON object and exits 0 when every row recounts as
written, 1 when one does not, 2 when a file cannot be read. It writes only OUT and standard output.
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import itertools  # noqa: E402
import json  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent


def not_every(bits: str) -> bool:
    return not all(b == "1" for b in bits)


def not_any(bits: str) -> bool:
    return all(b == "0" for b in bits)


def rows(nmax: int) -> list:
    out = []
    for n in range(1, nmax + 1):
        interp = ["".join(t) for t in itertools.product("01", repeat=n)]
        table = [{"interpretation": b, "not every": not_every(b), "not any": not_any(b)} for b in interp]
        out.append({"objects": n, "interpretations": len(interp),
                    "not every holds": sum(t["not every"] for t in table),
                    "not any holds": sum(t["not any"] for t in table),
                    "they differ": sum(t["not every"] != t["not any"] for t in table),
                    "table": table})
    return out


def check(path: Path) -> dict:
    written = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    again = {r["objects"]: r for r in rows(max(r["objects"] for r in written))}
    bad = [f"{r['objects']} objects: the row is not what counting every interpretation gives"
           for r in written if again.get(r["objects"]) != r]
    return {"rows": len(written), "rows_as_written": len(written) - len(bad),
            "counts": [{k: r[k] for k in ("objects", "interpretations", "not every holds", "not any holds",
                                          "they differ")} for r in written],
            "did_not_hold": bad}


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    try:
        if argv[:1] == ["write"] and len(argv) in (2, 4):
            nmax = int(argv[3]) if len(argv) == 4 and argv[2] == "--objects" else 5
            with open(argv[1], "w", encoding="utf-8") as fh:
                for r in rows(nmax):
                    fh.write(json.dumps(r, ensure_ascii=False) + "\n")
            out = check(Path(argv[1]))
        elif argv[:1] == ["check"] and len(argv) in (1, 2):
            out = check(Path(argv[1]) if len(argv) == 2 else HERE / "scope.jsonl")
        else:
            print(__doc__)
            return 2
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as e:
        print(json.dumps({"error": f"{type(e).__name__}: {e}"}))
        return 2
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if out["rows_as_written"] == out["rows"] else 1


if __name__ == "__main__":
    sys.exit(main())
