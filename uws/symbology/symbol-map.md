# Universal Symbology Map

> The map of symbols constructed from the six primitives.
> Every symbol is a geometric construction. Reading is parsing. Writing is constructing.
>
> Frame: [the ontology](../../ONTOLOGY.md). Universal means the universe itself: anywhere the
> mathematics is the same, these constructions can be built and the relationships between them
> produce the same meaning.

### How This Document Relates to Its Siblings

| If you need... | Consult | Why |
|----------------|---------|-----|
| How to combine these symbols validly | **Syntax** (syntax-dictionary.md) | Syntax defines the rules; Symbology defines the pieces |
| What a symbol's symmetry lets it carry | **Grammar** (grammar-book.md §II) | Grammar reads each symbol's symmetry group |
| A construction's record: definitions used, what it produces | **Lexicon** (lexicon/lexicon.md) | The Lexicon writes out the constructions the definitions single out |
| Neighbouring constructions at each grain | **Thesaurus** (thesaurus/thesaurus.md) | The Thesaurus maps categories under transformation |
| How to actually write and read | **Writer's Companion** (writing-system/writers-companion.md) | Step-by-step pen-and-paper procedures |
| How symbols compose into larger constructions | **Composition** (composition/composition-algebra.md) | Formal composition algebra, layers, rendering pipeline |

> **Geometric and algebraic representation.** Each primitive is a geometric object in the
> geometric algebra G, and in the writing system each one fills a slot of a sort of Σ_UL. Some
> geometric properties, such as the particular *shape* of an enclosure's boundary (triangle or
> hexagon), enter Σ_UL indirectly, through the modifier sort (via `abstract(e) → m`). See
> Lexicon §0.8.

### Settings

Settings the definitions do not produce, chosen once for this document:

- **Angular reference** for the drawings here: 0° at the right, measured clockwise, so the top
  is 270° and the bottom 90°. The key scheme measures turns counterclockwise with 90 pointing
  up; the two differ only in this chosen setting.
- **Keys:** scheme 1 at stepping 24 (ratios stepped at 1/24, angles at 3.75°), as set out in
  [the ontology](../../ONTOLOGY.md) under Keys. Each key is given with the construction string
  it is computed from, so any copy anywhere recomputes it.
- **Chosen settings of the primitive keys:** the Angle at an opening of 90°, the Curve at a rise
  of 1, the Wave with two lobes, rise 1, the first lobe on the right (hand −1). The definitions
  leave these free; every other setting gives a neighbouring key in the same category.

---

## I. THE SYMBOL DISC

A single symbol is drawn inside a **unit circle**: the symbol disc (GS).

```
            270° (top)
              ·
            / | \
           /  |  \
          /   |   \
  180° ·─────┼─────· 0° (right)
          \   |   /
           \  |  /
            \ | /
              ·
            90° (bottom)
```

**Properties of the symbol disc:**
- A bounded region for every construction
- Its centre is the origin of reference
- Its boundary is the edge between the symbol and its surroundings
- Angular reference: 0° at right, clockwise (a chosen setting, above)
- Every position, angle and scale inside it is a setting the construction carries

The disc's boundary is itself a Circle: the drawing surface is a construction too.

---

## II. THE SIX PRIMITIVES, THE EMPTY SURFACE AND THE SLOT

The six primitives are the generating set of symbol features. Every feature is itself a symbol,
and every other symbol is constructed from them. Six is the size of the generating set; the
space they generate has no outer edge.

