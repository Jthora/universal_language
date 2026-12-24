# The IR Decision — Acyclic Core, Coreference Labels, E-Graphs

**Date:** 2026-08-01
**Question:** how GIR, the Graph Intermediate Representation in `ul-forge/`, decides when two
constructions are the same (its normalization strategy), together with `FAILURES.md` F-011.
**Decision:** an acyclic term-graph core, with self-reference and coreference carried by labels,
and sameness decided by equality saturation. The decidability boundary sits at cycles.

Where this sits. In [the ontology](../../ONTOLOGY.md) a symbol is identified by its construction,
and symbols are grouped by grains of sameness: exactly the same settings, the same up to turning,
up to mirroring, up to scale, the same structure, the same connectivity. Any tool that holds
constructions needs a way to decide when two of them are the same. In GIR the question becomes one
about rewriting: write the laws as rewrite rules, rewrite both sides, compare. This document records
where that comparison is computable and what the representation needs for it.

The computed keys (ONTOLOGY: Keys) already decide sameness for the constructions the generator
builds, by comparing canonical construction strings at each grain. That is equality by normal form
over written-out constructions with no cycles: the term side of the boundary in §1.

---

## 1. The decidability boundary, precisely

Confluence, the property that makes normalization (and with it equality by normal form) work, is
decidable in some rewriting settings and not in others. The line falls here:

| Setting | Confluence decidable (given termination)? |
|---|---|
| **Terms** (trees) | **Yes** — Critical Pair Lemma; joinability of critical pairs entails confluence |
| **Term graphs / DAGs** (terms with *sharing*, acyclic) | **Yes** — Plump's Critical Pair Lemma for term graph rewriting gives "a decision procedure for confluence in the presence of termination" |
| **General graphs, DPO** (cycles allowed) | **No** — undecidable in general; critical-pair joinability does *not* entail confluence |
| **DPO with interfaces (DPOI)** | **Yes** — "interfaces play the same role as variables in term rewriting systems" |
| **DPO with all critical pairs *coverable*** | **Yes** — decidable under this syntactic condition |

**The boundary is cycles, not graphs.** Sharing is free: DAGs keep the decision procedure. What
takes it away is cyclicity (and unrestricted graph structure generally).

---

## 2. Where GIR sits, and why: a deliberate choice

The repo's architecture notes (since removed; git history) said that a construction can refer to
itself, that this creates a cycle, and that trees are acyclic by definition. Their own worked
example contains a cycle: node `n1` *contains* `n5`, and `n5` *references* `n1`. GIR is cyclic
**on purpose**. Self-reference has been a headline capability throughout the project: the
self-nesting construction ○{○{○{...}}}, each of whose closed runs has π₁ = ℤ, "self-reference without paradox".

So the feature the project prized most is exactly the one that places GIR in the undecidable
setting. Two things pull apart here: *self-reference as literal graph cycles*, and *decidable
semantic equivalence*. Either one can be had cleanly. Both together, in that form, cannot.

### The detail that makes this concrete

`negate` is implemented (`composer.rs`) by wrapping the assertion and attaching a **self-loop
`references` edge** as a negation marker.

So the operation whose algebraic law we most want to check, involution, `negate(negate(a)) = a`,
is built from precisely the cyclic construct that takes the check out of the decidable setting.
F-006 (the law has no check yet) and F-011 (normalization is not guaranteed) are one problem seen
from two directions.

---

## 3. The construction: three independent lines converge

Three separate literatures, approached for different reasons, all point at the same technique.

**(a) Term graph rewriting.** Confluence is decidable for DAGs. Keep sharing, drop cycles.

**(b) DPO with interfaces.** Confluence becomes decidable because *"interfaces play the same role
as variables in term rewriting systems."* Variables, not cycles, carry the cross-linking.

**(c) CGIF (ISO/IEC 24707).** Sowa's Conceptual Graphs meet exactly this problem (a graph notation
for logic that needs coreference) and solve it with **labels rather than edges**:

> Concepts are `[Type: Referent]`; relations are `(Relation [Concept] [Concept])`. Coreference uses
> `*x` as a **defining label** and `?x` as a matching **bound label** indicating reference to the
> same instance.

Example: `(Agnt [Go: *x] [Person: John]) (Dest ?x [City: Boston]) (Inst ?x [Bus: *y])`

Three occurrences of the same event, linked by `?x`, with **no cycle in the term structure.**
Coreference is expressed as variable binding, which is exactly what (a) and (b) say restores
decidability. An ISO standard already solved this the way the rewriting theory says it has to be
solved.

### Recommendation

> **Make the normalizing core of GIR an acyclic term graph. Express self-reference and coreference
> as labels/variables (CGIF-style `*x` / `?x`), not as cyclic edges.**

This sharpens the `graph-with-tree-spine` instinct: the spine is a **DAG** (sharing is fine, and it
is what term graphs are *for*), and cross-links are **bindings**, not back-edges.

