# Navigation Guide — Universal Writing System

> How to find what you need across the reference documents and the Writing System.

These documents describe the working notation implemented in `ul-forge/`, read in the frame of
[ONTOLOGY.md](../ONTOLOGY.md): every symbol is a construction of symbol features, and its meaning is
what the relationships between definitions produce. The combinatorial map that the implementation
computes is in `ul-forge/crates/ul-core/src/map.rs` (notes `054` and `055`); **Module S of
`curriculum/` re-grounds this material in that map**, the next construction for these documents.
Where a document attaches a word to a construction, the word is the notation's own choice, and the
meaning comes from the definitions.

---

## The Reference Documents at a Glance

| Document | Concern | Read this when... |
|----------|---------|-------------------|
| [Symbology](symbology/symbol-map.md) | What the atomic marks ARE | You need the atomic marks and their geometric properties |
| [Syntax](syntax/syntax-dictionary.md) | How marks CONNECT | You need to know whether a construction is well formed, or how to parse one |
| [Grammar](grammar/grammar-book.md) | Rules governing CONSTRUCTIONS | You want to see *why* meanings emerge from geometry |
| [Thesaurus](thesaurus/thesaurus.md) | Paths between RELATED meanings | You're looking for synonyms, antonyms, or related concepts |
| [Lexicon](lexicon/lexicon.md) | BOUNDED canonical DEFINITIONS | You need the canonical construction for a UL concept |

Each document is laid out after one primitive's definition; the pairing is in [README.md](README.md).

