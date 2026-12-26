# What Is Actually Provable

**Date:** 2026-08-01
**Question:** *"Why do you keep suggesting experiments matter here? If our primitives are
mathematical objects with geometric definitions, isn't that something we can simply prove
mathematically?"*
**Answer: largely yes.** The geometric layer is provable, including three things that had been set
aside to wait for experiment. This document sets out what can be proven, what the proofs give, and
the one question, about membership, that proof hands on to measurement.

---

## 0. Proof as the instrument

The Euclid/Aristotle dependency-order check is a **proof**, not an experiment: formalizing two
partial orders and testing for isomorphism is mathematics. The objects under discussion here are
mathematical, so the route to rigour runs through proof.

Proof is also the stronger instrument for this work. A measurement can be fitted case by case until
it agrees; a proof cannot be adjusted into agreement. (Compare the D2 completeness rounds,
`uws-as-instrument.md` §5.)

Three things turn out to be theorems.

---

## 1. The primitives are cells in a three-axis classification

The full derivation is in note `022` (`catalog.yaml#1.0-C5VXVVN7-DJ985LXD`).

### The theorem

**Fundamental Theorem of Plane Curves:** given a smooth curvature function κ(s) and initial
conditions, *"there exists a **unique** arc-length parametrized curve with that curvature
function,"* and *"two unit-speed plane curves which have the same curvature differ only by a
**Euclidean motion**."*

**A smooth plane curve simply *is* its curvature function, up to rigid motion.** Nothing else is left
over.

### Three axes, one product

Three of the six primitives are not regular C² curves: Angle has a corner, Enclosure is defined by a
global condition (it closes), and Point is not a curve at all. So the space is taken as 𝒞 =
piecewise-C² curves γ : I → ℝ², regular except at finitely many points, with κ defined a.e., and the
classification is a **product of three independent axes**:

| Axis | Values | Kind of condition |
|---|---|---|
| **1 · curvature** | `Z` (κ ≡ 0) · `C` (κ ≡ c ≠ 0) · `P` (non-constant, periodic) · `V` (non-constant, aperiodic) | **metric**, local, a.e. |
| **2 · singularities** | `S₀` (no corners) · `S₊` (finitely many) | **differential**, local |
| **3 · closure** | `O` (open) · `L` (closed loop) | **topological**, global |

The six primitives (`../../ONTOLOGY.md`) as cells:

| Primitive | Cell | Condition on κ(s) |
|---|---|---|
| **Point** | outside 𝒞: the 0-dimensional case | — |
| **Line** | (Z, S₀, O) | κ = 0 |
| **Angle** | (Z, **S₊**, O) | κ = 0 a.e. with isolated singularities (corners) |
| **Curve** | (V, S₀, O) | κ variable |
| **Wave** | (P, S₀, O) | κ periodic |
| **Enclosure** | (·, ·, **L**): axis 3 alone, curvature unconstrained | closed: total turning ∮κ ds = 2πn |
| the **Circle**, Enclosure's ideal | (C, S₀, L) | κ = constant ≠ 0, closed (a (C, S₀, O) cell is a circular arc) |

**This is a partition of the space of curves, read off the theorem.**

The ontology's own definitions read the curvature axis by the sign of κ: a Line does not turn
(κ ≡ 0), a Curve turns smoothly one way (κ of one sign), a Wave's smooth turning alternates side to
side (κ alternating in sign). The periodic/aperiodic cut above and the sign cut are two ways of
dividing the same curvature axis, and the collapse relations below hold under either. Curvature has
many further properties (monotone, bounded, analytic, of bounded variation), and each is a further
cut the axis can carry (note `032`, `catalog.yaml#1.0-N86P8DXK-VJ58C79N`).

### It *derives* the collapse relations

The primitive sets collapse in specific ways, and they are alternative decompositions, not
disagreements. **Both facts fall out of the classification:**

- *"Curve collapses into wave"*: **P and V differ only by periodicity within "κ non-constant".** A
  partition that does not resolve periodicity merges them. They are siblings under one parent, so the
  collapse runs either way in description.
- *"Angle collapses into line"*: **(Z, S₊, O) and (Z, S₀, O) differ only on axis 2.** A partition
  that does not resolve isolated singular points merges them.

**So the different primitive sets are different partitions of one space, and the collapses are
exactly the distinctions a coarser partition leaves unmade.** That is the generating-set reading of
`cross-substrate-grammar.md` §4, now with the underlying object identified and the relations
*derived*.

Two kinds of collapse, stated precisely: **merge** is coarsening a partition (two cells become one
when the partition forgets a distinction), a fact about the partition; **dissolve** is a defining
condition that is not invariant under the group (κ ≡ const is not affine-invariant, since an
ellipse has non-constant Euclidean curvature), a fact about the group.

### What this makes of "which primitives?"

