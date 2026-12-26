#!/usr/bin/env python3
"""Score a reader's answers to the Universal Language reader kit, grain by grain, beside a permutation null.

A reader is anything that reads a drawing or a question and writes an answer:
a construction string, a key, how the features stand, what the construction
produces. Every answer here is recomputed, never taken at its word. A
construction string is keyed again with the kit's portable keyer
(`ul_keys_portable.py`, beside this file, numpy only), at the case's
stepping. A key is compared block by block. The first block that differs
names the grain at which the reader's construction and the drawn one part,
so every row is a count through each grain: connectivity, structure, scale,
mirror, turn, exact.

This file itself uses the Python standard library alone. Only rows that
carry a construction string reach the portable keyer; with no numpy on the
machine, those rows are counted as not recomputed and the keys written
beside them are scored as written.

    python3 score.py score KIT ANSWERS.jsonl [--set public] [--reveal HELD-ANSWERS.jsonl] [--json OUT]
    python3 score.py agree KIT A.jsonl B.jsonl [--set public] [--json OUT]
    python3 score.py draw --seed SEED [--count 12] [--features 2,3]       fresh constructions for an exchange
    python3 score.py exchange --seed SEED RECEIVED.jsonl [--count 12] [--features 2,3] [--json OUT]
    python3 score.py conformance ROWS.jsonl [ROWS2.jsonl ...] [--json OUT]
    python3 score.py verify KIT
    python3 score.py reveal KIT HELD-ANSWERS.jsonl

KIT is the kit's folder. ANSWERS.jsonl holds one JSON object a line:

    {"reader": {"name": "...", "used_hint": false}}                       optional first line
    {"case": "pub-0007", "construction": "v1 n24 z1 t0 | ...", "key": "1.24-...",
     "candidates": ["1.24-...", ...], "produces": {...}, "abstain": false}
    {"case": "pub-q003", "key": "1.12-..."}                                    a question: key or prefix
    {"case": "pub-q004", "grain": "scale", "shared_prefix": "1.24-..."}        parting_grain
    {"case": "pub-q005", "count": 7}                                           family_count

SCORING.md, beside this file, is the scoring rule, written before any answer
was collected; its SHA-256 and this file's are printed with every result.
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import importlib.util
import itertools
import json
import math
import random
import sys

sys.dont_write_bytecode = True   # nothing is written beside the files this loads
from collections import Counter
from pathlib import Path

FORMAT = "ul-reader-kit-score/1"
GRAINS = ("connectivity", "structure", "scale", "mirror", "turn", "exact")
BLOCKS = (6, 6, 8, 4, 4, 6)
DIGITS = "256789CDJKLNPTVX"
PRODUCED = ("closed", "regions", "pieces", "ends", "corners", "crossings", "lobes", "turn_order", "mirror_axes",
            "ends_differ", "handedness")
STEPPINGS = (6, 12, 24, 48)
NULL_PERMUTATIONS = 1000
NULL_SEED = "ul-reader-kit null"
COMMIT_HEAD = "ul-reader-kit/1 held answer"
HERE = Path(__file__).resolve().parent


# ── keys ─────────────────────────────────────────────────────────────────────

def split(key: str) -> tuple:
    head, *blocks = (key or "").split("-")
    return head, blocks


def through(a, b):
    """The finest grain through which two keys (or prefixes) agree, or None.
    Keys of two steppings, or of two schemes, agree through no grain."""
    if not a or not b:
        return None
    ha, ba = split(a)
    hb, bb = split(b)
    if ha != hb:
        return None
    n = 0
    for x, y in zip(ba, bb):
        if x != y:
            break
        n += 1
    return GRAINS[n - 1] if n else None


def depth(grain) -> int:
    """How many blocks a grain reaches: 0 for None, 6 for exact."""
    return 0 if grain is None else GRAINS.index(grain) + 1


def prefix(key: str, grain: str) -> str:
    head, blocks = split(key)
    return "-".join([head] + blocks[:depth(grain)])


def well_formed(key) -> bool:
    if not isinstance(key, str):
        return False
    head, blocks = split(key)
    if not head.startswith("1.") or not head[2:].isdigit() or not 1 <= len(blocks) <= 6:
        return False
    return all(len(b) == BLOCKS[i] and all(ch in DIGITS for ch in b) for i, b in enumerate(blocks))


# ── the portable keyer, loaded only when a row writes a construction string ──

class Keyer:
    """ul_keys_portable.py, loaded on first use. `why` holds the reason when it
    cannot be loaded (most often: numpy is not on this machine)."""

    def __init__(self, path=None):
        self.path = Path(path) if path else HERE / "ul_keys_portable.py"
        self.mod = None
        self.why = None
        self.tried = False
        self.cache = {}

    def load(self):
        if not self.tried:
            self.tried = True
            try:
                spec = importlib.util.spec_from_file_location("ul_keys_portable", str(self.path))
                mod = importlib.util.module_from_spec(spec)
                sys.modules["ul_keys_portable"] = mod
                spec.loader.exec_module(mod)
                self.mod = mod
            except Exception as e:          # no numpy, or no keyer file: rows say so
                self.why = f"{type(e).__name__}: {e}"
        return self.mod

    def sha256(self):
        return sha256_file(self.path) if self.path.is_file() else None

    def key_at(self, construction: str, n: int) -> dict:
        """{key, construction, structure} of a construction string keyed at stepping n,
        or {error}. A string written at another stepping is rebuilt and written at n."""
        memo = (construction, n)
        if memo in self.cache:
            return self.cache[memo]
        K = self.load()
        if K is None:
            out = {"error": f"not recomputed: the portable keyer did not load ({self.why})"}
        else:
            try:
                k = K.key_of_string(construction)
                if k["stepping"] != n:
                    k = K.key(K.features_of(k["construction"]), n)
                out = {"key": k["key"], "construction": k["construction"],
                       "structure": k["grain_strings"]["structure"]}
            except Exception as e:          # whatever the keyer cannot rebuild does not recompute
                out = {"error": f"does not recompute: {type(e).__name__}: {e}"}
        self.cache[memo] = out
        return out

    def ink(self, construction: str):
        """Points along the construction's ink, centred on its box and scaled to
        an extent of 1, or None."""
        K = self.load()
        if K is None:
            return None
        try:
            np = sys.modules["numpy"]
            F = K.features_of(K.canonical(construction))
            pts = []
            for f in F:
                if f["kind"] == "dot":
                    pts.append(np.array([f["c"]], float))
                for run, closed in K.runs(f):
                    pts.append(K._resample(np.asarray(run, float), closed, 0.01))
            P = np.vstack(pts)
            lo, hi = P.min(0), P.max(0)
            ext = float((hi - lo).max()) or 1.0
            return (P - (lo + hi) / 2) / ext
        except Exception:
            return None


def ink_distance(K: Keyer, a: str, b: str):
    """How far apart two constructions' inks lie, in units of their extent:
    the mean of the two mean nearest-point distances. None when either side
    does not rebuild."""
    A, B = K.ink(a), K.ink(b)
    if A is None or B is None:
        return None
    np = sys.modules["numpy"]
    d = np.sqrt(((A[:, None, :] - B[None, :, :]) ** 2).sum(-1))
    return round(float((d.min(1).mean() + d.min(0).mean()) / 2), 4)


# ── structure strings: which features, and how each pair stands ──────────────

SWAP = {"in>": "in<", "in<": "in>", "t>": "t<", "t<": "t>"}


def structure_parts(s: str):
    """(feature forms, standing triples) of a structure grain string
    `v1 n24 | a, b, c : 0.1=x1 0.2=ap 1.2=in>`, or None."""
    if not s or "|" not in s or ":" not in s:
        return None
    body = s.split("|", 1)[1]
    forms_s, rel_s = body.split(":", 1)
    forms = [f.strip() for f in forms_s.split(",") if f.strip()]
    triples = []
    for tok in rel_s.split():
        if "=" not in tok or "." not in tok.split("=")[0]:
            continue
        ij, code = tok.split("=", 1)
        i, j = (int(x) for x in ij.split("."))
        if i >= len(forms) or j >= len(forms):
            return None
        a, b = forms[i], forms[j]
        if b < a:
            a, b = b, a
            code = "+".join(_swap(c) for c in code.split("+"))
        triples.append((a, b, "+".join(sorted(code.split("+")))))
    return forms, triples


def _swap(code: str) -> str:
    for k, v in SWAP.items():
        if code.startswith(k):
            return v + code[len(k):]
    return code


def multiset_overlap(got: list, want: list) -> tuple:
    """(recall, precision) of one multiset against another."""
    g, w = Counter(got), Counter(want)
    common = sum((g & w).values())
    return (common / sum(w.values()) if w else 1.0), (common / sum(g.values()) if g else (1.0 if not w else 0.0))


# ── files ────────────────────────────────────────────────────────────────────

def sha256_file(p) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def read_jsonl(p) -> list:
    out = []
    with open(p, encoding="utf-8") as fh:
        for i, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise SystemExit(f"{p}, line {i}: not JSON ({e.msg}); each line holds one JSON object")
    return out


def read_answers(p) -> tuple:
    """(reader declaration, {case: row}) of a reader's answer file. A case
    answered twice keeps its first row; the second is counted."""
    rows = read_jsonl(p)
    reader, out, twice = {}, {}, 0
    for r in rows:
        if "reader" in r and "case" not in r:
            reader = r["reader"] if isinstance(r["reader"], dict) else {"name": str(r["reader"])}
            continue
        c = r.get("case")
        if not isinstance(c, str):
            continue
        if c in out:
            twice += 1
            continue
        out[c] = r
    reader["answered_twice"] = twice
    return reader, out


def canonical_json(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def commitment(case: str, salt: str, answer) -> str:
    return hashlib.sha256(f"{COMMIT_HEAD}\n{case}\n{salt}\n{canonical_json(answer)}".encode("utf-8")).hexdigest()


def load_kit(kit) -> dict:
    kit = Path(kit)
    m = kit / "MANIFEST.json"
    if not m.is_file():
        raise SystemExit(f"{kit}: no MANIFEST.json; give the kit's folder")
    return json.loads(m.read_text(encoding="utf-8"))


def tasks_of(kit, set_name: str) -> list:
    p = Path(kit) / "sets" / f"{set_name}.jsonl"
    if not p.is_file():
        raise SystemExit(f"{p}: no such set; the kit's sets are named in MANIFEST.json under sets")
    return read_jsonl(p)


def truth_of(kit, set_name: str, reveal=None) -> tuple:
    """({case: answer}, notes). Practice and public answers ship with the kit;
    held answers come from a revealed file, each checked against its
    commitment, and only those that match are used."""
    kit = Path(kit)
    if set_name != "held":
        p = kit / "sets" / f"{set_name}-answers.jsonl"
        if not p.is_file():
            raise SystemExit(f"{p}: no answers for this set")
        return {r["case"]: r for r in read_jsonl(p)}, {}
    if not reveal:
        raise SystemExit("the held set's answers are committed by hash; score it with --reveal HELD-ANSWERS.jsonl "
                         "once they are revealed")
    rows = reveal_rows(kit, reveal)
    good = {r["case"]: r["answer"] for r in rows["rows"] if r["matches"]}
    return good, {k: v for k, v in rows.items() if k != "rows"}


def reveal_rows(kit, reveal) -> dict:
    kit = Path(kit)
    man = load_kit(kit)
    commits = {r["case"]: r["commitment"] for r in read_jsonl(kit / "sets" / "held-commitments.jsonl")}
    rows = []
    for r in read_jsonl(reveal):
        c = r.get("case")
        want = commits.get(c)
        got = commitment(c, r.get("salt", ""), r.get("answer")) if want else None
        rows.append({"case": c, "matches": bool(want) and hmac.compare_digest(got, want), "answer": r.get("answer")})
    file_want = man.get("held", {}).get("answers_sha256")
    return {"rows": rows, "file_sha256": sha256_file(reveal), "file_matches": file_want == sha256_file(reveal),
            "commitments": len(commits), "revealed": len(rows), "matching": sum(r["matches"] for r in rows),
            "missing": sorted(set(commits) - {r["case"] for r in rows})}


# ── the permutation null ─────────────────────────────────────────────────────

def null_of(pairs: list, score, observed: float, perms: int, seed: str) -> dict:
    """The share `score(answer, truth)` reaches when answers are shuffled among
    the cases, `perms` times: its mean, its 95th percentile, and how many
    shuffles reached the observed share."""
    if not pairs or perms < 1:
        return {"permutations": 0}
    rng = random.Random(seed)
    answers = [a for a, _ in pairs]
    truths = [t for _, t in pairs]
    shares = []
    for _ in range(perms):
        rng.shuffle(answers)
        shares.append(sum(score(a, t) for a, t in zip(answers, truths)) / len(pairs))
    shares.sort()
    return {"permutations": perms, "mean": round(sum(shares) / perms, 4),
            "p95": round(shares[min(perms - 1, int(math.ceil(0.95 * perms)) - 1)], 4),
            "reached_observed": sum(s >= observed - 1e-12 for s in shares)}


def grain_rows(pairs: list, perms: int, seed: str, null: bool = True) -> list:
    """For each grain: how many (reader key, truth key) pairs agree through it,
    and the share, beside the permutation null."""
    out = []
    n = len(pairs)
    for g in GRAINS:
        hit = lambda a, t, g=g: depth(through(a, t)) >= depth(g)
        k = sum(hit(a, t) for a, t in pairs)
        row = {"grain": g, "cases": n, "through": k, "share": round(k / n, 4) if n else None}
        if null and n:
            row["null"] = null_of(pairs, hit, k / n, perms, f"{seed}\n{g}")
        out.append(row)
    return out


# ── reading a reader's answer for one drawing case ───────────────────────────

def reader_key(K: Keyer, row: dict, n: int) -> dict:
    """The key a reader's row gives at stepping n: recomputed from its
    construction string when it writes one, else the key as written."""
    out = {"abstain": bool(row.get("abstain")) if row else False}
    if not row:
        out["given"] = None
        return out
    c = row.get("construction")
    written = row.get("key")
    if isinstance(c, str) and c.strip():
        k = K.key_at(c, n)
        if "key" in k:
            out.update(given="construction", key=k["key"], construction=k["construction"], structure=k["structure"])
            if written and written != k["key"]:
                out["written_key_differs"] = True
            return out
        out["construction_error"] = k["error"]
        if K.mod is None and well_formed(written):
            out.update(given="key, construction not recomputed", key=written)
            return out
        out["given"] = "construction that does not recompute"
        return out
    if well_formed(written):
        out.update(given="key", key=written)
    else:
        out["given"] = None if not written else "a key not in a key's form"
    return out


def _share(k, n):
    return round(k / n, 4) if n else None


def score_drawings(K: Keyer, tasks: dict, truth: dict, answers: dict, perms: int, seed: str,
                   steppings=STEPPINGS) -> dict:
    drawing = [c for c, t in tasks.items() if t.get("arm") == "drawing" and c in truth]
    built = [c for c in drawing if truth[c].get("in_generator")]
    unbuilt = [c for c in drawing if not truth[c].get("in_generator")]
    read = {}
    for c in drawing:
        read[c] = reader_key(K, answers.get(c), int(truth[c].get("stepping") or tasks[c].get("stepping") or 24))
    R = {}

    # Level 1: recovery of the drawn key, every rendering of a construction the generator builds
    pairs = [(read[c].get("key"), truth[c]["key"]) for c in built]
    R["recovery"] = {"what": "the reader's key against the drawn construction's key, every rendering",
                     "answered": sum(1 for c in built if read[c].get("key")),
                     "abstained": sum(1 for c in built if read[c]["abstain"]),
                     "rows": grain_rows(pairs, perms, seed + "\nrecovery")}
    R["recovery_against_drawn_ink"] = {
        "what": "the reader's key against the key of the features as drawn in pixels (a point takes the pen's size)",
        "rows": grain_rows([(read[c].get("key"), truth[c].get("drawn_ink_key")) for c in built
                            if truth[c].get("drawn_ink_key")], perms, seed + "\nink", null=False)}

    def by(field):
        groups = {}
        for c in built:
            v = tasks[c].get("chosen_settings", {}).get(field) if field != "medium" else tasks[c].get("medium")
            groups.setdefault(str(v), []).append(c)
        return {v: grain_rows([(read[c].get("key"), truth[c]["key"]) for c in cs], perms, seed, null=False)
                for v, cs in sorted(groups.items())}
    R["recovery_by_chosen_settings"] = {f: by(f) for f in ("medium", "pen_over_size", "ends", "size_px")}

    groups = {}
    for c in built:
        if tasks[c].get("medium") == "png":
            groups.setdefault(truth[c]["group"], []).append(c)
    every = []
    for g in GRAINS:
        k = sum(all(depth(through(read[c].get("key"), truth[c]["key"])) >= depth(g) for c in cs)
                for cs in groups.values())
        every.append({"grain": g, "constructions": len(groups), "every_rendering_through": k,
                      "share": _share(k, len(groups))})
    R["every_rendering_of_a_construction"] = {"what": "constructions whose every raster rendering is read back "
                                                      "through the grain", "rows": every}

    # recognition, first key and first five: the reader's key, then its candidates
    top = []
    for g in GRAINS:
        k1 = k5 = 0
        for c in built:
            ks = ([read[c]["key"]] if read[c].get("key") else []) + \
                 [x for x in (answers.get(c) or {}).get("candidates") or [] if well_formed(x)]
            hits = [depth(through(x, truth[c]["key"])) >= depth(g) for x in ks[:5]]
            k1 += bool(hits[:1] and hits[0])
            k5 += any(hits)
        top.append({"grain": g, "cases": len(built), "first": k1, "first_share": _share(k1, len(built)),
                    "within_five": k5, "within_five_share": _share(k5, len(built))})
    R["first_and_first_five"] = {"what": "the drawn key as the reader's first key, and among its first five "
                                         "(its key, then its candidates)", "rows": top}

    # Level 2: features and standings, scored apart (needs a construction string)
    fs = []
    for c in built:
        want = structure_parts(truth[c].get("grain_strings", {}).get("structure", ""))
        got = structure_parts(read[c].get("structure", "")) if read[c].get("structure") else None
        if want is None:
            continue
        if got is None:
            fs.append(None)
            continue
        fr, fp = multiset_overlap(got[0], want[0])
        sr, sp = multiset_overlap(got[1], want[1])
        fs.append({"features": Counter(got[0]) == Counter(want[0]), "standings": Counter(got[1]) == Counter(want[1]),
                   "count": len(got[0]) == len(want[0]), "fr": fr, "fp": fp, "sr": sr, "sp": sp,
                   "same_features": Counter(got[0]) == Counter(want[0])})
    given = [x for x in fs if x]
    feat_ok = [x for x in given if x["features"]]
    R["features_and_standings"] = {
        "what": "which features and how each pair stands, read off the structure grain strings, scored apart",
        "cases": len(fs), "with_a_construction_string": len(given),
        "feature_count_same": sum(x["count"] for x in given),
        "features_same": sum(x["features"] for x in given),
        "standings_same": sum(x["standings"] for x in given),
        "standings_same_where_features_same": sum(x["standings"] for x in feat_ok),
        "both_same": sum(x["features"] and x["standings"] for x in given),
        "mean_feature_recall": round(sum(x["fr"] for x in given) / len(given), 4) if given else None,
        "mean_feature_precision": round(sum(x["fp"] for x in given) / len(given), 4) if given else None,
        "mean_standing_recall": round(sum(x["sr"] for x in given) / len(given), 4) if given else None,
        "mean_standing_precision": round(sum(x["sp"] for x in given) / len(given), 4) if given else None}

    # Level 3: an editable reconstruction, a construction string that rebuilds, and how near its ink lies
    strings = [c for c in built if (answers.get(c) or {}).get("construction")]
    rebuilt = [c for c in strings if read[c].get("given") == "construction"]
    dists = [d for d in (ink_distance(K, read[c]["construction"], truth[c]["construction"]) for c in rebuilt)
             if d is not None]
    dists.sort()
    R["reconstruction"] = {
        "what": "construction strings written, rebuilt by the portable keyer, read back through each grain, "
                "and the distance between the two inks in units of the extent",
        "cases": len(built), "strings_written": len(strings), "strings_rebuilt": len(rebuilt),
        "rows": grain_rows([(read[c]["key"], truth[c]["key"]) for c in rebuilt], perms, seed, null=False),
        "ink_distance": {"median": dists[len(dists) // 2] if dists else None,
                         "within_0.02": sum(d <= 0.02 for d in dists), "within_0.05": sum(d <= 0.05 for d in dists),
                         "measured": len(dists)}}

    # Level 4: families held out of the practice set by key
    split_rows = {}
    parts = (("seen in practice", lambda a: a.get("family_seen_in_practice") is True),
             ("not in practice", lambda a: a.get("family_seen_in_practice") is False),
             ("held out of practice by key", lambda a: a.get("family_held_out_by_key") is True))
    for name, keep in parts:
        cs = [c for c in built if keep(truth[c])]
        split_rows[name] = {"cases": len(cs), "constructions": len({truth[c]["group"] for c in cs}),
                            "rows": grain_rows([(read[c].get("key"), truth[c]["key"]) for c in cs], perms,
                                               seed + f"\nfamily {name}")}
    R["families_held_out"] = {"what": "recovery on families (structure prefixes) the practice set holds, on those "
                                      "it does not, and on those held out of it by key, which no practice "
                                      "construction can have", **split_rows}

    # Level 5: what the construction's relationships produce
    prod = {f: [0, 0] for f in PRODUCED}
    every_field = [0, 0]
    for c in built:
        want = truth[c].get("produces") or {}
        got = (answers.get(c) or {}).get("produces")
        if not isinstance(got, dict):
            continue
        all_same = True
        for f in PRODUCED:
            if f in want:
                prod[f][1] += 1
                same = got.get(f) == want[f]
                prod[f][0] += same
                all_same &= same
        every_field[1] += 1
        every_field[0] += all_same
    R["what_it_produces"] = {"what": "regions, pieces, ends, corners, crossings, lobes, turn order, mirror axes, "
                                     "whether the ends differ, handedness: each as the reader states it, against "
                                     "what the drawn construction produces",
                             "stated": every_field[1], "every_field_same": every_field[0],
                             "rows": [{"field": f, "stated": prod[f][1], "same": prod[f][0],
                                       "share": _share(prod[f][0], prod[f][1])} for f in PRODUCED]}

    # holding back: drawings whose construction the generator does not build yet, and ones it does
    placed = [c for c in unbuilt if read[c].get("key") and not read[c]["abstain"]]
    R["holding_back"] = {
        "what": "drawings of constructions the generator does not build yet (the next constructions), where "
                "holding back is the answer that keeps to the definitions; and how often the reader holds back "
                "on drawings the generator builds",
        "next_construction_drawings": len(unbuilt),
        "held_back": sum(1 for c in unbuilt if read[c]["abstain"]),
        "placed_on_a_key": len(placed),
        "no_answer": sum(1 for c in unbuilt if not read[c]["abstain"] and not read[c].get("key")),
        "placed_keys": {c: read[c]["key"] for c in placed},
        "built_drawings": len(built), "held_back_on_built": sum(1 for c in built if read[c]["abstain"])}

    # translation: one rendering in two media, read back to one key
    tr = []
    for c in built:
        other = truth[c].get("same_rendering_as")
        if tasks[c].get("medium") == "svg" and other in read:
            tr.append((read[c].get("key"), read[other].get("key"), truth[c]["key"]))
    trows = []
    for g in GRAINS:
        d = depth(g)
        trows.append({"grain": g, "pairs": len(tr),
                      "media_agree": sum(bool(a and b) and depth(through(a, b)) >= d for a, b, _ in tr),
                      "both_recover": sum(depth(through(a, t)) >= d and depth(through(b, t)) >= d for a, b, t in tr)})
    R["translation"] = {"what": "one rendering given as vector (SVG) and as raster (PNG): the two readings "
                                "against each other and against the drawn key",
                        "answered_both": sum(bool(a and b) for a, b, _ in tr), "rows": trows}

    # the count moving with the stepping
    if steppings:
        by_n = {}
        for n in steppings:
            ps = []
            for c in rebuilt:
                a = K.key_at(read[c]["construction"], n).get("key")
                t = K.key_at(truth[c]["construction"], n).get("key")
                ps.append((a, t))
            by_n[str(n)] = grain_rows(ps, perms, seed, null=False)
        R["recovery_by_stepping"] = {"what": "reader and drawn constructions both keyed again at each stepping "
                                             "(rows that write a construction string)", "cases": len(rebuilt),
                                     "rows": by_n}
    R["recomputation"] = dict(Counter(read[c].get("given") or "no answer" for c in drawing))
    R["written_key_differs_from_its_construction"] = sum(1 for c in drawing if read[c].get("written_key_differs"))
    return R


def score_questions(tasks: dict, truth: dict, answers: dict, perms: int, seed: str) -> dict:
    qs = [c for c, t in tasks.items() if t.get("arm") == "question" and c in truth]
    by_kind = {}
    for c in qs:
        by_kind.setdefault(tasks[c]["kind"], []).append(c)
    out = {}
    for kind, cs in sorted(by_kind.items()):
        def hit(row, c, kind=kind):
            row = row or {}
            ans = truth[c]["answer"]
            t = tasks[c]
            if kind in ("construction_key", "grain_strings_key"):
                want = ans.get("prefix") or ans.get("key")
                return depth(through(row.get("key"), want)) >= depth(t["grain"])
            if kind == "concept_key":
                return row.get("key") == ans["key"]
            if kind == "parting_grain":
                return row.get("grain") == ans["grain"] and row.get("shared_prefix") == ans["shared_prefix"]
            if kind == "family_count":
                return isinstance(row.get("count"), int) and not isinstance(row.get("count"), bool) \
                    and row["count"] == ans["count"]
            return False
        rows = [answers.get(c) for c in cs]
        k = sum(hit(r, c) for r, c in zip(rows, cs))
        o = {"cases": len(cs), "answered": sum(1 for r in rows if r), "recomputed": k, "share": _share(k, len(cs))}
        # the null: answers shuffled among the cases of this kind
        pairs = list(zip(rows, cs))
        o["null"] = null_of(pairs, lambda r, c: hit(r, c), k / len(cs), perms, f"{seed}\n{kind}")
        if kind == "parting_grain":
            o["grain_named"] = sum((r or {}).get("grain") == truth[c]["answer"]["grain"] for r, c in pairs)
            o["shared_prefix_given"] = sum((r or {}).get("shared_prefix") == truth[c]["answer"]["shared_prefix"]
                                           for r, c in pairs)
        if kind in ("construction_key", "grain_strings_key"):
            o["blocks_agreeing"] = dict(Counter(depth(through((r or {}).get("key"),
                                                              truth[c]["answer"].get("prefix") or
                                                              truth[c]["answer"].get("key")))
                                                for r, c in pairs))
        out[kind] = o
    return out


def header(kit, extra: dict) -> dict:
    kit = Path(kit) if kit else None
    h = {"format": FORMAT, "score_py_sha256": sha256_file(__file__)}
    if kit:
        h["kit_manifest_sha256"] = sha256_file(kit / "MANIFEST.json")
        if (kit / "SCORING.md").is_file():
            h["scoring_md_sha256"] = sha256_file(kit / "SCORING.md")
    h.update(extra)
    return h


def cmd_score(o) -> dict:
    kit = Path(o.kit)
    load_kit(kit)
    tasks = {t["case"]: t for t in tasks_of(kit, o.set)}
    truth, reveal_notes = truth_of(kit, o.set, o.reveal)
    reader, answers = read_answers(o.answers)
    K = Keyer(o.keyer)
    unknown = sorted(set(answers) - set(tasks))
    res = header(kit, {"set": o.set, "answers": str(o.answers), "answers_sha256": sha256_file(o.answers),
                       "reader": reader, "null": {"permutations": o.null, "seed": o.null_seed},
                       "cases": len(tasks), "answered": len(set(answers) & set(tasks)),
                       "answers_for_no_case": len(unknown)})
    if reveal_notes:
        res["revealed"] = reveal_notes
    res["drawings"] = score_drawings(K, tasks, truth, answers, o.null, o.null_seed,
                                     () if o.no_steppings else STEPPINGS)
    res["questions"] = score_questions(tasks, truth, answers, o.null, o.null_seed)
    res["portable_keyer"] = {"path": str(K.path), "sha256": K.sha256(), "loaded": K.mod is not None,
                             "why_not": K.why}
    return res


# ── two readers against each other ───────────────────────────────────────────

def cmd_agree(o) -> dict:
    kit = Path(o.kit)
    tasks = {t["case"]: t for t in tasks_of(kit, o.set) if t.get("arm") == "drawing"}
    try:
        truth, _ = truth_of(kit, o.set, o.reveal)
    except SystemExit:
        truth = {}
    ra, A = read_answers(o.a)
    rb, B = read_answers(o.b)
    K = Keyer(o.keyer)
    cases = [c for c in tasks if not truth or truth.get(c, {}).get("in_generator", True)]
    ka = {c: reader_key(K, A.get(c), int(tasks[c].get("stepping") or 24)).get("key") for c in cases}
    kb = {c: reader_key(K, B.get(c), int(tasks[c].get("stepping") or 24)).get("key") for c in cases}
    both = [c for c in cases if ka[c] and kb[c]]
    pairs = [(ka[c], kb[c]) for c in both]
    res = header(kit, {"set": o.set, "a": {"file": str(o.a), "sha256": sha256_file(o.a), "reader": ra},
                       "b": {"file": str(o.b), "sha256": sha256_file(o.b), "reader": rb},
                       "cases": len(cases), "both_answered": len(both)})
    res["agreement"] = {"what": "the finest grain at which the two readers' keys agree, beside answers shuffled "
                                "among the cases", "rows": grain_rows(pairs, o.null, o.null_seed + "\nagree")}
    if truth:
        rows = []
        for g in GRAINS:
            d = depth(g)
            agree = [c for c in both if depth(through(ka[c], kb[c])) >= d]
            rows.append({"grain": g, "agree": len(agree),
                         "agree_and_recover": sum(depth(through(ka[c], truth[c]["key"])) >= d for c in agree),
                         "agree_elsewhere": sum(depth(through(ka[c], truth[c]["key"])) < d for c in agree)})
        res["agreement_and_the_drawn_key"] = {"what": "where the two agree, whether they agree on the drawn "
                                                      "construction or on another", "rows": rows}
    return res


# ── fresh constructions for an exchange, drawn as the challenge generator draws them ──

class Draw:
    """Choices from a seed: SHA-256 of the seed's parts and a counter, read as a whole number."""

    def __init__(self, *parts):
        self.base = "\n".join(str(p) for p in parts)
        self.count = 0

    def below(self, n: int) -> int:
        h = hashlib.sha256(f"{self.base}\n{self.count}".encode("utf-8")).digest()
        self.count += 1
        return int.from_bytes(h, "big") % n

    def pick(self, seq):
        seq = list(seq)
        return seq[self.below(len(seq))]


