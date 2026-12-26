# Source Critique — Where the Literature Doesn't Transfer, and Where an Earlier Reading Went Past Its Conditions

**Date:** 2026-08-01
**Motivation:** the previous cycles adopted findings from ~15 fields quickly, on the sound principle
that checking the literature beats deriving from scratch. Each of those literatures was built to
answer a *different* question, on a *different* population, under assumptions that may not survive
transfer. This document gives the sources the same adversarial reading the repo and the wiki had
already received.

**Result: five findings had been read past their reach (the table at the end), one of them very
close to the path UNL's record documents (§2).**

The ontology keeps the basis of the work in the definitions ([ONTOLOGY.md](../../ONTOLOGY.md)).
Literature about human perception, human languages or human symbol use is data about those subjects;
this document asks, source by source, how far each set of data reaches.

---

## The general pattern

Each source answers a question of the form *"does X work for population P under conditions C?"* It
had been read as *"is X true?"* The gap between those is where unforeseen bias lives, and the
original teams had no reason to guard against it, because our use case was not theirs.

---

## 1. ISO pictogram comprehension: reference to objects, not structure

**What was tested:** comprehension of *safety pictograms* (fire equipment, prohibition signs,
hazard warnings) by naive adults, one-shot, out of context.

**First reading (F-012):** pictures do not carry their meaning to a first-time reader, so UWS's
primitives need teaching.

**How far the data reach:**

- **Reference and structure are different things.** A fire-extinguisher pictogram has to convey an
  *arbitrary institutional referent*: a specific object embedded in specific fire-safety
  conventions. UWS primitives carry something else: what their definitions and relationships
  produce. A closed run gives inside and outside, position along a run gives order, a run whose two
  ends differ gives direction, and how two features stand gives containment, contact and crossing
  (ONTOLOGY: Meaning). The 45% figure for fire-action pictograms may well be a fact about
  **culturally specific referents**, not about whether a line between two marks reads as "these are
  connected."
- **Data in the other direction.** Basic spatial-diagram readings (containment as membership, an
  arrow as direction, proximity as association) are robustly understood with little instruction.
  That is the register UWS works in.
- **One-shot testing vs. system learning.** Pictograms are tested in isolation. A notation is
  learned as a *system*, where primitives reinforce each other and compositional regularity does
  work that isolated symbols do not. A different learning curve, not measured here.
- **Selection effect.** ISO comprehension studies are run on symbols *already suspected of being
  problematic*. Unproblematic symbols do not generate studies.

**Reading at that reach** (research register F3-c): pictures do not carry **referential** meaning for
arbitrary, culturally embedded objects to a first-time reader. Whether readers recover **structural** meaning without teaching is a
cheap experiment, still to run.

**F-012 takes this reach (F-012a).** The taught-notation reading rests on other grounds (music
notation, system-level learning).

## 2. AMR as a benchmark: an English stress test

**What it is:** 59,255 annotated sentences. **All English.** Built on **PropBank**, an English
predicate-argument lexicon. Annotated by English-speaking annotators with known inter-annotator
variability. Sentence-level by design.

**First proposal:** use it as UWS's expressiveness benchmark at scale.

**What it measures:** whether UWS can express *English sentence semantics, as carved by an English
predicate lexicon, as judged by English-speaking annotators.* Passing it shows English
expressibility. Universal, in this work, means anywhere the mathematics is the same (ONTOLOGY:
Universal), and no human-language corpus measures that.

**This is the path UNL's documented record shows:** "English bias in the Universal Words ...
hinders accurate representation of non-Indo-European linguistic elements." That line had been
quoted approvingly two cycles earlier, just before the AMR proposal walked the same way.

**Reading at that reach** (research register D2-c): AMR, an English-only corpus with an English
predicate lexicon and English annotators, is useful as a *stress test* (does UWS hold up on
structures someone else designed?). Any coverage figure is reported as *"English coverage"*, with
a non-English counterpart beside it: Chinese AMR and other cross-lingual AMR efforts exist and are
next to check.

## 3. Concept drift detectors: supervised by design

**First reading:** the detection machinery (ADWIN, CUSUM, Page-Hinkley, DDM) transfers off the shelf.

**What the detectors need:** **DDM monitors classification error rate, so it requires ground-truth
labels.** Most classical drift detectors are supervised: they detect drift by watching performance
degrade against known-correct answers. The Cure has **no oracle**. Nothing says "this representation
is semantically correct," which is the whole reason the invariant approach exists.

