#!/usr/bin/env python3
"""Universal Language keys with the standard library and numpy alone: a construction's canonical string and its key.

Every symbol is features plus settings plus relationships. This file writes a
construction out as one canonical string and hashes the string at each grain
of sameness into a key. Anyone who runs it on the same construction computes
the same key, so nothing has to be registered: the key is content.

It is the key path of ul_agent's `tools/ul_keys.py`, with the generator's path
geometry from `tools/symbol_dials.py` copied in beside it, so it needs no
OpenCV, no SciPy and no display. For every construction it builds it writes
the same string and the same key as those tools, and a setting it does not
build yet it refuses by name rather than key the construction without it
(PARTS, below). Fitting a drawing from an image, what
a record says a construction produces, and its SVG stay with the full tools.
In ul_agent this file is `tools/ul_keys_core.py`; `dist/ul-keys/` holds the
same file as `ul_keys_portable.py`.

PARTS, the reading form (loose units, y up; the first part need not be the host):

    dot     [x, y(, r)]                                     the Point
    seg     [x1, y1, x2, y2]                                the Line
    lobe    [mouth x, mouth y, half width, rise, faces]     "style": "angled" (the Angle), "curved"
                                                            (the Curve) or "flat"; "closed", "solid",
                                                            "roundness" for a flat lobe, "bend" for an
                                                            angled one (degrees each arm turns)
    ell     [x, y, half width, half height, turn]           the Enclosure; equal halves are the Circle
    wave    [x, y, lobe half width, rise, runs]             the Wave: "style", "lobes", "hand", "slant",
                                                            "tail" (where each end stops)
    spiral  [x, y, radius, turns, direction]                "hand"

  A part carries only these fields, and "weight" for any run. A field this
  file does not build is refused by name (ValueError, exit 2), never dropped:
  a lobe's "slant", a flat wave's "roundness" and "out" (ink taken out of ink)
  are keyed by tools/ul_keys.py and are the next constructions to add here.

THE CONSTRUCTION STRING (scheme 1):

    v1 n<stepping> z<size> t<turn> | <host> + <placed> + <placed> ...

    host    := kind[.style](settings)[*<size>]
    placed  := kind[.style](settings)@<along>,<across>[^<turn>]*<size>
    setting := name=value | closed | solid       (sorted by name)

  The host is the feature with the greatest reach (the largest distance
  between two points of its ink). Lengths are in units of the host's reach,
  directions are measured from the host's direction, `along` runs in that
  direction and `across` a quarter turn counterclockwise from it. `z` is the
  host's reach and `t` the host's direction on the page, 90 pointing up. A
  string written by hand is read back to the one canonical string its
  features give before it is keyed, so every way of writing one construction
  gives one key. A setting no kind carries is refused, as tools/ul_keys.py
  refuses it; a setting another kind carries is read back away, as there; and
  a setting this file does not build yet (see PARTS) is refused by name.

STEPPING n: ratios are stepped at 1/n and angles (a bend among them) at 90/n
degrees before they are written. At n = 24 that is 1/24 and 3.75 degrees.

THE KEY:

    1.24-CCCCCC-TTTTTT-SSSSSSSS-MMMM-RRRR-XXXXXX

  header  scheme 1, stepping 24. Keys compare only when their headers match.
  blocks  one per grain of sameness, coarse to fine:
            C connectivity  what touches what
            T structure     which features, and how each pair stands
            S scale         the same up to turning, mirroring and scale
            M mirror        the same up to turning and mirroring
            R turn          the same up to turning
            X exact         exactly the same settings, turn on the page included
  Each block is the first hex digits of SHA-256("<grain>\\n<grain string>"),
  with 0-f written as 2 5 6 7 8 9 C D J K L N P T V X, so no key can spell a
  word. Each grain string is computed from the next finer one, so a key's
  prefix is its category path.

THE CONCEPT KEY: 1.0-XXXXXXXX-XXXXXXXX, from a definition text alone (NFKC,
case-folded, whitespace collapsed, trailing . ; : dropped).

    python3 ul_keys_portable.py key '<json list of parts>' [-n 24] [--keep-size]
    python3 ul_keys_portable.py string '<construction string>'
    python3 ul_keys_portable.py check KEY '<construction string>'
    python3 ul_keys_portable.py check KEY '<json list of parts>' [--keep-size]
    python3 ul_keys_portable.py check KEY '<definition text>'      (a 1.0 concept key)
    python3 ul_keys_portable.py check --records records.jsonl
    python3 ul_keys_portable.py concept '<definition text>'

`check` takes a whole key or a prefix of one. It exits 0 when every block it
was given is recomputed, and 1 when one is not, and says the finest grain at
which the two agree. Every command exits 2, with the reason, when it cannot
read what it was given, or when it carries a setting this file does not build
yet. `--no-size-point` before the command writes a placed run stepped to no
size as the Point it becomes, as tools/ul_keys.py's switch of that name does;
the fluency bundle's index.json names the switches it was built with.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import re
import sys
import unicodedata

import numpy as np

SCHEME = 1
STEPPING = 24
DIGITS = "256789CDJKLNPTVX"   # the hex digits 0-f, in order, as a key writes them
GRAINS = (("connectivity", 6), ("structure", 6), ("scale", 8), ("mirror", 4), ("turn", 4), ("exact", 6))
GRAIN_WORDS = {
    "connectivity": "the same connectivity (what touches what)",
    "structure": "the same structure (which features, how they stand)",
    "scale": "the same up to turning, mirroring and scale",
    "mirror": "the same up to turning and mirroring",
    "turn": "the same up to turning",
    "exact": "exactly the same settings",
}
_HEX = str.maketrans("0123456789abcdef", DIGITS)
RU = 30.0                     # the dials carry rise, roundness, slant and turns thirty-fold


# ── hashing ──────────────────────────────────────────────────────────────────

def encode(hexdigits: str) -> str:
    """Hex digits written in the key digits."""
    return hexdigits.lower().translate(_HEX)


def block(grain: str, text: str, length: int) -> str:
    return encode(hashlib.sha256(f"{grain}\n{text}".encode("utf-8")).hexdigest()[:length])


def canonical_definition(text: str) -> str:
    """A definition text in canonical form: NFKC, case-folded, whitespace runs
    collapsed to one space, trailing full stops, semicolons and colons dropped."""
    t = unicodedata.normalize("NFKC", text).casefold()
    t = re.sub(r"\s+", " ", t).strip()
    return t.rstrip(" .;:")


def concept_key(text: str) -> str:
    """The key of a concept or register entry: a hash of its canonical
    definition text, in the key digits. Same definition, same key."""
    h = hashlib.sha256(f"concept\n{canonical_definition(text)}".encode("utf-8")).hexdigest()
    return f"{SCHEME}.0-{encode(h[:8])}-{encode(h[8:16])}"


# ── directions on the page ───────────────────────────────────────────────────

def vec(d: float) -> np.ndarray:
    """Direction d in degrees on the page, 90 pointing up, in raster coordinates (y down)."""
    r = math.radians(d)
    return np.array([math.cos(r), -math.sin(r)])


def heading(v) -> float:
    return math.degrees(math.atan2(-v[1], v[0])) % 360.0


def _pt(v) -> np.ndarray:
    return np.array([float(v[0]), float(v[1])])


# ── the generator's paths, in raster coordinates (y down) ────────────────────
#
# Copied from tools/symbol_dials.py, whose fitter keeps OpenCV; the paths use numpy alone.
# CHANGED 25 Dec 2026: the angled lobe's `bend` (`arm`) and the wave's `tail` (`_split`, `_from`), as
# symbol_dials.py draws them, so the bundle of 1,292 records at stepping 24 recomputes here.

BEND_MAX = 180.0   # an arm bent further than a half circle is not drawn (symbol_dials.BEND_MAX)
TAIL_MAX = 1.0     # an end runs on at most to the next crest, or back at most to its own (symbol_dials.TAIL_MAX)


def bent(part: dict) -> bool:
    """An angled lobe whose part gives `bend` carries it as a sixth setting."""
    return part["kind"] == "lobe" and part.get("style") == "angled" and part.get("bend") is not None


def tailed(part: dict) -> bool:
    """A wave whose part gives `tail` carries it as a seventh setting."""
    return part["kind"] == "wave" and part.get("tail") is not None


def arm(P, Q, M, u, bend: float) -> np.ndarray:
    """A run from P to Q that turns `bend` degrees on its way: one circle arc on
    the chord PQ, bowing away from the axis through M along u, or towards it
    when `bend` is negative. A bend of 0 is the straight run; a bend of 180 is
    the half circle on the chord."""
    b = math.radians(max(-BEND_MAX, min(BEND_MAX, float(bend))))
    v = np.asarray(Q, float) - np.asarray(P, float)
    L = float(np.linalg.norm(v))
    if L < 1e-9 or abs(b) < 1e-4:
        return np.array([P, Q], float)
    vh = v / L
    nrm = np.array([-vh[1], vh[0]])
    q = (np.asarray(P, float) + np.asarray(Q, float)) / 2
    off = (q - M) - float((q - M) @ u) * u
    if float(nrm @ off) < 0:
        nrm = -nrm
    sgn = 1.0 if b > 0 else -1.0
    hb = abs(b) / 2
    R = L / (2 * math.sin(hb))
    k = max(3, int(math.ceil(math.degrees(abs(b)) / 6.0)) + 1)
    return np.array([q + vh * (R * math.sin(f)) + sgn * nrm * (R * (math.cos(f) - math.cos(hb)))
                     for f in np.linspace(-hb, hb, k)])


def lobe_path(M, a, rise, d, style, closed=False, roundness=0.0, bend=0.0) -> np.ndarray:
    """The lobe: feet at M -/+ a across, crest `rise * a` out along d.

    `roundness` belongs to the flat style: 0 is a square corner, 1 a corner
    rounded as far as the lobe allows. A flat lobe at full roundness and a rise
    of one or more is the curved lobe, so flat and curved are the two ends of
    one dial.

    `bend` belongs to the angled style: how many degrees each arm turns on its
    way from foot to crest, as one circle arc bowing outward (inward when
    negative). 0 is the Angle's straight arms. When the corner between the
    arms' tangents reaches 180 at a rise of one or less, the lobe is the
    curved lobe, so angled and curved are two ends of one dial too.
    """
    a, rise = abs(a), abs(rise)
    u = vec(d)
    t = np.array([-u[1], u[0]])
    f1, f2, h = M - a * t, M + a * t, rise * a
    if rise < 0.02:
        pts = [f1, f2]
    elif style == "angled":
        C = M + h * u
        if abs(bend) < 1e-3:
            pts = [f1, C, f2]
        else:
            pts = list(arm(f1, C, M, u, bend)) + list(arm(C, f2, M, u, bend))[1:]
    elif style == "flat":
        rho = min(max(roundness, 0.0), 1.0) * min(a, h)
        if rho < 1e-6:
            pts = [f1, f1 + h * u, f2 + h * u, f2]
        else:
            c1, c2 = f1 + (h - rho) * u + rho * t, f2 + (h - rho) * u - rho * t
            q = np.linspace(0, math.pi / 2, 9)
            pts = ([f1] + [c1 + rho * (-math.cos(th) * t + math.sin(th) * u) for th in q]
                   + [c2 + rho * (math.sin(th) * t + math.cos(th) * u) for th in q] + [f2])
    elif rise <= 1.0:                       # an arc of one circle through feet and crest
        R = (a * a + h * h) / (2 * h)
        c = M + (h - R) * u
        half = math.atan2(a, R - h)
        pts = [c + R * (math.cos(th) * u + math.sin(th) * t) for th in np.linspace(-half, half, 25)]
    else:                                   # a half circle standing on two straight legs
        c = M + (h - a) * u
        pts = [f1] + [c + a * (math.cos(th) * u + math.sin(th) * t)
                      for th in np.linspace(-math.pi / 2, math.pi / 2, 25)] + [f2]
    if closed:
        pts = list(pts) + [f1]
    return np.array(pts, float)


def _split(P: np.ndarray, h: np.ndarray, level: float) -> tuple:
    """A path cut where its height first reaches `level`, walking from its first
    point: (the stretch before, the stretch after), each holding the cut."""
    for i in range(len(P)):
        if h[i] >= level - 1e-9:
            if i == 0:
                return P[:1], P
            f = (level - h[i - 1]) / max(h[i] - h[i - 1], 1e-12)
            X = P[i - 1] + f * (P[i] - P[i - 1])
            return np.vstack([P[:i], X]), np.vstack([X, P[i:]])
    return P, P[-1:]


def _from(P: np.ndarray, at) -> np.ndarray:
    """The path turned, if need be, to begin at its end nearer `at`."""
    return P if np.linalg.norm(P[0] - at) <= np.linalg.norm(P[-1] - at) else P[::-1]


def wave_paths(C, a, rise, d, style, hand, lobes, slant=0.0, tail=0.0) -> list:
    """Lobes laid end to end along d, crests on alternating sides.

    `slant` leans every crest along the run: 0 is the upright wave, and with a
    slant the stroke between two crests runs diagonally.

    `tail` says where each end of the run stops, as a share of the crest
    height. 0 stops it on the line through the feet. A positive tail runs each
    end on past its last foot, into the lobe that would come next, until it
    stands that share of a crest height on the far side; a negative tail stops
    each end short, on its own end lobe, where it first stands that share of a
    crest height off the line. Both ends take the same tail.
    """
    u = vec(d)
    t = np.array([-u[1], u[0]])
    a = abs(a)
    side = d + 90.0 * hand
    lobe = lambda k: (C + (2 * k - (lobes - 1)) * a * u, side + 180.0 * k)
    pieces = []
    for k in range(lobes):
        M, s = lobe(k)
        pieces.append(lobe_path(M, a, rise, s, style))
    tail = max(-TAIL_MAX, min(TAIL_MAX, float(tail)))
    H = abs(rise) * a
    if abs(tail) > 1e-6 and abs(rise) >= 0.02 and H > 1e-9:
        level = abs(tail) * H
        for end in (0, 1):                        # the run's first end, then its last
            k, step = (0, -1) if end == 0 else (lobes - 1, 1)
            M, s = lobe(k)
            free = M + step * a * u               # the end lobe's foot at the end of the run
            if tail > 0:                          # run on into the lobe that would come next
                Mv, sv = lobe(k + step)
                V = _from(lobe_path(Mv, a, rise, sv, style), free)
                before, _ = _split(V, (V - Mv) @ vec(sv), level)
                pieces.insert(0 if end == 0 else len(pieces), before)
            else:                                 # stop short on the end lobe itself
                i = 0 if end == 0 else len(pieces) - 1
                P = _from(pieces[i], free)
                _, after = _split(P, (P - M) @ vec(s), level)
                pieces[i] = after
    out = []
    for P in pieces:
        q = P - C
        along, across = q @ u, q @ t
        out.append(C + np.outer(along + slant * across, u) + np.outer(across, t))
    return out


def ell_path(C, a, b, rot) -> np.ndarray:
    u = vec(rot)
    t = np.array([-u[1], u[0]])
    return np.array([C + abs(a) * math.cos(th) * u + abs(b) * math.sin(th) * t
                     for th in np.linspace(0, 2 * math.pi, 49)])


def spiral_path(C, r1, turns, d, hand) -> np.ndarray:
    th = np.linspace(0, 2 * math.pi * abs(turns), 160)
    r = abs(r1) * th / max(th[-1], 1e-9)
    ang = math.radians(d) + hand * th
    return np.c_[C[0] + r * np.cos(ang), C[1] - r * np.sin(ang)]


def paths(part: dict, p: np.ndarray) -> list:
    """(points, closed, solid) for one part at optimiser settings p."""
    k = part["kind"]
    if k == "seg":
        return [(np.array([[p[0], p[1]], [p[2], p[3]]]), False, False)]
    if k == "lobe":
        return [(lobe_path(p[:2], p[2], p[3] / RU, p[4], part["style"], part.get("closed", False),
                           abs(p[5]) / RU if part["style"] == "flat" else 0.0,
                           p[5] if bent(part) else 0.0),
                 False, part.get("solid", False))]
    if k == "ell":
        return [(ell_path(p[:2], p[2], p[3], p[4]), True, part.get("solid", False))]
    if k == "wave":
        return [(q, False, False) for q in wave_paths(p[:2], p[2], p[3] / RU, p[4], part.get("style", "curved"),
                                                       part.get("hand") or 1, part.get("lobes", 2), p[5] / RU,
                                                       p[6] / RU if tailed(part) else 0.0)]
    if k == "spiral":
        return [(spiral_path(p[:2], p[2], p[3] / RU, p[4], part.get("hand") or 1), False, False)]
    return []


# ── features ─────────────────────────────────────────────────────────────────

# A feature is a dict in raster coordinates (y down), directions on the page:
#   dot     c, r
#   seg     e0, e1
#   lobe    m (mouth), a (half the mouth), rise, d (faces), style, roundness, bend, closed, solid
#   ell     c, a >= b, rot (direction of the long axis), solid
#   wave    c, a (each lobe's half width), rise, d (runs), style, hand, lobes, slant, tail
#   spiral  c, r, turns, d, hand

def normal(f: dict) -> dict | None:
    """One construction, one form: a lobe or a wave with no rise is a seg, a flat
    lobe rounded as far as it goes with a rise of one or more is the curved lobe,
    an angled lobe whose arms bend until the crest's corner is gone, at a rise
    of one or less, is the curved lobe, an ellipse's `a` is its long half. None
    for a run of no length."""
    f = dict(f)
    k = f["kind"]
    if k == "dot":
        f["c"], f["r"] = _pt(f["c"]), abs(float(f.get("r", 0.0)))
        return f
    if k == "seg":
        f["e0"], f["e1"] = _pt(f["e0"]), _pt(f["e1"])
        return f if np.linalg.norm(f["e1"] - f["e0"]) > 1e-9 else None
    if k in ("lobe", "wave"):
        f["a"], f["rise"] = abs(float(f["a"])), abs(float(f["rise"]))
        f["d"] = float(f["d"]) % 360.0
        key = "m" if k == "lobe" else "c"
        f[key] = _pt(f[key])
        if f["a"] < 1e-12:
            return None
        if f["rise"] < 0.02:                          # the dials draw this as a straight run
            u = vec(f["d"])
            t = np.array([-u[1], u[0]])
            if k == "lobe":
                return {"kind": "seg", "e0": f["m"] - f["a"] * t, "e1": f["m"] + f["a"] * t}
            L = f["lobes"] * f["a"]
            return {"kind": "seg", "e0": f["c"] - L * u, "e1": f["c"] + L * u}
        if k == "lobe":
            f["style"] = f.get("style", "curved")
            f["closed"], f["solid"] = bool(f.get("closed")), bool(f.get("solid"))
            if f["style"] == "flat":
                f["roundness"] = min(abs(float(f.get("roundness", 0.0))), 1.0)
                if f["roundness"] >= 0.999 and f["rise"] >= 1.0:
                    f["style"] = "curved"
            if f["style"] != "flat":
                f.pop("roundness", None)
            if f["style"] == "angled":
                b = max(-BEND_MAX, min(BEND_MAX, float(f.get("bend", 0.0) or 0.0)))
                if abs(b) < 1e-9:
                    f.pop("bend", None)
                elif abs(opening(f["rise"]) + b - 180.0) < 1e-6 and f["rise"] <= 1.0 + 1e-9:
                    f["style"] = "curved"           # no corner left: one arc through feet and crest
                    f.pop("bend", None)
                else:
                    f["bend"] = b
            else:
                f.pop("bend", None)
        else:
            f["style"] = f.get("style", "curved")
            f["hand"] = 1 if (f.get("hand") or 1) > 0 else -1
            f["lobes"] = int(f.get("lobes", 2))
            f["slant"] = float(f.get("slant", 0.0))
            tl = max(-TAIL_MAX, min(TAIL_MAX, float(f.get("tail", 0.0) or 0.0)))
            if abs(tl) < 1e-9:
                f.pop("tail", None)
            else:
                f["tail"] = tl
        return f
    if k == "ell":
        a, b = abs(float(f["a"])), abs(float(f["b"]))
        rot = float(f.get("rot", 0.0))
        if b > a:
            a, b, rot = b, a, rot + 90.0
        if a < 1e-12:
            return None
        f.update(c=_pt(f["c"]), a=a, b=b, rot=rot % 180.0, solid=bool(f.get("solid")))
        return f
    if k == "spiral":
        f.update(c=_pt(f["c"]), r=abs(float(f["r"])), turns=abs(float(f["turns"])), d=float(f["d"]) % 360.0,
                 hand=1 if (f.get("hand") or 1) > 0 else -1)
        return f if f["r"] > 1e-12 else None
    raise ValueError(f"unknown feature kind {k!r}")


# ── what a feature may carry, and what this file does not build yet ──────────
#
# CHANGED 25 Dec 2026: a setting or a part's field this file cannot name, or one that tools/ul_keys.py keys and
# this file does not build yet, is refused with its name (ValueError, so the command line exits 2). Before, the
# string reader and the parts reader passed over it, and a construction keyed without it, as the angled lobe's
# `bend` and the wave's `tail` were keyed before they were built here.

KINDS = ("dot", "seg", "lobe", "ell", "wave", "spiral")
STYLES = {"lobe": ("angled", "curved", "flat"), "wave": ("angled", "curved", "flat")}
#: The settings each kind carries in a scheme-1 construction string, as tools/ul_keys.py's SETTINGS_OF lists
#: them. A setting no kind carries is refused, as there; a setting another kind carries is read back away, as
#: there (`seg(ratio=2)` is the Line).
SETTINGS_OF = {
    "dot": ("out",),
    "seg": ("out",),
    "lobe": ("bend", "closed", "opening", "out", "rise", "roundness", "slant", "solid", "weight"),
    "ell": ("out", "ratio", "solid"),
    "wave": ("hand", "lobes", "opening", "out", "rise", "roundness", "slant", "tail", "weight"),
    "spiral": ("hand", "out", "turns"),
}
FLAGS = ("closed", "out", "solid")
ALL_SETTINGS = tuple(sorted({s for v in SETTINGS_OF.values() for s in v}))
#: The fields a part carries beside `kind` and `p`, in the reading form and in the dials' form.
PART_FIELDS = ("bend", "closed", "hand", "lobes", "out", "r", "roundness", "slant", "solid", "style", "tail",
               "weight")
#: What tools/ul_keys.py keys and this file does not build yet: each is refused when the feature would carry it.
NOT_BUILT = {
    "out": "ink taken out of the ink beneath it (tools/ul_keys.py keys it with --taken-out)",
    "slant": "a lobe's crest moved along its mouth (tools/ul_keys.py keys it)",
    "roundness": "a flat wave's rounded corners (tools/ul_keys.py keys it)",
}
_NUM = re.compile(r"-?(?:\d+(?:\.\d*)?|\.\d+)")


def _nonzero(v) -> bool:
    if v is None or v is False:
        return False
    if v is True:
        return True
    return abs(float(v)) >= 1e-9


def not_built(kind: str, style, get) -> str | None:
    """The one setting of a feature that tools/ul_keys.py would carry and this
    file does not build yet, or None. `get(name)` gives the setting as written
    (None when it is not there)."""
    if _nonzero(get("out")):
        return "out"
    if kind == "lobe" and _nonzero(get("slant")):
        return "slant"
    if kind == "wave" and (style or "curved") == "flat" and _nonzero(get("roundness")):
        return "roundness"
    return None


def _refuse_not_built(name: str, where: str) -> ValueError:
    return ValueError(f"{where}: `{name}` is {NOT_BUILT[name]}, and this file does not build it yet. It is refused "
                      "rather than keyed without it; building it here is the next construction to add, and "
                      "tools/ul_keys.py keys the construction meanwhile")


def check_part_fields(part: dict, where: str) -> None:
    """A part's fields, each one this file reads and builds. ValueError names
    the first that is not."""
    k = part.get("kind")
    if k not in KINDS:
        raise ValueError(f"{where}: the kind {k!r} is not a feature kind; the kinds are {', '.join(KINDS)}")
    for name in part:
        if name not in ("kind", "p") and name not in PART_FIELDS:
            raise ValueError(f"{where}: `{name}` is not a field of a part, and this file reads no field it cannot "
                             f"name. A part carries kind, p and {', '.join(PART_FIELDS)}")
    if k in STYLES and part.get("style", "curved") not in STYLES[k]:
        raise ValueError(f"{where}: {part.get('style')!r} is not a style of {k}; its styles are "
                         f"{', '.join(STYLES[k])}")
    nb = not_built(k, part.get("style"), part.get)
    if nb:
        raise _refuse_not_built(nb, where)


def to_dials(f: dict) -> tuple:
    """A feature as the dials' part and settings vector."""
    k = f["kind"]
    part = {"kind": k}
    if f.get("weight", 1.0) != 1.0:
        part["weight"] = f["weight"]
    if k == "dot":
        return part, np.array([f["c"][0], f["c"][1], f["r"]])
    if k == "seg":
        return part, np.array([*f["e0"], *f["e1"]])
    if k == "lobe":
        part["style"] = f["style"]
        if f.get("closed"):
            part["closed"] = True
        if f.get("solid"):
            part["solid"] = True
        p = [f["m"][0], f["m"][1], f["a"], f["rise"] * RU, f["d"]]
        if f["style"] == "flat":
            p.append(f.get("roundness", 0.0) * RU)
        elif f.get("bend"):
            part["bend"] = f["bend"]
            p.append(f["bend"])
        return part, np.array(p)
    if k == "ell":
        if f.get("solid"):
            part["solid"] = True
        return part, np.array([f["c"][0], f["c"][1], f["a"], f["b"], f["rot"]])
    if k == "wave":
        part.update(style=f["style"], hand=f["hand"], lobes=f["lobes"])
        p = [f["c"][0], f["c"][1], f["a"], f["rise"] * RU, f["d"], f["slant"] * RU]
        if f.get("tail"):
            part["tail"] = f["tail"]
            p.append(f["tail"] * RU)
        return part, np.array(p)
    if k == "spiral":
        part["hand"] = f["hand"]
        return part, np.array([f["c"][0], f["c"][1], f["r"], f["turns"] * RU, f["d"]])
    raise ValueError(k)


