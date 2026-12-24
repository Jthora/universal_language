# UL Formal Construction Grammar

> **A formal specification of well-formed UL constructions, bridging the Σ_UL algebra to the visual writing system.**
>
> Frame: [the ontology](../../ONTOLOGY.md). Every drawing is in the space by construction; this
> grammar picks out the constructions that read as expressions of Σ_UL.

This document defines what makes a **well-formed UL expression**: the construction rules a
writer follows and a machine parser enforces. It gathers the prose descriptions of
syntax-dictionary.md and grammar-book.md into one precise, implementable specification.

---

## 1. Design Constraints

UL is a **2D spatial language**, not a 1D string language. Standard BNF and PEG grammars assume
linear sequences. UL constructions are planar geometric configurations in which spatial
relationships (containment, connection, adjacency, overlap) carry the grammar.

So this is a **spatial construction grammar**: its rules define spatial configurations, not string
productions. Each rule specifies:
- **Input sorts** (which types of component are combined)
- **Spatial relationship** (how they are arranged)
- **Output sort** (which type the result belongs to)
- **Visual signature** (how to recognize it)

This grammar is equivalent to a **labeled graph grammar** whose nodes are geometric objects with
sorts and whose edges are spatial relationships.

---

## 2. Primitive Elements

### 2.1 Marks (Sort: Entity)

A **mark** is any compact geometric configuration in the symbol disc.

| Mark Type | Visual | Sort | What it carries |
|-----------|--------|------|-------|
| Point | • | e | the simplest entity: a location |
| Regular polygon | △, □, ⬠, ⬡, ... | e | its symmetry group sets which turns and mirrors change it (grammar-book.md §II) |
| Indexed mark | •_label | e | an entity told apart by its index |
| Circle | ○ | e | maximum symmetry: unchanged by every turn and mirror |

**Well-formedness:** any compact subset of ℝ² with a finite decoration (indexed points) is a mark.

### 2.2 Connectors (Sort: Relation)

A **connector** is a directed path between two marks.

| Connector Type | Visual | Sort | What it carries |
|----------------|--------|------|-------|
| Straight arrow | ──→── | r | the simplest relation: a direct connection |
| Curved arrow | ~~→~~ | r | a connection that turns along its length |
| Double arrow | ══→══ | r | a doubled stroke |
| Bidirectional | ←──→ | r | shorthand for the conjoin of a relation and its inverse |

**Well-formedness:** a connector has:
1. A **source**: its startpoint lies on or within a mark
2. A **target**: its endpoint lies on or within a mark
3. A **direction indicator**: an arrowhead or equivalent

### 2.3 Modifiers (Sort: Modifier)

A **modifier** is a geometric transformation. Modifiers appear as:
- A **scale change** applied to a mark or connector
- A **rotation** applied to a mark or connector
- The **outline** of an entity (the result of `abstract`) applied to another entity
- An **angle mark** between connectors
- A **translation** along the reading axis (earlier, later)
- A **curve-shape transformation** on a connector (open arc, closed sub-frame, repeating wave,
  truncated)
- A **stroke weight change** on a connector

See `ul-forge/crates/ul-core/src/composer.rs`.

### 2.4 Frames (Sort: Assertion)

A **frame** is a closed boundary containing a construction.

| Frame Type | Visual | Sign |
|------------|--------|---------|
| Solid boundary | `[  content  ]` | Asserted (σ = ⊕) |
| Dashed boundary | `╎  content  ╎` | Denied (σ = ⊖) |

**Well-formedness:** a frame boundary is a Jordan curve (a simple closed curve, no
self-intersections). Its interior holds at least one entity-relation-entity triple.

---

## 3. Construction Rules

Each construction rule corresponds to one Σ_UL operation. The rules are numbered C1–C13.

### C1: Predication — `predicate(e₁, r, e₂) → a`

**Spatial arrangement:**
```
  ┌─────────────────────┐
  │  mark₁ ──→── mark₂  │
  └─────────────────────┘
```

**Rule:** Place two marks and a connector inside a new frame.
- The connector's source lies on or in mark₁
- The connector's target lies on or in mark₂
- The frame encloses all three components
- The frame boundary is solid (asserted by default)

