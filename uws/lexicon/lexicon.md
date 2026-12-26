# Universal Lexicon

> This document draws a boundary around each record, as a closed run separates an inside from an
> outside: here is the construction, here are the definitions it uses, here is what it produces.
> Every entry is a geometric construction first. Where a word would go, the key goes; words set
> beside a construction belong to the lore.
>
> Frame: [the ontology](../../ONTOLOGY.md). Universal means the universe itself: anywhere the
> mathematics is the same, these records are recomputed and read the same way.

### How This Document Relates to Its Siblings

| If you need... | Consult | Why |
|----------------|---------|-----|
| What the primitives look like | **Symbology** (symbology/symbol-map.md) | Symbology defines the primitives that the records compose |
| Rules for valid combinations | **Syntax** (syntax-dictionary.md) | Syntax defines which compositions are well-formed |
| How meaning emerges from geometry | **Grammar** (grammar-book.md) | Grammar reads relationships; the Lexicon records the results |
| Neighbouring constructions | **Thesaurus** (thesaurus/thesaurus.md) | The Thesaurus maps the categories around the records written here |
| Practical writing and reading | **Writer's Companion** (writing-system/writers-companion.md) | How to draw and parse these constructions on paper |
| Stability of compounds | **Composition** (composition/composition-algebra.md) | When compound constructions settle into units |

> Records are written from the definitions. Where Symbology, Grammar or Thesaurus write a compound
> construction, it is a point of the same space; §8.3 points to those constructions.

### Settings

- **Keys:** scheme 1 at stepping 24 (ratios at 1/24, angles at 3.75°), computed from the
  construction string given beside each key; see [the ontology](../../ONTOLOGY.md) under Keys.
- **Chosen settings of the generic records:** the Angle at an opening of 90°, the Curve at a rise of
  1, the Wave with two lobes, rise 1, hand −1, the Enclosure as the Circle. Any other setting gives
  a neighbouring key in the same category.

---

## 0. WHAT THIS DOCUMENT IS

### 0.1 Where the records come from

The sibling documents write compound constructions as they need them: Symbology §V writes about
fifty, the Thesaurus about sixteen in its tables of neighbours, the Grammar its worked
constructions (Grammar §VII). This document gathers the constructions the definitions single out
into one place and gives each a record.

### 0.2 What this is

A **lexicon**: records of constructions, each with its structural description, its Σ_UL
expression, its key where the generator builds it, the definitions it uses and what it produces.

It is organized by **constructive level** (§0.7), the construction steps a record needs, not
alphabetically. The construction IS the entry, and its key is the entry's name.

### 0.3 What this is not

- Not a dictionary of words. There is no entry for "cat" or "table".
- Not a list of the space. The space is generated without end; this lexicon writes out the
  constructions the definitions single out from the continuous families around them.
- Not a gate. A construction with no record here is read geometrically, by the Writing System
  reading procedure. The lexicon does not gatekeep meaning.

### 0.4 What singles a record out

Each record names the definitions it uses and what singles its construction out of the
neighbouring constructions: a uniqueness (the one construction with zero features, the one angle
that reverses direction), an extreme of a continuous setting (the polygon with fewest sides, the
closed run with the largest symmetry group), or a pattern the operations of Σ_UL produce.

### 0.5 How Records Are Structured

Each record gives:

1. **Construction**: the geometric description (what you draw)
2. **Σ_UL⁺**: the formal algebraic expression using the composition operations on sorts, OR "—"
   when the construction has no clean single-term Σ_UL⁺ expression (see §0.8)
3. **Geometric**: *(only when Σ_UL is "—")* the geometric characterization that stands in place of
   a formal expression
4. **Key**: where the generator builds the construction, its key and construction string
5. **Definitions used**: what singles this construction out
6. **What it produces**: what its relationships produce, in the terms of the ontology's table of
   meaning

### 0.6 The Governing Principle

> **A construction's meaning is what its geometry and its relationships produce.**
>
> ○{•} is a Circle, the closed run with the largest symmetry group, holding a single point: one
> region, one location inside it, and no turn or mirror about the centre that changes it. Words
> people set beside such a construction belong to the lore. The lexicon records the geometry and
> what it produces.

### 0.7 Constructive Level Definitions

Records are organized by **constructive level**: the fewest geometric construction steps that
produce the construction from the empty symbol disc.

| Level | Name | Definition | Examples |
|-------|------|------------|----------|
| **0** | Pre-Constructive | Zero primitives placed. The symbol disc before any construction. | The empty surface |
| **1** | Atomic Carriers | Exactly one instance of one of the six primitives (as a generic class, not parameterized). | Single point, line, angle (generic), curve (generic), wave (generic), empty enclosure |
| **2** | Distinguished Parameters and Single Operations | One primitive with a specific parameter value the definitions single out, OR one Σ_UL operation applied to atomic inputs. | 0° angle, 90° angle, circular enclosure, modify_entity, modify_relation |
| **3** | Two-Primitive Combinations | Two distinct primitives combined in one construction. | Point in circle (○{•}), point in triangle (△{•}), unbounded ray (•→) |
| **4** | Multi-Primitive Compositions | Three or more primitives, or two or more operations, combined. | Three points in a triangle (△{•,•,•}), circle-to-circle (○──○), self-nesting (○{○{...}}) |
| **5+** | Higher Compositions | Constructions that set up several primitives and operations together. | Conjunction (overlapping frames), quantification (scaled entity in frame) |

**Note:** the construction space is a partial order (a DAG), not a linear sequence. Records at the
same level are not necessarily comparable. A level gives the fewest construction steps, not a
unique rank.

### 0.8 On Geometric vs. Algebraic Expressions

The geometric system **G** and the algebraic signature **Σ_UL** are different algebras joined by a
structure-preserving homomorphism. They are NOT identical. This shapes the records:

