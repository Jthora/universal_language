#!/usr/bin/env python3
"""Minimal pairs: two constructions that differ by one thing, each keyed, with the finest grain they share.

    python3 -I semantic/pairs.py check [PAIRS]                 every pair keyed again (default semantic/pairs.jsonl)
    python3 -I semantic/pairs.py make RECORDS OUT [--keyer K]  write the pairs of a records file

The last row of the ontology's meaning table reads: a place in a family of constructions where a
feature may stand or not gives presence and absence, two constructions that differ by that one
feature. This file writes that relationship out as pairs over a records file, in three kinds:

  one feature removed   a record, and the same construction with one of its features taken away
                        (each feature in turn), written at unit size as the records are; the second is
                        keyed whether or not it is a record
  mirror image          a record whose construction has handedness, and its mirror image; they share
                        the mirror block and part at the turn block
  another standing      two records with the same features (the same feature forms in the structure
                        string), where one pair of features stands another way and every other pair
                        stands as before (the structure strings' standings differ by one code)

Each row: {"kind", "stepping", "a": {"construction", "key"}, "b": {"construction", "key"}, "same_through",
"parts_at", "b_is_a_record"} with "removed": {"feature", "form"} for the first kind. Plain JSON: no
field needs the writing system to read, and every key in it recomputes from its construction string
with the keyer this folder carries (ul_keys.py, numpy) or from its grain strings with SHA-256 alone.

`check` keys both constructions of every pair again and compares the keys and the grains; it prints one
JSON object and exits 0 when every pair gives what its row says, 1 when one does not, 2 when a file
cannot be read. It writes only to standard output (and `make` only OUT), and opens no network
connection.
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import collections  # noqa: E402
import importlib.util  # noqa: E402
import itertools  # noqa: E402
import json  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
PACK = HERE.parent
GRAINS = ("connectivity", "structure", "scale", "mirror", "turn", "exact")
SHOWN = 12


def load_keyer(path: Path):
    spec = importlib.util.spec_from_file_location("ul_keys_pack", str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def meet(ka: str, kb: str) -> tuple:
    ha, *ba = ka.split("-")
    hb, *bb = kb.split("-")
    shared = 0
    if ha == hb:
        for x, y in zip(ba, bb):
            if x != y:
                break
            shared += 1
    return (GRAINS[shared - 1] if shared else None), (GRAINS[shared] if shared < len(GRAINS) else None)


def codes(structure: str) -> collections.Counter:
    """The standing codes of a structure grain string, as a multiset ('0.1=t<2 0.2=x1' gives t<2, x1)."""
    rel = structure.split(" | ", 1)[1].partition(" : ")[2]
    return collections.Counter(item.partition("=")[2] for item in rel.split())


def pair_row(kind: str, n: int, a: dict, b: dict, records: set, **extra) -> dict:
    same, parts = meet(a["key"], b["key"])
    return {"kind": kind, "stepping": n, "a": {"construction": a["construction"], "key": a["key"]},
            "b": {"construction": b["construction"], "key": b["key"]}, **extra,
            "same_through": same, "parts_at": parts, "b_is_a_record": b["key"] in records}


def make(K, records_path: Path) -> list:
    recs = [json.loads(line) for line in records_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    keys = {r["key"] for r in recs}
    rows = []
    for r in recs:
        n = int(r["key"].split("-")[0].split(".")[1])
        a = {"construction": r["construction"], "key": r["key"]}
        F = K.features_of(r["construction"])
        forms = r["grain_strings"]["structure"].split(" | ", 1)[1].split(" : ")[0].split(", ")
        if len(F) >= 2:
            seen = set()
            for i in range(len(F)):
                b = K.key(F[:i] + F[i + 1:], n)
                if b["key"] in seen:            # two like features: removing either gives one construction
                    continue
                seen.add(b["key"])
                rows.append(pair_row("one feature removed", n, a, b, keys,
                                     removed={"feature": i, "form": K.feature_form(F[i])}))
        if (r.get("produces") or {}).get("handedness"):
            z = float(K.parse(r["construction"])["z"])              # features_of rebuilds at unit size
            b = K.key(K.similar(F, s=z, flip=True), n, unit_size=False)  # at the record's own size
            rows.append(pair_row("mirror image", n, a, b, keys))
        r["_forms"] = tuple(sorted(forms))
    by_forms = collections.defaultdict(list)
    for r in recs:
        by_forms[(r["key"].split("-")[0], r["_forms"])].append(r)
    for (_, forms), group in sorted(by_forms.items()):
        if len(forms) < 2:
            continue
        for x, y in itertools.combinations(sorted(group, key=lambda r: r["key"]), 2):
            cx, cy = codes(x["grain_strings"]["structure"]), codes(y["grain_strings"]["structure"])
            if sum((cx - cy).values()) == 1 and sum((cy - cx).values()) == 1:
                n = int(x["key"].split("-")[0].split(".")[1])
                rows.append(pair_row("another standing", n, {"construction": x["construction"], "key": x["key"]},
                                     {"construction": y["construction"], "key": y["key"]}, keys))
    return rows


def check(K, rows: list) -> dict:
    cache, bad = {}, []

    def key(c):
        if c not in cache:
            cache[c] = K.key_of_string(c)["key"]
        return cache[c]

    by_kind = collections.Counter()
    shared = collections.Counter()
    for i, row in enumerate(rows, 1):
        by_kind[row["kind"]] += 1
        shared[(row["kind"], row["same_through"] or "no grain")] += 1
        try:
            ka, kb = key(row["a"]["construction"]), key(row["b"]["construction"])
        except Exception as e:                       # the string no longer reads as a construction
            bad.append(f"row {i}: {type(e).__name__}: {e}"[:200])
            continue
        if ka != row["a"]["key"] or kb != row["b"]["key"]:
            bad.append(f"row {i}: the keys recompute as {ka} and {kb}, and the row says {row['a']['key']} and {row['b']['key']}")
            continue
        if meet(ka, kb) != (row["same_through"], row["parts_at"]):
            bad.append(f"row {i}: the keys meet at {meet(ka, kb)}, and the row says {(row['same_through'], row['parts_at'])}")
    return {"pairs": len(rows), "pairs_as_written": len(rows) - len(bad), "constructions_keyed": len(cache),
            "by_kind": dict(sorted(by_kind.items())),
            "same_through_by_kind": {k: {g: shared[(k, g)] for g in ("no grain",) + GRAINS if shared[(k, g)]}
                                     for k in sorted(by_kind)},
            "did_not_hold": bad[:SHOWN] + ([f"... and {len(bad) - SHOWN} more"] if len(bad) > SHOWN else [])}


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    keyer = PACK / "ul_keys.py"
    if "--keyer" in argv:
        i = argv.index("--keyer")
        keyer = Path(argv[i + 1])
        del argv[i:i + 2]
    try:
        if argv[:1] == ["make"] and len(argv) == 3:
            K = load_keyer(keyer)
            rows = make(K, Path(argv[1]))
            with open(argv[2], "w", encoding="utf-8") as fh:
                for row in rows:
                    fh.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
            out = check(K, rows)
            out["written"] = argv[2]
        elif argv[:1] == ["check"] and len(argv) in (1, 2):
            path = Path(argv[1]) if len(argv) == 2 else HERE / "pairs.jsonl"
            rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
            out = check(load_keyer(keyer), rows)
        else:
            print(__doc__)
            return 2
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as e:
        print(json.dumps({"error": f"{type(e).__name__}: {e}"}))
        return 2
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if out["pairs_as_written"] == out["pairs"] else 1


if __name__ == "__main__":
    sys.exit(main())