| Primitive | Definition | Unchanged by | Key (scheme 1, stepping 24) | Construction string |
|---|---|---|---|---|
| Point | a location with no extent | every turn and mirror | `1.24-PXX96V-56KNT9-PDK8V87X-XT98-9V8L-6TJ5C2` | `v1 n24 z1 t0 \| dot()*0` |
| Line | a straight run between two ends | a half-turn, and a mirror along it or across its middle | `1.24-67T578-V7P5JP-TX9TKDJN-C2XL-69JP-LTNDJL` | `v1 n24 z1 t0 \| seg()` |
| Angle | two straight runs joined at one corner | a mirror through the corner when its arms are equal; itself only when they differ (its mirror then differs) | `1.24-67T578-LVJX5J-X7JCTNVT-TXD9-7CTT-T7KN6X` | `v1 n24 z1 t90 \| lobe.angled(opening=90)` |
| Curve | a run turning smoothly one way | a mirror through its middle when its turning is even about its middle; itself only when it is uneven (its mirror then differs) | `1.24-67T578-L68NPX-CKPDDTCC-C7KD-VKPL-6L92P6` | `v1 n24 z1 t90 \| lobe.curved(rise=1)` |
| Wave | a run whose smooth turning alternates side to side | a half-turn when its lobes are even (its mirror then differs); a mirror through the middle lobe when they are odd | `1.24-67T578-X7DNJP-T5TLKLV6-8872-2VKK-99667V` | `v1 n24 z1 t0 \| wave.curved(hand=-1,lobes=2,rise=1,slant=0)` |
| Enclosure | a run that closes on itself, separating inside from outside; the Circle is its ideal | every turn and mirror (the Circle) | `1.24-CP9C7K-2PTP82-P686NJP8-5D2L-C9DK-TX6XXJ` | `v1 n24 z1 t0 \| ell(ratio=1)` |

Read by their blocks, the keys already group the primitives. Line, Angle, Curve and Wave share
the connectivity block `1.24-67T578` (one run touching nothing) and part at the structure block,
where the kind of run is written. The Point and the Enclosure each open a connectivity category
of their own.

Two companions sit beside the primitives: the empty surface, with no feature on it, and the
slot, a small Circle left unfilled.

### Ø — The empty surface
```
  ┌───────────┐
  │           │
  │  (empty)  │
  │           │
  └───────────┘
```
**Geometric:** The empty symbol disc. No feature placed.
**Set-theoretic:** ∅
**Role:** The null element. Every formal system has one: ∅ in set theory, 0 in arithmetic.
**What it produces:** the ground every construction starts from.

### • — The Point
```
  ┌───────────┐
  │           │
  │     •     │
  │           │
  └───────────┘
```
**Geometric:** Position without extension (Euclid Def. 1). Dimension 0.
**Symmetry:** O(n): every turn about it leaves it unchanged, and every mirror too. It looks the
same from every direction, so it carries no orientation.
**Sort:** Entity (e)
**What it produces:** a location. Two points produce a distance; points placed along a run
produce order.

### ○ₓ — The slot (hollow mark)
```
  ┌───────────┐
  │           │
  │     ○_x   │
  │           │
  └───────────┘
```
**Geometric:** A small Circle at a position, left unfilled: an Enclosure at the scale of a point,
with its fill setting off.
**Sort:** Entity (e), specifically Gₑ_slot ⊂ Gₑ. The index x tells one slot from another.
**Binding:** `bind(e_x, a)` turns the fill on, ○_x → ●_x, for every occurrence of the slot inside
the assertion's frame; all of them then denote one entity (co-reference). See
`ul-forge/crates/ul-core/src/composer.rs` and `formal-grammar.md` C12.

### ─ — The Line
```
  ┌───────────┐
  │           │
  │  •───────•│
  │           │
  └───────────┘
```
**Geometric:** A straight run between two ends; length without breadth between two points
(Euclid Defs. 2–4). Dimension 1.
**Symmetry:** translation along it (taken as an unbounded line) and reflection across its
midpoint; as a segment, a half-turn about its midpoint and the mirror along it as well.
**Sort:** Relation (r)
**What it produces:** contact between the two locations it joins, and a length.

**Directed variants.** Marking one end makes the two ends differ, and a run whose two ends
differ produces direction. The half-turn that left the Line unchanged now carries information.

| Construction | Name | What it produces |
|-------|------|----------|
| → | Ray (rightward) | direction from the left end to the right end |
| ← | Ray (leftward) | the half-turn of → : the opposite direction |
| ↑ | Ray (upward) | → turned a quarter; which way is up is the page's chosen setting |
| ↓ | Ray (downward) | the half-turn of ↑ |
| ↔ | Line (both ends marked) | ends marked alike: the half-turn leaves it unchanged, so no direction is preferred |

