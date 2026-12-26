#!/usr/bin/env python3
"""Compare two Universal Language constructions by the key blocks they share, and see what a turn, a
mirror or a change of scale leaves unchanged.

    python3 -I semantic/compare.py compare A B          the finest grain two constructions share
    python3 -I semantic/compare.py turn A DEGREES       A beside A turned on the page
    python3 -I semantic/compare.py mirror A             A beside its mirror image
    python3 -I semantic/compare.py scale A FACTOR       A beside A at another size
    python3 -I semantic/compare.py examples [FILE]      every example in semantic/examples.json, again

A and B are each a construction string ("v1 n24 z1 t0 | seg() + seg()@0.5,0^90*1") or parts in the
reading form as a JSON list ('[{"kind": "seg", "p": [0, 1, 0, -1]}]'; ul_keys.py's own help gives the
parts). Both are keyed by the keyer this folder carries, ul_keys.py (Python 3.8 or later with numpy),
or by --keyer PATH. A written string is read back to its canonical form first, so two ways of writing
one construction give one key.

Two keys under one header meet at the finest grain whose block they share, reading from the first
block: connectivity, structure, scale, mirror, turn, exact. `same_through` names that grain and
`parts_at` the first block that differs. A turned copy keeps the first five blocks, a mirror image of a
construction with handedness the first four, and a copy at another size the first three, at the
stepping the strings carry (the steps of KEYS.md: a ratio to 1/n of the host's reach and an angle to
90/n degrees).

Prints one JSON object. Exit 0 when the comparison ran (and, for `examples`, when every example gives
what the file says), 1 when an example differs, 2 when an argument cannot be read. It writes only to
standard output and opens no network connection.
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import importlib.util  # noqa: E402
import json  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
PACK = HERE.parent
GRAINS = ("connectivity", "structure", "scale", "mirror", "turn", "exact")


def load_keyer(path: Path):
    spec = importlib.util.spec_from_file_location("ul_keys_pack", str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def keyed(K, given: str) -> dict:
    """{written, construction, key, grain_strings} for a construction string or parts."""
    text = given.strip()
    if text.startswith("["):
        r = K.key(K.read_parts(text), K.STEPPING)
    else:
        r = K.key_of_string(text)
    return {"written": given, "construction": r["construction"], "key": r["key"],
            "grain_strings": r["grain_strings"]}


def meet(a: dict, b: dict) -> dict:
    ha, *ba = a["key"].split("-")
    hb, *bb = b["key"].split("-")
    shared = 0
    if ha == hb:
        for x, y in zip(ba, bb):
            if x != y:
                break
            shared += 1
    return {"same_through": GRAINS[shared - 1] if shared else None,
            "parts_at": GRAINS[shared] if shared < len(GRAINS) else None,
            "same_header": ha == hb,
            "grain_strings_differ": [g for g in GRAINS if a["grain_strings"].get(g) != b["grain_strings"].get(g)]}


def compare(K, a: str, b: str) -> dict:
    A, B = keyed(K, a), keyed(K, b)
    return {"a": {k: A[k] for k in ("written", "construction", "key")},
            "b": {k: B[k] for k in ("written", "construction", "key")}, **meet(A, B)}


def copy_of(K, a: str, op: str, amount=None) -> str:
    A = keyed(K, a)
    F = K.features_of(A["construction"])                       # rebuilt at unit size
    n = int(A["key"].split("-")[0].split(".")[1])
    z = float(K.parse(A["construction"])["z"])                 # the size the string writes
    if op == "turn":
        G = K.similar(F, s=z, rot=float(amount))
    elif op == "mirror":
        G = K.similar(F, s=z, flip=True)
    else:
        G = K.similar(F, s=z * float(amount))
    return K.construction_string(G, n, unit_size=False)         # the copy keeps its size on the page


def run_examples(K, path: Path) -> dict:
    doc = json.loads(path.read_text(encoding="utf-8"))
    rows, differ = [], 0
    for ex in doc["examples"]:
        if ex["op"] == "compare":
            got = compare(K, ex["a"], ex["b"])
        else:
            b = copy_of(K, ex["a"], ex["op"], ex.get("amount"))
            got = compare(K, ex["a"], b)
        want = ex["expect"]
        same = all(got.get(k) == v if k not in ("a_key", "b_key") else
                   got[k[0]]["key"] == v for k, v in want.items())
        differ += not same
        rows.append({"example": ex["id"], "op": ex["op"], "gives": "what the file says" if same else "other than the file says",
                     "same_through": got["same_through"], "parts_at": got["parts_at"],
                     **({} if same else {"got": got, "file_says": want})})
    return {"examples": len(rows), "as_the_file_says": len(rows) - differ, "rows": rows}


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    keyer = PACK / "ul_keys.py"
    if "--keyer" in argv:
        i = argv.index("--keyer")
        keyer = Path(argv[i + 1])
        del argv[i:i + 2]
    need = {"compare": 3, "turn": 3, "mirror": 2, "scale": 3, "examples": (1, 2)}
    if not argv or argv[0] not in need or len(argv) not in (need[argv[0]] if isinstance(need[argv[0]], tuple)
                                                            else (need[argv[0]],)):
        print(__doc__)
        return 2
    try:
        K = load_keyer(keyer)
        cmd = argv[0]
        if cmd == "examples":
            out = run_examples(K, Path(argv[1]) if len(argv) > 1 else HERE / "examples.json")
            print(json.dumps(out, indent=1, ensure_ascii=False))
            return 0 if out["as_the_file_says"] == out["examples"] else 1
        if cmd == "compare":
            out = compare(K, argv[1], argv[2])
        else:
            b = copy_of(K, argv[1], cmd, argv[2] if len(argv) > 2 else None)
            out = {"operation": cmd if cmd == "mirror" else f"{cmd} {argv[2]}", **compare(K, argv[1], b)}
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as e:
        print(json.dumps({"error": f"{type(e).__name__}: {e}"}))
        return 2
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
