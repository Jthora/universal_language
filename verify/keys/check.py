#!/usr/bin/env python3
"""Recompute every key of the fluency bundle, two ways, and print the counts.

1. From each record's six grain strings with SHA-256 alone (the standard-library
   snippet in AGENTS.md): this checks the key against the strings the record
   carries, with nothing installed.
2. From each record's construction string with the shipped keyer,
   `fluency/ul_keys.py` (Python 3.8 or later with numpy): the string is read
   back to its canonical form, its six grain strings are written again, and the
   key is computed from them. This checks that the construction rebuilds its
   key.

Each count is a count of records, at the stepping each record names. Run from the
repository root:

    python3 verify/keys/check.py                       # fluency/records.jsonl
    python3 verify/keys/check.py --records PATH        # another bundle's records
    python3 verify/keys/check.py --json                # the counts as one JSON line

It exits 0 when both counts equal the number of records, and 1 otherwise, naming
the first records that part.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIGITS = "256789CDJKLNPTVX"
BLOCKS = [("connectivity", 6), ("structure", 6), ("scale", 8),
          ("mirror", 4), ("turn", 4), ("exact", 6)]


def block(grain: str, text: str, n: int) -> str:
    h = hashlib.sha256(f"{grain}\n{text}".encode()).hexdigest()[:n]
    return "".join(DIGITS[int(c, 16)] for c in h)


def key_from_grain_strings(r: dict) -> str:
    return f"1.{r['settings']['stepping']}-" + "-".join(
        block(g, r["grain_strings"][g], n) for g, n in BLOCKS)


def load_keyer(path: Path):
    spec = importlib.util.spec_from_file_location("ul_keys", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["ul_keys"] = mod
    spec.loader.exec_module(mod)
    return mod


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--records", default=str(ROOT / "fluency" / "records.jsonl"),
                    help="records file, one JSON record per line (default: fluency/records.jsonl)")
    ap.add_argument("--keyer", default=str(ROOT / "fluency" / "ul_keys.py"),
                    help="the keyer to load (default: fluency/ul_keys.py)")
    ap.add_argument("--json", action="store_true", help="print the counts as one JSON line")
    a = ap.parse_args(argv)

    records = [json.loads(line) for line in open(a.records, encoding="utf-8") if line.strip()]
    K = load_keyer(Path(a.keyer))
    by_strings, by_keyer, parted = 0, 0, []
    steppings = {}
    for r in records:
        n = r["settings"]["stepping"]
        steppings[n] = steppings.get(n, 0) + 1
        if key_from_grain_strings(r) == r["key"]:
            by_strings += 1
        else:
            parted.append((r["key"], "grain strings"))
        try:
            got = K.key_of_string(r["construction"])["key"]
        except Exception as e:  # a string the keyer cannot read is a record that parts
            got = f"error: {e}"
        if got == r["key"]:
            by_keyer += 1
        else:
            parted.append((r["key"], f"keyer gave {got}"))
    out = {
        "records": len(records),
        "records_by_stepping": {str(k): v for k, v in sorted(steppings.items())},
        "recomputed_from_grain_strings": by_strings,
        "recomputed_from_construction_with_keyer": by_keyer,
        "records_file": a.records,
    }
    if a.json:
        print(json.dumps(out, sort_keys=True))
    else:
        steps = ", ".join(f"{v} at stepping {k}" for k, v in out["records_by_stepping"].items())
        print(f"records: {len(records)} ({steps})")
        print(f"keys recomputed from the six grain strings, SHA-256 alone: {by_strings} of {len(records)}")
        print(f"keys recomputed from the construction string with fluency/ul_keys.py: {by_keyer} of {len(records)}")
        for k, why in parted[:10]:
            print(f"  parts: {k}  ({why})")
    return 0 if by_strings == by_keyer == len(records) else 1


if __name__ == "__main__":
    sys.exit(main())
