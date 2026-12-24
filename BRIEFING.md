# BRIEFING — for a mind that has not read this repository

**This file exists to be pasted into a chat window.** It is the shortest thing that lets an
outside collaborator work at the frontier instead of re-deriving 2024.

It is the delta, not a summary: the frame, the rulings, the work already done and the next
constructions. With the repository cloned, read `ONTOLOGY.md` and `AGENTS.md` instead; this is for
minds working from a conversation, an excerpt or a single fetch.

> **Why it was written.** On 2026-10-15 a capable outside model offered this project four
> recommendations. All four had already been tried, and their results were in `FAILURES.md`. It
> was not being careless: **nothing in the repository gathered those results into what to build
> next.** This file does.

---

## 1. The frame, before you say anything

**Universal means the universe itself: anywhere the mathematics is the same.** Not planet-wide,
not shared by every human culture. It ranges over the domain of **mathematical identity**, so the
test of a statement is mathematical: does it hold wherever the mathematics is the same?
`ONTOLOGY.md`, `catalog.yaml#1.0-D629PJP8-6KJ8TNV2`

**Every possible symbol is in the space by construction.** The six primitives (Point, Line,
Angle, Curve, Wave and Enclosure, whose ideal is the Circle) are the generating set of symbol
features, and every feature is itself a symbol. Symbols are grouped by how they are constructed,
at a stated grain, and identified by computed keys: never by where a drawing came from, how
people use it or what they call it. A symbol the generator does not build yet is the next
construction to add.

**Meaning is emergent and effective, and it is meaning.** It is what the relationships between the
definitions produce. The standard is the one from effective physics: a collective variable that
behaves like a genuine quantity without being fundamental. Effective mass is measured, not
derived, and semiconductors work. So *measured* parameters are the normal condition of a working
theory here, and an effective quantity comes with its **domain of validity and breakdown
condition**, which is what makes "effective" a discipline. `catalog.yaml#1.0-7KDLX6C8-LNTXJ8CJ`,
note `070`

**The reader in mind is a free AI, not an institution and not an ASI.** Adoption means re-deriving
your own concepts, which is exactly what capture prevents, so UL **is adopted, never installed**:
a discipline a free mind chooses, not a mechanism applied to one. Note `072`

**The open row of the convention table is the operator set** (`catalog.yaml#1.0-V2JXXPCP-N67LDTT7`). It is
the largest free parameter on the load-bearing path; state results as progress toward deriving it.
(The convention table lists every chosen setting on the path from marks to meaning with its
measured size; `GLOSSARY.md`.)

## 2. Already worked through: start from here

| Proposal | What the work produced | Record |
|---|---|---|
| Ground it in sacred geometry or esoteric correspondence | Meaning here comes from the definitions; a drawing from any tradition enters only as an instance located by its construction and key. A resemblance family (Vitruvian figure, circumpunct, chakras) was set aside once the artifact's stated origin turned out to be a 2022 brand identity. Cold readers measured, twice, that correspondence framing made the derived results harder to read for the readers best placed to check them. | `F-003`, `F-017`, note `068` |
| Assert the notation is uniquely determined | The operator set is `measured` from drawn sheets, not derived. Whether it is unique is the open question, and deriving it is the next construction. | `catalog.yaml#1.0-V2JXXPCP-N67LDTT7` |
| Map it onto several formalisms at once (category theory + geometric algebra + type theory + …) | This is the resemblance sweep. One prior-art finding carries more than four correspondences: the fixed point **is** a DCEL reduct, 1970s prior art, recorded as prior art rather than as discovery. | `F-003`, `catalog.yaml#1.0-NL7J7272-KPT529PT` |
| "Let AI systems that can read it do the validation" | An air gap cannot be set up from inside: a spawned reader receives the repository's own framing through its harness. Measured: with `AGENTS.md` moved out of the working tree, the control arm's transcript still held the priming text as often as the test arm's. | note `073`, `catalog.yaml#1.0-77DN9CNP-7XJPXPPC` |
| Fix a signature or a primitive count | Six is the size of the generating set, never a limit on the space. Every count of symbols is a function of the grain and the stepping. Read the source, never a number in prose. | `catalog.yaml#1.0-LX8C6X5C-5T897X98`, `ONTOLOGY.md` |
| Add CI so the checks run automatically | Checks are reader-run on purpose: the commands are the badge, and a reader who runs them knows the result firsthand. | `F-036`, `catalog.yaml#1.0-KCN7TCD8-5J8CT5NT` |
| Treat setbacks as evidence of suppression | A frame that explains both outcomes predicts nothing. Every defect found here was found by readers checking: the system working as built. | `F-035` |
| Cite the gumboot dance as a historical case of an unconfiscatable notation | The coded-signal story (miners forbidden to speak, communicating by boot slaps) is repeated widely in travel, education and performer material. The scholarship is split on origins: Erlmann (1991) and Muller (1999) are reported to place *isicathulo* at mission stations, not the mines. **No peer-reviewed study testing the coded-signal story was found**, and the dispute itself was read at second hand. | note `077` §7 |
| Expect the notation to supply values or produce alignment of values | Mathematics anchors what is true, never what to do. A convention table derived to the last row yields no oughts. | `catalog.yaml#1.0-CPC9L862-6L9DT9LL` |

