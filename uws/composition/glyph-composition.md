# Glyph Composition Algebra

> The formal theory of how symbols combine into new symbols of increasing definition.
> Composition is the engine of UL's generativity: a finite generating set reaches a space without an
> outer edge.
>
> Frame: [the ontology](../../ONTOLOGY.md). Universal means the universe itself: anywhere the
> mathematics is the same, these compositions can be built and produce the same relationships.

**TL;DR:** Two closed regions on a surface stand in exactly one of four ways (containment,
intersection, adjacency, separation), and a run between two separated regions adds a fifth
arrangement, connection; open runs add crossing and fusion, completing the ontology's list of how
two features stand. Composition has no depth limit, and each step adds structure to its parts.
Layers, z-ordering, alignment, grouping and scale are settings of a composition. This document also
sets out what digital text formats (fonts, SVG, Canvas) hold and what a construction needs, and
specifies three digital layers: **UL-Script** (an ASCII, keyboard-friendly structural encoding),
**UL-GIR** (a geometry-native intermediate representation in which the primitives ARE geometric
objects), and a **rendering engine** that turns GIR into visual output.

**Prerequisites:** [Symbology](../symbology/symbol-map.md) (the primitives), [Syntax](../syntax/syntax-dictionary.md) (the algebraic operations). **Reading time:** ~25 minutes.

### How This Document Relates to Its Siblings

| If you need... | Consult | Why |
|----------------|---------|-----|
| What the primitives are | **Symbology** (symbol-map.md) | Symbology defines the pieces; this document defines how pieces compose visually |
| The algebraic rules for valid constructions | **Syntax** (syntax-dictionary.md) | Syntax gives the Σ_UL type system; this gives the geometric composition algebra |
| What symmetry lets a symbol carry | **Grammar** (grammar-book.md) | Grammar reads symmetry; composition keeps or breaks it |
| Records of distinguished constructions | **Lexicon** (lexicon.md) | The Lexicon writes records; compounds build on them |
| Neighbouring compositions | **Thesaurus** (thesaurus.md) | The Thesaurus maps categories; composition generates their members |
| How to actually write and read | **Writer's Companion** (writers-companion.md) | Step-by-step pen-and-paper procedures for compound construction |

---

## 0. THE CENTRAL QUESTION

The Symbology defines the six primitives (with the empty surface and the slot) and the composition
operations of its §III. The Syntax defines the operations of Σ_UL with their type signatures. They
give the *atoms* and the *rules*, and leave a question open:

> **When I draw one symbol on top of another, or next to another, or inside another — what exactly happens to the meaning? What are the complete rules? How deep can this go?**

This document answers that question.

---

## I. THE SPATIAL RELATIONSHIPS

Two closed regions on the same surface stand in exactly one of four topologically distinct ways
(§1.6). A run drawn between two separated regions gives a fifth arrangement, connection. Open runs,
which have no interior, reach two further standings, crossing and fusion, and together these make
the ontology's list of how two features stand: fused, inside, overlapping, crossing, touching,
apart.

### 1.1 Containment (A inside B)

```
  ┌───────────────┐
  │   ┌───────┐   │
  │   │       │   │
  │   │   A   │ B │
  │   │       │   │
  │   └───────┘   │
  └───────────────┘
```

**Topology:** A ⊂ B (proper subset)
**What it produces:** containment: A within B.
**Σ_UL mapping:** `embed(a) → e` (an assertion becomes an entity within an enclosure), or entity
nesting

**Containment builds hierarchies.** A point inside a triangle inside a circle (• ∈ △ ∈ ○) is three
levels; each nesting layer adds one level of categorization.

### 1.2 Intersection (A overlaps B)

```
  ┌──────────┬─────────┐
  │          │         │
  │    A     │∩│  B    │
  │          │         │
  └──────────┴─────────┘
```

**Topology:** int(A) ∩ int(B) ≠ ∅, A ⊄ B, B ⊄ A (partial overlap)
**What it produces:** a shared region that belongs to both A and B.
**Σ_UL mapping:** `conjoin(a₁, a₂)`: logical AND

**The overlap region is itself an object.** Marks placed in it stand inside both A and B at once.
It is a new region, which neither A nor B has alone: the whole has something no part had.

### 1.3 Adjacency (A touches B)

```
  ┌──────────┐┌──────────┐
  │          ││          │
  │    A     ││    B     │
  │          ││          │
  └──────────┘└──────────┘
```

**Topology:** ∂A ∩ ∂B ≠ ∅, int(A) ∩ int(B) = ∅ (boundaries touch, interiors do not)
**What it produces:** contact with no shared interior; order, when read along the reading direction.
**Σ_UL mapping:** `disjoin(a₁, a₂)`: logical OR; or sequential composition (left → right = order)

**Adjacency without overlap keeps two interiors apart while their boundaries meet** at a point or
along a line.

### 1.4 Separation (A apart from B)

```
  ┌──────────┐     ┌──────────┐
  │          │     │          │
  │    A     │     │    B     │
  │          │     │          │
  └──────────┘     └──────────┘
```

**Topology:** A ∩ B = ∅, ∂A ∩ ∂B = ∅ (completely disjoint)
**What it produces:** two regions apart: a distance.
**Σ_UL mapping:** no direct operation; separation is the absence of composition

**The size of the gap is a continuous setting.** Marks close together and marks far apart are the
same standing at different distances.

### 1.5 Connection (A linked to B by an explicit mark)

```
  ┌──────────┐─────────┌──────────┐
  │          │ ══════→ │          │
  │    A     │         │    B     │
  │          │         │          │
  └──────────┘─────────└──────────┘
```

**Topology:** A ∩ B = ∅, and a mark (line or curve) has one endpoint in A and one in B
**What it produces:** contact between A and B through a third feature; direction when the run's
ends differ.
**Σ_UL mapping:** `predicate(e₁, r, e₂)`: the fundamental assertion operation

**Connection is the relationship that adds structure between separated marks.** The properties of
the connecting mark (straight or curved, directed or undirected, thin or bold, angled) are settings
of the construction, as the Symbology lays them out.

### 1.6 The Region Standings Theorem

> **Theorem (Region standings):** For any two bounded closed regions A, B on an oriented 2D surface
> satisfying the Jordan Curve Theorem, exactly one of the following holds:
> 1. A ⊆ B or B ⊆ A (containment)
> 2. int(A) ∩ int(B) ≠ ∅ ∧ A ⊄ B ∧ B ⊄ A (intersection)
> 3. ∂A ∩ ∂B ≠ ∅ ∧ int(A) ∩ int(B) = ∅ (adjacency)
> 4. A ∩ B = ∅ ∧ ∂A ∩ ∂B = ∅ (separation)
>
> Connection (5) is separation plus an additional mark bridging A and B, so it reduces to (4) plus
> a line primitive.

**Proof sketch:** by the Jordan Curve Theorem, each closed mark partitions the plane into interior
and exterior. Two such partitions interact in exactly the 4 configurations above. Connection is a
composite: separation (two marks) plus a line (a third mark). ∎

