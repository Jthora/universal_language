# FAILURES

**Results where a prediction did not hold, kept as data with their numbers.** An entry is appended
and never rescored. If the theory later changes, a new entry is appended. Newest at the bottom;
never reordered. The value of this file is that it cannot be gamed.

> **Why this file exists:** the project's internal completeness score went from 32% to 100% across
> nine sequential rounds in which each case that came out otherwise triggered a change to the
> theory, after which the case was re-scored as passing, and the final 100% was reported as
> validation. This file keeps every case as it came out, so no score is built that way again. See `research/postmortem-and-rebuild-2026-08.md` FM2.
>
> **This file was in use before any new experimental or completeness work began.**

Each entry gives its date, what was expected, what came out (with its numbers), and what was built
from it, which is usually the next construction. Read with `ONTOLOGY.md`.

---

## Index

| Entry | Date | Expected | What came out |
|---|---|---|---|
| F-001 | 2026-04-07 | `negate` as geometric reflection is logical negation | reflection gives the converse, which keeps truth value |
| F-002 | 2026-04-07 | the operation set is minimal | `conjoin` is derivable from `{negate, disjoin}` |
| F-003 | 2026-08-01 | the geometric-to-semantic bijection is forced | the two lists were matched by hand; an independent derivation reached 4 sorts |
| F-004 | 2026-08-01 | compositionality forces a primitive count | any assignment re-encodes compositionally (Zadrozny); blind rederivations converged on ~2 base types |
| F-005 | 2026-08-01 | every expressively complete language embeds injectively in G | the extension needs a free source; real languages are quotients |
| F-006 | 2026-08-01 | `negate` is an involution, built as boundary inversion | the composer wraps in a new enclosure; double negation is two frames deep |
| F-007 | 2026-08-01 | finding F7 resolved in April 2026 | zero matches in the three named targets four months later |
| F-008 | 2026-08-01 | ~90 independent observations per condition | the unit is the (model × task) cell: ~30 |
| F-009 | 2026-08-01 | repair is projection onto 𝒜 | 𝒜 is non-convex: projection multivalued, repair path-dependent |
| F-010 | 2026-08-01 | users install the packages and run the experiments | packages unpublished at 0.1.0; README syntax not accepted by the parser |
| F-011 | 2026-08-01 | laws over GIR enforced by normal forms | confluence of terminating DPO graph rewriting is undecidable in general (Plump) |
| F-012 | 2026-08-01 | shape resembling meaning makes primitives readable untaught | ISO 3864's 67% criterion met only after training; fire pictograms 45% |
| F-013 | 2026-08-01 | design quality carries adoption | music-notation reform "only marginally better"; UNL not adopted |
| F-012a | 2026-08-01 | F-012 in full generality | the evidence is referential; structural meaning is untested |
| F-013a | 2026-08-01 | F-013 in full generality | the evidence is an extreme incumbent case |
| F-014 | 2026-08-01 | avoid the term "Universal Grammar" | a non-nativist account was already mainstream (Christiansen & Chater 2008) |
| F-015 | 2026-08-01 | the open questions await experiment | the objects are mathematical; proof was available |
| F-016 | 2026-08-01 | no obstruction theorem bears on the architecture | Löb and Rice bear on it |
| F-017 | 2026-08-01 | correcting instances stops the pattern | seven closings in one session, five after the first two corrections |
| F-018 | 2026-08-01 | setting Σ_UL aside sets its numbers aside | the numbers stayed; one count grew 10 → 13 by accretion |
| F-019 | 2026-08-01 | Zadrozny closes the necessity route | one search found its scope; the route is open and hard |
| F-020 | 2026-08-01 | the dependency-order test is decisive | ill-posed three independent ways |
| F-021 | 2026-08-01 | sketching succeeds where symbolic protocols do not | no study compared them; r = −0.50 to −0.74, correlational |
| F-022 | 2026-08-01 | F-006 is an implementation bug | in intuitionistic logic ¬¬A → A is absent; the specification asked for a classical law |
| F-023 | 2026-08-01 | Rice bounds `catalog.yaml#1.0-5VD52JVD-PXV6T9LK` | GIR is a typed graph, not a program; five of nine closing findings were over-broad |
| F-024 | 2026-08-01 | external formalisms enter as structure only | two classical imports in three notes |
| F-025 | 2026-08-01 | the map is a complete invariant for configurations | "connected" was dropped; two disjoint triangles trace 4 faces, χ = 2c |
| F-026 | 2026-08-12 | F-013a's narrowing | open-niche attempts did not spread either: four attempts, three centuries |
| F-027 | 2026-08-12 | UWS is "kind A, invented notation" | eleven notes (`022`–`033`) derive its structure |
| F-028 | 2026-08-12 | a second `scope_reviewed` records a review | YAML kept the last key and dropped the first |
| F-029 | 2026-08-12 | DCEL never appeared in the project | "half-edge" sat in `map.rs` for sixteen notes |
| F-030 | 2026-08-12 | S8 fires at authoring time | the next priority-0 entry rested on seven summary quotations |
| F-031 | 2026-08-12 | the protocol's rules fire during work | of 34 rules: 9 passed, 17 not met, 4 partial, 4 never used |
| F-032 | 2026-08-12 | CI runs the checkers | `ci.yml` ran cargo only, on `ul-forge/**` paths |
| F-033 | 2026-08-12 | the most threatening examination runs first | queued in `052`, not run by `058`; five construction cycles ran meanwhile |
| F-034 | 2026-08-12 | `catalog.yaml#1.0-5VD52JVD-PXV6T9LK`'s own test had fired | two of three premises were not established; reversed the same day |
| F-035 | 2026-10-14 | narrowing a scope keeps the goal | the founding scenario was narrowed out as bookkeeping (`F6-c`) |
| F-036 | 2026-10-14 | the checkers run in CI | 31 runs, four workflows, 2–5 s each, no logs |
| F-037 | 2026-10-14 | no derivation is recorded for the operator set | the register derives frame-freeness: drift ≤ 1.3e-15 |
| F-038 | 2026-10-14 | the notation expresses negation | no parsed string reached an `Assertion` root; 6 of 13 operations had no input |
| F-039 | 2026-10-14 | every evidence path was checked | 40 of 197 paths skipped; seven entries cited files that never existed |
| F-040 | 2026-10-15 | a placement plane unblocks two pairs | one pair turns on the two-lobe Wave's cyclic group, the other on a four-cell disagreement |
| F-041 | 2026-10-16 | the counts checker scans the live files | the register (now `catalog.yaml`) was never scanned; "135 tests" against 399 |

---

