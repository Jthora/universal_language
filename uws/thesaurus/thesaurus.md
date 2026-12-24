# Universal Language Thesaurus

> A map of categories of constructions under geometric transformation.
> Two constructions are "synonyms" at a grain when a structure-preserving map of that grain relates them.
> This thesaurus is organized by the Erlangen hierarchy: the coarser the grain, the more constructions share a category.
>
> Frame: [the ontology](../../ONTOLOGY.md). Universal means the universe itself: anywhere the
> mathematics is the same, these categories hold and the same constructions are neighbours.

### How This Document Relates to Its Siblings

| If you need... | Consult | Why |
|----------------|---------|-----|
| What the primitives look like | **Symbology** (symbology/symbol-map.md) | Symbology defines the marks this thesaurus relates |
| Rules for valid combinations | **Syntax** (syntax-dictionary.md) | Syntax makes sure any neighbour you find is well-formed |
| Why transformations keep a category | **Grammar** (grammar-book.md §IV) | Grammar defines the Erlangen hierarchy that organizes this thesaurus |
| Records of distinguished constructions | **Lexicon** (lexicon/lexicon.md) | The Lexicon writes records; the Thesaurus maps the neighbours around them |
| Practical writing procedures | **Writer's Companion** (writing-system/writers-companion.md) | How to draw what the thesaurus helps you find |
| Compositional equivalence space | **Composition** (composition/composition-algebra.md) | Defines when two different compositions are the same at a grain |

---

## I. PRINCIPLE

In UL, **synonymy is mathematically defined.** Two constructions are synonyms at level L when a
transformation in that level's symmetry group relates them:

| Level | Group | Synonymy type | Same at this level |
|-------|-------|---------------|---------|
| **Euclidean** | E(n) | **Identical** | the same construction at another position or orientation |
| **Similarity** | Sim(n) | **Synonym** | the same structure at another scale |
| **Affine** | Aff(n) | **Paraphrase** | the same parallel structure with other proportions |
| **Projective** | PGL(n) | **Structural analog** | the same incidence structure from another perspective |
| **Topological** | Homeo | **Translation** | the same topological type, in any form |

The grains of sameness in [the ontology](../../ONTOLOGY.md) are a ladder of the same kind, and a
computed key carries them as blocks: the key's mirror block holds the Euclidean rung (with position
on the page a chosen setting), its scale block the similarity rung, and its structure and
connectivity blocks record which features there are and what touches what. Two keys that share a
prefix meet at the grain where the prefix ends.

---

## II. THE POINT FAMILY

### Core: •

| Construction | Level | Relation to core |
|-------------|-------|------------------|
| • | — | Identity |
| •⁺ (scaled up) | Similarity | Synonym |
| •⁻ (scaled down) | Similarity | Synonym |
| •₁ (placed) | Euclidean | Identical (moved) |
| •̄ (reflected) | Euclidean | Identical (reflected): every mirror leaves a point unchanged; negation acts on assertions, not entities |
| Ø (the empty surface) | — | **Antonym** |

### Extended Point Family

| # | Construction | Neighbours at the similarity grain |
|---|-------------|---------------------------|
| II.1 | • | •⁺, •⁻ |
| II.2 | •═• | ≅, ∠0° |
| II.3 | •──• | •···•, •╌╌• (at a distance) |
| II.4 | •,•,•,... | ••• (translated copies) |
| II.5 | •₁ (its own position) | none at this grain: its position sets it apart |

### Antonym Pairs

| # | Construction | Antonym | How one reaches the other |
|---|-------------|-------------|---------|
| II.6 | • | Ø | removal |
| II.7 | • | •,•,•,... | one copy against many |
| II.8 | •_center | •_periphery | the centre of the disc against its edge |
| II.9 | •₁ | ○ | an indexed point against the Circle |

---

## III. THE LINE FAMILY

### Core: ─

| Construction | Level | Relation to core |
|-------------|-------|------------------|
| ─ | — | Identity |
| → | Euclidean | Directed variant |
| ← | Euclidean | Inverse |
| ↔ | Euclidean | Both ends marked |
| ═ | Similarity | Doubled |
| ╌╌ | Similarity | Broken |
| ━ | Similarity | Bold |

