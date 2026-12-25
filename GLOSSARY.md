# GLOSSARY

**Normative for this repository.** One definition per term, and one key per definition. If two
levels need different concepts, they get different names, never the same word twice.

> **Rule:** a term defined twice is a bug. Adding a term here is part of the definition of done for
> any new subsystem. The frame for every term is `ONTOLOGY.md`; where a definition here and the
> ontology differ, the ontology leads and this file is rebuilt to match.

**Keys.** Each definition below carries a concept key computed from its text, so the same
definition gets the same key anywhere and a changed definition gets a new key. The recipe, which
anyone can rerun: take the definition text exactly as written in its cell; normalise it (Unicode
NFKC, casefold, runs of whitespace collapsed to one space, a trailing `.` `;` or `:` dropped); take
SHA-256 of `concept`, a newline, and that text; write the hash's first 16 hex digits as key digits,
`2 5 6 7 8 9 C D J K L N P T V X` standing for 0 to f, in two blocks of eight, behind the header
`1.0`. The term itself is not hashed. `ONTOLOGY.md` § Keys gives the scheme for symbols. A
"Register entry" column names the matching entry in `catalog.yaml` by its key, where how it was worked
and where it holds are recorded.

---

## The frame's terms

Quoted word for word from `ONTOLOGY.md`, where each one sits in context.

| Term | Definition | Key |
|---|---|---|
| Universal | Universal means the universe itself | `1.0-C97CL7CT-DDVN7C5C` |
| Universal Language | Universal Language is the language that emerges naturally anywhere the mathematics is the same | `1.0-NTNX7LV5-6T5PX5JT` |
| symbol feature | A symbol feature (geometric feature) is the fundamental level. Every feature is itself a symbol, and every symbol is built from features | `1.0-C6NLTT99-X7NC2VXJ` |
| primitives | The six primitives are the generating set of symbol features | `1.0-PLVPJDD5-5LC8K9VT` |
| Point | a location with no extent | `1.0-D57VD8LT-NKCX67PP` |
| Line | a straight run between two ends | `1.0-VV88KNX5-VJXXDP7K` |
| Angle | two straight runs joined at one corner | `1.0-9LNV699V-7T55DDVX` |
| Curve | a run turning smoothly one way | `1.0-V8KCK262-7X5265X8` |
| Wave | a run whose smooth turning alternates side to side | `1.0-JLVJ5VCL-JKP9NV78` |
| Enclosure | a run that closes on itself, separating inside from outside; the Circle is its ideal | `1.0-76TX5PKJ-289XL8LV` |
| construction | Every symbol is features plus settings plus relationships | `1.0-P8V6VN8V-29DD7L92` |
| space | The space is every symbol these constructions reach | `1.0-NL7VN9K8-P6KNJTDC` |
| construction string | a canonical written-out construction (features, settings at a stated grain, relationships), from which tools rebuild the symbol exactly | `1.0-KJ8885KN-T86C9JNV` |
| key | a fixed-length hash of the construction string, written in an alphabet that cannot spell words | `1.0-9V79NL57-KK2J98C9` |
| category | A category is the set of symbols that share a construction at a stated grain | `1.0-PJL5LX82-57C9LCP6` |
| grain: exact | exactly the same settings | `1.0-X7657CCD-JTLJT8VX` |
| grain: turn | the same up to turning | `1.0-D957T62K-5L225VJD` |
| grain: mirror | the same up to mirroring | `1.0-TVJV869J-VVXPCCCX` |
| grain: scale | the same up to scale | `1.0-7T7NJNNT-2JT265LL` |
| grain: structure | the same structure (which features, how they stand) | `1.0-5CN775JD-9VT8L5JC` |
| grain: connectivity | the same connectivity (what touches what) | `1.0-9C8DTP65-J65P96L6` |
| meaning | Meaning is what the definitions and their relationships produce | `1.0-NJ289DC6-L9PV8J9X` |
| Universal Writing System | the structure rendered on a surface, and read back off it | `1.0-78XNP2X8-C9KLNX85` |
| Cosmic Codex | the published presentation of the work | `1.0-8PT8XT9V-V5CKP5P5` |

What each relationship produces (inside and outside, order, direction, which changes can carry
information, ratio, how two features stand, number, how many distinct symbols fit in a size) is
the table in `ONTOLOGY.md` § Meaning.

---

## The construct stack

Each level rests on the one below. Full stack in `research/framework/emergent-universality.md`.

