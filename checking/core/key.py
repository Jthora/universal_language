#!/usr/bin/env python3
"""How a Universal Language key is computed and read, with the Python standard library alone.

    python3 -I core/key.py records FILE         every record's key again from its six grain strings
    python3 -I core/key.py grains FILE          one key from a JSON object {"stepping", "grain_strings"}
    python3 -I core/key.py read KEY             a key's header and blocks, each named by its grain
    python3 -I core/key.py concept 'TEXT'       the concept key of a definition text

A key (scheme 1, KEYS.md in this folder) is a header `1.<stepping>` and six blocks, one for each grain
of sameness from coarse to fine: connectivity, structure, scale, mirror, turn, exact. Each block is the
first digits of SHA-256 over the grain's name and the record's grain string for it, written in the 16
key digits 256789CDJKLNPTVX, which cannot spell words. Two copies that hold the same grain strings
compute the same key anywhere; nothing is registered. A concept key is the same hash over a definition
text in canonical form (NFKC, case folded, spaces made single, trailing marks taken off).

FILE is a JSON object (one record) or JSON lines (one record a line). `records` recomputes each key
that carries its six grain strings, and checks each category_path prefix against the key's leading
blocks. It prints one JSON object. Exit 0 when every key recomputes, 1 when one does not, 2 when an
argument or a file cannot be read. It reads the file it is given, writes only to standard output, and
opens no network connection.
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import hashlib  # noqa: E402
import json  # noqa: E402
import re  # noqa: E402
import unicodedata  # noqa: E402

SCHEME = 1
DIGITS = "256789CDJKLNPTVX"
GRAINS = (("connectivity", 6), ("structure", 6), ("scale", 8), ("mirror", 4), ("turn", 4), ("exact", 6))
MEANS = {
    "connectivity": "the same connectivity (what touches what)",
    "structure": "the same structure (which features, how they stand)",
    "scale": "the same up to scale",
    "mirror": "the same up to mirroring",
    "turn": "the same up to turning",
    "exact": "exactly the same settings",
}
_HEX = str.maketrans("0123456789abcdef", DIGITS)
_KEY = re.compile(r"^(\d+)\.(\d+)-([0-9A-Z]+(?:-[0-9A-Z]+)*)$")
SHOWN = 12


def block(grain: str, text: str, length: int) -> str:
    return hashlib.sha256(f"{grain}\n{text}".encode("utf-8")).hexdigest()[:length].translate(_HEX)


def key_from_grain_strings(grain_strings: dict, stepping: int) -> str:
    return "-".join([f"{SCHEME}.{stepping}"] + [block(g, grain_strings[g], n) for g, n in GRAINS])


def canonical_definition(text: str) -> str:
    t = unicodedata.normalize("NFKC", text).casefold()
    return re.sub(r"\s+", " ", t).strip().rstrip(" .;:")


def concept_key(text: str) -> str:
    h = hashlib.sha256(f"concept\n{canonical_definition(text)}".encode("utf-8")).hexdigest()
    return f"{SCHEME}.0-{h[:8].translate(_HEX)}-{h[8:16].translate(_HEX)}"


def read_key(key: str) -> dict:
    m = _KEY.match(key or "")
    if not m:
        raise ValueError(f"{key!r} is not written as a key: 1.<stepping>- then blocks of key digits")
    scheme, stepping, blocks = int(m.group(1)), int(m.group(2)), m.group(3).split("-")
    if stepping == 0:
        return {"key": key, "scheme": scheme, "concept": True, "blocks": blocks}
    if len(blocks) != len(GRAINS):
        raise ValueError(f"{key}: {len(blocks)} blocks, and a symbol key has six")
    out, prefix = [], f"{scheme}.{stepping}"
    for (g, n), b in zip(GRAINS, blocks):
        prefix += "-" + b
        out.append({"grain": g, "block": b, "digits": n, "prefix": prefix, "a shared prefix means": MEANS[g]})
    return {"key": key, "scheme": scheme, "stepping": stepping, "blocks": out}


def stepping_of(rec: dict):
    m = _KEY.match(rec.get("key") or "")
    if m:
        return int(m.group(2))
    s = (rec.get("settings") or {}).get("stepping")
    return int(s) if isinstance(s, int) else None


def check_record(rec: dict) -> list:
    """Where one record's strings and its key part, as words; an empty list when its key recomputes."""
    key, G = rec.get("key"), rec.get("grain_strings")
    try:
        read_key(key)
    except ValueError as e:
        return [str(e)]
    if not (isinstance(G, dict) and all(isinstance(G.get(g), str) for g, _ in GRAINS)):
        return ["the record does not carry its six grain strings"]
    want = key_from_grain_strings(G, stepping_of(rec))
    bad = []
    if want != key:
        parts = [g for (g, _), a, b in zip(GRAINS, want.split("-")[1:], key.split("-")[1:]) if a != b]
        bad.append(f"its grain strings give {want}; the blocks that differ are {', '.join(parts)}")
    blocks = key.split("-")[1:]
    for i, p in enumerate(rec.get("category_path") or []):
        expect = f"{SCHEME}.{stepping_of(rec)}-" + "-".join(blocks[:i + 1])
        if isinstance(p, dict) and p.get("prefix") != expect:
            bad.append(f"category_path at {p.get('grain')} is {p.get('prefix')}, and the key's prefix is {expect}")
    return bad


