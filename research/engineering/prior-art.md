# Prior-Art Audit — What Already Exists That We Were Treating as Open

**Date:** 2026-08-01
**Question asked:** before building new foundational material, is anything critical missing from the
foundational research?
**Answer: a great deal of it already exists.** The two problems the program had set as its central
open questions have standard solution shapes in fields it had not yet read. One search also located
a **hard technical constraint on the GIR design** that nothing in the repo or wiki accounted for,
and that would have cost far more to meet later.

Reading the fields next door is part of building. Each one found here either supplies a
construction ready to adopt or sets a constraint the design works inside. The basis of the work
stays the definitions ([ONTOLOGY.md](../../ONTOLOGY.md)); this audit is about the machinery that
holds, compares and repairs constructions in software.

---

## The constraint first: confluence is undecidable for graph rewriting

**This is the most important finding in this audit, and it is a constraint the design works
inside.**

The plan for `semantically_equal` was: define the algebraic laws as rewrite rules, normalize,
compare normal forms. For **term** rewriting this is a solved, textbook approach. Knuth-Bendix
completion takes a set of equations and produces a confluent, terminating rewrite system, and then
*"if two distinct terms have the same normal form, equality holds; otherwise it does not."* A
decision procedure, essentially for free.

**That guarantee does not carry over to graphs.** Plump's results:

- *"Joinability of critical pairs does not entail confluence"* for DPO graph rewriting, unlike term
  rewriting, where the critical pair lemma makes confluence checkable.
- *"Confluence of terminating DPO rewriting systems is, in general, undecidable."*

**GIR is a graph.** The composer is `Gir → Gir`. So the natural route to `semantically_equal`,
normalize and compare, is **not guaranteed over the current IR**, and the property that would
guarantee it is undecidable in general.

### Three ways forward (a design decision, made before building)

1. **Restrict the normalizing fragment to a term/tree structure.** The repo already has an
   architecture note titled `graph-with-tree-spine`; if the *spine* is a genuine term, Knuth-Bendix
   applies to the spine and graph edges become annotations beside the rewrite system. This is
   probably the cheapest path, and it builds on a design instinct already present.
2. **Adopt DPO-with-Interfaces (DPOI).** Confluence for terminating DPO rewriting *without*
   interfaces is undecidable, but **confluence for DPOI is decidable**, via string-diagram rewrite
   theory and critical-pair analysis. A more invasive reframing of the IR, with real theory
   attached.
3. **Decide equality without normalization** (see the ontology-repair route in Problem 2). The
   weakest option for the algebra; workable for the Cure.

**This choice comes first.** It sets the IR, the evaluator, and whether the algebraic laws can be
checked at all. It is made in [ir-decision.md](ir-decision.md): an acyclic term-graph core with
coreference labels.

---

## Problem 1 — `semantically_equal`: a standard solution shape exists

**Field:** term rewriting systems / equational logic.

Knuth-Bendix completion converts an equational theory into a confluent terminating rewrite system,
which decides equality by normal-form comparison. The wiki's UQPL spec already states its laws in
rewrite-rule form (`negate(negate(a)) → a`, `conjoin(a,a) → a`), which is *already* the right input
format. This is an instance of a standard problem.

Completion is a semi-algorithm: *"there is no guarantee that the process terminates."* It may run
without completing, and, per the constraint above, it applies cleanly to terms rather than graphs.

**What this changes:** semantic equality moves from new research to instantiating known machinery,
once the term-versus-graph decision is made.

---

## Problem 2 — The repair operator: a mature field that steps around the obstruction

**Field:** ontology debugging and repair (description logics / OWL).

Repair had been formulated as metric projection `P : ℳ → 𝒜`, which is ill-defined for non-convex
𝒜 (`FAILURES.md` F-009). The ontology-repair literature solves the same problem **discretely rather
than metrically**, so the convexity obstruction never arises:

- **Pinpointing:** identify minimal sets of axioms whose removal restores coherence.
- **Justifications:** minimal subsets entailing a contradiction; repair nullifies every
  justification.
- **MIS:** minimal inconsistent sub-ontologies.
- **Minimal diagnoses** vs. **minimal-cardinality diagnoses:** two distinct, well-studied notions
  of "smallest repair," with algorithms for each.
- **Root unsatisfiable concepts:** distinguishing originating faults from propagated ones, so
  repair targets causes rather than symptoms.

The multivalued-projection problem becomes "choose among minimal diagnoses": a known problem with
known strategies, in place of a geometric impossibility.

