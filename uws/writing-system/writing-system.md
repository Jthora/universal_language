# Universal Writing System

> **"What can be drawn, counts in Universal Symbology. And thus all drawn symbols, no matter how chaotic or complex or ordered or simple are part of the Universal Writing System. But if that's true, how can we read it? How do we interpret it? That is the challenge."**
> — Jordan Traña
>
> Frame: [the ontology](../../ONTOLOGY.md). The Universal Writing System is the structure of
> Universal Language rendered on a surface and read back off it; sound and touch would be other
> renderings of the same structure. Universal means the universe itself: anywhere the mathematics
> is the same, a drawing reads the same way.

### Settings

Settings the definitions do not produce, chosen once for this document:

- **Angular reference** in the symbol disc: 0° at the right, measured clockwise, so the top is 270°
  (§6.3).
- **Inside on a closed surface:** on a sphere, which of the two regions a closed run bounds is the
  inside (§6.2).
- **Z-order** in handwriting: drawing order, the last stroke on top.

---

## 0. THE PROBLEM THIS DOCUMENT SOLVES

A notation built on a fixed list of shapes asks its reader to learn the list; once the list is
learned, reading follows.

Universal Language starts from the other end. **Every mark on a surface is a symbol**, because
every construction is in the space. A loose scribble. A perfect circle. A field of poured drips and
splashes. A plan of straight runs at right angles. A branching crack. A scatter of points. A grid of
filled squares. A single dot.

If every mark is a symbol, how is reading possible?

This document answers that question with an **interpretation procedure**, not a restriction on what
can be drawn: given ANY mark on a surface, decompose it into the six primitives, identify its Σ_UL
structure, and read what its relationships produce.

The writing system is not a set of symbols to memorize. It is a **method of reading geometry.**

---

## 1. THE FOUNDATIONAL AXIOM

**Axiom (Totality of Drawing):** Every geometric construction — every mark, stroke, dot, scribble,
curve, line, shape, or figure that can be rendered on a 2D surface — is a valid expression in
Universal Language.

**Corollary:** There is no "misspelling" in UL. Every symbol is valid. The set of valid UL texts is
the set of all subsets of the plane.

**Consequence:** The difficulty is not writing. Anyone who can hold a pen already writes UL. The
work is **reading**: drawing the structure out of a drawing.

---

## 2. WHY READING IS POSSIBLE (The Decomposition)

If every drawing is a symbol, reading has a footing in plane geometry:

> **Decomposition (informal):** Every mark on a 2D surface is built from instances of the six
> primitives: points, lines, angles, curves, waves and enclosures.

This is the ontology's construction principle read in reverse. Every symbol is features plus
settings plus relationships, so every drawing can be read back into them. Standard results of
differential topology in ℝ² give the pieces of any subset of ℝ²:
- **Points**: where marks begin, end, intersect, or stand alone (0D features)
- **Lines**: straight connections between points (1D features, zero curvature)
- **Angles**: where two lines or curves meet at a vertex (a relationship between 1D features)
- **Curves**: continuous paths turning one way (1D features, curvature of one sign)
- **Waves**: continuous paths whose turning alternates side to side (1D features, curvature
  changing sign)
- **Enclosures**: closed boundaries that partition the plane into inside and outside (2D features,
  via the Jordan Curve Theorem)

This decomposition is what makes reading possible. A drawing does not need to be recognized as
anything: it is decomposed into primitives and its *structure* is read. A drawing that the
generator cannot yet rebuild marks the next construction to add.

### What This Means in Practice

| You draw... | Decomposition | What it produces |
|---|---|---|
| A single dot | 1 point | a location |
| A straight stroke | 2 points + 1 line | contact between two locations; a length |
| Two strokes meeting | 2 lines + 1 angle + 3 points | an opening between two runs |
| A bent stroke | 2 points + 1 curve (with a curvature profile) | turning spread along a run |
| A wavy line | 2 points + 1 wave | turning that alternates side to side; repetition |
| A closed shape | N points + N lines or curves + 1 enclosure | inside and outside: two regions |
| A random scribble | Many points + many curves + possibly self-intersecting enclosures + many angles | many regions, crossings and turnings at once: every feature active |