### ∠ — The Angle
```
  ┌───────────┐
  │     /     │
  │    / θ    │
  │   •───────│
  │           │
  └───────────┘
```
**Geometric:** Two straight runs joined at one corner; the inclination of two lines meeting at a
point (Euclid Def. 8). Hybrid dimension. All of its turning sits at the corner.
**Setting:** the opening θ ∈ [0°, 360°), continuous.
**Symmetry:** with equal arms, as keyed here, a mirror through the corner leaves it unchanged; with
unequal arms only the identity does, and its mirror differs, so the Angle then carries handedness.
**Sort:** Modifier (m)

**Landmark angles.** Along the continuous opening, the definitions single out these values:

| Angle | Geometric property | What singles it out |
|-------|--------------------|-----------|
| 0° | Coinciding runs (parallel directions) | Zero inclination: the two runs lie along one direction |
| 60° | Corner of the equilateral triangle | π/3: three equal parts of π; three such corners close a triangle with equal sides |
| 90° | Perpendicularity | Zero projection of one run on the other (dot product 0); all right angles are equal (Euclid Post. 4) |
| 120° | Interior corner of the regular hexagon | Three runs meeting at 120° divide the full turn into equal parts (3 × 120° = 360°) |
| 180° | Opposite directions | The direction reverses and the two runs form one straight run |
| 270° | Three-quarter turn | 360° − 90° |
| 360° | Full rotation | The turn returns to its starting direction |

**Continuous opening:** every other angle lies between these landmarks. Nothing in the
definitions singles out 47° against 48°: they are neighbouring points on one continuum.

**What the keys show:** at openings of 60°, 90° and 120° the Angle keeps the structure block
`1.24-67T578-LVJX5J` (one run, one corner) and parts at the scale block, where the opening is
written. At 180° the two runs form one straight run: `lobe.angled(opening=180)` reads back to
`v1 n24 z1 t0 | seg()`, and its key `1.24-67T578-V7P5JP-TX9TKDJN-C2XL-69JP-LTNDJL` is the Line's key in
every block. The opened-out Angle is the Line.

### ◠ — The Curve
```
  ┌───────────┐
  │    ╭──╮   │
  │   ╱    ╲  │
  │  •      • │
  │           │
  └───────────┘
```
**Geometric:** A run turning smoothly one way: a continuous map from an interval into the plane,
not straight. Dimension 1, embedded in 2 or more. Its turning is spread along it.
**Settings:** curvature κ (the rate of turning); torsion τ (twisting out of the plane, for a run
in space).
**Symmetry:** with its turning even about its middle, as keyed here (a half circle), a mirror through its middle
leaves it unchanged; with its turning uneven about its middle only the identity does, and its mirror differs, so the Curve then
carries handedness.
**Sort:** Relation (r) with continuously varying direction

**Landmark curves:**

| Curve | Definition | Construction |
|-------|-----------|--------|
| Circle ○ | Constant κ, closed | ○ |
| Spiral 𝒮 | Radius increasing monotonically | 𝒮 (key at two turns, hand 1: `v1 n24 z1 t0 \| spiral(hand=1,turns=2)` → `1.24-67T578-PXK55L-T295PXL5-XX5N-KVL7-8T9KCV`) |
| Parabola ⌒ | κ decreasing with distance from the vertex | ⌒ |
| Helix ⧖ | Constant κ and constant torsion: a run in space, drawn on the page as its shadow | ⧖ |

The spiral, like the Line, Angle, Curve and Wave, opens with `1.24-67T578`: one run touching
nothing.