**Result sort:** Assertion (a)

**Recognition:** A frame containing two or more marks connected by at least one directed connector.

---

### C2: Entity Modification — `modify_entity(m, e) → e`

**Spatial arrangement:**
```
  Before: △              After: ▲ (scaled-up triangle)
  Before: •              After: •₁ (indexed point)
```

**Rule:** Apply a geometric transformation to a mark.
- Scale: change the size of the mark
- Rotate: change the orientation of the mark
- Shape-impose: overlay an outline (from `abstract`) onto the mark

**Result sort:** Entity (e): the same sort, in modified form

**Recognition:** A mark whose shape, size or orientation differs from its default settings.

---

### C3: Relation Modification — `modify_relation(m, r) → r`

**Spatial arrangement:**
```
  Before: ──→──             After: ══→══ (thickened)
  Before: ──→──             After: ~~→~~ (curved)
  Before: ──→──  (centre)   After: ←──→── (displaced left: earlier)
  Before: ──→──             After: ─⌢→⌢─ (open arc)
```

**Rule:** Apply a geometric transformation to a connector.
- Scale: thicken or thin the connector's stroke
- Curve: change the path's curvature
- Style: change the stroke pattern (solid, wavy, and so on)
- Translate: displace along the reading axis (earlier, later; see `ul-forge/crates/ul-core/src/composer.rs`)
- Shape: open arc, closed sub-frame, repeating wave, truncated (see `ul-forge/crates/ul-core/src/composer.rs`)

**Result sort:** Relation (r): the same sort, in modified form

**Recognition:** A connector whose visual properties (thickness, curvature, style, position,
shape) differ from the default straight arrow.

---

### C4: Negation — `negate(a) → a`

**Spatial arrangement:**
```
  Before:  ┌───────────────┐      After:  ┌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┐
           │  △ ───→─── ○  │              ╎  △ ───→─── ○  ╎
           └───────────────┘              └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘
           σ = ⊕ (solid)                  σ = ⊖ (dashed)
```

**Rule:** Flip the frame boundary style.
- Solid → dashed (asserted → denied)
- Dashed → solid (denied → asserted)
- Content inside the frame is unchanged

**Result sort:** Assertion (a): the same content, opposite assertional sign

**Recognition:** A dashed-boundary frame. (Solid = default, asserted; dashed = negated, denied.)

---

### C5: Conjunction — `conjoin(a₁, a₂) → a`

**Spatial arrangement:**
```
  ┌───────────┐
  │  content₁ ├───────────┐
  │           │  content₂ │
  └───────────┤           │
              └───────────┘
```

**Rule:** Two assertion frames with overlapping boundaries.
- The overlap region belongs to BOTH assertions
- The merged construction is a single compound assertion

**Derivability:** `conjoin(a₁, a₂) = negate(disjoin(negate(a₁), negate(a₂)))`. This rule is a
convenience: it is derivable from C4 (negation) and C6 (disjunction).

**Result sort:** Assertion (a)

**Recognition:** Two frames whose boundaries intersect (spatial overlap).

---

### C6: Disjunction — `disjoin(a₁, a₂) → a`

**Spatial arrangement:**
```
  ┌───────────┐  ┌───────────┐
  │  content₁ │  │  content₂ │
  └───────────┘  └───────────┘
```

**Rule:** Two assertion frames placed adjacent (touching but not overlapping).
- The frames share a boundary segment or are immediately adjacent
- Their interiors do not overlap

**Result sort:** Assertion (a)

**Recognition:** Two frames that are adjacent (touching boundaries, no overlap).

---

### C7: Embedding — `embed(a) → e`

**Spatial arrangement:**
```
  Before:  ┌───────────────┐    After:  ┌─┐
           │  △ ───→─── ○  │            │·│  (shrunken frame)
           └───────────────┘            └─┘
```

**Rule:** Uniformly scale down an assertion frame and use it as an entity within another
construction.
- Scale factor λ ∈ (0, 1): the embedded frame is strictly smaller than full assertion scale
- The embedded frame keeps its internal structure
- In context, the shrunken frame occupies an entity position (connected to relations, inside
  larger frames)

**Result sort:** Entity (e)

**Recognition:** A small frame nested inside another construction, in a position where a mark
would otherwise appear.