- **Some geometric constructions have clean Σ_UL expressions.** Example: two entities joined by a
  directed relation = `predicate(e₁, r, e₂) → a`. These records carry a **Σ_UL** expression.

- **Some geometric constructions have no single Σ_UL term.** Example: the specific *shape* of an
  enclosure's boundary (triangle or circle) is a continuous geometric property. It enters Σ_UL
  indirectly through the modifier sort (via `abstract()`), but the shape itself is geometric data,
  not an algebraic term. These records carry **Σ_UL: —** with a **Geometric** description.

- **Some geometric constructions realize several sort-distinct operations.** Example: the 180°
  rotation is ONE geometric angle and realizes THREE algebraically distinct operations on THREE
  different sorts (see §3.1.3). The record keeps them apart.

The embedding may need several operations and parameter choices: not every geometric form maps to a
single algebraic term.

---

## 1. CONSTRUCTIVE LEVEL 0 — Pre-Constructive

Level 0 holds one construction.

### 1.1 The Empty Surface

| | |
|---|---|
| **Construction** | (the empty symbol disc) |
| **Symbol** | Ø |
| **Σ_UL** | — (before any operation; the null element) |
| **Definitions used** | Before any primitive is placed, the symbol disc is empty. This is the one construction with zero components. Every formal system has a null element: ∅ in set theory, 0 in arithmetic, silence in music. |
| **What it produces** | the ground every construction starts from |

---

## 2. CONSTRUCTIVE LEVEL 1 — Atomic Carriers

Level 1 holds one class of construction for each of the six primitives, each in its generic,
unparameterized form, and one further record (the ray, §2.3) for the run whose ends differ.

### 2.1 Single Point

| | |
|---|---|
| **Construction** | A single point in the symbol disc: • |
| **Σ_UL** | e₁ (an atomic entity) |
| **Key** | `1.24-PXX96V-56KNT9-PDK8V87X-XT98-9V8L-6TJ5C2` (`v1 n24 z1 t0 \| dot()*0`) |
| **Definitions used** | Point: a location with no extent. The one construction made of exactly one instance of the simplest primitive. |
| **What it produces** | one location; every turn and mirror about it leave it unchanged |

### 2.2 Single Line Segment

| | |
|---|---|
| **Construction** | Two points joined by a straight segment: •──• |
| **Σ_UL** | predicate(e₁, r, e₂) → a (the minimal assertion: subject + relation + object) |
| **Key** | `1.24-K6LVDV-V2C795-J56LT859-7TNP-92V6-K8KT8V` (`v1 n24 z1 t0 \| seg() + dot()@0,0*0 + dot()@1,0*0`); the bare run is the Line, `1.24-67T578-V7P5JP-TX9TKDJN-C2XL-69JP-LTNDJL` |
| **Definitions used** | Line: a straight run between two ends. A line joins exactly two points (Euclid Postulate 1). The minimal construction that joins two entities. It is the geometric realization of `predicate`, the operation every assertion begins from. |
| **What it produces** | contact between two locations; a length |

### 2.3 Single Directed Line (Ray)

| | |
|---|---|
| **Construction** | Two points joined by an arrow: •──→• |
| **Σ_UL** | predicate(e₁, r, e₂) → a, where r carries an orientation parameter |
| **Definitions used** | A line has exactly two orientations (from one endpoint to the other). Every asymmetric relation picks one of them; a particular ray is one of two equivalent choices. The ray is the minimal directed connection, between the undirected line and the fully parameterized relation. |
| **What it produces** | direction: the run's two ends differ |

### 2.4 Single Angle

| | |
|---|---|
| **Construction** | Two rays sharing a vertex, with angle θ between them |
| **Σ_UL** | modify_relation(m, r) → r', where m is parameterized by θ |
| **Key** | at the chosen opening of 90°: `1.24-67T578-LVJX5J-X7JCTNVT-TXD9-7CTT-T7KN6X` (`v1 n24 z1 t90 \| lobe.angled(opening=90)`) |
| **Definitions used** | Angle: two straight runs joined at one corner (Euclid Definition 8). All of its turning sits at the corner. The value θ parameterizes a continuous family. |
| **What it produces** | the opening between two runs, continuous in θ |

**The values the definitions single out on this continuous opening are listed at Level 2 (§3.1),
since each is a specific geometric configuration.**

### 2.5 Single Curve

| | |
|---|---|
| **Construction** | A non-straight continuous path between two points: • ⌒ • |
| **Σ_UL** | — (the curvature profile κ(s) is geometric data, not an algebraic term; see §0.8) |
| **Geometric** | A relation whose direction changes continuously along its length. The curvature κ(s) gives the rate of change at each point. |
| **Key** | at the chosen rise of 1: `1.24-67T578-L68NPX-CKPDDTCC-C7KD-VKPL-6L92P6` (`v1 n24 z1 t90 \| lobe.curved(rise=1)`) |
| **Definitions used** | Curve: a run turning smoothly one way. Where a line holds its direction constant, a curve changes it, continuously and to one side. |
| **What it produces** | turning spread along a run; a rate of turning |

### 2.6 Single Enclosure (Empty)

| | |
|---|---|
| **Construction** | A closed boundary with nothing inside |
| **Σ_UL** | — (a boundary with an empty interior; the closed-curve property is geometric) |
| **Geometric** | A closed curve partitioning the plane into interior and exterior (Jordan Curve Theorem). The interior is empty. |
| **Key** | as the Circle, its ideal: `1.24-CP9C7K-2PTP82-P686NJP8-5D2L-C9DK-TX6XXJ` (`v1 n24 z1 t0 \| ell(ratio=1)`) |
| **Definitions used** | Enclosure: a run that closes on itself, separating inside from outside. By the Jordan Curve Theorem a simple closed curve partitions the plane. The empty enclosure separates an inside before anything is placed in it. |
| **What it produces** | inside and outside: two regions, and the standing *inside* ready for contents |

