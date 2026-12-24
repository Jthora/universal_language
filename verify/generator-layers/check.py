#!/usr/bin/env python3
# encoding: utf-8
"""
check.py — the generator of the imported register, layer by layer: which values the
definitions force, and which the register records some other way.

WHAT IT READS AND COMPUTES

It reads uws/register/derivation-register.json and asks of each layer whether the mathematics
fixes the value there:

    1  the primitives    the complete product of two axes, symmetry order x curvature class
    2  the operators     each read off a drawing on a sheet; no entry builds the set
    3  the constructions binary x n x n + unary x n + close on n - 1, against the register
    4  close             used by that count; is it in the register's operator list?
    5  the groups        the count of groups up to turning and mirroring, and its range
    6  chosen settings   the entries whose first field is `chosen`
    7  the entries       how many of each first field
    8  coverage          the groups that carry a sheet word, against all groups

A value the definitions do not fix is the next construction for that layer; section 8 prints
the fraction catalog.yaml#1.0-K5K6DX92-LVXT7JDK cites.

    catalog.yaml#1.0-PCNNP6KN-NP5XDT8T    section 1
    catalog.yaml#1.0-527VX8PJ-KKVTJN52    sections 3 and 4
    catalog.yaml#1.0-CXNL7786-89TCPLXC    section 5
    catalog.yaml#1.0-K5K6DX92-LVXT7JDK    section 8

    python3 verify/generator-layers/check.py
"""

import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
REG = os.path.join(ROOT, 'uws', 'register', 'derivation-register.json')

if not os.path.exists(REG):
    print(f"not found: {REG}")
    sys.exit(1)

d = json.load(open(REG, encoding='utf-8'))
P, O, CS, E = d['primitives'], d['operators'], d['combination_space'], d['entries']
FIRST = ('produces', 'measured', 'predicted', 'chosen')

layers = []   # (layer, what fixes it, the value)


def line(layer, how, value):
    layers.append((layer, how, value))


def head(t):
    print(f"\n{t}\n{'-' * len(t)}")


print("=" * 78)
print("THE IMPORTED REGISTER'S GENERATOR, LAYER BY LAYER")
print("Asked of every layer: do the definitions fix this value?")
print("=" * 78)

# ── 1. the primitives ─────────────────────────────────────────────────────────
head("1. The primitives: a product of two axes")
sym = sorted({p['symmetry_order'] for p in P}, key=str)
cur = sorted({p['curvature_class'] for p in P})
cells = {(p['symmetry_order'], p['curvature_class']): p['primitive'] for p in P}
complete = len(cells) == len(sym) * len(cur) == len(P)
print(f"   axes: symmetry order {sym} ({len(sym)})  x  curvature class {cur} ({len(cur)})")
for s in sym:
    print(f"     {s:>4} | " + "  ".join(f"{c}={cells.get((s, c), '--')}" for c in cur))
print(f"   all {len(sym) * len(cur)} product cells filled, each once: {complete}")
print("   Given the two axes, the list is their complete product, and its size follows")
print("   from the axes.")
line("primitives", "the product of the two axes", f"{len(sym)} x {len(cur)}, every cell filled once")
print("   The two axes are measured off the drawn sheets in this register; deriving them from")
print("   the definitions is the next construction for this layer (ONTOLOGY.md gives what a")
print("   turn leaves unchanged for each primitive).")
line("the two axes", "measured off the sheets", "derived from the definitions: next construction")

# ── 2. the operators ──────────────────────────────────────────────────────────
head("2. The operators: each read off a drawing")
for o in O:
    print(f"     {o['id']:22s} arity={o['arity']}")
attested = all(bool(o.get('attested_by') or o.get('attestation')) for o in O)
print()
print(f"   operators listed: {len(O)}; each is read off a drawing on a sheet: {attested}")
print("   No entry builds the operator set from the definitions. Which relations between")
print("   features the set holds is the next construction for this layer (ONTOLOGY.md lists")
print("   how two features stand: fused, inside, overlapping, crossing, touching, apart).")
line("operators", "read off the sheets", f"{len(O)} listed; built from the definitions: next construction")

