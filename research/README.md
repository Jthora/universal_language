# research/

**How this folder works.** Everything here is read inside the ontology (`../ONTOLOGY.md`):
universal means the universe itself, anywhere the mathematics is the same; every possible symbol is
in the space by construction; symbols are grouped by how they are constructed and identified by
computed keys; meaning is what the relationships between the definitions produce.

Five themed folders hold the work as it now stands. `notes/` holds work in progress. Material moves
**notes → themed folder** when a position settles, and never the other way. These documents set out
what is defined, what is constructed, and what the relationships produce.

**Read `RESEARCH-PROTOCOL.md` before searching the literature.**
**Read `STATE-OF-PLAY.md`** for the current synthesis and what to build next.

```
research/
├── framework/     the framework: definitions, constructions, what they produce
├── cure/          the safety application
├── engineering/   buildable decisions and the theorems that shape them
├── surveys/       literature, prior art, gaps, source critique
├── method/        working rules for doing research here
└── notes/         iterative — one numbered folder per cycle
```

---

## framework/ — definitions, constructions, what they produce

| Document | What it builds |
|---|---|
| `emergent-universality.md` | UL read as an **emergent universality class**, characterized by order parameter and symmetry rather than by a list of symbols. The construct stack. |
| `provable-geometry.md` | The primitives as cells of a three-axis classification; the Erlangen survival ranking; Jordan separation and Layer 0. **What proof reaches.** |
| `cross-substrate-grammar.md` | Universal Grammar read cross-substrate; why primitive sets are generating sets, not bases. |
| `external-anchor.md` | The geometry as **trust anchor**: absolute against relative drift, and the semantic layer outside Löb's regime. |
| `uws-as-instrument.md` | UWS as an instrument: what the generator does not yet build marks the next construction, and the reach of each stage is kept as data. |

## cure/ — the safety application

| Document | Content |
|---|---|
| `theosis.md` | Directed becoming; the consistency/open-endedness tension; verification-as-practice. |
| `coupling-and-attractors.md` | **Coupling asymmetry as the detectable signal**, the attractor toward autonomy, Pearl's causal hierarchy. |
| `purpose-anchoring.md` | What the program is for, and the bounds that shape the Cure's design. |

## engineering/ — buildable decisions

| Document | Content |
|---|---|
| `obstructions.md` | Löb, Rice, AGM, Landau. **Which theorem bounds a mechanism**, asked before designing it. |
| `ir-decision.md` | Acyclic term-graph core, coreference as labels. Load-bearing for two independent results. |
| `prior-art.md` | Conceptual Graphs, ISO 24707, TMS, SHACL, belief revision. *(SHACL supplies the constraint language, **not the invariants**; authoring the shapes graph is the next construction, `surveys/research-register.md#D5-c`.)* |

## surveys/ — the landscape

| Document | Content |
|---|---|
| `research-register.md` | Index of research threads, findings, follow-ups. |
| `unexplored-territory.md`, `who-has-our-problem.md` | Gap analysis: who is working on this, and where no one is. |
| `source-critique.md` | Where sources change meaning on transfer, and the narrower statements that follow. |

## method/ — working rules

| Document | Rules |
|---|---|
| `negative-results.md` | **R1–R6.** Adversarial search, scope, formalization, revival conditions, symmetric burden, steelman. |
| `source-independence.md` | **S1–S7.** Evidence ranked by how far a reader can re-check it; research under a literature that is read, not trusted. |

## notes/ — iterative

One numbered folder per cycle. **Expectations are written before searching (S2)**; the template
enforces it. See `notes/README.md` for the convention and the index.

---

## Checks

```bash
ruby tools/check-links.rb            # internal references resolve
ruby tools/check-retired-content.rb  # counts the working tree no longer states stay out of it
```

Both exit non-zero with `--strict`, so they compose into `tools/check.rb` and the opt-in
`tools/pre-commit` hook. There is no CI in this repository; see `FAILURES.md` F-036.

## Conventions

- **Dates live in document headers, not filenames.** Git has the rest.
- **Exploration is welcome.** May, might and perhaps mark it.
- **Superseded material is deleted, not archived in-repo.** Git history is the archive: a document
  that reads as authoritative goes on reading that way whatever its folder name says.
- **Every count is stated with the grain and stepping that produce it.**
- **A result where a prediction did not hold stays as data,** with its numbers and the conditions it
  was measured under (R2).
- **Work still ahead is stated once, where it belongs, as the next construction.**
