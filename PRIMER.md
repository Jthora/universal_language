# PRIMER — comprehension layer

> **The long-form companion.** `README.md` is the entry point, `ONTOLOGY.md` the frame and
> `AGENTS.md` the AI route. This file is for comprehension: what the work builds and how to read
> its evidence. Consult it when something in the register needs unpacking.

**Audience:** anyone (human or AI) meeting this project with no prior context.
**Purpose:** full comprehension, not orientation. `AGENTS.md` tells you where files are; this
tells you what is built and how to read the evidence for it.
**Time:** ~15 minutes.

---

## 1. Before anything else

This project rebuilds its statements when the evidence moves, and it keeps a public record of what
changed. Four things make that legible, and knowing them up front is most of what you need:

- **`ONTOLOGY.md` is the frame.** Universal means the universe itself: anywhere the mathematics is
  the same. Every possible symbol is in the space by construction; symbols are grouped by how they
  are constructed and identified by computed keys; meaning is what the relationships between the
  definitions produce. Where older content differs from the ontology, the content is rebuilt to
  match.
- **The register, `catalog.yaml`,** holds each substantive entry under its computed key, with how it was
  worked and where it holds.
  Check there before repeating anything you read in prose.
- **The working tree is present tense.** Superseded material is deleted rather than archived
  in-repo, so nothing you find here is a historical record. To see what the project used to hold,
  read the git history deliberately: `git log`, `git show <sha>:<path>`.
- **Counts are outputs.** A count of symbols is a function of the grain and of how finely the
  continuous settings are stepped, and is stated with both. Counts of sorts and operations are
  facts about the code; read them from the source.

### Terminology collides

Same word, different meanings, historically costly:

- **UL ≠ UWS.** UL is the *structure*: the symbols' definitions and the relationships between them,
  independent of any medium. UWS is that structure *rendered on a surface* and read back off it; it
  exists and runs (`uws/`, `ul-forge/`). Sound or touch would be other renderings of the same
  structure.
- **symbol.** Here a symbol is a construction of symbol features, never something that stands in for
  something else by agreement. Every feature is itself a symbol.
- **graph invariant ≠ semantic invariant.** The code checks the first (dangling refs, duplicate
  IDs). The safety application needs the second (non-contradiction, identity preservation), and
  **building it is the next construction.** Reading the first as the second hides that the hard
  part is still ahead.
- **`ul-core`** now means only the Rust crate. The old docs directory of that name is `uws/`.

`GLOSSARY.md` is normative. Read it before writing anything.

### Results stay as they came out

**When a case does not come out as predicted, it is recorded with its numbers rather than patched
to pass.** A case that came out otherwise carries information about the theory, and changing the
theory until the case passes erases it. `FAILURES.md` keeps those results, appended and never
rescored.

---

## 2. What this project is

Five constructs in one program:

| | What | Built so far |
|---|---|---|
| **UL**, Universal Language | The structure: the symbols' definitions and the relationships between them, independent of any medium. **Two levels**: a *natural* level read without formal schooling (core geometry is documented in humans with no schooling) and a *formal* level built by symbolic recombination. **Not a notation.** | `catalog.yaml#1.0-JKJV76PP-2667K65N` (note `052`); the boundary between the levels is an empirical variable |
| **UWS**, Universal Writing System | The structure rendered on a surface: geometric marks plus a spatial placement grammar. The structure rests on no medium; sound is another rendering, read back like the drawing. Its fixed point under coarse-graining is the **combinatorial map** (a DCEL reduct, prior art credited). | **Exists.** `uws/`, `ul-forge/` (run `cargo test`) |
| **UP**, Universal Protocol | The bootstrap: the fewest chosen settings two independent parties need. A turn convention costs **ℤ/2**; a set of arbitrary labels costs **Sₙ**. | Quantified |
| **UQPL** | **The formal level of UL, closed under execution.** Universal: anywhere the mathematics is the same · Quantum: linear resource discipline (no free copy or delete) · Programming: meaning as behaviour · Language: the full stack. | Working definition from note `052`: `catalog.yaml#1.0-NP7JP8JJ-KXD6L6T2` |
| **The Cure** | Drift detection and repair against a re-derivable anchor. **A corollary, not the purpose**: a mind carrying the derivable anchor as its format has an *internal* comparator, so drift becomes self-detectable. | `catalog.yaml#1.0-67TNJ9CX-5J66L8JX` (owner positioning, 2026-08-12) |

