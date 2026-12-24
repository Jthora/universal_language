# Operation ↔ Visual Mapping Reference

> **A two-way map between the Σ_UL algebraic operations, the constructions that render them on a
> surface, and how the features of each construction stand to one another.**

In the terms of `ONTOLOGY.md`, each operation is a construction: features, their settings, and how
they stand (fused, inside, overlapping, crossing, touching, apart). What an operation means is what
those relationships produce. A closed run separates inside from outside; a run whose two ends differ
carries direction; one feature sized against another carries ratio; how two frames stand carries
containment, overlap, contact or separation. The tables below read each operation that way, and the
drawings show the construction itself.

**Settings block for this page.** These are chosen settings: the definitions leave them open, and
this page fixes them once.

- Frame boundary run: solid for an asserted frame, dashed for a denied one (`negate`).
- Frame boundary decoration for `modify_assertion`: dotted, double, wavy.
- Marks for `bind`: hollow (○_x) for a variable slot, filled (●_x) for a bound reference, linked by
  dashed binding arrows.
- Direction on a run: an arrowhead at the end it runs toward.
- Up is the top of the page.

---

## Master Mapping Table

| # | Σ_UL Operation | Signature | Construction | How the features stand | Drawing Instruction |
|---|---|---|---|---|---|
| 1 | `predicate` | e × r × e → a | Connection inside frame | Connection: a directed run joins two features, all inside a closed run | Draw two entities (points/shapes) connected by a directed line, all inside an enclosure (frame) |
| 2 | `modify_entity` | m × e → e | Transformation of entity | One feature changed by a whole-symbol operation | Apply a geometric transformation (scale, rotate, translate) to the entity's construction |
| 3 | `modify_relation` | m × r → r | Transformation of connection | The joining run's own settings change | Apply a geometric transformation to the connecting line (curve it, thicken it, etc.) |
| 4 | `negate` | a → a | Boundary inversion | The frame's run changes from unbroken to broken | Flip the assertion frame boundary: solid → dashed (asserted → denied) or dashed → solid |
| 5 | `conjoin` | a × a → a | Overlapping frames | Intersection: two closed runs overlapping | Draw two assertion frames that spatially overlap; shared region = shared content (derived from {negate, disjoin}) |
| 6 | `disjoin` | a × a → a | Adjacent frames | Adjacency: two closed runs touching | Draw two assertion frames side by side, not overlapping |
| 7 | `embed` | a → e | Nested/scaled frame | Containment: a scaled-down frame inside another construction | Shrink an assertion frame and place it inside another construction as an entity |
| 8 | `abstract` | e → m | Outline extraction | The boundary of a feature, taken apart from its contents | Draw the entity's outline only (no fill/content), detached from spatial position: this outline IS the modifier |
| 9 | `compose` | r × r → r | Sequential connection | Connection (sequential): two runs fused end to end at a shared point | Two directed lines meeting at a shared point, forming one continuous path: `•──r₁──→•──r₂──→•` |
| 10 | `invert` | r → r | Arrow reversal | The same run, its direction reversed | Reverse the direction indicator on a directed line: `•──→•` becomes `•←──•` |
| 11 | `quantify` | m × e → a | Entity scaling in frame | One feature sized against its frame: a ratio | Scale entity to fill frame (∀ = all), shrink to point (∃ = some), or boundary-invert + complement (¬∃ = none) |
| 12 | `bind` | e × a → a | Variable slot + binding arrows | Co-reference: marks joined by binding runs inside one frame | Draw hollow marks (○_x) for variable slots and filled marks (●_x) for bound references, linked by dashed arrows |
| 13 | `modify_assertion` | m × a → a | Frame boundary decoration | The frame's run takes a repeated pattern along its length | Apply border style to assertion frame: dotted = evidential, double = emphatic, wavy = hedged |

---

## Detailed Visual Specifications

### Each operation, drawn

**predicate(e₁, r, e₂) → a**
```
  ┌─────────────────┐
  │  △ ───→─── ○    │   solid frame = asserted
  └─────────────────┘
  entity₁  relation  entity₂
```
A closed run separates inside from outside, and the frame holds the whole predication inside it. The
run between the two entities has two ends that differ, so it carries direction.

**modify_entity(m, e) → e**
```
  Before: △          After: ▲ (scaled up)
  Before: △          After: △ rotated 45°
```
The modifier sets which transformation applies (Erlangen hierarchy: isometry, similarity, affine,
projective, topological).