**The specific enclosure shapes (△, □, ⬠, ⬡, ○) are at Level 2 (§3.2), since each is a specific
boundary configuration.**

### 2.7 Single Wave

| | |
|---|---|
| **Construction** | A run whose turning alternates side to side: ~ |
| **Σ_UL** | — (the alternating curvature is a geometric property; see §0.8) |
| **Geometric** | A run whose curvature changes sign along its length, lobe by lobe. |
| **Key** | at the chosen two lobes, rise 1, hand −1: `1.24-67T578-X7DNJP-T5TLKLV6-8872-2VKK-99667V` (`v1 n24 z1 t0 \| wave.curved(hand=-1,lobes=2,rise=1,slant=0)`) |
| **Definitions used** | Wave: a run whose smooth turning alternates side to side. With an even number of lobes, as at the chosen two, a half-turn leaves it unchanged and its mirror differs; with an odd number, a mirror through the middle lobe leaves it unchanged. |
| **What it produces** | alternation; repetition along a run (the number of lobes); handedness, at an even number of lobes |

**The sinusoid, the Wave the definitions single out by its harmonic content, is at Level 2
(§3.3.3).**

---

## 3. CONSTRUCTIVE LEVEL 2 — Distinguished Parameters and Single Operations

These constructions fix a specific value on a Level 1 primitive's continuous setting, or apply one
Σ_UL operation to atomic inputs. Each value sits at a singular or extremal position of its setting.

### 3.1 Distinguished Angles

These are the angles whose geometric properties are unique on the angular continuum. For each, the
record gives the property that singles it out.

At openings of 60°, 90° and 120° the keys share the structure block `1.24-67T578-LVJX5J` (one run
with one corner) and part at the scale block, where the opening is written.

#### 3.1.1 — θ = 0° (Coinciding runs)

| | |
|---|---|
| **Construction** | Two rays from the same vertex, pointing in the same direction |
| **Σ_UL** | modify_relation(m₀, r) → r, where m₀ is the identity modifier |
| **Key** | next construction to add: the angled run at zero opening |
| **Definitions used** | The unique angle at which two relations lie along one another: zero inclination. The only angle that acts as an identity element under composition. Geometrically: parallel directions, coinciding runs. |
| **What it produces** | one shared direction |

#### 3.1.2 — θ = 90° (Perpendicularity)

| | |
|---|---|
| **Construction** | Two rays from the same vertex, at right angles |
| **Σ_UL** | modify_relation(m₉₀, r) → r', where the dot product r·r' = 0 |
| **Key** | `1.24-67T578-LVJX5J-X7JCTNVT-TXD9-7CTT-T7KN6X` (the Angle of §2.4 at its chosen opening) |
| **Definitions used** | The unique angle at which two directions have zero projection on each other in Euclidean geometry (dot product = 0). This is the definition of orthogonality. Euclid Postulate 4: all right angles are equal. |
| **What it produces** | orthogonality: a run at 90° has no component along the other |

#### 3.1.3 — θ = 180° (Opposite directions)

| | |
|---|---|
| **Construction** | Two rays from the same vertex, pointing in opposite directions |
| **Σ_UL** | modify_relation(m₁₈₀, r) → r' (as an angular modifier applied to a relation) |
| **Key** | `1.24-67T578-V7P5JP-TX9TKDJN-C2XL-69JP-LTNDJL` (`lobe.angled(opening=180)` reads back to `v1 n24 z1 t0 \| seg()`): the Line's key in every block |
| **Definitions used** | The unique angle at which a relation reverses direction. 180° is the only non-trivial involution in the rotation group: applied twice, it returns to the starting direction. |
| **What it produces** | the reverse direction; the two runs form one straight run, so the opened-out angle is the Line |

> **Sort disambiguation (see §0.8).** The 180° angle is ONE geometric object and realizes THREE
> algebraically distinct operations on THREE different Σ_UL sorts:
>
> | Operation | Signature | What it does |
> |-----------|-----------|-------------|
> | `modify_relation(m₁₈₀, r)` | m × r → r | Applies the 180° modifier to a relation: changes its angle |
> | `invert(r)` | r → r | Reverses a directed relation: swaps source and target |
> | `negate(a)` | a → a | Negates an assertion: the logical complement |
>
> They are sort-distinct: `modify_relation` takes a Modifier and a Relation, `invert` takes a
> Relation alone, `negate` takes an Assertion. In the geometric algebra G, all three are "180°
> rotation applied at the appropriate level". In Σ_UL, they are three separate operations. This
> record is for the *geometric angle*; the operations have their own records at §6.6 (`invert`) and
> §5.6 (`negate`).

#### 3.1.4 — θ = 360° (Full Rotation)

| | |
|---|---|
| **Construction** | A ray rotated fully back to its starting direction |
| **Σ_UL** | modify_relation(m₃₆₀, r) → r, where m₃₆₀ is the identity transformation via a cycle |
| **Definitions used** | The unique angle at which rotation returns to its starting direction. 0° is the identity reached by doing nothing; 360° is the identity reached by completing a full cycle. They are topologically distinct: winding number 0 against 1. |
| **What it produces** | a full cycle: winding number 1 |

#### 3.1.5 — θ = 60° (Equilateral Angle)