### Categories at the Similarity Level

| # | Members | What they share |
|-------|---------|---------------|
| III.1 | →, ══→, →→ | one marked end, pointing away from the first entity |
| III.2 | ←, ←══, ←← | one marked end, pointing back toward the first entity |
| III.3 | ─, ═, ━ | no marked end |
| III.4 | ╌╌, ···, - - - | a broken run |

### Antonym Pairs

| # | Construction | Antonym |
|----------|-------------|-------------|
| III.5 | → | ← |
| III.6 | ─ | • • (a gap) |
| III.7 | ═ | ╌╌ |
| III.8 | ━ | ╌╌ |
| III.9 | → | →•→ (mediated) |

---

## IV. THE ANGLE FAMILY

### Landmark Angles

| Angle | Neighbours (nearby angles) | Antonym |
|-------|-------------------------|---------|
| **0°** | ~5° | 180° |
| **60°** | 55°–65° | 120°? or 180° |
| **90°** | 85°–95° | 0° |
| **120°** | 115°–125° | 60° |
| **180°** | 175°–180° | 0° |
| **360°** | 355°–360° | 0° (at the origin, no turn travelled) |

### The Continuous Opening

Between the landmarks, the opening is one continuous gradient, like a colour wheel:

```
0°────────60°──────90°──────120°──────180°──────270°──────360°
 ↑                                                           ↑
 └─────────── one direction (0° = 360°) ─────────────────────┘
```

0° and 360° give the same direction; as turns travelled they differ by one winding (Lexicon
§3.1.4).

### Ranges of the Opening

The thesaurus divides the opening into ranges around the landmarks. The ranges are a chosen
stepping of the continuous opening; a finer stepping gives more ranges.

| # | Angular range | Landmark inside it |
|---------------|--------------|---------------------|
| IV.1 | 0°–15° | 0° |
| IV.2 | 15°–45° | |
| IV.3 | 45°–75° | 60° |
| IV.4 | 75°–85° | |
| IV.5 | 85°–95° | 90° |
| IV.6 | 95°–135° | 120° |
| IV.7 | 135°–165° | |
| IV.8 | 165°–180° | 180° |

---

## V. THE CURVE AND WAVE FAMILY

### Core Runs

| # | Construction | Neighbours | Antonym |
|---------|-------|----------|---------|
| V.1 | ◠ (generic arc) | ◠⁺, ◠⁻ (scaled up, scaled down) | ─ (straight, no turning) |
| V.2 | ○ (circle) | ~~ (a periodic wave) | → (a straight directed run) |
| V.3 | 𝒮 (outward spiral) | ⌒⁺ (an expanding arc) | 𝒮⁻¹ (inward spiral) |
| V.4 | 𝒮⁻¹ (inward spiral) | ◠↓ (a curve turning downward) | 𝒮 |
| V.5 | ~ (sine wave) | ○ (circle), ◠◠◠ (repeated arcs) | ─ (constant) |
| V.6 | ⧖ (helix) | 𝒮→ (spiral + direction) | ○ (a cycle without advance) |

### Antonym Pairs

| # | Construction | Antonym |
|---------|--------|---------|
| V.7 | 𝒮 | 𝒮⁻¹ |
| V.8 | ◠ | ─ |
| V.9 | ⧖ | ○ |
| V.10 | κ↑ (increasing curvature) | κ↓ |
| V.11 | Ø → • | • → Ø |

### Categories at the Topological Level

At the topological level, runs are classified by their **fundamental group**:

| # | π₁ | Topological type | Members |
|----|----|-----------------|---------------|
| V.12 | {e} | Simply connected (an arc) | ◠, ⌒, any open run; the drawn wave ~ is an arc too |
| V.13 | ℤ | One loop | ○, any single closed run; the phase of a periodic wave returns each period, so the phase lives on a circle |
| V.14 | ℤ×ℤ | Two commuting loops: the torus | the phase space of two coupled periodic motions; a Lissajous figure is a run on that torus drawn onto the plane |
| V.15 | F₂ (free) | Figure-eight | a run that crosses itself once and closes |

