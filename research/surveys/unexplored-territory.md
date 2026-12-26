# Unexplored Territory — What's Available, What We've Never Touched, What Still Vexes

**Date:** 2026-08-01
**Question:** how much open research can we still draw on, which avenues give auxiliary
perspectives, and what remains hard?

**Scale:** this project has run perhaps 40 literature probes. The directly relevant literature spans
roughly fifteen mature fields and is measured in thousands of papers. **We have sampled, not
surveyed.** Every probe so far returned something that changed a decision, which suggests the
sampling rate is still far too low.

The frame is [the ontology](../../ONTOLOGY.md): the basis is the definitions, universal means the
universe itself, and meaning is what the relationships between definitions produce. The fields
below supply machinery, data and precedent around that basis. The conditions each source holds
under are recorded in [research-register.md](research-register.md) (the `-c` rows) and quoted where
they apply.

---

## PART I — Four probes just run, and what they returned

### 1. Abstract Meaning Representation (AMR): major prior art, and a stress test at scale

AMR is a directed-graph semantic representation: nodes are concepts, edges are labeled relations,
capturing "who is doing what to whom." Concepts come from PropBank framesets. **AMR 3.0 is an
annotated corpus of 59,255 English sentences.**

Two things matter here:

**(a) It meets our exact problem.** AMR permits **reentrancy**, the same concept taking part in
several relations, and this is documented as its central parsing difficulty, requiring "more
complicated algorithms and grammars." Reentrancy is our coreference/sharing problem. AMR handles it
with **variables** (`x / person` with later re-reference), the same technique CGIF uses and the same
one the IR decision landed on. A third independent confirmation.

**(b) An English stress test at scale.** ~59k human-annotated meaning graphs: attempt to express
each AMR structure in UWS, and log each one UWS does not yet express as the next construction to
add. That makes UWS-as-instrument a runnable experiment with tens of thousands of cases, on a corpus
built for other purposes, so the selection is not ours. Its conditions (register `D2-c`): an
**English-only corpus**, English predicate lexicon and English annotators, so its coverage is
English coverage, never a measure of universality.

**Also:** AMR is sentence-level; multi-sentence and document AMR is a known open problem. UWS's 2D
placement grammar may have something to offer there, since spatial layout is a natural carrier for
discourse-level structure that linear formats struggle with.

### 2. Gärdenfors' Conceptual Spaces: a second route to repair

This one reopens a conclusion that had been closed.

Gärdenfors' criterion: **"A natural concept is a convex region of a conceptual space"**: for any two
points in the region, everything between them is in the region too. The motivation is that if two
objects are both examples of concept C, anything between them on the relevant quality dimensions
should be as well. Prototypes fall out as the geometric centroid. And he argues **convexity is what
makes concepts learnable and communicable**: it "supports communication and interaction and thus the
negotiation of meaning between subjects."

**Why this matters for F-009:** the admissible region 𝒜 had been argued to be almost certainly
non-convex, so metric projection is multivalued, and discrete ontology-repair methods were
recommended in its place. That reasoning holds *as stated*: non-contradiction carves a non-convex
region, and a union of convex regions is not convex.

**It also opens a path set aside too quickly.** The **intersection** of convex sets *is* convex. So
if the invariant set is designed so that each individual invariant carves a **convex** constraint,
then 𝒜 is convex **by construction**, projection is unique, and the Hilbert projection theorem
applies. A design strategy, with independent cognitive-science motivation beyond mathematical
convenience. Its condition (register `E9-c`): convexity is relative to a choice of quality
dimensions and metric.

**Two routes to repair:** (a) discrete: pinpointing and minimal diagnoses, no geometry; (b) metric:
design invariants as convex constraints so 𝒜 is convex by construction. Route (b) is more
restrictive but yields a *unique* repair and connects to a serious theory of concepts. The two get an
explicit comparison.

*Adjacent thread not yet pulled:* "On convex decision regions in deep network representations,"
empirical work on whether trained networks exhibit convex concept regions. Directly relevant to
Phase 4.

### 3. Decipherment: the science nearest the founding scenario

The project's origin question: how would a mind with no shared biology read our notation?
Decipherment is the field that studies reading without a shared key, and its record is instructive.

Ventris cracked Linear B on **two conjectures**: that certain repeated words were Cretan place names,
and that **the underlying language was an early form of Greek**. Method: sign frequency and
positional analysis, plus comparison against the already-deciphered Cypriot syllabary.

The essential point: **he had to guess the language.** Success came from a known related script, a
known language family, and external anchors (place names). Computational decipherment today still
rests on "assumptions... including knowledge of the language family."

