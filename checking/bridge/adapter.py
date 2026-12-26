#!/usr/bin/env python3
"""A keyer on the conformance runner's JSON-lines protocol, as any program in any language would be.

    python3 -I eval/reader-kit/skill/ul-keyer-conformance/scripts/run_conformance.py \
        --command 'python3 -I bridge/adapter.py' --cases eval/reader-kit/conformance/cases.jsonl --out rows.jsonl
    ... --command 'python3 -I bridge/adapter.py --hash-only' ...

It reads one JSON object a line on standard input, {"case", "kind", "input", "stepping"}, and writes
one a line on standard output: {"case", "construction", "key", "grain_strings"} for a string, written
or parts case; {"case", "key"} for a grain_strings or concept case; {"case", "refused": true} for an
input with no construction in it; {"case", "not_offered": true} for a kind it does not compute.

With --hash-only it uses the Python standard library alone and computes what SHA-256 gives: a key
from six grain strings, and a concept key from a definition text (core/key.py). That is the first
step a port to another language takes, and the conformance rows show it apart from the steps it
has not built yet, as "not offered". Without --hash-only it keys constructions with the keyer this
folder carries (ul_keys.py, numpy). Either way a construction, a key and its grain strings are the
exchange form: two programs that share nothing else meet at the key.

It reads standard input and the files of this folder, writes only to standard output, and opens no
network connection.
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import importlib.util  # noqa: E402
import json  # noqa: E402
from pathlib import Path  # noqa: E402

PACK = Path(__file__).resolve().parent.parent


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def answer(H, K, c: dict) -> dict:
    kind, inp = c.get("kind"), c.get("input")
    if kind == "grain_strings":
        return {"key": H.key_from_grain_strings(inp["grain_strings"], int(inp["stepping"]))}
    if kind == "concept":
        return {"key": H.concept_key(inp)}
    if K is None:
        return {"not_offered": True}
    if kind in ("string", "written"):
        k = K.key_of_string(inp)
        return {"construction": k["construction"], "key": k["key"], "grain_strings": k["grain_strings"]}
    if kind == "parts":
        k = K.key(K.from_reading(inp), int(c["stepping"]))
        return {"construction": k["construction"], "key": k["key"]}
    if kind == "refuse":
        try:
            K.key_of_string(inp)
            return {"refused": False}
        except Exception:                   # the keyer refuses an input with no construction in it
            return {"refused": True}
    return {"not_offered": True}


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    H = load("ul_hash_pack", PACK / "core" / "key.py")
    K = None if "--hash-only" in argv else load("ul_keys_pack", PACK / "ul_keys.py")
    for line in sys.stdin:
        if not line.strip():
            continue
        c = json.loads(line)
        try:
            got = answer(H, K, c)
        except Exception as e:              # an answer that could not be computed is written as such
            got = {"error": f"{type(e).__name__}: {e}"[:300]}
        got["case"] = c.get("case")
        sys.stdout.write(json.dumps(got, ensure_ascii=False) + "\n")
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