def from_dials(part: dict, p) -> dict | None:
    """The dials' part and settings vector (raster coordinates) as a feature.
    ValueError for a part with a field this file does not build (see PARTS)."""
    check_part_fields(part, f"a {part.get('kind')!r} part in the dials' form")
    k = part["kind"]
    p = [float(v) for v in p]
    w = {"weight": part["weight"]} if part.get("weight", 1.0) not in (1.0, None) and k != "dot" else {}
    if k == "dot":
        f = {"kind": "dot", "c": p[:2], "r": abs(p[2]) if len(p) > 2 else 0.0}
    elif k == "seg":
        f = {"kind": "seg", "e0": p[:2], "e1": p[2:4]}
    elif k == "lobe":
        f = {"kind": "lobe", "style": part.get("style", "curved"), "m": p[:2], "a": p[2], "rise": p[3] / RU, "d": p[4],
             "closed": part.get("closed", False), "solid": part.get("solid", False)}
        if f["style"] == "flat":
            f["roundness"] = abs(p[5]) / RU if len(p) > 5 else part.get("roundness", 0.0)
        elif f["style"] == "angled" and part.get("bend") is not None:
            f["bend"] = p[5] if len(p) > 5 else float(part["bend"])
    elif k == "ell":
        f = {"kind": "ell", "c": p[:2], "a": p[2], "b": p[3], "rot": p[4], "solid": part.get("solid", False)}
    elif k == "wave":
        f = {"kind": "wave", "style": part.get("style", "curved"), "c": p[:2], "a": p[2], "rise": p[3] / RU, "d": p[4],
             "hand": part.get("hand") or 1, "lobes": part.get("lobes", 2), "slant": p[5] / RU if len(p) > 5 else 0.0}
        if part.get("tail") is not None:
            f["tail"] = p[6] / RU if len(p) > 6 else float(part["tail"])
    elif k == "spiral":
        f = {"kind": "spiral", "c": p[:2], "r": p[2], "turns": p[3] / RU, "d": p[4], "hand": part.get("hand") or 1}
    else:
        raise ValueError(k)
    f.update(w)
    return normal(f)