| Level | Term | Definition | Key | Register entry |
|---|---|---|---|---|
| **0** | **Distinction** | The mark: marked and unmarked (Spencer-Brown), Bateson's difference that makes a difference. Every information-bearing system has it. A closed run produces it, since Jordan separation divides inside from outside. | `1.0-KJD2TT8J-J88N92C7` |  |
| **1** | **Universal Symbology** | The symbol features: the six primitives, Point, Line, Angle, Curve, Wave and Enclosure, with the Circle as the ideal Enclosure, as the generating set, and every symbol constructed from them. This is the fundamental level. | `1.0-PJ2J2C2D-76PNNPVX` |  |
| **2** | **Universal Syntax** | How features combine: the settings of a run, the placement of one feature against another, how two features stand, and the whole-symbol operations. Measurable by topographic similarity (TopSim), positional disentanglement and context independence. | `1.0-V65NPVD5-PK9CVDJ8` |  |
| **3** | **Universal Grammar (cross-substrate)** | Which combinations are well-formed. Always written with the qualifier cross-substrate. | `1.0-56PPP872-2KT668JD` | see the note below |
| **4** | **Renderings** | The structure carried in a medium: the Universal Writing System on a surface, sound, and touch. The structure rests on no medium; sound is another rendering, read back like the drawing. Each renders the same structure, and none is privileged. | `1.0-VKKJTCK6-XT7NXV6D` |  |
| **5** | **UL** | The structure: the symbols' definitions and the relationships between them, independent of any medium. It has two levels, a natural level read without formal schooling and a formal level built by symbolic recombination. It is not a code, a dictionary or a notation. | `1.0-VD6D59C9-2CNPC9T9` | `catalog.yaml#1.0-JKJV76PP-2667K65N`; the universality-class reading, `catalog.yaml#1.0-5672LNL6-D8JX9T7L`, waits on its precondition, a critical state |
| **⊥** | **UP, Universal Protocol** | The bootstrapping and coupling procedure by which two independent constructions of UL reach correspondence. Its cost is measured in the convention table: a turn convention costs ℤ/2, one bit, where a set of n arbitrary labels costs Sₙ, n! orderings. | `1.0-8D62VKJC-6VLVXK8D` |  |
| **⊤−** | **UPL, Universal Programming Language** | The class of languages that execute on semantic structure rather than on machine state. UQPL is the member that adds the linear resource discipline. At the design stage. | `1.0-9NLPKDJL-8782VTJC` |  |
| **⊤** | **UQPL** | The formal level of UL, closed under execution. Universal: anywhere the mathematics is the same. Quantum: a linear resource discipline, with no free copy and no free delete. Programming: meaning as behaviour. Language: the full REQ-1 stack. | `1.0-N9T5525D-VVXPLKPV` | `catalog.yaml#1.0-NP7JP8JJ-KXD6L6T2` |

**Earlier key.** Level 4's definition was reworded on 25 Dec 2026, so its key moved from `1.0-5JL6JPLC-97827NX8` to `1.0-VKKJTCK6-XT7NXV6D`; the earlier key is kept here as its alias, and a link that names it means this row.

---

## Terms the stack needs