**modify_relation(m, r) → r**
```
  Before: ──→──      After: ══→══ (thickened/intensified)
  Before: ──→──      After: ~~→~~ (curved/softened)
```
Weight and turning are settings of one run; changing them changes the relation and leaves the two
entities where they are.

**negate(a) → a**
```
  Before:  ┌───────────────┐      After:  ┌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┐
           │  △ ───→─── ○  │              ╎  △ ───→─── ○  ╎
           └───────────────┘              └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘
           ASSERTED (solid)               DENIED (dashed)
```
The content is unchanged. Only the frame boundary's style flips. A broken run no longer closes on
itself all the way round, and that may be why the dashed frame reads as an assertion withheld.

**conjoin(a₁, a₂) → a** (derived from {negate, disjoin})
```
  ┌───────────┐
  │  △──→──○  ├───────────┐
  │           │  □──→──◇  │
  └───────────┤           │
              └───────────┘
  Overlapping frames = conjunction (AND)
```
Where two closed runs overlap, the shared region lies inside both at once.

**disjoin(a₁, a₂) → a**
```
  ┌───────────┐  ┌───────────┐
  │  △──→──○  │  │  □──→──◇  │
  └───────────┘  └───────────┘
  Adjacent frames = disjunction (OR)
```
Two frames side by side keep separate insides.

**embed(a) → e**
```
  Before:  ┌───────────────┐    After:  ┌─┐
           │  △ ───→─── ○  │           │·│  (shrunken to entity-scale)
           └───────────────┘           └─┘
```
The embedded assertion appears as a small enclosed shape inside larger constructions:
```
  ┌──────────────────────┐
  │  ┌─┐ ════→════ •     │
  │  │·│                  │
  │  └─┘                  │
  └──────────────────────┘
  "The fact that [embedded] causes [entity]"
```
Containment nests: the inner frame is a whole assertion, and at its new scale it stands as one entity
of the outer one.

**compose(r₁, r₂) → r**
```
  Before: •──r₁──→•   •──r₂──→•
  After:  •──r₁──→•──r₂──→•      (paths joined at shared point)
          └─── r₁ ∘ r₂ ────┘     (single composed relation)
```
Example: "father" ∘ "father" = "grandfather"

Position along a run produces order: r₁ comes before r₂ along the joined path.

**invert(r) → r**
```
  Before: •──→──•    "A acts on B"
  After:  •──←──•    "B is acted upon by A"
```
The arrow's direction reverses, and so does the path's parameterization.

**quantify(m, e) → a**
```
  Universal (∀):    ┌───────────┐
                    │  ●●●●●●●  │   Entity fills frame = "ALL things"
                    └───────────┘

  Existential (∃):  ┌───────────┐
                    │        •  │   Entity small/localized = "SOME thing"
                    └───────────┘

  Negative (¬∃):    ┌╌╌╌╌╌╌╌╌╌╌╌┐
                    ╎     ○     ╎   Boundary-inverted + complement = "NO thing"
                    └╌╌╌╌╌╌╌╌╌╌╌┘
```
One feature sized against another produces ratio. Here the entity is sized against its frame, and the
proportion it fills is the quantity. The graded proportions between "all" and "some" (fill proportion
p) are drawn in `writers-companion.md` §5.1.

**abstract(e) → m**
```
  Step 1: Original entity         Step 2: Extract outline        Step 3: Apply as modifier

    ┌───┐                            ┌───┐                         ┌───┐
    │ ⬠ │  "wood"             →     │   │  "wooden"          →    │ △ │  "wooden thing"
    │   │  (filled entity)           └───┘  (outline only,         └───┘  (target entity
    └───┘                                    no content)                    reshaped by
                                                                           wood-outline)
```

The visual convention: **abstract = boundary extraction (∂)**. Draw the entity's outline without fill
or internal content. This empty outline IS the modifier: a shape-template. When applied (via
`modify_entity`), the outline encloses or reshapes the target entity.

More examples:
```
  ● "circle"     →    ○ "circular"      (filled → unfilled)
  △ "triangle"   →    △ "triangular"    (outline, no marked center)
  ■ "square"     →    □ "square-like"   (filled → unfilled)
```

**What the construction produces.** The formal definition says `abstract(e) = T_C`, the
shape-imposing transformation derived from the entity's convex hull. The visual "outline only" is
exactly the convex hull boundary: the geometric information that `T_C` preserves and imposes.
Stripping the interior content leaves only the shape, apart from the particular contents.