# ── 3. the constructions ──────────────────────────────────────────────────────
head("3. The constructions: exact, given the generators")
binary = [o for o in O if o['arity'] == 2]
unary = [o for o in O if o['arity'] == 1]
n = len(P)
calc = len(binary) * n * n + len(unary) * n + (n - 1)
print(f"   {len(binary)} binary x {n}x{n}={n * n} ordered pairs      = {len(binary) * n * n}")
print(f"   + {', '.join(o['id'] for o in unary)} on all {n} primitives        = {len(unary) * n}")
print(f"   + close on {n - 1} (a Point has nothing to close) = {n - 1}")
print(f"   = {calc}    the register: {CS['combinations']}    equal: {calc == CS['combinations']}")
line("constructions", "arithmetic on the generators", f"{calc}, the register {CS['combinations']}")

# ── 4. close ──────────────────────────────────────────────────────────────────
head("4. close: used by the count")
op_ids = {o['id'] for o in O}
print(f"   the register's operators: {sorted(op_ids)}")
print(f"   the count above uses close on {n - 1} primitives; close in that list: {'close' in op_ids}")
line("close", "used by the count", f"in the operator list: {'close' in op_ids}")

# ── 5. the groups ─────────────────────────────────────────────────────────────
head("5. The groups up to turning and mirroring")
groups = CS.get('orbits up to turn and mirror', CS.get('orbits'))
lo, hi = CS['orbit count range']
exact = CS.get('orbit count is exact at the stated tolerance', CS.get('orbit count is exact'))
print(f"   groups: {groups} at the register's tolerance, {lo}-{hi} across the interval its")
print(f"   calibration allows; exact at the stated tolerance: {exact}")
print("   The count moves with the tolerance that decides when two sampled figures are the")
print("   same; a count of groups is stated with that tolerance (catalog.yaml#1.0-CXNL7786-89TCPLXC).")
print("   Grouping by computed key (the construction string at a stated stepping) decides")
print("   sameness exactly.")
line("groups", "a quotient at a calibrated tolerance", f"{groups}, range {lo}-{hi}")

# ── 6. chosen settings ────────────────────────────────────────────────────────
head("6. Chosen settings")
chosen = [k for k, e in E.items() if next((f for f in FIRST if f in e), None) == 'chosen']
for k in chosen:
    why = (E[k].get('settings') or {}).get('why', '')
    print(f"   {k}   settings.why: {len(why)} characters")
print(f"   {len(chosen)} entries are settings the definitions do not produce, each with its `why`.")
line("chosen settings", "listed with their why", f"{len(chosen)} entries")

# ── 7. the entries ────────────────────────────────────────────────────────────
head("7. The entries, by first field")
fc = Counter(next((f for f in FIRST if f in e), '?') for e in E.values())
tot = sum(fc.values())
print(f"   {tot} entries: " + "  ".join(f"{k}={v}" for k, v in fc.most_common()))
print("   `produces` is what the definitions and their relationships produce; `measured` is")
print("   read off the drawn sheets; `predicted` holds a test; `chosen` is a setting.")
line("entries", "by first field", "  ".join(f"{k}={v}" for k, v in fc.most_common()))

# ── 8. coverage ───────────────────────────────────────────────────────────────
head("8. Coverage")
worded = CS.get('orbits carrying a sheet word (lore)', CS.get('recorded'))
print(f"   groups carrying a sheet word: {worded} of {groups}"
      + (f" ({100 * worded / groups:.1f}%)" if worded is not None and groups else ""))
print("   A sheet word is lore. Every other group is a construction the sheets have not drawn")
print("   yet; what each produces comes from its construction.")
line("coverage", "groups carrying a sheet word", f"{worded} of {groups}")

# ── the layers ────────────────────────────────────────────────────────────────
print("\n" + "=" * 78)
print("LAYERS")
print("=" * 78)
w = max(len(x[0]) for x in layers)
for layer, how, value in layers:
    print(f"  {layer:<{w}}  {how}")
    print(f"  {'':<{w}}  {value}")
    print()
print("=" * 78)