def from_reading(parts: list) -> list:
    """Parts in the reading form the dials start from (loose units, y UP):
    dot [x, y(, r)]; seg [x1, y1, x2, y2]; lobe [mouth x, mouth y, half width,
    rise, faces] with style/closed/solid/roundness/bend; ell [x, y, half width,
    half height, turn]; wave [x, y, lobe half width, rise, runs] with
    style/lobes/hand/slant/tail; spiral [x, y, radius, turns, direction] with
    hand. ValueError for a part with a field this file does not build."""
    out = []
    for i, part in enumerate(parts):
        check_part_fields(part, f"part {i} ({part.get('kind')!r})")
        k, q = part["kind"], [float(v) for v in part["p"]]
        up = lambda x, y: [x, -y]
        if k == "dot":
            f = {"kind": "dot", "c": up(q[0], q[1]), "r": q[2] if len(q) > 2 else part.get("r", 0.0)}
        elif k == "seg":
            f = {"kind": "seg", "e0": up(q[0], q[1]), "e1": up(q[2], q[3])}
        elif k == "lobe":
            f = {"kind": "lobe", "style": part.get("style", "curved"), "m": up(q[0], q[1]), "a": q[2], "rise": q[3],
                 "d": q[4], "closed": part.get("closed", False), "solid": part.get("solid", False),
                 "roundness": part.get("roundness", 0.0), "bend": part.get("bend", 0.0)}
        elif k == "ell":
            f = {"kind": "ell", "c": up(q[0], q[1]), "a": q[2], "b": q[3], "rot": q[4] if len(q) > 4 else 0.0,
                 "solid": part.get("solid", False)}
        elif k == "wave":
            f = {"kind": "wave", "style": part.get("style", "curved"), "c": up(q[0], q[1]), "a": q[2], "rise": q[3],
                 "d": q[4], "hand": part.get("hand") or 1, "lobes": part.get("lobes", 2),
                 "slant": part.get("slant", q[5] if len(q) > 5 else 0.0), "tail": part.get("tail", 0.0)}
        elif k == "spiral":
            f = {"kind": "spiral", "c": up(q[0], q[1]), "r": q[2], "turns": q[3], "d": q[4], "hand": part.get("hand") or 1}
        else:
            raise ValueError(f"unknown part kind {k!r}")
        if part.get("weight", 1.0) != 1.0 and k != "dot":
            f["weight"] = float(part["weight"])
        g = normal(f)
        if g is not None:
            out.append(g)
    return out