**And Linear A has been under study for 70+ years and remains unread.** It is not short of
structure. It is short of shared reference.

**What this sharpens for UWS and UL:** for a natural language, structural regularity alone did not
give decipherers the lexicon; a receiver needed shared *reference* as well as shared *form*, and a
compositional, regular notation stayed opaque to readers without that grounding. Its conditions
(register `F6-c`): recovery with **no spec, no teacher, no bilingual anchor**. For the founding
scenario, what a distant reader shares is the mathematics, and the meanings the definitions produce
(inside and outside, order, direction, ratio, containment, number) are grounded there (ONTOLOGY:
Meaning). How far that grounding reaches is the operative engineering question, not a philosophical
footnote.

### 4. Universal Networking Language (UNL): the closest precedent, and a record to learn from

UNL is the nearest historical analogue to this project, and it had not been read before.

Launched 1996 at the **United Nations University** Institute of Advanced Studies, Tokyo. A
declarative formal language representing semantic content, usable as an interlingua for machine
translation or as a knowledge representation language. Spun out to the **UNDL Foundation** in Geneva
(2001). **17 language centers worldwide.**

Its documented criticisms map almost one-to-one onto this project's own history and roadmap:

| UNL criticism | This project's counterpart |
|---|---|
| Semantic coverage gaps: idioms, cultural nuance, ambiguity | The D2 completeness challenge, and its patch-until-100% record |
| **English bias in the "Universal Words" vocabulary**: the "universal" vocabulary was not culturally neutral | Reading "universal" as human-wide. Here it means the universe, where the definitions carry no culture (ONTOLOGY: Universal) |
| No encoding for pragmatics: focus, speech acts | Exactly what Pass 2's performative-force extension added |
| "A colossal waste of resources and money" (contemporary reception) | How this work is received |

A UN-backed, 17-nation, multi-decade effort at a universal semantic interlingua ran into the same
walls this project keeps meeting independently. **Reading UNL's post-mortem carefully is probably the
single highest-value literature task remaining**: it is the closest thing to a controlled experiment
on whether this class of project can succeed, and on what breaks first. Its record is confounded
(register `D3-c`): interlingua design, being outcompeted by statistical and neural MT, governance and
scope are not separated in the sources.

---

## PART II — The map of what we have never touched

Ordered by expected value. None of these has been researched yet.

### First priority: likely to change decisions

| Area | Why it matters |
|---|---|
| **UNL post-mortem (deep)** | Nearest precedent, with a documented record; see above |
| **Cognitive Dimensions of Notations** (Green & Petre) | A **discussion vocabulary, not a measurement instrument** (`F5-c`), for *talking about notation designs*: viscosity, hidden dependencies, premature commitment, secondary notation. Directly applicable to UWS, and it would give UWS design decisions shared criteria |
| **Semantic Web / knowledge graphs in practice** | RDF, OWL, JSON-LD, schema.org, SHACL. Decades of industrial experience with exactly "typed graph + constraints + validation." SHACL in particular is a shipped constraint language for graph validity, arguably the Cure's check phase, already standardized |
| **Linguistic typology (WALS, Greenberg universals)** | Empirical cross-linguistic regularities from ~2,600 languages: what typology calls universal in human language, which the project had discussed without consulting. Universal in this work means the universe (ONTOLOGY: Universal) |
| **Mechanistic interpretability / representation engineering** | The Cure's nearest neighbours in current AI safety: probing, sparse autoencoders, activation steering, concept erasure. Needed both to position the work and to avoid duplicating solved problems |

### Second priority: strong auxiliary perspective

| Area | Why it matters |
|---|---|
| **Institution theory** (Goguen & Burstall) | A formal theory of "what is a logical system" and how to translate between them. Directly relevant to UL as the common target of many formalisms |
| **Sheaf theory / sheaf-theoretic consistency** | Formalizes exactly "when do locally consistent pieces glue into a globally consistent whole," which is the Cure's core question. Contextuality results (Abramsky) may bear on what inconsistency *is* |
| **Blissymbolics / AAC empirical evidence** | Decades of data on whether constructed pictorial notations are learnable, by whom, and where learners stall. The nearest empirical data for UWS learnability; named repeatedly, still to do |
| **SETI / METI message design** | Arecibo, Pioneer/Voyager plaques, Dutil-Dumas, astrolinguistics. Practitioners who have built messages meant to be read across substrates |
| **Lojban / Loglan** | A constructed logical language with an actual speaker community and decades of use data. Empirical evidence on whether humans can use a logically designed language fluently |
| **Concept drift detection (ML)** | The Cure's *detect* phase. An established literature not yet opened |

