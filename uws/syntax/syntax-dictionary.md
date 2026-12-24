# Universal Syntax Dictionary

> The ruleset for constructions in Universal Language.
> Syntax IS geometric construction. Grammar rules ARE axioms.
> Every well-formed sentence is a geometric figure, and a sentence that breaks an axiom shows it as
> a geometric fact anyone can check.
>
> Frame: [the ontology](../../ONTOLOGY.md). Every drawing is in the space by construction (Writing
> System §1). Well-formedness picks out the constructions that read as sentences of Σ_UL.

### How This Document Relates to Its Siblings

| If you need... | Consult | Why |
|----------------|---------|-----|
| What the primitives look like | **Symbology** (symbology/symbol-map.md) | Symbology defines the pieces; Syntax defines how they combine |
| What a symbol's symmetry lets it carry | **Grammar** (grammar-book.md) | Grammar reads symmetry and relationship; Syntax provides the mechanical rules |
| Records of distinguished constructions | **Lexicon** (lexicon/lexicon.md) | The Lexicon writes out what these rules produce at distinguished inputs |
| Neighbours under transformation | **Thesaurus** (thesaurus/thesaurus.md) | The Thesaurus maps categories of well-formed constructions |
| Practical writing and reading procedures | **Writer's Companion** (writing-system/writers-companion.md) | Step-by-step pen-and-paper guidance |
| Full visual composition algebra | **Composition** (composition/composition-algebra.md) | Extends binary operations to ternary, radial, fractal; formalizes the region standings |

> **Two classifications side by side.** This document classifies expressions algebraically by
> **sort** (Entity, Relation, Modifier, Assertion) from Σ_UL. Grammar classifies symbols by
> **symmetry group**. They work together: the arrow → fills a Relation slot (its sort, the
> operations it can enter) and has no rotational symmetry (so a turn changes it, and it carries
> direction). Sort determines which algebraic operations apply; symmetry determines which turns and
> mirrors carry information on the symbol.

> **Geometric and algebraic representation.** Some geometric features, such as an enclosure's
> boundary shape (triangle or hexagon), are geometric properties that enter Σ_UL indirectly,
> through the modifier sort (via `abstract(e) → m`). See Lexicon §0.8 for the full G ≠ Σ_UL
> distinction.

---

## I. FIRST PRINCIPLES

### The Syntactic Axiom
**Syntax is the set of rules governing valid constructions.** In geometry, axioms govern valid
constructions. Therefore:

> **Geometric axioms ARE the grammatical rules of Universal Language.**

A "sentence" in UL is a geometric figure within a frame. A "valid sentence" is a figure that
obeys the construction axioms. A figure that breaks one shows the break as a geometric fact,
which anyone anywhere can check without agreeing on anything first.

---

## II. THE FIVE CONSTRUCTION AXIOMS (From Euclid)

### Axiom 1: Universal Connectivity
> *"A straight line can be drawn from any point to any point."* — Euclid, Postulate 1

**Syntactic rule:** Any two entities can be related.

```
VALID:   •───•      (any two points can be joined)
VALID:   •───•───•  (any chain of joins)
VALID:   △───○      (any two enclosures can be joined)
```

**What this allows:** every pair. Any two symbols may be connected; no pair of entities is
syntactically incompatible. This is the postulate of greatest freedom.

### Axiom 2: Extensibility
> *"A finite straight line can be extended continuously in a straight line."* — Euclid, Postulate 2

**Syntactic rule:** Any relation can be elaborated. Any statement can be extended or refined.

```
VALID:   •──•  →  •──•──•  →  •──•──•──•
         (extend any connection)

VALID:   △{•}──○{•}  →  △{•}──□{──}──○{•}
         (insert a mediating structure into any relation)
```

**What this means:** there is no greatest sentence length. Every construction can be extended
with further structure, so complexity has no upper bound.

### Axiom 3: Scope Freedom
> *"A circle can be described with any center and any radius."* — Euclid, Postulate 3

**Syntactic rule:** An enclosure can be drawn at any scope, as broad or as narrow as needed.