The question *"which primitives?"* stops being aesthetic. It becomes **"which partition of the space
of curves?"**: a well-posed mathematical question with an enumerable answer space and derivable
relations between answers. The six primitives are one such partition, and the ontology reads them as
the generating set: six is its size, never a limit on the space. That is what a classification
theorem buys.

The classification grows past these three axes: note `024` (`catalog.yaml#1.0-6V89TXV7-6N2D7VXP`, `catalog.yaml#1.0-K9TLL6KC-LJ7C6NV9`) derives the junction
degree of marks meeting marks, and note `032` (`catalog.yaml#1.0-N86P8DXK-VJ58C79N`) adds connectivity, which is the
ontology's coarsest grain of sameness.

---

## 2. Extension is *derivable*: how this helps grow UL

**The next level is read off the classification.**

**Fundamental Theorem of Space Curves:** *"a unique space curve (up to rigid motion) exists for given
positive curvature and arbitrary torsion as functions of arc length"*, and *"if a curve has torsion
τ(s) = 0 for all s, it is just a plane curve."*

**So the entire plane-curve symbology is exactly the τ = 0 slice of a larger system.** Moving to 3D
adds **one derived primitive axis: torsion.** Entailed by the theorem.

The ladder, with each level's primitives derived:

| Level | Complete invariants | Derived primitives |
|---|---|---|
| **0D** | — | Point |
| **1D in plane** | κ(s) | line, circle, wave, curve, angle, enclosure |
| **1D in space** | κ(s), τ(s) | **+ helix (κ, τ both const), knotting, chirality** |
| **2D surfaces** | κ₁, κ₂ (principal) | **plane (K=0,H=0), sphere (K>0), cylinder (K=0,H≠0), saddle (K<0), minimal (H=0)** |
| **nD** | curvature tensor | the next construction; the pattern is fixed |

**Two consequences worth noticing:**

- **Torsion gives a curve its own handedness in space.** Torsion is signed, and left- and
  right-handed helices are not related by any rigid motion of ℝ³. In the plane, a figure has
  handedness under the plane's own turns (a mirror image reverses the sign of κ, and the ontology's
  Wave with an even number of lobes has a mirror that differs from it, as do an Angle with unequal
  arms and a Curve whose turning is uneven about its middle). Once the plane sits in space, a half-turn out of the plane
  carries a plane figure to its mirror image. So space adds a handedness carried by the curve
  itself, which no rigid motion of space removes. If the semantics ever needs an asymmetry that
  survives every rigid motion, this is where it lives.
- **The Theorema Egregium** makes Gaussian curvature K **intrinsic**: measurable from inside the
  surface, without reference to any embedding. For a symbology this is the difference between marks
  that require an external viewpoint and marks readable from within the system. That distinction is
  a theorem.

**This is a growth mechanism that expands by derivation:** each level's primitives are read off the
classification, and the generator grows by them.

---

## 3. The coarse-graining flow is provable — and it ranks the primitives

That the number of primitives is an irrelevant operator is **derivable from Erlangen, which is
already in this repo.**

> *"Since the group of affine geometry is a subgroup of the group of projective geometry, any notion
> invariant in projective geometry is **a priori meaningful** in affine geometry; but **not the other
> way round**."*

That is a theorem about which distinctions survive which level. Applied to the primitives, case by
case (the derivation is note `014`):

