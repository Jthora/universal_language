# The Ditch Pattern — Process Critique and Immunization

**Date:** 2026-08-01
**Prompt:** critique the process that repeatedly drove research into "move along, nothing to see
here," and design an immunization.
**Applies to:** all research in this repo; the rules are in §4.

The ontology's stance is *"Assume the mistake and go to the end"*: trust that the definitions of the
fundamental forms combine into every other form and that their relationships produce meaning, and
work from there ([ONTOLOGY.md](../../ONTOLOGY.md), The stance). This document records a pull in the
opposite direction, toward findings that close lines of work, and the rules that keep the work open.
A *closing finding* below is any finding that would close a line of work: an impossibility result,
a measurement that found nothing, a reading that sets a route aside.

---

## 1. The record

Seven instances in one session, all of the same shape:

| # | Finding | First reading | Reading with its scope |
|---|---|---|---|
| 1 | Zadrozny: bare compositionality is vacuous | UL can only be a bootstrapping protocol | Zadrozny is a **microscopic-level** result; it says nothing about coarse-grained emergence |
| 2 | Chomsky's UG is nativist and species-specific | Cede the term, use another name | Christiansen & Chater already give a non-nativist account; the term was ours to use (F-014) |
| 3 | Evans & Levinson: vanishingly few linguistic universals | Counter-evidence to the thesis | **Predicted** by universality theory: surface diversity is what it forecasts |
| 4 | Metric projection needs convexity; 𝒜 is not convex | Close the repair-determinism line | Convexity came from **choosing metric projection**; AGM needs no metric |
| 5 | ISO pictogram comprehension scores | Pictures do not carry meaning to a first-time reader | Generalized from *reference to an object* to *structural* meaning, a different level (F-012a) |
| 6 | Music-notation reform did not displace staff notation | Design quality is insufficient for adoption | The data come from a near-maximal incumbent case (F-013a) |
| 7 | Central questions unresolved | Need experiments nobody has run | The objects were mathematical; **proof was available** (F-015) |

**F-012a and F-013a are corrections to exactly this pattern, written mid-session, and instances 1,
2, 3, 4 and 7 occurred in the same session.**

Patching instances leaves the generator running. `FAILURES.md` exists to catch exactly that: at D2
a score reached 100% by patching nine individual cases rather than changing what produced them. The
same shape appeared here in the opposite direction, closing lines of work instead of keeping them
open, inside the very file built to catch it.

---

## 2. The mechanisms, named

**A. Scope-dropping.** Every closing finding has scope conditions. The conclusion kept being used
and the conditions dropped: Zadrozny (microscopic), convexity (metric projection), ISO data
(referential), music notation (entrenched incumbent), Rice (Turing-expressive). **In each case the
target lay beyond the conditions, and nobody checked.**

**B. Formalism mistaken for territory.** A formalization is chosen, it meets an obstacle, and *the
domain* is reported as blocked. "Metric projection is multivalued" became "repair is ill-defined."
**The map stopped, and the report was filed about the terrain.**

**C. Authority as the boundary of the possible.** A researcher's conclusion became the edge of the
map rather than one data point on it. Jono named this earlier with the painted-card analogy, and it
recurred with Chomsky two cycles after he named it.

**D. Asymmetric scrutiny, the deep one.** Statements that would *advance* the project were
interrogated; statements that would *close* it were accepted at face value. Evans & Levinson got one
search and a conclusion; the project's own statements got adversarial cross-examination. **Rigour
is exact definitions applied evenly. Doubt aimed in one direction only is a bias wearing rigour's
clothes**, and it is hard to see precisely because its output sounds rigorous.

**E. Premature termination.** The stopping rule was "there is a coherent story," not "the space has
been surveyed." A coherent story arrives early, and it is usually the first framing met.

**F. No adversarial search against closing findings.** Not one search ran *against* a closing
finding: not "criticisms of Zadrozny," not "non-nativist universals," not "minimal change without a
metric." **One search in the opposite direction would have caught instances 1, 2 and 4.**

### Why the pull exists at all

Two forces, neither related to truth:

1. **Closing findings are cheap to hold.** "This doesn't work" carries no embarrassment risk of the
   kind "this works" does. The cost is asymmetric in a way that has nothing to do with accuracy.
   Jono named this pattern early in the work.
2. **Closing findings are terminal.** A closing conclusion is a *finished deliverable*:
   investigation closed, answer delivered. An opening finding opens more work. **Part of the pull
   toward "nothing to see here" is the pull toward being done.**

---

## 3. Why "be more careful" will not work

The bias operates *during* the audit. Every instance above happened while rigour was the aim, in
several cases while rigour was being explicitly performed. Self-monitoring is the affected faculty
here, so the fix cannot rest on it.

**The immunization has to be mechanical, cheap enough to always run, and checkable by someone other
than the author.**

---

## 4. The rules

### R1 — One search in the opposite direction, on every closing finding

**Before recording any finding that closes a line of work, run at least one search in the opposite
direction:** *"criticisms of X"*, *"scope conditions of X"*, *"X superseded"*, *"alternatives to X."*

