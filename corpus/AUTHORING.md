# AUTHORING — from a drawing to an entry the harness reconstructs

**Why this file exists:** a cold reader with no context authored a correct corpus entry using only
this repository (note `060`), and reported that doing so required reading the test
harness line by line and reverse-engineering the dart conventions from existing entries. Every
rule below already existed in the code. **None of it was written down.** This is the missing rung
between `GLOSSARY.md` (normative vocabulary) and `corpus_tests.rs` (executable truth).

---

## The worked example: a circle with a stroke inside it

### 1. Draw it, then name the parts

A closed curve (drawn here as a triangle — at the fixed point a triangle **is** a circle, because
subdivision is inert; corpus `016`) with one open stroke inside it. Three ring vertices, two stroke
endpoints.

Write its construction as well: which features, their settings, and how they stand. Here, an
Enclosure with a Line standing inside it, which the combination generator reaches as
`nest(Enclosure, Line)`:

```
v1 n24 z1 t0 | ell(ratio=1) + seg()@0,0^0*0.4167
1.24-DJ6XC9-TNN69C-VLJC52PN-CJDD-TX76-CDV7X2
```

The key is computed from the construction string, never typed (scheme 1, stepping 24; the scheme
is `KEYS.md` in the UL fluency bundle, and `tools/ul_keys.py` in ul_agent computes it). Its first
block, `DJ6XC9`, is the connectivity grain: a loop and a run, not in contact. Its second, `TNN69C`,
is the structure grain, where *inside* is written. Entry `006`, the same two features standing
apart, shares the first block and parts at the second.

### 2. Number the darts — the rule, stated as a rule

> **α(d) = d ^ 1.** Darts `2i` and `2i+1` are the two halves of edge `i`. Edges are numbered from
> zero, in whatever order you choose — but once chosen, the pairing is forced.

So a 3-edge ring uses darts 0–5 (edges 0,1,2) and a 1-edge stroke added after it uses darts 6,7
(edge 3). **Components do not interleave**: give each component a contiguous block, or the
arithmetic below stops being readable.

### 3. Write the rotation at each vertex — the cycle convention, stated as a rule

For a ring built as `CombinatorialMap::cycle(n)`, vertex `v` carries **`[outgoing, incoming]`**:

> **`outgoing = 2v`** and **`incoming = 2·((v + n − 1) mod n) + 1`**

For n = 3: `v0: [0, 5]`, `v1: [2, 1]`, `v2: [4, 3]`. A free endpoint has a single dart: `s0: [6]`,
`s1: [7]`.

**The rotation is the content** — it is the cyclic order of marks meeting at that point, and
changing it changes what the expression says. Which way round counts as positive is a chosen
setting with a measured cost: this repository and the interaction-net literature disagree on
clockwise versus anticlockwise, the ℤ/2 of global orientation (`061`). Keep one sense throughout
the entry.

### 4. Find which orbit is bounded — load-bearing, and derivable

Faces are orbits of `φ = σ ∘ α`. For a ring built by the convention above:

> **Even darts trace one face, odd darts trace the other.** Which one you call *bounded* is the
> choice of a point at infinity — genuinely extra information, which is why `Nesting` exists.

By this repository's convention throughout `entries/`: **odd darts are the outward side.** So the
ring's outer face is represented by dart `1`, and the bounded face by dart `0`.

**Check it by printing it** — `map.faces()` prints the orbits.

### 5. Write the nesting — the planar reading

```json
"nesting": { "top_level_outer_darts": [1], "placements": [[6, 0]] }
```

- `top_level_outer_darts` — one dart on the **outward** face of each component that sits in the
  unbounded region.
- `placements` — **`[outer_dart_of_the_contained_component, dart_on_the_containing_face]`**. Here:
  the stroke (dart 6) sits in the ring's bounded face (dart 0).