---

## 3. THE READING PROCEDURE

### 3.1 Overview

Reading a UL text is geometric analysis. Given any drawing, the reader makes five passes, each
drawing out a different kind of feature:

```
READING PROCEDURE:

  Given: Any mark(s) on a 2D surface.

  PASS 1 — ENCLOSURES: Identify all closed boundaries.
           For each closure: what is inside? What is outside?
           (Jordan Curve Theorem: every simple closed curve partitions the plane.)

  PASS 2 — CONNECTIONS: Identify all paths between regions.
           For each path: what does it connect? Is it directed (arrow)?
           Is it straight (line), turning one way (curve), or alternating (wave)?

  PASS 3 — ANGLES: Where connections meet, measure the angle.
           The angle is the opening between the two runs.

  PASS 4 — POINTS: Identify isolated marks, endpoints, intersections.
           These are the ENTITIES.

  PASS 5 — CURVATURE: For non-straight connections, analyze the curvature.
           Constant curvature: a steady rate of turning. Changing curvature: a varying rate.
           The sign of the curvature: which side the run turns to; a sign that alternates: a wave.
```

### 3.2 Why This Order

The order is **coarse-to-fine**: the largest structural features first, the finest details last:

1. **Enclosures first**, because they define boundaries, the most global structural feature. An
   enclosure places everything inside it.
2. **Connections second**, because they relate the regions found in Pass 1.
3. **Angles third**, because they set the openings between the connections found in Pass 2.
4. **Points fourth**, because they are the atomic entities: the things being connected and
   enclosed.
5. **Curvature last**, because it is the most detailed feature: the continuous variation along the
   paths found in Pass 2.

This maps to the Σ_UL sorts in reverse constructive order:
- Pass 1 finds **Assertions** (a): bounded complete statements
- Pass 2 finds **Relations** (r): connections between entities
- Pass 3 finds **Modifiers** (m): the angles of those relations
- Pass 4 finds **Entities** (e)
- Pass 5 refines Relations with continuous variation (curves and waves against lines)

### 3.3 Worked Example: Reading a Drawing of Three Closed Runs

```
Drawing:
         /\
        /  \
       /    \
      /______\
      |  __  |
      | |  | |
      | |__| |
      |______|

Decomposition:

  PASS 1 — ENCLOSURES:
    E1: The triangle: a closed 3-sided region
    E2: The large rectangle: a closed 4-sided region
    E3: The small rectangle: a closed 4-sided region, INSIDE E2

  PASS 2 — CONNECTIONS:
    C1: E1 sits ON TOP of E2: touching, along a shared boundary
    C2: E3 is INSIDE E2: containment

  PASS 3 — ANGLES:
    Triangle angles: 3 angles, roughly 60° each if equilateral
    Rectangle angles: 4 right angles (90°) in each rectangle
    The triangle meets the large rectangle at its two base corners

  PASS 4 — POINTS:
    Vertices of all shapes (the triangle's apex, the rectangles' corners)

  PASS 5 — CURVATURE:
    All paths are straight (zero curvature): no turning between corners

Reading:
  A closed three-sided run [△, D₃ symmetry] touching, along its base,
  a closed four-sided run [□, D₄ symmetry] that holds
  a smaller four-sided run [□ inside □].

  Three closed runs, three bounded regions, one contact, one containment.
```

A word that a reader brings to this drawing from a human context is a label, and labels belong to
the lore. The reading is the geometry: the relationships, the containment, the angles.

### 3.4 Worked Example: Reading a Random Scribble