| | |
|---|---|
| **Construction** | Two rays from the same vertex, at 60° |
| **Σ_UL** | modify_relation(m₆₀, r) → r' |
| **Key** | `1.24-67T578-LVJX5J-859P7NNK-872C-D78T-CNJJ86` (`v1 n24 z1 t90 \| lobe.angled(opening=60)`) |
| **Definitions used** | 60° = π/3 is the interior angle of the equilateral triangle, the polygon whose angles and sides are all equal. It divides 180° into three equal parts. Neighbouring landmarks on the same continuum: 72° (regular pentagon) and 45° (half a right angle, the square's bisector). |
| **What it produces** | three such corners close a triangle with equal sides; six fill the full turn |

#### 3.1.6 — θ = 120° (Hexagonal Interior Angle)

| | |
|---|---|
| **Construction** | Two rays from the same vertex, at 120° |
| **Σ_UL** | modify_relation(m₁₂₀, r) → r' |
| **Key** | `1.24-67T578-LVJX5J-TT7TL782-JKL9-KXND-N9DK88` (`v1 n24 z1 t90 \| lobe.angled(opening=120)`) |
| **Definitions used** | 120° is the interior angle of the regular hexagon, the cell of the hexagonal tiling; equal circles with their centres on the hexagonal lattice pack the plane most densely. 120° = 180° − 60°, the supplement of the equilateral angle. It is the angle at which three relations meet at a point with equal spacing around it (3 × 120° = 360°). |
| **What it produces** | three runs dividing the full turn equally; the hexagonal tiling |

### 3.2 Distinguished Enclosure Shapes

The shape of a closed boundary sets the symmetry group of the enclosure. The Erlangen Program
(Klein, 1872) characterizes a geometric object by its symmetry group, so the enclosure shapes order
by the hierarchy of their symmetry groups.

The triangle, square and circle keys share the connectivity block `1.24-CP9C7K`: one closed run.

#### 3.2.1 — Triangle (△)

| | |
|---|---|
| **Construction** | 3-sided closed polygon |
| **Symmetry** | D₃ (dihedral group, order 6) |
| **Σ_UL** | — (boundary shape is geometric; enters Σ_UL via the modifier sort through `abstract()`; see §0.8) |
| **Key** | equilateral: `1.24-CP9C7K-KPLC7L-2CV8P65V-CL5J-CLXN-7L966D` (`v1 n24 z1 t90 \| lobe.angled(closed,opening=60)`) |
| **Definitions used** | The triangle is the polygon with the fewest sides that encloses area. There is no 2-sided polygon in Euclidean geometry; 3 is the minimum. |
| **What it produces** | one region; three corners; three turns and three mirrors leave the equilateral triangle unchanged |

#### 3.2.2 — Square (□)

| | |
|---|---|
| **Construction** | 4-sided closed polygon with equal sides and right angles |
| **Symmetry** | D₄ (dihedral group, order 8) |
| **Σ_UL** | — (boundary shape is geometric; enters Σ_UL via the modifier sort through `abstract()`; see §0.8) |
| **Key** | `1.24-CP9C7K-5PX87V-7N7D687K-5VT9-DP7K-NC5K88` (`v1 n24 z1 t90 \| lobe.flat(closed,rise=2,roundness=0)`) |
| **Definitions used** | The square is one of the three regular polygons that tile the Euclidean plane (with the triangle and the hexagon), and one of the two whose translated copies alone tile it (with the hexagon). Four squares meet at each corner at 90°, so its tiling runs along two perpendicular directions. Every polygon with more sides is in the space too. |
| **What it produces** | one region; four right corners; four turns and four mirrors leave it unchanged |

#### 3.2.3 — Pentagon (⬠)

| | |
|---|---|
| **Construction** | 5-sided closed polygon |
| **Symmetry** | D₅ (dihedral group, order 10) |
| **Σ_UL** | — (boundary shape is geometric; enters Σ_UL via the modifier sort through `abstract()`; see §0.8) |
| **Key** | next construction to add: one closed run with five equal corners |
| **Definitions used** | The regular pentagon's diagonals divide one another in the golden ratio φ = (1+√5)/2. φ also appears in biological growth patterns (phyllotaxis, shell spirals). |
| **What it produces** | one region; five corners; five turns and five mirrors leave it unchanged; the ratio φ between diagonal and side |

#### 3.2.4 — Hexagon (⬡)

| | |
|---|---|
| **Construction** | 6-sided closed polygon |
| **Symmetry** | D₆ (dihedral group, order 12) |
| **Σ_UL** | — (boundary shape is geometric; enters Σ_UL via the modifier sort through `abstract()`; see §0.8) |
| **Key** | next construction to add: one closed run with six equal corners |
| **Definitions used** | The regular hexagonal tiling divides the plane into equal areas with the least total boundary (the honeycomb conjecture, proved by Hales in 2001), and equal circles centred on the hexagonal lattice pack the plane most densely. The tiling appears in beehives and basalt columns. |
| **What it produces** | one region; six corners at 120°; six turns and six mirrors leave it unchanged |

#### 3.2.5 — Circle (○)

| | |
|---|---|
| **Construction** | Closed curve with constant curvature (all points equidistant from the centre) |
| **Symmetry** | O(2): every rotation (SO(2), the continuous rotation group) and every reflection through the centre; infinite order |
| **Σ_UL** | — (boundary shape is geometric; enters Σ_UL via the modifier sort through `abstract()`; see §0.8) |
| **Key** | `1.24-CP9C7K-2PTP82-P686NJP8-5D2L-C9DK-TX6XXJ` (`v1 n24 z1 t0 \| ell(ratio=1)`) |
| **Definitions used** | The circle has the highest symmetry of any planar closed curve: it is invariant under all rotations and all reflections through its centre. In the Erlangen Program the more transformations leave an object invariant, the more general it is, and the circle is the unique maximum of that ordering. It is the Enclosure's ideal. |
| **What it produces** | one region; no turn or mirror changes it, so it carries no orientation |

#### 3.2.6 — Circle Enclosing the Empty Surface — ○{Ø}

| | |
|---|---|
| **Construction** | A circle enclosing nothing (an empty interior, drawn on purpose) |
| **Σ_UL** | — (combines a specific enclosure shape with empty content; no single Σ_UL term; see §0.8) |
| **Geometric** | Maximum-symmetry boundary (○, O(2)) with a null interior. It differs from the bare empty enclosure (§2.6) in that a specific shape has been chosen, and from the empty surface (§1.1) in that a boundary exists. |
| **Key** | the Circle's key (§3.2.5): an empty inside adds no feature, so the construction string is the Circle's. The two records read one construction in two roles: a shape, and a boundary drawn around nothing. |
| **Definitions used** | The construction that combines the maximum-symmetry boundary with zero content. The empty surface is the absence of construction; ○{Ø} is the construction of an absence. What sets them apart is whether the nothing is bounded. |
| **What it produces** | one empty region, bounded |

### 3.3 Distinguished Curves and Waves

#### 3.3.1 — Constant Curvature, Closed (Circle as a Run)

| | |
|---|---|
| **Construction** | ○ read as a curve (not as an enclosure): a closed path with constant curvature κ |
| **Σ_UL** | — (constant curvature and closure are geometric properties of the relation; see §0.8) |
| **Geometric** | The unique closed curve with constant curvature. Among all closed curves, the maximally symmetric one (O(2)). As a run, the unique one that keeps a constant rate of turning and returns exactly to its starting point. |
| **Key** | the Circle's key (§3.2.5), read as a run |
| **Definitions used** | Constant curvature with closure. |
| **What it produces** | a run that returns to its start: winding number 1, at a constant rate of turning |

#### 3.3.2 — Monotonically Increasing Radius (Spiral)

| | |
|---|---|
| **Construction** | 𝒮: a curve whose distance from a centre point increases monotonically |
| **Σ_UL** | — (the monotonic radial increase is a geometric property; see §0.8) |
| **Geometric** | A curve that turns (angular change) and expands (radial increase) at once: periodic in angle and monotonic in radius. |
| **Key** | at two turns, hand 1: `1.24-67T578-PXK55L-T295PXL5-XX5N-KVL7-8T9KCV` (`v1 n24 z1 t0 \| spiral(hand=1,turns=2)`) |
| **Definitions used** | The simplest curve that combines rotation with expansion. Other expanding curves sit beside it in the space. |
| **What it produces** | turning while the distance from the centre grows; a hand (its mirror differs) |

#### 3.3.3 — Periodic Curvature (Sinusoid)

| | |
|---|---|
| **Construction** | ~: a Wave whose curvature alternates sign periodically |
| **Σ_UL** | — (the alternating curvature is a geometric property; see §0.8) |
| **Geometric** | A run whose direction oscillates. The simplest periodic function (a single Fourier component), with the least harmonic content. |
| **Definitions used** | Among all periodic Waves, the sinusoid has the least harmonic content; the other periodic Waves sit beside it in the space. |
| **What it produces** | alternation at one period: repetition along a run |

### 3.4 Point-on-Point Constructions

#### 3.4.1 — Coinciding Points (•═•)

| | |
|---|---|
| **Construction** | Two points placed at the same position, joined by a zero-length relation |
| **Σ_UL** | predicate(e₁, r₀, e₂) → a, where r₀ has zero length; or modify_relation(m₀, r) with θ = 0° |
| **Key** | a construction string writes a feature drawn twice in one place once, so two coinciding points carry the Point's key (§2.1); this record reads the zero-length relation between them |
| **Definitions used** | The unique configuration in which two distinct entities occupy one position. The relation between them has zero length. This is the geometric realization of identity, x = y. |
| **What it produces** | distance zero |

### 3.5 Generic Modification Operations

These two records give the operations `modify_entity` and `modify_relation` their own entries. The
individual angle records (§3.1) are distinguished *instances* of `modify_relation`; these records
hold the *generic* operations.

#### 3.5.1 — modify_entity

| | |
|---|---|
| **Construction** | A transformation (modifier) applied to an entity's construction, changing its properties while keeping it an entity |
| **Σ_UL** | modify_entity(m, e) → e' |
| **Definitions used** | An operation of Σ_UL: qualification applied to entities. With it, a modifier can change an entity; without it, entities would differ only by position. |
| **What it produces** | a scaled, turned or reshaped entity: a ratio, an orientation, a shape |

#### 3.5.2 — modify_relation (generic)

| | |
|---|---|
| **Construction** | A transformation (modifier) applied to a relation, changing its character while keeping it a relation |
| **Σ_UL** | modify_relation(m, r) → r' |
| **Definitions used** | An operation of Σ_UL: the parameterized family of which the distinguished angle records (§3.1.1–3.1.6) are instances. Geometrically, applying an angular modifier to a relation changes its character and leaves its endpoints as they were. Without it, relations would differ only by their endpoints. |
| **What it produces** | an angle, a stroke weight, a curvature or a position on a relation |

**Note:** every distinguished angle record in §3.1 is an instance of this operation with a specific
modifier value. This record holds the general pattern; those records hold the singular instances.

---

## 4. CONSTRUCTIVE LEVEL 3 — Two-Primitive Combinations

An entity placed inside an enclosure is the simplest construction with something inside a region.
What it produces depends on which entity and which enclosure shape. This level also holds
open-ended constructions of two primitives.

### 4.1 Entity-in-Enclosure Constructions

The three keys below share the connectivity block `1.24-T2NX65` (a closed run with a point inside
it) and part at the structure block, where the shape of the run is written.

#### 4.1.1 — Point in Circle — ○{•}

| | |
|---|---|
| **Construction** | A single point centred in a circle |
| **Σ_UL** | embed(a₁) → e, where a₁ is an assertion involving e₁ (the specific ○ boundary shape is geometric; see §0.8) |
| **Key** | `1.24-T2NX65-5VT8CP-2298V8DX-X7L8-V5TD-VD98VJ` (`v1 n24 z1 t0 \| ell(ratio=1) + dot()@0,0*0`) |
| **Definitions used** | The highest-symmetry enclosure (○, §3.2.5) with the simplest entity (•, §2.1): the simplest construction with both a boundary and content. Among single-entity-in-enclosure constructions, ○{•} has the greatest boundary symmetry; △{•} and □{•} are its neighbours at the same level. |
| **What it produces** | one region holding one location; every turn and mirror about the centre leave it unchanged |

#### 4.1.2 — Point in Triangle — △{•}

| | |
|---|---|
| **Construction** | A single point centred in a triangle |
| **Σ_UL** | embed(a₁) → e, with D₃ boundary (geometric; see §0.8) |
| **Key** | `1.24-T2NX65-XP886K-LV2LK9DN-PD77-79PV-LK7KPJ` (`v1 n24 z1 t90 \| lobe.angled(closed,opening=60) + dot()@0.2917,0*0`: the centroid, 1/(2√3) ≈ 0.289 of the side above the base, stepped to 7/24) |
| **Definitions used** | The minimum-polygon enclosure (△, §3.2.1) with the simplest entity (•, §2.1). |
| **What it produces** | one region holding one location; three corners; the point at the centroid keeps the triangle's D₃ |

#### 4.1.3 — Point in Square — □{•}

| | |
|---|---|
| **Construction** | A single point centred in a square |
| **Σ_UL** | embed(a₁) → e, with D₄ boundary (geometric; see §0.8) |
| **Key** | `1.24-T2NX65-2CP2D8-P8P9X969-LP8C-6J2X-VNX67D` (`v1 n24 z1 t90 \| lobe.flat(closed,rise=2,roundness=0) + dot()@0.3333,0*0`: the centre, half a side above the base, 1/(2√2) ≈ 0.354 of the diagonal, stepped to 8/24) |
| **Definitions used** | The square enclosure (□, §3.2.2) with the simplest entity (•, §2.1). |
| **What it produces** | one region holding one location; four right corners; the centred point keeps the square's D₄ |

### 4.2 Open-Ended Constructions

#### 4.2.1 — Ray from Point (Unbounded) — •→

| | |
|---|---|
| **Construction** | A point with a ray extending outward without an end: •→ |
| **Σ_UL** | — (the unspecified target has no clean Σ_UL expression; the closest approximation uses existential quantification over the target entity) |
| **Geometric** | An entity with a directed relation running to no fixed endpoint: a connection whose object is left open. |
| **Definitions used** | The simplest construction with an open-ended relation: the minimal directed run with one end free. |
| **What it produces** | direction from a location, with the far end open |

---

## 5. CONSTRUCTIVE LEVEL 4 — Multi-Primitive Compositions

### 5.1 Two Points at 180° — • ∠180° •

| | |
|---|---|
| **Construction** | Two points joined by a relation at 180° (through the centre, on opposite sides) |
| **Σ_UL** | predicate(e₁, invert(r), e₂) → a |
| **Definitions used** | The two simplest entities with the 180° angle (§3.1.3). This uses `invert(r)` (Relation → Relation), not `negate(a)` (Assertion → Assertion): the opposition is between the entities through their relation, not a negation of the whole assertion. See the §3.1.3 sort disambiguation. |
| **What it produces** | two locations in opposite directions from a centre |

### 5.2 Three Points in Equilateral Relation — △{•,•,•}

| | |
|---|---|
| **Construction** | Three points at the vertices of an equilateral triangle, mutually connected at ∠60° |
| **Σ_UL** | conjoin(predicate(e₁, r, e₂), conjoin(predicate(e₂, r', e₃), predicate(e₃, r'', e₁))) where all angles between relations = 60° |
| **Definitions used** | The minimum configuration in which all pairwise relations are equal: three entities, each pair related at 60° (§3.1.5). The simplest construction with total symmetry among its parts. |
| **What it produces** | three equal distances; three 60° corners; D₃ permuting the three points |

### 5.3 Point Connected to Enclosure — •→○

| | |
|---|---|
| **Construction** | An entity directing a relation toward a circular enclosure |
| **Σ_UL** | predicate(e₁, r, embed(a)): an entity related to an embedded assertion |
| **Definitions used** | A pattern the operations produce: an entity related to an embedded assertion. The pairing of • with ○ is one of many; the record holds the template. |
| **What it produces** | direction from a location to a region |

### 5.4 Enclosure-to-Enclosure — ○──○

| | |
|---|---|
| **Construction** | Two circular enclosures joined by a line |
| **Σ_UL** | predicate(embed(a₁), r, embed(a₂)): two embedded assertions in relation |
| **Definitions used** | A pattern the operations produce. The specific shapes and the relation type are free settings; the record holds the template for relations between enclosures. |
| **What it produces** | contact between two regions through a run |

### 5.5 Self-Nesting — ○{○{○{...}}}

| | |
|---|---|
| **Construction** | Enclosure containing enclosure containing enclosure, recursively |
| **Σ_UL** | embed(a₁) where a₁ contains embed(a₂) where a₂ contains embed(a₃)... |
| **Key** | three levels, at sizes 1, ½ and ¼: `1.24-7PCX7L-VJV5JK-8NX682J8-99NT-X5PC-D767KL` (`v1 n24 z1 t0 \| ell(ratio=1) + ell(ratio=1)@0,0*0.25 + ell(ratio=1)@0,0*0.5`) |
| **Definitions used** | The recursive construction that uses only enclosures. Recursion and self-reference have a special role in formal systems (Gödel, Turing). It is the simplest fractal in UL. |
| **What it produces** | n nested closed runs separate n + 1 regions; containment repeated; a fixed point of "place a copy inside" |

### 5.6 Boundary-Inverted Assertion — Negation via frame boundary flip

| | |
|---|---|
| **Construction** | A complete sentence frame with its boundary style flipped (solid → dashed or dashed → solid) |
| **Σ_UL** | negate(a) → a' |
| **Definitions used** | Boundary inversion is an involution (flipping twice returns the original) and satisfies the four properties of negation: N1 (involution), N2 (contradiction), N3 (every assertion or its negation holds: a ∨ ¬a), N4 (De Morgan). Whether the boundary is unbroken or broken is a geometric property. The content is unchanged; only the assertional sign flips. Solid boundary = asserted; dashed boundary = denied. |
| **What it produces** | the assertional sign σ, flipped |

---

## 6. CONSTRUCTIVE LEVEL 5+ — Higher Compositions

At this level the space opens out quickly. The records here are the constructions that the
operations of Σ_UL single out.

### 6.1 Overlapping Sentence Frames — Conjunction

| | |
|---|---|
| **Construction** | Two sentence frames whose boundaries partially overlap (a shared region) |
| **Σ_UL** | conjoin(a₁, a₂) → a |
| **Definitions used** | Where two bounded regions overlap, the overlap belongs to BOTH: the geometric definition of "and". In the plane, the shared region is where both hold. (Adjacency: or; overlap: and; containment: if-then.) |
| **What it produces** | a shared region belonging to both frames |

### 6.2 Adjacent Sentence Frames — Disjunction

| | |
|---|---|
| **Construction** | Two sentence frames placed touching but not overlapping |
| **Σ_UL** | disjoin(a₁, a₂) → a |
| **Definitions used** | Where two bounded regions are adjacent (touching boundary, no interior overlap), either can be read on its own: the geometric definition of "or". The reader meets the boundary and takes one frame or the other. |
| **What it produces** | two regions in contact with no shared interior |

### 6.3 Nested Sentence Frame — Embedding

| | |
|---|---|
| **Construction** | A sentence frame shrunk and placed inside an enclosure, making it an entity |
| **Σ_UL** | embed(a) → e |
| **Definitions used** | Placing a complete assertion inside a boundary makes it an entity that other assertions can relate. An operation of Σ_UL. |
| **What it produces** | containment of a whole assertion, at a smaller scale |

### 6.4 Shape-Properties-as-Modifier — Abstraction

| | |
|---|---|
| **Construction** | Extracting the boundary shape of an entity and applying it as a modifier to another entity |
| **Σ_UL** | abstract(e) → m |
| **Definitions used** | The shape of an entity's boundary IS a transformation (a symmetry group action). Extracting it and applying it to another entity carries the shape across. An operation of Σ_UL. |
| **What it produces** | one entity's boundary shape on another |

### 6.5 Composed Relations — •→•→•

| | |
|---|---|
| **Construction** | Three entities joined by two sequential directed relations |
| **Σ_UL** | compose(r₁, r₂) → r₃, applied as predicate(e₁, compose(r₁, r₂), e₃) |
| **Definitions used** | When the endpoint of one relation is the startpoint of another, they compose: the resulting relation runs from the start of the first to the end of the second. This is the geometric realization of transitivity. An operation of Σ_UL. |
| **What it produces** | order along a chain: transitivity |

### 6.6 Reversed Relation — •←•

| | |
|---|---|
| **Construction** | A directed relation with its arrow reversed |
| **Σ_UL** | invert(r) → r' |
| **Definitions used** | The operation that reverses directionality and changes no other property of the relation. An operation of Σ_UL. See also §3.1.3 (the 180° sort disambiguation): this record is `invert` on the Relation sort (r → r), distinct from `negate` on Assertions (§5.6) and `modify_relation(m₁₈₀, r)` (§3.1.3). |
| **What it produces** | the reverse direction, everything else kept |

### 6.7 Quantification — Scaling of Entity within Frame

| | |
|---|---|
| **Construction** | An entity scaled relative to its sentence frame: large (fills the frame) = universal; small (point-like) = particular |
| **Σ_UL** | quantify(m_scale, e) → a |
| **Definitions used** | An operation of Σ_UL, realized by scaling: an entity filling the frame holds everywhere in it (universal); an entity as a point within the frame holds at one place (existential). Other realizations of `quantify` may sit beside scaling in the space. |
| **What it produces** | a fill proportion p ∈ [0, 1]: a ratio of areas |

---

## 7. OPERATIONS CROSS-REFERENCE

The operations of Σ_UL⁺ have records too: each is realized by the construction listed. **This
section is a navigation aid; it adds no records to §8.**

| # | Operation | Signature | Record |
|---|-----------|-----------|----------------|
| 1 | `predicate` | e × r × e → a | §2.2 (Single Line) |
| 2 | `modify_entity` | m × e → e | §3.5.1 |
| 3 | `modify_relation` | m × r → r | §3.5.2 (generic) + §3.1.x (instances) |
| 4 | `negate` | a → a | §5.6 (Boundary-Inverted Assertion) |
| 5 | `conjoin` | a × a → a | §6.1 (Conjunction) |
| 6 | `disjoin` | a × a → a | §6.2 (Disjunction) |
| 7 | `embed` | a → e | §6.3 (Embedding) |
| 8 | `abstract` | e → m | §6.4 (Abstraction) |
| 9 | `compose` | r × r → r | §6.5 (Composed Relations) |
| 10 | `invert` | r → r | §6.6 (Reversed Relation) |
| 11 | `quantify` | m × e → a | §6.7 (Quantification) |
| 12 | `bind` | e × a → a | Syntax §3.12; formal-grammar.md C12 (co-reference and scope) |
| 13 | `modify_assertion` | m × a → a | Syntax §3.13; formal-grammar.md C13 (evidentiality, emphasis) |
| — | `conjoin` (derived) | a × a → a | Row 5 above (derivable from negate + disjoin) |

Each operation has its geometric realization written as a construction rule in formal-grammar.md
(C1–C13).

---

## 8. HOW THE RECORDS ARE COUNTED

### 8.1 Records written, by level

| Level | Records written here |
|------|-------|
| 0 | 1 |
| 1 | 7 (the six primitives and the ray) |
| 2 | 18 |
| 3 | 4 |
| 4 | 6 |
| 5+ | 7 |

These numbers count records written, not symbols. A record such as the generic Angle covers a
whole continuous family, two records (§3.2.5, §3.2.6) read one construction in two roles, and every
level holds further constructions the space generates in the same way.

### 8.2 Version notes

The changes between versions are listed in §11.

### 8.3 Compound Constructions in the Sibling Documents

Constructions written in the sibling documents are points of the same space. Their constructions
are given where they appear:

- **Grammar §VII, worked construction A:** ⬡{□{↔∠60°↔∠60°↔},{•,•,•}}, a hexagon holding three
  points and a square of two-way runs meeting at 60°. One construction among the many of its kind.
- **Grammar §VII, worked construction B:** ⬠{𝒮⧖◠}⁺, a pentagon holding a spiral, a helix and a
  curve, scaled up.
- **Symbology §V.20:** ○{•≅•}, two points marked congruent inside a Circle.
- **Symbology §V.3:** ○{○{•}─∠60°─○}, a Circle holding a point-in-Circle joined at 60° to an empty
  Circle.
- **Thesaurus §VII:** •←══□, an entity receiving a doubled directed run from a square.

They are records of the same kind as those above, and they may be written out here as the lexicon
grows; their neighbours are mapped in the Thesaurus.

**Modal operators (□, ◇, □→) and illocutionary forces (φ)** are defined operators built from the
existing operations with chosen accessibility relations (r_alethic, r_closeness, ...): for example
`□a = quantify(m_∀, bind(e_w, predicate(e_w, r_alethic, embed(a))))`. Their notation is in
symbol-map.md §VII and their rules in syntax-dictionary.md §3.14–3.16. Their records are the next to
add here, once each accessibility relation has a construction of its own.

### 8.4 The Boundary Principle

> **A record is written from the definitions alone, so two geometers anywhere, given the primitives
> and the operations, compute the same construction string and the same key.**
>
> **A word set beside a construction needs agreement first, and words belong to the lore.**

---

## 9. RELATIONSHIP TO SIBLINGS

> **Navigation tip:** each sibling has a cross-reference table at the top. The table below shows how
> the documents relate.

| Sibling | Concern | Lexicon's relation |
|---------|---------|-------------------|
| **Symbology** (symbol-map.md) | What the primitives ARE | Symbology defines the primitives. The Lexicon records what their combinations produce. |
| **Syntax** (syntax-dictionary.md) | How marks CONNECT | Syntax defines the composition rules. The Lexicon records the results of those rules at distinguished inputs. |
| **Grammar** (grammar-book.md) | What relationships produce | Grammar reads the operations and relationships. The Lexicon shows the constructions they give at distinguished inputs. |
| **Thesaurus** (thesaurus.md) | Paths between neighbouring constructions | The Thesaurus maps relationships between constructions. The Lexicon defines the constructions it relates. |
| **Lexicon** (this file) | Records of distinguished constructions | This file. |

Like a closed run separating an inside from an outside, the Lexicon draws a boundary around each
record: this construction, these definitions, this is what it produces. Around every record lies
the rest of the space, generated the same way.

---

## 10. NEXT CONSTRUCTIONS

| Construction | What it would build |
|---------|--------|
| **A generator for the distinguished constructions at each level** | The v2 audit checked each level up to 5 for constructions the definitions single out. A generator that lists them level by level would carry that check into every level. |
| **Further realizations of quantify** | Scaling realizes `quantify` here (§6.7); other realizations may sit beside it, and each would get a record. |
| **Higher-polygon enclosures** (heptagon, octagon, ...) | D₇, D₈, ... are symmetry groups of further regular polygons. A property that singles out a higher polygon, as φ singles out the pentagon, would give it a record. The generator's closed run with n equal corners would key the pentagon (§3.2.3), the hexagon (§3.2.4) and every higher polygon. |
| **3D and higher-dimensional constructions** | This lexicon is planar (2D). The axioms work on any 2D surface; extending to 3D brings in volumes and the curvature of surfaces. |
| **G and Σ_UL** | Several records carry Σ_UL "—" because their geometric properties do not map to single algebraic terms (§0.8). Extending Σ_UL with shape and curvature sorts may give them terms. |
| **The angled run at zero opening** | A key for §3.1.1. |

---

## 11. VERSION HISTORY

| Version | Date | Changes |
|---------|------|---------|
| v1 | 2026-03-13 | Initial construction. 40 entries, built bottom-up from geometry. |
| v2 | 2026-03-13 | 42 entries. Five changes: (A) "Complexity N" sections became the defined constructive levels of §0.7; (B) modify_entity and modify_relation given records of their own (§3.5), and §7 made a cross-reference with no records of its own; (C) the Σ_UL field split into Σ_UL (algebraic, or "—") and Geometric, the three operations on the 180° angle separated (§3.1.3), and §0.8 added; (D) the ray placed as the minimal directed connection (§2.3), ○{Ø} placed at level 2 (§3.2.6) since it sets a single enclosure's shape, and an audit of every level for missing constructions; (E) carried to the pass over the sibling documents. |
| v3 | 2026-11-15 | Rebuilt from [the ontology](../../ONTOLOGY.md): each record gives its construction, the definitions it uses, what it produces and its key where the generator builds it; the six primitives at level 1; words set beside the constructions left to the lore. |