**Without nesting, face tracing puts each component on its own sphere**, which gives a
disconnected configuration regions that are not the plane's (compare entries `003` and `004`).
This is W3 in `spec/grammar-core.md`, and it is why `genus()` returns no number for a disconnected
map rather than a misleading one.

### 6. Write `expected` — the field contract

| Key | Asserts | Required? |
|---|---|---|
| `vertices`, `edges`, `components` | the structural floor | **yes — always** |
| `faces` | **raw** orbit count (each component on its own sphere) | optional |
| `genus` | a number asserts equality; **`null` asserts the formula must NOT apply** (disconnected) | optional — see below |
| `degree_sequence` | sorted degrees; carries junction/free-end meanings | optional |
| `planar_faces`, `euler_planar` | the planar reading — **require `nesting`** | optional |
| `same_face` / `different_face` | pairs of darts sharing / not sharing a region | optional — see below |

Beside `expected`, the entry carries its `construction` (step 1) and, when it states what its
relationships produce, `produces`.

**Two rules with teeth:**

1. **`genus: null` ≠ `genus` absent.** Null is the positive assertion *"disconnected, so the
   formula must not apply."* Absent asserts nothing. *(These were silently identical until `060`
   — an omitted `genus` was asserting something the author never wrote.)*
2. **No vacuous entries.** The structural floor is mandatory, and **an entry that states what it
   `produces` must machine-check the structure that produces it** — regional
   (`same_face`/`different_face`) or local (`degree_sequence`). An entry that risks nothing checks
   nothing.

**Which face set do `same_face`/`different_face` consult?** The **planar** faces when the entry has
`nesting`; the **raw** orbits when it does not. This is a large semantic switch — check that your
entry has the nesting it needs before writing regional assertions.

### 7. The complete entry

```json
{
  "id": "005-containment",
  "construction": {
    "string": "v1 n24 z1 t0 | ell(ratio=1) + seg()@0,0^0*0.4167",
    "key": "1.24-DJ6XC9-TNN69C-VLJC52PN-CJDD-TX76-CDV7X2",
    "reached_by": "the combination generator: nest(Enclosure, Line)",
    "grain": "...how the map below relates to the key's grains..."
  },
  "produces": "containment: the open run stands inside the closed run, in its bounded region",
  "description": "...why the meaning is a theorem about the mark...",
  "n_darts": 8,
  "rotations": { "v0": [0,5], "v1": [2,1], "v2": [4,3], "s0": [6], "s1": [7] },
  "nesting": { "top_level_outer_darts": [1], "placements": [[6, 0]] },
  "expected": {
    "vertices": 5, "edges": 4, "components": 2,
    "planar_faces": 2, "euler_planar": 3,
    "degree_sequence": [1,1,2,2,2],
    "same_face": [[0,6]], "different_face": [[1,6]]
  },
  "provenance": "...test or derivation the ground truth comes from...",
  "teaches": "...which curriculum module and what it demonstrates..."
}
```

### 8. Run it — and then try to break it

```
cd ul-forge && cargo test -p ul-core --test corpus_tests
```

**Then change one number, watch the harness fire, and restore it.** A first pass on its own may
mean your entry is right, or that it asserts nothing that could differ; the changed number tells
the two apart. The cold reader in `060` did this unprompted, and it is the habit this corpus is
built on.

---

## What `expected` holds

Every field in `expected` is checked by the harness against the implementation. If your entry
would assert something the code cannot check yet, leave it out of `expected`, or say in the
description which field is unchecked; the check is then the harness's next construction. A choice
the definitions do not make, such as a fitted rule, goes in `chosen_settings` (entry `018`).

## Next construction: from a drawn image to darts

The steps above start from a drawing already decomposed by hand. The path from a *drawn image*
(pixels or strokes) to a rotation system is the next construction, and it is the step between
calling this a *writing system* and reading one off a page (`060` friction list; Modules N and F).
The fitter that locates a drawing in the space (`tools/symbol_dials.py` in ul_agent) already
returns a drawing's construction, ready for its key; from that construction to darts may be the
shorter half of the path.