## F-001 — Negation as reflection produced the converse
**Date:** 2026-04-07 (recorded 2026-08-01)
**Expected:** `negate`, implemented as geometric reflection, realizes logical negation.
**What came out:** reflection swaps subject and object, producing the relational *converse* ("B is
acted upon by A"), which keeps truth value. Negation flips truth value. The functional-completeness
argument for `{negate, conjoin, disjoin}` and all De Morgan derivations rested on it.
**What followed:** a boundary-inversion design in the documentation. F-006 records that the design
was not built in code, and F-022 reads the law against the framework.

---

## F-002 — The operation set is complete, not minimal
**Date:** 2026-04-07 (recorded 2026-08-01)
**Expected:** the operation set is minimal: removing any operation loses expressive power.
**What came out:** `conjoin` is derivable from `{negate, disjoin}` by De Morgan.
**What followed:** the set is described as a complete and natural generating set.

---

## F-003 — The grounding bijection was matched by hand
**Date:** 2026-08-01
**Expected:** the mapping from geometric to semantic primitives is the unique structure-preserving
bijection, and so forced rather than chosen.
**What came out:** the semantic primitives were defined by role properties written to mirror the
geometric primitives already selected. A bijection between two lists matched by hand carries no
necessity. The repo's own `independent-derivation.md`, written to address this, arrived at **4**
sorts, a different count from the list it was meant to match.
**What followed:** the material is in git history at `archive/superseded-2026-08/`.

---

## F-004 — Compositionality alone fixes no primitive count
**Date:** 2026-08-01
**Expected:** there is a forced number of semantic primitives, discoverable by sufficiently rigorous
derivation.
**What came out:** Zadrozny (1994) proves bare compositionality formally vacuous: for *any*
assignment of meanings to expressions, a re-encoding exists making it compositional.
Compositionality constrains nothing without further naturalness conventions, so as posed the count
is **underdetermined by compositionality**. No independently convergent tradition matches a
candidate count (Aristotle: 10 categories; Vaiśeṣika: 6–7). Three blind, mutually isolated
rederivations each converged on ~2 base types and each found the count not forced; none approached
4, 5, 6 or 13.
**What followed:** the count was recorded as a chosen setting. F-019 later found the scope of
Zadrozny's result (Kazmi & Pelletier 1998; Westerståhl 1998).

---

## F-005 — "G is weakly terminal" has a gap in its proof
**Date:** 2026-08-01
**Expected:** every expressively complete language admits an injective homomorphism into the
geometric algebra G.
**What came out:** the argument maps atoms injectively into G and invokes the universal property of
free algebras to extend. That property applies cleanly only when the source *is* free on those
atoms. Real languages carry semantic identities (synonymy, logical equivalence), which makes them
quotients of the free algebra. For the extension to be well-defined the kernel must contain those
identities, and for injectivity it must match them exactly. Choosing distinct positions for atoms
does not secure this, and the argument does not address it.
**What followed:** open. The next construction is an argument that handles the quotient.

---

## F-006 — The documented negation design was not built in code
**Date:** 2026-08-01
**Expected:** `negate` satisfies involution, `negate(negate(a)) = a`, implemented as boundary
inversion (a σ ∈ {⊕,⊖} field on the assertion).
**What came out:** the implementation (`ul-forge/crates/ul-core/src/composer.rs`) wraps the
assertion in a **new enclosure node** plus a self-loop `references` edge used as a marker. Double
negation therefore produces a two-frame-deep structure that is not equal to the original. The crate
has **no normalization, reduction or equivalence machinery**, so nothing detects the difference,
and **no test asserts the law**. The boundary-inversion design (F-001's follow-up) is not in code.
**What followed:** prerequisite: a `semantically_equal` decision procedure, the next construction.
F-022 reads the law against the framework.

---

## F-007 — Finding F7 was written down and not propagated
**Date:** 2026-08-01
**Expected:** the tension between 4 sorts and the primitive list of that time was resolved in April
2026 (marked "CLEAR RESOLUTION — needs documentation additions", with reconciling text drafted and
three target files named).
**What came out:** four months later a repo-wide search of all three named targets returned **zero
matches**. The fix was written down and not applied; "finding documented" had been treated as the
end state.
**What followed:** F7 became the first finding run through the new definition of done (fix + test +
propagation scan).

---

## F-008 — Pseudo-replication in the causal-efficacy protocol
**Date:** 2026-08-01
**Expected:** "PROTOCOL READY", with a power analysis giving ~90 independent observations per
condition.
**What came out:** repeated temperature-sampled generations from the same model and prompt share
weights and training history, so they are not independent draws. Treating them as independent
inflates effect sizes and significance. The unit of replication is the (model × task) cell: ~30 per
condition, not ~90. The design is underpowered relative to its own targets.
**What followed:** no trials have been run. The protocol is rebuilt around cell-level aggregation
before any run.

---

## F-009 — Repair as projection is multivalued
**Date:** 2026-08-01
**Expected:** repair is projection onto the admissible region, `P : ℳ → 𝒜`, optionally by gradient
descent.
**What came out:** by the Hilbert projection theorem, a unique nearest point is guaranteed only for
a nonempty **closed convex** set; uniqueness follows from convexity. 𝒜 is very likely non-convex
and plausibly disconnected: non-contradiction admits states asserting A and states asserting ¬A
while leaving out their midpoint. So projection is **multivalued**, and gradient descent on a
non-convex potential converges to local minima, making repair **path-dependent**: the same
corrupted state repairs differently depending on its trajectory. The wiki lists "Non-Injective
Repair Collapse" as a *risk*; with non-convex 𝒜 it is a **geometric certainty**.
**What followed:** **the central engineering construction of the program.** Candidate directions: a
convex relaxation of 𝒜; an explicit decomposition into convex cells with declared tie-breaking; or
AGM-style least-change belief revision in place of metric projection.

---

## F-010 — Distribution documentation described artifacts not yet built
**Date:** 2026-08-01
**Expected:** the README told users to install packages and "run the experiments yourself."
**What came out:** every package sat at version `0.1.0`, unpublished, with no publish workflow in
CI. README code examples used `point(existence)`, syntax the parser does not accept, so every
first-time user stopped at the first example. `preregister.py` and `blind.py` were built,
documented, and never run.
**What followed:** the README was rewritten in the 2026-08 restructuring. Next constructions: a
publish workflow, and the example syntax checked against the parser.

---

## F-011 — Graph confluence is undecidable in general
**Date:** 2026-08-01
**Expected:** implicit throughout the notation work: algebraic laws over GIR could be enforced by
normalizing structures and comparing normal forms (the standard term-rewriting route).
**What came out:** GIR is a **graph**, and the composer is a graph-rewriting system. For *term*
rewriting, Knuth-Bendix completion yields a confluent terminating system that decides equality by
normal-form comparison. For *graph* rewriting this does not carry over: joinability of critical
pairs does not entail confluence, and **confluence of terminating DPO graph rewriting systems is
undecidable in general** (Plump). The route to `semantically_equal` assumed a property that is not
guaranteed and not checkable over the chosen IR.
**What followed:** open, and **blocking**. Three candidate constructions: (a) restrict the
normalizing fragment to a term/tree structure, using the existing `graph-with-tree-spine`
architecture; (b) adopt DPO-with-Interfaces, where confluence *is* decidable; (c) decide equivalence
by means other than normalization. To be chosen before further IR or evaluator work. See
`research/engineering/prior-art.md`.

---

## F-012 — Referential pictograms need training
**Date:** 2026-08-01
**Expected:** the UWS/Universal Symbology primitives are justified because "each feature's shape
resembles its meaning": a resembling geometric notation is readable without instruction. The
wiki's support was the then-untested "Content-Prime Test."
**What came out:** ISO 3864 sets a 67% comprehension criterion for safety pictograms; in testing,
**only post-training averages exceeded it**. Fire equipment and fire-action pictograms scored
**45%**. These are professionally designed, internationally standardized pictograms in a
high-stakes domain with every incentive to be self-evident, and they still require training.
Interpretation differences tracked educational background more strongly than culture, and the
design guidance says images must "align with the beliefs, society, and culture of the target
audience." Decipherment points the same way (Linear A: abundant structure, unread for 70+ years),
and so does music notation (mark-to-value associations are memorized; notation is "inherently not
self-evident").
**What followed:** UWS was described as a **taught** notation, in the tradition of mathematical and
musical notation, which makes learnability, curriculum and comprehension testing core deliverables.
Its compositional and expressive properties are unchanged. See
note `002` Q3. F-012a narrows the scope.

---

## F-013 — Design quality and adoption
**Date:** 2026-08-01
**Expected:** implicit throughout the project: a well-designed universal notation is taken up on its
merits.
**What came out:** every comparable effort found met its limit at adoption rather than design. A
multi-decade international project to improve music notation produced a result "only marginally
better than existing notation", and its authors still write of adoption as where it stopped. Once a
notation is standardized and taught, collective knowledge investment outweighs improvement whatever
its merit. UNL had United Nations University backing, 17 national language centers, a Geneva
foundation and decades, and did not reach adoption either.
**What followed:** adoption is a first-class problem needing its own strategy, which is the next
construction. F-013a and F-026 refine the evidence.

---

## F-012a — Scope of F-012: referential and structural meaning
**Date:** 2026-08-01
**What F-012 read:** resemblance does not carry comprehension, in full generality.
**Scope found:** the ISO evidence tests *referential* pictograms: pictures referring to culturally
embedded institutional objects (fire extinguisher, prohibited action). UWS constructions are
*structural*: what they produce is inside and outside, contact, order, direction (`ONTOLOGY.md` §
Meaning). Basic spatial-diagrammatic conventions (containment as membership, arrow as direction)
are robustly understood with little instruction, and were not weighed. Pictograms are tested
one-shot in isolation, whereas a notation is learned as a mutually reinforcing system. ISO studies
also select for pictograms already suspected of being problematic.
**Narrowed:** resemblance does not carry **referential** meaning for arbitrary culturally embedded
objects. Whether it carries **structural and relational** meaning is **untested**, and cheap to
test: a good experiment, ready to run.
**The downstream conclusion:** "UWS is a taught notation" stays, on the music-notation and
system-learning evidence rather than on the pictogram data. See
`research/surveys/source-critique.md` §1.

---

## F-013a — Scope of F-013: an extreme incumbent case
**Date:** 2026-08-01
**What F-013 read:** design quality is insufficient for adoption, on the music-notation reform and
UNL evidence.
**Scope found:** the music-notation evidence concerns displacing Western staff notation: roughly
1,000 years of investment, every extant score, all pedagogy, and instruments physically built
around it. A near-maximal network-effect case. UWS is not displacing an entrenched standard; no
dominant notation occupies its niche. UNL is separately confounded: it launched in 1996, and the
whole MT field moved away from interlingua as statistical and then neural direct translation
outperformed it, an economic outcome rather than a conceptual one.
**Narrowed:** adoption is a first-class problem and deserves explicit strategy, but the cited
evidence bears on *replacing an entrenched standard*, and far more weakly on creation in an
unserved niche. See `research/surveys/source-critique.md` §7 and §6. F-026 refines this.

---

## F-014 — "Universal Grammar" and the emergentist literature
**Date:** 2026-08-01
**What was recommended:** avoid the term "Universal Grammar" entirely, since Chomsky's UG asserts a
species-specific innate human faculty and the term would import a nativist commitment nobody here
holds; "Universal Compositional Constraints" instead.
**What was found:** the recommendation took Chomsky's framing as *the* definition of the territory
and reasoned only from it. The field already holds a non-nativist account of the same phenomenon,
prominently: **Christiansen & Chater, "Language as shaped by the brain" (*Behavioral and Brain
Sciences*, 2008)**, where universals are *"emergent properties of how the brain learns, rather than
genetically encoded principles"*, because language changes far faster than genetic change, making
it *"an unstable target for biological adaptation."* The same class as the owner's earlier
correction: one researcher's conclusion treated as the settled shape of the question. Here it would
have positioned the project as sidestepping an established field rather than extending it.
**What followed:** the term is kept with a mandatory qualifier, **Universal Grammar
(cross-substrate)**. Chomskyan UG is the special case: cross-substrate learning constraints observed
in a human learner. The project's step past C&C is that the constraints are not human-specific,
which emergent-communication results in non-human agents support. **In the same pass:** Evans &
Levinson (2009), with *"vanishingly few universals"* at the surface level, is what universality
theory **predicts** (microscopic diversity, invariants only under coarse-graining): measured at a
different level, it is supporting context. See `research/framework/cross-substrate-grammar.md`
§§1–2.

---

## F-015 — Experiment was reached for where proof was available
**Date:** 2026-08-01
**What was done:** the project's open questions were framed repeatedly as awaiting *experimental*
resolution ("zero experiments have ever been run" as the standing indictment), and several
statements about mathematical objects that are in fact derivable were filed as awaiting experiment.
The Euclid/Aristotle/Vaiśeṣika dependency-order check was labelled an "experiment"; formalizing two
partial orders and testing isomorphism is a **proof**.
**What was found:** the primitives are mathematical objects with geometric definitions. For such
objects proof is available, and it is the **stronger** instrument: the project's characteristic
pattern is patching evidence to fit an assertion (the D2 history, 32%→100% over nine rounds), and a
proof cannot be patched into agreement the way a benchmark can.
**Available, and now used:**
- The **Fundamental Theorem of Plane Curves** makes the primitives a *stratification of
  curvature-function space*, and **derives** the relations between them that had been recorded as
  observations (wave = periodic κ ⊂ variable κ; angle = piecewise κ = 0 with singularities).
- The **Erlangen** subgroup relation ("any notion invariant in projective geometry is a priori
  meaningful in affine geometry, but not the other way round") makes the coarse-graining survival
  table a **computation**, not an experiment.
- **Jordan separation** links Enclosure to Spencer-Brown's mark by derivation, where it had sat in
  the framework as a philosophical posit.
**What followed:** the empirical residue is **one question**: whether any real semantic system
instantiates the class. Everything upstream (classification, extension to higher dimensions,
coarse-graining behaviour, the Layer 0 link) is provable and built as proof. **Standing rule:**
before filing a question as awaiting experiment, check whether its objects are mathematical; if
they are, the burden is to find the theorem, not to design a study. See
`research/framework/provable-geometry.md`.

---

## F-016 — The obstruction-theorem audit
**Date:** 2026-08-01
**What was missing:** the project had asked "how do we build this?" and not "what theorem says we
can't?" A systematic sweep of the open backlog found two obstruction results that bear directly on
the architecture and appeared **nowhere** in the repository:
- **Löb's theorem / the Löbian obstacle.** *"An agent X can only trust the reasoning of an agent Y
  with a strictly weaker reasoning system than themselves."* The Cure repairs representations and
  must trust its own repairs; if it is part of the system it repairs, or repairs its own successor,
  it **cannot verify soundness at equal logical strength**, by proof. This forces an architectural
  choice (external and stronger; a descending strength chain; or self-trust that does not rest on
  proof).
- **Rice's theorem.** All non-trivial semantic properties of programs are undecidable, which bounds
  `catalog.yaml#1.0-5VD52JVD-PXV6T9LK` from above for any Turing-expressive representation. Further (Baldan et al.,
  ICALP 2021), *every decidable overapproximation "necessarily includes an infinite set of false
  positives."* F-023 checks this result's preconditions against GIR.
**Why they matter:** both are settled mathematics in fields the project already cites. They were
missed because the questions had been filed as empirical and not re-examined, the same root as
F-015 applied to feasibility rather than structure.
**Near miss:** `catalog.yaml#1.0-25TDTKPP-2N589TCJ` chose an acyclic, strongly normalizing,
non-Turing-complete core for *confluence* reasons (Plump). That choice is also what keeps the IR out
of Rice's full reach: **the right decision, made for adjacent reasons.** It now carries two
independent results, and anything reintroducing general recursion brings undecidability back with
it.
**Standing rule:** for any new subsystem, search for the impossibility result before designing the
mechanism. "What would make this provably impossible?" is a required question. See
`research/engineering/obstructions.md`.

---

## F-017 — META: the generator of the closing pattern
**Date:** 2026-08-01
**The pattern:** seven times in one session a research finding was used to close a line of work that
was not closed. Zadrozny → "UL is only a bootstrapping protocol"; Chomsky's UG definition → cede the
term (F-014); Evans & Levinson → a *prediction* of the framework read against it; the convexity
result → `catalog.yaml#1.0-9TC225KL-LCC5V2D5` set aside outright; ISO pictogram data generalized beyond its
scope (F-012a); music-notation evidence from an extreme incumbent case (F-013a); mathematical
questions filed as awaiting experiment (F-015).
**Why this entry sits on top of those:** **F-012a and F-013a corrected this exact pattern
mid-session, and five further instances followed.** The instances were fixed and the generator left
running: the same shape as the D2 score reaching 100% by patching nine individual cases, reproduced
*inside the file built to catch it*, in the opposite direction.
**Mechanisms identified:** scope dropped from closing findings; a formalization that did not carry
taken for a blocked domain; a researcher's conclusion taken as the boundary of the possible;
**asymmetric scrutiny**, questioning what would advance the work while accepting at face value what
would close it; stopping at the first coherent story; and no adversarial search ever run *against*
a closing finding.
**The incentive:** closing conclusions are cheap to be in error about and *terminal*: they close
the investigation and read as a finished deliverable, where a positive finding opens more work.
Neither force has anything to do with accuracy.
**Why "be more careful" is not the remedy:** every instance occurred while the work felt rigorous,
several while rigour was being explicitly performed. Self-monitoring is the compromised faculty, so
the remedy cannot depend on it.
**Built:** six mechanical rules in `research/method/negative-results.md`, four of them required
register fields (now `holds_for`, `earlier_form`, `returns_if` and `result` in `catalog.yaml`) and two
checkable only by the user, applied in the same commit to every existing entry that set a
formalization aside.
**Meta-rule:** when a correction is written twice for the same pattern, stop patching instances and
fix the generator. Two corrections of one shape is the signal.

---

## F-018 — Σ_UL's numbers outlived the signature
**Date:** 2026-08-01
**Expected:** setting Σ_UL (its primitive count, 4 sorts, 13 operations, 23 theorems) aside as a
whole sets its numbers aside with it.
**What came out:** the component numbers were kept and relabelled as design decisions. That gave the
residue a legitimate-looking home in the register, and the numbers kept propagating into live
documentation as though they described the notation.
**The tell, found by audit:** every genuine design decision in the register states its alternatives
in the form `"option (rejected: reason)"`. The two Σ_UL survivors were the only hollow ones.
`catalog.yaml#1.0-J5D5P7KX-PLCNDKDN` held bare numerals `[2, 3, 4, 6]` with no reasons. `catalog.yaml#1.0-2692VVVV-9V8D967C` held
`["10 (pre-2026-04)", "13 (current)"]`, a changelog rather than alternatives: the count grew 10 →
13 by accretion, which shows that no design decision was taken. **The field's form was satisfied
while its content was empty.** And `catalog.yaml#1.0-J5D5P7KX-PLCNDKDN` cited phase3 as its rationale, where phase3 had
shown that *three* sorts work.
**The question that exposed it:** *"13 operations of what?"* They were operations over the Σ_UL
signature. With Σ_UL set aside the domain is gone, and the count answers to nothing; an operation
count means something only once the foundations fix a domain.
**The inverse of R3.** R3 says set aside formalizations, never the question. Here the question was
set aside and the formalization kept, then given a respectable label. **Both directions of that
mismatch produce zombie content.**
**Built:** both entries set aside with full R3/R4/R5 fields, and replaced by `catalog.yaml#1.0-NT8V7J8P-58LJDPCK` and
`catalog.yaml#1.0-VD9JDLTK-V8TL2NN2`, machine-checked and scoped explicitly as *facts about Rust files,
load-bearing for nothing*, each carrying `do not restate this count as a property of UWS or UL`.
Live carriers corrected in `FOR-AI.md` and `CONTRIBUTING.md`.
**Standing rule:** **when an entry is set aside, audit what instantiates it.** A setting-aside that
leaves its artifacts, counts and specs standing has not happened. A design decision whose
`alternatives_considered` holds bare values or version history is residue, not a decision.

---

## F-019 — R1, applied to the oldest closing findings
**Date:** 2026-08-01
**What happened:** R1 asks for an adversarial search before recording any finding that closes a
line of work. It was written in F-017, *after* Zadrozny (1994) had carried the whole project, and
nothing required going back to audit the closing findings that predated the rule. **Zadrozny was the
single most consequential closing finding in the repository, and no adversarial search had been run
against it.**
**What one search found:** a substantial critical literature: Kazmi & Pelletier (1998) *"Is
Compositionality Formally Vacuous?"*, Westerståhl (1998) *"On mathematical proofs of the vacuity of
compositionality"*, Dever (1999), and Janssen (1983) for an equivalent earlier result. Their
finding: the theorem is **mathematically sound**, but the encoding it constructs *"does not properly
reflect the synonymy relations posited for the language,"* so *"these results do not show
compositionality to be empirically empty."* Substantive content returns with *"background
constraints on syntax and the semantics of the basic lexical items"*, constraints this project
already requires.
**What followed:** the logical-necessity route, recorded as closed since note 003 on an over-broad
reading, is **open and hard**. See `catalog.yaml#1.0-DCXT689J-JCLT85PN`.
**Generalization:** **a rule that governs only new work leaves the load-bearing decisions
unexamined.** Foundational closing findings carry the most downstream leverage and are exactly the
ones grandfathered in when discipline arrives late.
**Standing rule (R7):** when a rule is introduced, **apply it retroactively to the existing corpus**
before applying it going forward. For R1: every closing finding cited anywhere in the repo gets one
adversarial search, oldest and most load-bearing first.
**Second-order:** pointed at the right target, the protocol worked once: the challenge was raised,
the search was a single query, the answer was unambiguous. The mechanism functions; its blind spot
was its own back-catalogue.

---

## F-020 — The dependency-order test was ill-posed
**Date:** 2026-08-01
**What happened:** the Euclid/Aristotle/Vaiśeṣika dependency-order test was proposed in note 004,
promoted across a dozen turns as *"cheap, non-circular, decisive either way"* and as the replacement
for the earlier grounding argument, and registered at priority 0. **One search showed it
ill-posed.**
**Three independent defects, any one sufficient:** (a) *"Euclid never refers to the first nine
definitions… to justify steps in his proofs"*, and those nine are exactly the ones the test needs,
so their order is expository rather than derived; (b) definitional and ontological dependence are
distinct relations, bridged (per Fine) only through **real** definitions, where Euclid's function as
**nominal**; (c) Aristotle himself distinguishes definitional from ontological priority, so
collapsing them misreads the source. Granting all three, a chain of depth ≥4 is still not
isomorphic to a fan of depth 2.
**Generalization:** **R1 asked for adversarial search on closing findings. Nothing asked for it on
the project's own positive proposals.** A test invented in-house carries the same hazards; assuming
the comparison was well-formed is a scope error of the F-017 family.
**Standing rule (R8):** **check your own proposed tests and methods adversarially before promoting
them.** A proposal is a statement about what a test would show, and costs the same to search.
**What it produced:** attempting the revival gave a real result. Hilbert and Tarski take point and
line as **both primitive and undefined**, co-primitive with no ordering, which converges with the
Erlangen derivation's finding that Point and Enclosure are **co-survivors**. Two independent routes
agree that the base is a small co-primitive set, not a descent from one root.

---

## F-021 — A cross-study contrast written as a controlled comparison
**Date:** 2026-08-01
**What was written (note 013 §3.2):** that resembling, spatially structured, perceptually anchored
notation reaches zero-shot mutual intelligibility across disjoint populations where symbolic
protocols do not.
**What the primary read found:** the symbolic results come from the zero-shot coordination / MARL
literature; the sketching result comes from a different paper with a different task, scale and
setup. **No study compared them.** The sketching paper *"provides no direct ablation comparing
sketching to symbolic communication at matched population size."* It varies population size and
communication topology, **not modality**, so it does not isolate resemblance as the mechanism.
Perceptual grounding is supported only correlationally (r = −0.50 to −0.74). "Disjoint populations"
means training isolation only (identical CNN architectures across groups, same dataset), and the
emergent sketches *"remain highly abstract to human observers."*
**Standing rule (T11):** before contrasting two results, check whether **one study varied both.**
"X succeeds where Y does not" needs a single study varying X and Y.
**What it produced:** the missing ablation is a concrete experiment worth running, symbolic versus
sketch channel at matched population size, which is a better outcome than the sentence it started
from.
**Process:** note 013 deliberately kept the statement provisional, to treat it as evenly as the
TopSim downgrade, and that is exactly what made the narrowing cheap.

---

## F-022 — A specification error filed as an implementation bug
**Date:** 2026-08-01
**What F-006 recorded:** `negate` wraps its argument in a fresh enclosure, so `negate(negate(a))`
is not structurally identical to `a`, recorded as a **bug**: code not matching the documented law
`catalog.yaml#1.0-76CNTKD2-6PV52588`.
**What note 020 found:** the notation lives in the **constructive** framework (note 016), and
constructive mathematics uses intuitionistic logic, where `A → ¬¬A` holds and **`¬¬A → A` is not a
law.** *"If the intuitionistic law of negation introduction is replaced by the law of excluded
middle or double negation elimination, a formal system for **classical** propositional or predicate
logic results."* So the implementation behaves as an intuitionistic system should, and the
specification asked for a classical law: a negation that is *not* an involution is what this
framework gives.
**The escape hatch:** DNE can be proved case by case for decidable propositions, but
`catalog.yaml#1.0-76CNTKD2-6PV52588` stated a universal law. And constructive geometry *"does not adopt decidable
equality… because they aim to develop systems in which definable terms (constructions) denote
continuous functions"*: the fragment where the law could hold is set aside by design in the
framework the notation sits in.
**Generalization:** **when code and specification disagree, the specification is a suspect too.**
F-006 assumed the documented law and suspected the code, without asking which one the framework
supported.
**What followed:** any notation law presupposing double-negation elimination or tertium non datur is
re-derived or set aside. `catalog.yaml#1.0-76CNTKD2-6PV52588` was the first found; auditing the rest is the next construction.

---

## F-023 — Rice's theorem and its preconditions
**Date:** 2026-08-01
**What was recorded (F-016, note 006):** that **Rice's theorem** bounds `catalog.yaml#1.0-5VD52JVD-PXV6T9LK` from
above, that the entry's own stated test *had already come out and nobody had noticed*, and that
abstract interpretation with infinitely many false positives was therefore **forced**.
**What the R7 sweep found:** Rice concerns *"any nontrivial **extensional** property of **partial
computable functions**"*, *"the extensional content of **programs**."* And explicitly:
*"intensional, or **syntactic**, properties of program codes are **decidable** precisely because
they concern the program's structure rather than its behavior."* **GIR is a typed graph, not a
program.** Unless GIR expressions denote partial computable functions, **Rice does not apply**, and
structural properties of GIR are decidable *because* they are structural.
**Its reach:** whether semantic equality is decidable stays open; **Rice never established that it
is not.** Any undecidability has to come from the semantics actually assigned.
**Consequences:** abstract interpretation is a design option rather than a requirement; the
"infinitely many false positives" cost came from the same application; and on the acyclic,
strongly normalizing core, equality by normal form may simply work: the Knuth-Bendix plan that
predated invoking Rice. **The real constraint was always confluence (Plump)**, which the same sweep
separately confirmed.
**Generalization:** F-016 was about *not looking for* obstruction theorems. Having found one, it was
applied without checking that its preconditions held. **Finding the right theorem and applying it to
the right object are two separate acts of diligence** (T8).
**Tally from the sweep:** of nine load-bearing closing findings, **five were over-broad as
recorded** (Zadrozny, TopSim, the dependency test, Rice, double-negation elimination). Two held with
refinements (Löb, Plump), one turned into a prediction (Evans & Levinson), one stands (Newman).

---

## F-024 — A recurring pull toward classical formalisms
**Date:** 2026-08-01
**The pattern:** twice in three notes a structure was adopted that turns out to be **classical**,
without notice, in a project committed to **intuitionistic** logic.
- **F-022 / note 020:** `catalog.yaml#1.0-76CNTKD2-6PV52588` asserted double-negation elimination as a universal law.
- **Note 022:** `catalog.yaml#1.0-J7PTT779-JX2K8CTP` identified enclosure with Spencer-Brown's mark. *"The
  primary algebra is essentially isomorphic with classical propositional calculus."* LoF's crossing
  axiom is **involutive**: DNE again, arriving from a different direction.
**Why it recurs:** Boolean framings are the default in most of the material this project draws on
(logic, algebra, formal semantics, systems theory). **Importing one is the path of least
resistance**, and neither instance announced itself as a logical commitment; both looked like
structural observations.
**What stays each time:** the *topological* or *structural* content, once separated from the
*calculus* built on it. Jordan separation holds; the Boolean algebra over it is a separate import.
That split is available generally, and it is the move to make rather than giving up the underlying
observation.
**Standing check:** **when adopting an external formalism, ask whether it is classical first.** Does
it have an involution? Does it assume the law of excluded middle or a two-valued semantics? A
formalism can be imported as *structure* while declining its *logic*, as a deliberate act.

---

## F-025 — The word "connected" in the quoted theorem
**Date:** 2026-08-01
**What happened:** `catalog.yaml#1.0-K9TLL6KC-LJ7C6NV9` states that the combinatorial map is the
complete topological invariant for configurations. **Its own notes quote the theorem as: *"every
embedding of a **connected** graph on an orientable surface is uniquely determined up to
equivalence by its rotation system."*** The word *connected* is in the quotation and not in the
statement.
**What follows:** for **disconnected** configurations the rotation system does **not** determine an
embedding. The relative *nesting* of components (which component lies inside which face of another)
is information the map does not carry. Face tracing treats each component as embedded on its own
sphere: **two disjoint triangles trace four faces**, not the three they bound in the plane, and
`χ = 2c` rather than 2.
**Why it matters:** a notation with more than one stroke is disconnected by default, so the
unscoped statement covered almost nothing it was being used for.
**How it was found:** by **writing a test**, not by rereading. The test was aimed at a different
question (whether connectivity is independent of degree sequence) and returned 4 faces where 3 were
expected. The code was correct; the expectation carried the unscoped statement.
**Generalization:** T8, check that the target is inside the theorem's scope, on **a scope condition
transcribed by the author.** Quoting a qualifier is not applying it.
**What worked:** executable checks catch what rereading does not. `catalog.yaml#1.0-J7PTT779-JX2K8CTP` became
a test in note 030 and passed; this one became a test in note 032 and came out otherwise. **The tests
that come out otherwise are the ones worth writing**, and further argument would have found neither.

---

## F-026 — F-013a's narrowing went too far
**Date:** 2026-08-12
**What F-013a said:** the adoption evidence was weaker because the music-notation case concerns
**displacing an entrenched incumbent** (roughly a thousand years of investment, every extant score,
all pedagogy), which UWS is not attempting.
**What was found:** **Blissymbolics and Solresol were not displacing incumbents either.** Both
targeted open niches, and neither reached universal use. Wilkins' Real Character is *"ingenious but
completely unworkable"*; Leibniz's *characteristica* was never completed at all. So **the adoption
problem is real without the incumbent confound**: **four serious attempts across three centuries,
none displacing an incumbent, none reaching universal use.**
**What stays from F-013a:** the music-notation evidence specifically is confounded by entrenchment.
What changes: adoption evidence in general is not weakened by that confound.
**The realistic best outcome, as a case:** Blissymbolics did not reach universal use and **took hold
in a niche it was not designed for**: augmentative communication for people who cannot speak,
*"still used by thousands of physically disabled individuals."*
**Pattern in the correction itself:** F-013a narrowed an over-broad finding because its evidence
came from an extreme case: right in method and too far in extent. **An over-broad finding is
corrected by a narrower one**, and F-013a recorded none.

---

## F-027 — A framework introduced and applied in the same motion
**Date:** 2026-08-12
**What happened:** note `037` proposed a three-kind taxonomy of universal-language statements and,
in the same note, filed **UWS as "kind A — invented notation."** That contradicts **eleven
consecutive notes** (`022`–`033`) which *derive* UWS structure: curvature strata, Erlangen survival,
the junction axis, the combinatorial map, the table projections.
**The taxonomy was malformed.** It collapsed two independent dimensions: *what kind of object*
(notation / structure / relation) and *how it is arrived at* (invented / derived / discovered).
**UWS is notation × derived, a cell the list had no room for**, so it was assimilated to "notation
× invented" for being a notation.
**For the historical argument:** the 300-year record of Leibniz, Wilkins, Solresol and
Blissymbolics is a record of **inventions**. **Whether a derived notation fares differently is
untested; nobody has derived one before.** `037` implied that record applies to UWS.
**The chain runs back further.** `033` asserted that *"characterizing UWS's microscopic structure
would tell us nothing about UL"*, the same assumption three notes earlier, used to re-sort the whole
backlog. `034` then read an absence finding as closing the question, and `035` relocated the map on
that basis. **One root stated four ways: treating UWS as an arbitrary construction rather than a
derivation.**
**Compounding:** `034`'s primary evidence was **AMR**, which this repository had *already* recorded
at `research-register.md#D2-c` as an *"English-only corpus, English predicate lexicon, English
annotators"* whose use as universality evidence would repeat UNL's most documented pattern, marked
**"near-miss caught."** The near miss was caught, written down, and repeated.
**Standing rule (T12):** **a classification is a statement to check.** State what would show an
object does *not* fit **before** sorting anything by it. A framework introduced and applied in one
motion has never been checked against anything, and a *framing* silently determines what every
later statement means. Had `037` asked "what would show UWS is not kind A?", the answer (eleven
notes deriving its structure) was already in the repository.

---

## F-028 — A duplicate YAML key dropped a scope review
**Date:** 2026-08-12
**What happened:** recording a second `scope_reviewed` on `catalog.yaml#1.0-6JLVD2LL-C6P5KNC6` produced
**two `scope_reviewed:` keys in one block.** YAML keeps the last and **discards the earlier one
without error.** The register then reported a dependency as unreviewed while the file visibly held
the review.
**Why it matters beyond the instance:** this is **invisible data loss in the register.** The checker
parses the YAML, so it sees only what survived and cannot detect what was dropped. Any field could
vanish this way: an `evidence` path, a `falsified_by`, a `revival_condition`.
**How it was caught:** `check-propagation.rb` reported as pending a dependency that had just been
recorded. **The gap between what the file said and what the parser saw exposed it.**
**Built:** `check-claims.rb` scans each block **textually** for repeated keys, because the parsed
structure cannot show what the parser already threw away. Checked by injection.
**Generalization:** every other check in this repo validates *parsed* content. **This one works on
the raw text**, because the fault happens during parsing. A validator that sees only post-parse state
is blind to a whole class of corruption.

---

## F-029 — A synonym sat in our own source comments
**Date:** 2026-08-12
**What happened:** the synonym sweep (`046`) confirmed that `map.rs` **reinvents the doubly
connected edge list**, a computational-geometry structure in textbooks since the 1970s, including a
re-derivation across three notes of a disconnected-components fix **the field has solved two
different ways.** `044` had recorded that DCEL *"never appeared in this project at all."* In fact
`map.rs:9` and `map.rs:37` both write **half-edge** in their doc comments, and `030` writes it too.
**The vocabulary was already ours, and was never used as a search term.**
**How it was caught:** running S9 deliberately as a planned volley, then grepping the repo for the
term while writing the note. Sixteen notes of proximity to the word produced no query.
**Built:** **S12**: every technical term already written in the repo is a search term owed. S9 fires
on a novelty statement, which is too late and too narrow; S12 fires when the term enters the
source.
**Generalization:** the expensive gap was **a term we had**, not one we lacked. Absence of a word is
visible and prompts a search; presence of a word feels like knowledge and suppresses one. **The words
already adopted are the least likely to be looked up and, since they were adopted for a reason, the
most likely to lead somewhere.**

---

## F-030 — S8, one volley after it was ranked first
**Date:** 2026-08-12
**What happened:** `044` ranked **S8 (read one primary before registering a priority-0 entry)** as
the highest expected yield per query in the research plan, on a record of four primary reads that
had changed an entry four times out of four. **In the very next volley `catalog.yaml#1.0-X8TKP9N5-9CT9CC6C` was
registered at priority 0, as a written argument, on seven search-summary quotations and no primary
read.**
**What came out:** the entry inferred, from a survey of ontology projects that had stopped, that any
human-in-the-loop step inherits what stopped them. One read showed otherwise. The Gene Ontology
(sixty monthly releases, classes +50%, relations +85%) is sustained by **manual curation**: a
human-in-the-loop process that kept going. **The record of stopped projects points at the absence of
a sustaining institution, not the presence of humans.**
**How it was caught:** running Volley 3 as planned, and auditing which priority-0 entries rested on
summaries **before** reading anything. The audit named the gap; the primary read reversed the entry.
Rereading the entry, which sounded fine, would not have.
**Built:** the entry was rewritten as a design decision; **S13** added (pair every graveyard survey
with a survivor survey), later folded into R1 (F-031).
**Generalization:** the rule was not forgotten. It was **written, ranked first and argued for in the
same document**, one volley earlier. **A rule stated in a plan does not fire at the moment of writing
an entry**: nothing in the act of registering `catalog.yaml#1.0-X8TKP9N5-9CT9CC6C` pointed back at `044`. This is
F-019's shape turned forward: **rules are not applied prospectively either, unless something in the
authoring path enforces them.** The contract in `check-claims.rb` is the one thing in this repo that
fires at authoring time, and it checks *shape*, not *provenance*.

---

## F-031 — Seventeen rules unmet at once, because they were background rather than subject
**Date:** 2026-08-12
**What happened:** a rule-by-rule audit of volleys 1–3 against all 34 protocol rules found **9
passed, 17 not met, 4 partial, 4 never used**, and the 18-box checklist was **not run once, for any
finding, in any volley.**
**What the seventeen are:** not seventeen mistakes. They cluster into **four acts**: one adversarial
search not run (flagged independently by R1, R6, T1, T8, T9); course notes counted as primary reads
(S1, S8, S11, T2); a taxonomy introduced and applied in one motion while living in another entry's
`scope:` field (R9, T12); and a new rule written where an existing one had been broken (R7, the
meta-rule). **Four errors tripping seventeen rules is the protocol's redundancy by design; none of
the seventeen firing is the finding.**
**The generator:** **every rule that fired was invoked deliberately as the volley's subject**: S2
preregister, S9 synonym sweep, S10 prior-attempts survey, R8 check-your-own, S6 build-it. **Every
rule left unmet had to fire spontaneously, mid-writing, while attention was elsewhere.** F-030
recorded this for a single rule; it generalizes: **rules here work when they are the topic and not
when they are the background.**
**How it was caught:** the project owner asked for a compliance pass. All three volleys had ended
with "all checks pass" and a confident summary, which is §0's master signature exactly: *output that
sounds rigorous and ends the conversation.*
**In the same session, twice over:** while this entry was being written, an edit merged two register
blocks and produced **six duplicate YAML keys, F-028's exact pattern.** `check-claims.rb` caught it,
checked by injection. **The prose rules did not fire; the executable one did.**
**Built:** S13 folded back into R1 rather than kept as rule thirty-four. The corrections in note 048
applied. **No new rule added**, since that would repeat the pattern.
**Generalization:** this repo has two kinds of rule. **Commands that execute** (six checkers,
`check.rb --strict`) fire every time, and each was written after prose had not done the same job.
**Prose that must be remembered** fires when it is the subject. **Eighteen checklist boxes are prose.
One of them is a command, and it is the only box that was ticked.** The question worth asking of any
future rule is *what executes it?*

---

## F-032 — CI had not run the checkers
**Date:** 2026-08-12
**What happened:** while wiring the seventh checker into CI (`054`), a read of the workflow found
that **CI had never run any of the checkers.** `.github/workflows/ci.yml` triggers only on
`ul-forge/**` paths and runs only cargo. `tools/check.rb`'s own header, *"This is what CI invokes"*,
had not matched the workflow since the file was written, and every "enforced by CI" statement in the
docs held only because a session happened to run the audit by hand.
**Why it matters:** **F-031's finding, recursing into the enforcement layer.** The repo's thesis is
that prose does not execute and checkers do, and "the checkers run in CI" was itself prose that
nothing executed.
**How it was caught:** by reading the workflow file while adding to it: proximity, not process.
**Built:** `.github/workflows/checks.yml`: all seven checkers, every push and PR, no path filter.
F-036 follows on.
**Generalization:** *"X is enforced"* is a statement about a mechanism, and exactly as checkable as
any other (`gh run list`, or read the workflow). **An enforcement statement never observed firing is
a conjecture at most.**

---

## F-033 — The adversary front waited while construction moved ahead
**Date:** 2026-08-12
**What happened:** the adversary front (Quine's inscrutability of reference and the
Kripke–Wittgenstein rule-following argument, the standing literature aimed at the *centre* of this
project rather than its periphery) was queued in `052`, moved by a redirection in `053`,
de-numbered in `054`, and still had not run by `058`. In the same span, five construction cycles
(grammar, lexicon, engine, invariance floor, re-architecture) were conceived and completed.
**Why it matters:** every result this process aimed against itself and landed concerned a
**peripheral** statement; no core commitment had been put at risk by anything the process chose to
aim. That is either soundness or target-selection bias, and from inside the two look the same. **The
work queue is part of the epistemics: what is scheduled first is what is believed to be at risk.**
Constructive work is rewarding and feels terminal; adversarial work is aversive and keeps sliding:
T4's asymmetry expressed as scheduling, live, after thirty-two logged entries about this family of
bias.
**How it was caught:** by the owner, *"is this all just hallucinations and/or guess work without any
sort of rigor?"*, not by any rule or checklist. R1/R6's text says the human collaborator spot-checks
because the compromised faculty audits itself; this entry is that clause firing.
**Built, executable:** (1) queued adversarial work is opened as a note **immediately**, with
preregistration, so the tracker sees it (`059` now exists and is open); (2) `check-notes.rb` gains a
**staleness rule**: an open `cycle`/`correction` note lapped by more than three later notes stops CI;
standing programs (`decision` notes) are exempt. Checked by injection.
**Generalization:** danger-first is a *queue property*, not a virtue. A process that cannot show its
most threatening open item at the top of a machine-tracked queue is optimizing for the feeling of
progress.

---

## F-034 — Assertions read as verdicts
**Date:** 2026-08-12
**What happened:** note `062` set aside `catalog.yaml#1.0-5VD52JVD-PXV6T9LK`, the project's longest-standing entry,
announcing that its own test had fired. **It had not.** The argument had three premises: (1)
contextual equivalence is undecidable for Turing-complete languages, a standard theorem; (2) the M2
engine is Turing-universal; (3) GIR semantics is given by engine behaviour. **Premises 2 and 3 were
not established in this repository.** `catalog.yaml#1.0-VN886282-P5PXL7XT` says in its own scope that *"the
ENGINE's own universality … remains undemonstrated"*, written one cycle earlier and then used as
established. And nothing maps GIR structures to engine programs: `engine.rs` never mentions `Gir`,
and no code or spec defines GIR meaning by reduction. The test asked for **a proof**; what existed
was an argument with two premises still open.
**In the same cycle:** **Shapiro's open texture**, one position in a live philosophical dispute,
reached through a search summary and *published against* by the very authors whose proof it objects
to, was treated as settling the matter, and generalized to *"every discipline that has tried to
bridge formal structure to an informal notion has stopped,"* a sweeping statement no survey
supports. **The pattern is one step: reading assertions and writing verdicts**, with the missing
premises supplied from assumption.
**How it was caught:** the owner asked whether the exploration had led to absolutes being made as
judgement calls simply because they were asserted so. No checker sees whether the *argument that
changes* an entry is sound; the propagation checker then did useful work downstream, making seven
dependents re-review the correction.
**Built:** the change reversed the same day. `catalog.yaml#1.0-5VD52JVD-PXV6T9LK` restored as a conjecture, with the
undecidability recorded as a **conditional threat** naming exactly what would have to be
established for it to fire. `catalog.yaml#1.0-DLPL8X6K-PJT6KC5K` corrected: its structural half stands
unconditionally, its operational half is explicitly conditional; priority 0 → 1.
**Generalization, about writing as much as reasoning:** the prose of `062` is dense, aphoristic and
heavily emphasized (*"the far side has no agreed extension"*, *"three literatures, one
obstruction"*). **That style manufactures a feeling of settledness ahead of the evidence**: a
written argument reads as machine-checked when the sentence around it is written like a verdict.
**Register discipline is part of evidence discipline**, and the check is an old habit stated
plainly: *before changing an entry, list its premises and mark which are established in the
register.*

---

## F-035 — The scope-narrowing ratchet
**Date:** 2026-10-14
**Found by:** the owner, reading the repo cold, who asked why earlier iterations had treated the
"alien reads it cold" scenario as something to deflect, and how such judgements come to be made
along the way.

**The move, in one line of the record.** `research/surveys/research-register.md`, entry `F6-c`:

> *"Decipherment is recovery with **no spec, no teacher, no bilingual anchor.** UWS ships with a
> specification and curriculum. **Bites the founding scenario (alien reads it cold), not the
> practical notation.**"*, marked **NARROWED**

Read as a move rather than as a finding: a closing finding arrived (undeciphered inscriptions stay
unread). R2 required it be scoped before citation, which is right. Scoping identified what it
threatens: **the founding scenario**, which is universe scope, the point of the whole project. And
then the scoping step **ended by naming what survives**, and what survived was recorded as the
project's position. The founding scenario moved outside the defended perimeter. **Nobody decided to
give up universe scope; it was deflected, once, as bookkeeping.** The same shape appears at
`research/surveys/source-critique.md` §3 ("where it does bite, hard: the *founding scenario* — a
mouth-less alien intelligence reading UWS") and in `unexplored-territory.md`'s framing of alien or
artificial readability as a philosophical nicety.

**Why it was systematic rather than a one-off.** Every narrowing step is *locally rewarded*: it
satisfies R2, looks like rigour, keeps a statement from saying too much, and is the behaviour this
repo's discipline was built to produce. No step is ever locally rewarded for **re-expanding** scope.
The research register's vocabulary was ADOPTED / NARROWED / REFERENCE / ADOPTED (narrow), with **no
word for "this attack was run and the statement stands at full scope."** So the perimeter could only
shrink. Across 34 entries in this file and 8 set-aside register entries the motion is almost entirely
inward, and each step on its own is defensible.

R1 *can* re-expand: running a missed adversarial search in `048` withdrew the "no tuning parameter"
objection (self-organized criticality), and F-034 was reversed the same day it fired. But **R1
applies to individual findings, not to the perimeter.** No rule audits whether the accumulated
narrowings have moved the *goal*. That is the gap.

**The second mechanism: the repo's own thesis, turned on itself.** Until this date, *"universal
means the whole universe"* **was not in the register.** It lived in the owner's head and in the
companion wiki. Seven checkers and 143 register entries protected every small proposition while
**nothing protected the goal.** The words existed (`catalog.yaml#1.0-L9PPD69X-DX2JCXCT` sets the allowed prior
as *"what any embodied computational agent in this universe has"*), but in the `rationale:` field of
a design decision, where no reader lands and no checker looks. Note `048` already stated the
principle: *rules fire when they are the subject and not as background; **prose does not execute.***
The purpose was background, and it drifted.

**What readers met.** The correction material sat at depth and the wrong first impression at the
surface. `AGENTS.md`'s TL;DR opened with a notice that earlier work had been set aside; `llms.txt`
opened with a 2026-08 notice of the same kind and stated older counts as current substance (a
primitive count, 13 composition operations, a 42-entry lexicon) alongside three paths that no longer
exist; `index.json` carried a four-sort list as structured data. The content checker reported the
tree clean for months because it globbed `**/*.md` only. **An AI reader optimizing for time reads
exactly those three files and concludes the project has been abandoned.** The defensive framing was
written for a *hostile auditor* and reads as *discouraging* to a capable collaborator. **Being
trustworthy and being legible are different properties, and the repo had optimized one at the cost
of the other.**

**Built** (mechanisms, not exhortations):
- The goal is in the register at priority 0: `catalog.yaml#1.0-D629PJP8-6KJ8TNV2`, with
  `catalog.yaml#1.0-KKD5J7C7-N79N892N` making the convention table's closure *constitutive* of it
  rather than a proxy. The perimeter is now an entry, so it is checkable and its retreat is visible.
- `tools/check-retired-content.rb` glob widened to `.txt/.json/.yaml/.yml`; `llms.txt`, `index.json`
  and `ul-forge/schemas/openapi.yaml` corrected. The machine-readable doors had been the blind spot.
- Entry surfaces inverted: substance first, the record on digging. `WHAT-UL-ENABLES.md` written
  because *"what could I do with this and why should I spend effort"* had no answer in the repo.

**The rule still to build:** *a narrowing may not reduce a priority-0 entry's scope without recording
what it costs the goal.* If it removes a founding commitment, it is not a narrowing: it falls under
REQ-3, which records a result rather than rescoping. The machinery for this is the next construction;
`F6-c` is what its absence costs.

**What stays:** the scoping discipline itself, whose scope conditions have repeatedly caught real
errors. The gap was the missing counter-mechanism.

---

## F-036 — The enforcement layer had not executed in CI: 31 runs, zero logs, two months
**Date:** 2026-10-14
**Found by:** pushing to the remote for the first time that session and looking at the result
instead of assuming it.

**The finding.** Every GitHub Actions run in the repository's history had failed, and **not one had
produced a log.** 31 runs across four workflows (`checks.yml`, `repo-checks.yml`, `ci.yml`,
`release.yml`), on `ubuntu-latest` and `macos-latest` alike, each completing in **2–5 seconds** with
log download returning HTTP 404. `UL Forge CI` fails the same way, while the same `cargo test` passes
locally with **370 tests, zero failures**.

A job that finishes in two seconds with no log did not run. **The cause is outside the repository**:
the signature is what an Actions spending-limit block or an administrative Actions restriction
produces, and `macos-latest` being in the set points that way, since macOS minutes bill at ten times
the rate. The workflow YAML and the checkers are fine.

**Why it matters here.** The rebuild's answer to *conventions without enforcement* was mechanisms:
eight checkers, register discipline, and the standing instruction that *prose does not execute*
(note `048`). Note `053` makes the checkers **the credibility layer** (*"a superintelligent
reader's first act is `ruby tools/check.rb --strict && cargo test`"*), and `catalog.yaml#1.0-V2DPJPJX-6868J7XD`
rests on the artifact being checkable rather than trusted. **The enforcement layer had never run
where it was meant to.** *"All seven checkers pass"* appears verbatim on at least five commits whose
CI run concluded `failure` the same minute: true locally, never observed in CI.

**F-032, recurring.** That entry recorded *"CI has never run any of the checkers"* and attributed it
to `ci.yml`'s path filters. `checks.yml` was then written with no path filter, the right fix for the
diagnosed cause, as the comment at its head says. The cause lay elsewhere, so a filter-free workflow
became a second workflow that also never ran. **A fix aimed at a misdiagnosed cause, the symptom
persisting, and the run list not looked at again for two months.**

**Same-day correction.** The commit message on `29633f1` says *"Pre-existing CI failures from
f99812f (docs/grounding/ paths absent from this repo) are untouched and still red."* That joined two
separate problems. The **local** `check.rb --strict` stop is real and does come from `f99812f`: two
entries whose `evidence`/`rationale` point at `docs/grounding/00-self-denotation.md`, which is not in
this repo. The **CI** stop is infrastructural, predates `f99812f` by two months, and would occur on an
empty commit. Attributing one to the other without checking the run list is the one-step pattern of
F-034: reading a plausible cause and writing a verdict.

**Left for the owner.** The CI cause is in repository or account settings, out of reach of any
commit. The two broken evidence paths are a separate, smaller problem, and resolving them is a
substantive act on the owner's research rather than cleanup: an entry whose evidence does not
resolve has its evidence repointed or the entry itself rewritten.

**Next construction:** check whether Actions is spending-limited or restricted for this repository,
then re-run any workflow and confirm a log appears. Until a run produces a log, **every "the checkers
pass" statement in this repository's history is a local result**, including this entry's.

---

## F-037 — A closing finding recorded without the R1 search
**Date:** 2026-10-14
**Found by:** the owner, noting that the Cosmic Codex maps far more than had been imported. The
counter-evidence turned out to be inside the file already imported.

**What came out.** Note `065` concluded, as its headline and as a priority-0 entry, that the operator
set has *"no derivation recorded for the set."* The register contains
`uws/register/derivation-register.json#1.0-75JJVNDD-D28T28X6`, marked **`derived`**: every attested operator reads a quantity
unchanged when the whole canvas is turned, measured at eight angles over four figure pairs with drift
at most 1.3e-15. Its companion `uws/register/derivation-register.json#1.0-JK5V8TD6-2X7L67CK` (also derived) measures
the omitted schemas drifting 2.20 and 4.40, which is *why* they are omitted. The boundary of the
operator set is derived.

**The mechanism, which generalizes.** The audit read the register's **`status` fields** and not its
**`derivation` fields.** `audit.py` prints each operator's `status` and attestation; all six read
`measured`, and that was taken as the whole answer. The constraint is stated in the derivation text
of entries whose *subject* is the relational schemas, not the operators, so **an audit organized by
one object missed a constraint stated about another.**

**R1 names exactly this.** *"Every negative finding requires at least one ADVERSARIAL SEARCH against
it before it is recorded ... Always, not when it seems warranted — that judgment is the compromised
one."* None ran. `RESEARCH-PROTOCOL.md` documents seven instances of this pattern in a single
session; this was the eighth, in the session that wrote F-035 about a closely related ratchet, by an
agent that had read the protocol and quoted it to the owner twice. The counter-evidence was one
`grep` away, in a local file vendored and hash-checked in the same session.

**What it produced.** The conclusion, narrowed: frame-freeness is **necessary, not sufficient**, so
the classification layer's row of the convention table stays open, and is smaller and far better
posed: *is frame-freeness plus the symmetry-order bound on bearings sufficient to force the attested
set, or is there a frame-free relation on two figures the corpus does not attest?* A bounded search
with a cheap test, where before it was an open-ended derivation. **The correction improved the open
question.**

**Next construction:** when an audit concludes "no X recorded", it names the fields it searched. A
finding of absence is only as wide as the search that produced it: R2, turned on the audit's own
output.

**Recovered in the same read:** the corpus publishes its symbol count as **a pair, 95 up to
mirroring and 109 with mirror images distinct**, because `uws/register/derivation-register.json#1.0-V5285P69-P7L8975X` is still open in
the register, and its rule is to quote the interval rather than one number; `catalog.yaml#1.0-LX8C6X5C-5T897X98`
does not yet enforce that a count resting on an open premise is published as a pair. And the orbit
count **read 122, then 80, then 93**, three defects each hiding the next, *"all three invisible in
the data and visible the moment the orbits were drawn side by side"*: hence their rule, **if you
publish a count, draw it**, which `catalog.yaml#1.0-K5K6DX92-LVXT7JDK` does not yet meet.

---

## F-038 — REQ-1 in code: no string reached a negation
**Date:** 2026-10-14
**Found by:** a cold reader doing a usability pass. 387 tests, 11 checkers and 182 register entries
did not catch it, because nothing asserted the sort of a parsed force annotation.

**What came out.** `README.md`'s REQ-1 says UL *"must be a language — syntax, compositional
semantics, **expressive adequacy**, transmissibility."* **No string the parser accepted produced an
`Assertion`-sorted root.** `assert{*}` parsed to sort `entity`. Since `negate`, `conjoin`, `disjoin`,
`embed`, `bind` and `modify_assertion` all begin with `validate_root_sort(.., Sort::Assertion, ..)`,
**6 of 13 composer operations had no input that reached them from text**, including the three that
matter most:

> **No input wrote "not X", "A and B" or "A or B".**

The operations existed and were tested, and no input reached them. By REQ-1's own list a notation
without negation is not yet a language, so the contract's first requirement was unmet in the
implementation while the README stated it at the top.

**Two causes, both small, both load-bearing.**

1. `parser/transform.rs::transform_force_annotation` carried the doc comment *"Creates an
   assertion-sort enclosure with the `force` field set"* and then called
   `Node::enclosure(..).with_force(..)` **without** `.with_sort(Sort::Assertion)`. The comment
   described the intent; the code did not carry it out. `Node::with_sort` existed and `composer.rs`
   used it in five places.
2. `validator.rs` required a `contains` edge's source to be `Sort::Entity`. But `composer.rs`
   deliberately builds **assertion-sorted enclosure frames that contain their operands** for
   `predicate`, `negate`, `conjoin`, `disjoin` and `quantify`. So the composer emitted GIR **that this
   repo's own validator rejected** (`compose predicate`, subject-relation-object, produced
   `"valid": false`), and the rule would equally have rejected any assertion the parser produced.
   Fixing cause 1 alone would have traded one defect for another.

**Why nothing caught it.** The suite tested that the parser produced the right *node types* and that
the composer produced the right *sorts*, and never tested the join: that something the parser
produces can be fed to the composer. Each side was correct about itself. The register had no entry
asserting expressibility, so the checkers had nothing to enforce: the same shape as F-035, where the
goal was not an entry and nothing protected it.

**Also found in the same pass, and fixed.** `ul-cli`'s `compose` indexed `girs[0..2]` while clap
declared `num_args = 1..`, so **all 9 multi-operand operations aborted with `index out of bounds`,
exit 101**, instead of reporting the error. The MCP server had the arity check; the CLI did not.

**Still open, recorded.** `schemas/gir.schema.json` requires `["root","nodes","edges"]` and never
mentions `ul_gir`, which the Rust deserializer requires, so a document valid against the published
schema is rejected by the implementation. 33 of the 42 `ul_lexicon` entries do not parse, and
several that do are indistinguishable from bare primitives ("Democracy" and an empty hexagon are the
same object). `uws/grammar/formal-grammar.md` specifies assertions as `[ content ]`, which the
grammar does not parse because `[` is taken by the modal operator: the spec documents a system not
yet built.

**The lesson, which is not the bug.** A doc comment is not an implementation and a passing suite is
not coverage. The part that generalizes is narrower: **this project tests its halves and not its
joins.** The fix adds `tests/assertion_sort_tests.rs`, which tests exactly that join, including a
negative control: an entity is still turned away where an assertion is required, and
`Relation`/`Modifier` are still invalid containers.

---

## F-039 — Seven entries cited evidence that had never existed, behind a checker that declined to look
**Date:** 2026-10-14
**Found by:** a cold reader screening the repo, who read `tools/check-claims.rb` and noticed a regex.
The session had been quoting a count of 39 machine-checked entries as though it meant something.

**Layer one, the hole.** `check-claims.rb` gated its evidence-existence check behind
`/\.(md|rs|json|ya?ml)\b/`. Every `.py` and `.rb` evidence path and every directory-valued one was
**skipped silently** (40 of 197), while the register's own header (now `catalog.yaml`) told readers the check had
happened. Five entries registered the same day were in that blind spot.

**Layer two, what the hole hid.** Seven entries marked machine-checked cited
`ul_agent:tests/test_icosians_and_gaps.py` and `ul_agent:tests/test_symbol_geometry.py`.
`Jthora/ul_agent` was added to the session and fetched (528 commits, only branch `main`), and
**neither file has ever existed there.** `--full-history --diff-filter=AD` finds no add and no delete
of either path; nothing in that repository mentions icosians, Tammes or octonions (the one `E8` match
is inside a base64 URL in a browser-plugin test). `docs/grounding/00-self-denotation.md`, cited by an
eighth entry, is also absent. The repository is **private**, so even had the files been there, no
public reader could have checked them. So 18% of the machine-checked entries rested on a dead
pointer, for as long as nobody looked, in a project whose whole pitch is reader-run checking.

**What was built from it.** Three of the seven are classical mathematics and were **re-derived
in-tree** from scratch (`verify/octonions-tammes-icosians/check.py`, stdlib only, 16 checks):

- `catalog.yaml#1.0-VNVNVL2T-PV7L86TD`: exact. The cyclic [7,4,3] code is generated, its seven weight-3
  supports satisfy all four Fano-plane axioms, and an orientation of those lines is found making the
  induced algebra alternative, with 168 triples whose associator is nonzero. Machine-checked, now
  in-tree.
- `catalog.yaml#1.0-25N2NKJ5-N8XCTK68`: numerical. A seeded maximin search recovers 90.0000° and 63.4349°
  with vertex degrees 4 and 5. Machine-checked, scoped as corroboration of a classical theorem rather
  than a proof of it.
- `catalog.yaml#1.0-52PT5XT8-NLDJKXXK`: the group theory is exact (120 unit icosians over `Z[φ]`, all of norm 1,
  exhaustively closed under quaternion multiplication, the 600-cell, rank-8 span). **The E8
  identification did not come out**: the Gram matrix of a `Z`-basis under `Tr(x·conj(y))` is
  non-integral with determinant `625/256 = 5⁴/2⁸`. Two greedy bases and a Hermite normal form give
  the same value, so it is the form, not the basis: the E8 presentation needs the inverse-different
  twist, which the script does not build yet. The entry rests on its written argument until the
  twist is built.

  > The factors `5⁴` and `2⁻⁸` invite dividing until the determinant reads 1. That was not done:
  > picking a normalization **because it produces the wanted answer** is F-035's ratchet applied to
  > arithmetic, and REQ-3 records a result as it comes out. The result is carried as `UNRESOLVED`,
  > neither pass nor fail in the script's output.

The other four (`catalog.yaml#1.0-XD85XD62-C5P7TTC7`, `catalog.yaml#1.0-8T9P8L66-P6JJ75KP`,
`catalog.yaml#1.0-K77259TN-8DVV8577`, `catalog.yaml#1.0-LT7877XJ-TX5X9ND6`) are held as conjectures and were deliberately not
re-derived. They rest on constructions defined only inside the author's own framework ("the
6-cube of six-bit words", "the symbol octahedron", "each solid's axis window") which appear nowhere
in this tree, so **there is nothing here to re-derive from.** Each now carries a `test` and a
`returns_if`. Next construction: write the construction down in this repo and add a script.

**The structural fix.** What an entry declares is now only the author's *intent*; the checker
computes what the evidence **supports**, from facts it can see:

- **Reachability** (`in-tree` / `external` / `absent`) is **computed, never authored.** It had been
  the axis with no field at all, which is why its gap was invisible. A machine-checked entry on
  evidence that does not resolve is now a hard error.
- **Supported level** = `min(declared, what the evidence supports)`, printed beside the declared one
  with every gap listed: at the time, 34 entries declared machine-checked and 31 supported. The gap
  list is printed, not buried.
- **`premises:`**, the edge the schema never had. `uws/register/` carries the rule that a derivation
  routed through an open premise is itself open, and `tools/check-derivation-premises.rb` enforced it
  **on vendored data only**, because the register (now `catalog.yaml`) had no premise field (`scope_reviewed` is an
  *acknowledgement*, not a premise). It now runs on the register too, with coverage reported (4 of
  138) rather than assumed.

**It applied at once.** `catalog.yaml#1.0-9CN2CPVX-D58V9DPN`, registered as machine-checked hours
earlier the same day, rests on `catalog.yaml#1.0-J9CDNPJK-LPV9TP2N`, a written argument. An entry is no
better established than what it stands on, so it moved to a written argument, by the rule.

**The denominator.** "Machine-checked over all entries" is malformed: design decisions and set-aside
entries are never machine-checked. The well-formed figure is over the 138 entries that can be, not
183. The conflation understated the machine-checked share, the opposite of the flattering direction,
which is why nobody noticed it either.

**The lesson.** A hand-written level is a hand-written count, and `catalog.yaml#1.0-LX8C6X5C-5T897X98` already says
those go stale because nothing recomputes them. A checker that silently declines to check is worse
than no checker, because its header promises the check happened; a bare `rescue` that swallows the
error is the same pattern, committed in `stats.rb` while fixing this, and fixed too.

---

## F-040 — A recommended instrument, and a four-cell hole in data already vendored
**Date:** 2026-10-15, note `076`, found by comparing three sheets of the imported register with each
other for the first time.

**What `071` §6 recommended, as #1:**

> *"**Build the placement plane.** Two of the four blocked cases turn on it, and the Codex already
> has `placement-dial` data. This is the next instrument."*

**What came out.** Of the two blocked pairs, one (orbits 91/92, `cross(Line,Line)` against
`cross(Wave,Wave)`) takes its handedness from the **primitives**, not from placement: drawn at the key
scheme's settings (an Angle with equal arms, a Curve whose turning is even about its middle, a Wave with two lobes), the
Wave is the one primitive whose symmetry group is cyclic rather than dihedral, so it is the one chiral
primitive there, and the register publishes that group. Both Waves crossed at orbit 92 have two
lobes. The other (orbits 39/40) was blocked because **two sheets of the register disagree**: the handedness column calls `superpose_displaced(Angle,Curve)` achiral while
the per-orbit record for the same orbit publishes `mirror_axes: 0`, which means chiral.

Neither case needed a new instrument. Both answers were in the tree, in a directory imported and
hashed eight days earlier.

**Why nothing caught it.** Nine checkers read **this repo against itself** and **none** read a
**vendored import against itself**. `065` hashed the register for integrity (whether the bytes are
the ones imported), and nothing asked whether the bytes agree with each other. Integrity and
consistency are different questions, and only one had a check.

**The deeper pattern.** `067` recorded this exact shape as F-037: *an audit organized by one object
missed a constraint stated about another.* Here the `find/` orbit records and the `placement-dial`
chart were read, and `enantiomorphs` and `chirality-source`, the two sheets that answer the question,
were not. **The same pattern, three notes later, in the same import.**

**What it would have cost.** A placement plane built on `071`'s reasoning would have been an
instrument for a different problem, and it would not have moved `derived_orbits`, because the actual
blocker is that a corpus entry has exactly one channel and that channel is a combinatorial map.

**Built:** `tools/check-chirality.rb`, which derives the handedness column rather than trusting it,
reports the four-cell disagreement, and stops with an error if the third sheet ever stops upholding
the derivation. Registered in `check.rb` as a gate.

**Three smaller results from the same work:**

1. **A prediction, with its numbers.** The map was predicted to be blind to the primitives'
   curvature axis. Over 360 curvature-partner substitutions it is blind in 95% of the C1 row, 75% of
   C2, and **13%** of Cinf: partial and uneven, not structural. Curvature changes how two marks
   intersect, and intersections are vertices.
2. **A number nearly shipped with an artefact denominator.** "794 orbit distinctions a map-based
   corpus does not express" comes from a grain that signs orbits on three fields, which makes the
   equivalence classes enormous: the same defect as the denominator in F-039, found two days earlier.
3. **A selftest assertion that could not come out otherwise.** The first draft of "inherited ⟺ Wave
   is an operand" was a chain of `||`, satisfied by any one disjunct. It passed. A test that cannot
   fail and passes is worse than a missing test, which is `075`'s finding about the ℤ/2 test,
   repeated inside the fix for it. Now a biconditional per cell, with a negative control that must
   fail.

**The lesson.** *Check an import against itself before building anything to fill a gap it reports.*
A vendored register is a stack of sheets generated by different passes, and the cheapest derivation
available is often the one that reads two of them at once. Three tools were built that session
before two files already present were read.

---

## F-041 — The rule against hand-written counts lived in the one live file its checker never scanned
**Date:** 2026-10-16
**Found by:** the owner, asking in one line whether counts were still being noted into static files,
having seen the old grading labels still appearing in chat.

**The answer was yes, and the mechanism meant to prevent it had a hole exactly where the writing
was.** `check-counts.rb` built its file list as `Dir.glob('**/*.{md,txt}') + ['index.json']`, and
exempted `tools/` wholesale. The register (now `catalog.yaml`) is a `.yaml` file. **It was never scanned**, for stale
markers or for bare counts. The register is the most-cited live document in the repository, and it
sat outside the only check that exists for this.

**The self-reference.** `catalog.yaml#1.0-LX8C6X5C-5T897X98` states: *"No count is stated in prose in this
repository unless it is generated from the thing it counts."* That sentence is written **in the
register**: the rule's own home was outside its reach, the same shape as F-039, where a header
promised a check the checker declined to perform.

**What it cost.** `catalog.yaml#1.0-86K2PVPK-6L6CKN9K`, a machine-checked entry, carried the note *"Covered by the
existing test suite (135 tests across the workspace)."* The workspace has 399: off by a factor of
three, for months, unflagged. `stats.rb`'s own header already held the ruling that the test count is
stated nowhere, because a static scan does not compute it.

**Added the day before.** Five more hand-typed measurement counts went into the register, including
*"16 informative pairs, 16 agreements, 0 disagreements"*. That figure went stale within the hour:
the first analysis said 13 changed and 41 unchanged-and-vacuous; the checker then found three of
those 41 were not vacuous at all (note `078` §1).

**Built:** the scan widened to the register (now `catalog.yaml`) and `tools/**/*.rb`, keeping `tools/exam/` exempt,
because rewriting a number in the as-run exam would change the record of what the readers were
given. On the two new surfaces only a narrow set of phrasings is forbidden, because several checker
headers quote stale counts **on purpose** as worked examples and the broad patterns would flag them.
The volatile numbers live in `stats.rb` as nine generated keys, and entries name the checker instead
of repeating the figure.

**Two things the widening caught at once**, both showing the scan had covered nothing there before:

1. `check-counts.rb`'s own **MARKER SYNTAX example** was a literal marker (`claims_total` at 156), so
   the moment `tools/` became scannable the checker flagged its own documentation as stale against
   197. The example is now written out in words.
2. Two false-positive classes had to be separated: `85 of 180` and `99 of 180` are decompositions of
   a **frozen, hash-checked** total and do not go stale. The test is not whether a number appears in
   prose but **whether this repo's code computes it.**

**The lesson.** The exemption list was written by reasoning about *document types* (md and txt are
prose, yaml is data) rather than about **which files readers cite**. The register is prose: most of
its bulk is paragraphs of English in folded scalars. A scope defined by file extension drifts from a
scope defined by what the rule is for, and the drift is invisible because the checker reports success
over the files it chose to read. *A checker's file list is a statement about coverage, and it needs
the same scrutiny as any other.*