**bind(e_x, a) → a**
```
  ┌─────────────────────────┐
  │  ○_x ──→── ●_x ──→── ● │   ○_x = variable slot (hollow)
  │       ╌╌╌╌╌╌╌╌╌╌╌╌>     │   ●_x = bound reference (filled)
  └─────────────────────────┘   ╌╌╌> = binding arrow (dashed)
```
Variable slots introduce a bound variable (hollow mark with subscript). Each bound reference (filled
mark with the same subscript) co-refers. Dashed binding arrows connect slots to their references.
Scope is the enclosing assertion frame.

**modify_assertion(m, a) → a**
```
  Evidential:     ┌·····················┐
    (?{...})      ·  △ ───→─── ○       ·   dotted border = reported/uncertain
                  └·····················┘

  Emphatic:       ╔═════════════════════╗
    (!{...})      ║  △ ───→─── ○       ║   double border = emphasized/certain
                  ╚═════════════════════╝

  Hedged:         ┌~~~~~~~~~~~~~~~~~~~~~┐
    (~?{...})     ~  △ ───→─── ○       ~   wavy border = hedged/tentative
                  └~~~~~~~~~~~~~~~~~~~~~┘
```
The modifier transforms the assertion's frame boundary, not its content. This is distinct from
`negate` (which flips solid↔dashed): here the *style* of the boundary changes to encode epistemic
attitude. The wavy border is a frame whose run alternates side to side, a Wave closed on itself.

---

## Reverse Mapping: Visual → Algebraic

| Visual Pattern | How the features stand | Σ_UL Operation(s) |
|---|---|---|
| Enclosure with content inside | inside | `predicate` (if content is e-r-e structure) |
| Connected shapes inside frame | joined by a run, inside | `predicate(e₁, r, e₂)` |
| Transformed/resized entity | one feature, changed | `modify_entity(m, e)` |
| Curved/styled connection line | the joining run's settings changed | `modify_relation(m, r)` |
| Dashed frame boundary | the frame's run broken | `negate(a)`: denied assertion |
| Overlapping frames | overlapping | `conjoin(a₁, a₂)` |
| Adjacent (non-overlapping) frames | touching | `disjoin(a₁, a₂)` |
| Small frame nested inside construction | inside, scaled down | `embed(a)`: nominalized assertion |
| Shape outline used as modifier | a boundary taken apart from its contents | `abstract(e)` |
| Two arrows meeting at shared point | fused end to end | `compose(r₁, r₂)` |
| Reversed arrow direction | the same run, reversed | `invert(r)` |
| Entity filling entire frame | sized against the frame, p = 1 | `quantify(m_∀, e)`: universal |
| Small entity localized in frame | sized against the frame, p → 0⁺ | `quantify(m_∃, e)`: existential |
| Dashed frame + complement entity | the frame's run broken, complement inside | `quantify(m_¬∃, e)`: negative |
| Hollow marks (○_x) with dashed arrows to filled marks (●_x) | joined by binding runs | `bind(e_x, a)`: variable binding |
| Dotted/double/wavy frame boundary | the frame's run patterned | `modify_assertion(m, a)`: evidential/emphatic/hedged |

---

## Spatial Relationship → Operation Mapping

The spatial relationships of `../composition/composition-algebra.md` §I, with the names `ONTOLOGY.md`
uses for how two features stand:

| Spatial Relationship | How the features stand | Primary Σ_UL Operation | Notes |
|---|---|---|---|
| **Containment** | inside | `embed(a) → e` | Inner object is the embedded entity; outer is the assertion frame |
| **Intersection** | overlapping | `conjoin(a₁, a₂)` | Overlapping assertion frames = logical AND |
| **Adjacency** | touching | `disjoin(a₁, a₂)` | Side-by-side assertion frames = logical OR |
| **Separation** | apart | (no direct operation) | Two constructions with no operation between them |
| **Connection** | joined by a run | `predicate(e₁, r, e₂)` (within frame); `compose(r₁, r₂)` (between frames) | A line connecting two entities |

`ONTOLOGY.md` names six ways two features can stand: fused, inside, overlapping, crossing, touching,
apart. `compose`, two runs joined end to end into one path, may be read as the fused standing of two
relations. Crossing, two runs passing through each other, has no row of its own here yet; giving it
one is the next construction for this map.

---

## Independence & Derivability Notes

- Apart from `conjoin`, the operations in the master table are independent of one another.
- **conjoin** is derivable: `conjoin(a,b) = negate(disjoin(negate(a), negate(b)))` (De Morgan).
- The visual realization of conjoin (overlapping frames) remains a valid and useful construction
  pattern.
- **converse** (subject-object swap) is derivable: `predicate(e₂, invert(r), e₁)`, not a separate
  operation.