### ~ — The Wave
```
  ┌───────────┐
  │  ╭╮   ╭╮  │
  │ ╯  ╰╮╭╯ ╰ │
  │     ╰╯    │
  │           │
  └───────────┘
```
**Geometric:** A run whose smooth turning alternates side to side. Its turning is spread along
it and changes side at each lobe.
**Symmetry:** with an even number of lobes, as keyed here (two), a half-turn leaves it unchanged and
its mirror differs, so the Wave carries handedness; with an odd number, a mirror through the middle
lobe leaves it unchanged and a half-turn does not.
**Settings:** the number of lobes, the rise of each lobe, the side the first lobe takes (hand),
slant.
**Landmark wave:** the sine wave, the periodic run with a single Fourier component, which has the
least harmonic content of any periodic run (Lexicon §3.3.3).
**Sort:** Relation (r): a run with two ends, like the Curve, whose turning alternates.

### ▮ — The Enclosure
```
  ┌───────────┐
  │  ┌─────┐  │
  │  │     │  │
  │  │  •  │  │
  │  │     │  │
  │  └─────┘  │
  └───────────┘
```
**Geometric:** A run that closes on itself: a bounded region of the plane with a closed boundary.
Dimension 2. The Circle is its ideal.
**What it produces:** by the Jordan Curve Theorem a simple closed run separates an inside from an
outside, so an Enclosure produces two regions and the standing *inside* for whatever it holds.
**Sort:** Assertion (a) when it frames a complete sentence; Entity (e) when embedded.

**Enclosure shapes by the order of their symmetry group:**

| Shape | Sides | Symmetry group | Order | Key (scheme 1, stepping 24) |
|-------|-------|---------------|-------|---------------|
| △ Triangle | 3 | D₃ | 6 | `1.24-CP9C7K-KPLC7L-2CV8P65V-CL5J-CLXN-7L966D` (`lobe.angled(closed,opening=60)`, t90) |
| □ Square | 4 | D₄ | 8 | `1.24-CP9C7K-5PX87V-7N7D687K-5VT9-DP7K-NC5K88` (`lobe.flat(closed,rise=2,roundness=0)`, t90) |
| ⬠ Pentagon | 5 | D₅ | 10 | next construction to add: one closed run with five equal corners |
| ⬡ Hexagon | 6 | D₆ | 12 | next construction to add: one closed run with six equal corners |
| ○ Circle | ∞ | O(2): every turn (SO(2)) and every mirror | ∞ | `1.24-CP9C7K-2PTP82-P686NJP8-5D2L-C9DK-TX6XXJ` (`ell(ratio=1)`) |

The shapes order by the size of their symmetry groups: 6, 8, 10, 12, then the continuous group
of the circle. The triangle is the polygon with the fewest straight sides that closes; the circle
has the largest symmetry group of any closed run, the maximum of the Erlangen ordering. The
triangle, the square and the circle share the connectivity block `1.24-CP9C7K`: one closed run.

### Frame decoration marks (assertion modification)

A frame decoration changes the style of an enclosure's boundary and leaves its content and its
assertional sign σ as they were. It is written `modify_assertion(m, a)`. See
`ul-forge/crates/ul-core/src/composer.rs` and `formal-grammar.md` C13.

| Boundary style | Visual | Operation | What changes |
|---------------|--------|----------|---------------|
| **Solid** (default) | `┌───────┐` | none: the baseline | nothing |
| **Dashed** | `┌╌╌╌╌╌╌╌┐` | `negate(a)`, not `modify_assertion` | the sign σ flips to ⊖ |
| **Dotted** | `┌·······┐` | `modify_assertion(m_evidential, a)`, m_evidential ∈ Gₘ | the boundary pattern ∂F |
| **Double** | `╔═══════╗` | `modify_assertion(m_emphatic, a)`, m_emphatic ∈ Gₘ | the boundary doubled ∂F |
| **Wavy** | `┌~~~~~~~┐` | `modify_assertion(m_hedged, a)`, m_hedged ∈ Gₘ | the boundary drawn as a closed Wave ∂F |

**What keeps them apart:**
- **Dashed and dotted:** dashed is negation (it flips σ and so the truth value); dotted decorates
  ∂F and keeps the truth value. They are orthogonal and combine: a frame both dashed and dotted.
- **Content and boundary:** `negate` changes σ, the sign; `modify_assertion` changes ∂F, the
  boundary's style. Both can apply to one frame.

