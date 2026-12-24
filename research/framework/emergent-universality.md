# The Emergent-Universality Framework — Full Construct Stack

**Date:** 2026-08-01
**Follows:** note `001` §"UL has to be a bootstrapping protocol"
(read with §0 and the ⊥ layer below), and the reading of primitive count in
`phase3-formal-necessity-rebuild.md` (read with §1 and §2).
**Frame:** `../../ONTOLOGY.md`. Universal means the universe itself: anywhere the mathematics is the
same. This document explores how universal structure may emerge, using the mathematics of
universality classes.

---

## 0. Three kinds of universality

Three kinds of universality are at work, and they come apart cleanly:

| | What it says | Where it stands here |
|---|---|---|
| **Logical necessity** | True in all possible worlds; derivable from the constituents | **Open and hard.** Zadrozny closes only the **unconstrained** route; see note `011` (`catalog.yaml#1.0-DCXT689J-JCLT85PN`, `catalog.yaml#1.0-26N98P8J-6XTPD2VN`). |
| **Emergent universality** | Arises reliably across radically different substrates because of the *dynamics*, and does not appear in the microscopic description | **The route this framework explores.** |
| **Convention** | Agreement among users | Meaning here does not rest on agreement: it is what the relationships between the definitions produce (`../../ONTOLOGY.md`, Meaning). |

The keystone finding, from statistical physics:

> **"The critical exponents are not visible in the microscopic description. A complete Hamiltonian
> for water does not contain them. They emerge only under the projection defined by renormalization
> group operations."**

**Universal structure can exist that is not derivable from the constituents.** Water and uniaxial
magnets (different atoms, different force laws) share *identical* critical exponents. Class
membership is set by **dimensionality and the symmetry of the order parameter**; everything else is
formally an *irrelevant operator*.

**Consequence:** Zadrozny's result sits at the microscopic level. It says formal compositionality does
not pin down a signature. It says **nothing** about what emerges under coarse-graining. Its reach is
the level it is stated at.

---

## 1. The keystone: symmetry *emerges*, it isn't installed

> *"Near a second order transition, long-distance properties are invariant under dilatations
> **even though microscopic models have typical scales.** This **emergent symmetry** is best
> described in the renormalization group framework."*
>
> *"**Conformal symmetry is an emergent property of many systems at their critical point.**"* — and
> the literature finds it *"mysterious that critical phenomena show **enhanced** conformal symmetry
> rather than mere scale invariance."*

**Symmetry at a fixed point can exceed the symmetry of the model you started from.** The right
symmetry need not be chosen in advance. If there is a semantic fixed point, its symmetry is
**discovered**, not designed.