```
VALID:   ○{•}           (an enclosure holding one point: narrow)
VALID:   ○{•,•,•,...}   (an enclosure holding many: broad)
VALID:   ○{○{○{•}}}     (nested enclosures: several levels of scope)
```

**What this means:** there is no fixed granularity. A single enclosure can be drawn at any scale
and hold anything from one point to a whole page.

### Axiom 4: Orthogonal Consistency
> *"All right angles are equal to one another."* — Euclid, Postulate 4

**Syntactic rule:** Orthogonality is one and the same everywhere. When two relations meet at ∠90°,
the zero projection of one on the other holds in every context.

```
PROPERTY:  If A ⊥ B (A orthogonal to B), then A ⊥ B everywhere.
           Orthogonality does not depend on where it is measured.
```

**What this means:** the angle markers read the same in every construction. Two relations
orthogonal in one construction are orthogonal in every construction.

### Axiom 5: Unique Parallelism
> *"Through a point not on a line, exactly one parallel line can be drawn."* — Euclid, Postulate 5

**Syntactic rule:** For any statement and any external point, exactly one non-intersecting analog
exists.

```
PROPERTY:  Given statement S and point P not in S,
           there exists exactly ONE relation through P
           that is parallel to (never meets) S.
```

**What this produces:** each statement has exactly one structural parallel through a given point.
This is the basis for **analogy** in UL: parallel runs give parallel statements, and in the
Euclidean plane the parallel through a point is unique.

**The parallel postulate as a setting.** In hyperbolic geometry infinitely many parallels pass
through P, and in elliptic geometry none do; under those axioms one statement would have many
structural analogs, or none. Natural-language usage shows one term with several
non-intersecting structural analogs from a single external domain (chemical bonding,
gravitational attraction, economic exchange, symbiosis, harmonic resonance): the many-parallel
pattern of hyperbolic geometry. The Euclidean plane may then be the local form of a meaning-space
whose global geometry is non-Euclidean. The Free Algebra and Polysemy-Holonomy results do not use
the parallel postulate and hold under the non-Euclidean alternatives. Building the hyperbolic and
elliptic versions of this axiom is the next construction here (SYNTHESIS, Path 1).

---

## III. THE SYNTACTIC OPERATIONS (Σ_UL⁺ and its defined patterns)

Each operation has a **type signature** (what goes in, what comes out) and a **geometric
realization** (how it looks). Σ_UL⁺ has the thirteen operations of §3.1 to §3.13; §3.14 adds three
defined patterns built from them, so the reference table in §VIII has sixteen rows.

### 3.1 predicate: e × r × e → a
**"Combine subject, relation, and object into a complete statement."**

```
INPUT:  Entity₁ (subject), Relation, Entity₂ (object)
OUTPUT: Assertion (complete sentence)

GEOMETRIC REALIZATION:
  ┌─────────────────────────────┐
  │                             │
  │   [E₁] ──r──→ [E₂]          │
  │                             │
  └─────────────────────────────┘

  Place E₁ and E₂ in a sentence frame,
  connected by directed relation r.
  The frame encloses a complete statement.
```

**Examples:**
```
  (a) ┌───────────────┐
      │  • ──→ •      │
      └───────────────┘

  (b) ┌───────────────┐
      │  △ ──∠60°──○  │
      └───────────────┘

  (c) ┌───────────────┐
      │  ⬠ ──→ □      │
      └───────────────┘
```

### 3.2 modify_entity: m × e → e
**"Apply a transformation to an entity."**

```
INPUT:  Modifier, Entity
OUTPUT: Modified Entity

GEOMETRIC REALIZATION:
  Apply a geometric transformation to the entity's construction.
  - Scaling: a ratio against the default size
  - Rotation: a turned copy
  - Projection: a change of the level of description
```

**Examples:**
```
  Scale(2×, •) = •⁺       (the point scaled up)
  Scale(½×, □) = □⁻       (the square scaled down)
  Rotate(90°, △) = △₉₀    (the triangle turned a quarter)
```

### 3.3 modify_relation: m × r → r
**"Apply a transformation to a relation."**