**Sort:** a decoration is not a standalone symbol; it is a setting of an enclosure's boundary. The
modifier (m) applies to the assertion (a) as a whole: `modify_assertion(m, a) → a`.

---

## III. COMPOUND SYMBOL CONSTRUCTION

### Composition operations

| Operation | Visual | What it produces |
|-----------|--------|----------------|
| **Nesting** | Symbol inside an enclosure | the standing *inside*: containment |
| **Adjacent** | Symbols side by side | order along the reading direction; the two touch or stand apart |
| **Overlapping** | Partial intersection | a shared region that belongs to both |
| **Connection** | A run between symbols | contact through a third feature; direction when the run's ends differ |
| **Stacking** | Symbol above symbol | order along the page's up, a chosen setting |
| **Embedding** | Small symbol inside a larger one | containment at a smaller scale: a ratio of sizes |
| **Scaling** | Larger or smaller | a ratio against another feature or the disc |
| **Rotation** | Turned by θ° | a distinct turned copy whenever θ lies outside the symbol's symmetry |
| **Reflection** | Mirrored | a distinct mirror image whenever the symbol has no mirror of its own: handedness |

These use the ways two features stand (inside, overlapping, touching, apart, and a run crossing
or touching another) and the whole-symbol operations (turn, mirror, scale, repeat), as listed in
the ontology under Construction.

---

## IV. FOUNDATIONAL CONSTRUCTIONS

### Points

| Construction | What it produces |
|-------------|---------|
| • | one location |
| (empty GS) | no feature: the empty surface |
| •₁ (indexed or placed point) | one location, told apart by its index or position |
| • • | two locations apart: a distance |
| •═• (coinciding points) | two points at one location: distance zero |
| • ∠180° • | two points on opposite sides of a straight run through the centre |

### Runs between points

| Construction | What it produces |
|-------------|---------|
| •──• | two locations in contact through a run |
| •──→• | the run's ends differ: direction from the first to the second |
| •←→• | both ends marked alike: no direction preferred |
| •→•→• | three locations joined in order: the run composes (`compose(r₁, r₂)`) |
| •→•←• | two runs directed into the middle location |

### Angles between runs

| Construction | What it produces |
|-------------|---------|
| ∠0° between two relations | the two runs share one direction |
| ∠60° | the equilateral corner: three close a triangle with equal sides |
| ∠90° | zero projection of one run on the other |
| ∠120° | three such corners divide the full turn equally |
| ∠180° | opposite directions; the runs form one straight run |
| ∠360° | a full turn back to the starting direction |

### Curves and waves

| Construction | What it produces |
|-------------|---------|
| ◠ | a run turning smoothly one way |
| ○ (circle read as a run) | a run with constant turning that returns to its start |
| 𝒮 (spiral, run outward) | turning while the distance from the centre grows |
| 𝒮⁻¹ (spiral, run inward) | the same spiral with its direction of travel reversed |
| ~ | turning that alternates side to side: repetition along the run |
| ⧖ (helix) | constant turning while advancing: a cycle and a direction at once |

### Enclosures holding a construction

| Construction | What it produces |
|-------------|---------|
| ○{...} | the contents inside a Circle: unchanged by every turn and mirror of the boundary |
| △{...} | the contents inside the closed run with the fewest straight sides |
| □{...} | the contents inside a square: four equal sides, four right corners |
| ⬠{...} | the contents inside a regular pentagon, whose diagonals divide in the golden ratio |
| ⬡{...} | the contents inside a regular hexagon, the cell of the hexagonal tiling |

---

## V. COMPOUND CONSTRUCTIONS

The constructions below show how the primitives compose into larger symbols. Each is one point in
the space, with many neighbours: the Thesaurus maps its neighbours at each grain, and the Lexicon
writes out records for the constructions the definitions single out (Lexicon §8.3). Several of
them compose with the modal operators defined in Syntax §3.14 (◇_R(a), □_R(a)).