def _fmt(v) -> str:
    s = f"{float(v):.4f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "", "-") else s


def _slots(token: str) -> list:
    out, i = [], token.find("{")
    while i >= 0:
        j = token.find("}", i)
        out.append(token[i + 1:j])
        i = token.find("{", j)
    return out


def _token(cfg, spec, host):
    f = cfg["features"][spec["name"]]
    tok = f["token"].format(**{k: _fmt(v) for k, v in spec["values"].items()})
    size = f.get("size", spec.get("size", 1))
    if host:
        return tok + (f"*{_fmt(size)}" if float(size) != 1.0 else "")
    return tok + f"@{_fmt(spec['along'])},{_fmt(spec['across'])}^{_fmt(spec['turn'])}*{_fmt(size)}"


def _steady(K, construction, margins) -> bool:
    if K.canonical(construction) != construction:
        return False
    c = K.parse(construction)
    F = K.rebuild(c["desc"], c["n"])
    tol = K._scale(F) / c["n"]
    for f, g in itertools.combinations(F, 2):
        read = [sorted(K.stand(f, g, tol * m).items()) for m in [1.0, *margins]]
        if any(r != read[0] for r in read[1:]):
            return False
    return True


def draw_construction(draw: Draw, cfg: dict, K, n: int, count: int) -> str:
    """One steady construction of `count` features, as beu/ul_challenges/generate.py draws it."""
    feats_cfg, pl = cfg["features"], cfg["placement"]
    for _ in range(int(cfg["generation"]["attempts"])):
        feats = []
        for i in range(count):
            name = draw.pick(list(feats_cfg))
            f = {"name": name, "values": {s: draw.pick(feats_cfg[name][s]) for s in _slots(feats_cfg[name]["token"])}}
            if i:
                f.update(along=draw.pick(pl["along"]), across=draw.pick(pl["across"]), turn=draw.pick(pl["turn"]),
                         size=draw.pick(pl["size"]))
            feats.append(f)
        spec = {"page_turn": draw.pick(pl["page_turn"]), "features": feats}
        toks = [_token(cfg, feats[0], True)] + [_token(cfg, f, False) for f in feats[1:]]
        written = f"v1 n{n} z1 t{_fmt(spec['page_turn'])} | " + " + ".join(toks)
        try:
            c = K.canonical(written)
            if _steady(K, c, cfg["generation"]["standing_margins"]):
                return c
        except Exception:
            continue
    raise SystemExit(f"no steady construction of {count} features within the attempts the settings allow")