def similar(F: list, s: float = 1.0, rot: float = 0.0, flip: bool = False, shift=(0.0, 0.0)) -> list:
    """Features under a similarity, in page terms (y up): flip across the
    horizontal axis, scale by s, turn counterclockwise by rot degrees, shift."""
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))

    def P(v):
        x, y = float(v[0]), -float(v[1])
        if flip:
            y = -y
        x, y = s * x, s * y
        x, y = c * x - sn * y, sn * x + c * y
        return np.array([x + shift[0], -(y + shift[1])])

    D = lambda d: ((-d) if flip else d) + rot
    out = []
    for f in F:
        g = dict(f)
        k = f["kind"]
        if k == "dot":
            g.update(c=P(f["c"]), r=s * f["r"])
        elif k == "seg":
            g.update(e0=P(f["e0"]), e1=P(f["e1"]))
        elif k == "lobe":
            g.update(m=P(f["m"]), a=s * f["a"], d=D(f["d"]) % 360.0)
        elif k == "ell":
            g.update(c=P(f["c"]), a=s * f["a"], b=s * f["b"], rot=D(f["rot"]) % 180.0)
        elif k == "wave":
            g.update(c=P(f["c"]), a=s * f["a"], d=D(f["d"]) % 360.0)
            if flip:
                g.update(hand=-f["hand"], slant=-f["slant"])
        elif k == "spiral":
            g.update(c=P(f["c"]), r=s * f["r"], d=D(f["d"]) % 360.0)
            if flip:
                g["hand"] = -f["hand"]
        out.append(normal(g))
    return [g for g in out if g is not None]


# ── runs, ends, reach ────────────────────────────────────────────────────────

def _chain(paths: list) -> np.ndarray:
    """Polylines that meet end to end, joined into one."""
    out = np.asarray(paths[0], float)
    for q in paths[1:]:
        q = np.asarray(q, float)
        opts = [(np.linalg.norm(out[-1] - q[0]), "ee"), (np.linalg.norm(out[-1] - q[-1]), "er"),
                (np.linalg.norm(out[0] - q[-1]), "se"), (np.linalg.norm(out[0] - q[0]), "sr")]
        _, how = min(opts)
        if how == "ee":
            out = np.vstack([out, q[1:]])
        elif how == "er":
            out = np.vstack([out, q[::-1][1:]])
        elif how == "se":
            out = np.vstack([q[:-1], out])
        else:
            out = np.vstack([q[::-1][:-1], out])
    return out


def runs(f: dict) -> list:
    """The feature's ink as runs: [(points, closed)], from the dials' paths."""
    k = f["kind"]
    if k == "dot":
        return []
    part, p = to_dials(f)
    pp = paths(part, p)
    if k == "wave":
        return [(_chain([q for q, _, _ in pp]), False)]
    pts = np.asarray(pp[0][0], float)
    if k == "ell" or (k == "lobe" and f.get("closed")):
        return [(pts[:-1], True)]
    return [(pts, False)]


def ends(f: dict) -> list:
    return [e for pts, closed in runs(f) if not closed for e in (pts[0], pts[-1])]


def points(f: dict) -> np.ndarray:
    if f["kind"] == "dot":
        return np.array([f["c"]])
    return np.vstack([pts for pts, _ in runs(f)])


def _diameter(P: np.ndarray) -> float:
    if len(P) < 2:
        return 0.0
    d = P[:, None, :] - P[None, :, :]
    return float(np.sqrt((d ** 2).sum(-1)).max())


def reach(f: dict) -> float:
    """The largest distance between two points of the feature's ink."""
    if f["kind"] == "dot":
        return 2.0 * f["r"]
    return _diameter(points(f))


def middle(f: dict) -> np.ndarray:
    """Where a placed feature is located: a seg's midpoint, a lobe's mouth, a centre."""
    k = f["kind"]
    if k == "seg":
        return (f["e0"] + f["e1"]) / 2
    if k == "lobe":
        return f["m"]
    return f["c"]


def _same_ink(f: dict, g: dict) -> bool:
    if f["kind"] != g["kind"] or f.get("style") != g.get("style") or bool(f.get("closed")) != bool(g.get("closed")) \
            or bool(f.get("solid")) != bool(g.get("solid")):
        return False
    if f["kind"] == "dot":
        return bool(np.linalg.norm(f["c"] - g["c"]) < 1e-9 and abs(f["r"] - g["r"]) < 1e-9)
    A, B = points(f), points(g)
    scale = max(reach(f), 1e-9)
    d = lambda X, Y: np.sqrt(((X[:, None, :] - Y[None, :, :]) ** 2).sum(-1)).min(axis=1).max()
    return bool(max(d(A, B), d(B, A)) < 1e-6 * scale)


def dedupe(F: list) -> list:
    """A feature drawn twice in the same place is drawn once."""
    out = []
    for f in F:
        if not any(_same_ink(f, g) for g in out):
            out.append(f)
    return out


# ── stepping ─────────────────────────────────────────────────────────────────

def fmt(v: float) -> str:
    s = f"{v:.4f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "", "-") else s


def qr(v: float, n: int) -> float:
    """A ratio stepped at 1/n."""
    return math.floor(v * n + 0.5) / n


def qa(v: float, n: int, mod: float = 360.0) -> float:
    """An angle stepped at 90/n degrees, in [0, mod)."""
    st = 90.0 / n
    k = math.floor((v % 360.0) / st + 0.5)
    return (k * st) % 360.0 % mod


def qs(v: float, n: int) -> float:
    """A signed angle stepped at 90/n degrees: an angled lobe's bend."""
    st = 90.0 / n
    return math.floor(v / st + 0.5) * st


def opening(rise: float) -> float:
    return 2.0 * math.degrees(math.atan(1.0 / rise))


def is_circle(f: dict, n: int) -> bool:
    return f["kind"] == "ell" and qr(f["b"] / f["a"], n) >= 1.0


def frames(f: dict, n: int) -> list:
    """The directions a feature offers as a host's frame, each with where the
    host is measured from and any setting that reads differently in it."""
    k = f["kind"]
    if k == "seg":
        d = heading(f["e1"] - f["e0"])
        return [(d, {"start": f["e0"]}), ((d + 180.0) % 360.0, {"start": f["e1"]})]
    if k == "lobe":
        return [(f["d"], {"start": f["m"]})]
    if k == "ell":
        if is_circle(f, n):
            return []
        return [(f["rot"] % 360.0, {"start": f["c"]}), ((f["rot"] + 180.0) % 360.0, {"start": f["c"]})]
    if k == "wave":
        L = f["lobes"] * f["a"]
        u = vec(f["d"])
        other = f["hand"] if f["lobes"] % 2 == 0 else -f["hand"]
        return [(f["d"], {"start": f["c"] - L * u, "hand": f["hand"]}),
                ((f["d"] + 180.0) % 360.0, {"start": f["c"] + L * u, "hand": other})]
    if k == "spiral":
        return [(f["d"], {"start": f["c"]})]
    return []


def settings(f: dict, n: int, hand=None) -> list:
    """The feature's own settings, stepped, as (name, value) sorted by name."""
    k = f["kind"]
    s = []
    if k in ("lobe", "wave"):
        if f["style"] == "angled":
            s.append(("opening", fmt(qa(opening(f["rise"]), n))))
        else:
            s.append(("rise", fmt(qr(f["rise"], n))))
    if k == "lobe" and f.get("bend") and qs(f["bend"], n) != 0.0:
        s.append(("bend", fmt(qs(f["bend"], n))))
    if k == "lobe":
        if f["style"] == "flat":
            s.append(("roundness", fmt(qr(f.get("roundness", 0.0), n))))
        if f.get("closed"):
            s.append(("closed", None))
        if f.get("solid"):
            s.append(("solid", None))
    elif k == "ell":
        s.append(("ratio", fmt(min(qr(f["b"] / f["a"], n), 1.0))))
        if f.get("solid"):
            s.append(("solid", None))
    elif k == "wave":
        s += [("hand", str(hand if hand is not None else f["hand"])), ("lobes", str(f["lobes"])),
              ("slant", fmt(qr(f["slant"], n)))]
        if f.get("tail") and qr(f["tail"], n) != 0.0:
            s.append(("tail", fmt(qr(f["tail"], n))))
    elif k == "spiral":
        s += [("hand", str(hand if hand is not None else f["hand"])), ("turns", fmt(qr(f["turns"], n)))]
    if f.get("weight", 1.0) != 1.0:
        s.append(("weight", fmt(qr(f["weight"], n))))
    return sorted(s)


def own_token(f: dict, n: int, hand=None) -> str:
    name = f["kind"] + ("." + f["style"] if f["kind"] in ("lobe", "wave") else "")
    return name + "(" + ",".join(a if b is None else f"{a}={b}" for a, b in settings(f, n, hand)) + ")"


def placed_turn(f: dict, D: float, n: int) -> tuple:
    """(turn against the host, hand as it reads at that turn)."""
    k = f["kind"]
    if k == "seg":
        return qa(heading(f["e1"] - f["e0"]) - D, n, 180.0), None
    if k == "lobe":
        return qa(f["d"] - D, n), None
    if k == "ell":
        return (None, None) if is_circle(f, n) else (qa(f["rot"] - D, n, 180.0), None)
    if k == "wave":
        t = qa(f["d"] - D, n)
        if f["lobes"] % 2 == 0:
            return t % 180.0, f["hand"]
        return (t - 180.0, -f["hand"]) if t >= 180.0 else (t, f["hand"])
    if k == "spiral":
        return qa(f["d"] - D, n), None
    return None, None


# ── the canonical description ────────────────────────────────────────────────

def _extent(F: list) -> float:
    return _diameter(np.vstack([points(f) for f in F])) if F else 0.0


#: Opt-in, as tools/ul_keys.py's (`--no-size-point`, or `no_size_point(True)`): a placed run stepped to no
#: size is written as the Point it becomes. Off by default. The fluency bundle names the switch it was built
#: with in index.json (`scheme.switches`). CHANGED 25 Dec 2026: copied in, so the bundle's constructions key
#: here at every stepping it counts.
NO_SIZE_POINT = False


def no_size_point(on: bool = True) -> bool:
    """Switch the run stepped to no size, written as a Point, on or off for
    this process. Returns the setting before."""
    global NO_SIZE_POINT
    prev, NO_SIZE_POINT = NO_SIZE_POINT, bool(on)
    return prev


def _no_size_as_point(g: dict, U: float, n: int) -> dict:
    """A placed run whose size against the host's reach U steps to 0 at
    stepping n, as the Point it becomes at the run's middle, when the switch is
    on; the feature as it is otherwise."""
    if NO_SIZE_POINT and g["kind"] != "dot" and qr(reach(g) / U, n) == 0.0:
        return {"kind": "dot", "c": middle(g), "r": 0.0}
    return g