---

## VI. THE ENCLOSURE FAMILY

### Enclosure Shapes by Symmetry

| Enclosure | Symmetry | Neighbours at the coarser grain |
|-----------|----------|----------------------|
| △ | D₃ | any 3-sided enclosure |
| □ | D₄ | any 4-sided regular enclosure |
| ⬠ | D₅ | any 5-sided regular enclosure |
| ⬡ | D₆ | any 6-sided regular enclosure |
| ○ | O(2) | any smooth closed curve |

The keys of △, □ and ○ share the connectivity block `1.24-CP9C7K` (one closed run): at the
connectivity grain they are one category.

### Antonym Pairs

| # | Construction | Antonym |
|---------|-------------|---------|
| VI.1 | ○{•,•,•,...} (many inside a Circle) | △{•} (one inside a triangle) |
| VI.2 | □{...} with an unbroken boundary | ╌╌╌{...} with a broken boundary |
| VI.3 | ○ | △ |
| VI.4 | an enclosure with a gap in its boundary | an enclosure with a complete boundary |
| VI.5 | a region with no holes (genus 0) | a region with two or more holes |
| VI.6 | an enclosure with a dense interior | an enclosure with a vacant interior |

---

## VII. CROSS-CATEGORY THESAURUS

> The first construction in each row is an anchor for its neighbours. The Lexicon writes records for
> the constructions the definitions single out (Lexicon §8.3 points here). The neighbour columns and
> the level of each are this thesaurus's own map.

### Compound Constructions and Their Neighbours

| # | Anchor | Neighbour 1 | Neighbour 2 | Level |
|---------|---------------------|-----------|-----------|-------|
| VII.1 | ○{•} | ○{•⁺} | ○̄{Ø}̄ (double negation of emptiness) | Topological |
| VII.2 | ○{○{•}─∠60°─○} | □{•↔○} | ○{•═○} | Affine |
| VII.3 | ◠ within □ | □{◠} | □{𝒮⁻} | Similarity |
| VII.4 | •↑ (unbounded ray) | •↑↑ | •⁺↑ | Similarity |
| VII.5 | □{•} | △{•} | ○small{•} | Affine |
| VII.6 | •══→→• | •━→• | •→→• | Similarity |
| VII.7 | ⧖ | ◠→ | 𝒮→ | Topological |
| VII.8 | □{•,•,•,•} | ○{•,•,•,•} | a grid of • | Affine |

Where the generator builds the anchors, the keys say at which grain two constructions meet. □{•},
△{•} and ○{•} (rows VII.1 and VII.5) share the connectivity block `1.24-T2NX65` (a closed run with a
point inside it) and part at the structure block, where the shape of the run is written (Lexicon
§4.1).

### Further Compound Constructions

| # | Anchor | Neighbour at the similarity grain | Neighbours at the topological grain |
|---------|---------|----------------------|----------------------|
| VII.9 | ○{•≅•} | ○{•═•} | any region without holes holding two identified points |
| VII.10 | •←══□ | •←━□ | any run directed from an enclosure to a point |
| VII.11 | ⬠{𝒮}⁺ | ⬠{◠↑}⁺ | any pentagon holding a run that turns outward |
| VII.12 | ⬠{𝒮⁻¹} | ⬠{◠↓} | any pentagon holding a run that turns inward |
| VII.13 | •══∠180°══• | •━∠180°━• | any two points joined by a doubled or bold run at 180° |
| VII.14 | ○{?} (rotated 180°) | ○{◠◠?} | any Circle holding a half-turned construction |
| VII.15 | △∠60°△∠60°△ | ⬡{∠60°,∠60°,...} | any construction whose angles are all 60° |

---

## VII-B. ASSERTION-LEVEL PATHWAYS

### Epistemic Stance (modify_assertion Modifier Families)

The `modify_assertion` operation decorates the frame boundary of an assertion. Different boundary
styles carry different epistemic stances toward the assertion's truth.

