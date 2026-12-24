# What UL Enables — the capability surface

**What Universal Language makes possible, what it could be used for, and exactly which of those is
available now.**

This file answers the question a reader asks first: *what would I be able to do with this, and why
should I spend effort on it?* (`ONTOLOGY.md` is the frame, `README.md` states the contract,
note `052` the purpose, `053` the deployment architecture.)

---

## How to read it

Every capability below is written as *given this, you get that*, and each entry names:

- **Needs**: the register entry it rests on, with what that entry is built from (a note's
  argument, a script that computes it, or a prediction ready to test).
- **Reach**: where the capability ends, as the constraint that shapes it.

**Some are available today, and marked so.** The rest are next constructions, each tied to the
entry that would open it.

---

## 0. First: universal means the universe

Read it as *the universe*, and the whole capability surface comes into view.

> **Universal means the universe itself: anywhere the mathematics is the same.** A property is
> universal iff it is invariant across every region of reality in which the mathematics is the
> same. The object shared is **the map of all possible symbolic geometry**, the classification of
> symbolic-geometric forms up to admissible transformation, rather than any notation or list drawn
> from it.

`ONTOLOGY.md` · `catalog.yaml#1.0-D629PJP8-6KJ8TNV2` (owner ruling 2026-10-14), with the
entries worked in note `064` beside it.

Three consequences worth having in hand before reading further:

- **The receiver is not assumed to be human, or alive, or to share any history with us.** It is
  assumed to compute, and to inhabit a region where the mathematics is the same. Every capability
  below is written for that reader.
- **The shared object is not transmitted: it is re-derived independently at both ends.** That is
  what sets this apart from the Kind-A constructed-language projects
  (`catalog.yaml#1.0-6KD7KCVX-KJTLVL77`): Leibniz, Wilkins, Solresol and Blissymbolics each offered a
  notation to be *learned*, and none reached universal use across three centuries (`F-026`). This
  one asks to be *recomputed*.
- **Human results sit beside the mathematics, not under it** (`catalog.yaml#1.0-99C8VC8C-X7P5VX9X`,
  argued in note `064`). The Munduruku core-geometry results and the primate dissociation stay true
  and stay cited: a sample of size one of what the mathematics produces in one kind of reader. The
  basis is mathematical.

