# GRAMMAR CORE — the derived grammar of UWS

**This directory describes what exists.** Every rule below is backed by running code and a passing
test, and each says what the definitions give it: **forced** (the substrate's definitions leave no
other choice), **content** (a choice that carries meaning), or **chosen setting** (a choice the
definitions do not make, listed with its cost). Derivation record: note `056`. Code:
`ul-forge/crates/ul-core/src/map.rs`.

---

## 0. The object

An expression's fixed-point form is a **combinatorial map** — darts `D`, rotation `σ`, edge
involution `α` — with vertices as σ-orbits, edges as α-orbits, faces as φ-orbits (φ = σ∘α), plus a
**Nesting** relation for the planar reading of disconnected configurations. *(Forced: notes
`014`–`046`. The map is prior art: a doubly-connected edge list with the geometric data deleted
and the rotation promoted to primitive, note `046`.)*

## 1. Well-formedness

| Rule | Statement | What the definitions give | Check |
|---|---|---|---|
| **W1** | σ is a vertex-preserving permutation of the darts | **forced**: definitional, this is what it takes to be a map | `validate()`; test `w1_w2_validity_holds…` |
| **W2** | the dart count is even (α is total) | **forced**: an edge *is* two darts | same |
| **W3** | a configuration with more than one component denotes planar regions only together with its Nesting | **forced**: Heffter–Edmonds is stated for connected graphs (F-025); without nesting, region structure is objectively indeterminate, machine-shown by the 4-vs-3 face result | `faces_planar`; corpus `003` vs `004` |

## 2. Composition operations

| Op | Signature | What its choices are | What the definitions give | Check |
|---|---|---|---|---|
| **O1 place** | `disjoint_union` + `Nesting::place` | *which face* the new component sits in — **content**: containment vs separation is exactly this choice (corpus `005`/`006` differ in nothing else) | forced op; content-bearing argument | `o1_juxtaposition…`; corpus `005`, `006` |
| **O2 connect** | `connect(da, db)` — one new edge | *where in each rotation* the edge inserts — **content**: insertion points select the faces the edge splits (notes/046) | forced op; content-bearing arguments | `o2_connection_restores…` |
| **O3 subdivide** | `subdivide(d)` — a degree-2 vertex on an edge | none — **semantically inert**: faces, genus, components, free ends all unchanged | **forced, and inert by theorem**: metric detail dies before the fixed point | `o3_subdividing_a_triangle_gives_a_square`; `…open_strokes_too` |

**E1 (equivalence).** Expressions related by subdivision denote the same configuration — a triangle
with a subdivided edge carries exactly a square's invariants, machine-checked (corpus `016`). The
inverse operation, `smooth`, is definable; for now, equivalence is generated in the subdivision
direction.

**Composites.** The Enclosure, a run that closes on itself, is a cycle in this grammar
(`CombinatorialMap::cycle(n)`). Enclosing something is a composite of the core operations:
`enclose(inner, d, n)` = a cycle + O1 + a placement into the bounded face. "Circling something
means encapsulation" is what that composite produces, and the meaning is checked, not stipulated
*(test `enclosure_is_a_derived_composite_not_a_primitive`)*.

## 3. Chosen settings for this layer

| Setting | Cost | What the definitions give |
|---|---|---|
| Global orientation | **ℤ/2** | proved and measured (`convention_ambiguity`); the one setting in this layer that neither the drawing nor the definitions fix |
| Point at infinity (which face is unbounded) | one designation per planar expression | **content of the planar reading**, carried explicitly by Nesting (notes/032): a drawing determines it, and the formalism takes it from the drawing rather than guessing it |
| Dart numbering, vertex names | none | presentation, not structure (`label_ambiguity` measures what dart and vertex names would cost if they carried content; here they carry nothing) |

## 4. What the relationships produce: corpus entries 005–009

Corpus entries `005`–`009`, each machine-checked by the harness on every test run:

| Entry | What it produces | The fact the theorem checks |
|---|---|---|
| `005` | **containment** | segment co-facial with the ring's bounded region, not the unbounded one (Jordan) |
| `006` | **separation** | the minimal pair: identical everything, opposite co-facality |
| `007` | **adjacency** (contact along a run) | a shared edge's two darts lie in two distinct bounded regions (RCC-8's EC, structurally) |
| `008` | **junction + free end** | degree 3 at the meet, degree 1 at each end: the junction-degree table in use |
| `009` | **number** (multiplicity) | component count = 3; V − E + F = 1 + c |

The harness checks the *structural* side: the regional and degree facts. Containment, adjacency
and number are what those relationships produce (`ONTOLOGY.md`, Meaning). How a reader arrives at
them from the mark is the M1 route of the semantic stack (M1 exemplification, M2 behavior, M3
reference into the shared world; note `051`), and the centre of that route is reading
invariance (`reading-invariance-v1.md`, with the full target in note `050`).

## 5. Next constructions

- **A lone Point.** A degree-0 vertex has no darts, so the dart formalism does not see it yet: the
  Point at degree 0 has no fixed-point form. The next construction enriches the object with an
  explicit vertex set alongside `D`.
- **`smooth`** (E1's inverse) and a **full isomorphism check** (beyond invariant equality).
- **The layers above the core.** This document is the grammar's **core**: the operations and
  validity of configurations. The assertion layer (truth-valued expressions) and quantification
  are next constructions; the M2 execution layer has its own document, `engine-core.md`.