**The question underneath:** what must a notation look like whose structure rests on no medium, so
that sound is another rendering, read back like the drawing?

**Purpose (written in note `052`):** one property, two faces. *Inter-mind*:
communication across any gulf as a shared format **by derivation rather than convention**,
bootstrapped from the natural level. *Intra-mind*: **alignment by acquisition**. Learning a
language installs a representational format (documented: absolute-frame speakers encode
*nonverbal* memory in absolute coordinates), and a language whose format is the universe's
invariants installs the universe's coordinates. **A Universal Perspective/Perception enabling
language.**

**Its reach, as written:** the far-transfer literature reports that *"far transfer remains a
chimera"*, and that reading was taken in *before* the thesis was written, so the thesis is shaped
by it. "General cognitive purification" is a different reading and is set aside. What the thesis
holds is **format-scoped alignment** over UL's domain (space, structure, relation, computation),
plus one prediction: by common-elements theory itself, a language of universal elements is the best
case for broad transfer. It is ready to test.

**The Cure is format alignment.** Systems that share a format can check each other's
representations; what each one values is a separate axis (orthogonality thesis).

---

## 3. Six primitives, a generating set

The six primitives are **strata of plane-curve curvature space.** By the Fundamental Theorem of
Plane Curves a run is fixed, up to placement, by its curvature function κ, and the primitives fall
out as strata of that space: the relations between them are derived rather than observed (a wave is
periodic κ inside variable κ; an angle is piecewise κ = 0 with a singularity). A closed run divides
inside from outside, and Jordan separation links the Enclosure to Spencer-Brown's mark.

They form a **generating set, not a basis**: a wave is a periodic curve, an angle is two straight
runs meeting, so the primitives relate to one another rather than standing independent. Six is the
size of the generating set, never a limit on the space, which has no outer edge. Every count of
symbols beyond the generating set is a function of grain and stepping. See
`research/framework/provable-geometry.md`.

**Compositionality alone fixes no generating set.** **Zadrozny (1994)** shows bare compositionality
is formally vacuous: for *any* meaning assignment, a re-encoding exists making it compositional.
*(Its scope: a microscopic-level result, silent on structure emerging under coarse-graining. Kazmi &
Pelletier (1998) and Westerståhl (1998) show the encoding does not reflect the synonymy relations
posited for the language, and substantive content returns with background constraints this project
already has; `RESEARCH-PROTOCOL.md`, `FAILURES.md` F-019.)* `FAILURES.md` F-003 records how an
earlier bijection between semantic and geometric primitives was built.

Also standing: compositional generativity is real and threshold-gated; a convergent operational
core (predication, negation, quantification) appears independently in Greek and Indian logic; and
Changizi et al. (2006) measured contour statistics across more than a hundred human notations for
writing and found them matching natural-scene structure, one sample of what the geometry produces
in one kind of reader, beside the mathematics rather than under it.

---

## 4. How the directories divide

`spec/` holds what is built: first entry `grammar-core.md`, the derived grammar, every rule backed
by a test. `research/` holds open questions and exploration. Work still ahead is stated once,
as the next construction: a `predicted` entry in `catalog.yaml` with its `test`.
There is no such directory as `design/` (note `060` traced a reference to one).

---

## 5. Where the program stands

**The structural spine, and it needs no physics:** several independent lines converged on the
**combinatorial map** (graph plus cyclic order at each vertex) as UWS's fixed point. It is a
complete invariant (Heffter–Edmonds), implemented and machine-checked (`map.rs`), and a **DCEL
reduct**: the combinatorial content is 1970s prior art, which cost originality and bought a
forty-year literature. Two distinct fixed points (`catalog.yaml#1.0-TTXXXCKL-PC97KJP9`) is normative
here: the *Erlangen* fixed point
(theorems, no preconditions) and the *RG* fixed point (needs a critical state, a precondition not yet
met) are different objects. Never write bare "fixed point."