def _write(F: list, i: int, D: float, var: dict, U: float, n: int) -> str:
    u, left = vec(D), vec(D + 90.0)
    A = var["start"]
    host = own_token(F[i], n, var.get("hand"))
    own = reach(F[i]) / U
    if abs(own - 1.0) > 1e-9:                    # a host with no reach of its own: a point
        host += f"*{fmt(qr(own, n))}"
    placed = set()
    for j, g in enumerate(F):
        if j == i:
            continue
        g = _no_size_as_point(g, U, n)
        v = middle(g) - A
        turn, hand = placed_turn(g, D, n)
        tok = own_token(g, n, hand) + f"@{fmt(qr(float(v @ u) / U, n))},{fmt(qr(float(v @ left) / U, n))}"
        if turn is not None:
            tok += f"^{fmt(turn)}"
        placed.add(tok + f"*{fmt(qr(reach(g) / U, n))}")
    return " + ".join([host] + sorted(placed))


def describe(F: list, n: int = STEPPING) -> tuple:
    """(description, page turn of its frame, host reach, where the host is
    measured from) for features in any order. The description is the same for
    every turned copy."""
    F = dedupe([f for f in F if f is not None])
    if not F:
        raise ValueError("no features")
    rs = [reach(f) for f in F]
    big = max(rs)
    ext = None
    best = None
    for i, f in enumerate(F):
        if rs[i] < big - big / (2 * n) - 1e-12:
            continue
        U = rs[i]
        if U < 1e-9:
            ext = _extent(F) if ext is None else ext
            U = ext if ext > 1e-9 else 1.0
        fr = frames(f, n)
        if not fr:
            A = middle(f)
            ds = []
            for j, g in enumerate(F):
                if j == i:
                    continue
                v = middle(g) - A
                if qr(float(np.linalg.norm(v)) / U, n) > 0:     # at least one step away, as the string writes it
                    ds.append(heading(v))
                ds += [d for d, _ in frames(g, n)]
            fr = [(d, {"start": A}) for d in (ds or [0.0])]
        for D, var in fr:
            cand = (_write(F, i, D, var, U, n), qa(D, n))
            if best is None or cand < best[:2]:
                best = (cand[0], cand[1], U, var["start"])
    return best


# ── parsing and rebuilding ───────────────────────────────────────────────────

_TOKEN = re.compile(r"^(?P<kind>[a-z]+)(?:\.(?P<style>[a-z]+))?\((?P<set>[^)]*)\)"
                    r"(?:@(?P<along>-?[\d.]+),(?P<across>-?[\d.]+))?(?:\^(?P<turn>-?[\d.]+))?(?:\*(?P<size>-?[\d.]+))?$")


def parse_token(tok: str) -> dict:
    """One feature token, `kind[.style](settings)[@along,across][^turn][*size]`,
    its kind, style and settings read as tools/ul_keys.py reads them.
    ValueError for a token that tool refuses, and for a setting this file does
    not build yet (see PARTS)."""
    m = _TOKEN.match(tok.strip())
    if not m:
        raise ValueError(f"not a feature token: {tok!r}")
    kind, style, where = m["kind"], m["style"], repr(tok.strip())
    if kind not in KINDS:
        raise ValueError(f"{where}: `{kind}` is not a feature kind; the kinds are {', '.join(KINDS)}")
    if kind in STYLES and style not in STYLES[kind]:
        raise ValueError(f"{where}: a {kind} is written with one of its styles, {', '.join(STYLES[kind])}, "
                         f"as `{kind}.curved(rise=1)`")
    if kind not in STYLES and style is not None:
        raise ValueError(f"{where}: a {kind} has no style; write `{kind}(...)`")
    s = {}
    for item in filter(None, (x.strip() for x in m["set"].split(","))):
        name, eq, value = item.partition("=")
        name, value = name.strip(), value.strip()
        if name not in ALL_SETTINGS:
            raise ValueError(f"{where}: `{name}` is not a setting of any feature kind. The settings a {kind} "
                             f"carries: {', '.join(SETTINGS_OF[kind])}")
        if name in FLAGS:
            s[name] = True
            continue
        if not eq:
            raise ValueError(f"{where}: `{name}` takes a value")
        if not _NUM.fullmatch(value):
            raise ValueError(f"{where}: `{name}` takes a number, and `{value}` is not one")
        v = float(value)
        if name == "hand" and value not in ("1", "-1"):
            raise ValueError(f"{where}: `hand` is 1 or -1")
        if name == "lobes" and (v != int(v) or v < 1):
            raise ValueError(f"{where}: `lobes` is a whole number of one or more")
        if name == "opening" and v <= 0:
            raise ValueError(f"{where}: `opening` is more than 0 degrees")
        s[name] = value
    if kind in ("lobe", "wave") and "rise" not in s and "opening" not in s:
        raise ValueError(f"{where}: a {kind} needs its rise or its opening")
    nb = not_built(kind, style, s.get)
    if nb:
        raise _refuse_not_built(nb, where)
    out = {"kind": m["kind"], "style": m["style"], "settings": s,
           "size": float(m["size"]) if m["size"] is not None else 1.0}
    if m["along"] is not None:
        out["placement"] = {"along": float(m["along"]), "across": float(m["across"]),
                            "turn": None if m["turn"] is None else float(m["turn"]), "size": out["size"]}
    return out


def parse(construction: str) -> dict:
    """A construction string as {n, z, t, desc, features: [tokens]}."""
    head, _, desc = construction.partition("|")
    fields = head.split()
    if not fields or fields[0] != f"v{SCHEME}":
        raise ValueError(f"not a scheme-{SCHEME} construction string: {construction!r}")
    out = {"n": STEPPING, "z": 1.0, "t": 0.0}
    for fld in fields[1:]:
        # CHANGED 25 Dec 2026: a header field this file cannot name is refused, as tools/ul_keys.py refuses it,
        # rather than read past (a `t0` carried as `*0` had read as the default turn)
        letter, value = fld[0], fld[1:]
        if letter not in "nzt" or not value:
            raise ValueError(f"`{fld}` is not a header field; the header holds the stepping n, the size z and the "
                             f"page turn t: {construction!r}")
        if letter == "n" and not re.fullmatch(r"\d+", value):
            raise ValueError(f"the stepping `{fld}` is not a whole number of one or more: {construction!r}")
        if letter != "n" and not _NUM.fullmatch(value):
            raise ValueError(f"`{fld}`: the {'size' if letter == 'z' else 'page turn'} is a number: {construction!r}")
        if letter == "z" and float(value) <= 0:
            raise ValueError(f"the size `{fld}` is the host's reach, more than 0: {construction!r}")
        out[letter] = int(value) if letter == "n" else float(value)
    if out["n"] < 1 or not (math.isfinite(out["z"]) and math.isfinite(out["t"])):
        raise ValueError(f"the stepping n is a whole number from 1 up, and the size z and turn t are finite: "
                         f"{construction!r}")
    out["desc"] = desc.strip()
    # CHANGED 24 Dec 2026 (integration): the features are read apart at a `+` with any spacing around it, as
    # tools/ul_keys.py reads them (its _SEP), so a string written with loose spacing reads to the same
    # construction under both keyers; a canonical string reads exactly as before
    toks = re.split(r"\s*\+\s*", out["desc"])
    out["features"] = [parse_token(t) for t in toks]
    # CHANGED 26 Dec 2026: the host carries no placement and no turn, and every placed feature carries its size,
    # as KEYS.md's grammar writes them (host := kind[.style](settings)[*size]; placed := ...@along,across[^turn]*size)
    # and tools/ul_keys.py refuses otherwise. A host written with `@along,across` or `^turn` had been read as if
    # unplaced and the string normalised, and a placed feature with no `*size` had been read at size 1.
    first = _TOKEN.match(toks[0].strip())
    if first["along"] is not None or first["turn"] is not None:
        mark = "`@along,across`" if first["along"] is not None else "`^turn`"
        raise ValueError(f"the first feature is the host, measured from the origin in the direction `t`, so it "
                         f"carries no {mark}; write the host first with no placement (its size may follow as "
                         f"`*size`), then the features placed against it: {construction!r}")
    if any("placement" not in t for t in out["features"][1:]):
        raise ValueError(f"every feature after the host is placed against it, "
                         f"kind[.style](settings)@along,across[^turn]*size: {construction!r}")
    if any(_TOKEN.match(t.strip())["size"] is None for t in toks[1:]):
        raise ValueError(f"a placed feature carries its size against the host, `*size` (`*0` for a point, `*1` "
                         f"for the host's own reach): {construction!r}")
    return out


def _unit(f: dict) -> float:
    r = reach(f)
    return r if r > 1e-12 else 1.0


def build(tok: dict, anchor, D: float, R: float, host: bool) -> dict:
    """One feature from its token, its anchor, direction and reach."""
    k, st, s = tok["kind"], tok["style"], tok["settings"]
    A = _pt(anchor)
    hand = int(s.get("hand", 1))
    rise = None
    if "opening" in s:
        o = float(s["opening"])
        rise = 1.0 / math.tan(math.radians(o) / 2) if o < 180 else 0.0
    elif "rise" in s:
        rise = float(s["rise"])
    w = {"weight": float(s["weight"])} if "weight" in s else {}
    if k == "dot":
        return {"kind": "dot", "c": A, "r": R / 2}
    if k == "seg":
        u = vec(D)
        return normal({"kind": "seg", "e0": A, "e1": A + R * u} if host else
                      {"kind": "seg", "e0": A - R / 2 * u, "e1": A + R / 2 * u})
    if k == "lobe":
        f = normal({"kind": "lobe", "style": st, "m": A, "a": 1.0, "rise": rise, "d": D, "closed": "closed" in s,
                    "solid": "solid" in s, "roundness": float(s.get("roundness", 0.0)),
                    "bend": float(s.get("bend", 0.0)), **w})
        if f["kind"] == "lobe":
            f["a"] = R / _unit(f)
        return f
    if k == "ell":
        a = R / 2
        return normal({"kind": "ell", "c": A, "a": a, "b": float(s.get("ratio", 1.0)) * a, "rot": D,
                       "solid": "solid" in s})
    if k == "wave":
        f = normal({"kind": "wave", "style": st, "c": A, "a": 1.0, "rise": rise, "d": D, "hand": hand,
                    "lobes": int(s.get("lobes", 2)), "slant": float(s.get("slant", 0.0)),
                    "tail": float(s.get("tail", 0.0)), **w})
        if f["kind"] == "wave":
            f["a"] = R / _unit(f)
            if host:
                f["c"] = A + f["lobes"] * f["a"] * vec(D)
        return f
    if k == "spiral":
        f = normal({"kind": "spiral", "c": A, "r": 1.0, "turns": float(s.get("turns", 1.0)), "d": D, "hand": hand})
        f["r"] = R / _unit(f)
        return f
    raise ValueError(f"unknown kind {k!r}")


