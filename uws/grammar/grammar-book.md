# Universal Grammar Book

> How meaning emerges from geometric relationships.
> Grammar is the map of the possible geometric relationships between objects.
> A symbol's symmetry group says which changes it can carry. Sentence structure is figure composition.
>
> Frame: [the ontology](../../ONTOLOGY.md). Universal means the universe itself: anywhere the
> mathematics is the same, these relationships hold and produce the same meaning.

### How This Document Relates to Its Siblings

| If you need... | Consult | Why |
|----------------|---------|-----|
| What the primitives look like | **Symbology** (symbology/symbol-map.md) | Symbology defines the marks; Grammar reads what their relationships produce |
| Mechanical rules for valid combinations | **Syntax** (syntax-dictionary.md) | Syntax provides the construction rules; Grammar provides the reading of relationships |
| Records of distinguished constructions | **Lexicon** (lexicon/lexicon.md) | The Lexicon writes out definitions used and what each construction produces (§8.3 points to compound constructions) |
| Neighbouring constructions | **Thesaurus** (thesaurus/thesaurus.md) | The Thesaurus walks the Erlangen hierarchy to find neighbours |
| Practical writing and reading | **Writer's Companion** (writing-system/writers-companion.md) | Step-by-step pen-and-paper guide |
| How composition affects symmetry | **Composition** (composition/composition-algebra.md) | Symmetry-preserving, -increasing and -breaking composition |

> **Two classifications side by side.** This document classifies symbols by **symmetry group**
> (via the Erlangen Program). Syntax classifies expressions algebraically by **sort** (Entity,
> Relation, Modifier, Assertion). They work together: → has low rotational symmetry (so turns
> change it and it carries direction) and belongs to the Relation sort (its algebraic role in
> `predicate(e, r, e)`). Symmetry sets which changes a symbol carries; sort sets which operations
> it can enter.

---

## I. THE GRAMMATICAL PRINCIPLE

In Universal Language, **grammar IS geometry.** A rule of word order in a natural language could
have been otherwise; a rule here follows from the definitions, and it is the same anywhere the
mathematics is the same:

- **What a symbol can carry** is set by its **symmetry group**
- **Sentence structure** is set by the **incidence relations** between symbols
- **Grammatical transformations** are set by the **Erlangen hierarchy** of transformation groups
- **Logical connectives** are set by **topological operations** on regions

Each of these follows from the definitions.

---

## II. SYMMETRY CLASSES

The symmetry group of a symbol sets which changes it can carry. This is Klein's Erlangen Program
applied to the symbols:

> *"A geometric object is characterized by the group of transformations that leave it invariant."*

### The Symmetry Classification

| Symmetry property | What its turns and mirrors leave unchanged | What changes it can carry |
|-------------------|-----------------|-----|
| Full rotational symmetry (circle, O(2)) | every turn and every mirror | none: no turn or mirror makes a distinct copy |
| High rotational symmetry (regular polygon, Dₙ) | n turns and n mirrors | a turned copy is distinct only within 360°/n |
| Low rotational symmetry (irregular shape) | few or no turns | direction: turned copies are distinct |
| Bilateral symmetry only (one mirror axis) | one mirror | orientation, with no handedness |
| No symmetry (asymmetric) | the identity alone | direction, orientation and handedness |
| Translation symmetry (repeating pattern) | a shift along the pattern | number: how many copies |

### Examples

```
HIGH SYMMETRY:
  ○  (O(2): every turn and mirror)
  □  (D₄: 4-fold rotational symmetry, 4 mirrors)
  △  (D₃: 3-fold rotational symmetry, 3 mirrors)

LOW SYMMETRY, DIRECTED:
  →  (no rotational symmetry, directed)
  ◠  (no rotational symmetry, curved)
  ↑  (no rotational symmetry, directed upward)

BILATERAL:
  ∠  (symmetric about its bisector only)
  ─  (symmetric about its midpoint)

NO SYMMETRY:
  •₁ (its index and position set it apart)

MAXIMUM SYMMETRY:
  ○ (unqualified)
```