| # | Construction | How it is built |
|---|-------------|------------|
| V.1 | ○{•} | a point inside a Circle: one region holding one location |
| V.2 | ○̄{•} (reflected circle) | V.1 under reflection |
| V.3 | ○{○{•} ─∠60°─ ○} | inside a Circle, a Circle holding a point, joined at 60° to an empty Circle |
| V.4 | ○{• ─∠180°─ ○{}} | inside a Circle, a point at 180° to an empty Circle |
| V.5 | •↑ | a point with a ray running upward without an end |
| V.6 | □{•} | a point inside a square |
| V.7 | •╌╌• | two points joined by a dashed run. Formal: ◇_R(a) |
| V.8 | •━━• | two points joined by a bold run (the greatest stroke weight). Formal: □_R(a) |
| V.9 | ○{○{○{...}}} | Circles nested inside Circles without end |
| V.10 | • | a single point |
| V.11 | •──∠180°──• | two points at 180° across a straight run |
| V.12 | △{•,•,•} | three points inside a triangle, one at each corner |
| V.13 | ⧖ (helix) or ◠→ | a helix, or a curve with one end marked |
| V.14 | □{• • • •} | four points inside a square |
| V.15 | •══→→• | two points joined by a double run with a doubled arrowhead |
| V.16 | ◠ within □ | a curve inside a square |
| V.17 | ⬠{◠↑}⁺ | inside a pentagon, a curve turning upward; the whole scaled up |
| V.18 | ⬠ → Ø | a pentagon with a directed run toward the empty surface |
| V.19 | ○{△ ~ ○} | inside a Circle, a triangle and a Circle joined by a wave |
| V.20 | ○{• ≅ •} | inside a Circle, two points marked congruent |
| V.21 | • ∠180° • within □ | inside a square, two points at 180° |
| V.22 | △ (equilateral triangle) | three equal sides, three 60° corners |
| V.23 | ○{◠} | a curve inside a Circle |
| V.24 | ○{•←} | inside a Circle, a point with a ray running to the left (toward earlier, along the reading direction) |
| V.25 | ○{•╌╌→} | inside a Circle, a point with a dashed ray to the right |
| V.26 | ○{○{•}─∠0°─○{•}} | inside a Circle, two Circles each holding a point, joined at 0° |
| V.27 | ○{◠◠◠} | inside a Circle, three curves crossing each other |
| V.28 | •⁺ | a point scaled up |
| V.29 | ○ containing □ containing △ containing • | four nested features, from the Circle in to the point |
| V.30 | ○ → {△,△,△} | a Circle with a directed run to three triangles |
| V.31 | {△,△,△} → ○ | three triangles with a directed run to a Circle |

---

## VI. QUANTIFIER CONSTRUCTIONS

These come from scaling inside the symbol disc. They are the geometric realization of the
operation `quantify: m × e → a` of Σ_UL: the modifier (a scale factor) acts on the entity (a point)
and produces a quantified assertion.

| Quantifier | Construction | How it is built |
|-----------|-------------|------------|
| **All** (∀) | • scaled to fill the GS boundary | the point grown until it meets the disc's boundary |
| **Some** (∃) | • small, away from the centre | a small point at one place |
| **None** (¬∃) | • small, inside a dashed frame | `negate` composed with the existential (formal-grammar.md C11) |
| **Exactly one** (∃!) | • at the centre, bold | one point, weighted, at the origin |
| **Most** | • scaled to more than 50% of GS | the point grown past half the disc |
| **Few** | • scaled to less than 25% of GS | the point held under a quarter of the disc |

---

## VII. GRAMMATICAL MARKERS