| Modifier | Frame style | Antonymous stance |
|----------|------------|-------------------|
| **Evidential** | Dotted (···) | Emphatic |
| **Emphatic** | Double (═══) | Hedged |
| **Hedged** | Wavy (~~~) | Emphatic |

**Epistemic gradient:** Emphatic → Default → Hedged → Evidential
```
═══ ──────── ─── ────────── ~~~ ────────── ···
double       solid          wavy           dotted
```

### Variable Binding Pathways

The `bind` operation (○_x → ●_x) establishes co-reference: every instance of the same variable
refers to the same entity.

| Construction | What it produces |
|----------------|----------------------|
| bind(x, a) with several ●_x | co-reference |
| bind(x, quantify(m_∀, e_x)) | universal scope |
| bind(x, quantify(m_∃, e_x)) | existential scope |
| outer-bind(x, inner-bind(y, ...)) | nested scope: ∀x ∃y |

### Graduated Quantification Spectrum

The graduated `quantify` operation (p ∈ [0,1]) gives quantificational force as a continuous
spectrum:

| Fill proportion (p) | Quantifier |
|---------------------|-----------|
| **p = 1.0** | Universal (∀) |
| **p ≈ 0.8** | Most |
| **p ≈ 0.5** | About half |
| **p ≈ 0.3** | Some, few |
| **p → 0⁺** | Existential (∃) |
| **p = 0** | None (¬∃) |

### Modal Pathways

The defined modal operators (Syntax §3.14) open pathways between assertions and their modal
counterparts. Modality is quantification over possible worlds through accessibility relations.

| Modal operator | UL construction |
|---------|----------------|
| **Necessity** (alethic) | necessary(r_alethic, a) |
| **Possibility** (alethic) | possible(r_alethic, a) |
| **Knowledge** (epistemic) | necessary(r_K_α, a) |
| **Belief** (epistemic) | possible(r_K_α, a) |
| **Obligation** (deontic) | necessary(r_O, a) |
| **Permission** (deontic) | possible(r_O, a) |
| **Ability** | possible(r_ability_α, a) |
| **Counterfactual** | counterfactual(a, b) |

#### Modal Negation Spectrum

| Operator | Formal |
|-----------|--------|
| **Impossible** | negate(possible(r, a)) = necessary(r, negate(a)) |
| **Not necessary** | negate(necessary(r, a)) = possible(r, negate(a)) |
| **Forbidden** | necessary(r_O, negate(a)) |
| **Contingent** | possible(r, a) ∧ possible(r, negate(a)) |

---

## VIII. TRANSFORMATION THESAURUS

The geometric transformations and operations that lead from a construction X to its neighbours:

| # | Apply | What it gives on X |
|---------|--------|---------|
| VIII.1 | Reflect (∠180°) | X's antonym: the maximal inversion |
| VIII.2 | Scale up | X at a larger ratio |
| VIII.3 | Scale down | X at a smaller ratio |
| VIII.4 | abstract(X) | X's outline as a modifier |
| VIII.5 | embed(predicate(•, →, X)) | X inside an assertion, taken as an entity |
| VIII.6 | Translate leftward | X earlier along the reading axis |
| VIII.7 | Translate rightward | X later along the reading axis |
| VIII.8 | Rotate by θ | X turned |
| VIII.9 | Project (collapse a dimension) | a coarser description of X |
| VIII.10 | Section (intersect with a plane) | a finer description of X |
| VIII.11 | Rotate 180° | X half-turned |
| VIII.12 | Translation copies | X repeated |
| VIII.13 | Dashed lines / possible(r, X) | X under ◇ |
| VIII.14 | Bold lines / necessary(r, X) | X under □ |
| VIII.15 | counterfactual(X, Y) | Y in the closest worlds where X holds |
| VIII.16 | necessary(r_K_α, X) | X under α's epistemic □ |
| VIII.17 | necessary(r_O, X) | X under the deontic □ |
| VIII.18 | compose with predicate | X as one step of a composed relation |
| VIII.19 | invert(X) | X with its direction reversed |
| VIII.20 | modify_assertion(m_evidential, X) | X in a dotted frame |
| VIII.21 | modify_assertion(m_emphatic, X) | X in a double frame |
| VIII.22 | modify_assertion(m_hedged, X) | X in a wavy frame |
| VIII.23 | bind(x, quantify(m_∀, e_x, ...)) | X under ∀ |
| VIII.24 | Set φ = query | X with force query |
| VIII.25 | Set φ = direct | X with force direct |
| VIII.26 | Set φ = commit | X with force commit |
| VIII.27 | Set φ = express | X with force express |
| VIII.28 | Set φ = declare | X with force declare |