def rebuild(desc: str, n: int = STEPPING, t: float = 0.0, z: float = 1.0) -> list:
    """The features a description writes out, host measured from the origin."""
    toks = [parse_token(x) for x in re.split(r"\s*\+\s*", desc.strip())]   # any spacing around `+`, as parse()
    u, left = vec(t), vec(t + 90.0)
    F = [build(toks[0], (0.0, 0.0), t, toks[0]["size"] * z, True)]
    for tok in toks[1:]:
        p = tok["placement"]
        at = z * (p["along"] * u + p["across"] * left)
        F.append(build(tok, at, t + (p["turn"] or 0.0), p["size"] * z, False))
    return [f for f in F if f is not None]


def construction_string(F: list, n: int = STEPPING, unit_size: bool = True) -> str:
    desc, t, z, _ = describe(F, n)
    return f"v{SCHEME} n{n} z{fmt(1.0 if unit_size else qr(z, n))} t{fmt(t)} | {desc}"


READINGS = 64                 # readings of a written string before its cycle must have closed


def canonical(construction: str) -> str:
    """A written construction string read back to the one string its features
    give: the features are rebuilt at the written page turn and described
    again. A page turn the symbol's own symmetry reaches from a smaller one (a
    Line at t180 is the Line at t0, a Circle at t90 the Circle at t0), parts
    listed in another order, a host other than the one that sorts first, or a
    setting the feature does not carry all come back to the string the same
    features give when built from parts. The size `z` is kept as written,
    stepped.

    The settings a string writes are stepped, and the features they rebuild
    may describe another string: a host with no direction of its own may take
    another frame once the placed features sit on the lattice. The reading is
    then repeated until it returns a string already read, and the string of
    that cycle that sorts first is the construction string, so a construction
    string reads back to itself."""
    c = parse(construction)
    n = c["n"]
    z = f"z{fmt(qr(c['z'], n))}"
    seen = [" ".join(construction.split())]          # a string that reads back to itself is read once
    while True:
        desc, t, _, _ = describe(rebuild(c["desc"], n, c["t"], 1.0), n)
        s = f"v{SCHEME} n{n} {z} t{fmt(t)} | {desc}"
        if s in seen:
            return min(seen[seen.index(s):])
        seen.append(s)
        if len(seen) > READINGS:
            raise ValueError(f"a string read {READINGS} times without returning to one it had met: the next "
                             f"construction is a reading of it that settles ({construction})")
        c = parse(s)


# ── standings: how two features stand ────────────────────────────────────────

def _segs(F_runs):
    S = [np.stack([pts[:-1], pts[1:]], 1) if not closed else np.stack([pts, np.roll(pts, -1, 0)], 1)
         for pts, closed in F_runs]
    return np.concatenate(S) if S else np.zeros((0, 2, 2))


def _dist_to(P: np.ndarray, S: np.ndarray) -> np.ndarray:
    """Distance from each point to the nearest of the segments."""
    if len(S) == 0:
        return np.full(len(P), np.inf)
    a, b = S[:, 0], S[:, 1]
    ab = b - a
    L2 = np.maximum((ab ** 2).sum(-1), 1e-18)
    t = np.clip(((P[:, None, :] - a[None]) * ab[None]).sum(-1) / L2[None], 0, 1)
    q = a[None] + t[..., None] * ab[None]
    return np.sqrt(((P[:, None, :] - q) ** 2).sum(-1)).min(axis=1)


def _crossings(SA: np.ndarray, SB: np.ndarray) -> np.ndarray:
    if len(SA) == 0 or len(SB) == 0:
        return np.zeros((0, 2))
    p, r = SA[:, 0][:, None], (SA[:, 1] - SA[:, 0])[:, None]
    q, s = SB[:, 0][None], (SB[:, 1] - SB[:, 0])[None]
    cr = lambda x, y: x[..., 0] * y[..., 1] - x[..., 1] * y[..., 0]
    den = cr(r, s)
    ok = np.abs(den) > 1e-12
    den = np.where(ok, den, 1.0)
    t = cr(q - p, s) / den
    w = cr(q - p, r) / den
    hit = ok & (t >= 0) & (t <= 1) & (w >= 0) & (w <= 1)
    P = (p + t[..., None] * r)[hit]
    return np.unique(np.round(P, 9), axis=0) if len(P) else np.zeros((0, 2))


def _clusters(P: np.ndarray, tol: float) -> list:
    groups = []
    for x in P:
        for g in groups:
            if np.linalg.norm(g[0] - x) <= tol:
                g.append(x)
                break
        else:
            groups.append([x])
    return groups


def _inside(P: np.ndarray, poly: np.ndarray) -> np.ndarray:
    x, y = P[:, 0][:, None], P[:, 1][:, None]
    x1, y1 = poly[:, 0][None], poly[:, 1][None]
    x2, y2 = np.roll(poly[:, 0], -1)[None], np.roll(poly[:, 1], -1)[None]
    cond = (y1 > y) != (y2 > y)
    xs = x1 + (y - y1) * (x2 - x1) / np.where(y2 - y1 == 0, 1e-18, y2 - y1)
    return ((cond & (x < xs)).sum(1) % 2) == 1


def _resample(pts: np.ndarray, closed: bool, h: float) -> np.ndarray:
    P = np.vstack([pts, pts[:1]]) if closed else pts
    seg = np.sqrt((np.diff(P, axis=0) ** 2).sum(1))
    s = np.r_[0, np.cumsum(seg)]
    if s[-1] < 1e-12:
        return P[:1]
    m = max(2, int(math.ceil(s[-1] / h)) + 1)
    q = np.linspace(0, s[-1], m)
    if closed:
        q = q[:-1]
    return np.c_[np.interp(q, s, P[:, 0]), np.interp(q, s, P[:, 1])]


def _closed_poly(f: dict):
    for pts, closed in runs(f):
        if closed:
            return pts
    return None


def stand(f: dict, g: dict, tol: float) -> dict:
    """How two features stand. Counts: f fused (end meets end, or a shared
    stretch of run), t> an end of the first on the second's run, t< the
    reverse, t= runs touching without an end, x crossing, ov two closed runs
    crossing (overlapping), in> the first inside the second, in< the reverse.
    Nothing at all is apart."""
    out = {}
    add = lambda k, v=1: out.__setitem__(k, out.get(k, 0) + v)
    if f["kind"] == "dot" or g["kind"] == "dot":
        if f["kind"] == "dot" and g["kind"] == "dot":
            if np.linalg.norm(f["c"] - g["c"]) <= f["r"] + g["r"] + tol:
                add("f")
            return out
        dot, other, mark = (f, g, ">") if f["kind"] == "dot" else (g, f, "<")
        if _dist_to(dot["c"][None], _segs(runs(other)))[0] <= dot["r"] + tol:
            add("t" + mark)
        else:
            poly = _closed_poly(other)
            if poly is not None and _inside(dot["c"][None], poly)[0]:
                out["in" + mark] = 1
        return out
    RA, RB = runs(f), runs(g)
    SA, SB = _segs(RA), _segs(RB)
    EA, EB = ends(f), ends(g)
    allends = EA + EB
    near_end = lambda x: any(np.linalg.norm(x - e) <= tol for e in allends)
    raw = _crossings(SA, SB)
    keep = np.array([x for x in raw if not near_end(x)]) if len(raw) else np.zeros((0, 2))
    both_closed = all(c for _, c in RA) and all(c for _, c in RB)
    for grp in _clusters(keep, tol):
        if len(grp) >= 2:
            add("t=")
        else:
            add("ov" if both_closed else "x")
    used = set()
    for a, ea in enumerate(EA):
        for b, eb in enumerate(EB):
            if b not in used and np.linalg.norm(ea - eb) <= tol:
                add("f")
                used.add(b)
                break
        else:
            if _dist_to(ea[None], SB)[0] <= tol:
                add("t>")
    for b, eb in enumerate(EB):
        if b in used:
            continue
        if _dist_to(eb[None], SA)[0] <= tol:
            add("t<")
    # a stretch of one run lying along the other, looked for from either run
    h = tol / 4

    def stretch(R, S):
        for pts, closed in R:
            close = _dist_to(_resample(pts, closed, h), S) <= tol / 2
            run = best = 0
            for c in (np.r_[close, close] if closed else close):
                run = run + 1 if c else 0
                best = max(best, run)
            if best * h >= 3 * tol:
                return True
        return False
    if stretch(RA, SB) or stretch(RB, SA):
        add("f")
    if not out:                                  # the nearest approach, read from either run
        dmin = min(min(_dist_to(_resample(p, c, tol / 2), SB).min() for p, c in RA),
                   min(_dist_to(_resample(p, c, tol / 2), SA).min() for p, c in RB))
        if dmin <= tol:
            add("t=")
    if not out:
        pa, pb = _closed_poly(g), _closed_poly(f)
        if pa is not None and _inside(points(f), pa).all():
            out["in>"] = 1
        elif pb is not None and _inside(points(g), pb).all():
            out["in<"] = 1
    return out


_ORDER = ("f", "t>", "t<", "t=", "x", "ov", "in>", "in<")
_FLIP = {"t>": "t<", "t<": "t>", "in>": "in<", "in<": "in>"}


def stand_code(st: dict, swap: bool = False) -> str:
    if swap:
        st = {_FLIP.get(k, k): v for k, v in st.items()}
    parts = []
    for k in _ORDER:
        if k in st:
            parts.append(k if k.startswith("in") else f"{k}{st[k]}")
    return "+".join(parts) or "ap"


STAND_WORDS = {"f": "fused", "t>": "touching", "t<": "touching", "t=": "touching", "x": "crossing",
               "ov": "overlapping", "in>": "inside", "in<": "inside"}


def feature_form(f: dict) -> str:
    s = f["kind"] + ("." + f["style"] if f["kind"] in ("lobe", "wave") else "")
    if f.get("closed"):
        s += "+closed"
    if f.get("solid"):
        s += "+solid"
    if f["kind"] == "wave":
        s += f"+lobes{f['lobes']}"
    return s


def topo(f: dict) -> str:
    if f["kind"] == "dot":
        return "point"
    if f.get("solid"):
        return "fill"
    if f["kind"] == "ell" or f.get("closed"):
        return "loop"
    return "run"