---

### C8: Abstraction — `abstract(e) → m`

**Spatial arrangement:**
```
  Before:  ┌───┐           After:  ┌───┐
           │ ⬠ │                   │   │  (outline only)
           └───┘                   └───┘
```

**Rule:** Extract the entity's outline (boundary shape) and set its internal content aside.
- The outline is drawn without fill
- It is detached from its original position and becomes a free-standing modifier
- Applied to another entity (via C2), it reshapes the target's outline

**Result sort:** Modifier (m)

**Recognition:** An empty outline (no internal marks or connectors) used to modify another
entity's shape.

---

### C9: Composition — `compose(r₁, r₂) → r`

**Spatial arrangement:**
```
  Before:  •──r₁──→•   •──r₂──→•

  After:   •──r₁──→•──r₂──→•
                    ↑
              shared endpoint
```

**Rule:** Join two connectors at a shared endpoint.
- The target of r₁ is the source of r₂ (a shared mark)
- The composed relation spans from r₁'s source to r₂'s target
- If the endpoints do not coincide, a connecting segment is inserted

**Result sort:** Relation (r)

**Recognition:** A path passing through an intermediate mark: two sequential connectors sharing an
endpoint.

---

### C10: Inversion — `invert(r) → r`

**Spatial arrangement:**
```
  Before:  •──→──•     After:  •──←──•
```

**Rule:** Reverse the direction indicator on a connector.
- The arrowhead moves from target to source
- The path's direction of traversal reverses
- Every other connector property (curvature, thickness, and so on) is unchanged

**Result sort:** Relation (r)

**Recognition:** An arrow pointing against the default reading order.

---

### C11: Quantification — `quantify(m, e) → a`

**Spatial arrangement:**
```
  Universal (∀, p=1):    ┌───────────┐
                         │  ●●●●●●●  │   Entity fills the frame
                         └───────────┘

  Most (p≈0.7):          ┌───────────┐
                         │  ●●●●●    │   Entity fills ~70% of the frame
                         └───────────┘

  Few (p≈0.05):          ┌───────────┐
                         │       ••  │   Entity small but visible
                         └───────────┘

  Existential (∃, p→0⁺): ┌───────────┐
                         │        •  │   Entity point-like
                         └───────────┘

  Negative (¬∃):         ┌╌╌╌╌╌╌╌╌╌╌╌┐
                         ╎     •     ╎   Dashed frame + small entity
                         └╌╌╌╌╌╌╌╌╌╌╌┘
```

**Rule:** Scale an entity relative to a frame to express scope. The entity's area as a proportion
of the frame's area is the quantificational force:
- Entity fills the entire frame (p = 1): universal (all)
- Entity fills a majority (p > 0.5): most
- Entity fills a minority (p < 0.5): few, some
- Entity scaled to point-like (p → 0⁺): existential (some, a)
- Dashed frame + existential: negative universal (none), composed from C4 + C11

**Graduated quantification:** the fill proportion p ∈ [0,1] is continuous. See
`ul-forge/crates/ul-core/src/composer.rs` for the area-proportion formula and the p-ranges for
natural-language quantifiers.

**Result sort:** Assertion (a)

**Recognition:** A single entity inside a frame, where the entity's relative size gives the
quantificational scope.

---

### C12: Variable Binding — `bind(e_x, a) → a`

**Spatial arrangement:**
```
  Before bind:           After bind:
  ┌─────────────────┐    ┌─────────────────┐
  │  ○_x ──→ ●      │    │  ●_x ──→ ●      │
  │                 │ →  │     ↑ bound     │
  │  ○_x ──→ ●      │    │  ●_x ──→ ●      │
  └─────────────────┘    └─────────────────┘

  ○_x = hollow mark with index x (open slot)
  ●_x = filled mark with index x (bound variable)
```

**Rule:** Place an indexed hollow mark (○_x) in entity positions within a frame. Binding replaces
every ○_x with a filled mark (●_x), so all occurrences denote the **same** entity. The frame
boundary delimits the scope of the binding.

