# The External Anchor — Why the Geometry Is an Engineering Asset, Not a Philosophy

**Date:** 2026-08-01
**Question:** Löb says the system permanently requires an external reference. Isn't that reference
literally the geometric definitions and the mathematics?
**Answer: yes, in a precise form, and it motivates the geometric program in engineering terms.**
The precise form is a comparison against a fixed reference (§2); §1 sets out the job the anchor is
not asked to do, since that job belongs to a different kind of theorem.

---

## 1. What the anchor is not asked to do

**The soundness of the system's own proofs is a separate job.** Löb's theorem is about **provability
predicates and syntax**: a system reasoning about what it can prove. □-soundness is not derived from a fact about
circles. Geometry is not a stronger formal theory, and pointing at it supplies no consistency proof.

Pointing at the universe as a guarantor changes the subject from proof to reference. The reference is
the useful part, and §2 is about it.

---

## 2. The comparison, and why it is the important one

**The Löbian obstacle applies to *proof-based self-trust*.** The trap is a system trying to verify
itself by reasoning about its own proofs. The way through is not a bigger prover. **The semantic
layer needs no self-verification at all, because the meanings are fixed by a structure the system
did not author.**

The distinction is sharp:

| Question the Cure asks | Structure | Löb? |
|---|---|---|
| *"Is my representation self-consistent?"* | self-reference | **Bites** |
| *"Does my representation match the fixed external structure?"* | comparison against a reference | **Never fires** |

**The first is a proof about proofs. The second is a structural comparison against something that
does not change.** That is a different kind of operation, and it is decidable in cases where
self-verification is not.

**So the geometric grounding does real work, as load-bearing engineering.** It moves the Cure's
semantic layer out of the self-referential regime altogether.

In the ontology this structure has a name: meaning is what the relationships between the definitions
produce (`../../ONTOLOGY.md`, Meaning), and the definitions are the same wherever the mathematics is
the same. A structure no system authored is exactly what the definitions are.

---

## 3. This is the established pattern, in three independent fields

### Proof theory: ground in a *different* base, not a bigger one

**Gentzen** proved the consistency of Peano arithmetic in primitive recursive arithmetic plus
quantifier-free transfinite induction up to ε₀, arguing it *"avoids the questionable modes of
inference contained in Peano arithmetic and that its consistency is therefore less controversial."*

**A refinement:** the external base is **not simply "stronger."** PRA is *weaker* than PA in most
respects and stronger only in the one specific respect needed. **The anchor must be more
*trustworthy*, not more *powerful***, which is a much easier thing to supply, and directly relevant
to what a geometric anchor offers.

### Type theory: soundness is metatheory, proved outside

Type checkers do not verify themselves. Soundness is *"proved externally rather than within the
system itself"* and machine-checked in a separate assistant.

**That literature states the trusted base plainly:** *"for type soundness theorems, only the type
system itself is not trusted, while runtime semantics are typically taken for granted."* **There is
always a trusted base.** The engineering goal is **minimizing** the TCB.

### Metrology: the same problem, already solved — and the closest analogue

This one is the identical engineering problem.

The kilogram was defined by the **IPK**, a platinum-iridium artifact. It was *"subject to mass drift
over time due to surface contamination and material loss at the atomic level"*, and over a century
it showed **a mass loss of roughly 50 micrograms relative to its official value.**

**The standard itself drifted.** The thing defining mass was changing, so drift was unmeasurable in
absolute terms: it could only be compared against copies that were also drifting.

In 2019 the SI **replaced the artifact with the Planck constant**, fixing h ≡ 6.62607015 × 10⁻³⁴ J s.
The result: *"an unchanging basis... consistent across time and space, independent of any physical
change in a prototype."*

**That is exactly the Cure's problem and exactly the proposed solution.** Semantic drift measured
against a *maintained baseline* has the IPK pathology: the reference drifts too, and no amount of
monitoring detects common-mode drift. **Anchoring to a mathematical invariant removes common-mode
drift by construction rather than by vigilance.**

### And the Erlangen computation already says which anchor to pick

Metrology's principle is *anchor to the most invariant thing available*. §3 of
`research/framework/provable-geometry.md` computes that ranking: **Point and Enclosure survive to the
topological level as the only *unconditional* survivors.** The case-by-case derivation is
note `014`: Line keeps through projective (collinearity is the
projective invariant) and goes at topological, and Enclosure is unconditional at the topological
level, holding at projective on RP².

**So the anchor is not "the geometry" generally: it is distinction and incidence specifically,**
because those are provably the most stable structures among the primitives. The choice of anchor is
*derived*.

---

## 4. Anchor to the mathematics

**The anchor is the mathematics.**

Physical space is **not Euclidean**: it is curved, and locally variable. An anchor in physical
geometry inherits a contingent, position-dependent reference, which is the IPK problem again in a new
costume.

**The classification theorems hold regardless of physical geometry**, because they are theorems about
mathematical structures rather than measurements of space. The Fundamental Theorem of Plane Curves
holds near a black hole as it does anywhere.

**So the mathematical anchor is strictly more invariant than a physical one.** This is also what
universal means in this work (`../../ONTOLOGY.md`, Universal): anywhere the mathematics is the
same. The anchor reaches across the universe because it is mathematical, not because it is measured
off space.

*(The SI did something structurally similar: h was a measured quantity, and the 2019 move was to
**fix its value by definition**. One value fixed at the base makes everything downstream follow from
definitions. The ontology has the same shape: a chosen setting is listed once, in a settings block,
and everything else is produced by the definitions.)*

---

## 5. What this buys, and the bounds that shape the design

**Buys:**
- The semantic layer needs no self-verification. Meanings are fixed externally, so soundness there is
  a fact about the interpretation rather than a theorem the system must prove about itself.
- **Drift becomes absolute rather than relative**: measurable against an invariant instead of
  against a maintained baseline that can drift with it.
- The Cure's checking function becomes reference-comparison, **outside Löb's regime**.
- The anchor is derived (Erlangen survival).

**The bounds, each of which shapes the rest of the design:**
- **The implementation stays in the trusted base.** The code performing the comparison still needs
  its own checking. The TCB shrinks; it stays.
- **Löb still applies to self-referential reasoning**: the Cure reasoning about whether its own
  repair *policy* is sound in general. The semantic-comparison function is the part that steps
  outside.
- **The mapping from representation to mathematical structure is specified and checkable.** This is
  the grounding problem, now a concrete engineering task with a fixed target: the next construction.
  The ontology's computed keys may be one form of that mapping: a construction string and its key,
  which any copy anywhere recomputes, so a representation compared against the anchor is a key
  compared against a key (`../../ONTOLOGY.md`, Keys).

---

## 6. What changes

1. **The geometric program carries a load-bearing engineering role: the trust anchor.** It makes
   drift measurable in absolute terms and keeps the semantic layer out of self-reference.
2. **The Cure's specification is written around absolute rather than relative drift.** "Detect
   deviation from a maintained baseline" is the IPK design. "Measure against fixed invariants" is the
   post-2019 design.
3. **The anchor is Point and Enclosure: distinction and incidence**, on the Erlangen survival
   computation.
4. **Minimize and publish the TCB.** Every verification system has one. Stating exactly what is
   trusted and why is the next construction.
