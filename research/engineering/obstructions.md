# Proof-Availability Audit

**Date:** 2026-08-01
**Question:** which of the project's open questions can be settled by proof rather than experiment?
**Method:** every open question the project was carrying on 1 August 2026 (23, as then listed) read
for whether its objects are mathematical. Then research on the theorems that reach the provable ones.
**Result: four theorems bear directly on these questions.** Two are obstructions that shape the
Cure's architecture (Löb, Rice). One gives the Cure's repair operator a representation theorem that
needs no convexity (AGM / Katsuno-Mendelzon). One turns the search for the semantic order parameter
into a computation (Landau).

Working rule (the audit file `FAILURES.md`, entry F-015): *before setting a question aside to wait
for an experiment, check whether its objects are mathematical.*

---

## 1. The audit

| Question | Reached by proof? | Instrument |
|---|---|---|
| A decision procedure for "these two structures mean the same" | **Yes, bounded** | **Rice's theorem** (§3) |
| Negation as an involution | **Yes** | Equational reasoning once the theory exists; a proof obligation, never an experiment |
| The Cure's repair as convex projection | **Yes, by a route that needs no convexity** | **AGM / Katsuno-Mendelzon** (§4) |
| The Cure's repair as a sheaf problem | **Yes** | Sheaf cohomology; the obstruction to a global section is a computation |
| Symmetry emerges rather than being installed | **Yes** | Partly settled by the Erlangen survival ranking (`../framework/provable-geometry.md` §3); the order-parameter half by **Landau** (§5) |
| The Erlangen ladder as the coarse-graining flow | **Yes** | The flow-vs-lattice correspondence is a mathematical statement |
| Definitional dependency orders: geometry, Aristotle, Vaiśeṣika | **Yes** | Poset isomorphism (read as a proof since F-015) |
| A Cox-style characterization theorem | **Yes** | Representation theorem; already a proof target |
| Inferring invariants from data | **Partly** | Learnability bounds (PAC / identification in the limit) are theorems; *which* invariants a given corpus yields is measured |
| The grounding problem | **Partly** | Formalizable as identifiability; Gold-style results bound it. The rest is measured |
| Verification as practice | **Partly** | Costly signaling has equilibrium models (Spence); separating-equilibrium existence is provable |
| The Cure monitors coupling, not consistency | **Partly** | The half about extraction and interventional knowledge is Pearl's Causal Hierarchy Theorem, already noted (`../cure/coupling-and-attractors.md` §4) and now read as proof |
| Consistency against open-endedness in the Cure | **Candidate** | Looks like a tradeoff/impossibility theorem (cf. stability-plasticity). **Not yet searched** |
| UL as an emergent universality class | Mixed | Class structure provable; membership measured |
| Whether a given system out there is an instance of UL | **No** | A membership question about contingent objects: measured, by locating the system |
| Surface diversity with coarse-grained invariants | **No** | WALS is data |
| UWS on the AMR benchmark; the Cure on a ripple-effect benchmark | **No** | Benchmarks by construction. *AMR is an **English-only corpus** with English predicate lexicon and English annotators: a stress test. Universality is read where the mathematics is the same (`../surveys/research-register.md#D2-c`).* |
| An attractor toward autonomy (`../cure/coupling-and-attractors.md` §2) | **No** | Taxonomic proposal |
| The enactive reading of meaning (`../cure/theosis.md` §5) | **No** | Philosophical position |
| Prevention or repair in the Cure | **No** | A chosen setting in the engineering design |
| The emergent-communication literature | **N/A** | A literature review |
| The IR's position against prior art | **N/A** | **A task**, and it moves to the task list |

**About half of these questions are reached by proof, wholly or in part**: of the 23 as then
listed, 8 wholly and 4 in part, with one more mixed and one a candidate. Mathematical questions had
been waiting in an empirical queue.

---

## 2. Löb's theorem and the Cure's self-trust

This obstruction bears on the Cure's architecture directly, and it belongs in the design from the
start.

> Löb's theorem: **"No system T can trust its own proofs until it witnesses them."** For any formula
> φ and theory T at least as strong as PA, T proves (□φ → φ) **only if** T proves φ outright.
>
> **The Löbian obstacle:** *"an agent cannot trust itself generally... and therefore cannot trust its
> future self to achieve goals."* Consequence: *"an agent X can only 'trust' the reasoning of an
> agent Y with a **strictly weaker** reasoning system than themselves."*

### Where it applies

**The Cure is a system that repairs representations and must trust that its repairs preserve
invariants.** The moment the Cure is part of the system it repairs, or repairs a successor version of
itself, Löb applies:

- **A self-repairing system does not verify, at equal logical strength, that its repairs are
  sound.**
- **A parent does not verify a successor of equal or greater strength.** Trust flows only *downward*
  in strength.

This is a theorem, so the design works with it: MIRI's tiling-agents work exists precisely because
the obstacle is real. The proposed routes past it (waterfall constructions permitting an infinite
descending chain of trust; source-code-visible agents proving mutual cooperation) all pay, either in
strictly weakening successors or in changing the logic.

### The architectural decision it sets

The Cure is **external to and stronger than** what it repairs, **or** the design explicitly accepts
a descending strength chain, **or** it sets proof-based self-trust aside for something weaker
(probabilistic, empirical). **That decision is made on paper, before implementation.**
`../framework/external-anchor.md` adds a route for the semantic layer: checking as a structural
comparison against a fixed external reference. Löb's theorem concerns proofs about proofs, so the
comparison lies outside its regime.

---

## 3. Rice's theorem and semantic equality

> **Rice's theorem: all non-trivial semantic properties of programs are undecidable.**