CANON_EXACT = True            # the structure and connectivity tables are written under their first ordering, for any number of features
CANON_BUDGET = 1_000_000      # search nodes before a table is named as the next construction (none of the bundle's comes near)


def _first_ordering(forms: list, R: list, budget: int = CANON_BUDGET) -> list:
    """The ordering of features whose relation table writes first: features
    sorted by form, those of one form permuted among themselves, the table
    read row by row above its diagonal (R[i][j] is how feature i stands to j).

    The positions are filled one at a time. Once a feature takes a position,
    its row is the smallest the features still free can give it: each block of
    like positions takes their values in order, which splits the block into
    cells of features standing alike to it. Every feature of the first cell
    whose row comes out smallest is followed on, and the orderings that write
    first are kept. Two features that stand alike to every other feature and
    to each other are interchangeable, and so are two choices that an
    automorphism of the table already found carries one onto the other while
    fixing the positions filled; each is followed once. The ordering found is
    the one an exhaustive search over every permutation of like features
    finds, however many there are."""
    N = len(forms)
    order = sorted(range(N), key=lambda i: forms[i])
    cells = [list(g) for _, g in itertools.groupby(order, key=lambda i: forms[i])]
    twin = list(range(N))                      # the first feature each one is interchangeable with
    for cell in cells:
        for a, x in enumerate(cell):
            if twin[x] != x:
                continue
            for y in cell[a + 1:]:
                if twin[y] == y and R[x][y] == R[y][x] and all(
                        R[x][z] == R[y][z] and R[z][x] == R[z][y] for z in range(N) if z != x and z != y):
                    twin[y] = x
    st = {"seq": None, "rows": None, "gens": [], "nodes": 0}

    def refine(c, rest):
        row, out = [], []
        for cell in rest:
            for v, g in itertools.groupby(sorted(cell, key=lambda x: R[c][x]), key=lambda x: R[c][x]):
                g = list(g)
                out.append(g)
                row += [v] * len(g)
        return tuple(row), out

    def same_orbit(c, done, P):
        act = [g for g in st["gens"] if all(g[p] == p for p in P)]
        if not act:
            return False
        seen, todo = {c}, [c]
        while todo:
            x = todo.pop()
            for g in act:
                if g[x] not in seen:
                    seen.add(g[x])
                    todo.append(g[x])
        return any(e in seen for e in done)

    def leaf(P, rows):
        if st["seq"] is None or rows < st["rows"]:
            st["seq"], st["rows"] = P, rows
        elif rows == st["rows"]:
            g = [0] * N
            for a in range(N):
                g[st["seq"][a]] = P[a]
            if all(R[g[i]][g[j]] == R[i][j] for i in range(N) for j in range(N) if i != j):
                st["gens"].append(g)

    def go(P, cells, rows):
        st["nodes"] += 1
        if st["nodes"] > budget:
            raise ValueError(f"the first ordering of a table of {N} features took more than {budget} search nodes: "
                             f"the next construction is a canonical labelling that reaches it in fewer")
        if not cells:
            leaf(P, rows)
            return
        first, rest = cells[0], cells[1:]
        reps, cand = set(), []
        for c in sorted(first):
            if twin[c] not in reps:
                reps.add(twin[c])
                cand.append(c)
        tried = []
        for c in cand:
            r, nxt = refine(c, ([[x for x in first if x != c]] if len(first) > 1 else []) + rest)
            tried.append((r, c, nxt))
        low = min(t[0] for t in tried)
        rows = rows + (low,)
        if st["rows"] is not None and rows > st["rows"][:len(rows)]:
            return
        done = []
        for r, c, nxt in tried:
            if r != low or (done and same_orbit(c, done, P)):
                continue
            done.append(c)
            go(P + [c], nxt, rows)

    go([], cells, ())
    return st["seq"]


def _canon(forms: list, rel) -> str:
    """The relation table under the ordering of features that writes first,
    features written the same way permuted among themselves."""
    N = len(forms)
    head = ", ".join(sorted(forms))
    if N < 2:
        return head + " : "
    R = [[rel(i, j) if i != j else "" for j in range(N)] for i in range(N)]
    seq = _first_ordering(forms, R)
    return head + " : " + " ".join(f"{a}.{b}={R[seq[a]][seq[b]]}" for a in range(N) for b in range(a + 1, N))


def _scale(F: list) -> float:
    """The host's reach, or the symbol's extent when the host has none, or 1."""
    U = max(reach(f) for f in F)
    if U < 1e-9:
        U = _extent(F)
    return U if U > 1e-9 else 1.0


def standings(F: list, n: int) -> dict:
    """Every pair's standing, at the stepping's tolerance (one ratio step of the host's reach)."""
    tol = _scale(F) / n
    S = {}
    for i, j in itertools.combinations(range(len(F)), 2):
        S[(i, j)] = stand(F[i], F[j], tol)
    return S


def structure_strings(F: list, n: int) -> tuple:
    """(structure, connectivity) grain strings of features."""
    S = standings(F, n)
    forms = [feature_form(f) for f in F]
    rel = lambda i, j: stand_code(S[(i, j)]) if i < j else stand_code(S[(j, i)], swap=True)
    contact = lambda i, j: "1" if any(k in S[(min(i, j), max(i, j))] for k in ("f", "t>", "t<", "t=", "x", "ov")) else "0"
    return _canon(forms, rel), _canon([topo(f) for f in F], contact)


# ── the key ──────────────────────────────────────────────────────────────────

def grain_strings(construction: str) -> dict:
    """The six grain strings of a construction string, each computed from the
    next finer one."""
    c = parse(construction)
    n, z, t, desc = c["n"], c["z"], c["t"], c["desc"]
    hdr = f"v{SCHEME} n{n}"
    G = {"exact": f"{hdr} z{fmt(z)} t{fmt(t)} | {desc}", "turn": f"{hdr} z{fmt(z)} | {desc}"}
    F = rebuild(desc, n)
    m = min(describe(F, n)[0], describe(similar(F, flip=True), n)[0])
    G["mirror"] = f"{hdr} z{fmt(z)} | {m}"
    G["scale"] = f"{hdr} | {m}"
    st, cn = structure_strings(rebuild(m, n), n)
    G["structure"] = f"{hdr} | {st}"
    G["connectivity"] = f"{hdr} | {cn}"
    return G


def key_of_string(construction: str) -> dict:
    """The key of a construction string: anyone recomputes it from the string.
    The string is first read back to its canonical form, so every way of
    writing one construction gives one key; `written` is returned beside
    `construction` when the two differ."""
    written = " ".join(construction.split())
    construction = canonical(construction)
    c = parse(construction)
    G = grain_strings(construction)
    blocks = [block(g, G[g], L) for g, L in GRAINS]
    head = f"{SCHEME}.{c['n']}"
    key = head + "-" + "-".join(blocks)
    path = [{"grain": g, "prefix": head + "-" + "-".join(blocks[:i + 1])} for i, (g, _) in enumerate(GRAINS)]
    out = {"key": key, "construction": G["exact"], "stepping": c["n"], "category_path": path, "grain_strings": G}
    if written != G["exact"]:
        out["written"] = written
    return out


