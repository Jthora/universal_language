# Superseding Chomsky, and What the Primitive Sets Actually Are

**Date:** 2026-08-01
**Continues:** `research/framework/emergent-universality.md`
**Two positions explored:** (a) Chomsky's Universal Grammar is a human-centric shadow of a
cross-substrate structure, and the cross-substrate version supersedes it as its root cause;
(b) primitive *sets* are alternative decompositions of something invariant, so the count belongs to
the presentation while the primitives themselves do not.

**Both carry through, and the result usually read against universals reads, under universality, as a
prediction.**

A note on the word. In the linguistics literature quoted below, "universal" means shared across human
languages. In this work universal means the universe: anywhere the mathematics is the same
(`../../ONTOLOGY.md`). The cross-substrate step in §1 is a step from the first sense toward the
second.

---

## 1. The Chomsky position has an established lineage — and it extends

There is no need to compete with UG from outside. **There is already a mainstream position that
universals come from learning constraints rather than innate grammar**, and it is in *Behavioral and
Brain Sciences*.

**Christiansen & Chater, "Language as shaped by the brain" (2008):**

> *"Constraints on the learning and processing of sequential structure may be reflected in the
> universal properties of human language **if language has evolved to fit human sequential learning
> mechanisms**."*
>
> A Universal Grammar *"could not have arisen either by biological adaptation or non-adaptationist
> genetic processes"* — **language change occurs far faster than genetic change, making it "an
> unstable target for biological adaptation."**
>
> Universals are *"emergent properties of how the brain learns, rather than genetically encoded
> principles."*

That is the arrow reversed: **language adapts to the learner, not the learner to language.** No
innate faculty is needed, because the constraints are constraints *on learning itself*.

### The extension

Christiansen & Chater stop at *human* brains: universals reflect **human** sequential learning. But
**the argument does not depend on the learner being human.** If universals come from constraints on
learning and compressing structured input, they should appear in **any** learner facing that
problem.

**And emergent communication measures exactly this, with non-human learners, and finds them:**
independently trained agents converge to near-perfect compositionality in 100% of seeds at 3+
agents, developing topographic organization without supervision.

So the chain is:

| Position | Where universals come from | Basis |
|---|---|---|
| Chomsky | an innate human faculty | debated within linguistics |
| Christiansen & Chater | **learning constraints** in human brains | *Behavioral and Brain Sciences* (2008), mainstream |
| **This project** | learning constraints in **any** learner, so universals are cross-substrate | **one step further, measured with non-human learners** |

**The phenomenon Chomsky describes stays; its cause moves.** It moves from an innate human faculty
to constraints on learning that any learner meets, and that move is what removes the human-centric
reading. UG becomes the *special case*: what cross-substrate learning constraints look like when the
learner happens to be a human brain. Root cause, and it needs no fight: it needs Christiansen &
Chater, extended by the one step the emergent-communication data now supports.

**On the name** (`emergent-universality.md` §5 recommends qualifying it): use the term, **with the
qualifier.** "Universal Grammar (cross-substrate)" positions the work as *superseding* rather than
*sidestepping*, and there is a real lineage behind it.

---

## 2. A result usually read against universals, read as a prediction

**Evans & Levinson, "The Myth of Language Universals" (2009)**, is the strongest empirical case
against language universals in the literature:

> *"There are **vanishingly few universals** of language in the direct sense that all languages
> exhibit them; instead, **diversity can be found at almost every level of linguistic
> organization**"* — across 6,000–8,000 languages, universal characteristics are *"few and
> unprofound."*

**Universality theory expects exactly this.** Water and uniaxial magnets share identical critical
exponents *while being maximally different microscopically*. Universality does **not** say the
surface features match. It says microscopic differences are **irrelevant operators**, and that
invariants appear only **under coarse-graining**.

**Evans & Levinson measured surface features across languages**: the level at which universality
theory expects diversity, not universals. Their result is *consistent with* emergent universality
and perhaps *predicted by* it.

**Read this way, the strongest data against universals becomes supporting context**, and it yields a
sharp prediction that a measurement can read either way: *surface diversity maximal while
coarse-grained invariants persist.* Coarse-graining the WALS typological data is that measurement.
Nobody appears to have made it.

---

## 3. The traditions give different primitive counts — and universality expects that

Research traditions that list semantic or ontological primitives, each counting at its own grain:

| Tradition | Primitive count | Basis |
|---|---|---|
| Montague / type theory | **2** (e, t) | formal semantics |
| UWS geometric | **6** (the generating set of `../../ONTOLOGY.md`); **4** in the coarser sets of §4 | geometric features |
| Vaiśeṣika | **6–7** *padārthas* | Indian ontology |
| Aristotle | **10** categories | Greek ontology |
| **Wierzbicka NSM** | **65** semantic primes | 30+ years cross-linguistic fieldwork |

And NSM's own count **moved**: 60 in 2002, 65 now, after decades of revision. It is a *presentation
under maintenance*.