```
INPUT:  Modifier, Relation
OUTPUT: Modified Relation

GEOMETRIC REALIZATION:
  - Scaling: changes the intensity of the relation (stroke weight)
  - Rotation: changes its character (its angle)
  - Reflection: reverses its valence (its direction)
```

**Examples:**
```
  Scale(2×, →) = ═→       (the run doubled)
  Scale(½×, →) = ╌→       (the run broken)
  Rotate(θ, →) = →_θ      (the run at angle θ)
```

### 3.4 negate: a → a
**"Negate a statement."**

```
INPUT:  Assertion
OUTPUT: Negated Assertion

GEOMETRIC REALIZATION:
  Flip the frame boundary from solid to dashed (or dashed to solid).
  Content is unchanged; only the assertional sign flips.

  ASSERTION:                   NEGATION:
  ┌───────────────┐            ┌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┐
  │  △ ──→ ○      │            ╎  △ ──→ ○      ╎
  └───────────────┘            └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘
```

> **Negation and the converse.** Reflecting the content through a vertical axis swaps subject and
> object: that is the *converse*, written with `predicate` and `invert`. Negation flips the truth
> value, and its realization is the boundary flip.

**Properties:**
- negate(negate(a)) = a (a double boundary flip is the identity)
- negate is total (every assertion can be negated)
- conjoin(a, negate(a)) = ⊥ (the same content both asserted and denied is a contradiction)
- disjoin(a, negate(a)) = ⊤ (the content is either asserted or denied: a tautology)

### 3.5 conjoin: a × a → a
**"Combine two statements with AND."**

```
INPUT:  Assertion₁, Assertion₂
OUTPUT: Conjoined Assertion

GEOMETRIC REALIZATION:
  Overlap two sentence frames. The shared region belongs to both: AND.

  ┌────────────┬────────────┐
  │  A₁        │    A₂      │
  │     (shared region)     │
  └────────────┴────────────┘
  A₁ AND A₂
```

### 3.6 disjoin: a × a → a
**"Combine two statements with OR."**

```
INPUT:  Assertion₁, Assertion₂
OUTPUT: Disjoined Assertion

GEOMETRIC REALIZATION:
  Place two sentence frames adjacent (touching but not overlapping).
  Either frame can be read. Touching = disjunction.

  ┌────────────┐┌────────────┐
  │     A₁     ││     A₂     │
  └────────────┘└────────────┘
  A₁ OR A₂
```

### 3.7 embed: a → e
**"Turn a statement into an entity."**

```
INPUT:  Assertion
OUTPUT: Entity (the assertion taken as a thing)

GEOMETRIC REALIZATION:
  Shrink the sentence frame and place it inside an enclosure.
  A statement becomes an entity that other statements can relate.

  BEFORE (assertion):           AFTER (entity):
  ┌───────────────┐             ○{┌──────┐}
  │  △ ──→ ○      │     →→      │ │△──→○│
  └───────────────┘             ○{└──────┘}
```

An embedded statement can then fill a subject or object slot.

### 3.8 abstract: e → m
**"Turn an entity into a modifier."**

```
INPUT:  Entity
OUTPUT: Modifier (the entity's boundary as a shape to apply)

GEOMETRIC REALIZATION:
  Draw the entity's OUTLINE only (no interior content), detached from
  any spatial position. This outline is now a modifier: a shape template
  that can be applied to other entities.

  Step 1: Original entity       Step 2: Extract outline      Step 3: Apply as modifier

    ┌───┐                          ┌───┐                       ┌───┐
    │ ⬠ │  (entity with            │   │  (outline only,       │ △ │  (triangle entity
    │   │   structure)       →     └───┘   no fill)       →    └───┘   reshaped by
    └───┘                                                              the outline)

  RULE: abstract(e) visually = ∂(e), the boundary of the entity's construction,
        drawn as an empty outline detached from its original position.
        When applied via modify_entity, the outline encloses or reshapes
        the target entity.

  abstract(□{⬠}) = the □ outline
  abstract(●)    = the ○ outline
  abstract(△)    = the △ outline, no fill
```

### 3.9 compose: r × r → r
**"Chain two relations (transitivity)."**