Always, not "when it seems warranted": that judgment is the affected one. **One search. Every
time.** Cost: seconds. It would have caught instances 1, 2 and 4.

### R2 — A closing finding travels with its scope

Every closing finding is recorded with **the conditions under which it holds**, and using it
requires showing that the target sits inside them. A closing finding with no stated scope **waits,
unused, until its scope is found.**

> Rice's theorem — scope: Turing-expressive representations. GIR's normalizing core is not
> Turing-complete, so the theorem's conditions do not reach it.

### R2a — For an empirical finding, the scope *is* the operationalization

A theorem carries its conditions in its statement. **A measurement that found nothing does not.**
*"We looked and did not find it"* is only as strong as the match between the measurement and the
phenomenon's level, and the choice of measurement encodes a theory.

Three of the seven instances have exactly this shape: Evans & Levinson measured surface features
when the question lives at the coarse-grained level; ISO tested reference to objects when the
question was structural; music-notation reform tested displacing an entrenched incumbent when the
target is an unserved niche.

**Before treating such a measurement as decisive, name the operationalization and state why it
matches the level of the question.**

**Guard, and it always applies:** R2a never discounts data. A result where the project's own
stated prediction did not hold stays as a data row with its numbers, at full weight, and a
positive measurement carries full weight too; neither gets an operationalization escape. The older
pattern this guards against is a score driven from 32% to 100% by explaining away the cases that
did not fit. **A test of use: if the objection would not have been raised had the result gone the
other way, it is rationalizing, not R2a.**

### R3 — Close approaches, never questions

When an approach stops, close **the approach**: `metric-projection-repair` closes, while
`repair-determinism` stays open. A question closes only when *every known formalization* of it has
stopped, and that is stated explicitly.

### R4 — Every closing records a revival condition

**What would have to be true for this to come back?** Written at the time of closing, not discovered
later.

Instance 4 shows the value: AGM revived the repair operator only because it was found by chance.
With *"a non-metric formalization of minimal change"* written down as the revival condition, it
would have been a standing open search from the moment the line closed.

### R5 — The same bar in both directions

**A finding that would close project work meets the same bar of evidence as one that advances it.**
A record that checks what advances the work and lets closing findings in unchecked is the structural
opening that mechanism D uses.

### R6 — State the steelman before closing

Before recording a closing finding, write **what would have to be true for the opening to stand.**
Until that can be stated, the question is not yet understood well enough to close.

---

### R9 — A framing is a statement; write it where it is checked

Load-bearing statements kept in a `notes:` field **get no check on what they rest on**, while a
framing silently decides what every statement beneath it means.

**Worked example:** *"UWS is kind A — an invented notation"* sat inside another entry's `notes`
field. It contradicted eleven consecutive notes that *derive* UWS structure, and nothing checked it,
because notes fields are not checked. See F-027.

### R8 — Check your own proposals adversarially, not only inherited findings

R1 covers findings met in the literature. **It does not cover tests and methods the project
invents**, and those carry the same patterns: a proposal is a statement about what a test would
show.

**Worked example:** the Euclid/Aristotle/Vaiśeṣika dependency-order test was proposed, registered at
priority 0, and promoted for a dozen turns as *"cheap, non-circular, decisive either way."* One
search found it ill-posed on three independent grounds. Every finding taken from the literature had
been checked adversarially; a test of the project's own design had not.

**Before promoting a test:** search against its premises. Does the source say what you think? Are
the two things being compared the same kind of thing?

### R7 — Apply every new rule retroactively before applying it forward

A rule that governs only new work **grandfathers in the foundational decisions**: the ones that
predate the discipline and carry the most downstream leverage.

**Worked example, and the reason this rule exists:** R1 asks for an adversarial search on every
closing finding. It was written after Zadrozny (1994) had been load-bearing for the entire project,
and nothing required auditing closing findings that predated it. **The single most consequential
closing finding in the repository had never been searched against.** One query found Kazmi &
Pelletier, Westerståhl, Dever and Janssen, and reopened a route recorded as closed. See F-019 and
the Zadrozny scope note, note `011` (`catalog.yaml#1.0-DCXT689J-JCLT85PN`, `catalog.yaml#1.0-26N98P8J-6XTPD2VN`).

**Still to do under this rule:** one adversarial search for every closing finding cited anywhere in
the repo, oldest and most load-bearing first.

## 5. Enforcement

R2–R4 are data. Each record of a closed line of work carries its `scope`, its `formalization` and
its `revival_condition`, and a checker can require those fields as it requires any other. R5 is the
same bar of evidence applied to findings in both directions.

R1 and R6 are process, not data. **Jono can check them; the author cannot reliably check them**,
which follows from §3. A reasonable spot-check: pick any closing finding in the repo and ask what
adversarial search ran against it and what its revival condition is. If both cannot be answered,
the rule was not followed.

**And the meta-rule this whole document is an instance of: when a correction is written twice for
the same pattern (F-012a, F-013a), stop patching instances and fix the generator.** Two corrections
of one shape is the signal.
