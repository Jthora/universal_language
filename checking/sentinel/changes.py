#!/usr/bin/env python3
"""Changes caught by recomputing: every key and construction string of a records file keyed again, then
changed on purpose, with the changes that must pass beside the ones that must be caught.

    python3 -I sentinel/changes.py RECORDS [--only SECTIONS] [--deltas 0.25,0.45,0.55,1]
                                           [--features-at-most N] [--keyer K]

RECORDS is JSON lines whose rows carry a key with its construction string and six grain strings (a
fluency bundle's records.jsonl, or the conformance set eval/conformance/keys.jsonl). Rows without
them are passed over. The sections, in order (--only takes a comma list of their names):

  recompute   each key from its six grain strings with SHA-256 alone, and from its construction
              string with the keyer (ul_keys.py in this folder, numpy; or --keyer PATH)
  digits      every digit of every key changed to each of the other fifteen key digits, and to one
              character outside them: each must stop matching what its grain strings give
  characters  every character of every construction string changed once (a digit to its neighbours
              up and down, a character from a to z to the next one, any other character to one fixed
              other) and keyed again: caught by reading (no longer a construction string), by the
              header (another stepping or scheme), or by the key (a block's digits change); or
              returned (stepping or the canonical reading gives the same construction back, so the
              key holds). A changed string that is itself canonical and keeps the key would be a
              miss
  drift       each continuous setting a string writes moved by each delta, in steps, up and down; a
              setting moved by under half a step returns to its construction when it is stepped, and
              one moved past half a step moves (ONTOLOGY.md, Nearness). The prediction is made from
              the written value's own offset from its grid point, and every case where the key does
              not do what rounding the one setting predicts is named and counted by setting. Drift is
              a measurement, kept as data: contact is read at a tolerance, a setting can leave its
              range, and a setting a turn or mirror leaves unchanged carries nothing
  written     the rows that keep a hand-written form beside their canonical string: each written form
              must give the row's key (a harmless rewriting must pass)
  swapped     each row's structure grain string swapped for another row's with the same connectivity
              string, and every block recomputed to match, as a forger would: the blocks check
              passes such a row by its making, and rebuilding the construction must catch it

--features-at-most N keeps the characters and drift sections to the rows of at most N features (the
others key every changed string again, and a construction of many like features takes the keyer
longest); the other sections read every row. The output names the rows each section read.

The method is that of tools/ul_integrity.py and the receiving check in the ul_agent repository. Each
count is a count of changes over the rows read, at the stepping each row names. Prints one JSON
object; exit 0 when every planted change was caught and every change that must pass passed, 1 when
not, 2 when an argument or a file cannot be read. It reads RECORDS and the keyer, writes only to
standard output, and opens no network connection.
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import collections  # noqa: E402
import hashlib  # noqa: E402
import importlib.util  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import re  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
PACK = HERE.parent
DIGITS = "256789CDJKLNPTVX"
GRAINS = (("connectivity", 6), ("structure", 6), ("scale", 8), ("mirror", 4), ("turn", 4), ("exact", 6))
NAMES = tuple(g for g, _ in GRAINS)
_HEX = str.maketrans("0123456789abcdef", DIGITS)
SECTIONS = ("recompute", "digits", "characters", "drift", "written", "swapped")
RATIO = ("along", "across", "size", "rise", "roundness", "ratio", "slant", "turns", "weight", "z", "tail")
ANGLE = ("opening", "turn", "t", "bend")
_NUM = r"-?\d+(?:\.\d+)?|-?\.\d+"
_SET = re.compile(r"(?P<name>[a-z]+)=(?P<v>" + _NUM + r")")
_OTHER = {"(": "[", ")": "]", "|": "!", "+": "-", "-": "+", ".": ",", ",": ".", "=": ":", "@": "#",
          "^": "~", "*": "/", " ": "_"}
SHOWN = 12


def load_keyer(path: Path):
    spec = importlib.util.spec_from_file_location("ul_keys_pack", str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def block(grain: str, text: str, n: int) -> str:
    return hashlib.sha256(f"{grain}\n{text}".encode("utf-8")).hexdigest()[:n].translate(_HEX)


def key_from(G: dict, stepping: int) -> str:
    return "-".join([f"1.{stepping}"] + [block(g, G[g], n) for g, n in GRAINS])


def stepping_of(key: str) -> int:
    return int(key.split("-")[0].split(".")[1])


def meet(a: str, b: str):
    pa, pb = a.split("-"), b.split("-")
    if pa[0] != pb[0]:
        return None
    d = 0
    for x, y in zip(pa[1:], pb[1:]):
        if x != y:
            break
        d += 1
    return NAMES[d - 1] if d else None


def shown(items: list) -> list:
    return items[:SHOWN] + ([f"... and {len(items) - SHOWN} more"] if len(items) > SHOWN else [])


# ── the settings a string writes (tools/ul_integrity.py, slots) ───────────────────────────────────

def slots(construction: str) -> list:
    out = []
    bar = construction.index("|")
    for m in re.finditer(r"(?<=\s)(?P<name>[zt])(?P<v>" + _NUM + r")(?=\s|$)", construction[:bar]):
        out.append({"name": m["name"], "start": m.start("v"), "end": m.end("v"), "value": float(m["v"]),
                    "unit": "ratio" if m["name"] == "z" else "angle"})
    pos = bar + 1
    while construction[pos] == " ":
        pos += 1
    off = pos
    for tok in construction[pos:].split(" + "):
        lp, rp = tok.index("("), tok.index(")")
        kind = tok[:lp].split(".")[0]
        for m in _SET.finditer(tok[lp + 1:rp]):
            if m["name"] in RATIO or m["name"] in ANGLE:
                a = off + lp + 1 + m.start("v")
                out.append({"name": m["name"], "start": a, "end": a + len(m["v"]), "value": float(m["v"]),
                            "unit": "angle" if m["name"] in ANGLE else "ratio"})
        rest, base = tok[rp + 1:], off + rp + 1
        m = re.match(r"@(?P<a>" + _NUM + r"),(?P<b>" + _NUM + r")", rest)
        if m:
            for nm, g in (("along", "a"), ("across", "b")):
                out.append({"name": nm, "start": base + m.start(g), "end": base + m.end(g),
                            "value": float(m[g]), "unit": "ratio"})
        m = re.search(r"\^(?P<v>" + _NUM + r")", rest)
        if m:
            out.append({"name": "turn", "start": base + m.start("v"), "end": base + m.end("v"),
                        "value": float(m["v"]), "unit": "angle",
                        "period": 180.0 if kind in ("seg", "ell", "wave") else 360.0})
        m = re.search(r"\*(?P<v>" + _NUM + r")$", rest)
        if m:
            out.append({"name": "size", "start": base + m.start("v"), "end": base + m.end("v"),
                        "value": float(m["v"]), "unit": "ratio"})
        off += len(tok) + 3
    return sorted(out, key=lambda s: s["start"])


def step_of(unit: str, n: int) -> float:
    return 1.0 / n if unit == "ratio" else 90.0 / n


def write_value(v: float) -> str:
    s = f"{v:.9f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "", "-") else s


def rounding_returns(value: float, moved: str, unit: str, n: int) -> bool:
    st = step_of(unit, n)
    g0 = math.floor(value / st + 0.5)
    x = float(moved) / st - g0
    if unit == "angle":
        x = (x + 180.0 / st) % (360.0 / st) - 180.0 / st
    return -0.5 <= x < 0.5


def substitutions(ch: str) -> list:
    if ch.isdigit():
        d = int(ch)
        return [str((d + 1) % 10), str((d + 9) % 10)]
    if "a" <= ch <= "z":
        return [chr((ord(ch) - 97 + 1) % 26 + 97)]
    return [_OTHER.get(ch, "?")]


# ── the sections ──────────────────────────────────────────────────────────────────────────────────

class Keyed:
    def __init__(self, K):
        self.K, self.cache, self.calls = K, {}, 0

    def __call__(self, s: str):
        if s not in self.cache:
            self.calls += 1
            try:
                self.cache[s] = self.K.key_of_string(s)
            except Exception as e:                       # the string no longer reads as a construction
                self.cache[s] = e
        return self.cache[s]


def s_recompute(rows, keyed) -> dict:
    blocks_bad, rebuild_bad = [], []
    for i, r in rows:
        n = stepping_of(r["key"])
        if key_from(r["grain_strings"], n) != r["key"]:
            blocks_bad.append(f"line {i}: {r['key']} is not what its grain strings give")
        k = keyed(r["construction"])
        if isinstance(k, Exception) or k["key"] != r["key"] or k["grain_strings"] != r["grain_strings"]:
            rebuild_bad.append(f"line {i}: {r['key']}: rebuilding its construction gives "
                               f"{k if isinstance(k, Exception) else k['key']}")
    return {"rows": len(rows), "from_grain_strings": len(rows) - len(blocks_bad),
            "from_construction": len(rows) - len(rebuild_bad),
            "held": not blocks_bad and not rebuild_bad, "did_not_hold": shown(blocks_bad + rebuild_bad)}


def s_digits(rows) -> dict:
    changes = caught = outside = outside_caught = 0
    missed = []
    for i, r in rows:
        want = key_from(r["grain_strings"], stepping_of(r["key"]))
        head, rest = r["key"].split("-", 1)
        for j, ch in enumerate(rest):
            if ch == "-":
                continue
            for d in DIGITS:
                if d == ch:
                    continue
                changes += 1
                bad = head + "-" + rest[:j] + d + rest[j + 1:]
                if bad != want:
                    caught += 1
                else:
                    missed.append(f"line {i}: {bad}")
            outside += 1
            bad = head + "-" + rest[:j] + "O" + rest[j + 1:]           # O is not a key digit
            outside_caught += (bad != want and any(c not in DIGITS + "-" for c in bad.split("-", 1)[1]))
    return {"changes": changes, "caught": caught, "outside_the_digits": outside,
            "outside_caught": outside_caught, "held": caught == changes and outside_caught == outside,
            "did_not_hold": shown(missed)}


def s_characters(rows, keyed) -> dict:
    out = collections.Counter()
    missed = []
    finest = collections.Counter()
    for i, r in rows:
        S, base = r["construction"], r["key"]
        for j, ch in enumerate(S):
            for sub in substitutions(ch):
                bad = S[:j] + sub + S[j + 1:]
                k = keyed(bad)
                if isinstance(k, Exception):
                    out["caught by reading"] += 1
                elif k["key"].split("-")[0] != base.split("-")[0]:
                    out["caught by the header"] += 1
                elif k["key"] != base:
                    out["caught by the key"] += 1
                    finest[meet(k["key"], base) or "no grain"] += 1
                elif k["construction"] != bad:
                    out["returned: not canonical, and reading it gives the same construction"] += 1
                else:
                    out["missed"] += 1
                    missed.append(f"line {i}: {bad!r} is canonical and keeps {base}")
    total = sum(out.values())
    return {"changes": total, **dict(sorted(out.items())), "caught_by_the_key_same_through": dict(finest),
            "held": out["missed"] == 0, "did_not_hold": shown(missed)}


def s_drift(rows, keyed, deltas) -> dict:
    """A measurement, kept as data: where stepping does not do what rounding the one setting predicts,
    the row is named and counted by setting. Contact is read at a tolerance, a setting may leave its
    range (a size below zero), and a turn or mirror that leaves a construction unchanged makes some
    settings carry nothing, so these rows have reasons in the definitions; none of them is a change
    that went unseen, since every moved string is keyed again."""
    out = collections.Counter()
    by_setting = collections.Counter()
    off = []
    for i, r in rows:
        S, base, n = r["construction"], r["key"], stepping_of(r["key"])
        for s in slots(S):
            st = step_of(s["unit"], n)
            for d in deltas:
                for sign in (1, -1):
                    mv = write_value(s["value"] + sign * d * st)
                    moved = S[:s["start"]] + mv + S[s["end"]:]
                    predicted = rounding_returns(s["value"], mv, s["unit"], n)
                    k = keyed(moved)
                    if isinstance(k, Exception):
                        outcome = "unreadable"
                    else:
                        outcome = "returns" if k["key"] == base else "moves"
                    out[f"under half a step, {outcome}" if predicted else f"past half a step, {outcome}"] += 1
                    if predicted != (outcome == "returns"):
                        by_setting[f"{s['name']}: predicted {'return' if predicted else 'move'}, {outcome}"] += 1
                        off.append(f"line {i}: {s['name']} moved {sign * d:+} steps to {mv}: predicted "
                                   f"{'return' if predicted else 'move'}, and it {outcome}")
    total = sum(out.values())
    return {"moves": total, "deltas_in_steps": list(deltas), **dict(sorted(out.items())),
            "as_rounding_predicts": total - len(off), "other_than_rounding_predicts": len(off),
            "other_than_rounding_predicts_by_setting": dict(sorted(by_setting.items())),
            "held": None, "rows_other_than_predicted": shown(off)}


def s_written(rows, keyed) -> dict:
    with_w = [(i, r) for i, r in rows if isinstance(r.get("written"), str)]
    bad = []
    for i, r in with_w:
        k = keyed(r["written"])
        if isinstance(k, Exception) or k["key"] != r["key"]:
            bad.append(f"line {i}: {r['written']!r} does not give {r['key']}")
    return {"written_forms": len(with_w), "same_key": len(with_w) - len(bad), "held": not bad,
            "did_not_hold": shown(bad)}


def s_swapped(rows, keyed) -> dict:
    by_conn = collections.defaultdict(list)
    for i, r in rows:
        by_conn[(stepping_of(r["key"]), r["grain_strings"]["connectivity"])].append((i, r))
    forged = blocks_pass = rebuild_caught = 0
    missed = []
    for _, group in sorted(by_conn.items()):
        for i, r in group:
            other = next((o for _, o in group if o["grain_strings"]["structure"] != r["grain_strings"]["structure"]), None)
            if other is None:
                continue
            G = dict(r["grain_strings"], structure=other["grain_strings"]["structure"])
            fake = key_from(G, stepping_of(r["key"]))
            forged += 1
            blocks_pass += key_from(G, stepping_of(r["key"])) == fake
            k = keyed(r["construction"])
            if not isinstance(k, Exception) and (k["key"] != fake or k["grain_strings"]["structure"] != G["structure"]):
                rebuild_caught += 1
            else:
                missed.append(f"line {i}: rebuilding its construction does not part from the forged row")
    return {"rows": len(rows), "rows_with_a_partner_of_the_same_connectivity": forged,
            "forged_rows_the_blocks_check_passes": blocks_pass, "forged_rows_the_rebuild_catches": rebuild_caught,
            "held": rebuild_caught == forged, "did_not_hold": shown(missed)}


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    opts = {"--keyer": str(PACK / "ul_keys.py"), "--only": ",".join(SECTIONS), "--deltas": "0.25,0.45,0.55,1",
            "--features-at-most": "0"}
    for flag in list(opts):
        if flag in argv:
            i = argv.index(flag)
            opts[flag] = argv[i + 1]
            del argv[i:i + 2]
    if len(argv) != 1:
        print(__doc__)
        return 2
    try:
        only = [s.strip() for s in opts["--only"].split(",") if s.strip()]
        unknown = [s for s in only if s not in SECTIONS]
        if unknown:
            raise ValueError(f"no section named {', '.join(unknown)}; the sections are {', '.join(SECTIONS)}")
        deltas = tuple(float(x) for x in opts["--deltas"].split(","))
        rows = []
        for i, line in enumerate(open(argv[0], encoding="utf-8"), 1):
            if line.strip():
                r = json.loads(line)
                if isinstance(r.get("construction"), str) and isinstance(r.get("grain_strings"), dict) \
                        and str(r.get("key", "")).startswith("1.") and not r["key"].startswith("1.0-"):
                    rows.append((i, r))
        keyed = Keyed(load_keyer(Path(opts["--keyer"]))) if set(only) - {"digits"} else None
    except (OSError, ValueError, json.JSONDecodeError) as e:
        print(json.dumps({"error": f"{type(e).__name__}: {e}"}))
        return 2
    most = int(opts["--features-at-most"])
    few = [(i, r) for i, r in rows if not most or r["construction"].count(" + ") + 1 <= most]
    steppings = collections.Counter(stepping_of(r["key"]) for _, r in rows)
    out = {"file": argv[0].replace("\\", "/").rsplit("/", 1)[-1], "rows": len(rows),
           "rows_by_stepping": {str(k): v for k, v in sorted(steppings.items())},
           "rows_the_characters_and_drift_sections_read": len(few),
           "features_at_most": most or None}
    run = {"recompute": lambda: s_recompute(rows, keyed), "digits": lambda: s_digits(rows),
           "characters": lambda: s_characters(few, keyed), "drift": lambda: s_drift(few, keyed, deltas),
           "written": lambda: s_written(rows, keyed), "swapped": lambda: s_swapped(rows, keyed)}
    for name in SECTIONS:
        if name in only:
            t0 = time.time()
            out[name] = run[name]()
            out[name]["seconds"] = round(time.time() - t0, 1)
    if keyed is not None:
        out["constructions_keyed"] = keyed.calls
    out["held"] = all(out[s]["held"] is not False for s in SECTIONS if s in out)
    out["held_means"] = ("every planted change was caught and every change that must pass passed; drift is "
                         "a measurement, kept as data")
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if out["held"] else 1


if __name__ == "__main__":
    sys.exit(main())