### What Symmetry Measures

Symmetry measures how many changes leave a symbol as it was. A circle looks the same from every
angle: no turn tells one copy from another, so it carries no orientation. A directed arrow looks
different from every side: each turn gives a distinct copy, so it carries direction. The ontology's
table of meaning says the same thing from the other side: what a turn or mirror leaves unchanged
decides which changes can carry information on that symbol.

---

## III. RELATIONSHIP TAXONOMY

Grammar is the map of the possible relationships between symbols. They come in four classes of
geometric relationship.

### Class 1: Incidence Relations (Fundamental Connections)

The most basic question: does X touch Y?

| Geometric relationship | What it produces |
|----------------------|---------------------|
| Point lies on line | the point is one of the line's points: membership |
| Line passes through point | the line holds the point |
| Two lines intersect | two runs share one point |
| Point between two points | betweenness: order along the run |
| Line tangent to curve | contact at exactly one point |
| Point inside enclosure | containment |
| Point outside enclosure | the point stands apart from the region |

### Class 2: Metric Relations (Quantitative Grammar)

How far, how much?

| Geometric relationship | What it produces |
|----------------------|---------------------|
| Distance between points | a distance |
| Length of segment | a length |
| Ratio of lengths | a ratio; similar copies |
| Angle measure | the opening between two runs |
| Curvature | the rate of turning |
| Area of enclosure | the size of a region |

### Class 3: Symmetry Relations (Structural Grammar)

What is kept under transformation?

| Geometric relationship | What it produces |
|----------------------|---------------------|
| Congruence (A ≅ B) | sameness up to a rigid motion |
| Similarity (A ~ B) | the same shape at a different scale |
| Reflection symmetry | mirror pairs |
| Rotational symmetry | sameness under turns |
| Translation symmetry | repetition |
| Scale invariance | self-similarity: copies of itself inside itself |

### Class 4: Topological Relations (Essential Grammar)

What is kept under continuous deformation?

| Geometric relationship | What it produces |
|----------------------|---------------------|
| Homeomorphism | the same topological type |
| Genus (number of holes) | how many holes |
| Connectedness | one piece or several |
| Boundary | the edge between inside and outside |
| Interior | inside |
| Exterior | outside |
| Simply connected | every loop shrinks to a point |
| Multiply connected | loops that do not shrink |

---

## IV. THE ERLANGEN HIERARCHY OF MEANING

Klein's Erlangen Program gives UL a **hierarchical grammar**: levels of description, each keeping
different aspects of a construction. Two expressions related by a given transformation group are
"the same" at that level.

### Level 1: Euclidean (Surface Form)
**Group:** Rigid motions E(n): translations, rotations, reflections
**Preserves:** Exact distances, angles, orientations
**"Same" means:** Identical construction, possibly moved, rotated or reflected.

### Level 2: Similarity
**Group:** Similarity transformations: rigid motions + uniform scaling
**Preserves:** Angles, ratios (not absolute distances)
**"Same" means:** The same relationships, possibly larger or smaller.

> Two expressions are **synonyms** if a similarity transformation relates them.

### Level 3: Affine
**Group:** Affine transformations: linear maps + translation
**Preserves:** Parallelism, ratios of distances along lines, betweenness
**"Same" means:** The same argument structure, possibly with different filling.

> Two expressions are **paraphrases** if an affine transformation relates them.

### Level 4: Projective
**Group:** Projective transformations PGL
**Preserves:** Incidence (what touches what), cross-ratio
**"Same" means:** The same connection structure, possibly seen from very different perspectives.

> Two expressions are **structural analogs** if a projective transformation relates them.

### Level 5: Topological
**Group:** Homeomorphisms: continuous bijections with continuous inverses
**Preserves:** Connectedness, genus, fundamental group
**"Same" means:** The same topological type, in any notation, at any size.