```
Drawing: A loose, loopy scribble: one continuous pen stroke
         that crosses itself several times and does not close neatly.

Decomposition:

  PASS 1 — ENCLOSURES:
    Where the scribble crosses itself, it creates enclosures.
    An open run with k simple self-crossings encloses k bounded regions
    (Euler's formula). Say the scribble crosses itself 4 times: it creates
    4 small enclosed regions. They are regions whatever the writer intended.

  PASS 2 — CONNECTIONS:
    The continuous stroke connects all the enclosed regions.
    It is one path: one extended relation.
    Its direction (where the stroke direction is visible) gives it orientation.

  PASS 3 — ANGLES:
    At each self-intersection, measure the crossing angle.
    Acute crossings (~30°): the two passes run close to one direction.
    Right-angle crossings (90°): zero projection of one pass on the other.
    Obtuse crossings (~150°): close to opposite directions.

  PASS 4 — POINTS:
    Self-intersection points. The stroke's two endpoints (start and end).

  PASS 5 — CURVATURE:
    The scribble's curvature varies continuously along it, and this
    IS the content. Tight loops: a high rate of turning.
    Gentle sweeps: a low rate. Straight segments: none.

Reading:
  One continuous run that separates several bounded regions by crossing
  itself, with its rate of turning changing along its whole length.

  The scribble's relationships produce all of this. Whatever the writer
  intended, the geometry carries it.
```

---

## 4. FROM DECOMPOSITION TO MEANING

### 4.1 Meaning Comes from the Relationships

The reading procedure (§3) finds the primitives and how they stand. What their relationships
produce — inside and outside, order, direction, ratio, number — is their meaning, and it is the
same for every reader anywhere.

A word a reader brings from a human context is something else. UL maps symbols to *structural
relationships*, not to words. A word is a human-language label for a bundle of structural
relationships (enclosure, access, interior space); UL gives the relationships directly, and the
label belongs to the lore.

### 4.2 Three Levels of Reading

Reading a UL text happens at three levels:

**Level 1: Structural (what the geometry IS)**
- Two readers agree on how many enclosures, connections, angles, points and curves a drawing has.
  This is measurement.
- This is the level the reading procedure (§3) works at.

**Level 2: Relational (what the geometry produces in Σ_UL)**
- Map the geometric decomposition onto Σ_UL operations:
  - Each enclosure holding entities → a `predicate(e, r, e)` assertion
  - Each pair of overlapping enclosures → a `conjoin(a₁, a₂)` operation
  - Each pair of adjacent enclosures → a `disjoin(a₁, a₂)` operation
  - Each nested assertion → an `embed(a)` → entity operation
  - Each line connecting entities → a Relation (r)
  - Each angle between relations → a `modify_relation(m, r)` operation
  - And so on for every composition operation
- Given the structural decomposition, two readers applying Σ_UL produce the same formal
  expression.

**Level 3: Labels (what a reader sets beside the expression)**
- A reader may set words from a domain beside the entities. "Entity₁ relates to Entity₂ at 60°"
  then carries whatever words the reader's domain supplies. Those words are the lore; the
  structure and what it produces are levels 1 and 2.

### 4.3 The Key Insight

> **UL is a writing system for STRUCTURE, not for THINGS.**

A construction such as ⬠ ──∠90°──→ □ is a pentagon related at 90° to a square. Which things in a
domain a reader sets beside the pentagon and the square is the lore; the construction is the same
whichever they are.

This is the source of universality. **The same UL text describes isomorphic structures in every
domain**, anywhere the mathematics is the same.

---

## 5. PEN AND PAPER: HOW TO WRITE

### 5.1 Materials

- Any writing surface (paper, whiteboard, tablet, sand, fog on a window)
- Any marking instrument (pen, pencil, stylus, finger, stick)
- No ruler, compass or protractor required: approximate settings read at a coarser grain (§5.4)