**Nothing expressive is lost.** Coreference and self-reference stay fully representable; they move
from the edge layer to the label layer. What is gained is a decidable confluence check and the whole
term-rewriting toolchain.

---

## 4. The tooling: e-graphs, already in Rust

For deciding equality modulo a set of equations, the modern approach is **e-graphs with equality
saturation**, and it fits this project unusually well:

- An **e-graph** compactly stores a congruence relation over terms, built on union-find.
- **Equality saturation** applies rewrite rules non-destructively until saturation, then asks
  whether two terms landed in the same e-class.
- **`egg`** (POPL 2021) is a fast, extensible, **open-source Rust library** implementing this, with
  "rebuilding" for amortized congruence maintenance and "e-class analyses" for domain-specific
  extensions. It is in production use in compiler optimization and program synthesis.

**`ul-forge` is Rust.** This is close to drop-in for the acyclic core.

### Why equality saturation suits this better than plain Knuth-Bendix

Knuth-Bendix requires orienting equations into terminating rules and may never complete. Equality
saturation **needs no canonical normal form**: it explores all rewrites at once and checks e-class
membership. Confluence stops being a prerequisite and becomes an optimization. With a timeout it
degrades gracefully to a sound semi-decision procedure, which is the right way for a checker to run
out of time.

**Concrete first milestone:** encode the notation's laws (`negate(negate(a)) → a`,
`conjoin(a,a) → a`, De Morgan) as `egg` rewrite rules over the acyclic core, and implement
`semantically_equal` as e-class equality. That single step closes F-006, opens the way to semantic
equality, and gives the Cure its equivalence primitive.

---

## 5. What this changes in the build

1. **GIR's data model changes.** `references` edges that create cycles become coreference labels.
   This touches the schema, parser, composer, validator and serialization; it is more than
   cosmetic.
2. **`negate` is reimplemented.** The self-loop marker goes, replaced by the σ field (⊕/⊖ on the
   assertion) that the documentation has described since April 2026. Building it makes F-001's
   documented fix real.
3. **Irreducibly cyclic constructions sit beyond the acyclic core.** Where a construction is
   cyclic and coreference does not express it, its sameness lies past the fragment where
   equivalence is decidable. That boundary is the price of decidability and is written down where
   the core is defined. Such a construction is the next one for the equivalence checker, which might
   reach it through the settings in §1 that allow cycles (DPOI, or every critical pair coverable) or
   through equality saturation with a timeout (§4).
4. **CGIF alignment becomes a live option, beyond prior art.** With the coreference mechanism
   adopted, exporting to CGIF is cheap, and that buys interoperability with an ISO standard and the
   Common Logic ecosystem.

---

## 6. The UWS formal target

The diagrammatic-reasoning tradition gives UWS a *template* for a formal result:

**Shin (1994)** built two systems, **Venn-I** (Venn's shading for emptiness, Peirce's `x` for
existential import, connecting lines for disjunction) and **Venn-II** (adds lines *between*
diagrams), presented each as a formal system with its own syntax (which diagrams are well-formed,
which manipulations are permitted) and semantics (logical consequence among diagrams), and **proved
both sound and complete.** Venn-II is provably equivalent to monadic predicate logic. Miller later
published a shorter completeness proof.

The literature describes the result as having *"abolished theoretical objections to diagrams being
used in proofs."*

**The method transfers directly.** Define UWS's syntax, define its semantics, define transformation
rules, prove soundness, prove completeness relative to a stated fragment.

Venn-II reaches **monadic** predicate logic, with no polyadic relations. UWS is relational from its
first construction: how two features stand (fused, inside, overlapping, crossing, touching, apart)
is part of every symbol (ONTOLOGY: Construction). So its target is polyadic and strictly harder, and
completeness is correspondingly more demanding. The way forward is soundness and completeness **for
a stated fragment first**, then a growing fragment, which is how the Euler → Venn → Peirce → Shin
sequence progressed.

---

## 7. Decisions to record

| Decision | Recommendation |
|---|---|
| IR normalization strategy | **Acyclic term-graph core; coreference via labels, not cycles.** Decidable confluence, full term-rewriting toolchain. |
| Equivalence implementation | **E-graphs / equality saturation via `egg`** (Rust, drop-in). Confluence becomes an optimization rather than a prerequisite. |
| Self-reference | **Kept, relocated:** expressed as coreference labels rather than graph cycles. |
| `negate` | **Reimplement with a σ field.** Removes the self-loop hack and makes the April 2026 documented fix real. |
| CGIF | **Align the coreference mechanism**; treat CGIF export as a cheap follow-on and state GIR's relationship to ISO 24707 explicitly. |
| UWS formal target | **Soundness + completeness for a stated fragment**, following the Shin template, growing the fragment over time. |