| Function | Symbol or operation | How it is built |
|----------|-----------------|------------|
| **Negation** | Flip the frame boundary: solid → dashed | Boundary style is topological. Solid: asserted; dashed: denied. negate(negate(x)) = x |
| **Earlier** | Translate the symbol left | position along the reading direction produces order: left is before |
| **Later** | Translate the symbol right | right is after |
| **Present** | Symbol at the centre | the default position |
| **Question** | Rotate the symbol 180° | the half-turn of the whole construction |
| **Emphasis** | Scale the symbol up | ratio greater than 1 against the default size |
| **Diminution** | Scale the symbol down | ratio less than 1 |
| **Plurality** | Translated copies (the symbol repeated) | repetition along a run: the number of copies |
| **Possibility** | Dashed runs | broken continuity. ◇_R(a) = ¬□_R(¬a) |
| **Necessity** | Bold runs | the greatest stroke weight. □_R(a) |
| **Counterfactual** | Dash-dot runs (╌·╌) | mixed continuity. □→(a, b) |
| **World-enclosure** | Double-border enclosure (╔══╗) | a possible world w ∈ G_e; the double border keeps it apart from a single-border enclosure |
| **Actual world** | Double border with a filled corner (╔▪═╗) | w_current, the context of evaluation |
| **Accessibility** | An indexed run between world-enclosures | r_acc: w₁ reaches w₂ |
| **Conditionality** | One enclosure inside another (A ⊂ B) | containment: A within B |
| **Force φ = assert** (default) | Solid frame border `┌──┐` | the default frame |
| **Force φ = query** | Gapped frame border `┌──` | one side of the frame left open |
| **Force φ = direct** | Arrow-out frame border `┌──→` | the border's ends differ, pointing outward |
| **Force φ = commit** | Arrow-in frame border `←──┐` | the border's ends differ, pointing inward |
| **Force φ = express** | Wavy frame border `┌~~┐` | the border drawn as a closed Wave |
| **Force φ = declare** | Bold double frame border `╔══╗` | the border doubled and weighted |

---

## VIII. META-CONSTRUCTIONS (the language describing itself)

| # | Construction | How it is built |
|---|-------------|---------|
| VIII.1 | ○{•,─,∠,◠,~,▮} | a Circle holding the six primitives |
| VIII.2 | ○{○{•,─,∠,◠,~,▮}} → ○{○{•,─,∠,◠,~,▮}} | VIII.1 nested once, with a directed run to a copy of itself: a homomorphism drawn as a run |
| VIII.3 | □{→,→,→} | a square holding three directed runs |
| VIII.4 | ○{•} ─∠60°─ ○{•} | two Circles, each holding a point, joined at 60° |
| VIII.5 | ○ (a Circle with nothing qualifying it) | the closed run that every turn and mirror leave unchanged |
| VIII.6 | ⟹ | the pragmatic inference arrow. It joins a surface expression to an intended one. Meta-syntactic: not a compositional operation but a notation for writing down inference rules (SI-1 to SI-3, CI-1 to CI-3; Syntax §3.16) |

---

## IX. HOW THE CONSTRUCTIONS HERE ARE COUNTED

This document writes out constructions from a generating set, and the space they come from has
no outer edge. Each number below counts the rows a table writes, at the grain that table names;
none of them is a count of the space.

| What is written | Rows | What produces the number |
|----------|-------|--------|
| Empty surface | 1 | zero features |
| Primitives | 6 (•, ─, ∠, ◠, ~, ▮) | the generating set; the slot ○ₓ is a Circle at point scale |
| Directed line variants | 5 | four quarter turns of one arrow, and the run with both ends marked; every finer turn is a further variant (at stepping 24 a Line has 48 distinct turned copies) |
| Landmark angles | 7 | values the definitions single out on the continuous opening θ |
| Landmark curves | 4, with the sine wave under the Wave | the same, on the continuous families of curvature |
| Enclosure shapes | 5 | regular polygons with 3 to 6 sides and the circle; every n ≥ 3 gives one more |
| Composition operations | 9 | the rows of §III, built on the standings and whole-symbol operations |
| Foundational constructions | 28 | the rows of §IV's five tables |
| Compound constructions | 31 | the rows of §V; the space holds every other composition too |
| Quantifiers | 6 | landmark fill proportions on the continuous scale of §VI |
| Grammatical markers | 21 | 8 base, 7 modal, 6 force |
| Meta-constructions | 6 | the rows of §VIII, the inference arrow ⟹ among them |

The system is finitely axiomatized and generates without end, as arithmetic does: finitely many
rules reach every number.