| Term | Definition | Key | Register entry |
|---|---|---|---|
| **natural level / formal level** | UL's two levels. The natural level is read without formal schooling: core geometric perception, motion, position, the relational part of sound, documented in humans without schooling. The formal level is built by symbolic recombination, where the field locates what is singular in human cognition. The boundary between them is an empirical variable. The human and primate core-geometry data sit beside the mathematics as one sample of what it produces; the natural level is the bootstrap surface. | `1.0-DCJ79DC5-NTPKTJPV` | `catalog.yaml#1.0-JKJV76PP-2667K65N`, `catalog.yaml#1.0-99C8VC8C-X7P5VX9X` |
| **universal** | The universe itself: anywhere the mathematics is the same. A property is universal when it is invariant across every region of reality in which the mathematics is the same. What is shared is the map of all possible symbolic geometry, the classification of symbolic-geometric forms up to admissible transformation, rather than any notation or list drawn from it. The statement is conditional by construction and grows or shrinks with the domain of mathematical identity. Sharing across humans is a different and narrower statement, and is not the one made here. | `1.0-9LDX5JPC-D28KP69N` | `catalog.yaml#1.0-D629PJP8-6KJ8TNV2` (owner ruling 2026-10-14); `ONTOLOGY.md` |
| **convention table** | Every chosen setting on the path from marks to meaning, listed with its measured size. It makes literal universality arithmetic: universality is reached when every row is eliminated, derived, or a measured minimum with a bootstrap route. Rows today: marks to map, ℤ/2, proved, one bit; map to meaning, open and unbounded, the semantic layer's row; arbitrary label sets, n! orderings, entering only on top. Under universe scope the table is constitutive rather than a proxy, since a residue that stays is a free parameter the mathematics does not fix. In the classification layer (note 065) the six primitives fill a 3×2 product of rotation symmetry and curvature, the operators are read from drawn sheets, concatenate and superpose_displaced are tied to geometry by contact (note 078), and deriving the rest is the next construction. | `1.0-56LDT2P8-8JKLL2LD` | `catalog.yaml#1.0-L9PPD69X-DX2JCXCT`, `catalog.yaml#1.0-KKD5J7C7-N79N892N`, `catalog.yaml#1.0-V2JXXPCP-N67LDTT7` |
| **chosen setting** | A setting the definitions do not produce, such as which way is up on a page, pen width or colour. Chosen settings are listed once per sheet, page or record in a settings block, and the convention table measures those on the path from marks to meaning. | `1.0-PDXJJN2K-NL65XN8N` |  |
| **stepping** | How finely the continuous settings are stepped. At stepping n, ratios step by 1/n and angles by 90/n degrees. Every count of symbols is stated with its grain and its stepping, and shown moving with them. | `1.0-DV56L7TV-2X6287N7` |  |
| **reading invariance** | The theorem target at the centre of the work: the invariants are recoverable through every reasonable forgetful reading, so meaning does not presuppose that the receiver shares our reading procedure. | `1.0-7PV7VN8V-TTXPD592` | `catalog.yaml#1.0-N2L9PDJ2-KLPJ8X8P` |
| **semantic stack (M1, M2, M3)** | The three routes to meaning that need the fewest chosen settings. M1, exemplification: the mark instantiates what it denotes, as a closed curve encloses. M2, operational: meaning as behaviour under rewriting, on interaction nets. M3, indexical: reference through shared physics. Arbitrary labels enter only on top, derived. | `1.0-KT26D2TC-T57K97JL` | `catalog.yaml#1.0-7CC7D25K-DCP7JNL5` |
| **alignment (format acquisition)** | What UL aligns in a mind, scoped: the acquired representational format becomes the format of thought within the language's domain of space, structure, relation and computation. General cognitive purification is a different reading, set aside on the far-transfer record. | `1.0-KL27JVNX-6J2CVLC6` | `catalog.yaml#1.0-JXT2TKN5-P2LTC2JN` |
| **Semantic Order Parameter** | The quantity characterizing the semantic phase. Finding it is the next construction, and it is the precondition the universality-class reading waits on. | `1.0-NVT797PD-55J9TLJL` |  |
| **Semantic Coarse-Graining** | The projection under which universals appear. Strong candidate: the Erlangen hierarchy, from Euclidean to topological. | `1.0-N98L6268-5K7VX9CL` |  |
| **Semantic Fixed Point** | Always named, never bare. The Erlangen fixed point is what survives the tower of transformation groups; it rests on theorems and needs no physics. The RG fixed point is a universality class; it needs a critical state, a precondition not yet met. Results about one do not transfer to the other. The combinatorial map, UWS's fixed point, is the Erlangen one. | `1.0-NV6TPKDC-X58DNJD5` | `catalog.yaml#1.0-TTXXXCKL-PC97KJP9` |
| **relevant and irrelevant operator** | Borrowed from renormalization-group theory. An irrelevant feature does not affect behaviour at the fixed point. The size of a generating set is predicted to be irrelevant in this sense, below the level where universality lives. | `1.0-N765PK97-D227TDPJ` |  |
| **presentation** | A chart of the one structure: a chosen way of setting out its generating features. The six primitives as a 3×2 product, the octahedral Base-6 arrangement, and the chart of point, circle, line and wave set out the same object, as tools and evidence for it rather than rivals. | `1.0-C5LCLXTJ-C5P7N99L` |  |
| **generating set** | The primitives generate rather than span. A wave is a periodic curve and an angle is two lines meeting, so the primitives relate to one another, unlike the members of a vector-space basis. Six is the size of the generating set, and the space it generates has no outer edge. | `1.0-7KL92JKC-PDD87T86` | `research/framework/cross-substrate-grammar.md` §4 |