The semantic-equality question asks for a decision procedure for "these two structures mean the same
thing." **If the representation is Turing-expressive, Rice settles it: no such procedure exists at
that level of generality.**

### The way through is itself theorem-backed

**Abstract interpretation** is *"a theory of sound approximation of the semantics of computer
programs"* that *"makes the semantics decidable at the cost of precision, but in a way that the
semantics remain sound."* **Galois connections** define the abstract domains, and give a
*calculational* construction: composing abstraction, the concrete operation, and concretization
yields **"the best possible approximation."**

So the semantic checker has a **derivable** design, not a heuristic to be tuned empirically. The best
abstract operator is *computed* from the concrete one.

### And the price is known exactly

The sharp result (Baldan et al., ICALP 2021): *"For abstract program semantics, **any nontrivial
abstract property is undecidable** and every decidable overapproximation **necessarily includes an
infinite set of false positives** which covers all values of the semantic abstract domain."*

**So the Cure's decidable checker has false positives: infinitely many, by theorem.** The design
question is which ones to accept, and that framing comes free with the theorem.

### The IR choice that keeps Rice at bay

The IR normalization strategy (`ir-decision.md`) chose an **acyclic, strongly-normalizing,
non-Turing-complete** core, for confluence reasons (Plump). **That same choice keeps the IR out of
Rice's full reach.** It is load-bearing for *two* independent results, and anything that later
reintroduces general recursion brings undecidability back with it.

---

## 4. AGM / Katsuno-Mendelzon — repair without convexity

Repair as metric projection onto the admissible region 𝒜 is multivalued when 𝒜 is non-convex (the
Hilbert projection theorem needs convexity), and 𝒜 is almost certainly non-convex. This was the
central engineering question of the program.

**A representation theorem gives a route that needs no convexity at all.**

> **Katsuno & Mendelzon proved that the functions induced from faithful preorders are *precisely*
> those satisfying the AGM postulates for revision.**

"Precisely those" is an **if and only if**, a representation theorem. A repair operator satisfying
the AGM rationality postulates **must** be induced by a faithful preorder over interpretations, and
any faithful preorder gives one.

### Why convexity drops out

**A preorder is not a metric.** Minimal change defined by an ordering needs **no convexity, no
distance, no projection**, the three things the metric formulation depended on. Convexity was never a
fact about semantics; it came with choosing metric projection as the formalism.

**What the problem becomes:** a tractable one. "Find a well-defined projection onto a non-convex set"
(ill-posed) becomes **"specify an entrenchment ordering"**: a design problem, with a theorem
guaranteeing that any admissible choice yields a rational operator. That is a change in kind.

And it connects two threads: **epistemic entrenchment is exactly the mechanism for deciding what must
hold and what may change**, the machinery the consistency/open-endedness question needs to locate the
band between rigidity and drift (`../cure/theosis.md` §4).

The Katsuno-Mendelzon characterization has also been generalized *"from propositional logic to the
setting of base revision in arbitrary monotonic logics,"* so it reaches well beyond a toy setting.

---

## 5. Landau theory — the order parameter as a computation

The framework documents name the **semantic order parameter** as the central open question, with a
proposal to test TopSim, context independence, and positional disentanglement as candidates and see
which shows critical behaviour (`../framework/emergent-universality.md` §2, §7). **A derivation is
available for this search.**

> *"The existence of an order parameter... is directly associated to the phenomenon of spontaneous
> symmetry breaking."*
>
> *"As the free energy must respect the symmetries of the system, **its expansion in powers of the
> order parameter must do so as well, which allows it to be constructed systematically**."*

**The order parameter is determined by which symmetry is broken.** Identify the symmetry group *G*
of the disordered (pre-semantic) phase and the residual symmetry *H* of the ordered (semantic)
phase, and the order parameter lives in the coset space *G/H*. That is standard, rigorous, and
mechanical.

**So the research move is not "benchmark three metrics." It is "identify G and H."** And the project
has an unusually good handle on the symmetry side after the Erlangen survival computation.

### Landau, not Noether

**Noether's theorem needs a Lagrangian/action formulation** with continuous symmetries: *"each
continuous symmetry of the Lagrangian is associated with a conserved quantity."* Semantics has no
action principle yet, so the Noether route opens only once one is constructed. **Landau theory
carries no such requirement**: it is phenomenological, needing only an order parameter and a free
energy respecting the symmetry. **Landau is the applicable instrument; Noether is a target that first
needs a semantic action principle.** The two are easy to run together, and keeping them apart keeps
each theorem doing its own work.

---

## 6. What changes

**Two obstruction theorems enter the design:**
1. **Löb** sets an architectural decision about the Cure's self-trust, on paper, now.
2. **Rice** bounds semantic equality, makes abstract interpretation the construction, and makes
   infinite false positives a known cost from the start.

**One construction moves onto a better foundation:**
3. The Cure's repair operator is built on a preorder: **AGM / Katsuno-Mendelzon gives a
   representation theorem that needs no convexity.**

**One empirical search becomes a derivation:**
4. The semantic order parameter follows from the *G/H* symmetry-breaking structure. Identify the
   groups rather than benchmarking candidate metrics.

**Housekeeping:**
5. The IR's position against prior art is a task, and it moves to the task list.
6. Consistency against open-endedness is the most promising candidate for a tradeoff/impossibility
   theorem. Searching the stability-plasticity literature is the next construction.

**And the reusable lesson:** three of the four results are **decades-old theorems in fields the
project already cites**. They surfaced once the questions were read as mathematical. **The audit is
worth repeating whenever the list of open questions grows.**
