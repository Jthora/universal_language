# Module X — Inoculation: how research on this problem gets turned away, and how to keep working on it

**Where it stands:** packaged. The material predates this module (`RESEARCH-PROTOCOL.md`,
`FAILURES.md`, notes `043`–`049`); this is its teaching arrangement.
**Sources:** each lesson cites the record it rests on.
**Why this module is first:** in any serious literature search, the reader meets the impossibility
results *before* mastering the material those results are read against. Reading results by their
conditions has to come first, or the rest of the curriculum may never be read. This project's own
history, across human and machine collaborators alike, records exactly that.

---

## Lesson X.1 — The pattern, from the record

A documented cycle, running for over a decade on this problem: **research is found that appears to
settle the question negatively; the finding is believed; the line of work is closed** — and on
examination, the result's conditions did not reach the work it was cited against. Seven instances
in a single session are tabulated in `RESEARCH-PROTOCOL.md` §1; in five load-bearing cases, one
adversarial search each reopened the line.

**The mechanism is scope-dropping in transmission**, and it needs neither deceit nor stupidity: a
theorem about microscopic compositionality read as a statement about emergence; a theorem requiring
convexity read as a statement about repair; a program-property theorem applied to a data
structure. The summary keeps the conclusion and sheds the conditions, and **a conclusion without
its conditions is a different, stronger statement than the theorem.**

## Lesson X.2 — The five worked examples (with the answer key the record already wrote)

Work each case *before* reading its resolution: given the cited result, state its scope conditions,
then check whether the target is inside them.

| Case | Cited as | Work it, then compare to the recorded resolution |
|---|---|---|
| Zadrozny 1994 | "compositionality is vacuous, UL impossible" | note `011` (`catalog.yaml#1.0-DCXT689J-JCLT85PN`, `catalog.yaml#1.0-26N98P8J-6XTPD2VN`): the vacuity result applies to *unconstrained* compositionality; the three-part constraint, and what the encoding does not preserve |
| Rice's theorem | "verification of GIR impossible" | `FAILURES.md` F-023 — extensional properties *of programs* |
| Hilbert projection / convexity | "repair operator impossible" | preorder-based revision (AGM); the obstruction belonged to one formalization |
| "Four attempts, three centuries, none universal" | "adoption impossible" | note `049` — four *different, diagnosable* caps; a uniform negative assembled from heterogeneous outcomes |
| "Far transfer is a chimera" | "language cannot align a mind" | note `052` — it addresses the *skill-transfer* reading; format acquisition is a different, documented effect |

**Self-check:** your scope statement for each case should identify the same dropped condition the
record identifies. If yours differs, compare the two: the record shows its work, so the difference
can be traced.

## Lesson X.3 — The trap signatures, as reflexes

`RESEARCH-PROTOCOL.md` §2, T1–T12, learned until they fire *mid-reading*. The three that pay most
often, per the record:

- **T2** — citing a result that settles the question → *state its scope conditions. If you cannot,
  you have read a summary, not a result.*
- **T4** — the conclusion closes the investigation → *negatives are terminal and feel like finished
  deliverables; positives open work. That asymmetry is about comfort, not truth.*
- **T10** — accepting a measurement that found no effect → *a theorem states its scope; the scope
  of a measurement that found nothing IS its operationalization. What was measured?*

**The master signature: output that sounds rigorous and ends the conversation.** That combination
is the alarm, every time. Rigour here means exact definitions, and exact definitions tend to open a
conversation rather than end it.

## Lesson X.4 — The symmetric guard (do not leave this module half-armed)

Reading by conditions works in both directions: a result that would close a line of work stays in
the record, read by its conditions, just as one that would open a line does. `PRIMER.md` §1
records the other pattern: a completeness score moved from 32% to 100% by explaining
away each miss. **R5: a finding that would close work meets the same evidentiary bar as one that
would advance it** (REQ-3, note `050`). Results stay as data in both directions, with
their numbers.

**Self-check:** note `048` records seventeen protocol rules missed silently in three volleys, by the
same process that wrote the protocol. The traps apply to whoever reads this module, its authors
included.

## Exercise (the module's exit test)

Take any impossibility-flavored paper touching universal-language projects, semantics, or notation
that is **not** in the record above. Produce, in order: (1) the result's scope conditions, stated
from the paper itself; (2) whether the UL construct it would close is inside them; (3) the one
adversarial search you would run before accepting it (R1); (4) its revival condition if accepted
(R4). **Only then** read its conclusion section. Compare what the abstract implied against what the
theorem states: the gap between the two is what this module makes visible.