> **"Universal Grammar": always qualified as *cross-substrate*.** Chomsky's UG attributes
> universals to a *species-specific innate human* faculty. Here the same phenomenon has a different
> cause: **constraints on any learner**. Christiansen & Chater (*BBS* 2008) already argue that
> universals are "emergent properties of how the brain learns, rather than genetically encoded
> principles," since language changes far faster than genes can track. **This work extends them by
> one step:** the constraints are not human-specific, and emergent-communication agents show them
> in non-human learners. Chomskyan UG is then the *special case*: cross-substrate constraints seen
> when the learner is a human brain. **Supersede the term; don't cede it.** Bare "Universal
> Grammar" still reads as the nativist position, so the qualifier is part of the term. F-014 in
> `FAILURES.md` records the earlier recommendation to avoid the term.

## Invariants: two different things, named apart

These were once both called "invariant", and the collision was costly.

| Term | Definition | Key | Where |
|---|---|---|---|
| **graph invariant** | Syntactic well-formedness of a typed graph: no duplicate node IDs, no dangling edge references, the root exists, and edge endpoints have compatible sorts. This is what ul-forge checks today. | `1.0-VJ9NL5X2-DD795K5T` | `ul-forge/crates/ul-core/src/validator.rs` |
| **semantic invariant** | A constraint on meaning that admissible transformations preserve: identity preservation, containment stability, non-contradiction. It is what the Cure requires, and building it in code is the next construction. | `1.0-5D76JPJL-67D97TPL` | next construction |

Never write bare "invariant" in this repository. Say which one.

---

## Notation internals

| Term | Definition | Key |
|---|---|---|
| **GIR, Geometric Intermediate Representation** | The typed-graph representation that ul-forge parses to, validates and renders from. Nodes carry a sort and edges carry an edge type. The schema is at ul-forge/schemas/gir.schema.json. | `1.0-27VJ5L5P-JCTDCVNT` |
| **primitive** | One of the six members of the generating set of symbol features: Point, Line, Angle, Curve, Wave, Enclosure. Each is itself a symbol. A drawing unit. | `1.0-57V95VXP-78DJJCK8` |
| **sort** | A type in the notation's type system: Entity, Relation, Modifier, Assertion. A typing unit. Primitives and sorts do not correspond one to one, and finding F7 came from conflating them. | `1.0-NV68JPNT-K52LT2V7` |
| **operation** | A composition rule taking sorted inputs to a sorted output, such as predicate : e × r × e → a. | `1.0-C95XNPPN-VNTLJTK6` |
| **ul-core** | Only the Rust crate ul-forge/crates/ul-core, holding the parser, composer, validator and renderer; always written with its path or the word crate. The former top-level ul-core/ documentation directory is now uws/. | `1.0-5XJT58VN-XJXKJ5T5` |

---

## The safety application

| Term | Definition | Key | Register entry |
|---|---|---|---|
| **the Cure** | Drift detection and repair against a re-derivable anchor, a corollary of the alignment thesis rather than UL's purpose (owner repositioning 2026-08-12). A mind that carries the derivable anchor as its representational format has an internal comparator, so drift becomes self-detectable against a re-derivable fixed point. The engineering loop is Encode, Check, Detect, Repair, Reconstruct; detection falls out of an aligned representation instead of being bolted onto an unaligned one. It is format alignment, a separate axis from value alignment. | `1.0-9VXJP95N-5VC8KJV8` | `catalog.yaml#1.0-67TNJ9CX-5J66L8JX` |
| **admissible region (𝒜)** | The subset of semantic space satisfying all semantic invariants. Projection onto 𝒜 is a well-defined function only when 𝒜 is convex (Hilbert projection theorem), and 𝒜 is very likely non-convex; see repair operator. | `1.0-8DD8DD5C-V62L7D8C` |  |
| **repair operator** | The map returning a corrupted semantic state to 𝒜. Defining it is the central open engineering construction of the program. | `1.0-DLDCKV8X-95LD96XC` | `FAILURES.md` F-009 |

---

## Terms met in older text

Older notes and git history use a few terms that are not part of this glossary. Where they appear:

- **Σ_UL**, an algebraic signature from before 2026-08, and the **Unique Grounding Theorem** behind
  it: `FAILURES.md` F-003 and F-018.
- **D2 completeness score**: a score that reached 100% across nine rounds of changing the theory
  after each case and re-scoring; the header of `FAILURES.md`, and F-017.
- The wiki uses **Σ** for a *symbolic state space* in Universal Language Control Systems, a separate
  object from Σ_UL despite the shared character.