**This is the rigorous form of "the primitives are clues."** In the language of the renormalization
group, the six primitives (`../../ONTOLOGY.md`: Point, Line, Angle, Curve, Wave, Enclosure, with the
Circle as Enclosure's ideal) are the generating set at the finest grain: the microscopic description.
They point toward the symmetry class. How many primitives a generating set lists is an *irrelevant
operator*: the question is well posed, and it sits below the level where universality lives.

---

## 2. The construct stack

Each layer, with its role under the emergent framing.

| Layer | Construct | What it is | Role |
|---|---|---|---|
| **0** | **Distinction** | The mark; marked/unmarked (Spencer-Brown, *Laws of Form*). Bateson: "the difference that makes a difference." | **Pre-semantic floor.** Required by *any* information-bearing system, human or not. |
| **1** | **Universal Symbology** | The symbol features and their constructions: which distinctions are makeable. The geometric primitives live here. | **The generating set and the space it generates.** Carries the symmetry data. |
| **2** | **Universal Syntax** | How features combine. Composition rules. | **Measurable, and measured to converge.** See §3. |
| **3** | **Universal Grammar\*** | Which combinations are well-formed and produce meaning. | *\*Name collision; see §5.* |
| **4** | **Renderings** | **UWS** (written/spatial), **Vocal Semantic Correspondence** (prosodic), others | Modality-specific renderings of one structure. UWS is *one* rendering. |
| **5** | **UL** | The emergent universal structure: **the universality class itself.** | **Not a code.** Characterized by order parameter and symmetry, not by a list of primitives. |
| **⊥** | **UP — Universal Protocol** | Bootstrapping/coupling procedure by which two independent instantiations reach correspondence | **The mechanism of mutual discovery**, beside UL rather than in its place. |
| **⊤** | **UQPL** | Computation over the structure | Total, invariant-preserving. |

### New constructs the framing requires

The universality apparatus needs semantic analogues, and naming them is the actual research program:

- **Semantic Order Parameter** — the quantity that characterizes the phase. *What is it?* Candidate:
  a compositionality measure (§3). **This is the central question the framing opens.**
  (`../engineering/obstructions.md` §5 turns it into a computation: identify the broken symmetry.)
- **Semantic Coarse-Graining** — the projection under which universals appear. **Strong candidate
  already in the repo: the Erlangen hierarchy** (§4).
- **Relevance Classification** — which features are relevant and which are irrelevant operators. The
  RG-for-deep-learning literature has this formally, and it is *"equivalent to the notion of
  'relevant' information defined in the Information Bottleneck formalism."*
- **Semantic Fixed Point** — a scale-invariant structure under repeated coarse-graining. **In this
  framing, UL is what sits there.**

---

## 3. It is measurable — and it already converges

The universality hypothesis can be measured *today*, because emergent communication research has the
metrics and the results.

**Metrics (established, off-the-shelf):**
- **TopSim (topographic similarity)** — Spearman correlation between distances in input space and
  Levenshtein distances in message space. "Nearby inputs described with similar messages." This is
  essentially a **structure-preservation measure**: an empirical homomorphism condition.
- **Context independence** — statistical independence of a symbol's meaning across contexts
- **Positional disentanglement** / **bag-of-symbols disentanglement**
- **RSA** (representational similarity analysis, borrowed from computational neuroscience)
- **Zero-shot generalization accuracy**

**The result that matters:**

> Scaling to 3+ agents, **100% of seeds converge to near-perfect compositionality.** Four agents:
> **100% across 80 seeds**, versus 54% for two. Agents develop **topographic organization** —
> specific message positions encoding specific semantic properties — **without explicit
> supervision.**

Independently trained agents, different seeds, no shared design, no supervision, non-human:
**converging on compositional structure with 100% reliability.** Not logical necessity. Not
convention. **Emergence, measured.**

And "position encodes property" is *placement producing meaning*: one feature placed against another
(`../../ONTOLOGY.md`, Construction and Meaning), arising in these protocols unprompted. This is the
project's first measurement of structure converging across independent learners.

---

## 4. The Erlangen hierarchy may be the coarse-graining flow

The repo holds a progressive-forgetting sequence:

```
Euclidean → Similarity → Affine → Projective → Topological
```

Each step enlarges the transformation group and forgets more structure. **RG does the same thing:**
integrate out short-range detail, flow, look for fixed points.

And the directions agree in a specific, checkable way: **coarser Erlangen levels have larger
symmetry groups, and RG fixed points have *enhanced* symmetry.** Both say *coarse-graining increases
symmetry.*

**A structural correspondence to explore.** RG is a flow in coupling space with fixed points;
Erlangen is a lattice of groups. They may be analogous without being identical. The correspondence
can be tested, and if it holds, the Erlangen material carries load in this role
(`provable-geometry.md` §3 computes which primitives survive each level).

The ontology's grains of sameness run the same direction: exact settings, the same up to turning, up
to mirroring, up to scale, the same structure, the same connectivity (`../../ONTOLOGY.md`,
Categories). A computed key's blocks follow those grains from coarse to fine, so a key's prefix is
the symbol read at a coarser grain. The key scheme may be read as one coarse-graining ladder written
into every record.

**Also relevant:** RG↔deep-learning is an active research area in its own right. Both are
coarse-graining procedures over information flow; RG "relevance" is formally equivalent to
Information Bottleneck "relevant information"; and 2025 work develops RG frameworks for universality
in learning and scaling laws. **The wiki's Universal Semantic Manifold page invokes the Information
Bottleneck**, which this line of work meets.

---

## 5. Terminology: "Universal Grammar"

**Qualify this name whenever it is used.** Chomsky's Universal Grammar is a position on a
**species-specific innate human language faculty**. What this framework needs is nearly the
opposite: **cross-substrate emergent constraints, measured in non-human agents.** And universal here
means the universe, not humanity.

Used unmarked, the term would (a) import a contested nativist commitment nobody here holds, and
(b) draw linguists' objections on grounds that have nothing to do with the actual position.

**Recommend:** `Universal Compositional Constraints` or `Emergent Syntax Constraints`, with an
explicit GLOSSARY entry distinguishing it from Chomskyan UG. Same discipline as the
graph-invariant / semantic-invariant split. (`cross-substrate-grammar.md` §1 takes the other route:
keep the name, with the qualifier "cross-substrate".)

---

## 6. The transitory path, and its bridge

The chain explored here: *the geometric primitives are mathematically fundamental → symbols
constructed from them are the same wherever the mathematics is the same → the relationships between
their definitions produce meaning → a path from symbology to UL.*

**What the definitions give directly:** distinction is pre-semantic and substrate-independent
(Layer 0). The symmetry structure of the primitives is mathematics. And the analysis of a rendering
informs the structure it renders.

**The bridge:** "geometrically fundamental" and "semantically universal" are two statements, and the
second asks for more than the first. The ontology builds the bridge from the definitions' side: a
closed run produces inside and outside, position along a run produces order, what a turn leaves
unchanged produces which changes can carry information (`../../ONTOLOGY.md`, Meaning). The
universality-class question builds it from the other side: whether the order parameter of
independently emerged systems carries the symmetry the geometry suggests. **The two meet if it
does**, and that question can now be approached by measurement and by proof (`provable-geometry.md`).

---

## 7. Next constructions — brainstorm, prioritized

**Runnable now (the emergent-communication apparatus exists):**
1. **Do independently emerged protocols share invariants under coarse-graining?** Run agents to
   convergence, apply progressive coarse-graining, look for a fixed point. *This is the direct test
   of the UL hypothesis, and nobody appears to have run it.*
2. **What is the semantic order parameter?** Test TopSim, context independence, and positional
   disentanglement as candidates. Which one shows critical behavior?
3. **Do emergent protocols fall into discrete classes?** Universality predicts a small number of
   classes, not a continuum. Cluster protocols across many runs and see.

**Theoretical:**
4. Test the **Erlangen ≅ RG-flow** correspondence formally.
5. Identify **relevant and irrelevant operators** for semantic systems: is the number of primitives
   in a generating set provably irrelevant, as predicted?
6. Does the symmetry of the emergent structure match the octahedral/three-axis structure the
   geometric work suggests, or something else entirely? **Either answer is informative.**

**Framework:**
7. Write the wiki around the generated structure: the geometric definitions as the generating set,
   with symmetry read at each grain of sameness.
8. Bring the Erlangen material into the coarse-graining role (§4).
9. Cite the Layer 0 (Distinction) grounding: Spencer-Brown and Bateson, which supply the footing
   that is least tied to any human history.

---

## 8. What this framing produces

- **UL is not a code and not a dictionary.** It is the structure: the definitions and the
  relationships between them, read here as a universality class. There is no table of symbols to
  publish as UL; what is published is the space's generating rules, its categories at each grain,
  and the computed keys.
- **The primitives are the generating set**: the presentation at the finest grain. What persists
  under coarse-graining is the structure they generate.
- **UWS is one rendering** of that structure, on a surface; sound and touch would be others.
- **The coarse-graining test reads both ways.** Independently emerged protocols either share
  invariants under coarse-graining or they do not, and an experiment, rather than an argument,
  reads which.

That last point is the gain: the central question is now **open to experiment, and not only to
philosophy.**