**Naming note:** Gärdenfors appears here as an author of AGM. His *conceptual spaces* work is a
separate matter with its own conditions: there, **convexity is relative to a choice of quality
dimensions and metric**, so given freedom over the embedding many semantic regions can be made
convex ([research-register.md#E9-c](../surveys/research-register.md#E9-c)). The two works stand
apart.

**Companion field:** AGM belief revision (Alchourrón, Gärdenfors, Makinson) supplies the rationality
postulates for minimal change (contraction, expansion, revision) and has already been extended to
description logics and ontology evolution, including weakening-based revision operators that satisfy
generalized AGM postulates.

**What this changes:** F-009 concerns the *metric formulation*. The logical formulation these fields
built is ready to adopt. **This is the single largest reduction in the program's open work.**

---

## Problem 3 — Conceptual Graphs: direct prior art

John Sowa's **Conceptual Graphs** are a graph representation for logic descending from Peirce's
existential graphs, with:

- **Full first-order expressive power**, plus extensions for metalanguage, modules and namespaces
- A **formal semantics defined by ISO/IEC 24707 (Common Logic)**
- **CGIF**, a standardized linear interchange format
- A context notation supporting metalanguage and modality
- Explicitly stated design principles addressing *"logical, linguistic, and cognitive
  requirements"*

That is, in substance, what GIR is being built toward: a typed graph IR for meaning with a
serialization format. It was standardized in 2007.

UWS brings what CGs do not centre: the two-dimensional rendering, in which symbols are built from
features and placed against one another (the placement grammar). CGs are graph-structured but not
principally a visual writing system. So the **IR layer can interoperate with or borrow from CGIF
rather than reinvent it**, and any statement of novelty at the IR level is made relative to CGs.

**Convergence:** the blind rederivation (Phase 7) independently surfaced Peirce's existential graphs
as reaching full FOL with two sorts and two operations. Existential graphs → conceptual graphs →
ISO standard is a straight line. Three independent routes pointed at the same place.

---

## Problem 4 — Visual logic already has soundness and completeness results

**Field:** diagrammatic reasoning (Euler → Venn → Peirce → Shin).

Directly relevant to UWS, and not read before:

- The tradition's explicit goal was making diagram systems *"sound, complete, and logically
  equivalent to monadic predicate logic."* **Shin (1994) proved soundness and completeness** for a
  revised Venn-Peirce system.
- The literature formalizes exactly UWS's central design tension: each increase in expressive power
  (Venn's shading, Peirce's x's, o's, lines) came at *"a loss of visual clarity... because of the
  introduction of more arbitrary conventions."* Shin's contribution was gaining expressiveness
  *without* that severe loss.

**Implication:** the tradeoff between expressive power and visual clarity is already mapped, with
documented moves and known patterns of breakdown, and there is a template for proving a visual
notation sound and complete: a result UWS can aim at.

---

## Problem 5 — UQPL's invariant preservation is standard practice

**Field:** refinement types / liquid types.

UQPL's core condition, admissible operators preserve invariants, `I(T̂x) = I(x)`, is exactly what
refinement types express: *"a base type with a predicate,"* with type checking generating
verification conditions discharged by SMT. Liquid types add automatic inference of refinements,
including loop invariants. LiquidHaskell operates over GHC's Core IR, so this is proven practice for
*precisely* the "typed IR plus invariant checking" architecture UQPL needs.

**What this changes:** UQPL's invariant layer is engineering with mature tooling. Together with the
totality decision (UQPL is total: every program terminates), it is buildable.

---

## Still unread (named, not yet researched)

Lower priority; none of these blocks the immediate build decision.

| Area | Why it might matter |
|---|---|
| **Concept drift detection (ML)** | The Cure's *Detect* phase. There is an established literature on detecting distributional and representational drift, not yet read. |
| **Blissymbolics / AAC learnability data** | Decades of data on whether constructed pictorial notations are learnable, and by whom: the nearest empirical data for UWS learnability. |
| **Mechanistic interpretability / representation engineering** | The Cure's nearest neighbours in current AI safety. Needed to position the work and to avoid duplicating activation-steering results. |
| **Remaining wiki pages** | ~25 UL-adjacent pages surfaced but not yet fetched (Semantic Operator, Semantic Noether Principle, Semantic Conservation Law, and others). |

---

## What this changes

1. **A design decision comes first:** term-structured IR (Knuth-Bendix applies) vs. DPOI
   (confluence decidable) vs. no normalization. The existing `graph-with-tree-spine` note suggests
   option 1 was already half-intuited. The decision: [ir-decision.md](ir-decision.md).
2. **The repair operator is no longer the program's hardest problem.** Reformulate it discretely,
   with pinpointing, justifications and minimal diagnoses in place of metric projection. A large
   reduction in scope.
3. **`semantically_equal` is instantiating known machinery,** gated on decision 1.
4. **Position relative to Conceptual Graphs before writing any new IR spec.** Borrow CGIF or state
   the difference explicitly.
5. **UWS has a formal target:** a soundness and completeness result in the Shin tradition, for a
   stated fragment.
6. **UQPL's invariant layer is tooling work.**

**Net effect: the program became substantially smaller and more tractable.** Much of what had been
listed as open research is adopting an existing field. What stays open is narrow and concrete: the
IR decision above, and the empirical UWS work (legibility, learnability, and logging each structure
UWS does not yet express as the next construction to add).