> **For practical writing guidance** — how to decompose a thought into sorts, select operations, and construct drawings with handwriting conventions — see the [Writer's Companion Guide](writers-companion.md). This document specifies the *system*; that document teaches you to *use* it.

### 5.2 The Strokes

Every UL text is built from these physical strokes:

| Stroke | How to make it | What it produces | Σ_UL sort |
|--------|---------------|-----------------|-----------|
| **Tap** | Touch and lift | A point (•) | Entity (e) |
| **Straight pull** | Touch, drag straight, lift | A line segment | Relation (r) |
| **Cornered pull** | Drag straight, turn at one corner, drag straight | An angle | Modifier (m), the opening between its two runs |
| **Curved pull** | Touch, drag turning one way, lift | A curve | Relation (r) with curvature data |
| **Swaying pull** | Touch, drag turning side to side, lift | A wave | Relation (r) with alternating curvature |
| **Close** | Drag until you return to the start | An enclosure | Assertion (a): a bounded statement |
| **Nothing** | Leave a region blank | The empty surface | — |

Six physical actions produce the six primitives, and leaving a region blank gives the empty surface.

### 5.3 Basic Writing

**To write a location:**
```
  Make a dot.   •
```

**To write contact between two locations:**
```
  Make two dots joined by a straight stroke.   •———•
```

**To write an opening between two relations:**
```
  Make two strokes that meet at a point.
  The angle between them IS the setting.

  •———•         (one relation)
       \
        •       (another relation, at an angle to the first)
```

**To write a turning run:**
```
  Make a curved stroke between two dots.   •  ⌒  •
  The curvature gives the rate of turning.
```

**To write an alternating run:**
```
  Make a stroke that turns side to side between two dots.   •  ∿  •
  The lobes give the number of alternations.
```

**To write an enclosure holding things:**
```
  Draw a closed boundary around other marks.

  ┌─────┐
  │ • • │       (an enclosure holding two points)
  └─────┘
```

**To write a complete statement:**
```
  Draw a closed boundary (the sentence frame).
  Inside it, place entities joined by relations.

  ┌─────────────────┐
  │  •——→——•        │
  └─────────────────┘
```

### 5.4 Precision and Forgiveness

**UL is forgiving of imprecision.** This follows from the Erlangen hierarchy, whose levels are
grains of sameness (the ontology, under Categories): reading at a coarser grain reads what stays the
same while the finer settings vary.

- At the **Euclidean** level: exact distances and angles matter. A 60° angle and a 65° angle differ.
- At the **Similarity** level: proportions matter, absolute size does not. A big triangle and a
  small triangle are the same at this grain.
- At the **Affine** level: parallel structure matters. A slightly trapezoidal square is the same at
  this grain.
- At the **Projective** level: connections matter. Whether the lines are exactly straight does not
  change what connects to what.
- At the **Topological** level: only connectivity and containment matter. A loose circle and a
  perfect circle are the same at this grain: both enclose a region.

**For pen-and-paper writing, topological accuracy carries most communication.** Any closed shape is
an enclosure. A stroke joining two marks is a relation. Two strokes that meet make an angle. The
exact angles, curvatures and proportions add finer settings, and the core structure reads even from
rough handwriting.

A notation with a fixed list of shapes asks its writer to match one of them. UL has no list to
match, so there is nothing to misspell: the topology of any drawing reads.

### 5.5 Rules of Thumb for Clear Writing

UL has no mandatory rules for writing (everything drawn is valid). For **clear communication** —
writing a reader can take without ambiguity — these practices help:

1. **Separate your sentence frames.** Draw visible boundaries around complete statements.
2. **Close enclosures clearly.** If you mean to enclose something, make the boundary meet itself.
3. **Use arrowheads for directed relations.** An arrow is unambiguous about direction; a plain line
   could be read either way.
4. **Exaggerate distinguished angles.** For 90° (zero projection), make it clearly perpendicular.
   For 0° (one direction), make the lines clearly parallel.
5. **Keep nesting levels visually distinct.** When nesting one enclosure in another, make the inner
   one clearly smaller and centred.

These are not rules of the language. They are conventions of clarity, as neat handwriting helps a
reader.

---

## 6. THE SURFACE: WHAT COUNTS AS A "PAGE"

### 6.1 Any 2D Surface

UL is written on any 2-dimensional surface. The mathematical requirement is a surface that supports
the Jordan Curve Theorem: one where a closed curve separates an inside from an outside. This
includes:

- Paper (the flat Euclidean plane): the standard surface
- A whiteboard
- A tablet screen
- A wall, floor or ceiling
- Sand, snow, condensation on glass
- The surface of a sphere (see §6.2)

### 6.2 Surface Topology Matters

On a **flat plane** (paper), a closed curve always separates an inside from an outside (Jordan
Curve Theorem). Enclosures work as expected.

On a **sphere** (a globe, say), a closed curve still separates the surface into two regions, and
both are bounded: which is the "inside" is a chosen setting.

On a **torus** (the surface of a ring), some closed curves do not separate the surface: a loop around
the tube leaves one region. A frame on a torus is a closed run that bounds a disc; the
non-separating loops are further constructions with no counterpart on the plane. Writing on
non-planar surfaces is the next construction for the surface (§10).

For practical purposes: **paper and screens are planar. Use them.**

### 6.3 The Symbol Disc

For individual symbols (as opposed to full sentences), the conventional drawing surface is a **unit
circle**, the symbol disc:

```
          270° (top)
            ·
          / | \
         /  |  \
        /   |   \
  180° ·────┼────· 0° (right)
        \   |   /
         \  |  /
          \ | /
            ·
          90° (bottom)

  Orientation: 0° at right, clockwise.
  (Following geometric convention adapted
  for vertical reading.)
```

**This is a chosen setting, not a requirement.** Symbols can be drawn at any size on any surface.
The symbol disc standardizes single-symbol construction for dictionaries, fonts and reference
materials.

---

## 7. READING COMPLEX TEXTS

### 7.1 The Recursive Principle

Complex UL texts are read by recursion:

1. At the **page level**: identify the sentence frames (outermost enclosures)
2. At the **sentence level**: identify entities, relations and modifiers within each frame
3. At the **entity level**: if an entity is itself an enclosure, recurse and read its contents
4. At the **atom level**: read individual points, line segments, angles, curves and waves

This gives UL a natural tree structure:

```
PAGE
├── Sentence Frame 1
│   ├── Entity A (enclosure)
│   │   ├── Sub-entity A1 (point)
│   │   └── Sub-entity A2 (enclosure)
│   │       └── Sub-sub-entity A2a (point)
│   ├── Relation (line at angle θ)
│   └── Entity B (enclosure)
│       └── Sub-entity B1 (point)
├── Sentence Frame 2
│   └── ...
└── Spatial relationships between frames
    ├── Frame 1 overlaps Frame 2 → conjoin(S1, S2)
    ├── Frame 1 touches Frame 2 → disjoin(S1, S2)
    └── Frame 1 contains Frame 3 → embed(S3) inside S1
```

### 7.2 Mapping to Σ_UL⁺ Operations

The reading procedure draws out the geometric structure. For a formal UL expression, map that
structure to the operations of Σ_UL⁺:

| You observe in the drawing... | Σ_UL⁺ operation | Formal expression |
|------|----------------|-------------------|
| Entity + relation + entity inside a frame | `predicate` | predicate(e₁, r, e₂) → a |
| A transformation applied to an entity (scaled, rotated, etc.) | `modify_entity` | modify_entity(m, e) → e' |
| A transformation applied to a relation (thickened, dashed, etc.) | `modify_relation` | modify_relation(m, r) → r' |
| A sentence frame's boundary flipped from solid to dashed | `negate` | negate(a) → a' |
| Two sentence frames overlapping (shared region) | `conjoin` | conjoin(a₁, a₂) → a |
| Two sentence frames adjacent (touching, not overlapping) | `disjoin` | disjoin(a₁, a₂) → a |
| A sentence frame shrunk and placed inside an enclosure | `embed` | embed(a) → e |
| An entity's shape properties extracted as a quality | `abstract` | abstract(e) → m |
| Two relations end-to-end (endpoint of r₁ = startpoint of r₂) | `compose` | compose(r₁, r₂) → r |
| A directed relation with its arrow reversed | `invert` | invert(r) → r' |
| A quantifier-modification on an entity producing a statement | `quantify` | quantify(m, e) → a |
| Hollow marks (○_x) replaced by filled marks (●_x) within a frame | `bind` | bind(e_x, a) → a |
| Frame boundary styled (dotted, double, wavy) without content change | `modify_assertion` | modify_assertion(m, a) → a |

Every feature of a drawing is either one of these, a combination of them, or a feature the
operations do not yet reach — and such a feature marks the next construction to add to the
operations.

### 7.3 Ambiguity and Resolution

Can two readers produce different Σ_UL expressions from the same drawing?

**At Level 1 (structural):** rarely; geometric decomposition is mechanical. Two people counting the
enclosures in a drawing get the same number. (Edge case: is a barely-closed curve closed? A chosen
setting decides it: if continuous deformation can close it, it is closed.)

**At Level 2 (relational):** sometimes; mapping geometry to Σ_UL operations involves judgment. Is
this overlap a `conjoin`, or two nearby frames? This is a real source of reading variation, like
punctuation in a natural language.

**At Level 3 (labels):** always; which words readers set beside the entities depends on their
shared context, and those words belong to the lore.

**UL settles the structure. What stays open is which labels readers set beside it,** and labels
belong to the lore.

---

## 8. DIGITIZATION: FROM PAPER TO MACHINE

### 8.1 The Challenge

A pen-and-paper UL text is an image: a 2D arrangement of marks. For a machine to process it, it is
converted to a data structure. This is a computer vision problem, not a language problem.

### 8.2 Structural Encoding (The Canonical Form)

Any UL text, once decomposed, can be encoded as a tree of typed nodes:

```json
{
  "type": "page",
  "frames": [
    {
      "type": "assertion",
      "boundary": "closed",
      "contents": {
        "type": "predicate",
        "subject": {
          "type": "entity",
          "geometry": "point",
          "position": [0, 0]
        },
        "relation": {
          "type": "relation",
          "geometry": "line",
          "direction": "forward",
          "angle": 60,
          "curvature": 0,
          "style": "solid"
        },
        "object": {
          "type": "entity",
          "geometry": "enclosure",
          "boundary_shape": "circle",
          "contents": [
            {"type": "entity", "geometry": "point", "position": [0, 0]}
          ]
        }
      }
    }
  ],
  "frame_relations": []
}
```

This JSON is the **machine-readable form** of a UL text. It keeps the full structural
decomposition, and any rendering engine can rebuild a visual from it. The construction string of
the ontology's key scheme is a second canonical form of a construction's features and placements,
and the one from which its key is computed.

### 8.3 Linear Serialization (For Transmission)

For text-based transmission (chat, email, code), UL needs a linear (1D) encoding. This is a lossy
compression: 2D spatial relationships are flattened.

**Canonical Serialization Format (CSF):**

```bnf
<page>       ::= <frame> | <frame> <page_rel> <page>
<page_rel>   ::= 'AND' | 'OR' | 'THEN' | 'BECAUSE'
<frame>      ::= '[' <assertion> ']'
<assertion>  ::= <entity> <relation> <entity>
              |  'NOT' <assertion>
              |  <assertion> 'AND' <assertion>
              |  <assertion> 'OR' <assertion>
              |  'ALL' <entity> ':' <assertion>
              |  'SOME' <entity> ':' <assertion>
<entity>     ::= 'E' <id>
              |  <enclosure> '{' <contents> '}'
              |  'FACT' '[' <assertion> ']'
              |  <modifier> <entity>
<enclosure>  ::= 'TRI' | 'SQ' | 'PENT' | 'HEX' | 'CIRC'
<relation>   ::= <direction> '@' <degrees>
              |  <direction> '~' <curvature>
<direction>  ::= '-->' | '<--' | '<->' | '---'
<modifier>   ::= 'SCALE(' <number> ')'
              |  'ROT(' <degrees> ')'
              |  'REFLECT'
              |  'DASH'
              |  'BOLD'
<contents>   ::= <entity> | <entity> ',' <contents>
<id>         ::= [1-9][0-9]*
<degrees>    ::= <number>
<curvature>  ::= <number>
<number>     ::= [0-9]+ ('.' [0-9]+)?
```

**Examples:**

```
A predication:
  [E1 -->@0 E2]

A triangle holding E1, related at 60° to a Circle holding E2:
  [TRI{E1} -->@60 CIRC{E2}]

NOT, over ALL squares holding E1, a predication from the square to a triangle:
  [NOT ALL SQ{E1} : [SQ{E1} -->@0 TRI{E2}]]

An embedded predication related to a third entity:
  [FACT[E1 -->@0 E2] -->@0 E3]
```

### 8.4 Toward a Font

A UL font is not a mapping from codepoints to glyphs, as a font for a text is. It is a **rendering
engine** that takes structural descriptions and produces geometric figures.

What a UL font needs:
- Input: CSF text or the JSON structural encoding
- Output: SVG, Canvas, or a raster image
- Capability: draw points, lines, curves, waves and enclosures at given positions, angles and
  scales; handle nesting to any depth; render sentence frames

This is closer to a **vector graphics library** than a traditional font. An OpenType or WOFF font
could encode the single features (point, line types, enclosure types) and use ligature and
contextual-alternates tables for basic composition, and full UL rendering goes beyond what font
technology supports today.

**Practical path:** build a renderer first (SVG output from CSF/JSON input). Package it as a web
component. Wrap it as a "font" later, if font technology catches up.

### 8.5 AI Communication Format

For language models and AI agents, UL's structural encoding (§8.2) is a natural communication
format:

**Why it suits AI:**
- Every message is a typed, structured tree, parseable without ambiguity
- The Σ_UL type system checks it (a sort mismatch is a malformed message)
- Erlangen levels give explicit control of the grain (communicate at the right level of detail)
- Computed keys name constructions without words, so two agents compare constructions by key

**How an AI would use it:**
1. Receive natural-language input from a user
2. Parse it into the structural encoding (entities, relations, modifiers, assertions)
3. Process it at the appropriate Erlangen level
4. Transmit the structural encoding to other AI systems
5. Render it back to natural language (or a UL visual) for a human reader

The structural encoding does not depend on any natural language. Two AI systems — one trained on
English, one on Mandarin — could exchange UL structural encodings and understand each other,
because the structure does not depend on any language's vocabulary.

---

## 9. WHAT THE WRITING SYSTEM IS

**It is not a substitution of marks for words.** There is no one-to-one map from the words of a
language to constructions, and a text in a language does not become UL by swapping marks for words.

**It does not picture objects.** A square enclosure does not look like anything. It IS a structural
relationship (D₄ symmetry, four-fold ordered containment).

**It does not encode sounds.** It encodes structure, not pictures or sounds.

**It is not a programming language.** (Yet. That's what UQPL is for.) The writing system represents
structures; a programming language operates on them.

**It IS a geometric notation for structural relationships**, of the same kind as:
- Circuit diagrams (electrical structure)
- Chemical structure formulas (molecular structure)
- Musical notation (temporal-acoustic structure)
- Mathematical notation (logical-quantitative structure)

UL reaches for all structure, since any structure may be written as a geometric construction.

---

## 10. NEXT CONSTRUCTIONS

| Construction | Where it stands | What it opens |
|---------|--------|--------|
| **Computer vision pipeline** for reading handwritten UL | The ontology's fitter, which finds the settings that redraw a drawing, is one route from ink to construction | Paper → digital conversion |
| **Optimal 2D → 1D serialization** with the least loss | CSF is a first form | Text-based communication |
| **Non-planar surfaces** (sphere, torus, Klein bottle) | On some surfaces some closed curves do not separate (§6.2) | Writing on any surface |
| **Rendering engine** (CSF/JSON → SVG) | Specified in composition/composition-algebra.md §XV | Digital UL |
| **Angular precision in handwriting** | Topological reading works at any precision; metric reading takes a stated stepping of angles, as the key scheme steps angles at 90/n degrees | Reading at the Euclidean grain |
| **Composition at document scale** | Single sentences specified | Extended writing |
| **Sound and touch renderings** | The ontology names them as further renderings of the same structure | Readers who take UL by ear or by touch |