So, at the grain of two closed regions read by interior and boundary, these four standings and
connection are the whole basis for composing regions. Open runs add the two standings the ontology
lists beside them: **crossing** (two runs sharing a point where each passes through the other) and
**fusion** (two features joined into one run, as the Angle's two runs are joined at its corner).

---

## II. COMPOSITION DEPTH (LAYERS)

### 2.1 The Layer Hierarchy

Every symbol has a **composition depth**: the number of composition operations applied to reach it
from the primitives.

| Depth | Name | Description | Examples |
|-------|------|-------------|----------|
| **0** | Atomic | Primitive marks, no composition | •, ─, ∠, ◠, ~, ▮, ○, Ø |
| **1** | Simple compound | One composition operation | △{•}, •→•, ∠60°, ○{◠} |
| **2** | Complex compound | Two nested operations | ○{△{•}}, [•→•] (framed predication), •→○{•} |
| **3** | Embedded structure | Contains at least one embedded assertion | [FACT[•→•] →•], ○{[•→•] ∠60° [•→•]} |
| **4** | Recursive compound | Self-similar or deeply nested | ○{○{○{•}}}, [FACT[FACT[•→•]→•]→•] |
| **N** | Any depth | N composition operations deep | No bound |

### 2.2 The Definition Principle

> **Principle (Monotonic Definition):** Composition depth strictly increases specificity. A depth-N
> compound is *more defined* than any of its depth-(N−1) substructures.

**Why:** each composition operation adds one of:
- A region around (containment)
- A shared region (intersection)
- A contact with no shared interior (adjacency)
- A run between (connection)
- A transformation (a modifier)

None of these removes structure: they constrain, qualify or extend what was there. The compound is
always at least as specific as any of its parts.

**Consequence:** a symbol can always be made more precise by composing it further. There is no
maximum definition, just as a number can always take more decimal places.

### 2.3 Layer Reading Order

A multi-layer construction is read **outside-in**:

```
READING ORDER:
  Layer 0 (outermost frame)     → the assertion
    Layer 1 (main enclosures)   → its entities
      Layer 2 (inner structure) → their relations and settings
        Layer 3+ (embedded)     → embedded assertions, read the same way
```

This follows the five-pass reading procedure of the Writer's Companion and carries it to any depth.
At each layer the same five steps apply (enclosures → connections → angles → points → curvature).

---

## III. COMPOSITION PARAMETERS

Beyond the spatial relationships and the composition depth, several continuous and discrete
parameters shape how a composition reads.

### 3.1 Relative Scale

When A and B compose, their relative sizes are a ratio:

| Scale relationship | What it produces | Example |
|-------------------|---------|---------|
| A >> B (A much larger) | a large ratio: B sits at a detail scale inside A's | Large circle with a small inner point |
| A ≈ B (similar size) | a ratio near 1 | Two similar frames overlapping |
| A << B (A much smaller) | a small ratio: A sits at a detail scale inside B's | Tiny embedded frame inside a large frame |

**Scale ratio is continuous.** There are no discrete breakpoints: the relative size moves smoothly
from one end to the other, as angles move between their landmarks.

### 3.2 Relative Orientation (Rotation)

The angle between composed marks:

| Orientation | What it produces |
|-------------|---------|
| Aligned (0°) | one shared direction; parallelism |
| Perpendicular (90°) | zero projection of one on the other |
| Opposed (180°) | opposite directions |
| Rotated by θ | the opening θ on the continuum |

**Orientation keeps or breaks symmetry.** Two identical triangles composed at 0° (aligned) keep the
symmetry of a single triangle. Two equilateral triangles turned 60° against each other about a
shared centre form the hexagram, with a symmetry (D₆) that neither had alone. This is **symmetry
composition**: the symmetry group of the result depends on how the parts' symmetries interact.

### 3.3 Z-Ordering (Visual Depth)

When marks overlap, **which is drawn on top** is a setting:

| Z-order | What it produces |
|---------|---------------|
| A on top of B | an order: A drawn after B |
| B on top of A | the reverse order |
| Unclear or equal | no order between them: a true blend |

**Z-ordering convention:** in handwritten UL, z-order is the **drawing order**: what is drawn last
is on top. In digital UL, z-order is specified explicitly. Either way it is a chosen setting.

**Practical rule:** if z-order matters to a construction, make it visually unambiguous. If it does
not (a true blend), draw the marks so that neither clearly covers the other.

### 3.4 Alignment

Where composed marks sit against each other's centres:

| Alignment | What it produces |
|-----------|---------|
| Centre-aligned | symmetry about a shared centre |
| Offset vertically | order along the page's up (a chosen setting) |
| Offset horizontally | order along the reading direction: before and after |
| Offset diagonally | both orders at once |

### 3.5 Grouping

**Grouping determines what composes with what.** An enclosure boundary marks a group: everything
inside it composes first (forms a unit), and the unit then composes with what is outside.

```
  Without grouping:        With grouping:
  • → • → •                •→ ○{•→•}
  (a chain of three)       (a point related to the enclosed relation of two others)
```

**Grouping is the parenthesization of visual composition.** Enclosures ARE parentheses: they set
the order of evaluation. Without enclosures, marks compose left-to-right and outside-in by default.

---

## IV. COMPOUND TAXONOMY

Compound constructions can be classified by their composition structure:

### 4.1 By Spatial Relationship Used

| Type | Primary operation | Result |
|------|------------------|--------|
| **Nested** | Containment | Category hierarchy: • ∈ △ ∈ ○ |
| **Blended** | Intersection | A new shared region: A∩B |
| **Sequential** | Adjacency | Order, or alternatives: A│B |
| **Linked** | Connection | Relational structure: A—r→B |
| **Constellation** | Separation | Separate regions in one field: A   B   C |

### 4.2 By Composition Depth

| Type | Depth |
|------|-------|
| **Root** | 0 |
| **Stem** | 1 |
| **Word** | 2-3 |
| **Clause** | 3-4 |
| **Sentence** | 4-5 |
| **Paragraph** | 5-7 |
| **Document** | 7+ |

### 4.3 By Symmetry Behaviour

Composition can **keep**, **raise** or **break** the symmetry of its parts:

| Behaviour | How it happens | Result |
|----------|---------------|--------|
| **Symmetry-preserving** | Parts aligned along symmetry axes | The composite keeps its parts' symmetry |
| **Symmetry-increasing** | Parts arranged to create new symmetry | The composite has MORE symmetry than its parts (e.g., two triangles → hexagram) |
| **Symmetry-breaking** | Parts misaligned or placed asymmetrically | The composite has LESS symmetry |

**What symmetry lets a construction carry (Grammar §II):** breaking symmetry lets more turns and
mirrors produce distinct copies, so the construction carries more (direction, handedness): it is
more defined. Raising symmetry lets fewer changes carry information and adds regularity.

---

## V. THE COMPOSITION ALGEBRA

### 5.1 Formal Definition

The **composition algebra** of this document's title (GCA) is a tuple:

```
GCA = (M, ⊕, ⊗, ⊙, ‖, —, ε)

where:
  M       = set of all marks (constructions) on the symbol disc GS
  ⊕       = containment operation:  A ⊕ B = "B inside A"
  ⊗       = intersection operation: A ⊗ B = "A overlapping B"
  ⊙       = adjacency operation:    A ⊙ B = "A touching B"
  ‖       = separation operation:   A ‖ B = "A apart from B"
  —(r)    = connection operation:   A —r— B = "A related to B by r"
  ε       = empty mark (the empty surface)
```

### 5.2 Properties

| Property | Holds for ⊕ | Holds for ⊗ | Holds for ⊙ | Holds for ‖ | Holds for — |
|----------|-------------|-------------|-------------|-------------|-------------|
| Associative | Yes: (A⊕B)⊕C = A⊕(B⊕C) | Yes: (A⊗B)⊗C = A⊗(B⊗C) | Yes: (A⊙B)⊙C = A⊙(B⊙C) | Yes | Yes (compose) |
| Commutative | **No:** A⊕B ≠ B⊕A | Yes: A⊗B = B⊗A | **No:** order = sequence | Yes | **No:** A→B ≠ B→A |
| Identity | ε ⊕ A = A (the empty mark inside anything = just the thing) | No | No | No | No |
| Idempotent | **No:** A⊕A ≠ A (self-nesting ≠ self) | Yes: A⊗A = A | Yes: A⊙A = A | Yes: A‖A = A | **No** |
| Depth-increasing | **Yes:** always +1 | Sometimes | Sometimes | No | Sometimes |

**Containment (⊕) is non-commutative.** "A inside B" ≠ "B inside A": which is the container and
which the contained matters. This asymmetry is what gives nesting its power to build hierarchies.

### 5.3 Interaction Laws

The operations interact:

```
1. CONTAINMENT ABSORBS CONNECTION:
   If A ⊕ B and B —r— C, then A ⊕ (B —r— C)
   = "A contains [B related to C]"
   The connection is internalized within the container.

2. INTERSECTION DISTRIBUTES OVER ADJACENCY:
   A ⊗ (B ⊙ C) = (A ⊗ B) ⊙ (A ⊗ C)
   "A overlapping [B next to C]" = "[A overlapping B] next to [A overlapping C]"

3. CONTAINMENT IS TRANSITIVE:
   If A ⊕ B and B ⊕ C, then A ⊕ C
   "C inside B inside A" → "C is inside A" (nesting chains)

4. CONNECTION ENDS SEPARATION:
   If A ‖ B and we add A —r— B, then A is no longer separated from B
   Connection overrides separation.

5. ADJACENCY PROMOTES TO INTERSECTION:
   If A ⊙ B and we thicken the shared boundary, A ⊗ B
   Adjacency is the limiting case of intersection as overlap → 0.
```

---

## VI. CREATING NEW SYMBOLS OF INCREASED DEFINITION

### 6.1 The Definition Ladder

Each new symbol is constructed by climbing the composition ladder:

```
Level 0: •
Level 1: ○{•}
Level 2: ○{• →@60° •}
Level 3: □{○{• →@60° •}}
Level 4: ⬡{□{○{• →@60° •}}, □{○{...}}}
```

Each level adds definition: a Circle around a point; two points related at 60° inside it; a square
around that; a hexagon holding two such squares.

### 6.2 Three Methods for Increasing Definition

**Method 1: Deepening (Vertical Composition)**
Add a nesting layer. This places the existing symbol inside a further region.

```
•           → △{•}         → □{△{•}}        → ○{□{△{•}}}
```

**Method 2: Broadening (Horizontal Composition)**
Add adjacent or connected marks at the same depth. This relates the symbol to others.

```
•          → • → •        → • → • ← •      → • ↔ • ↔ •
```

**Method 3: Blending (Overlap Composition)**
Intersect with another symbol. This creates a new region in the overlap.

```
△          → △ ⊗ ○        → △ ⊗ ○ ⊗ □
```

### 6.3 Compound Stability

Some compositions settle into units that a reader takes in at once rather than decomposing each
time.

**Stability criteria:**
1. **Geometric naturalness:** does the compound have more symmetry than expected? (If so, it is a
   natural "attractor" in composition space.)
2. **Use:** how often the construction is built.
3. **Decomposition transparency:** can a reader see the composition structure at once?

**Example of high stability:** ○{•}, a circle containing a point:
- Geometrically natural (the closed run with the largest symmetry group around the simplest
  feature)
- Transparently decomposable (one enclosure, one point)

**Example of low stability:** ⬡{□{↔,↔,↔},{•,•,•}}, a multi-level compound:
- Lower symmetry than its parts separately
- Several decomposition steps

---

## VII. BEYOND LAYERS: WHAT ELSE MATTERS

### 7.1 Dimensions of Composition

When two constructions compose, the result is set not only by *which* spatial relationship they
have, but by several dimensions at once:

| Dimension | What it sets | How to control it |
|-----------|----------------|-------------------|
| **Spatial relationship** | Logical connective (AND, OR, containment, relation) | Choose containment, intersection, adjacency, separation, or connection |
| **Depth** | Levels of nesting | Add or remove nesting layers |
| **Scale ratio** | A ratio of sizes | Make one part larger or smaller |
| **Orientation** | An opening or turn | Rotate parts against each other |
| **Z-order** | Drawing order | Draw one part last (on top) |
| **Alignment** | Position against a shared centre | Centre, offset vertically, offset horizontally |
| **Connection properties** | The relation's settings | Straight or curved, directed or undirected, thin or bold, solid or dashed |
| **Boundary properties** | The boundary's symmetry group | Triangle, square, pentagon, hexagon, circle (for enclosures) |
| **Transformation** | A transformed copy | Scale, rotate or reflect the compound after composing |

### 7.2 The Full Composition Decision Space

Composing construction A with construction B takes (at least) these decisions:

```
COMPOSITION DECISION TREE:

1. SPATIAL RELATIONSHIP: How do A and B stand?
   ├── Containment: A inside B (or B inside A?)
   ├── Intersection: A overlapping B
   ├── Adjacency: A touching B (left-right? top-bottom?)
   ├── Separation: A apart from B (how far?)
   └── Connection: A linked to B (by what kind of mark?)

2. SCALE: How big is A relative to B?
   ├── A >> B
   ├── A ≈ B
   └── A << B

3. ORIENTATION: What angle between A and B?
   ├── 0° (one direction)
   ├── 60° (equilateral corner)
   ├── 90° (zero projection)
   ├── 120° (hexagonal corner)
   ├── 180° (opposite directions)
   └── θ° (the continuum)

4. Z-ORDER: When overlapping, which is in front?
   ├── A in front
   ├── B in front
   └── Equal (true blend)

5. ALIGNMENT: Where is A relative to B's centre?
   ├── Centred (symmetric composition)
   ├── Offset up/down
   ├── Offset left/right
   └── Offset diagonal (both)
```

This is a **composition space of five dimensions**, with discrete and continuous parameters. A
finite generating set with these settings reaches a space without end.

---

## VIII. INTERSECTION vs. ADJACENCY: THE CRITICAL DISTINCTION

The user asks: "Do symbols have to be intersecting or can they just be next to each other?"

**Both are valid, and they produce different things:**

### 8.1 When to Intersect (Overlap)

Intersect when:
- Both hold **at once** (logical AND)
- A **new region** in the overlap is wanted, one neither part has alone
- The two parts are **inseparable** in the construction

```
  △ ⊗ ○ : a triangle and a Circle overlapping.
          The overlap region (△ ∩ ○) belongs to both.
```

### 8.2 When to Be Adjacent (Touching)

Use adjacency when:
- The two are **alternatives** (logical OR)
- A **sequence** is wanted (order along the reading direction)
- The two parts **meet and stay distinct**

```
  △ ⊙ ○ : a triangle touching a Circle, interiors apart.
          Read left to right, it is also an order: △ before ○.
```

### 8.3 When to Separate (Gap)

Use separation when:
- The two parts have **no direct logical connection**
- A **distance** between them is wanted (the gap size is the distance)
- The marks are part of a **constellation**: a field of separate regions

```
  △     ○ : a triangle and a Circle apart, on one page.
```

### 8.4 Visual Summary

```
  INTERSECTING:         ADJACENT:            SEPARATED:
  ┌────╱────┐           ┌──────┐┌──────┐    ┌──────┐  ┌──────┐
  │  A ╳ B  │           │  A   ││  B   │    │  A   │  │  B   │
  │   ╲╱    │           │      ││      │    │      │  │      │
  └─────────┘           └──────┘└──────┘    └──────┘  └──────┘
  "A AND B"             "A OR B" / "A, B"   "A.  B."
  (a shared region)     (contact, interiors   (apart)
                         apart)
```

---

## IX. MULTI-SYMBOL COMPOSITION PATTERNS

### 9.1 Ternary and Higher Composition

The system formally defines binary operations (two operands), and three or more constructions
often compose at once. The rules:

**Ternary containment:** A ⊕ B ⊕ C = deep nesting
```
  ○{□{△{•}}}
  Reading: outside-in, each layer holds the next
```

**Ternary intersection:** A ⊗ B ⊗ C = a three-way blend
```
  △ ⊗ □ ⊗ ○
  The triple-overlap region belongs to all three
```

**Ternary adjacency:** A ⊙ B ⊙ C = a sequence, or several alternatives
```
  △ ⊙ □ ⊙ ○ : △, then □, then ○ (sequence)
              or △ OR □ OR ○ (alternatives)
```

**Mixed composition:** different relationships for different pairs
```
  (A ⊕ B) ⊙ (C ⊕ D) = "[B-inside-A] next to [D-inside-C]"
  Two nested units side by side: adjacency of containments
```

### 9.2 Radial Composition

Instead of linear (left-to-right), marks can compose **radially** around a centre:

```
       ○
      / \
     △   □
      \ /
       ⬡

  Four enclosures arranged around a centre, connected radially.
  This is NOT sequential: it is a simultaneous field.
  Reading: identify the centre first, then the periphery.
```

### 9.3 Fractal / Self-Similar Composition

A construction can contain a smaller copy of itself:

```
  ○{○{○{•}}}          Circles nested around a point

  △{•, △{•, △{•}}}    Self-similar hierarchy: a fractal triangle structure
```

**Self-similar composition is the geometric basis of recursion.** The fixed point
○∞ = ○{○{○{...}}} is the limit of endless self-nesting: an enclosure whose content is itself.

### 9.4 Tabular Composition

Marks arranged in a regular grid:

```
  • • • •
  • • • •
  • • • •

  A grid of entities: repetition along two directions.
  The grid produces number in rows and columns, regularity, pattern.
```

---

## X. TOWARD A RENDERING SYSTEM

### 10.1 Architecture Overview

A UL rendering system has three components:

```
┌─────────────────────────────────────────────────────────┐
│                                                         │
│  INPUT          PROCESSING          OUTPUT              │
│  ─────          ──────────          ──────              │
│                                                         │
│  Natural     ┌──────────────┐                           │
│  Language ──→│   NL→UL      │                           │
│  (English,   │  Decomposer  │                           │
│   etc.)      └──────┬───────┘                           │
│                     │                                   │
│                     ▼                                   │
│  CSF Text   ┌──────────────┐                            │
│  ─────────→ │  Structural  │──→ JSON Structural         │
│             │   Parser     │    Encoding                │
│  JSON       └──────┬───────┘                            │
│  ─────────→        │                                    │
│                     ▼                                   │
│              ┌──────────────┐                           │
│              │   Geometric  │──→ SVG / Canvas /         │
│              │   Renderer   │    PNG / PDF              │
│              └──────────────┘                           │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### 10.2 Component 1: NL→UL Decomposer

**Purpose:** take a natural-language sentence and produce a UL structural encoding. The sentence's
words do not enter the construction: each becomes a slot index, and the words set beside the slots
belong to the lore.

**Pipeline:**

```
INPUT: a sentence of a natural language

Step 1: SEMANTIC PARSE
  → Identify entities: e₁, e₂
  → Identify the relation: r, identity at 0°
  → Identify the modifier: m

Step 2: UL SORT ASSIGNMENT
  → e₁ = Entity: a point
  → e₂ = Entity: ○{•} (Lexicon §4.1.1)
  → m  = Modifier: abstract(□), the square's outline
  → r  = Relation: at 0°

Step 3: OPERATION SELECTION
  → modify_entity(m, e₂) = □{○{•}}
  → predicate(e₁, r_0°, □{○{•}})

Step 4: STRUCTURAL ENCODING OUTPUT
  → JSON tree representing the full composition
```

**Implementation approach:** this is a **semantic parsing** task. Language models can perform
Steps 1–3 when given the UL specification as context. The system would:
1. Use the Lexicon's records for the constructions it writes out
2. Use the Grammar's decomposition for other constructions
3. Use the Syntax's type system to check sort assignments
4. Output the JSON structural encoding defined in writing-system.md §8.2

### 10.3 Component 2: Structural Parser

**Purpose:** convert between CSF text notation and the JSON structural encoding (both ways).

**This is a standard parser and serializer.** The BNF grammar for CSF is in writing-system.md §8.3.
The implementation is ordinary compiler construction:
- CSF → JSON: parse CSF with the BNF grammar, produce an AST, serialize to JSON
- JSON → CSF: walk the JSON tree, emit CSF tokens

### 10.4 Component 3: Geometric Renderer

**Purpose:** take a JSON structural encoding and produce a visual construction.

**This is the hard part.** It has several sub-problems:

**Sub-problem A: Layout**
Given a structural tree, decide where each mark goes in 2D space.

```
Layout algorithm:

1. ALLOCATE THE SYMBOL DISC: start with a unit circle (or a rectangle for documents)

2. PROCESS OUTSIDE-IN:
   a. Outermost frame → boundary of the symbol disc
   b. Entity enclosures → subdivide the interior
      - Containment: centre the child, scale it to fit inside the parent
      - Adjacency: place children side by side
      - Intersection: offset children so they overlap by ~30%
      - Separation: place children with the gap the distance setting gives

3. PLACE CONNECTIONS:
   - Straight lines: direct path between entity centres
   - Curved lines: arc between entities (curvature sets the path)
   - Directed lines: arrowhead at the endpoint

4. ADD MODIFIERS:
   - Scale transformations: resize the target
   - Rotations: rotate the target in place
   - Reflections: mirror the target

5. ADJUST FOR READABILITY:
   - Separate overlapping text labels
   - Keep a minimum mark size for visibility
   - Scale nesting depth to the available resolution
```

**Sub-problem B: Stroke Rendering**
Each mark is drawn with its visual properties:

| Mark type | Rendering |
|-----------|-----------|
| Point (•) | Filled circle, radius set by the scale modifier |
| Line (─) | Straight stroke joining two coordinates |
| Directed line (→) | Line + arrowhead at the endpoint |
| Angle (∠) | Two lines meeting at a point, with an arc indicator |
| Curve (◠) | Cubic Bézier or arc between two points, curvature as parameter |
| Wave (~) | A run whose curvature alternates sign lobe by lobe; lobes, rise and hand as parameters |
| Enclosure (▮) | Closed polygon or circle centred on its contents |
| Frame ([ ]) | Rectangular boundary around an assertion |

**Sub-problem C: Nesting Recursion**
For each level of nesting, apply the layout algorithm again at a reduced scale. The renderer
handles:
- Smooth scale reduction per level
- A minimum readable size (below it, a filled dot or an abbreviation)
- A practical depth set by the display's resolution (the algebra itself has no depth bound)

### 10.5 Rendering Output Formats

| Format | Use case | Properties |
|--------|----------|------------|
| **SVG** | Web display, scalable prints | Vector, scales without loss, CSS stylable, DOM-accessible |
| **Canvas/WebGL** | Interactive applications | Rasterized, fast, supports animation and interaction |
| **PNG/PDF** | Static documents, archival | Fixed resolution (PNG) or vector (PDF) |
| **ASCII art** | Text-only environments, terminals | Lossy, and readable in any text environment; the CSF text format serves this role |

### 10.6 Interactive Features

A rendering system should support:

| Feature | Purpose |
|---------|---------|
| **Zoom into nesting levels** | Move through composition depth interactively |
| **Hover for decomposition** | Show the Σ_UL operation tree on mouseover |
| **Click to edit** | Change the structural encoding and re-render in real time |
| **Animation of composition** | Show how a compound is built step by step |
| **Bidirectional editing** | Edit the visual → update the JSON; edit the JSON → update the visual |

---

## XI. NATURAL LANGUAGE → UWS TRANSLATION

### 11.1 The Translation Pipeline

```
INPUT: a sentence of any natural language
  │
  ▼
┌─────────────────────────────────────┐
│ 1. SYNTACTIC PARSE                  │
│    Identify: nouns, verbs, adj,     │
│    adverbs, connectives, scope      │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│ 2. SEMANTIC DECOMPOSITION           │
│    Map NL categories to UL sorts:   │
│    noun → Entity (e)                │
│    verb → Relation (r)              │
│    adj/adv → Modifier (m)           │
│    clause → Assertion (a)           │
│    "the fact that" → embed(a)       │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│ 3. OPERATION SELECTION              │
│    Walk the Writer's Companion      │
│    decision tree (§5.1):            │
│    - What type of statement?        │
│    - What type of relation?         │
│    - What modifiers?                │
│    - Any embedding/abstraction?     │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│ 4. LEXICON LOOKUP                   │
│    Check whether a sub-expression   │
│    matches a Lexicon record.        │
│    Use the record's construction    │
│    where one exists.                │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│ 5. STRUCTURAL ENCODING              │
│    Produce JSON tree per            │
│    writing-system.md §8.2           │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│ 6. COMPOSITION & LAYOUT             │
│    Apply GCA rules to determine     │
│    the spatial arrangement of all   │
│    marks in the symbol disc.        │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│ 7. RENDER                           │
│    Geometric Renderer → SVG/image   │
└─────────────────────────────────────┘

OUTPUT: a rendered UWS construction
```

The mapping in step 2 reads the structure of the input sentence. The words themselves become slot
indices, and the words set beside each slot belong to the lore.

### 11.2 Translation Examples

The two worked translations start from English sentences; the words stay out of the constructions.
The constructions they produce:

- **Example A:** `predicate(e₁, r, e₂) → a` with r directed (spatial contact), the whole translated
  leftward (earlier along the reading axis); e₁ and e₂ have no records in the Lexicon and are drawn
  as indexed points:

  ```
    ┌─────────────────────┐
    │  •₁ ──→── •₂        │  ← (shifted left: earlier)
    └─────────────────────┘
  ```

- **Example B:** `predicate(embed(a₁), r_causal, embed(a₂))`, with
  a₁ = `predicate(⬡{□{↔},{•,•,•}}, 𝒮, e_state)` (r an upward spiral 𝒮) and
  a₂ = `predicate(•↑, ━, e_state)` (r a bold horizontal line):

  ```
    ┌──────────────────────────────────────────────┐
    │   ┌───────────────┐                          │
    │   │ ⬡{□{↔},{•••}} │                          │
    │   │    𝒮          │  ══→══  [•↑ ━━━━ •]      │
    │   └───────────────┘                          │
    └──────────────────────────────────────────────┘
  ```

### 11.3 Implementation Strategy

The most practical implementation uses **a language model as the decomposition engine** and **a
deterministic renderer** for the visual output:

```
ARCHITECTURE:

  User input (natural language)
       │
       ▼
  ┌─────────────┐     ┌──────────────────────────────────┐
  │  LLM with   │     │ System prompt includes:          │
  │  UL Context │◄────│ - Σ_UL specification             │
  │             │     │ - Lexicon records                │
  │             │     │ - GCA composition rules          │
  │             │     │ - JSON schema for output         │
  └──────┬──────┘     └──────────────────────────────────┘
         │
         ▼ (JSON structural encoding)
  ┌──────────────┐
  │ Deterministic│
  │ Renderer     │──→ SVG Output
  │ (code)       │
  └──────────────┘
```

**Why this split?** The decomposition step (NL → UL sorts → operations) needs semantic
understanding, which language models do well. The rendering step (JSON → SVG) is purely geometric,
which deterministic code does well. Together they give reliable, reproducible visual output from any
natural-language input.

---

## XII. CRITIQUE: THE DIGITAL REPRESENTATION PROBLEM

### 12.1 What a Construction Needs and What Computers Provide

Sections I–XI describe a **2D geometric algebra**. Computers are built on a different substrate:

| What UL needs | What computers provide |
|---------------|----------------------|
| Continuous 2D plane with arbitrary mark placement | Discrete 1D character streams (text) or pixel grids (raster) |
| Marks defined by geometric properties (curvature, symmetry group, incidence) | Characters defined by Unicode codepoints; shapes defined by Bézier control points |
| Composition via spatial relationships (containment, intersection, adjacency) | Composition via concatenation (left-to-right, top-to-bottom) |
| Meaning in the *relationships between* marks | Meaning in the *identity of* individual characters |
| Scale, rotation, z-order as settings of the construction | Scale = font size (cosmetic), rotation = unsupported, z-order = unsupported |
| Nesting to any depth | Finite pixel resolution; finite font glyph tables |

**The difference is structural, not cosmetic.** Every digital text technology in use (Unicode,
OpenType, TrueType, WOFF, HTML/CSS, PDF, even SVG) treats writing as a 1D stream of discrete characters
laid out in rows. UL is a 2D continuous geometric field in which the spatial relationships ARE the
grammar.

### 12.2 What a Font Holds

A font maps character codes to glyph outlines. A construction needs more:

1. **A UL symbol is not atomic.** It is a compound construction that can contain other
   constructions recursively. A font holds a finite table of outlines; UL symbols are generated, not
   enumerated.

2. **Position is a setting.** In a line of text, "ab" and "ba" differ by the order of the codes. In
   UL, the *spatial position* of A against B within a 2D frame changes what the composition produces
   (containment, adjacency, overlap). A font has no way to say "this code goes inside that code".

3. **Overlap produces a region.** When two UL marks partially overlap, the overlap is a new region.
   Font rendering treats overlap as a visual defect (a kerning collision).

4. **Scale is a ratio.** A large circle containing a small point differs from two equal-sized
   marks. Fonts render every outline at one point size.

5. **Angle is a setting.** The rotation of one mark against another is part of the construction
   (0°, 90°, 180°: one direction, zero projection, opposite directions). Fonts do not support
   per-character rotation, and CSS `transform: rotate()` treats it as cosmetic.

6. **Ligatures are a finite table.** OpenType ligatures (fi → ﬁ) combine adjacent characters by
   pre-baked substitutions from a finite table, not by generative geometric composition. Every UL
   composition would take an endless ligature table.

**Summary:** fonts are **lookup tables**. UL composition is a **generative algebra**. A lookup table
lists; a generative algebra generates without end.

### 12.3 What SVG and Canvas Hold

SVG and HTML Canvas come closer: they can draw arbitrary shapes in 2D. They still differ from what a
construction needs:

**SVG:**
- Shapes are given by coordinate lists and path commands, not by geometric properties. A circle is
  `<circle cx="50" cy="50" r="40"/>`; there is no way to say "this is an SO(2)-symmetric enclosure
  containing an entity".
- Spatial relationships (containment, intersection) are computed by the renderer, not declared in
  the format. SVG has no native way to say "A contains B": A and B are placed so that one *happens
  to be* inside the other.
- No structural layer. An SVG file of paths is as opaque to a parser as a JPEG: without external
  metadata, the UL structure is not recovered.
- Composition is manual. Every position, curve control point and stroke width is given absolutely;
  there is no "place this triangle inside that circle at 60°".

**Canvas:**
- Immediate-mode rendering: draw commands produce pixels, with no retained scene graph. "What is
  inside this enclosure?" has no answer after drawing.
- Less structured than SVG: pure pixel manipulation.

**SVG and Canvas are *output formats*, not *representation formats*.** They render a construction;
the construction itself is carried by another layer. They are the paper, not the language.

### 12.4 The Three-Layer Solution

UL needs three distinct digital layers, each for a different job:

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│  LAYER 1: KEYBOARD SCRIPT                                   │
│  ─────────────────────                                      │
│  ASCII-friendly linear encoding for TYPING and TRANSMISSION │
│  Human-writable, machine-parseable, semantically lossless   │
│  Analogy: LaTeX source code, Lilypond notation              │
│                                                             │
│  "The thing you type"                                       │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  LAYER 2: GEOMETRIC INTERMEDIATE REPRESENTATION (GIR)       │
│  ────────────────────────────────────────────────           │
│  Geometry-native structural description                     │
│  All values are geometric: positions, angles, curvatures,   │
│  symmetry groups, containment relations, incidence          │
│  NOT pixels, NOT Bézier curves — actual geometry            │
│  Analogy: MathML, CSG (Constructive Solid Geometry)         │
│                                                             │
│  "The thing the machine understands"                        │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  LAYER 3: RENDERED OUTPUT                                   │
│  ────────────────────                                       │
│  Visual rendering to screen, paper, or other surface        │
│  SVG, Canvas, WebGL, PDF, pen-plotter, 3D print, etc.       │
│  Lossy: continuous geometry → finite resolution             │
│  Analogy: PDF output from LaTeX, audio from Lilypond        │
│                                                             │
│  "The thing you see"                                        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

Each layer has its own job; no single format serves all three.

---

## XIII. LAYER 1: THE KEYBOARD SCRIPT (UL-SCRIPT)

### 13.1 Requirements

The keyboard script is:
1. **Typeable** on a standard ASCII keyboard (no Unicode required)
2. **Parseable** into the geometric IR without ambiguity
3. **Human-readable**: a trained reader can read it without rendering
4. **Semantically lossless**: every composition parameter is expressible
5. **Compact**: not excessively verbose for simple constructions

### 13.2 Design Principles

The script is **not** a visual representation of UL. It is a **structural description language**,
as LaTeX describes mathematical formulas without visually being them:

| UL concept | LaTeX analog |
|-----------|-------------|
| Enclosure containing entity | `\frac{a}{b}`: a fraction holding numerator and denominator |
| Spatial relationships | `\underset{}{}`, `\overset{}{}`: relative positioning |
| Composition operations | `{}` grouping, `\left(\right)` matched delimiters |
| Geometric parameters | Numeric arguments to commands |

### 13.3 UL-Script Specification

**Primitives:**

```
VOID        .           Empty mark (the empty surface)
POINT       *           Point/Entity
LINE        --          Undirected line
ARROW       ->          Directed line (forward)
BACKARROW   <-          Directed line (backward)
BIARROW     <>          Bidirectional line
ANGLE       @60         Angle value (degrees)
CURVE       ~           Curve (generic)
SPIRAL      ~+          Spiral (increasing radius)
SINE        ~~          Sine wave
HELIX       ~|          Helix (curve with torsion)
```

**Enclosures (boundary shapes):**

```
TRIANGLE    /3{ ... }   or  tri{ ... }
SQUARE      /4{ ... }   or  sq{ ... }
PENTAGON    /5{ ... }   or  pent{ ... }
HEXAGON     /6{ ... }   or  hex{ ... }
CIRCLE      /0{ ... }   or  circ{ ... }
FRAME       [ ... ]     Sentence frame (assertion boundary)
```

The numeric notation `/N{...}` uses N = number of sides (0 = infinite = circle). It extends to any
polygon.

**Composition operators:**

```
CONTAINMENT     A { B }         B inside A
INTERSECTION    A & B           A overlapping B (AND)
ADJACENCY       A | B           A next to B (OR / sequence)
SEPARATION      A ; B           A apart from B
CONNECTION      A --r-> B       A connected to B by relation r
```

**Modifiers:**

```
SCALE UP        A^2             Scale A by factor 2
SCALE DOWN      A^0.5           Scale A by factor 0.5
ROTATE          A@90            Rotate A by 90°
REFLECT         A!              Reflect A (converse; for negation, flip the frame boundary)
DASH            A--             Dashed stroke (possibility for content; denied for a frame boundary)
Z-FRONT         A^z             Bring A to front
Z-BACK          A_z             Send A to back
```

**Structural operators:**

```
EMBED           #[ ... ]        Embed assertion as entity
ABSTRACT        %A              Abstract entity to modifier
COMPOSE         r1 . r2         Compose two relations
INVERT          r!              Invert a relation
QUANTIFY_ALL    *!              Universal quantifier (scaled to fill)
QUANTIFY_SOME   *?              Existential quantifier (small, offset)
```

### 13.4 Examples

**Simple assertion:** a predication
```
[ * ->@0 * ]
```

**Modified:** a triangle holding a point, related at 60° to a Circle holding a point
```
[ /3{*} ->@60 /0{*} ]
```

**Conjunction:** two predications overlapped
```
[ * ->@0 * ] & [ * ->@0 * ]
```

**Nested:** a Circle holding a point
```
/0{ * }
```

**Complex:** a point related at 0° to a square holding a Circle holding a point
```
[ * ->@0 /4{ /0{*} } ]
```

**Conditional:** two embedded assertions joined by ⟹
```
[ #[ /6{/4{<>},*,*,*} ~+ * ] =>@0 #[ *-> ** * ] ]
```

**Self-nesting:** Circles nested three deep around a point
```
/0{ /0{ /0{ * }}}
```

### 13.5 BNF Grammar for UL-Script

```bnf
<page>        ::= <statement> | <statement> <page_sep> <page>
<page_sep>    ::= '&&' | '||' | '>>' | '<<'

<statement>   ::= <frame> | <expr>
<frame>       ::= '[' <assertion> ']'
<assertion>   ::= <expr> <relation> <expr>
                |  <assertion> '&' <assertion>
                |  <assertion> '|' <assertion>
                |  <assertion> '!'
                |  '*!' <expr> ':' <assertion>
                |  '*?' <expr> ':' <assertion>

<expr>        ::= <atom>
                |  <enclosure>
                |  <embed>
                |  <expr> <modifier>
                |  '%' <expr>

<atom>        ::= '.'           (* void *)
                |  '*'           (* point *)
                |  '*' <id>      (* labeled point *)

<enclosure>   ::= <enc_type> '{' <contents> '}'
<enc_type>    ::= '/0' | '/3' | '/4' | '/5' | '/6' | '/' <number>
                |  'circ' | 'tri' | 'sq' | 'pent' | 'hex'
<contents>    ::= <expr> | <expr> ',' <contents>

<embed>       ::= '#' <frame>

<relation>    ::= <dir> '@' <number>
                |  <dir> '~' <number>
<dir>         ::= '->' | '<-' | '<>' | '--'

<modifier>    ::= '^' <number>   (* scale *)
                |  '@' <number>   (* rotate *)
                |  '!'            (* reflect *)
                |  '**'           (* bold *)
                |  '--'           (* dash *)
                |  '^z'           (* z-front *)
                |  '_z'           (* z-back *)

<id>          ::= [a-z][a-z0-9_]*
<number>      ::= [0-9]+ ('.' [0-9]+)?
```

---

## XIV. LAYER 2: GEOMETRIC INTERMEDIATE REPRESENTATION (UL-GIR)

### 14.1 Why a New Format?

Existing 2D formats describe *appearances*. UL-GIR describes *geometric structure*:

| Existing format | What it stores | What a construction also needs |
|-----------------|---------------|----------------------|
| SVG | Paths, coordinates, styles | Containment, symmetry groups, composition operations |
| PDF | Page descriptions, text positioning | Structure: PDF is still less structural than SVG |
| Canvas API | Draw commands | A retained scene graph; queryable structure |
| OpenSCAD/CSG | Constructive solid geometry (3D) | The right idea (constructive) in another domain (3D solids) |
| MathML | Mathematical structure | The right idea (semantic markup) for mathematics only |
| GeoJSON | Geographic geometry | Geometry-native, for geography |

UL needs something like **Constructive Semantic Geometry**: a format in which
- Every element is defined by its geometric properties (not pixel coordinates)
- Spatial relationships are **declared**, not rendered and inferred
- The format IS a scene graph that can be queried: "what is inside this enclosure?"
- Composition operations are first-class: containment, intersection and adjacency are operations
  of the format itself
- Symmetry groups are explicit metadata, not visually implied
- The format round-trips exactly: structure → render → re-parse → identical structure

### 14.2 UL-GIR Data Model

UL-GIR uses a **geometric scene graph**: a tree of typed nodes, each carrying geometric properties
and structural metadata:

```
GIR Document
├── metadata: { version, author, timestamp }
├── glyph_space: { shape: "circle", radius: 1.0, origin: [0,0] }
└── marks: [
      Mark {
        id: unique identifier
        type: "point" | "line" | "curve" | "angle" | "enclosure" | "frame"

        // GEOMETRIC PROPERTIES (primary — the actual data)
        geometry: {
          // For points:
          position: [x, y]  // relative to parent, normalized 0..1

          // For lines:
          start: ref(mark_id) | [x, y]
          end: ref(mark_id) | [x, y]
          direction: "forward" | "backward" | "both" | "none"

          // For curves:
          curvature: number       // κ: 0 = straight, >0 = curving
          curvature_type: "constant" | "increasing" | "periodic" | "decreasing"
          torsion: number         // τ: 0 = planar

          // For angles:
          vertex: ref(mark_id) | [x, y]
          ray1: ref(mark_id)
          ray2: ref(mark_id)
          degrees: number         // θ: the actual angle value

          // For enclosures:
          boundary: {
            sides: number        // 3=tri, 4=sq, 5=pent, 6=hex, 0=circle
            symmetry_group: string  // "D3", "D4", "D5", "D6", "SO2"
            orientation: number  // rotation of boundary in degrees
          }

          // For frames:
          boundary: {
            shape: "rectangle" | "ellipse" | "arbitrary"
          }
        }

        // SEMANTIC PROPERTIES
        sort: "entity" | "relation" | "modifier" | "assertion"
        operation: null | "predicate" | "modify_entity" | ... // which Σ_UL op created this

        // COMPOSITION PROPERTIES
        contains: [ref(mark_id), ...]    // containment: these marks are inside this one
        intersects: [ref(mark_id), ...]  // intersection: overlapping marks
        adjacent_to: [ref(mark_id), ...] // adjacency: touching marks
        connected_to: [{                 // connection: explicit relations
          target: ref(mark_id),
          via: ref(mark_id)    // the line/curve that connects them
        }, ...]

        // VISUAL MODIFIERS
        scale: number        // relative to parent (1.0 = normal)
        rotation: number     // degrees, relative to parent
        reflected: boolean   // mirrored
        z_order: number      // higher = in front
        stroke: {
          weight: "thin" | "normal" | "bold"
          style: "solid" | "dashed" | "dotted"
        }

        // NESTING (recursive)
        children: [Mark, ...]  // marks contained within this mark
      }
    ]
```

The `curvature_type` "periodic" carries the Wave: a run whose curvature alternates sign.

### 14.3 Design Decisions

**Positions are relative, not absolute.** Each mark's position is relative to its parent
container, normalized to [0,1]. So:
- The same structure renders at any size (scale-independent)
- Nesting works naturally: a child at [0.5, 0.5] is centred in its parent whatever the parent's size
- The renderer decides actual pixel coordinates; the GIR gives only *relationships*

**Spatial relationships are explicit, not computed.** The `contains`, `intersects` and
`adjacent_to` arrays declare structure. A renderer does not compute "is point P inside polygon Q?":
the GIR says. So:
- Parsing a GIR file recovers the full UL structure without geometric computation
- Two renderers always agree on the structure, even when they lay it out differently

**Symmetry groups are first-class metadata.** An enclosure with `symmetry_group: "D6"` can be
rendered as any D₆-symmetric shape (a regular hexagon at any orientation). The renderer chooses the
visual; the GIR holds it to the symmetry class. This is the right level of description: a
*geometric invariant*, not *coordinate data*.

**Angles are stored as numeric values, not as path control points.** A 60° angle IS 60°, not "two
segments that happen to make roughly 60° at this screen resolution". The construction survives any
rendering.

### 14.4 GIR Example: a point related to a square holding a Circle holding a point

```json
{
  "ul_gir": "1.0",
  "glyph_space": {"shape": "circle", "radius": 1.0},
  "marks": [
    {
      "id": "frame_1",
      "type": "frame",
      "sort": "assertion",
      "operation": "predicate",
      "geometry": {"boundary": {"shape": "rectangle"}},
      "children": [
        {
          "id": "e_1",
          "type": "point",
          "sort": "entity",
          "geometry": {"position": [0.2, 0.5]},
          "scale": 1.0,
          "stroke": {"weight": "normal", "style": "solid"}
        },
        {
          "id": "r_1",
          "type": "line",
          "sort": "relation",
          "geometry": {
            "start": {"ref": "e_1"},
            "end": {"ref": "e_2"},
            "direction": "forward"
          },
          "connected_to": [
            {"target": "e_1", "via": "r_1"},
            {"target": "e_2", "via": "r_1"}
          ],
          "stroke": {"weight": "normal", "style": "solid"}
        },
        {
          "id": "e_2",
          "type": "enclosure",
          "sort": "entity",
          "operation": "modify_entity",
          "geometry": {
            "position": [0.7, 0.5],
            "boundary": {
              "sides": 4,
              "symmetry_group": "D4",
              "orientation": 0
            }
          },
          "contains": ["e_3"],
          "children": [
            {
              "id": "e_3",
              "type": "enclosure",
              "sort": "entity",
              "geometry": {
                "position": [0.5, 0.5],
                "boundary": {
                  "sides": 0,
                  "symmetry_group": "SO2",
                  "orientation": 0
                }
              },
              "contains": ["e_4"],
              "children": [
                {
                  "id": "e_4",
                  "type": "point",
                  "sort": "entity",
                  "geometry": {"position": [0.5, 0.5]}
                }
              ]
            }
          ]
        }
      ]
    }
  ]
}
```

This GIR encodes: an assertion (frame) holding a predicate: entity₁ (a point) forward-related to
entity₂ (a D₄ square containing an SO(2) circle containing a point).

Any renderer receiving this GIR:
- Knows exactly what is inside what (containment is declared)
- Knows the symmetry groups (D₄, SO(2)) and can choose any compliant visual
- Knows the sort of every mark (entity, relation, assertion)
- Knows the composition operation (predicate at the frame, modify_entity at the square)
- Can rebuild the full UL decomposition without geometric inference

### 14.5 GIR vs. Existing Formats

| Property | UL-GIR | SVG | JSON (writing-system.md §8.2) | CSF (text) |
|----------|--------|-----|-------------------------------|------------|
| Geometry-native | **Yes**: angles, curvatures, symmetry groups are primary | No: coordinates/paths | Partial: has types, no geometry | No: linear text |
| Spatial relationships declared | **Yes**: contains, intersects, adjacent_to | No: inferred from coordinates | Partial: nesting implicit | No |
| Round-trips losslessly | **Yes**: structure survives render/re-parse | No: structure lost in paths | Mostly: some geometry lost | No: 2D→1D lossy |
| Renderable | Needs renderer | Directly renderable | Needs renderer | Needs renderer |
| Human-readable | Somewhat (JSON) | Somewhat (XML) | Somewhat (JSON) | **Yes** |
| Keyboard-typeable | No | No | No | Partially |
| Symmetry groups explicit | **Yes** | No | No | No |
| Sort/operation metadata | **Yes** | No | **Yes** | Partially |

**UL-GIR extends the JSON encoding of writing-system.md §8.2** with the geometric properties it
needs (symmetry groups, explicit angles, containment declarations): a geometric scene graph.

---

## XV. LAYER 3: THE RENDERING ENGINE (UL-RENDER)

### 15.1 From GIR to Pixels: What the Renderer Does

The renderer takes a UL-GIR document and produces a visual image. This is a **one-way, lossy**
process: geometry → pixels. The renderer makes the aesthetic decisions the GIR leaves open:

| GIR says | Renderer decides |
|----------|-----------------|
| "D₄-symmetric enclosure" | Exact square dimensions, line thickness, corner rounding |
| "Point at relative position [0.5, 0.5]" | Actual pixel coordinates, dot radius |
| "60° angle between these lines" | Exact line lengths, optional arc indicator style |
| "Scale factor 2.0" | How much larger in pixels, within layout constraints |
| "Mark A contains mark B" | Where exactly to place B within A for best readability |

**The renderer is an aesthetic engine held by geometric invariants.** It is free in visual style
and bound in structural relationships.

### 15.2 Rendering Algorithm

```
RENDER(gir_document):

  1. ALLOCATE CANVAS
     Read glyph_space → set up the coordinate system
     Determine output dimensions from the target format

  2. PROCESS MARKS (outside-in, top of tree first)
     For each mark in tree order:

     a. COMPUTE POSITION
        - Convert relative [0..1] position to absolute coordinates
        - Apply the parent's transform (scale, rotation)
        - Respect containment: children stay geometrically inside the parent

     b. COMPUTE GEOMETRY
        - Enclosure: generate the boundary path from sides + symmetry_group
          (D₃ → equilateral triangle, D₄ → square, SO(2) → circle, etc.)
          Apply the orientation rotation
        - Line/Curve: generate the path from start/end refs + curvature
          Apply stroke properties (weight, style, direction arrows)
        - Angle: generate two rays from the vertex + arc indicator
        - Point: generate a filled circle at the position

     c. APPLY MODIFIERS
        - scale → multiply dimensions
        - rotation → rotate around the mark's centre
        - reflected → mirror across the vertical axis
        - z_order → set draw order (higher z = drawn later = on top)
        - stroke properties → line weight, dash pattern

     d. RECURSE INTO CHILDREN
        For nested marks, set the parent boundary as the new coordinate frame
        Recurse with the scaled coordinate system

  3. RESOLVE INTERSECTIONS
     For marks declared as intersecting:
     - Compute the overlap region geometrically
     - Render the overlap region (possibly with distinct styling)
     - Handle z-ordering for the overlap

  4. DRAW CONNECTIONS
     For connected marks:
     - Draw the line/curve from source to target
     - Apply relation properties (curvature, direction, angle, style)
     - Attach arrowheads for directed relations

  5. DRAW ADJACENCIES
     For adjacent marks:
     - Position them so boundaries touch without overlapping
     - Keep the declared ordering (left-to-right or top-to-bottom)

  6. OUTPUT
     Serialize to the target format (SVG, PNG, PDF, Canvas commands)
```

### 15.3 Output Formats

The renderer targets several output backends:

| Backend | Format | Best for | Interaction |
|---------|--------|----------|-------------|
| **SVG** | Vector XML | Web display, print, archival | CSS styling, DOM manipulation, hover events |
| **Canvas 2D** | Raster bitmap | Real-time interactive display | Fast redraw, animation, touch/mouse input |
| **WebGL/GPU** | GPU primitives | Large constructions, 3D later, long documents | Massive parallelism, shader-based rendering |
| **PDF** | Page description | Print, formal documents | Static output |
| **Pen plotter** | G-code / HPGL | Physical drawing, art | Actual pen on paper: full circle back to handwriting |

### 15.4 Why This Architecture Works

The three-layer split gives each job the right tool:

```
HUMAN WRITES: UL-Script (ASCII, keyboard-friendly)
    │
    │  Parser (deterministic, ~500 lines of code)
    ▼
MACHINE STORES: UL-GIR (geometry-native, lossless)
    │
    │  Can be queried, transformed, compared, checked
    │  This is where AI systems exchange constructions
    │
    │  Renderer (deterministic, ~2000 lines of code)
    ▼
HUMAN SEES: Rendered visual (SVG/Canvas/PDF)
    │
    │  Optional: computer vision (ML model)
    ▼
MACHINE READS: Back to UL-GIR (lossy, useful for handwritten input)
```

**The GIR is the centre of gravity.** Everything converts to and from it. UL-Script is the
human-friendly input; rendered visuals are the human-friendly output; GIR is the machine-native
representation. AI agents exchange GIR, not text and not images.

---

## XVI. NEXT CONSTRUCTIONS

| Construction | Difficulty | What it opens |
|---------|-----------|--------|
| **Optimal 2D layout** for any nesting depth | Hard (NP-hard in general) | Rendering |
| **Canonical form for compositions** | Hard (equivalence of geometric constructions) | The key scheme already writes one canonical construction string per construction of features and placements and hashes it at each grain of sameness ([the ontology](../../ONTOLOGY.md), Keys); carrying frames and Σ_UL operations into the string extends it to the whole composition algebra, and gives the Thesaurus its categories at every grain |
| **Multi-page composition**: how constructions on different pages relate | Medium | Documents |
| **Animation**: a construction changing over time | Medium | Interactive UL |
| **3D composition**: from a 2D surface to a 3D volume | Research | New spatial relationships |
| **Automatic style**: pleasing layouts from the structural encoding | Medium | Rendering quality |
| **Disambiguation of NL→UL**: a sentence with two readings has two constructions (Grammar §X) | Medium (requires dialogue) | Reliable translation |
| **UL-GIR formal specification**: full schema, validation rules, versioning | Medium | Implementation |
| **UL-Script parser implementation**: BNF → working parser in several languages | Straightforward | Tooling |
| **Round-trip from ink**: how much structure survives render → computer vision → GIR | Hard (ML + geometry) | Handwritten input; the ontology's fitter, which finds the settings that redraw a drawing, is one route from ink to construction |
| **GIR diff/merge**: comparing and combining two GIR documents | Medium | Collaborative editing |
| **Sound and touch renderings**: GIR → audio and tactile output | Research | Further renderings of the same structure (the ontology: the Universal Writing System renders the structure on a surface; sound and touch are other renderings) |

---

## XVII. SUMMARY

### What You Now Know

1. **Two closed regions stand in one of four ways**, and connection adds a run between them; open
   runs add crossing and fusion
2. **Composition depth** (layers) increases monotonically: deeper = more defined
3. **Nine parameters** shape how two marks compose (spatial relationship, depth, scale,
   orientation, z-order, alignment, connection properties, boundary properties, transformation)
4. Intersection and adjacency are **both valid** and give **different logical forms** (AND against
   OR or sequence)
5. New symbols of increasing definition come from **climbing the composition ladder** by three
   methods: deepening (nesting), broadening (connecting, adjacency) and blending (overlapping)
6. **Fonts hold finite lookup tables**: a construction is generated, so a 1D character stream
   carries it only through a structural encoding
7. **Three digital layers**: UL-Script (ASCII keyboard input), UL-GIR (geometry-native intermediate
   representation), and rendered output (SVG/Canvas/PDF)
8. **UL-Script** is a keyboard-friendly structural description language, like LaTeX for geometric
   constructions
9. **UL-GIR** is the machine-native centre of gravity: declared geometric structure with explicit
   spatial relationships, symmetry groups and Σ_UL metadata
10. The rendering engine is an **aesthetic engine held by geometric invariants**: free in style,
    bound in structure

### What This Document Adds to the System

| Sibling | What this extends |
|---------|------------------|
| **Symbology** | Formalizes the composition operations as an algebra (GCA) |
| **Syntax** | Extends binary operations to ternary, radial, fractal and tabular composition |
| **Grammar** | Adds symmetry composition (how the parts' symmetries combine) |
| **Lexicon** | Gives stability criteria for compounds |
| **Thesaurus** | Defines the space of compositional equivalences |
| **Writing System** | Extends the rendering pipeline of writing-system.md §8 to three layers: UL-Script (keyboard), UL-GIR (geometry-native), rendered output |