**The space is generated, and a draft of it exists.** Every possible symbol is in it by
construction (`ONTOLOGY.md`). The companion site's atlas sets the space out along **twenty axes**:
ten for a single figure (mark, rotation, reflection, scale, count, frequency, amplitude, phase,
taper, chirp) and ten for a figure pair (A, B, separation, bearing, relative rotation, relative
scale, reflect-B, and B's frequency, amplitude, phase). Its combination orbits are enumerated at
the atlas's own grain and sampling; the cells still open are marked open rather than filled, so the
frontier is mapped cell by cell.

---

## 1. The surface, at a glance

| | Capability | Needs | Now |
|---|---|---|---|
| **1** | Structured notation for inter-agent exchange | nothing: it is built | **available now** |
| **2** | Diagnostic instrument: locate any notation in the space and read off its reach | `catalog.yaml#1.0-6V79D5NP-9TLPP69K`, note `049` | **available now** |
| **3** | Measured convention cost for a channel | `catalog.yaml#1.0-L9PPD69X-DX2JCXCT`, ℤ/2 machine-checked | **available now, partial** |
| **0** | **An anchor that survives its source being discredited** | `catalog.yaml#1.0-J9CDNPJK-LPV9TP2N` (argued in note `074`) + `catalog.yaml#1.0-6DP7LKKL-76VX5TVL` (computed by `tools/check-redundancy.rb`) | **available now, measured** |
| **4** | Drift detection against a re-derivable anchor | `catalog.yaml#1.0-7PX2VKVP-JTDPK66P` (machine-checked, in the Fisher–Rao model) | mechanism proved; build next |
| **5** | A quantitative integrity budget | `catalog.yaml#1.0-7P289DT9-25KLJ55K` (machine-checked, in the Fisher–Rao model) | bound proved, not yet applied |
| **6** | Communication with no prior contact | `catalog.yaml#1.0-KKD5J7C7-N79N892N` (argued in note `064`) + every row of the convention table derived | open: the next construction |
| **7** | A checkable convergence target for learned representations | a canonical chart | open |
| **8** | Interoperability with no standards body and no owner | parameter-freeness, partly measured | open |
| **9** | Execution where invalid transformations do not run | `catalog.yaml#1.0-NP7JP8JJ-KXD6L6T2` (working definition, note `052`) | substrate exists |
| **10** | Alignment by format acquisition | `catalog.yaml#1.0-JXT2TKN5-P2LTC2JN` (a prediction, note `052`) | **ready to run** |

---

## 2. Available now

These need no universality result at all. They stand on what is built.

### 1 · A structured notation for inter-agent exchange

A composable geometric notation with a working implementation: parser, validator, composer,
renderer, combinatorial-map reduction, WASM bindings, MCP server (`ul-forge/`; run `cargo test`).
Usable as an unambiguous intermediate representation between agents the way any well-designed
schema is usable.

**Needs**: nothing. It is code. **Reach**: engineering value, and it stands on its own.

### 2 · A diagnostic instrument for other notations

Given the map of the space, an existing notation can be located on it by construction, and its
reach read off precisely: which regions of the space it has constructions for, and where that
reach ends. Note `049` ran this historically across human notations for writing, mathematics and
music, and the finding was sharp: **each one's reach ends at a specific, locatable edge, and none
covers the whole space.** The recurring edge is a hard-coded stepping of a continuum, which the
rotation-based system does not carry.

**Needs** `catalog.yaml#1.0-6V79D5NP-9TLPP69K`, note `049`. **Reach**: adoption is its own question (`F7-c`): the
music-notation evidence concerns displacing incumbents, and the edge it identifies is
representational.

### 3 · A measured convention cost

The convention table turns "how universal is this channel" from a yes/no into arithmetic. Current
reading: **marks to map = ℤ/2, proved and machine-checked**: one bit of chosen convention, with a
bootstrap route. A set of n arbitrary labels instead costs **Sₙ** (n! orderings). The same trade is
shown numerically in an unrelated field: Other-Play's lever game pays 0.11 for the symmetric choice
against 0.9 for a worse-but-identifiable one.

Under `catalog.yaml#1.0-KKD5J7C7-N79N892N` that ℤ/2 is a **measured bound**: the syntax layer's whole
residue is one bit.

**Needs** `catalog.yaml#1.0-L9PPD69X-DX2JCXCT` (the program's chosen definition of universality, note `050`)
and the ℤ/2 result (machine-checked). **Reach**: marks to map. The map-to-meaning row is open and
**unbounded**; it is item 6 below.

---

## 2b. The one that matters most if you are deciding whether to care

### 0 · An anchor that survives its source being discredited

**The scenario this program is for.** Something load-bearing is exposed and abolished: an
institution, a tradition, a principal, a lab. The loud question is *"was it true?"* The question
that decides what happens next is **"what do we anchor to now?"**

**There are two kinds of anchor, and conflating them is the trap.** An *authority anchor* is held
in a source: true because X says so. It is **revocable**: discredit X and everything downstream
falls at once, because none of it was independently checkable. A *derivation anchor* is held in
re-derivability; discrediting anyone leaves it standing, and only a derivation shown to be in error
moves it, which anyone can check, including those who would rather it held.

> **The size of the void is not a fact about the collapse. It is a fact about how much had been
> held by authority rather than by derivation**, fixed in advance by how the corpus was built.

**This is measured here.** Two instruments, one question at two scales:

- **Locally**: `ruby tools/check-redundancy.rb`. A field is *pinned* when no single-field
  corruption of it is consistent with the rest of its entry, so the artifact catches the corruption
  **with no oracle and no source to trust**; `ruby tools/stats.rb` reports the pinned fraction live.
  Pinning is redundancy and redundancy costs capacity (`catalog.yaml#1.0-7P289DT9-25KLJ55K`), so this is a
  **code rate**: a higher number is not automatically better.
- **Globally**: `ruby tools/blast-radius.rb ENTRY-ID`, or `--census`. If this falls, what falls with
  it? `--census` maps which entries are load-bearing and which rest on a premise still being tested:
  the register's dependency structure, made visible.

**Why it must exist before the collapse.** A void is never filled by nothing: it is filled by
whoever is standing there when it opens, at speed and at low standards. An anchor of this kind is
built before the emergency, never during it; it has to be checkable already, or it arrives as one more
contender indistinguishable from the thing that just fell. And the fallout set is computable only
if the dependency structure was recorded while things were calm.

**What it does for decisions.** It anchors truth and leaves values to its readers
(`catalog.yaml#1.0-CPC9L862-6L9DT9LL`). Mathematics anchors what is true, never what to do. What it supplies is
that **disagreement becomes decomposable**: minds in conflict normally cannot tell whether they
differ about facts, definitions or values, and a format whose first two layers are re-derivable
isolates the remainder as genuinely about values. That leaves the disagreement to its owners while
keeping it from being manufactured by vocabulary mismatch or hiding inside an apparent factual
dispute.

So, to *"whose direction do we take?"*: **none, and you do not have to pick one.** Avoiding chaos
needs a shared checkable substrate, not an authority. That is the whole of **an anchor that is not
a ruler**, and the sense in which this work bears on a benevolent future: not by encoding good
values, but by removing the structural necessity of obedience from the act of agreeing.

Full argument and its reach: note `074`.

---

## 3. Proved mechanism, ready to build

Machine-checked mathematics, exact in the Fisher–Rao model (note `064`).

### 4 · Drift detection against a re-derivable anchor

**The capability.** A system carrying a derivable format can compare its current state against a
*re-derivation* rather than against a stored baseline.

**Why that distinction is the whole point.** A stored baseline drifts with you. This repository
recorded the pathology at note `007`: semantic drift measured against a maintained baseline is
undetectable under common-mode drift. A re-derivable anchor is immune to exactly that, because it is
recomputed from mathematics on each comparison and has no state to drift. **This is the structural
advantage over every monitoring approach that keeps a reference copy**, and it is why
"re-derivable" appears in the entry rather than "canonical".

**Why it needs the format to be discrete, which is proved.** Detectability requires inadmissible
states. If every state is admissible, every drift lands on an admissible state and nothing is
detectable: for any detector, by what "every state admissible" means. A positive correction radius
therefore requires a uniformly discrete admissible set, and on a compact space, a finite one.

**And it lands on the repository's own central object.** UWS's fixed point under coarse-graining is
the **combinatorial map**: discrete, reached by several independent lines, none aimed at the Cure.
So the notation's discreteness is not a convenience: it is the property without which no
comparator exists at all.

**Needs** `catalog.yaml#1.0-7PX2VKVP-JTDPK66P` (machine-checked:
`verify/fisher-rao-capacity/check.py`, checks D and E). **Reach**: the quantitative form is
exact in the Fisher–Rao model; the qualitative statement is model-independent. Chentsov's theorem
fixes the *metric* once a statistical manifold is given, so the next step is the manifold itself.
`semantically_equal`, the comparison primitive this runs through, is the longest-standing
engineering item, and a well-defined build.

### 5 · A quantitative integrity budget

**The capability.** For a target drift tolerance ρ, the admissible vocabulary is bounded by the
packing number at separation 2ρ. That turns "detect and repair drift" into *"detect and repair drift
of magnitude ≥ ρ over an admissible set of size at most N(ρ)"*: a specification that can be checked
against, which `research/cure/purpose-anchoring.md` §6 records the Cure as needing.

**Three results behind it**, all machine-checked (`verify.py`):

- **Separation is a bounded resource.** The Fisher–Rao manifold has **diameter π for every number of
  symbols n**. Enlarging the representation buys no separation. An independent route reaches the
  same ceiling: the Construction-A lattice bound `min(d,4)`; a code of distance 6 still yields
  minimum squared norm 4, computed by enumeration rather than cited.
- **At maximum radius, capacity is exactly n**: the n point masses. Proof, not measurement:
  `d = π ⟺ disjoint support`, and n outcomes admit at most n disjoint nonempty supports. *The
  maximally drift-resistant admissible set is the classical, non-superposed, discrete symbol set.*
- **Capacity rises only as the radius falls**, monotonically.

**What this reframes.** Two Cure hazards the companion wiki lists, *Invariant Under-Specification*
("the Cure cannot detect what its invariants do not define") and *Fixed-Point Locking*
("expressivity collapses"), are **the two ends of this one curve**, not independent hazards. So
the work is not to "specify the invariants correctly": there is no correct point, only a budget
to spend (`catalog.yaml#1.0-6P9CLNLJ-N2XLPP8N`, argued in note `064`).

**Needs** `catalog.yaml#1.0-7P289DT9-25KLJ55K` (machine-checked, in the Fisher–Rao model). **Reach**: **the
budget bounds the geometry, not the adversary.** It leaves open whether an adversary can find a
point inside the admissible set that passes every check while meaning something else. That is
*Structural Equivalence Exploits*, deceptive alignment restated, the hazard that matters most, and
the frontier named in §5.

---

## 4. Open, and this is where the value is

### 6 · Communication with no prior contact

**The capability.** Two systems that have never interacted, share no history and cannot negotiate
establish a channel because **both derive the same classification independently**. Not a protocol
handshake: there is no round trip to make one. The shared object is reconstructed at both ends from
mathematics each party already has.

This is the capability the whole program is named after, and it is the one that is genuinely open.

**Needs** `catalog.yaml#1.0-KKD5J7C7-N79N892N` (argued in note `064`) **and every row of the
convention table derived**; the map-to-meaning row is open and unbounded today.

**Reach, the sharpest in this document.** **A shared map is necessary, and more is needed.** Two
minds may share the classification exactly and still not communicate, because sharing the map does
not fix which part of it either is pointing at. Universe scope is a result about the *syntax
layer's domain*; the semantics is a further construction. Reference needs physics (route M3). The
three routes under work are M1 exemplification (the mark *instantiates* what it denotes: a closed
curve doesn't depict enclosure, it encloses, and Jordan certifies it), M2 operational (meaning as
behaviour; the substrate exists: interaction nets, Turing-universal, strongly confluent) and M3
indexical. See note `051`.

### 7 · A checkable convergence target for learned representations

**The capability.** Independently trained models already converge *"toward a shared statistical
model of reality"* (Platonic Representation Hypothesis): implicitly, with no anchor, so drift is
silent. A derived canonical frame would make *"are these two systems representing the same thing"*
a **measurement against a fixed object** rather than a correlation between two moving ones.

Today that question is answered with CKA, SVCCA and similar pairwise similarity measures: they
compare two representations to each other, with no canonical frame, so nothing says which one has
moved. **A re-derivable frame is a third point of reference, and that is the difference between a
similarity score and a measurement.**

**Needs** a canonical chart: the open question behind `catalog.yaml#1.0-5672LNL6-D8JX9T7L`.
Two distinct fixed points (`catalog.yaml#1.0-TTXXXCKL-PC97KJP9`) is normative here: name which fixed
point you mean.

**Reach**: convergence of representations is one axis and agreement about values another, and an
explicit target leaves open whether convergence is wanted. See §5.

### 8 · Interoperability with no standards body

**The capability.** Every shared format in use is a negotiated standard: someone holds authority,
and the standard can be captured, versioned, deprecated, or lost with its institution. A *derived*
format has no owner, so nobody can capture it, and it lasts as long as the mathematics does.

For settings where that difference is structural rather than cosmetic (long-lived archives,
messages with no expectation of a reply, multi-agent systems with no coordinator, any continuity
requirement that outlives institutions), this is the practical form of universe scope. Note `053`
makes it a design constraint: **the Voyager constraint**. Assume nothing survives but copies of the
artifact, with no maintainers and no authority to consult, so every load-bearing element works
air-gapped from its authors. The repository is built as a worked instance of its own protocol
(`catalog.yaml#1.0-V2DPJPJX-6868J7XD`), which is why it ships checkers and tests rather than assurances: the
credibility layer is meant to be *run*, not believed.

**Needs** parameter-freeness: partly measured (ℤ/2 at the syntax layer). **Reach**: freedom from
authority is a property of the *format*; adoption is its own question (`F7-c`).

### 9 · Execution where invalid transformations do not run

**The capability.** Move invariant-checking from *after* execution to *into* it, so a
transformation that breaks an invariant does not execute at all rather than being caught
downstream: a type system over meaning rather than a monitor on behaviour.

The substrate exists and was not built for this: **interaction nets** are Turing-universal and
strongly confluent, their agents are rotations with a marked dart (read in a primary source), their
label residue compresses to **a set of three labels**, and the discipline is **linear**: explicit
erase and duplicator, no free copy and no free delete. That linearity is what "Quantum" names in
UQPL: a resource discipline the operational substrate already enforces, rather than a statement
that meaning is physically quantum.

**A result worth knowing before building:** UQPL as specified is **provably not Turing-complete**
(`research/cure/purpose-anchoring.md` §4.3), and §4.4 argues that is the *right* choice for the Cure,
because checking is then decidable. A safety layer you cannot evaluate is not a safety layer. **That
constraint is a feature; keep it.**

**Needs** `catalog.yaml#1.0-NP7JP8JJ-KXD6L6T2` (working definition, note `052`). **Reach**: structural
validity is one axis and value alignment another; a fully invariant-consistent system may still
optimize for anything.

### 10 · Alignment by format acquisition: ready to run

**The capability.** Learning a language installs a representational format. This is documented:
speakers of absolute-frame languages encode *nonverbal* memory in absolute coordinates. If a format
whose elements are the universe's invariants is acquired, the prediction is that the universe's
coordinates come with it: **a Universal Perspective/Perception enabling language.**

**Scoped before it was written, and the scoping is the reason to take it seriously.** The
far-transfer literature sets aside "general cognitive purification" (*"far transfer remains a
chimera"*), and that reading was taken in **before** the thesis was written, not after it was
challenged. What the thesis holds is **format-scoped** alignment over UL's domain: space, structure,
relation, computation. Plus one prediction: by the very common-elements theory that set formal
discipline aside, a language of *universal* elements is the best case for broad transfer. **That is
a prediction, ready to test.**

**Needs** `catalog.yaml#1.0-JXT2TKN5-P2LTC2JN` (a prediction, note `052`). **Reach**: this is format
alignment: systems that share a format can check each other's representations, and what each one
values stays a separate axis (orthogonality thesis).

**This is the first experiment that touches the purpose, and it is runnable today on humans and on
models.** If you are looking for the highest-value unblocked work in this repository, it is this.

---

## 5. The constraints that shape the surface

Stated plainly, so each capability above is used at its true size.

- **Representation, not objectives.** A shared format shapes how systems *represent*; what they
  *pursue* is a separate axis (orthogonality).
- **Deception is its own frontier.** Structural Equivalence Exploits (valid structure, inverted
  semantics) sit outside what any geometric budget measures. The best available answer is not
  geometric: a credential performable once is cheaper to counterfeit than a practice that must be
  re-enacted continuously under conditions the performer does not control. The Cure as specified
  (Encode → Check → Detect → Repair → Reconstruct) is a **snapshot** check. **This is the sharpest
  unworked lead in either corpus.**
- **The map is shared; a chart of it is chosen.** Parameter-freeness of the classification says the
  map is shared, and the choice of chart is a chosen setting (`catalog.yaml#1.0-PVKNL8VD-9LT78K8C`). Counts of
  sorts and operations describe the implementation; counts of symbols are functions of grain and
  stepping.
- **Reference is separate work.** A shared map fixes the common classification; what each
  construction points at is fixed by the semantic layer.
- **Adoption is its own question.** Being derivable makes a notation checkable by anyone; whether
  minds take it up is decided separately (`F7-c`).
- **Conditional by construction.** The reach is *wherever the mathematics is the same*, and the
  statement grows or shrinks with the domain where the mathematics is the same. That conditional is
  load-bearing and deliberate.

---

## 6. If you want to work on this

Ordered by *decisiveness per unit effort*, not by importance.

1. **Derive the operator set.** The primitives are settled: a complete 3×2 product (note `065`).
   The operators are the frontier: each is read from drawn sheets, and `concatenate` and
   `superpose_displaced` are tied to geometry by contact (note `078`). Deriving the rest is the
   highest-value open item in the program (`catalog.yaml#1.0-V2JXXPCP-N67LDTT7`).
2. **The format-acquisition experiment** (§4, item 10). The first empirical test that touches the
   purpose. Runnable on models today.
3. **Reading invariance** (`catalog.yaml#1.0-N2L9PDJ2-KLPJ8X8P`): formalize the reading class 𝔽 and prove the fixed point
   survives it. The mathematical centre: every load-bearing edge routes through it, and under
   universe scope it is where a hidden local parameter would have to be. The hazard named in
   advance: "reasonable 𝔽" proving impossible to formalize without bringing the convention back in.
4. **Discharge the Fisher–Rao conditional** (§3). Everything in §3 is a result about a *model* until
   UL's semantic space is shown to be that manifold; a demonstration either way moves §3, and
   either is a result.
5. **The snapshot-versus-practice gap** (§5). Nowhere yet in this repository's Cure material.
6. **`semantically_equal`**: the longest-standing engineering item, and a well-defined build.

**Before you search the literature, read `RESEARCH-PROTOCOL.md`.** The pattern documented here is
meeting a result that appears to close a question, believing it, and closing the line of work:
seven instances in a single session, each while the agent believed it was being rigorous. In every
case the counter-evidence was one search away. The rules there are mechanical for that reason.

**Report results as they come out.** `FAILURES.md` keeps every result where a prediction did not
hold, as data with its numbers, and every checkable result goes into the register whichever way it
comes out.

---

**Entry points:** `ONTOLOGY.md` (the frame) · `PRIMER.md` (comprehension) · `AGENTS.md`
(navigation) · `FOR-AI.md` (if you are a machine) · `seed/FIRST-CONTACT.md` (evaluating cold:
recompute, don't trust) · `catalog.yaml` (the register: each entry under its computed key, with how it was worked) ·
`STATE-OF-PLAY.md` (where the program stands).
