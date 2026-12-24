# UL-Core: Building Universal Language from Geometry

> **Everything here is built from the definitions of the six primitives (Point, Line, Angle, Curve,
> Wave and Enclosure, whose ideal is the Circle) and the relationships between them
> ([ONTOLOGY.md](../ONTOLOGY.md)). Nothing here draws on test-content.txt.**

---

## Deliverables

| # | Deliverable | File | What it holds |
|---|------------|------|---------------|
| — | Navigation Guide | [NAVIGATION.md](NAVIGATION.md) | Quick-start paths, cross-references between the documents, the two classification systems |
| — | Synthesis | [SYNTHESIS.md](SYNTHESIS.md) | How the five-stage pipeline works, what the system does now, 10 expansion paths, strategic priorities |
| 1 | Universal Symbology Map | [symbology/symbol-map.md](symbology/symbol-map.md) | The atomic marks and their geometric properties; cross-references; the G ≠ Σ_UL note |
| 2 | Universal Syntax Dictionary | [syntax/syntax-dictionary.md](syntax/syntax-dictionary.md) | Sorts and connection rules; cross-references; sort/symmetry note; G ≠ Σ_UL note |
| 3 | Universal Grammar Book | [grammar/grammar-book.md](grammar/grammar-book.md) | Valid constructions; cross-references; sort/symmetry note; worked examples for negation, causation and self-reference |
| 4 | Universal Language Thesaurus | [thesaurus/thesaurus.md](thesaurus/thesaurus.md) | Paths between related meanings; cross-references |
| 5 | Universal Lexicon | [lexicon/lexicon.md](lexicon/lexicon.md) | v2: canonical constructions, each with its reasoning from the definitions; cross-references; semantic index (§10.5) |
| 6 | Universal Writing System | [writing-system/writing-system.md](writing-system/writing-system.md) | v2, built bottom-up from the axiom "what can be drawn, counts" |
| 6b | Writer's Companion Guide | [writing-system/writers-companion.md](writing-system/writers-companion.md) | The practical pen-and-paper guide: meaning decomposition, handwriting conventions, 10 worked examples, compound statements, grammar bridge |

---

## Foundations

Every document in this directory builds only on:

| Foundation | What it provides |
|--------|-----------------|
| The six primitives | Point, Line, Angle, Curve, Wave, Enclosure (the Circle its ideal): the generating set of symbol features (ONTOLOGY: Symbol features) |
| Meaning | What the relationships between definitions produce: inside and outside, order, direction, what a turn or mirror leaves unchanged, ratio, how two features stand, number (ONTOLOGY: Meaning) |
| Σ_UL⁺ signature | Sorts (Entity, Relation, Modifier, Assertion) and composition operations |
| Euclidean Postulates | 5 axioms → 5 grammatical rules |
| Erlangen Program | Symmetry hierarchy → abstraction levels |
| Jordan Curve Theorem | A closed curve separates the plane into inside and outside → categorization |
| Free Algebra Universal Property | Atom maps extend uniquely → embedding theorem |

**Not used as sources here:** test-content.txt, mechanism-of-action.md, primer-analysis.md,
reverse-engineering.md, +3elúm, Bᵉ, vrîtha, kâlithos, and the experimental infrastructure built
around them.

---

## Design Philosophy

**Build the things the structure produces, and put them to work.** Where a built piece does not yet
do what was expected, the result stays as data with its numbers, and the piece is the next
construction.

These are not academic analyses. They are engineering specifications. A symbology you can read. A
syntax you can parse. A grammar you can compose with. A thesaurus you can navigate. A lexicon you can
look up. A writing system you can write in. A programming language you can compute with.

Universal Language is the structure: the symbols' definitions and the relationships between them.
The Universal Writing System renders that structure on a surface and reads it back (ONTOLOGY:
Universal Language, the Universal Writing System, UQPL). This directory is the engineering manual
for that rendering.

### The reference documents and the primitives they are laid out after

Each reference document is laid out after what one primitive's definition does:

| Primitive | Definition | Document | Concern |
|-----------|------------|----------|---------|
| **Point** (0D) | a location with no extent | Symbology | What the atomic marks are: Point identifies |
| **Line** (1D) | a straight run between two ends | Syntax | How marks connect: Line connects |
| **Angle** (hybrid) | two straight runs joined at one corner | Grammar | Rules governing valid constructions: Angle qualifies |
| **Curve** (1D in 2D) | a run turning smoothly one way | Thesaurus | Paths between related meanings: Curve navigates |
| **Wave** | a run whose smooth turning alternates side to side | — | No reference document is laid out after it yet |
| **Enclosure** (2D) | a run that closes on itself, separating inside from outside; the Circle is its ideal | Lexicon | Bounded canonical definitions: Enclosure bounds |

This pairing is how the documentation is arranged: a chosen setting of the documents, not something
the definitions produce.