Additionally:
- [Writing System](writing-system/writing-system.md) — The full specification (reading, writing, digital encoding)
- [Writer's Companion](writing-system/writers-companion.md) — The **practical pen-and-paper guide** (start here if you want to write)
- [Composition](composition/composition-algebra.md) — The **visual composition algebra** (how symbols combine into complex constructions, layers, rendering)
- [Synthesis](SYNTHESIS.md) — How the five-stage pipeline works, what the system does now and its next constructions, 10 expansion paths

---

## Quick-Start Paths

### "I want to WRITE a concept in UL"

```
1. Writer's Companion §2 — Decompose your thought into sorts (Entity, Relation, Modifier, Assertion)
2. Writer's Companion §5 — Select operations using the decision tree
3. Lexicon — Search for your concept (if it's canonical, use the listed construction)
4.   If not found → Thesaurus §VII — Find related concepts and navigate from there
5.   If building from scratch → Grammar §VII — Follow the word-formation procedure
6. Writer's Companion §3–4 — Apply handwriting and enclosure conventions
7. Writer's Companion §7 — Read it back with the 5-pass reading procedure
```

### "I want to READ / PARSE something written in UL"

```
1. Writer's Companion §1, Step 4 — The 5-pass reading procedure
   (Or: Syntax §VII — The parsing algorithm)
2. Pass 1: Identify enclosures (frames and other closed runs)
3. Pass 2: Identify connections (runs between entities: lines, curves, waves)
4. Pass 3: Read angles (the opening between two runs)
5. Pass 4: Identify points (entities and their positions)
6. Pass 5: Read curvature: turning one way (Curve) or alternating side to side (Wave)
   (is this a process or a static relationship?)
7. Lexicon — Look up any recognized constructions
```

### "I want to understand WHY a symbol means what it means"

```
1. ONTOLOGY.md, Meaning — what the relationships between definitions produce
2. Symbology §II — What are the atomic symbols and their geometric properties?
3. Grammar §II — How do symmetry groups determine parts of speech?
4. Grammar §IV — How does the Erlangen hierarchy create layers of meaning?
```

### "I want to find SYNONYMS or related concepts"

```
1. Thesaurus §II–VI — Look up your concept in its meaning family (one section per family)
2. Thesaurus §VII — Cross-category and abstract concepts
3. Thesaurus §VIII — Apply a transformation to navigate to related meanings
4. Grammar §IV — Understand which Erlangen level your synonymy operates at
```

### "I don't know if my construction is well formed"

```
1. Syntax §V — Well-formedness rules (6 rules to check)
2. Syntax §IV — Is it an atomic, compound, or recursive sentence?
3. Writer's Companion §7 — Diagnostic table for common problems
4. Writer's Companion §10 — Common mistakes and fixes
```

### "I want to COMPOSE complex multi-level constructions"

```
1. Composition §I — The spatial relationships between parts (containment, intersection, adjacency, separation, connection)
2. Composition §II — Composition depth layers (how deep can you go?)
3. Composition §III — Composition parameters (scale, orientation, z-order, alignment)
4. Composition §VI — Three methods: deepening, broadening, blending
5. Composition §IX — Multi-part patterns (ternary, radial, fractal, tabular)
```

### "I want to build a RENDERER or NL→UWS TRANSLATOR"

```
1. Composition §X — Rendering system architecture (3 components)
2. Composition §XI — NL→UWS translation pipeline (7 steps)
3. writing-system.md §8 — JSON structural encoding and CSF serialization
4. Composition §V — The formal composition algebra (GCA)
```

---

## Two Classification Systems (They're Complementary)

A common source of confusion: **Syntax** and **Grammar** classify the same objects differently.

| System | Basis | Categories | Used by |
|--------|-------|-----------|---------|
| **Sort classification** | Σ_UL algebraic signature | Entity (e), Relation (r), Modifier (m), Assertion (a) | Syntax |
| **Symmetry classification** | Erlangen Program (Klein): what turns and mirrors leave unchanged | Symmetry classes, which Grammar reads as Noun, Verb, Adjective, Determiner, Proper Noun | Grammar |

These are **not** competing systems. They classify **different aspects** of the same symbol:

- A symbol like → is a run whose two ends differ: it has **low rotational symmetry**, and that gives
  it a direction (ONTOLOGY: Meaning). Grammar reads it as a **Verb**.
- The same symbol → has sort **Relation (r)**: Syntax says it takes two Entities and produces an
  Assertion via `predicate(e, r, e) → a`.

**Symmetry** tells you how the symbol behaves *linguistically*.
**Sort** tells you what algebraic *operations* apply to it.

The symmetry classification is the ontology's own: what a turn or mirror leaves unchanged decides
which changes can carry information on a symbol.

---

## Canonical and Illustrative Constructions

Constructions in the reference documents are of three kinds:

| Kind | What it is | Where to find | Example |
|------|-----------|---------------|---------|
| **Forced by the definitions** | The one construction for this role | Lexicon §1–6 | A Point for the Entity sort: the only feature with no extent |
| **Extremal** | The minimal or extremal construction | Lexicon §1–6 | 90° for independence: the one angle at which one run's projection on the other is zero |
| **Illustrative** | A valid construction, one choice among many | Symbology §V, Grammar §VII, Thesaurus §VII | ○{•≅•}, an illustrative composition |

**Rule of thumb:** if it is in the Lexicon with its reasoning from the definitions, it is the
canonical construction. If it appears in Symbology §V, Grammar §VII worked examples, or Thesaurus
§VII, treat it as illustrative: a valid construction, not THE construction.

---

## The G ≠ Σ_UL Boundary

A subtle but important distinction you'll encounter:

- **G** = the geometric algebra: all geometric constructions in the plane (the space, in the
  ontology's terms)
- **Σ_UL⁺** = the algebraic signature of sorts and composition operations

Most geometric features map cleanly to Σ_UL terms. But some geometric properties, particularly
**enclosure boundary shapes** (triangle vs. hexagon), are geometric-only features that enter Σ_UL
indirectly through the modifier sort (via `abstract(e) → m`).

When writing, this means:
- The *existence* of an enclosure is algebraic (Σ_UL sort: Entity)
- The *shape* of an enclosure boundary is geometric data (G only)
- The shape can be *referenced* in Σ_UL terms via `abstract()`, turning the entity's shape into a
  modifier

For the full explanation, see Lexicon §0.8.

---

## Prescribed Learning Path (Day 1–9)

For a structured progression from zero to fluent UL composition, follow this 9-day curriculum. Each
day builds on the previous.

| Day | Focus | Read | Practice |
|-----|-------|------|----------|
| **2** | Symbology — atomic marks | Symbology §I–IV | Draw each atomic symbol of Symbology §II |
| **3** | Syntax — connection rules | Syntax §I–III | Trace 3 connection patterns |
| **4** | Grammar — valid formations | Grammar §I–IV | Classify sorts + parts of speech |
| **5** | First writing | Writer's Companion Ex 1–3 | Write your own simple construction |
| **6** | Compound constructions | Writer's Companion Ex 4–10 | Conjunction, negation, embedding |
| **7** | Meaning navigation | Thesaurus §I–VI | Find 3 synonymy paths |
| **8** | Advanced operations | Writer's Companion Ex 11–19 | Bind, modal, performative, pragmatic |
| **9** | Capstone | All materials | Compose a novel complex sentence |

**Full curriculum with daily exercises:** `docs/learning/curriculum.md`
**Practice exercises with answer key:** `docs/learning/exercises.md`

---

## Document Dependency Map

```
                  ┌───────────────────────────────────────┐
                  │  definitions of the symbol features   │
                  │             (ONTOLOGY.md)             │
                  └──────────────┬────────────────────────┘
                                 │
         ┌───────────┬───────────┼───────────┬────────────┐
         ▼           ▼           ▼           ▼            ▼
   ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐
   │SYMBOLOGY │ │  SYNTAX  │ │ GRAMMAR  │ │THESAURUS │ │ LEXICON  │
   │What marks│ │How they  │ │Why they  │ │How they  │ │Canonical │
   │are       │ │combine   │ │mean      │ │relate    │ │entries   │
   └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘
        │             │           │             │            │
        └──────┬──────┴─────┬─────┴──────┬──────┴────────────┘
               │            │            │
               ▼            ▼            ▼
   ┌──────────────────┐ ┌──────────────────┐
   │  COMPOSITION     │ │ WRITING SYSTEM   │
   │  (visual algebra,│ │ + WRITER'S       │
   │   layers,        │ │   COMPANION      │
   │   rendering)     │ │ (practical use)  │
   └──────────────────┘ └──────────────────┘

```

The five reference documents build on the definitions and are peers: none depends on another.
Composition extends the system with the visual composition algebra and rendering pipeline. The
Writing System and Writer's Companion bring everything together into practical procedures.