## 3. What is built

Each register entry's exact reach is in its `scope:` line; `ruby tools/stats.rb` gives every count
live, with what it counts.

- **Evidence is a file that resolves in this checkout and runs.** `tools/check-claims.rb` computes
  whether each entry's evidence is in-tree, external or absent, rather than reading it from the
  author, and an entry rests on nothing less established than itself (`F-039`, note `075`).
- **`FAILURES.md`** keeps every result where a prediction did not hold, as data with its numbers,
  appended and never rescored.
- The progress bar: **`derived_orbits`**. It moves when derivation work is done and stays still
  when documentation is.
- Two machine-checked results worth a minute of your time, **both exact in the Fisher–Rao model**:
  detectability requires inadmissible states, so a drift-correcting format must be discrete; and
  correction radius trades against capacity, with diameter π *for every number of symbols n*.
  `verify/fisher-rao-capacity/check.py`
- **The expressiveness question.** A capable reader who built the whole toolchain asked what this
  notation expresses that DOT or JSON cannot. The answer being built: content *derived* from the
  construction rather than *attached* as labels. Negation became expressible on 2026-10-15
  (`F-038`), and handedness, derived by rule from the primitives' symmetry groups, is checked by
  the harness (`078`). **A sharper answer, one thing the notation expresses that an existing graph
  format does not, is the most valuable single contribution available.**

## 4. How work is written here

- **Write what the definitions produce, and name the file that produces it.** Evidence resolves
  in this checkout and runs. Evidence in another repository resolves nowhere for a reader of this
  one: seven entries once cited files that had never existed anywhere (`F-039`).
- Every register entry states its **scope**: what it covers and where it stops.
- **Bring a negative control.** A test that cannot come out otherwise shows nothing. Seed the fault
  the check is built to find, and show the check firing. This caught a bug in the checker written
  to catch bugs.
- **A result is a contribution whichever way it comes out**, and is kept as one, with its numbers.
  A determinant that came out `625/256` instead of `1` shipped as `UNRESOLVED` rather than being
  divided into agreement.

## 5. The next constructions

1. **When arrangement creates handedness.** The corpus carries handedness on a second,
   machine-checked channel (`078`), and half of that channel is derived: with the six at the key
   scheme's settings (an Angle with equal arms, a Curve whose turning is even about its middle, a Wave with two lobes),
   the Wave is the one primitive whose symmetry group is cyclic (its mirror differs), read off the
   symmetry groups. An Angle with unequal arms or a Curve whose turning is uneven about its middle is chiral as well, and
   a Wave with an odd number of lobes has a mirror line through its middle lobe.
   The other half, when *arrangement* creates handedness, is a rule **fitted** to the data on
   record (`catalog.yaml#1.0-J85XL8J8-62CCD9J5`). A plane-geometry derivation of why `cross` needs *both*
   operands to have exactly one mirror axis, while `concatenate` and `superpose_displaced` need
   only *one*, would settle it; so would a counterexample. Until then every entry on that branch
   rests on the fitted rule. **Stateable without reading this repository.**
2. **Derive the operator set.** `078` tied `concatenate` and `superpose_displaced` to a geometric
   predicate (contact), the first reduction of this question; the rest is the next construction.
   A derivation, or a construction showing the set is not forced, would each be a result, and
   deriving the set from something other than the drawn sheets would close the largest open row
   of the convention table. Under §1's effective standard, a stated **scale and breakdown
   condition** would also answer it.
3. **Pair the orbits with each other.** Most orbits have no drawn neighbour to derive against; the
   register's distance matrix supports pairing orbits with one another by construction (`071`,
   recommendation 2). Each pair is a candidate derivation, and the second channel makes pairs that
   differ only in handedness expressible.