#### Illocutionary Force Spectrum

| Force (φ) |
|-----------|
| assert (default) |
| query |
| direct |
| commit |
| express |
| declare |

#### Force Negation and Content Negation

| Operation | Formal | What changes |
|-----------|--------|---------|
| **Content negation** | `negate(a[φ]) = a'[φ]` | the content flips; the force stays |
| **Force taken back** | `modify_assertion(m_retracted, a[φ])` | the force is set aside; the content stays |

#### Pragmatic Inference Pathways

Conventional inference patterns joining surface meaning to intended meaning:

| Surface force | → Intended force | Pattern |
|--------------|-----------------|---------|
| query (ability) | direct (request) | CI-1: φ_query(◇_ability(a)) ⟹ φ_direct(a) |
| query (desire) | commit (offer) | CI-2: φ_query(desire(a)) ⟹ φ_commit(a) |
| query (existence) | direct (request) | CI-3: rhetorical query ⟹ directive |

**Scalar implicature pathways** (the weaker term implies the negation of the stronger):
- ∃ ⟹ ¬∀ (SI-1: quantifier scale)
- a ∨ b ⟹ ¬(a ∧ b) (SI-2: disjunction exclusivity)
- ◇a ⟹ ¬□a (SI-3: modal scale)

**Ironic readings:** an ironic utterance has a construction of its own: the epistemic state differs
from the asserted content. Telling which construction a speaker means takes reasoning that is not
compositional; that is the next construction for these inference rules.

---

## IX. NAVIGATING THE THESAURUS

### By Geometric Operation

To find a neighbour, apply a structure-preserving transformation:
- **Same construction, another scale:** Scale (Similarity group)
- **Same structure, other proportions:** Affine transformation
- **Same topological type, any form:** Homeomorphism (topological equivalence)

### By Proximity

Close constructions share more geometric structure:
- **Nearest neighbours** share everything except position (Euclidean synonyms)
- **Close neighbours** share angles and ratios (Similarity synonyms)
- **Structural neighbours** share parallel structure (Affine synonyms)
- **Deep neighbours** share incidence (Projective synonyms)
- **Topological neighbours** share topology (Topological synonyms)

With computed keys, proximity is read off the blocks: the longer the prefix two keys share, the
finer the grain at which their constructions meet.

### By Antonym Search

Every construction's antonym is reached by the transformation that inverts it most:
- **For angles:** add 180° (opposite direction)
- **For directions:** reverse (invert)
- **For scales:** reciprocal (large → small)
- **For enclosures:** interior ↔ exterior (complement)
- **For curves:** reverse the curvature (outward spiral → inward spiral)

---

## X. INDEX: CONSTRUCTIONS BY FUNDAMENTAL GROUP

The coarsest classification here. Constructions with the same fundamental group are one category at
the topological rung. A connected drawing made of runs has a free fundamental group whose rank is
the number of bounded regions it encloses.

### Simply Connected (π₁ = {e})
•, ─, ∠, ◠, ~ and every open run; every filled region without holes.

### One Loop (π₁ = ℤ)
○ and every single closed run; a region with one hole.

### Two Commuting Loops (π₁ = ℤ × ℤ)
The torus: a surface, reached by the higher-dimensional constructions (SYNTHESIS Path 3).

### Free Group (π₁ = F₂)
The figure-eight; a region with two holes; any connected drawing of runs enclosing two bounded
regions.

### Higher Free Groups (π₁ = F_k)
Connected drawings of runs enclosing k bounded regions: networks of crossing and touching runs,
whose groups grow with the number of regions they separate.