| Level | Group | Preserved | **Primitives surviving** |
|---|---|---|---|
| **Euclidean** | rigid motions E(2) | lengths, angles, areas, κ | all distinct |
| **Similarity** | + uniform scaling Sim(2) | angles, distance *ratios* | all distinct; absolute scale (the Circle's radius) is lost |
| **Affine** | + skew/stretch Aff(2) | parallelism, midpoints, area ratios | **Circle merges with the ellipses**; **Wave dissolves** (periodicity of κ is not affine-invariant: the shear (x, y) ↦ (x, y + cx) takes y = sin x to y = sin x + cx); Angle keeps its corner and loses its magnitude; Line, Curve, Enclosure, Point stay |
| **Projective** | + perspective PGL(3) | incidence, collinearity, cross-ratio | **all non-degenerate conics merge**; Line stays (collinearity is *the* projective invariant); the corner stays; Enclosure stays on RP², and on ℝ² only where no part of it is sent to infinity |
| **Topological** | homeomorphism | connectivity, separation | **Point and Enclosure**, unconditionally; straightness, corners and conic shape are gone, and an open run persists only as an arc |

**The primitives are provably ranked by robustness, and Point and Enclosure are the only
unconditional survivors at the topological level.**

Note 022 gives the reason. Coarse-graining up the tower discards **metric** structure first (axis 1:
Circle and Wave at affine, the Z/C distinction at projective), then **differential** structure (axis
2: corners at topological), and keeps **topological** structure (axis 3). Enclosure is defined on
axis 3 alone, and Point is not in the curve space at all. **Survival is set by which axis a
primitive is defined on.** And the survivors are set by the terminal group, not by the path taken to
it: any chain of groups ending at the homeomorphisms gives the same fixed point.

The ontology's grains of sameness climb the same kind of ladder: exact settings, then the same up to
turning, mirroring and scale (the Euclidean and similarity rungs), then the same structure and the
same connectivity. The affine and projective rungs sit between scale and structure, and may become
further grains of the key scheme.

### The survivor is Layer 0, and this is not an analogy

**Jordan Curve Theorem:** a simple closed curve separates the plane into exactly two connected
components, one bounded and one unbounded, with the curve as their common boundary. **Enclosure is
the topologically surviving primitive, and what it does is separate.**

Spencer-Brown's *Laws of Form* opens by drawing a distinction: **a boundary, marked from unmarked.**

**These are the same object:** a boundary with two sides. The primitive that survives maximal
coarse-graining *is* the pre-semantic distinction the framework puts at Layer 0. **The Erlangen
computation supplies the formal link, and it is a derivation.** Laws of Form goes on to build a
calculus on its mark, and that calculus is Boolean (crossing twice returns to the unmarked state);
note 022 reads the calculus separately from the distinction, which is what Layer 0 rests on.

If there is a semantic fixed point, this says what sits at it: **distinction and incidence.**

---

## 4. Cox's Theorem is the proof template this project needs

The instinct that this should be *proven* has a precise model in the literature.

**Cox's theorem** *"proposes a handful of intuitively-appealing, qualitative requirements for any
system of plausible reasoning, and shows that these requirements imply that any such system is
**just probability theory in disguise**."* The conclusion is a **representation theorem**: *"there is
an order isomorphism between plausibilities and the unit interval [0,1]."*

Result: *"probability theory is the only consistent extension of Boolean logic to uncertain
situations."* **A uniqueness proof about a semantic-ish object.**

### The target theorem, stated in this form

> **Any system satisfying [desiderata D₁…Dₙ for a semantic notation] is isomorphic to [structure S].**

That is provable in principle, and it is the form the central question of this project takes.

### The condition on the desiderata

Cox's desiderata are *"intuitively appealing, qualitative requirements"*, **motivated independently
and stated without reference to probability.** That independence is the whole of the method, and it
is a discipline rather than a difficulty:

**The desiderata may not mention the target structure.** If the semantic side is defined to mirror
the geometric side, the bijection is built in before the theorem starts. This is a checkable
condition on any attempt.

### How this proof style was completed

Cox's original argument needed further density/continuity assumptions, which Halpern's
counterexamples brought out, and a literature works them in. The exemplar of this proof style was
itself completed in stages: a first version of the theorem here may well be completed the same way.

---

## 5. What proof reaches, and the one question about membership

**Fully provable, no experiment relevant:**
- the classification of primitives and their collapse relations (§1)
- the extension to higher dimensions and the primitives it derives (§2)
- which primitives survive which coarse-graining, and the fixed-point identification (§3)
- Enclosure ≅ Jordan separation ≅ the first distinction (§3)
- the dependency-order isomorphism (Euclid vs Aristotle vs Vaiśeṣika), which is formal
- any Cox-style characterization theorem we can state and prove (§4)

**The question about membership:** *whether a given semantic system out there is an instance of the
class.* Whether human languages, or independently emerged agent protocols, are instances of the
structure is a question about **contingent objects in the world**. Mathematics proves what the class
contains and how it behaves; placing a particular system in it is measurement, in the way a drawing
is located in the space by its construction (`../../ONTOLOGY.md`, Drawings and sounds that already exist).

That is a narrow residue: **one question, at the end, about membership.** Everything upstream is
proof.

---

## 6. The program, in dependency order

**Provable:**
1. **The κ-stratification.** Built: note `022` (`catalog.yaml#1.0-C5VXVVN7-DJ985LXD`) derives the classification as
   a three-axis product, with the collapse relations as theorems.
2. **The Erlangen survival table.** Computed case by case in note `014`;
   it yields the robustness ranking and the fixed-point identification in §3.
3. **Enclosure ≅ distinction** via Jordan separation, linking Layer 0 to the geometry formally.
4. **The dependency-order isomorphism** (Euclid / Aristotle / Vaiśeṣika). Formal, non-circular,
   informative either way.
5. **The 3D primitives** from the space-curve theorem (torsion, helix, chirality), and whether the
   semantics needs anything they supply.
6. **Candidate desiderata for a semantic notation**, under the hard condition that they may not
   mention the target structure. Then the Cox-style characterization.

**Measured, and only this:** whether a given real semantic system is an instance of the class (§5).

Primitive selection, coarse-graining behaviour and the Layer 0 link are proof targets: each one was
waiting for a proof.