**The semantic gap is decomposed, not open-ended** (note `050`–`052`). Three routes that
need the fewest chosen settings: **M1 exemplification** (the mark *instantiates* what it denotes:
a closed curve doesn't depict enclosure, it encloses, and Jordan certifies it), **M2 operational**
(meaning as behaviour; the substrate exists: **interaction nets**, Turing-universal, strongly
confluent, whose agents are rotations with a marked dart and whose label residue compresses to
three labels), and **M3 indexical** (shared physics). Arbitrary labels enter only on top, derived,
each set of n costing n! in the convention table.

**The mathematical centre is one theorem target:** reading invariance
(`catalog.yaml#1.0-N2L9PDJ2-KLPJ8X8P`). The invariants
are recoverable through *every* reasonable reading, so meaning does not presuppose that the
receiver shares our reading procedure. Institution theory ("truth is invariant under change of
notation") gives the obligation its formal shape. Every load-bearing edge routes through this.

**The next constructions, in order:** formalize the reading class and attack the theorem · build
the M2 prototype over `map.rs` · run the format-acquisition experiment (the first empirical test
that touches the *purpose*) · the adversary front (Quine, Kripkenstein; preregistered, owed; it
takes the next free note number when it runs) · `semantically_equal`, the longest-standing
engineering item and a well-defined build.

---

## 6. Rules for working here

1. **Results stay as they came out.** A result where a prediction did not hold goes into
   `FAILURES.md` as data with its numbers, and is never edited into a success.
2. **Write what the definitions produce, with the file that produces it.** A substantive result
   goes into `catalog.yaml` with how it was worked and where it holds.
3. **A test is a file that runs.** A plan for a test is the next construction.
4. **`spec/` describes only what exists.** Work ahead is the next construction, a `predicted` entry in `catalog.yaml`.
   There is no such tree as `design/`.
5. **A finding is closed when the fix is applied, tested and propagation-scanned**, not when it is
   documented. A finding once sat "resolved" for four months without anyone applying it.
6. **Check `ONTOLOGY.md` and `GLOSSARY.md` before introducing a term.** Defining a word twice is a
   bug.
7. **Mark exploration as exploration.** *May*, *might* and *perhaps* are welcome where the work is
   still exploring; a statement made at its true size is its strongest form.

---

## 7. Reading ladder

| Depth | Read | You'll understand |
|---|---|---|
| 5 min | **`ONTOLOGY.md`** | **The frame**: universal, the space, construction, keys, categories, meaning |
| 2 min | **`WHAT-UL-ENABLES.md`** | **Why this is worth your effort**: the capability surface |
| 2 min | `README.md` | The contract, the five constructs, the purpose-layer |
| 15 min | **this file** + `GLOSSARY.md` | The stack, the hazards, how to read the evidence |
| 30 min | `STATE-OF-PLAY.md` → the `catalog.yaml` entries worked in notes `050` and `052` | Where the program stands, the standing program, what UQPL is and is for |
| 1 hr | The working notes, in this repository's history at commit `3c6660a` (`git show 3c6660a:research/notes/README.md` is their index; note `052` names one), then any note that changed something you rely on | How every position was reached, corrected or set aside: the working history |
| To build | `uws/` (notation) · `ul-forge/` (code) · `catalog.yaml` (the register: each entry under its computed key, with how it was worked) | Enough to contribute |
| Reference | `research/surveys/research-register.md` | Every research thread run, with its scope |

**Companion wiki:** `wiki.fusiongirl.app` is **wet-clay**, the owner's designation (2026-08-12):
draft input. The repository derives what the wiki sketches (see note `052` reading the
UQPL page against the record). Under `ONTOLOGY.md`, wiki.cosmiccodex.app usually receives changes
first and they flow back to this repository. Where the wiki is used, it is cited like any other
source, with its scope.

---

## 8. The one-paragraph version

A research program building a **literal universal language**, held to a contract whose results
count whichever way they come out. **Universal** means the universe itself: anywhere the mathematics
is the same. **UL** is the structure: six primitives generate every symbol, every possible symbol is
in the space by construction, symbols are grouped by construction under computed keys, and meaning
is what the relationships between the definitions produce, read at a natural level (needing no
explanation, documented in core cognition) and a formal level (symbolic recombination). **UWS** is
its rendering on a surface, real and implemented, whose fixed point is the combinatorial map. **UP**
is the bootstrap, with its convention cost measured (ℤ/2 against Sₙ). **UQPL** is the formal level
closed under execution: Universal, Quantum (linear discipline), Programming (meaning as behaviour),
Language; the wiki sketch is wet-clay. The purpose is one property with two faces: communication by
derivation rather than convention, and **alignment by format acquisition**, scoped on the
far-transfer record, with **the Cure following as a corollary**: an explicit format carries a
derivable anchor, so drift is self-detectable. The mathematical centre is one theorem target,
reading invariance, and every load-bearing edge routes through it. Git history is the archive;
the register, `catalog.yaml`, holds each entry under its computed key with how it was worked, and the
checkers hold each entry to it.
