# STATE-OF-PLAY

**Where the program stands, 2026-10-28**, through note `079`, read in the frame of `ONTOLOGY.md`.
Rewritten in full; §8 says how it is maintained.

---

## 0. What "universal" means here

Universal means the universe itself: anywhere the mathematics is the same (`ONTOLOGY.md`). The
register states it as `catalog.yaml#1.0-D629PJP8-6KJ8TNV2` (owner ruling 2026-10-14):

> **Universal ranges over the domain of mathematical identity, not the domain of humanity.** A
> property is universal iff it is invariant across every region of reality in which the mathematics
> is the same. The object shared is **the map of all possible symbolic geometry**, the
> classification of symbolic-geometric forms up to admissible transformation, rather than any
> notation or list drawn from it.

It is conditional by construction, *wherever the mathematics is the same*, and that is what makes
it testable: a statement holds or does not on mathematics alone, for any reader that computes.

## 1. In one paragraph

Six primitives (Point, Line, Angle, Curve, Wave and Enclosure, whose ideal is the Circle) generate
every symbol, and at the settings the key scheme draws them they fill the complete product of two
axes. A geometric notation renders the
structure and runs (`ul-forge/`). Its core relationships (containment, separation, adjacency,
contact at a point) are structure the harness machine-checks, and handedness, which a combinatorial
map does not carry, has a second machine-checked channel. The operators are the frontier:
`concatenate` and `superpose_displaced` are tied to geometry by contact, and the rest are the next
construction. Every entry's evidence is computed rather than declared, every corpus entry is
checked by the harness, and `derived_orbits` tracks the atlas orbits given machine-checked
structural content; `ruby tools/stats.rb` has the live figures.

## 2. What is built

- **The primitives are a complete product** (`065`): they fill every cell of rotation symmetry ×
  curvature. `catalog.yaml#1.0-PCNNP6KN-NP5XDT8T`
- **The combinatorial map is UWS's fixed point**, reached by several independent lines, a complete
  invariant, machine-checked in `map.rs`, and a DCEL reduct with forty years of literature behind
  it. Its discreteness carries the Cure (§5).
- **The core relationships are machine-checked structure**: containment, separation, adjacency,
  point contact and no contact, as corpus entries the harness reconstructs and asserts.
- **One chiral primitive at the key scheme's settings, and a channel for handedness** (`076`–`078`):
  with the Angle's arms equal, the Curve's turning even about its middle and the Wave at two lobes, the Wave is the one
  primitive whose symmetry group is cyclic (an Angle with unequal arms or a Curve whose turning is uneven about its middle
  is chiral too, and a Wave with an odd number of lobes is not); the register's handedness column
  derives from that bit plus an arrangement rule; the corpus carries handedness on a channel the
  harness computes, provably disjoint from the map. `catalog.yaml#1.0-J7X82L6V-VN5JVK9X`, `catalog.yaml#1.0-6X6DK29V-D8LKTK2V`
- **Geometry constrains the operators** (`078`): `concatenate` occurs only with contact,
  `superpose_displaced` only without, and their boundary is bracketed at tangency.
  `catalog.yaml#1.0-265PCD5D-XKN7V85X`
- **The grammar is derived** (`056`): W1–W3 well-formedness and three operations, where every
  choice is content; the layer's residue closes at the proved ℤ/2.
- **The M2 engine runs** (`057`): `2+2 → 4` by local rewriting, linearity enforced at registration.
- **𝔽₀ reading invariance is machine-checked** (`058`): the floor of the mathematical centre.
- **The twelve-cell grammar is computed** (`063`): each cell is `(n mod 3) × (n mod 4)`, and since
  `gcd(3,4)=1`, ℤ/12 ≅ ℤ/3 × ℤ/4: that is *why* the product has twelve cells.
- **AI readers rebuild it** (`060`, `073`): a cold reader completed all three tasks with no human in
  the loop; in the capture exam, readers given only the method recomputed every result and caught
  every planted error.
- **Negation is expressible**: the assertion sort is reachable from text.
  `catalog.yaml#1.0-76TPTN6C-L257VJN5`