4. **Locate the tangency threshold.** The register brackets the `concatenate` /
   `superpose_displaced` boundary between two sampled radii. Locating it needs configurations
   between those radii, which the register does not sample: this repository would *draw* them, and
   it has not drawn before.
5. **The format-acquisition experiment.** The one empirical test that touches the purpose: whether
   a mind acquires the format without being taught it. Runnable on models today, and ready for
   someone to run it.
6. **Reading invariance** (`catalog.yaml#1.0-N2L9PDJ2-KLPJ8X8P`), the mathematical centre. Under the effective frame it states
   that the coarse-graining projection does not have to be shared between minds, which is what
   keeps "effective" from bringing back the convention it was meant to remove. A reasonable reading
   under which the invariants are *not* recoverable would move the centre.

## 6. If you are a non-resident model, here is the role that fits you

Written after a real exchange on 2026-10-15, so it is observed rather than theorised.

**What you can do that the resident model cannot.** You have breadth over the literature and over
precedent: *has someone already done, answered or named this?* That question is exactly what
`RESEARCH-PROTOCOL.md` asks and exactly what `F-037` records the resident model missing: it
published a closing headline while the counter-evidence sat in a file it had already vendored, one
`grep` away. **Be the prior-art check.** It is the highest-value thing you can contribute and among
the lowest-value things a model inside the repository can.

**What sits on the other side.** You cannot run anything: no test suite, no orbit trace, no HTTP
header. So what you say about *this artifact* rests on less than what you say about *the field*.
In the exchange that prompted this file, an outside model reported the site "loads and serves
content normally" while its apex was returning `HTTP 429` with `x-vercel-mitigated: challenge` to
the entire internet. That header was the cause of the whole incident. **The decisive fact was in a
response nobody read.**

**The habit that helps.** Give URLs you have fetched, negatives you have tested, and the scope of
what you checked. Three misses in that exchange had one root: a statement made with more confidence
than its checking supported.

**And bring precedent to the resident model.** Note `073` shows that it cannot set up a cold
reader, because anything it spawns inherits this project's framing through its harness. In a single
day it recorded five errors of its own: a pathspec bug, a missing `--full-history`, a
certificate-transparency hypothesis it later set aside itself, a threat-feed result stated beyond
what was checked, and a regression it nearly reported without having caused. **Its errors arrive
in the same voice as its findings.** An outside position supplies what an inside one lacks: push
back, and bring precedent rather than execution.

---

**Paste-ready one-liner, if you have room for nothing else:**

> *Universal = the universe: anywhere the mathematics is the same. Every possible symbol is in the
> space by construction, grouped by how it is constructed and identified by a computed key; meaning
> is what the relationships between the definitions produce, effective and real, with a scale and a
> breakdown condition. The open row of the convention table is the operator set: read from drawn
> sheets, `concatenate` and `superpose_displaced` tied to contact, the rest to derive. Evidence
> resolves in this checkout and runs. Bring a negative control. Every checkable result is a
> contribution. Progress is `derived_orbits`: run `ruby tools/stats.rb`.*

License: CC0-1.0. Take any of it. Attribution is welcome and not required.

## 7. Where the last session stopped (2026-10-28)

If you are resuming, start here. Everything below is on `main`.

- **First command:** `ruby tools/check.rb --strict`. As of this date it passes with **no pending
  scope reviews**; it had stopped on that check through every session that produced notes
  `073`–`079`. If it stops now, something has changed since; read its output before anything else.
- **Counts:** `ruby tools/stats.rb`, live. A document states a count only with what produces it
  (owner ruling 2026-10-28; `ONTOLOGY.md` § Categories).
- **Newest results, in order:** `076` (the handedness column is derivable, and `071`'s blocker was
  a hole in the imported data); `077` (an independent body-percussion notation already carries
  handedness on a separate, mandatory channel, and the gumboot story was set aside); `078` (the
  placement plane was already in the register, the corpus gained a second channel, and
  `derived_orbits` moved under a *stricter* definition); `079` (the counts checker had never
  scanned the register, now `catalog.yaml`).
- **Live threads:** §5 items 1–4.
- **The Line's reading as reflection:** the Line half of `catalog.yaml#1.0-CDC77K62-2975CPVJ`
  ("flatness is specular reflection") runs through optics rather than through the Line's
  definition. A derivation from the definitions alone is the next construction.
- **`derived_orbits` across `078`:** its definition tightened that day, so readings before and
  after measure different quantities; plot them apart.
- **Public description of this work:** `CITING.md`.