```
INPUT:  Relation₁, Relation₂
OUTPUT: Composed Relation

GEOMETRIC REALIZATION:
  Concatenate directed connections. Endpoint of r₁ = startpoint of r₂.

  •──r₁──→•──r₂──→•

  compose(r₁, r₂) = •──r₁∘r₂──→→•

  → ∘ → = →→ (the run doubled in sequence)
```

### 3.10 invert: r → r
**"Reverse a relation."**

```
INPUT:  Relation
OUTPUT: Inverted Relation

GEOMETRIC REALIZATION:
  Reverse the direction of the directed connection.

  •──→•    becomes    •←──•
```

### 3.11 quantify: m × e → a
**"Apply a quantifier-modifier to an entity to make an assertion."**

```
INPUT:  Modifier (quantifier type), Entity
OUTPUT: Assertion (quantified statement)

GEOMETRIC REALIZATION:
  Scale the entity relative to the symbol disc boundary:

  UNIVERSAL (∀):     • scaled to fill GS              ALL
  EXISTENTIAL (∃):   • small, off-centre              SOME
  NEGATIVE (¬∃):     • small inside a dashed frame    NONE (negate with ∃; formal-grammar C11)

  GRADUATED (p ∈ [0,1]):
  Scale the entity to fill a PROPORTION of the frame:
    p = 1.0 → fills the entire frame      ALL (∀)
    p ≈ 0.7 → fills most of the frame     MOST
    p ≈ 0.5 → fills half of the frame     ABOUT HALF
    p ≈ 0.2 → fills a small area          FEW / SOME
    p → 0⁺  → point-like                  AT LEAST ONE (∃)
  Area(σ_p(C))/Area(F) = p: the visual fill proportion IS the quantificational force.
```

### 3.12 bind: e × a → a
**"Bind a slot entity to its assertion, establishing co-reference and scope."**

```
INPUT:  Slot Entity (○_x), Assertion (containing ○_x)
OUTPUT: Assertion (with all ○_x replaced by ●_x)

GEOMETRIC REALIZATION:
  Before binding:              After binding:
  ┌─────────────────┐          ┌─────────────────┐
  │  ○_x ──→ ●      │          │  ●_x ──→ ●      │
  │                 │    →     │     ↑ bound     │
  │  ○_x ──→ ●      │          │  ●_x ──→ ●      │
  └─────────────────┘          └─────────────────┘

  ○_x = hollow mark (open slot for entity x)
  ●_x = filled mark (bound variable: all occurrences denote the same entity)
```

**Scope ordering via nesting depth:**
```
  ∀x. ∃y. R(x, y):

  ┌─────────────────────────────────┐    bind(x): OUTER scope (wider)
  │   ┌─────────────────────────┐   │
  │   │  ●_x ───R──→ ●_y        │   │    bind(y): INNER scope (narrower)
  │   └─────────────────────────┘   │
  └─────────────────────────────────┘
```

**Rules:**
- ○_x appears inside the assertion's frame before binding
- After binding, all ○_x → ●_x within that frame (co-reference)
- Nesting depth = scope ordering (outer frame = wider scope)
- See `ul-forge/crates/ul-core/src/composer.rs` and `formal-grammar.md` C12

### 3.13 modify_assertion: m × a → a
**"Apply a modifier to an assertion's frame boundary."**

```
INPUT:  Modifier (epistemic type), Assertion
OUTPUT: Assertion (with decorated frame boundary)

GEOMETRIC REALIZATION:
  The modifier transforms the frame BOUNDARY (∂F), not the content (C) or the sign (σ):

  Default:      ┌───────────────┐     Solid: the baseline
                │  ● ──→ ●      │
                └───────────────┘

  Evidential:   ┌···············┐     Dotted
                ╎  ● ──→ ●      ╎
                └···············┘

  Emphatic:     ╔═══════════════╗     Double
                ║  ● ──→ ●      ║
                ╚═══════════════╝

  Hedged:       ┌~~~~~~~~~~~~~~~┐     Wavy (a closed Wave)
                │  ● ──→ ●      │
                └~~~~~~~~~~~~~~~┘
```