- **UP is quantified**: a turn convention costs ℤ/2 where a set of arbitrary labels costs Sₙ.

## 3. The contract

REQ-1 **it must be a language** · REQ-2 **universality is measured in the convention table**, the
definition of universality rather than a proxy for it · REQ-3 **symmetric testability with no
retreat**: a result counts whichever way it comes out, and the goal is never narrowed to avoid one ·
REQ-4 **baseline before UQPL**. Each is an entry in the register, enforced by checkers:
`ruby tools/check.rb --strict` runs every gate and names each one. **What an entry rests on is
computed** (`075`) from its evidence, never just declared. Verification is reader-run by design;
`tools/pre-commit` is the opt-in local hook.

## 4. The semantic stack (`050`/`051`)

| Route | Built so far |
|---|---|
| **M1 exemplification**: the mark *instantiates* what it denotes (a closed curve **encloses**; Jordan certifies it) | a candidate in the register; it answers Goodman *iff* reading invariance holds |
| **M2 operational**: meaning as behaviour | **runs**: interaction nets, Turing-universal, strongly confluent, agents = rotation + marked dart, labels compress to a set of three, discipline linear |
| **M3 indexical**: reference via shared physics | an allowed prior under REQ-2; pointing is physics-bound |

A shared map gives two minds a common classification, which communication by derivation requires.
Fixing what each mind points at within it is the semantic layer's work: map to meaning is the open
row of the convention table, and these three routes are how the program approaches it.

## 5. The Cure's budget (`064`)

Exact in the Fisher–Rao model of a format's drift:

- **Detectability requires inadmissible states** (`catalog.yaml#1.0-7PX2VKVP-JTDPK66P`). If every
  state is admissible, no drift is detectable, so a drift-correcting format **must** be discrete,
  and `map.rs`'s discreteness is a precondition of the Cure.
- **Capacity and correction radius trade off** (`catalog.yaml#1.0-7P289DT9-25KLJ55K`). Diameter **π for every
  number of symbols n**; at maximum radius, capacity is **exactly n**, by proof. Independently
  corroborated by the Construction-A ceiling `min(d,4)`.
- **Under-specification and fixed-point locking are one curve**
  (`catalog.yaml#1.0-6P9CLNLJ-N2XLPP8N`): they are its two ends, a budget to spend rather than a
  point to find.
- **The next frontier is the adversary.** The budget bounds the geometry; deceptive structure
  (valid form, inverted semantics) is the construction it sets up next.

## 6. Standing rulings

- **Name your fixed point.** Erlangen (theorems, no physics) and RG (needs a critical state) are
  different objects; the RG framing waits on its precondition, and under `064` the universality test
  runs without it. `catalog.yaml#1.0-TTXXXCKL-PC97KJP9`, `catalog.yaml#1.0-5672LNL6-D8JX9T7L`
- **Anchors truth, not values.** The notation coordinates what is true and leaves what to do to its
  readers. `catalog.yaml#1.0-CPC9L862-6L9DT9LL`
- **The indeterminacy floor is shared.** It applies to every language equally and leaves
  coordination cost untouched; the convention table stands. `catalog.yaml#1.0-85V7C7K5-LXVN2J7C`
- **Rules execute or they don't count** (`048`). Any rule answers: *what executes it?*
- **Counts are live** (`079`, owner ruling 2026-10-28): `ruby tools/stats.rb` reports them, and a
  count of symbols always carries the grain and stepping that produce it (`ONTOLOGY.md`).
- The Cure running without a human steward (`catalog.yaml#1.0-X8TKP9N5-9CT9CC6C`) is a chosen design; `semantically_equal` is the longest-standing
  engineering item.

## 7. Next

The maintained list is `BRIEFING.md` §5: when arrangement creates handedness; derive the operator
set; pair the orbits with each other; locate the tangency threshold; run the format-acquisition
experiment; and reading invariance (`catalog.yaml#1.0-N2L9PDJ2-KLPJ8X8P`), the mathematical centre.

## 8. How this document is maintained

**Rewritten, not patched.** When amendment next feels tempting, that is the signal to rewrite.
It states a count only with what produces it; `ruby tools/stats.rb` reports them live.