def load(path: str) -> list:
    text = open(path, encoding="utf-8").read()
    try:
        doc = json.loads(text)
        return doc if isinstance(doc, list) else [doc]
    except json.JSONDecodeError:
        return [json.loads(line) for line in text.splitlines() if line.strip()]


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2 or argv[0] not in ("records", "grains", "read", "concept"):
        print(__doc__)
        return 2
    cmd, arg = argv
    try:
        if cmd == "concept":
            out = {"definition": arg, "canonical": canonical_definition(arg), "key": concept_key(arg)}
        elif cmd == "read":
            out = read_key(arg)
        elif cmd == "grains":
            doc = load(arg)[0]
            out = {"stepping": doc["stepping"], "key": key_from_grain_strings(doc["grain_strings"], int(doc["stepping"]))}
        else:
            recs = load(arg)
            keyed = [r for r in recs if isinstance(r, dict) and isinstance(r.get("grain_strings"), dict)]
            bad, parted = [], 0
            for i, r in enumerate(keyed, 1):
                found = check_record(r)
                parted += bool(found)
                bad += [f"record {i} ({r.get('key')}): {b}" for b in found]
            concepts = [r for r in recs if isinstance(r, dict) and isinstance(r.get("definition"), str)
                        and str(r.get("key", "")).startswith(f"{SCHEME}.0-")]
            for r in concepts:
                if concept_key(r["definition"]) != r["key"]:
                    bad.append(f"concept {r['key']}: its text gives {concept_key(r['definition'])}")
            out = {"file": arg.replace("\\", "/").rsplit("/", 1)[-1], "records_read": len(recs),
                   "records_with_grain_strings": len(keyed),
                   "keys_recomputed": len(keyed) - parted,
                   "blocks_recomputed": 6 * len(keyed), "concept_keys": len(concepts),
                   "concept_keys_recomputed": sum(concept_key(r["definition"]) == r["key"] for r in concepts),
                   "computed_by": "SHA-256 alone (core/key.py)",
                   "did_not_hold": bad[:SHOWN] + ([f"... and {len(bad) - SHOWN} more"] if len(bad) > SHOWN else [])}
            print(json.dumps(out, indent=1, ensure_ascii=False))
            return 1 if bad else 0
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as e:
        print(json.dumps({"error": f"{type(e).__name__}: {e}"}))
        return 2
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
