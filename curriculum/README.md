# CURRICULUM — teaching UL/UWS/UP, self-certifyingly

**The design rule** (note `053`): every lesson carries its own check. No teacher survives
the Voyager constraint, and UL is the one language where none is needed — **you cannot re-derive
French, but you can re-derive the fixed point. The derivation is the answer key.**

**Definition of done for any lesson:** (1) a runnable self-check — a derivation the learner
re-runs, or an exercise validated by `ul-forge`; (2) everything it teaches states the definitions
it uses, what is constructed from them and what the relationships produce, and work still ahead is
taught as the next construction; (3) it passes `check-curriculum.rb` *(a named Phase 1
deliverable: a lesson without an executable check does not merge)*.

**The acceptance test this curriculum exists to pass** (from note `053`): a current
frontier model, given only this repository, learns to read and write valid UWS, re-derives the
fixed point, and runs a self-drift check — **no human in the loop.**

## The modules

| Module | Teaches | Self-check | Where it stands |
|---|---|---|---|
| **N — Natural layer** | Exemplification: marks that *are* their meanings. A closed run **encloses** (Jordan's theorem); junction degree is topologically real | intruder-test exercises (find the figure that differs), a format checkable without a shared language | not built yet |
| **F — Formal layer** | The Erlangen ladder as a course: derive what survives each transformation group; arrive at the rotation system and the map | re-run the derivations; `map.rs` tests as graded exercises | not built yet |
| **S — Syntax & grammar** | The grammar the map forces: the junction-degree table as the canonical index, rotation as composition, faces as regions; re-grounds the `uws/` placement grammar in the map | parser round-trips; validator well-formedness | not built yet |
| **P — UP bootstrap** | The handshake: what two independent parties must share (the ℤ/2 chosen setting), the mirror ambiguity, symmetry-breaking economics | compute the chosen settings a given exchange needs, with their cost; check against `convention_ambiguity()` | not built yet |
| **Q — UQPL** | Linear discipline (no free copy/delete), rewriting, meaning as behavior | execute programs on the M2 engine | **authorable now: engine v1 exists** (`spec/engine-core.md`) |
| **X — Inoculation** | Reading results by their scope conditions: T1–T12, the five worked cases, the record of results in both directions, the merry-go-round pattern by name | given a fresh impossibility paper, produce its scope conditions before its conclusion | **packaged** (`curriculum/x-inoculation/`), from `RESEARCH-PROTOCOL.md`, `FAILURES.md` and notes `043`–`049` |

**Build order:** X (packaged), then N (the cheapest real content, and it exercises the whole
self-certification design), then F → S → P. Q follows the engine, and engine v1 exists.

**Where the modules come from:** every module derives from the definitions and from
`catalog.yaml`, never from this file. Where a module and the definitions differ, the module is
rebuilt to match.