> Two expressions are **translations** of each other if they are topologically equivalent.

### The rungs and the key's blocks

The ontology's grains of sameness are a ladder of the same kind, and a computed key carries them as
blocks (the ontology, under Keys). The Euclidean rung corresponds to the key's mirror block (the
same up to turning and mirroring, with position on the page a chosen setting); the similarity rung
to the scale block. The structure and connectivity blocks record which features there are and what
touches what, the kind of property the projective and topological rungs keep. Affine sameness sits
between scale and structure, and may be the next block a key carries.

### The Fundamental Group

At the topological rung, the fundamental group π₁ is one of the invariants that remain. It is
computed from the construction alone, so any two readers anywhere agree on it.

| Fundamental group | Example | What it produces |
|-------------------|-----------------|---------------|
| π₁ = {e} (trivial) | a point; an open run; a filled region | every loop shrinks to a point |
| π₁ = ℤ | one closed run (a circle); a region with one hole | one independent loop; the winding number counts the turns around it |
| π₁ = F₂ (free group on two generators) | a figure-eight; a region with two holes | two independent loops whose order of traversal matters |
| π₁ = ℤ × ℤ | the torus, a surface (it is not a planar drawing) | two independent loops that commute |

A connected drawing made of runs has a free fundamental group whose rank is the number of bounded
regions it encloses (by Euler's formula, edges − vertices + 1). So the ontology's "a closed run →
how many regions are separated" and the fundamental group are one count, read two ways.

---

## V. SENTENCE COMPOSITION RULES

### The Minimum Sentence: The Semantic Triangle

As the triangle is the polygon with the fewest sides, the minimum sentence has 3 elements:

```
  ┌────────────────────────────────┐
  │  [Subject] ──r──→ [Predicate]  │
  └────────────────────────────────┘
```

This is the `predicate` operation: predicate(e₁, r, e₂) → a.

### Extending Sentences

Every sentence can be extended through the composition operations:

| Extension | Operation | Geometric act |
|-----------|-----------|---------|
| Add a modifier | modify_entity(m, e) | scale the subject up |
| Qualify a relation | modify_relation(m, r) | scale the relation up |
| Negate | negate(a) | flip the frame boundary: solid → dashed |
| Conjoin | conjoin(a₁, a₂) | overlap the frames |
| Disjoin | disjoin(a₁, a₂) | adjoin the frames |
| Embed | embed(a) | shrink and enclose |
| Abstract | abstract(e) | extract the outline as a quality |
| Chain | compose(r₁, r₂) | join runs end to start |
| Reverse | invert(r) | reverse the arrow |
| Quantify | quantify(m, e) | scale to fill (all), partial fill (most), scale down (some) |
| Bind variable | bind(e_x, a) | hollow ○_x → filled ●_x, establishing co-reference |
| Modify assertion | modify_assertion(m, a) | decorate the frame boundary: dotted, double, wavy |

### Variable Binding and Scope

The `bind` operation (C12) introduces **variable binding**: one entity referred to at several
positions in an assertion. Slot entities (○_x, hollow marks) are placed in entity positions;
binding fills them (○_x → ●_x), so all occurrences refer to the same thing.

**Scope ordering** is set by nesting depth: the outermost frame's variable has the widest scope.
So ∀ > ∃ and ∃ > ∀ are two different constructions, and each drawing shows which one it is.

### Assertion-Level Modification

The `modify_assertion` operation (C13) applies an epistemic modifier to a whole assertion by
decorating its frame boundary:
- **Dotted boundary**: evidential
- **Double boundary**: emphatic
- **Wavy boundary**: hedged

This is **orthogonal to negation**: negation flips the truth value (σ); assertion modification
changes the epistemic stance (∂F). Both can apply to one frame.

See `formal-grammar.md` C12 and C13 for the formal definitions.

### Composition is Associative

The compose operation (r₁ ∘ r₂) is associative:

```
(r₁ ∘ r₂) ∘ r₃ = r₁ ∘ (r₂ ∘ r₃)
```

So a chain of relations reads the same however it is grouped.

### Nesting is Recursive

The embed operation turns assertions into entities, which can then enter new predications:

```
Level 0: predicate(•₁, →, •₂) = a₁

Level 1: embed(a₁) = e₃
         predicate(e₃, →, •₃) = a₂

Level 2: embed(a₂) = e₄
         predicate(e₄, →, •₄) = a₃       ...
```

Nesting depth has no bound in the algebra. On a page, the resolution of the symbol disc sets how
deep a drawing can go: scale against pen width decides how many distinct symbols fit in a size.

---

## VI. LOGICAL GRAMMAR (Topological Connectives)

Logic in UL is topology: the set operations on enclosed regions.

| Operation | Set form | Geometric form | Logical meaning |
|-----------|----------|---------------|-----------------|
| Intersection | A ∩ B | Overlapping enclosures | **AND** |
| Union | A ∪ B | Joined enclosures | **OR** |
| Complement | Aᶜ | Inverted fill (inside ↔ outside) | **NOT** |
| Containment | A ⊂ B | One enclosure inside another | **IF A THEN B** (implication) |
| Disjointness | A ∩ B = ∅ | Separated enclosures | **XOR**: the regions share no point, never both |
| Cover | A ∪ B = GS | Two enclosures filling the symbol disc | **Exhaustive**: either A or B, nothing else |
| Proper subset | A ⊊ B | Smaller inside larger with a gap | **A is a special case of B** |

### Truth Tables as Geometric Figures

```
AND (intersection):          OR (union):
  ┌───┬───┐                  ┌───────────┐
  │ A │∩│B│                  │  A  ∪  B  │
  └───┴───┘                  └───────────┘

NOT (complement):            IF...THEN (containment):
  ┌───────────┐              ┌───────────┐
  │  ┌───┐    │              │  ┌───┐    │
  │  │ A̅ │    │              │  │ A │  B │
  │  └───┘    │              │  └───┘    │
  └───────────┘              └───────────┘
  (outside of A is NOT A)    (A inside B = A implies B)
```

### VI-B. Modal Grammar

> Formal definitions: Syntax §3.14. This section gives the conventions for reading and writing
> modal constructions.

Modal logic extends the logical grammar above with **world-enclosures** and **accessibility
relations**. Modality is quantification over possible worlds, and UL already has the operations for
quantification.

#### World-Enclosures

Possible worlds are drawn as **double-border enclosures** (⊞), which keeps them apart from
single-border enclosures (□):

```
SINGLE BORDER:                       WORLD enclosure (double border):
  ┌───────────┐                         ╔═══════════╗
  │  content  │                         ║  content  ║
  └───────────┘                         ╚═══════════╝
```

The **actual world** ($w_{\text{current}}$) is marked with a filled corner or a bold double border:

```
ACTUAL WORLD:                        OTHER WORLD:
  ╔═══════════╗                       ╔═══════════╗
  ║▪ content  ║                       ║  content  ║
  ╚═══════════╝                       ╚═══════════╝
```

#### Accessibility Relations

Connections between world-enclosures give accessibility:

```
  ╔══════╗  ──r_alethic──▶  ╔══════╗     (alethic)
  ║  w₁  ║                  ║  w₂  ║
  ╚══════╝                  ╚══════╝

  ╔══════╗  ──r_K_α──▶      ╔══════╗     (epistemic, agent α)
  ║  w₁  ║                  ║  w₂  ║
  ╚══════╝                  ╚══════╝

  ╔══════╗  ──r_O──▶        ╔══════╗     (deontic)
  ║  w₁  ║                  ║  w₂  ║
  ╚══════╝                  ╚══════╝
```

#### Necessity and Possibility as Border Styles

Building on the bold and dashed conventions (Writer's Companion §3.4):

| Modal type | Border style | Reading |
|------------|-------------|---------|
| **Necessity** ($\square$) | Bold, thick border (━━━) | in ALL accessible worlds |
| **Possibility** ($\lozenge$) | Dashed border (╌╌╌) | in SOME accessible world |
| **Counterfactual** ($\square\!\!\to$) | Dash-dot border (╌·╌) | in the CLOSEST worlds where the antecedent holds |

```
NECESSITY:                         POSSIBILITY:
  ┏━━━━━━━━━━━┓                     ┌╌╌╌╌╌╌╌╌╌╌╌┐
  ┃  •₁ → •₂  ┃                     ╎  •₁ → •₂  ╎
  ┗━━━━━━━━━━━┛                     └╌╌╌╌╌╌╌╌╌╌╌┘
  (holds in ALL worlds)             (holds in SOME world)
```

#### Stacked Modals

When several modal layers are needed, they nest (example 4.5):

```
  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━┓     ← deontic necessity (r_O)
  ┃  ┌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┐   ┃     ← ability possibility (r_ability)
  ┃  ╎  ╌·╌·╌·╌·╌·╌·╌·╌╌  ╎   ┃     ← counterfactual (r_closest)
  ┃  ╎  ╎ •₁ ──→ •₂     ╎ ╎   ┃
  ┃  ╎  ╌·╌·╌·╌·╌·╌·╌·╌╌  ╎   ┃
  ┃  └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘   ┃
  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

Each nesting level adds one modal operator, and the border style identifies its type. Sort flow:
assertion → assertion at each level.

---

### VI-C. Performative Grammar (Illocutionary Force)

Assertions carry content and a sign (σ ∈ {⊕, ⊖}), and also **illocutionary force**: which speech
act the assertion performs. Force is a frame-boundary decoration, orthogonal both to content and to
epistemic modification.

**Force parameter φ ∈ {assert, query, direct, commit, express, declare}:**

| Force | Border style |
|-------|-------------|
| Assertive (default) | Solid `┌──┐` |
| Interrogative | Gapped `┌──` (open side) |
| Directive | Arrow-out `┌──→` |
| Commissive | Arrow-in `←──┐` |
| Expressive | Wavy `┌~~┐` |
| Declarative | Bold double `╔══╗` |

**Frame-boundary ASCII conventions:**

```
ASSERTIVE (default):        INTERROGATIVE:
┌──────────────┐            ┌──────────────
│  content     │            │  content
└──────────────┘            └──────────────

DIRECTIVE:                  COMMISSIVE:
┌──────────────→            ←──────────────┐
│  content                     content     │
└──────────────→            ←──────────────┘

EXPRESSIVE:                 DECLARATIVE:
┌~~~~~~~~~~~~~~┐            ╔══════════════╗
│  content     │            ║  content     ║
└~~~~~~~~~~~~~~┘            ╚══════════════╝
```

**Sort flow:** the force parameter decorates the assertion frame. It does not change the sort of
the assertion: `(F, C, σ, φ)` is still sort `a`.

**Composition with epistemic modification:** force and epistemic markers are orthogonal
decorations:
- Dotted + gapped: an evidential query
- Bold double + dashed: a declared possibility

**Composition with modals:** modal operators (§VI-B) pass force through: they act on content, not
on force. A modal nested inside a performative frame keeps the outer force.

The force composition rules FC1–FC4 are given with the force annotations (Syntax §3.15, which
states FC2 and FC4).

### VI-D. Pragmatic Inference Notation

Some expressions carry a **conventional inference** from surface meaning to intended meaning. It is
written with a double arrow (⟹) between two frames:

```
Surface to intended:

┌──────────────────────        ⟹      ┌──────────────────────→
│ ◇_ability(a)                         │  a
└──────────────────────                └──────────────────────→
  φ = query (gapped)                     φ = direct (arrow-out)
```

**Three inference types:**

| Type | Notation | Pattern |
|------|---------|---------|
| **Scalar implicature** (SI) | weaker ⟹ ¬stronger | ∃ (some) ⟹ ¬∀ (not all) |
| **Conventional inference** (CI) | surface ⟹ intended | ability-query ⟹ directive |
| **Disambiguation boundary** | every reading decomposes; context selects | several readings of one surface; scope ambiguity |

Every candidate reading at the disambiguation boundary has its own construction in UL. Choosing
among them from context is a parsing step that comes after the algebra, of the same structure as
choosing a scope (Category 3, D2).

---

## VII. WORD FORMATION (Morphology)

### Atomic → Compound Construction

Compound symbols are built by combining primitives through the composition operations:

**Method 1: Nesting** (containment)
```
• inside △
◠ inside ⬠
• inside ○ inside □
```

**Method 2: Connection** (a run between two symbols)
```
△─□
•→○
```

**Method 3: Overlap** (a shared region)
```
△∩□
○∩⬠
```

**Method 4: Transformation** (a derived form)
```
Scale(△)
Reflect(→)
Rotate(□, 45°)
```

### Worked Construction A: a hexagon holding a square of two-way runs and three points

```
Step 1: A regular hexagon                         ⬡
Step 2: Place points inside it                    ⬡{•,•,•,...}
Step 3: Join the points by two-way runs           ⬡{•↔•↔•↔...}
Step 4: Enclose the two-way runs in a square      □{↔,↔,↔}
Step 5: Place the square inside the hexagon       ⬡{□{↔,↔,↔},{•,•,•}}
Step 6: Set every angle between the runs at 60°   ⬡{□{↔∠60°↔∠60°↔},{•,•,•}}

Result: a hexagon holding three points and a square
of two-way runs that meet at equal 60° angles.
```

### Worked Construction B: a pentagon holding a spiral, a helix and a curve

```
Step 1: A spiral                                  𝒮
Step 2: Place it inside a regular pentagon        ⬠{𝒮}
Step 3: Add a helix                               ⬠{𝒮⧖}
Step 4: Add a curve                               ⬠{𝒮⧖◠}
Step 5: Scale the whole up                        ⬠{𝒮⧖◠}⁺

Result: inside a pentagon, a spiral, a helix and a curve,
the whole at a large scale.
```

### Worked Construction C: Negation

```
Step 1: Start with any ASSERTION              [•──→──•] (solid frame)
Step 2: FLIP the frame boundary to dashed     [•──→──•] (dashed frame)

Result: The content is identical; only the frame style changes.
        Solid frame = asserted. Dashed frame = denied.

→ This is negate(a) → a from Σ_UL.
  Boundary inversion is an involution: negate(negate(a)) = a.
  The content stays; the assertional sign flips.
  conjoin(a, negate(a)) = ⊥ (contradiction).
  disjoin(a, negate(a)) = ⊤ (tautology, in classical logic).
```

### Worked Construction D: two embedded assertions joined by a directed run

```
Step 1: Write the first assertion             [•──→──•]  (A relates to B)
Step 2: Write the second assertion            [•──→──•]  (C relates to D)
Step 3: EMBED the first as an entity          embed([A→B]) = ê₁
Step 4: EMBED the second as an entity         embed([C→D]) = ê₂
Step 5: CONNECT them with a directed run      ê₁ ══→══ ê₂
Step 6: FRAME the whole                       [ ê₁ ══→══ ê₂ ]

Result: The fact [A→B] is related, by a directed run, to the fact [C→D].

→ embed + predicate + embed: two assertions made into entities,
  then related. See Writer's Companion §9.5.
```

### Worked Construction E: Self-Nesting

```
Step 1: Start with an enclosure                 ○
Step 2: The enclosure holds a copy of itself    ○{○{○{...}}}
Step 3: The endless nesting is a FIXED POINT    ○∞

Result: an enclosure whose content is itself.

→ Each closed run in the nest has π₁ = ℤ (one loop); a nest of
  n Circles separates n + 1 regions.
  Grammar §IX discusses recursive embedding in discourse.
  The Lexicon's record 5.5 is self-nesting.
```

> **Constructive levels.** Worked constructions A and B sit at constructive level 4 and above
> (Lexicon §0.7); each is one construction among the many near it, and the Thesaurus maps those
> neighbours. C, D and E sit at levels 2 to 4 and have records in the Lexicon (§5.5, §5.6, §6.3).

---

## VIII. AGREEMENT AND GOVERNMENT

In UL, agreement and government follow from the algebra and the geometry:

### Agreement = Sort Matching
- `predicate` takes (e, r, e): a Relation does not fill an Entity slot
- `negate` takes (a): an Entity becomes negatable once it is made an assertion
- This is the type system of the algebra.

### Government = Incidence Constraint
- A Line (Relation) connects two Points (Entities): Euclid's Postulate 1
- An Angle (Modifier) is two Lines meeting at a Point: Euclid's Definition 8
- These geometric requirements ARE the government rules

### Classification by Symmetry
UL classifies symbols by **symmetry group** (the Erlangen classification), which the definitions
fix.

---

## IX. DISCOURSE STRUCTURE (Multi-Sentence Composition)

### Frame Relations

Several sentence frames compose through the same operations as symbols within frames:

| Frame arrangement | What it produces |
|-------------------|---------|
| Left → Right | order along the reading direction |
| Frame A ⊂ Frame B | containment |
| Frames connected by ∠180° | opposite directions |
| Frame A with Frame B nested inside | containment at a smaller scale |
| Frames at ∠0° (parallel) | one shared direction |
| Frames connected by ~ (similarity) | similar copies |

### Paragraphs = Enclosures of Enclosures

A paragraph is a larger enclosure holding several sentence frames; the enclosure's shape and the
runs inside it set how the frames stand to each other:

```
□{  ┌─────┐  ┌─────┐  ┌─────┐  }   frames joined by directed runs:
    │ S₁  │→ │ S₂  │→ │ S₃  │       order along a run
    └─────┘  └─────┘  └─────┘

○{  ┌─────┐  ┌─────┐  ┌─────┐  }   frames with no runs between them,
    │ S₁  │  │ S₂  │  │ S₃  │       inside a boundary every turn leaves unchanged
    └─────┘  └─────┘  └─────┘

△{  ┌─────┐ }                        one frame inside the closed run
    │ S₁  │                           with the fewest sides
    └─────┘
```

---

## X. AMBIGUITY RESOLUTION

### Placement Sets the Reading

Two constructions that differ in where one region sits read differently, because their
containments differ:

```
CONSTRUCTION 1: the region sits on the run, between the two points
  ┌────────────────────────────┐
  │  •₁ ──→ □{•_t} ──→ •₂      │
  └────────────────────────────┘

CONSTRUCTION 2: the region sits inside the second point's enclosure
  ┌────────────────────────────┐
  │  •₁ ──→ •₂{□{•_t}}         │
  └────────────────────────────┘
```

The two-dimensional layout settles it: **where** the region □{•_t} sits in the figure sets its
role.

### Scope Is Containment

In logic, ¬∀x P(x) and ∀x ¬P(x) are told apart by precedence conventions. In UL, scope is spatial
containment, and negation is the dashed frame:

```
¬∀x P(x):                       ∀x ¬P(x):
┌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┐            ┌──────────────────┐
╎  ┌─────────────┐ ╎            │  ∀x:             │
╎  │ ∀x: P(x)    │ ╎            │  ┌╌╌╌╌╌╌╌╌╌╌┐    │
╎  └─────────────┘ ╎            │  ╎  P(x)    ╎    │
╎                  ╎            │  └╌╌╌╌╌╌╌╌╌╌┘    │
└╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘            └──────────────────┘
(negation OUTSIDE quantifier)   (negation INSIDE quantifier)
```

The enclosure structure shows the scope in the drawing itself.