**Distinction from negate (C4):**
- `negate` flips σ (solid ↔ dashed): it changes the truth value
- `modify_assertion` decorates ∂F: it changes the epistemic stance
- Both can co-occur: a frame both dashed and dotted

**Rules:**
- The modifier applies to the frame as a whole, not to individual entities or relations
- Content inside the frame is unchanged
- Several modifications can compose (dotted with double)
- See `ul-forge/crates/ul-core/src/composer.rs` and `formal-grammar.md` C13

### 3.14 Modal Operators (Defined Patterns)

> These are **defined abbreviations**, not new primitive operations. They compose existing
> operations into the standard modal constructions.

#### necessary(r_R, a): Necessity □_R

**"In all R-accessible worlds, a holds."**

```
DEFINED AS:  bind(w, quantify(m_∀, w, disjoin(negate(predicate(w_current, r_R, w)),
             predicate(w, r_satisfies, embed(a)))))

GEOMETRIC REALIZATION:
  Bold-border frame wrapping the content, with the accessibility index on the border:

  ┏━━━━━━━━━━━━━━━━━━━━━━┓
  ┃  •₁ ──r──→ •₂        ┃   r_R on the border
  ┗━━━━━━━━━━━━━━━━━━━━━━┛
```

#### possible(r_R, a): Possibility ◇_R

**"In some R-accessible world, a holds."**

```
DEFINED AS:  negate(necessary(r_R, negate(a)))

GEOMETRIC REALIZATION:
  Dashed-border frame wrapping the content, with the accessibility index on the border:

  ┌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┐
  ╎  •₁ ──r──→ •₂        ╎   r_R on the border
  └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘
```

#### counterfactual(a, b): Counterfactual □→

**"In the closest worlds where a holds, b holds."**

```
DEFINED AS:  necessary(r_closest(a), b)
  WHERE:     r_closest(a) = modify_relation(abstract(embed(a)), r_closeness)

GEOMETRIC REALIZATION:
  Dash-dot-border frame. Antecedent and consequent inside, separated:

  ╌·╌·╌·╌·╌·╌·╌·╌·╌·╌·╌·╌
  ╎  IF:   [antecedent]    ╎
  ╎  THEN: [consequent]    ╎
  ╌·╌·╌·╌·╌·╌·╌·╌·╌·╌·╌·╌
```

#### Stacking Rule

Modal operators nest: each takes an assertion in and gives an assertion out. Nesting depth is set
by legibility (OP-4, §6.5).

```
  ┏━━━━━━━━━━━━━━━━━━━━━━━━━┓     outer: necessity (r_O)
  ┃  ┌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┐   ┃     inner: possibility (r_ability)
  ┃  ╎  •₁ ──r──→ •₂    ╎   ┃
  ┃  └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘   ┃
  ┗━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

---

### 3.15 Performative Force Annotations

> Force annotations set the **illocutionary force** of an assertion frame: whether its content is
> stated, questioned, commanded, promised, expressed or declared. They are not new operations: no
> new primitives.

#### Notation: `φ[force]{content}`

| Force | Token | ASCII | Border convention |
|-------|-------|-------|-------------------|
| Assert | (default) | (none) | Single solid |
| Query | `query{...}` | `query{...}` | Single + `?` corner |
| Direct | `direct{...}` | `direct{...}` | Double solid |
| Commit | `commit{...}` | `commit{...}` | Bold + `⊢` corner |
| Express | `express{...}` | `express{...}` | Wavy |
| Declare | `declare{...}` | `declare{...}` | Triple + `⊨` corner |

#### Interaction Rules

1. **One force per frame:** each assertion enclosure has at most one force annotation. Nested
   frames may carry different forces.
2. **Force under negation:** `negate(query{a})` negates the content, not the force. The force is
   kept.
3. **Force under conjunction:** `conjoin(query{a}, query{b})` = `query{conjoin(a, b)}` (FC2:
   same-force conjunction).
4. **Embedding strips force:** `embed(query{a})` produces an entity; the force drops away (FC4).
5. **Default = assert:** bare assertion frames `○{...}` are assertive by default.

#### Geometric Realization

```
  assert{a}        query{a}          direct{a}
  ┌──────────┐     ┌──────────┐?     ╔══════════╗
  │  content │     │  content │      ║  content ║
  └──────────┘     └──────────┘      ╚══════════╝