**The counts do not converge across these traditions, and under universality that is the expected
pattern:** if primitive count is an irrelevant operator, programs working at different grains of
coarse-graining should list different counts while pointing at the same class. The spread is the
predicted signature.

Note also what NSM's critics object to: *"the reductive requirement that a definiens be simpler than
a definiendum"* and reliance on *"canonical contexts."* Those objections concern the
**presentation**, not whether an invariant core exists.

---

## 4. What alternative primitive sets are, mathematically

The six primitives of the ontology (Point, Line, Angle, Curve, Wave, Enclosure, with the Circle as
Enclosure's ideal) are one generating set. Coarser sets reach the same space:

- **4a:** Point, Circle, Line, Wave: *Curve collapses into Wave, Angle collapses into Line*
- **4b:** Point, Circle, Line, Curve

The collapses are the informative part. A **wave is a periodic curve**; an **angle is two lines
meeting**. So these primitives are **not independent**: some are constructed from others under
composition (`provable-geometry.md` §1 derives both collapses as coarsenings of one partition).

**Therefore the sets are not bases. They are generating sets.**

That distinction is precise and it matters:

- A **basis** (vector space) has invariant cardinality: every basis of a space has the same size.
- A **generating set** does not. The same structure admits generating sets of different sizes, and
  minimality is a separate property from generation.

**The invariant is the generated structure, not the generators.** Different presentations, one
object, exactly as with group presentations, where the same group has many presentations with
different generator counts. This is the ontology's statement too: six is the size of the generating
set, never a limit on the space.

The cleanest statement of the position:

> **The primitives are real; the primitive *set* is a presentation. Counts vary because generating
> sets vary. What's invariant is what they generate — and that's characterized by symmetry, which
> is why the symmetry work is the load-bearing part.**

It also accounts for the base-N observation: **choosing Base 6 is choosing a presentation with six
slots**, which makes certain symmetry structures (octahedral, three binary axes) the natural fit and
opens specific mappings (the wiki's Elemental Combination Algebra). Base 4 gives a tetrahedral
presentation and different affordances. **These are different coordinate systems on the same
object:** useful tools, each one a view of it.

---

## 5. The dependency structure of the definitions

A comparison between geometry and meaning carries information only when both sides are fixed
independently. A semantic side written to mirror the geometric side has the match built in before
the comparison starts.

**The geometric definitions have a *dependency structure*, and that structure is a mathematical
fact:**

- A **point** is defined without reference to anything else
- A **line** is defined *using points*
- An **angle** is defined *using lines meeting*
- An **enclosure** is defined *using a closed curve*

That is a strict dependency ordering. Euclid did not choose it to match semantics: it is produced by
what the objects are.

**Now compare, independently:**

- **Aristotle:** substance is primary; quality and relation *depend on* substance
- **Vaiśeṣika:** *dravya* (substance) is primary; *guṇa* (quality) and *karma* (action) **inhere in**
  substance and cannot exist independently

**Two ontological traditions with no contact, both giving substance-first dependency orderings, and
the geometric definitions give the same shape.**

**This comparison is non-circular**, because both sides are fixed independently: Euclid's
definitional dependency graph is a fact about a text written for geometry, and the Aristotelian and
Vaiśeṣika dependency orderings are facts about texts written for ontology. Neither was constructed
to match the other. **Formalize both as partial orders and check for isomorphism.**

If they match, two ontologies written with no contact share the shape of the definitions' own order.
If they do not, the comparison shows where the orders part. **Either result is informative, and it
costs one careful afternoon.**

---

## 6. Next constructions

**Checkable now:**
1. **The dependency-order isomorphism test** above. Cheap, non-circular, informative either way.
2. **Coarse-grain WALS.** Evans & Levinson found surface diversity; universality predicts invariants
   appear only under coarse-graining. Nobody has looked.
3. **Do emergent protocols cluster into discrete classes?** Universality predicts *few classes*, not
   a continuum. Directly measurable with existing corpora (ELCC).

**Structural:**
4. **Distinctive feature theory (phonology)** is the closest existing analogue to "alternative
   primitive sets for one space": Jakobson, SPE and articulatory features decompose the same set of
   phonemes differently. Not yet read for this, and likely to have worked out the
   generating-set-vs-invariant question in a concrete domain.
5. **Formal Concept Analysis** builds concept lattices from object/attribute tables: a candidate
   formalism for "what's invariant across presentations."
6. **Minimal generating sets and presentation-invariants:** what *is* preserved across all
   generating sets of a structure? That is the mathematically precise version of "the primitives
   remain."

**Reframing:**
7. Use "Universal Grammar (cross-substrate)" explicitly, citing Christiansen & Chater and extending
   by one step. Supersede rather than sidestep.
8. Present Evans & Levinson's diversity finding as **supporting context**, with the coarse-graining
   prediction attached so the measurement can read either way.