**Scope ordering via nesting:**
```
  ∀x. ∃y. x R y:

  ┌───────────────────────────────────────┐    bind(x): outer scope
  │   ┌───────────────────────────────┐   │
  │   │  ●_x ───R──→ ●_y              │   │    bind(y): inner scope
  │   └───────────────────────────────┘   │
  └───────────────────────────────────────┘
```

**Result sort:** Assertion (a)

**Recognition:** Hollow marks (○) with matching indices are open slots; filled marks (●) with
indices are bound variables. Frame nesting sets scope precedence: the outer frame has the wider
scope.

---

### C13: Assertion Modification — `modify_assertion(m, a) → a`

**Spatial arrangement:**
```
  Default:              ┌───────────────┐
                        │  ● ──→ ●      │   Solid frame: asserted
                        └───────────────┘

  Evidential:           ┌···············┐
                        ╎  ● ──→ ●      ╎   Dotted frame
                        └···············┘

  Emphatic:             ╔═══════════════╗
                        ║  ● ──→ ●      ║   Double frame
                        ╚═══════════════╝

  Hedged:               ┌~~~~~~~~~~~~~~~┐
                        │  ● ──→ ●      │   Wavy frame
                        └~~~~~~~~~~~~~~~┘
```

**Rule:** Modify the frame boundary's visual properties (thickness, pattern, texture) and leave
the content and the truth value as they are. The decoration carries the epistemic access,
emphasis or attitude taken toward the assertion.

**Composability with negate (C4):** negation flips σ (solid ↔ dashed for the truth value).
Assertion modification changes the frame decoration independently. Both can apply:
```
  ┌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┐
  ╎  ● ──→ ●      ╎   Dashed (denied) + dotted (evidential)
  └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘
```

**Result sort:** Assertion (a)

**Recognition:** The frame boundary's style marks assertion-level modification. Content and truth
value are kept; only the frame's visual properties change.

---

## 4. Construction Composition Rules

Larger UL expressions are built by **nesting** the construction rules. These meta-rules govern the
nesting:

### 4.1 Sort Compatibility

Every input slot of a construction rule takes a specific sort. A component fills a slot only when
its sort matches:

| Slot takes | Can be filled by |
|---|---|
| Entity (e) | A mark (§2.1), a modified mark (C2), or an embedded assertion (C7) |
| Relation (r) | A connector (§2.2), a modified connector (C3), a composed relation (C9), or an inverted relation (C10) |
| Modifier (m) | A transformation (§2.3) or an abstracted entity (C8) |
| Assertion (a) | A predication (C1), a negation (C4), a conjunction (C5), a disjunction (C6), a quantification (C11), a binding (C12), or an assertion modification (C13) |

### 4.2 Nesting Depth

Constructions nest to any depth through embedding:
```
Level 0: predicate(e₁, r, e₂) → a₁
Level 1: embed(a₁) → e₃; predicate(e₃, r', e₄) → a₂
Level 2: embed(a₂) → e₅; predicate(e₅, r'', e₆) → a₃
...
```

Each embedding (C7) turns an assertion into an entity, which opens the next level of nesting.

### 4.3 Disambiguation

When one visual construction could be parsed as more than one algebraic expression:

1. **Containment before connection:** a mark inside a frame is an entity IN that assertion, not a
   separate assertion.
2. **Connection before adjacency:** two marks joined by a connector are part of one predication,
   even when they are near another frame.
3. **Smaller is embedded:** a small frame inside a larger frame is an embedded entity (C7), not a
   separate assertion.
4. **Frame boundary style sets the assertional sign:** solid = asserted, dashed = denied. This
   comes before any reading of the content.

---

## 5. Reading Algorithm (Formal)

Given a UL construction, this five-pass algorithm extracts its algebraic expression:

**Pass 1 — Identify frames (Assertions):**
Find all closed boundaries (Jordan curves). Each is an assertion frame. Classify by boundary
style: solid (⊕) or dashed (⊖). Nested frames are embedded assertions.

**Pass 2 — Identify marks (Entities):**
Within each frame, find all compact configurations that are not connectors or sub-frames. Each is
an entity. Small nested frames are embedded entities (from C7).

**Pass 3 — Identify connectors (Relations):**
Find all directed paths connecting marks. Each is a relation. Note direction, curvature, style.