```

### 3.16 Pragmatic Inference Notation

> Pragmatic notation records the step from surface (literal) meaning to intended (implicated)
> meaning. The inference arrow ⟹ is **meta-syntactic**: it annotates relationships between
> meanings, not compositional content.

#### Notation: `surface ⟹ intended`

The inference arrow ⟹ is not a Σ_UL operation. It sits outside the object language and records how
compositional structure triggers a pragmatic inference.

#### Inference Rules

| Rule | Name | Pattern |
|------|------|---------|
| SI-1 | Scalar implicature | `quantify(∠p, e)` where 0 < p < 1.0 ⟹ `negate(quantify(∠1.0, e))` |
| SI-2 | Quantity scale | `modify_entity(∠warm, e)` ⟹ `negate(modify_entity(∠hot, e))` |
| SI-3 | Disjunction exclusivity | `disjoin(a, b)` ⟹ `negate(conjoin(a, b))` |
| CI-1 | Contrastive "but" | `conjoin_but(a, b)` ⟹ contrast(a, b) |
| CI-2 | Appositive | `modify_assertion(appositive, a)` ⟹ presupposed content |
| CI-3 | Indirect speech act | `query{possible(r_ability, a)}` ⟹ `direct{a}` |

#### Cancellability

- **Scalar or conversational (SI):** cancellable; a following statement can set the inference
  aside.
- **Conventional (CI):** not cancellable; setting the inference aside yields an incoherent pair.

#### Geometric Realization

```
  Surface                    Intended
  ┌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┐       ╔══════════════════╗
  ╎ query{<>{ a }}   ╎  ⟹   ║  direct{ a }     ║
  └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘       ╚══════════════════╝
```

---

## IV. SENTENCE TYPES

### Atomic Sentence (Minimum Construction)
The minimum sentence has THREE elements, as the triangle is the polygon with the fewest sides:

```
  ┌─────────────────┐
  │  [S] ──r──→ [P] │
  └─────────────────┘
  Subject + Relation + Predicate
```

### Compound Sentence (Multiple Frames)

| Structure | Geometric form | Logical form |
|-----------|---------------|-----------------|
| Conjunction | Overlapping frames | A AND B |
| Disjunction | Adjacent frames | A OR B |
| Subordination | Nested frames | A BECAUSE B / A IN WHICH B |
| Sequence | Left-to-right frames | A THEN B |
| Conditional | Frame A inside Frame B | IF A THEN B |
| Contrast | Frames connected by a ∠180° line | A BUT B (opposition) |

### Recursive Sentence (Self-Embedding)

Through the `embed` operation, any sentence can become an entity inside another sentence:

```
  ┌──────────────────────────────┐
  │  ○{┌────────┐} ──→ △         │
  │    │• ──→ • │                │
  │    └────────┘                │
  └──────────────────────────────┘