### Third priority: worth knowing, lower urgency

Wilkins' *Real Character* (1668) and the history of philosophical languages · Discourse
Representation Theory · semantic parsing beyond AMR · conceptual blending (Fauconnier & Turner) ·
image schemas (Lakoff & Johnson; the wiki invokes these without citing the literature) · force
dynamics (Talmy) · Wierzbicka's NSM primes (cited, not yet researched) · code biology (Barbieri) ·
Deacon's *Incomplete Nature* · applied category theory (Fong & Spivak) · runtime verification and
monitors · abstract interpretation and Galois connections · notation design history in mathematics

### The remaining wiki frontier

~25 UL-adjacent wiki pages surfaced in the original crawl and were not fetched: Semantic Operator,
Semantic Noether Principle, Semantic Conservation Law, Semantic Category, Semantic Morphism, Semantic
Observer, Semantic Agency, Semantic Consciousness, Semantic Hilbert Space (partially), Semantic
Action Principle, and the phonetics branch (Semantic Acoustic Correspondence, Vocal Semantic
Correspondence, Signal Manifold, Articulatory Polytope). The phonetics branch matters most: it is the
sound rendering of the structure (ONTOLOGY: sound and touch are other renderings), and this repo has
no counterpart yet.

---

## PART III — The gaps that genuinely vex

What remains hard after all of the above. These are problems to build, not literature to read.

### 1. The grounding problem

Decipherment appears to say plainly that **structure without shared reference is unreadable**, and
this is where its conditions (`F6-c`) apply: decipherment is recovery with *no spec, no teacher and
no bilingual anchor*, while UWS ships with a specification and a teacher. What survives is weaker:
shared reference helps a great deal when there is nothing else. Linear A is structurally rich and,
after 70+ years, unread.

For a mind that shares no biology, culture or referential world with us, the ontology's answer is
the definitions: a reader anywhere the mathematics is the same constructs the same symbols, and the
same relationships produce the same meanings there (ONTOLOGY: Universal, Meaning). Changizi grounds
the marks perceptually, in human visual systems shaped by *terrestrial* natural scenes; that belongs
to renderings for that eye, and it does not carry over to a mind with different sensors. **The next
construction:** an account of what the relationships between definitions carry to such a reader,
and how far it reaches beyond inside and outside, order, direction, ratio, containment and number.

### 2. What *is* a semantic invariant, concretely?

The Cure needs invariants. Named so far: identity preservation, containment stability,
non-contradiction. **The next construction is to write the first of them as a checkable predicate
over the IR.** That gives the Cure its check phase, distinct from the existing graph validator;
[who-has-our-problem.md](who-has-our-problem.md) §2 proposes inferring candidates Daikon-style: Daikon
reports likely invariants, a candidate generator whose every proposal is then checked against the IR
(research register E6-c).

### 3. What is drift, operationally?

The Cure *detects drift*. Still to build: an operational definition, a measurement, a threshold and
an example. "Semantic drift" is doing a lot of unexamined work.

### 4. Empirical contact

As of this survey every result in this repository was analysis. **No experiment had been run:** no
legibility test, no learnability trial, no confusion matrix, no causal-efficacy trial, no drift
detection on a real system. The strongest outside data the project held (Changizi) were another
team's. The AMR corpus and the Blissymbolics AAC literature are both routes to the first
experiments, ready to use.

### 5. Decisions still open that block work

The two repair routes (discrete vs. convex-by-construction) need an explicit comparison:
straightforward work, waiting to be done.

### 6. The two-property problem

The repo and the wiki carried one project on two surfaces, with no sync mechanism, no shared
glossary, and different standards of evidence. That has already let statements migrate between them
unchecked once, and nothing yet prevents a second time. The ontology now gives both surfaces one
frame; a sync path between them is the next construction.

---

## Bottom line

**Availability is not the constraint.** Every field named above is mature, open and mostly free to
read. The constraint is that this project has repeatedly theorized in domains where empirical and
formal literatures already exist, and each time those were finally read, the literature either
solved the problem (ontology repair, e-graphs, refinement types), sharpened it usefully (Gärdenfors,
term-graph confluence), or showed an earlier attempt and where it stopped (UNL, Linear A).

**The pattern is consistent enough to be a working rule: check the literature before theorizing,
not after.** On current evidence the expected value of one hour of literature search exceeds one
hour of derivation by a wide margin.