Second, concept drift assumes a **temporal data stream**. Semantic corruption may be **static**: a
representation can be internally inconsistent right now, having never drifted.

**Reading at that reach:** unsupervised, distribution-based detectors (ADWIN-style windowing over an
internally computed quantity) may transfer *if* a scalar semantic-health measure can be defined. The
supervised majority of the field does not transfer. The gap is narrower than first implied.

## 4. Gärdenfors convexity: a possible Zadrozny-style vacuity

**First proposal:** design invariants as convex constraints so 𝒜 is convex by construction,
restoring unique projection, with Gärdenfors' "natural concepts are convex regions" as independent
motivation.

**What convexity depends on:** convexity is **a property of a concept relative to a choice of
quality dimensions and metric**, not of the concept alone. Given freedom to choose the embedding, a
very wide class of sets can be made convex. So "natural concepts are convex" risks being
*near-vacuous without independent constraints on the space*.

**This has the same structure as Zadrozny.** Compositionality constrains nothing without
extra-mathematical naturalness conditions; convexity likewise constrains nothing without independent
grounds for the quality dimensions.

Gärdenfors' criterion is also **normative/definitional**, a proposal for what should *count* as a
natural concept, not an empirical finding. The empirical question (do trained systems exhibit convex
concept regions?) is live.

**Reading at that reach:** the convex route is still worth comparing, and its advantage *depends on
justifying the quality dimensions independently*, which is as hard as the problem it was meant to
solve.

## 5. Decipherment: the founding scenario and the practical notation

**First reading:** structure without shared reference is undecipherable, so UWS's readability
premise is in question.

**What decipherment is:** recovering meaning **with no specification, no teacher, no bilingual
anchor, and a dead author**: the hardest case there is. UWS ships with a specification, a lexicon
and (per the taught-notation reading) a curriculum. The analogy binds only where those are absent.

**Where it bears most:** the *founding scenario*, a mouth-less alien intelligence reading UWS cold,
has no specification and no teacher. What that reader shares with the writer is the mathematics. In
the ontology, meaning is what the relationships between definitions produce, the same wherever the
construction is (ONTOLOGY: Meaning), so such a reader may re-derive the structure where a decipherer
has to recover a lexicon. Decipherment's record measures lexicon recovery; how far re-derivation
reaches is the founding scenario's own question. For the practical notation, shipped with a spec and
a curriculum, the analogy largely drops away.

**Other explanations for Linear A, not weighed at first:** the corpus is small and dominated by short
administrative texts (a sample-size problem, not a principle), and the underlying language may be an
isolate with no surviving relatives: a *lexical recovery* problem specific to natural language, which
a designed notation with a published lexicon does not have.

## 6. UNL: attribution is confounded

The criticisms are real, and the English-bias lesson transfers. But **why** UNL did not take hold is
confounded across at least four causes that the sources do not separate:

1. Interlingua is conceptually inadequate (the lesson first drawn)
2. **It was outcompeted.** UNL launched in 1996; the entire MT field moved away from interlingua
   because statistical and then neural direct translation performed better. That is an *economic
   and competitive* outcome, not a conceptual one.
3. Governance, funding and institutional structure
4. Scope: it had to handle idiom, register and cultural nuance because it was translating *human
   text*. A notation aimed at structured machine-to-machine content carries none of that burden.

**Reading at that reach:** UNL is a serious precedent to learn from, and "interlingua is impossible"
is not what its record shows. The transferable lessons are narrower: English bias in a "universal"
vocabulary is a real and recurring trap, and pragmatics resists this class of representation.

## 7. Music-notation reform: an extreme incumbent case

The "better notation is not adopted" finding comes from attempts to displace **Western staff
notation: ~1,000 years of investment, every extant score, all pedagogy, and instruments physically
designed around it.** That is close to a maximal network-effect case.

**UWS is not in that position.** There is no dominant incumbent notation for compositional semantic
structure in machine-readable exchange; the closest occupants (RDF, AMR, CGIF) are partial and
non-dominant. The lesson "being better doesn't win" applies to *replacement*, and far more weakly to
*creation in an unserved niche*.

**F-013 at this reach (F-013a):** adoption is a first-class problem; the music-notation data come
from displacing an entrenched standard, a harder case than creating something in a niche without
one.

## 8. SHACL: the language, not the content

SHACL was designed for **RDF data-quality validation under an open-world assumption**: checking that
published data conforms to expected shapes. Two mismatches:

- **It presupposes a curated shapes graph.** Someone must author the constraints. *That is the
  problem still to build*: what the semantic invariants are. SHACL supplies the language, not the
  content, and adopting it leaves the hard part where it was.
- **Open-world assumptions.** RDF is open-world; the Cure likely wants closed-world semantics.
  `sh:closed` exists, but it works against the grain of the substrate.

## 9. Sheaf/contextuality: built for a specific structure

Abramsky–Brandenburger's framework is built for **quantum measurement scenarios**: measurement
contexts, outcome distributions, empirical models as probability tables.

- It requires a genuine sheaf structure: a **cover** on a base space. What plays the role of the
  measurement cover for a semantic representation is **not obvious**, and the apparatus has nothing
  to act on without it.
- Contextuality is a **specific and strong** phenomenon. General semantic inconsistency may be
  broader and less structured than what H¹ detects, so the formalism could be at once too narrow
  (missing ordinary contradictions) and too demanding (needing structure not yet supplied).

**Reading at that reach:** still the best structural *analogy* found, and the gap between analogy and
application is larger than first represented. The first real test is whether the IR admits a natural
cover at all.

## 10. Cognitive Dimensions: a discussion framework, not a metric

Green and Petre's framework was designed for **individual humans interactively using programming
notations on desktop tools, pre-2000**. Two conditions:

- It is explicitly a **discussion vocabulary, not a measurement instrument.** It structures an
  argument about a design decision; it does not settle one by number.
- Several dimensions (viscosity, premature commitment, progressive evaluation) presuppose a **human
  editing a notation interactively.** If UWS's primary use is machine-to-machine exchange, those
  dimensions largely drop away, and the framework's reach narrows sharply.

## 11. Changizi: about form, not meaning

The same transfer check, applied to the strongest outside data the project had:

- It measures **topological contour statistics**: which configurations of strokes (what touches
  what, the connectivity grain) are frequent and easy to see and tell apart. It says nothing about
  whether a shape conveys its **meaning**. It had been used to ground the choice of marks, and what
  it supports is **legibility** rather than semantic transparency: how well a rendering suits one
  kind of eye. Meaning comes from the definitions and their relationships (ONTOLOGY: Meaning).
- Every one of its 100+ symbol sets is **human**, produced and read by one visual architecture,
  shaped by *terrestrial* scene statistics. It is convergence within a single perceptual system.
- **Survivorship:** only symbol sets that survived and were recorded are in the sample.
- A mild circularity: human eyes evolved for natural scenes; humans made symbols for human eyes;
  the symbols match natural-scene statistics. True, and less deep than it first sounds.

## 12. Linguistic universals: the field states its own conditions

WALS-based typology has well-known **sampling bias**: uneven coverage skewed toward well-documented
(often colonially contacted) languages, with genealogical and areal clustering. Some "universals" may
be artifacts of feature coding. The field says all of this itself, so the takeaway is methodological.
Typology's universals are statistical statements about human languages; universal in this work is a
mathematical statement, anywhere the mathematics is the same (ONTOLOGY: Universal). The two measure
different things.

---

## Consolidated readings

| # | First reading | Reading at the source's reach |
|---|---|---|
| 1 | Pictures do not carry comprehension | They do not carry **reference** to arbitrary objects; **structural** meaning is untested and cheap to test |
| 2 | AMR gives UWS a benchmark | It gives an **English** stress test; read as universality, it repeats UNL's path |
| 3 | Drift detectors transfer off the shelf | Mostly **supervised**, needing an oracle the Cure lacks; only unsupervised windowing may transfer |
| 4 | Convexity by construction rescues metric repair | Only with independently justified quality dimensions: the same underdetermination as Zadrozny |
| 5 | Decipherment puts UWS readability in question | It bears on the **founding scenario**, where the reader shares the mathematics; for a notation shipped with a spec and curriculum it largely drops away |

**Also read at their reach:** UNL's outcome is confounded with being outcompeted by statistical MT;
the music-notation lesson is about *displacement*, not creation; SHACL supplies language, not
invariants; sheaf theory needs a cover still to be found; Cognitive Dimensions will not settle
questions by number.

---

## The meta-lesson

The rule adopted last cycle, *check the literature before theorizing*, is right, and it produced real
results. It has a trap of its own: **adopting a finding at the confidence level the source states,
rather than at the confidence level that survives transfer to our question.**

Every source above is competent work. None of it was designed for us. The discipline to add is a
transfer check: *what population, what conditions, what question, and does our case sit inside
them?* On the evidence here, roughly a third of what was imported needed its conditions stated on
first inspection.