def block_collisions(keyed: list) -> dict:
    """How often a block's digits coincide for two different grain strings,
    among keyed constructions at one stepping (`keyed`: results of `key` or
    `key_of_string`, all at that stepping).

    For each grain: the distinct grain strings; the distinct values of the
    block; `pairs_sharing_digits`, the pairs of distinct grain strings whose
    blocks have the same digits (under any coarser prefix); `pairs_sharing_prefix`,
    those of them under the same coarser prefix as well, so that two
    constructions that differ at this grain are written with one key prefix
    through it; `rate`, the first over all pairs; and `uniform_rate`, the share
    a uniform hash of the block's length gives, 16 to the minus digits."""
    out = {}
    for i, (g, L) in enumerate(GRAINS):
        seen = {}
        for k in keyed:
            s = k["grain_strings"][g]
            if s not in seen:
                b = k["key"].split("-")
                seen[s] = (b[i + 1], "-".join(b[:i + 1]))
        m = len(seen)
        by_block, by_prefix = {}, {}
        for blk, parent in seen.values():
            by_block[blk] = by_block.get(blk, 0) + 1
            by_prefix[(parent, blk)] = by_prefix.get((parent, blk), 0) + 1
        pairs = m * (m - 1) // 2
        shared = sum(v * (v - 1) // 2 for v in by_block.values())
        same = sum(v * (v - 1) // 2 for v in by_prefix.values())
        out[g] = {"digits": L, "grain_strings": m, "block_values": len(by_block), "pairs": pairs,
                  "pairs_sharing_digits": shared, "pairs_sharing_prefix": same,
                  "rate": round(shared / pairs, 8) if pairs else 0.0,
                  "uniform_rate": float(f"{16.0 ** -L:.6g}"),
                  "uniform_pairs_expected": round(pairs * 16.0 ** -L, 4)}
    return out


def collision_report(constructions: list, steppings=(24, 12, 6)) -> dict:
    """Block collisions among constructions (canonical strings, any stepping),
    each rebuilt at its own page turn and unit size and keyed again at every
    stepping in `steppings`."""
    feats = [features_of(canonical(c)) for c in constructions]
    out = {}
    for n in steppings:
        keyed = [key(F, n) for F in feats]
        out[str(n)] = {"constructions": len(feats), "keys": len({k["key"] for k in keyed}),
                       "blocks": block_collisions(keyed)}
    return out


def key(F: list, n: int = STEPPING, unit_size: bool = True) -> dict:
    """The key of features (in any order)."""
    return key_of_string(construction_string(F, n, unit_size))


# ── a construction string as settings and standings ──────────────────────────

def features_of(construction: str) -> list:
    """The features a construction string writes, at its own turn and unit size."""
    c = parse(construction)
    return rebuild(c["desc"], c["n"], c["t"], 1.0)


def settings_of(construction: str) -> dict:
    """A construction string as structured settings."""
    c = parse(construction)
    feats = []
    for i, t in enumerate(c["features"]):
        d = {"role": "host" if i == 0 else "placed", "kind": t["kind"]}
        if t["style"]:
            d["style"] = t["style"]
        d["settings"] = {a: (True if b is True else _num(b)) for a, b in t["settings"].items()}
        if "placement" in t:
            d["placement"] = {k: v for k, v in t["placement"].items() if v is not None}
        elif t["size"] != 1.0:
            d["size"] = t["size"]
        feats.append(d)
    return {"stepping": c["n"], "ratio_step": fmt(1.0 / c["n"]), "angle_step_degrees": fmt(90.0 / c["n"]),
            "size": c["z"], "turn": c["t"], "features": feats}


def _num(s: str):
    v = float(s)
    return int(v) if v == int(v) else v


def standings_of(construction: str) -> list:
    """How each pair of the construction's features stands, in the string's order."""
    c = parse(construction)
    F = rebuild(c["desc"], c["n"])
    S = standings(F, c["n"])
    out = []
    for (i, j), st in S.items():
        words = sorted({STAND_WORDS[k] for k in st}) or ["apart"]
        out.append({"features": [i, j], "stand": words, "code": stand_code(st)})
    return out


# ── checking a key someone else computed ─────────────────────────────────────

_KEY = re.compile(r"^(\d+)\.(\d+)((?:-[" + DIGITS + r"]+)+)$")


def read_key(text: str) -> tuple:
    """A key, or a prefix of one, as (scheme, stepping, blocks). A prefix is
    the header and the first one to five blocks. A concept key (stepping 0)
    has two blocks of eight digits. ValueError when the text is neither."""
    k = text.strip().upper()
    m = _KEY.match(k)
    if not m:
        raise ValueError(f"not a key: {text!r} (a key is 1.<stepping> and blocks in the digits {DIGITS})")
    scheme, n, blocks = int(m[1]), int(m[2]), m[3][1:].split("-")
    if scheme != SCHEME:
        raise ValueError(f"{text!r} is a scheme {scheme} key; this file computes scheme {SCHEME}")
    lengths = [8, 8] if n == 0 else [L for _, L in GRAINS]
    if (n == 0 and len(blocks) != 2) or len(blocks) > len(lengths) \
            or any(len(b) != L for b, L in zip(blocks, lengths)):
        want = "two blocks of 8 digits" if n == 0 else "blocks of " + ", ".join(str(L) for _, L in GRAINS) + " digits"
        raise ValueError(f"{text!r}: a {'concept ' if n == 0 else ''}key has {want}")
    return scheme, n, blocks


#: how many numbers `p` holds for each kind of part, at the least
P_LENGTH = {"dot": 2, "seg": 4, "lobe": 5, "ell": 4, "wave": 5, "spiral": 5}
PARTS_FORM = 'a JSON list of parts, each an object with a "kind" and a list "p", such as [{"kind": "seg", "p": [0, 0, 1, 0]}]'


def read_parts(parts) -> list:
    """Parts in reading form, as JSON text or as a list, read into features by
    from_reading. ValueError for anything that is not a list of parts whose
    numbers are finite and long enough for their kind."""
    if isinstance(parts, str):
        try:
            parts = json.loads(parts)
        except json.JSONDecodeError:
            raise ValueError(f"neither a scheme-{SCHEME} construction string (v{SCHEME} n24 ...) nor {PARTS_FORM}: "
                             f"{parts[:80]!r}") from None
    if not isinstance(parts, list) or not all(isinstance(p, dict) and "kind" in p for p in parts):
        raise ValueError(f"parts are {PARTS_FORM}")
    for i, part in enumerate(parts):
        try:
            if not isinstance(part.get("p"), (list, tuple)):
                raise TypeError
            q = [float(v) for v in part["p"]]
        except (TypeError, ValueError):
            raise ValueError(f"part {i} ({part['kind']!r}): p is a list of numbers") from None
        if not all(math.isfinite(v) for v in q):
            raise ValueError(f"part {i} ({part['kind']!r}): every number in p is finite")
        if len(q) < P_LENGTH.get(part["kind"], 0):
            raise ValueError(f"part {i} ({part['kind']!r}): p holds at least {P_LENGTH[part['kind']]} numbers")
    try:
        return from_reading(parts)
    except (IndexError, TypeError, AttributeError) as e:
        raise ValueError(f"parts this file cannot read ({e}); parts are {PARTS_FORM}") from None


def check(given: str, what, keep_size: bool = False) -> dict:
    """Recompute a key from what it was computed from, and compare.

    `given` is a key or a prefix of one. `what` is a construction string
    (`v1 ...`), a list of parts in reading form (or its JSON), or, for a
    concept key, the definition text. Parts are keyed at the stepping in the
    key's header, at unit size unless `keep_size`.

    `matches` is true when every block given is recomputed. `same_through`
    is the finest grain through which every block agrees, so a prefix that
    matches says the construction is in the category that prefix writes.

    ValueError when the key, or what it was computed from, cannot be read."""
    scheme, n, blocks = read_key(given)
    given = f"{scheme}.{n}-" + "-".join(blocks)
    if n == 0:
        if not isinstance(what, str):
            raise ValueError("a 1.0 concept key is checked against its definition text")
        computed = concept_key(what)
        return {"matches": computed == given, "given": given, "computed": computed,
                "canonical_text": canonical_definition(what)}
    if isinstance(what, str) and what.strip().startswith(f"v{SCHEME} "):
        k = key_of_string(what)
    else:
        k = key(read_parts(what), n, unit_size=not keep_size)
    head, *cb = k["key"].split("-")
    out = {"matches": False, "given": given, "computed": k["key"], "construction": k["construction"]}
    if "written" in k:
        out["written"] = k["written"]
    if head != f"{scheme}.{n}":
        out["headers"] = {"given": f"{scheme}.{n}", "computed": head,
                          "note": "keys compare only when their headers match: the stepping differs"}
        return out
    rows = [{"grain": g, "given": b, "computed": c, "same": b == c} for (g, _), b, c in zip(GRAINS, blocks, cb)]
    through = None
    for r in rows:
        if not r["same"]:
            break
        through = r["grain"]
    out["matches"] = all(r["same"] for r in rows)
    out["same_through"] = through
    out["same_through_means"] = GRAIN_WORDS[through] if through else "the two part at the first block, connectivity"
    out["blocks"] = rows
    return out


def check_records(lines, limit: int = 20) -> dict:
    """Recompute every record in the lines of a records.jsonl file: its key and
    canonical string from its construction string, its grain strings, and its
    key again from its own grain strings by hashing alone."""
    n_records = same = from_strings = with_strings = refused = 0
    differ = []
    for line in lines:
        line = line.strip()
        if not line.startswith("{"):
            continue
        r = json.loads(line)
        n_records += 1
        try:
            k = key_of_string(r["construction"])
        except ValueError as e:                  # refused by name, never keyed without what it names
            refused += 1
            if len(differ) < limit:
                differ.append({"key": r["key"], "construction": r["construction"], "refused": str(e)})
            continue
        ok = k["key"] == r["key"] and k["construction"] == r["construction"]
        G = r.get("grain_strings")
        if G is not None:
            with_strings += 1
            ok = ok and k["grain_strings"] == G
            head = r["key"].split("-")[0]
            from_strings += r["key"] == head + "-" + "-".join(block(g, G[g], L) for g, L in GRAINS)
        same += ok
        if not ok and len(differ) < limit:
            differ.append({"key": r["key"], "construction": r["construction"],
                           "computed_key": k["key"], "computed_construction": k["construction"]})
    return {"records": n_records, "key_and_string_recomputed": same,
            "records_with_grain_strings": with_strings, "key_from_grain_strings": from_strings,
            "refused": refused, "differ": differ}


# ── command line ─────────────────────────────────────────────────────────────

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="ul_keys_portable.py", description=__doc__.split("\n")[0],
                                 epilog=__doc__.split("\n\n", 1)[1], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-size-point", action="store_true",
                    help="before the command: a placed run stepped to no size is written as the Point it becomes, "
                         "as tools/ul_keys.py --no-size-point writes it (off by default)")
    sub = ap.add_subparsers(dest="cmd")
    a = sub.add_parser("key", help="key a construction given as parts in reading form (y up)")
    a.add_argument("parts", help="JSON list of parts, or @file.json")
    a.add_argument("-n", type=int, default=STEPPING, help="stepping (default %(default)s)")
    a.add_argument("--keep-size", action="store_true", help="keep the host's reach as the size z instead of 1")
    a = sub.add_parser("string", help="the key of a construction string")
    a.add_argument("construction")
    a = sub.add_parser("check", help="recompute a key, or a prefix of one, and compare it block by block")
    a.add_argument("key", nargs="?", help="the key or prefix to check")
    a.add_argument("what", nargs="?", help="a construction string, a JSON list of parts (or @file.json), "
                                           "or for a 1.0 concept key its definition text")
    a.add_argument("--keep-size", action="store_true", help="parts: keep the host's reach as the size z")
    a.add_argument("--records", metavar="FILE", help="recompute every record of a records.jsonl file")
    a = sub.add_parser("concept", help="the concept key of a definition text")
    a.add_argument("text")
    o = ap.parse_args(argv)
    if o.no_size_point:
        no_size_point(True)

    def load(s):
        if not s.startswith("@"):
            return s
        with open(s[1:], encoding="utf-8") as fh:
            return json.load(fh)

    try:
        if o.cmd == "key":
            if o.n < 1:
                raise ValueError(f"the stepping -n is a whole number from 1 up, not {o.n}")
            k = key(read_parts(load(o.parts)), o.n, unit_size=not o.keep_size)
            print(json.dumps({x: k[x] for x in ("key", "construction", "category_path")}, indent=1))
        elif o.cmd == "string":
            k = key_of_string(o.construction)
            print(json.dumps({x: k[x] for x in ("key", "construction", "written", "category_path") if x in k}, indent=1))
        elif o.cmd == "concept":
            print(json.dumps({"key": concept_key(o.text), "canonical_text": canonical_definition(o.text)}, indent=1))
        elif o.cmd == "check" and o.records:
            with open(o.records, encoding="utf-8") as fh:
                out = check_records(fh)
            if not out["records"]:
                raise ValueError(f"{o.records} holds no records (one JSON object per line, each with a key and "
                                 f"its construction)")
            print(json.dumps(out, indent=1))
            return 0 if out["key_and_string_recomputed"] == out["records"] \
                and out["key_from_grain_strings"] == out["records_with_grain_strings"] else 1
        elif o.cmd == "check":
            if not (o.key and o.what):
                ap.error("check needs KEY and what it was computed from, or --records FILE")
            out = check(o.key, load(o.what), keep_size=o.keep_size)
            print(json.dumps(out, indent=1))
            return 0 if out["matches"] else 1
        else:
            ap.print_help()
    except Exception as e:          # exit 1 is kept for a block that does not recompute
        msg = str(e) if isinstance(e, ValueError) else f"{type(e).__name__}: {e}"
        print(f"ul_keys_portable.py: {msg}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