def fresh(seed: str, count: int, features: list, keyer=None, settings=None) -> list:
    K = Keyer(keyer).load()
    if K is None:
        raise SystemExit("drawing fresh constructions needs the portable keyer, and with it numpy")
    cfg = json.loads(Path(settings or HERE / "draw-settings.json").read_text(encoding="utf-8"))
    out = []
    for i in range(count):
        m = features[i % len(features)]
        c = draw_construction(Draw(seed, "exchange", i), cfg, K, 24, m)
        out.append({"case": f"x-{i:02d}", "construction": c, "key": K.key_of_string(c)["key"]})
    return out


def cmd_exchange(o) -> dict:
    feats = [int(x) for x in o.features.split(",")]
    sent = fresh(o.seed, o.count, feats, o.keyer, o.settings)
    _, B = read_answers(o.received)
    K = Keyer(o.keyer)
    got = {s["case"]: reader_key(K, B.get(s["case"]), 24).get("key") for s in sent}
    pairs = [(got[s["case"]], s["key"]) for s in sent]
    res = header(None, {"seed": o.seed, "count": o.count, "features": feats,
                        "received": {"file": str(o.received), "sha256": sha256_file(o.received)},
                        "answered": sum(1 for a, _ in pairs if a)})
    res["exchange"] = {"what": "constructions drawn from the seed, new to both sides, sent as drawings; the "
                               "receiver's keys against the constructions the seed gives",
                       "rows": grain_rows(pairs, o.null, o.null_seed + "\nexchange")}
    return res


