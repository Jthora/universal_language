#!/usr/bin/env python3
"""Measure three hand-drawn sheets and check the composite rule against them.

The composite at position n (n = 1 .. 12) is computed from three modular functions of n:

    geometry  = n mod 3          angle / square / arc
    direction = n mod 2          apex up (n odd) / apex down (n even)
    crossbar  = n mod 4 in {2,3} a crossbar present / absent

Direction and crossbar together are n mod 4, a 2-bit code: one cell of the code for each
residue. Since gcd(3, 4) = 1, Z/12 is isomorphic to Z/3 x Z/4, so geometry x code covers the
twelve positions with no repeat and no gap.

Every feature is measured off the bitmap, from the ink alone: ink distribution for the
apex direction, the count of enclosed background regions for the crossbar, flanking
horizontal rules for the baseline, and colour-blob centroids for positions around a wheel. The measurements are then compared against the arithmetic. Two checks are
arithmetic alone: the Chinese-remainder cover, and the table from pairs of code cells to
primitives, whose split by which bit differs reproduces the primitives' turn classes.

    catalog.yaml#1.0-JP8D5K2L-DPJ8LNDT    the rule, measured off the sheets
    catalog.yaml#1.0-KVKVV6T6-NVLL28XN    the cell-pair table and the turn classes

The three sheets sit in images/ beside this file. Run with --verbose to see every
measurement, --json for the full report.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

# The three sheets sit beside this file, so the rule can be checked from a bare clone of this
# repository. Inside the ul_agent repository (this file at vendor/universal_language/verify/
# composite-rule/), its full sheet collection is used instead, so the two copies cannot diverge.
_HERE = Path(__file__).resolve().parent
_CANDIDATES = [
    _HERE / "images",
    _HERE.parents[3] / "reference" / "universal-symbology" / "UniversalSymbologyImages",
]
IMAGE_DIR = next((d for d in _CANDIDATES if d.is_dir()), _CANDIDATES[0])

POSITIONS = range(1, 13)


def code_of(n: int) -> tuple[int, int]:
    """The 2-bit code at position n: (direction, crossbar). direction is 1 for apex up
    (n odd, n mod 2); crossbar is 1 when n mod 4 is 2 or 3. The two together are n mod 4."""
    return (1 if n % 2 == 1 else 0, 1 if n % 4 in (2, 3) else 0)


def geometry_of(n: int) -> str:
    """n mod 3."""
    return ["arc", "angle", "square"][n % 3]


def cell(code: tuple[int, int]) -> str:
    """A code cell written as two bits: direction, then crossbar."""
    return f"{code[0]}{code[1]}"


# ── bitmap helpers ────────────────────────────────────────────────────────────

def ink(path: Path, box=None, threshold: int = 128) -> np.ndarray:
    img = Image.open(path).convert("L")
    arr = np.array(img)
    if box:
        y0, y1, x0, x1 = box
        arr = arr[y0:y1, x0:x1]
    return arr < threshold


def column_runs(mask: np.ndarray, min_width: int = 4) -> list[tuple[int, int]]:
    """Contiguous spans of columns that carry ink."""
    present = mask.any(axis=0)
    runs, start = [], None
    for i, v in enumerate(present):
        if v and start is None:
            start = i
        elif not v and start is not None:
            if i - start >= min_width:
                runs.append((start, i))
            start = None
    if start is not None and len(present) - start >= min_width:
        runs.append((start, len(present)))
    return runs


def cavities(mask: np.ndarray, min_size: int = 4) -> int:
    """Background components fully enclosed by ink. A plain triangle has one;
    a crossbar splits the interior and gives two."""
    h, w = mask.shape
    seen = np.zeros_like(mask, bool)
    found = 0
    for y in range(h):
        for x in range(w):
            if mask[y, x] or seen[y, x]:
                continue
            queue, seen[y, x] = deque([(y, x)]), True
            touches_border, size = False, 0
            while queue:
                cy, cx = queue.popleft()
                size += 1
                if cy in (0, h - 1) or cx in (0, w - 1):
                    touches_border = True
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < h and 0 <= nx < w and not mask[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        queue.append((ny, nx))
            if not touches_border and size >= min_size:
                found += 1
    return found


def blobs(mask: np.ndarray, min_pixels: int) -> list[tuple[float, float, int]]:
    """Connected components as (centroid_x, centroid_y, size)."""
    h, w = mask.shape
    seen = np.zeros_like(mask, bool)
    out = []
    for y in range(h):
        for x in range(w):
            if not mask[y, x] or seen[y, x]:
                continue
            queue, seen[y, x] = deque([(y, x)]), True
            pixels = []
            while queue:
                cy, cx = queue.popleft()
                pixels.append((cy, cx))
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                            seen[ny, nx] = True
                            queue.append((ny, nx))
            if len(pixels) >= min_pixels:
                ys = [p[0] for p in pixels]
                xs = [p[1] for p in pixels]
                out.append((sum(xs) / len(xs), sum(ys) / len(ys), len(pixels)))
    return out


# ── check 1: the Base 12 waveform strip ───────────────────────────────────────

def check_base12(verbose: bool) -> dict:
    """Twelve figures on a waveform strip. Measure the apex direction from which side
    of the strip the figure occupies, and the crossbar from whether a horizontal
    rule flanks it at that level."""
    path = IMAGE_DIR / "UniversalSymbology-Base12_signs.png"
    band = ink(path, box=(115, 180, 8, 596))

    # The strip has an upper run and a lower one, each sitting on a horizontal rule that runs
    # most of the width. The two rules are found, not written in. The flat tops of the square
    # figures come close to the same density, so the threshold sits just above them.
    row_ink = band.sum(axis=1)
    dense = [i for i, c in enumerate(row_ink) if c > band.shape[1] * 0.20]
    clusters, current = [], [dense[0]]
    for row in dense[1:]:
        if row - current[-1] <= 2:
            current.append(row)
        else:
            clusters.append(current)
            current = [row]
    clusters.append(current)
    if len(clusters) != 2:
        return {"sheet": "Base12_signs", "passed": False, "failures":
                [f"expected two horizontal rules, found {len(clusters)}"], "detail": []}
    upper_rule, lower_rule = clusters[0][0], clusters[1][0]

    peaks = column_runs(band[upper_rule - 19:upper_rule - 1, :])
    troughs = column_runs(band[lower_rule + 5:lower_rule + 23, :])
    # Discard any trough wholly inside a peak's span (a descender reaching down).
    troughs = [t for t in troughs if not any(p[0] <= t[0] and t[1] <= p[1] for p in peaks)]

    segments = sorted([(s, e, "up") for s, e in peaks] + [(s, e, "down") for s, e in troughs])

    results, failures = [], []
    for i, (s, e, direction) in enumerate(segments):
        n = i + 1
        rule = band[upper_rule:upper_rule + 4, :] if direction == "up" \
            else band[lower_rule:lower_rule + 4, :]
        flank = rule.sum(axis=0) >= 3
        baseline = flank[max(0, s - 14):s].sum() >= 6 and flank[e:e + 14].sum() >= 6

        up, bar = code_of(n)
        want_up = bool(up)
        want_bar = bool(bar)
        ok = (direction == "up") == want_up and baseline == want_bar
        if not ok:
            failures.append(n)
        results.append({
            "n": n, "code": cell((up, bar)),
            "measured_direction": direction, "measured_baseline": baseline,
            "expected_direction": "up" if want_up else "down", "expected_baseline": want_bar,
            "ok": ok,
        })
        if verbose:
            mark = "ok" if ok else "differs"
            print(f"  base12  {n:2d} code {cell((up, bar))} "
                  f"dir={direction:5s} bar={str(baseline):5s}  {mark}")

    return {
        "sheet": "Base12_signs", "segments_found": len(segments),
        "expected_segments": 12, "failures": failures,
        "passed": len(segments) == 12 and not failures, "detail": results,
    }


# ── check 2: the Base 36 row ──────────────────────────────────────────────────

def check_base36(verbose: bool) -> dict:
    """Twelve triangles with satellites. Measure the apex direction from the ink
    split top-vs-bottom and the crossbar from the count of enclosed regions."""
    path = IMAGE_DIR / "UniversalSymbology-Base36_Decans.png"
    full = ink(path, box=(170, 280, 0, 600))

    # Triangles occupy the vertical middle; satellites do not reach it. Some neighbours touch,
    # so rather than splitting merged runs, a uniform comb of twelve teeth is fitted to the
    # column-ink profile: the triangles are evenly spaced, which makes that well posed.
    profile = full[25:85, :].sum(axis=0).astype(float)
    tooth = 38
    best = None
    for pitch in np.arange(40.0, 55.0, 0.05):
        for offset in np.arange(0.0, pitch, 0.5):
            centres = [offset + pitch * (k + 0.5) for k in range(12)]
            lo, hi = int(centres[0] - tooth / 2), int(centres[-1] + tooth / 2)
            if lo < 0 or hi > len(profile):
                continue
            total = sum(profile[int(c - tooth / 2):int(c + tooth / 2)].sum() for c in centres)
            if best is None or total > best[0]:
                best = (total, pitch, offset)
    _, pitch, offset = best
    split = [(int(round(offset + pitch * (k + 0.5) - 20)),
              int(round(offset + pitch * (k + 0.5) + 20))) for k in range(12)]

    # Satellites sit above and below every triangle, so the window alone is not enough: the
    # rows are bounded too. The triangle band is the set of rows carrying ink in ALL twelve
    # windows; a satellite only ever occupies some of them.
    occupancy = np.array([[full[row, x0:x1].any() for x0, x1 in split]
                          for row in range(full.shape[0])])
    band_rows = np.where(occupancy.all(axis=1))[0]
    top, bottom = int(band_rows.min()), int(band_rows.max())

    results, failures = [], []
    for i, (x0, x1) in enumerate(split):
        n = i + 1
        core = full[top:bottom + 1, x0:x1]
        up = core[-3:].sum() > core[:3].sum()
        # Padded sideways so the crossbar's overhang is inside the frame, and by two rows so
        # the triangle does not touch the border and lose its enclosed regions.
        padded = full[top - 2:bottom + 3, max(0, x0 - 10):x1 + 10]
        bar = cavities(padded) >= 2

        want_up, want_bar = (bool(b) for b in code_of(n))
        ok = up == want_up and bar == want_bar
        if not ok:
            failures.append(n)
        results.append({
            "n": n, "code": cell(code_of(n)),
            "measured_direction": "up" if up else "down", "measured_crossbar": bar, "ok": ok,
        })
        if verbose:
            print(f"  base36  {n:2d} code {cell(code_of(n))} "
                  f"dir={'up' if up else 'down':5s} bar={str(bar):5s}  {'ok' if ok else 'differs'}")

    return {
        "sheet": "Base36_Decans", "segments_found": len(split), "expected_segments": 12,
        "failures": failures, "passed": len(split) == 12 and not failures, "detail": results,
    }


# ── check 3: the four wheels ──────────────────────────────────────────────────

#: The sheet draws each code cell in one colour; the colours are the sheet's chosen settings.
COLOUR = {
    (1, 0): lambda r, g, b: (r > 150) & (g < 110) & (b < 110),              # red
    (0, 1): lambda r, g, b: (g > 150) & (r < 130) & (b < 130),              # green
    (0, 0): lambda r, g, b: (b > 150) & (r < 130) & (g < 130),              # blue
    (1, 1): lambda r, g, b: (r > 170) & (g > 170) & (b < 120),              # yellow
}
#: The four panels, left to right: each pairs two code cells whose direction bits differ.
PANELS = [((1, 0), (0, 1)), ((1, 0), (0, 0)), ((1, 1), (0, 0)), ((1, 1), (0, 1))]
PANEL_WIDTH = 898
THETA0 = 60.0          # where position 1 begins, clockwise from the top
TOLERANCE_DEG = 6.0


def check_families(verbose: bool) -> dict:
    """Each panel draws the six positions of its two code cells around a ring of twelve,
    each in its cell's colour. Check every figure sits at its position's angle."""
    path = IMAGE_DIR / "UniversalSymbology-CosmicFamilies.png"
    rgb = np.array(Image.open(path).convert("RGB")).astype(int)

    results, failures = [], []
    for index, (first, second) in enumerate(PANELS):
        name = f"panel {index + 1}"
        x0 = 30 + PANEL_WIDTH * index
        panel = rgb[100:640, x0:x0 + 490]
        r, g, b = panel[:, :, 0], panel[:, :, 1], panel[:, :, 2]

        found = {}
        for code in (first, second):
            candidates = blobs(COLOUR[code](r, g, b), min_pixels=200)
            found[code] = candidates

        # The wheel is centred on the first cell's three figures, which are never confused
        # with the ring's own gradient.
        anchor = sorted(found[first], key=lambda t: -t[2])[:3]
        cx = sum(p[0] for p in anchor) / 3
        cy = sum(p[1] for p in anchor) / 3

        for code in (first, second):
            # The figures sit outside the ring; the gradient inside it can share a hue, so
            # the three furthest from the centre are kept.
            ranked = sorted(found[code],
                            key=lambda t: -math.hypot(t[0] - cx, t[1] - cy))[:3]
            wanted = [n for n in POSITIONS if code_of(n) == code]
            for x, y, _ in ranked:
                angle = math.degrees(math.atan2(x - cx, -(y - cy))) % 360
                best_err, best_n = min(
                    (min(abs(angle - ((THETA0 + 30 * (n - 1) + 15) % 360)),
                         360 - abs(angle - ((THETA0 + 30 * (n - 1) + 15) % 360))), n)
                    for n in wanted)
                ok = best_err < TOLERANCE_DEG
                if not ok:
                    failures.append(f"{name}/code {cell(code)}@{angle:.0f}deg")
                results.append({"panel": index + 1, "code": cell(code), "n": best_n,
                                "angle": round(angle, 1), "error_deg": round(best_err, 1),
                                "ok": ok})
                if verbose:
                    print(f"  wheel   {name} code {cell(code)} position {best_n:2d} "
                          f"at {angle:6.1f} err {best_err:4.1f}  {'ok' if ok else 'differs'}")

    return {"sheet": "CosmicFamilies", "marks_checked": len(results),
            "expected_marks": 24, "failures": failures,
            "passed": len(results) == 24 and not failures, "detail": results}


# ── check 4: the table from pairs of code cells to primitives ─────────────────

#: The table the sheets draw: each pair of code cells to one primitive (the Circle is the
#: Enclosure at its ideal). Read here as stated; the check is arithmetic on its structure.
PAIR_TO_PRIMITIVE = {
    frozenset({(1, 0), (1, 1)}): "Angle",
    frozenset({(0, 0), (0, 1)}): "Curve",
    frozenset({(1, 0), (0, 0)}): "Wave",
    frozenset({(0, 1), (1, 1)}): "Line",
    frozenset({(0, 1), (1, 0)}): "Point",
    frozenset({(0, 0), (1, 1)}): "Circle",
}
#: What a turn leaves unchanged, from each primitive's definition (ONTOLOGY.md, the primitives), at the
#: settings the sheets draw: the Wave with two lobes (a Wave with an odd number of lobes keeps only the full turn).
TURN_CLASS = {
    "Point": "every turn", "Circle": "every turn",
    "Line": "the half-turn", "Wave": "the half-turn",
    "Angle": "the full turn only", "Curve": "the full turn only",
}


def check_bijection(verbose: bool) -> dict:
    cells = [(1, 0), (1, 1), (0, 0), (0, 1)]
    pairs = [frozenset({a, b}) for i, a in enumerate(cells) for b in cells[i + 1:]]

    problems = []
    if len(pairs) != 6:
        problems.append(f"C(4,2) came out {len(pairs)}")
    if set(pairs) != set(PAIR_TO_PRIMITIVE):
        problems.append("the table does not cover every pair exactly once")
    if len(set(PAIR_TO_PRIMITIVE.values())) != 6:
        problems.append("the table uses a primitive twice")

    # Which bit differs -> which turn class the primitive falls in.
    derived = {}
    for pair in pairs:
        (ua, ba), (ub, bb) = sorted(pair)
        differing = (ua != ub, ba != bb)
        key = {(True, True): "every turn", (True, False): "the half-turn",
               (False, True): "the full turn only"}[differing]
        derived.setdefault(key, set()).add(PAIR_TO_PRIMITIVE[pair])

    stated = {}
    for primitive, cls in TURN_CLASS.items():
        stated.setdefault(cls, set()).add(primitive)

    if derived != stated:
        problems.append(f"partition differs: from the bits {derived}, from the definitions {stated}")

    if verbose:
        for cls in ("every turn", "the half-turn", "the full turn only"):
            print(f"  bijection  bits differ -> unchanged by {cls:18s} "
                  f"from the bits {sorted(derived.get(cls, []))} "
                  f"from the definitions {sorted(stated[cls])}")

    return {"check": "pairs of code cells to primitives", "pairs": len(pairs),
            "derived_partition": {k: sorted(v) for k, v in derived.items()},
            "stated_partition": {k: sorted(v) for k, v in stated.items()},
            "failures": problems, "passed": not problems}


# ── check 5: the arithmetic itself ────────────────────────────────────────────

def check_crt(verbose: bool) -> dict:
    """Z/12 = Z/3 x Z/4, so geometry x code covers the twelve positions exactly."""
    cells = {(geometry_of(n), code_of(n)) for n in POSITIONS}
    problems = []
    if len(cells) != 12:
        problems.append(f"geometry x code gave {len(cells)} distinct cells, not 12")
    if math.gcd(3, 4) != 1:
        problems.append("gcd(3,4) != 1")
    if verbose:
        print(f"  crt        distinct (geometry, code) cells: {len(cells)}/12")
    return {"check": "Z/12 = Z/3 x Z/4", "distinct_cells": len(cells),
            "failures": problems, "passed": not problems}


# ── driver ────────────────────────────────────────────────────────────────────

CHECKS = [
    ("crt", check_crt),
    ("bijection", check_bijection),
    ("base12", check_base12),
    ("base36", check_base36),
    ("families", check_families),
]


def run(verbose: bool = False) -> dict:
    missing = [p.name for p in (
        IMAGE_DIR / "UniversalSymbology-Base12_signs.png",
        IMAGE_DIR / "UniversalSymbology-Base36_Decans.png",
        IMAGE_DIR / "UniversalSymbology-CosmicFamilies.png",
    ) if not p.exists()]
    if missing:
        return {"passed": False, "error": f"sheets not found: {missing}",
                "image_dir": str(IMAGE_DIR)}

    report = {"image_dir": str(IMAGE_DIR), "checks": {}}
    for name, fn in CHECKS:
        if verbose:
            print(f"[{name}]")
        report["checks"][name] = fn(verbose)
    report["passed"] = all(c["passed"] for c in report["checks"].values())
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--json", action="store_true", help="emit the full report as JSON")
    parser.add_argument("--verbose", "-v", action="store_true", help="print every measurement")
    args = parser.parse_args()

    report = run(verbose=args.verbose and not args.json)
    if args.json:
        # numpy booleans and integers in the measurements are written as plain JSON values
        print(json.dumps(report, indent=2, default=lambda o: o.item() if hasattr(o, "item") else str(o)))
    else:
        if "error" in report:
            print(f"cannot run: {report['error']}")
            return 2
        print()
        for name, result in report["checks"].items():
            mark = "ok" if result["passed"] else "differs"
            extra = ""
            if "segments_found" in result:
                extra = f"  ({result['segments_found']}/{result['expected_segments']} figures)"
            elif "marks_checked" in result:
                extra = f"  ({result['marks_checked']}/{result['expected_marks']} figures)"
            print(f"  {mark:7s}  {name}{extra}")
            for failure in result.get("failures", []):
                print(f"         - {failure}")
        print()
        print("the composite rule matches every measurement on the three sheets"
              if report["passed"] else "some measurements differ from the rule")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