**Pass 4 — Identify modifiers:**
Detect transformations applied to marks (size changes, rotations) or connectors (curvature,
thickness). Detect empty outlines applied as shape modifiers (from C8).

**Pass 5 — Assemble the algebraic expression:**
- Each frame with marks and connectors → `predicate(e₁, r, e₂)` (C1)
- Nested small frames → `embed(a)` (C7)
- Overlapping frames → `conjoin(a₁, a₂)` (C5)
- Adjacent frames → `disjoin(a₁, a₂)` (C6)
- Dashed frame → `negate(a)` (C4)
- Sequential connectors sharing an endpoint → `compose(r₁, r₂)` (C9)
- Reversed connector → `invert(r)` (C10)
- Entity filling its frame → `quantify(m_∀, e)` (C11)
- Entity point-like in its frame → `quantify(m_∃, e)` (C11)
- Transformed marks → `modify_entity(m, e)` (C2)
- Transformed connectors → `modify_relation(m, r)` (C3)
- Empty outline modifying a mark → `abstract(e) → m`, then `modify_entity(m, e')` (C8 + C2)
- Hollow marks (○_x) with matching indices → open slots; filled marks (●_x) with indices → `bind(e_x, a)` (C12)
- Frame boundary decoration (dotted, double, wavy) → `modify_assertion(m, a)` (C13)

---

## 6. Writing Algorithm (Formal)

Given a Σ_UL algebraic expression, construct its visual realization:

**Step 1 — Parse the expression tree:**
Decompose the expression into its operation applications. Identify the root (outermost operation)
and the leaves (atomic entities, relations, modifiers).

**Step 2 — Allocate spatial positions:**
Assign positions to entities (marks) within the symbol disc. Entities in the same predication sit
close together.

**Step 3 — Draw connectors:**
For each `predicate(e₁, r, e₂)`, draw a directed path from mark₁ to mark₂. Style the connector
according to any `modify_relation` applications.

**Step 4 — Draw frames:**
For each assertion, draw a closed boundary around its content. Use a solid boundary for
assertions (σ = ⊕), dashed for negations (σ = ⊖).

**Step 5 — Handle compositions:**
- `conjoin`: overlap the frames of the two assertions
- `disjoin`: place the frames adjacent
- `embed`: scale the assertion frame down and use it as a mark
- `compose`: route connectors through shared intermediate marks
- `quantify`: scale the entity large (∀), proportional (p), or small (∃) within its frame
- `bind`: place indexed hollow marks (○_x) at entity positions; replace them with filled marks
  (●_x) to show binding. Nest frames for scope ordering
- `modify_assertion`: style the frame boundary (dotted, double, wavy) and leave the content and σ
  as they are

**Step 6 — Apply modifiers:**
Transform marks and connectors according to the modifier specifications.

**Step 7 — Check:**
Apply the reading algorithm (§5) to the finished construction and confirm that it returns the
original algebraic expression.

---

## 7. Toward Machine Parsing

### 7.1 Computational Model

A machine parser for UL needs:
1. **2D spatial segmentation**: identify frames, marks and connectors in a planar image
2. **Graph extraction**: build a labeled graph whose nodes are marks and frames and whose edges are
   connectors and spatial relationships
3. **Grammar matching**: match the graph against the construction rules C1–C13
4. **Expression assembly**: compose the matched rules into a Σ_UL expression tree

### 7.2 Complexity

- **Spatial segmentation** is O(n log n) for n geometric primitives (standard computational
  geometry)
- **Graph extraction** is O(n) given segmented primitives
- **Grammar matching** carries the cost: 2D graph-grammar parsing is NP-hard in general, and UL's
  sort-typed rule set (C1–C13) narrows the search space considerably
- **Expression assembly** is O(n) given matched rules

For UL expressions of bounded nesting depth and a bounded number of entities, parsing is
tractable.

### 7.3 Serialization

For machine interchange, UL expressions serialize as typed S-expressions:

```
(predicate
  (modify_entity scale:2 (mark triangle))
  (relation arrow)
  (embed
    (predicate
      (mark circle)
      (invert (relation arrow))
      (mark point))))
```

This serialization is unambiguous and maps directly to the Σ_UL algebra. See `ul-forge/schemas/`
for the implemented machine-readable formats.