```

Recursion depth has no bound in the algebra. On a page, legibility falls with each nesting level
(self-similarity at decreasing scales), so the drawing's resolution sets a practical depth.

---

## V. WELL-FORMEDNESS RULES

### A sentence is WELL-FORMED if and only if:

1. **Every relation connects exactly two entities** (Axiom 1)
2. **Every enclosure has a closed boundary** (Jordan Curve Theorem)
3. **Every assertion is contained in a sentence frame** (completeness)
4. **Operations respect sort constraints:**
   - predicate takes (e, r, e), not (r, e, r)
   - negate takes (a), not (e) or (r)
   - embed takes (a) → e: an assertion becomes an entity
   - abstract takes (e) → m: an entity becomes a modifier
5. **No free-floating relations:** every line has endpoints
6. **No open enclosures:** every boundary is closed

### A sentence is ILL-FORMED if:

```
INVALID:  ──→        (relation with no entities: free-floating line)
INVALID:  • ∠ •      (an angle joins two RELATIONS, not two entities)
INVALID:  ┌──── •    (open enclosure: boundary not closed)
INVALID:  negate(•)  (negation of an entity: sort mismatch; negate takes an assertion)
```

Each of these is still a construction in the space; it is the Σ_UL reading that asks for the
missing piece.

---

## VI. TRANSFORMATION RULES (How Sentences Are Modified)

### Isometries

These change the form and keep every distance and angle:

| Transformation | Effect |
|---------------|--------|
| Translation | Move the entire construction |
| Rotation | Turn the entire construction |
| Reflection | Mirror the entire construction (the converse: a role swap, written with predicate + invert) |

### Similarities

These change magnitude and keep the structure:

| Transformation | Effect |
|---------------|--------|
| Scale up | Enlarge the construction |
| Scale down | Shrink the construction |

### Projections

These change the level of description:

| Transformation | Effect |
|---------------|--------|
| Projection (collapse a dimension) | Remove a dimension: a coarser description |
| Section (intersect with a plane) | Fix a dimension: a finer description |

---

## VII. PARSING ALGORITHM

To read a UL construction:

```
PARSE(construction):
  1. IDENTIFY FRAMES: Find all sentence-frame boundaries (outermost first)
  2. FOR EACH frame, outside → inside:
     a. IDENTIFY ENCLOSURES within the frame (entities)
     b. IDENTIFY CONNECTIONS between enclosures (relations)
     c. READ ANGLES on connections (modifiers)
     d. READ CURVES AND WAVES (relations that turn)
     e. IDENTIFY TRANSFORMATIONS applied to base symbols
     f. READ NESTING (recursive sub-constructions)
  3. COMPOSE: Build the expression bottom-up from atomic to compound
  4. RETURN: The Σ_UL expression
```

**Reading order:** structural (enclosures → connections → details), not linear (left-to-right).

This is how a geometric diagram is read: from the largest features to the smallest details.

---

## VIII. OPERATION REFERENCE TABLE

| Operation | Signature | Geometric Act | Sort Flow |
|-----------|-----------|--------------|-----------|
| predicate | e × r × e → a | Place entities, connect by relation, enclose in frame | Entity + Relation → Assertion |
| modify_entity | m × e → e | Transform the entity's construction | Modifier + Entity → Entity |
| modify_relation | m × r → r | Transform the relation's construction | Modifier + Relation → Relation |
| negate | a → a | Flip frame boundary (solid ↔ dashed) | Assertion → Assertion |
| conjoin | a × a → a | Overlap sentence frames | Assertion² → Assertion |
| disjoin | a × a → a | Adjoin sentence frames | Assertion² → Assertion |
| embed | a → e | Shrink frame into enclosure | Assertion → Entity |
| abstract | e → m | Extract boundary properties | Entity → Modifier |
| compose | r × r → r | Concatenate directed connections | Relation² → Relation |
| invert | r → r | Reverse direction | Relation → Relation |
| quantify | m × e → a | Scale entity relative to GS | Modifier + Entity → Assertion |
| bind | e × a → a | Fill slot entity ○→● within frame | Entity + Assertion → Assertion |
| modify_assertion | m × a → a | Decorate frame boundary | Modifier + Assertion → Assertion |
| *necessary* (defined) | r × a → a | Bold-border frame + accessibility index | Relation + Assertion → Assertion |
| *possible* (defined) | r × a → a | Dashed-border frame + accessibility index | Relation + Assertion → Assertion |
| *counterfactual* (defined) | a × a → a | Dash-dot frame, antecedent + consequent | Assertion² → Assertion |

#### Force Parameter Convention

The **illocutionary force** φ ∈ {assert, query, direct, commit, express, declare} is a
frame-boundary decoration on assertions, orthogonal to content and to epistemic modification:

| Force | Frame decoration | Syntactic effect |
|-------|-----------------|-----------------|
| assert (default) | Solid border | Unchanged from base syntax |
| query | Gapped border (open side) | Frame has an open right side |
| direct | Arrow-out border (→) | Frame arrows point outward |
| commit | Arrow-in border (←) | Frame arrows point inward |
| express | Wavy border (~~~) | Frame uses wavy lines |
| declare | Bold double border (╔══╗) | Frame uses bold double lines |

See `grammar-book.md` §VI-C for ASCII diagrams.