# ── conformance rows from skill/ul-keyer-conformance ─────────────────────────

def cmd_conformance(o) -> dict:
    files = []
    for p in o.rows:
        rows = read_jsonl(p)
        run = [r for r in rows if r.get("row") == "run"]
        cases = [r for r in rows if r.get("row") == "case"]
        iso = [r for r in rows if r.get("row") == "isolation"]
        files.append({"file": str(p), "run": run[0] if run else {}, "cases": cases, "isolation": iso})
    out = header(None, {"files": len(files)})
    per = []
    by_runtime = {}
    for f in files:
        cs = f["cases"]
        runs = sorted({c.get("run", 1) for c in cs})
        first = [c for c in cs if c.get("run", 1) == runs[0]] if runs else []
        offered = [c for c in first if c.get("result") != "not offered"]
        same = [c for c in offered if c.get("result") == "same"]
        rt = [c for c in offered if c.get("kind") in ("string", "written")]
        rt_same = [c for c in rt if c.get("round_trip") in (True, None) and c.get("result") == "same"]
        rep = None
        if len(runs) > 1:
            a = {c["case"]: c.get("got") for c in cs if c.get("run") == runs[0]}
            b = {c["case"]: c.get("got") for c in cs if c.get("run") == runs[1]}
            rep = {"runs": len(runs), "cases": len(a), "same_on_both": sum(a[k] == b.get(k) for k in a)}
        kinds = {}
        for c in offered:
            k = kinds.setdefault(c.get("kind"), {"cases": 0, "same": 0})
            k["cases"] += 1
            k["same"] += c.get("result") == "same"
        parted = Counter(c.get("same_through") or "none" for c in offered if c.get("result") == "differs")
        secs = sorted((c.get("seconds") or 0.0, c["case"]) for c in first if c.get("seconds") is not None)
        timing = {"median": secs[len(secs) // 2][0], "max": secs[-1][0], "slowest_case": secs[-1][1]} if secs else {}
        results = dict(Counter(c.get("result") for c in cs))
        attempts = sum(len(i.get("network_attempts", [])) for i in f["isolation"])
        name = f["run"].get("keyer", f["file"])
        per.append({"file": f["file"], "keyer": name, "keyer_sha256": f["run"].get("keyer_sha256"),
                    "machine": f["run"].get("machine"), "python": f["run"].get("python"),
                    "numpy": f["run"].get("numpy"),
                    "cases": len(first), "offered": len(offered), "same": len(same), "by_kind": kinds,
                    "differing_cases_agree_through": dict(parted),
                    "results_over_every_run": results, "seconds_per_case": timing,
                    "round_trip": {"cases": len(rt), "same": len(rt_same)}, "repeat_runs": rep,
                    "offline": {"layers": f["run"].get("isolation"), "network_attempts": attempts,
                                "other_attempts": sum(len(i.get("other_attempts", [])) for i in f["isolation"])}})
        by_runtime[name + " @ " + str(f["run"].get("machine"))] = {c["case"]: c for c in offered}          # the kinds this keyer offers
    out["runtimes"] = per
    if len(by_runtime) > 1:
        common = set.intersection(*[set(v) for v in by_runtime.values()])
        agree = sum(len({canonical_json(v[c].get("got")) for v in by_runtime.values()}) == 1 for c in common)
        allsame = sum(all(v[c].get("result") == "same" for v in by_runtime.values()) for c in common)
        out["across_runtimes"] = {"runtimes": list(by_runtime), "cases_every_keyer_offers": len(common),
                                  "every_runtime_gives_one_result": agree, "every_runtime_same_as_expected": allsame}
    return out


# ── the kit's own files ──────────────────────────────────────────────────────

def cmd_verify(o) -> dict:
    kit = Path(o.kit)
    man = load_kit(kit)
    rows = []
    for rel, want in sorted(man.get("files", {}).items()):
        p = kit / rel
        got = sha256_file(p) if p.is_file() else None
        rows.append({"file": rel, "same": got == want, "missing": got is None})
    return {"format": FORMAT, "files": len(rows), "same": sum(r["same"] for r in rows),
            "differ": [r["file"] for r in rows if not r["same"]]}


def cmd_reveal(o) -> dict:
    r = reveal_rows(Path(o.kit), o.held)
    r["rows"] = [{"case": x["case"], "matches": x["matches"]} for x in r["rows"]]
    return r


# ── printing ─────────────────────────────────────────────────────────────────

def _grain_table(rows, cols=("through", "share")) -> list:
    out = ["| grain | " + " | ".join(cols) + " | null mean | null p95 | shuffles reaching it |",
           "|---|" + "---|" * (len(cols) + 3)]
    for r in rows:
        nl = r.get("null") or {}
        out.append(f"| {r['grain']} | " + " | ".join(str(r.get(c)) for c in cols) +
                   f" | {nl.get('mean', '')} | {nl.get('p95', '')} | {nl.get('reached_observed', '')} |")
    return out


def text_of(cmd: str, res: dict) -> str:
    L = []
    if cmd == "score":
        D = res["drawings"]
        L.append(f"set {res['set']}: {res['cases']} cases, {res['answered']} answered; reader {res['reader']}")
        rec = D["recovery"]
        L.append(f"\nrecovery of the drawn key ({rec['answered']} answered, {rec['abstained']} held back):")
        L += _grain_table(rec["rows"])
        for name in ("seen in practice", "not in practice", "held out of practice by key"):
            part = D["families_held_out"][name]
            L.append(f"\nfamilies {name} ({part['cases']} renderings):")
            L += _grain_table(part["rows"])
        fs = D["features_and_standings"]
        L.append(f"\nfeatures and standings, of {fs['with_a_construction_string']} construction strings: features "
                 f"same {fs['features_same']}, standings same {fs['standings_same']}, both {fs['both_same']}")
        hb = D["holding_back"]
        L.append(f"next-construction drawings {hb['next_construction_drawings']}: held back {hb['held_back']}, "
                 f"placed on a key {hb['placed_on_a_key']}; held back on built drawings {hb['held_back_on_built']} "
                 f"of {hb['built_drawings']}")
        for kind, q in res["questions"].items():
            L.append(f"question {kind}: {q['recomputed']} of {q['cases']} recompute (null mean "
                     f"{q['null'].get('mean')}, shuffles reaching it {q['null'].get('reached_observed')})")
    elif cmd in ("agree", "exchange"):
        part = res["agreement"] if cmd == "agree" else res["exchange"]
        L.append(part["what"])
        L += _grain_table(part["rows"])
    else:
        L.append(json.dumps(res, indent=1, ensure_ascii=False)[:4000])
    return "\n".join(L)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], epilog=__doc__.split("\n\n", 1)[1],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--keyer", help="the portable keyer (default: ul_keys_portable.py beside this file)")
    ap.add_argument("--null", type=int, default=NULL_PERMUTATIONS, help="permutations for the null (default 1000)")
    ap.add_argument("--null-seed", default=NULL_SEED)
    ap.add_argument("--json", help="write the whole result as JSON to this file")
    sub = ap.add_subparsers(dest="cmd")
    a = sub.add_parser("score")
    a.add_argument("kit")
    a.add_argument("answers")
    a.add_argument("--set", default="public")
    a.add_argument("--reveal")
    a.add_argument("--no-steppings", action="store_true", help="skip keying again at steppings 6, 12, 24, 48")
    a = sub.add_parser("agree")
    a.add_argument("kit")
    a.add_argument("a")
    a.add_argument("b")
    a.add_argument("--set", default="public")
    a.add_argument("--reveal")
    for name in ("draw", "exchange"):
        a = sub.add_parser(name)
        a.add_argument("--seed", required=True)
        a.add_argument("--count", type=int, default=12)
        a.add_argument("--features", default="2,3")
        a.add_argument("--settings", help="draw settings (default: draw-settings.json beside this file)")
        if name == "exchange":
            a.add_argument("received")
    a = sub.add_parser("conformance")
    a.add_argument("rows", nargs="+")
    a = sub.add_parser("verify")
    a.add_argument("kit")
    a = sub.add_parser("reveal")
    a.add_argument("kit")
    a.add_argument("held")
    o = ap.parse_args(argv)
    if o.cmd == "draw":
        for row in fresh(o.seed, o.count, [int(x) for x in o.features.split(",")], o.keyer, o.settings):
            print(json.dumps(row, ensure_ascii=False))
        return 0
    fn = {"score": cmd_score, "agree": cmd_agree, "exchange": cmd_exchange, "conformance": cmd_conformance,
          "verify": cmd_verify, "reveal": cmd_reveal}.get(o.cmd)
    if fn is None:
        ap.print_help()
        return 2
    res = fn(o)
    if o.json:
        Path(o.json).write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(text_of(o.cmd, res))
    if o.cmd == "verify":
        return 0 if not res["differ"] else 1
    if o.cmd == "reveal":
        return 0 if res["matching"] == res["revealed"] and not res["missing"] else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
