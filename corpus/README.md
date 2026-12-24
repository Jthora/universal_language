# CORPUS — graded expressions with machine-checkable ground truth

**Purpose:** the data half of the School (layer 4, note `053`): UWS expressions a learner
— human or model — can train and test against, where **ground truth is machine-checkable, never
authorial say-so.**

## Entry format

One JSON file per entry, `corpus/entries/NNN-slug.json` — JSON rather than YAML so the harness
needs no new dependencies (`serde_json` is already in `ul-core`). See `entries/001-triangle.json`
for the canonical shape:

- `id`;
- `construction`: the construction string and its computed key (scheme 1, stepping 24; the scheme
  is `KEYS.md` in the UL fluency bundle), how the construction is reached, and how the map below
  relates to the key's grains. Where the generator does not build the figure yet, the block names
  the next construction to add;
- `produces` (where the entry has one): what its relationships produce, named in the words of the
  ontology's meaning table where it has them (containment, separation, contact, number,
  handedness), and otherwise by degree (a junction, a free end);
- `n_darts`, `rotations` (vertex → ordered darts), optional `nesting`;
- `expected`: the ground truth;
- `provenance`, `teaches`;
- where they apply: `orbit` (the Cosmic Codex orbit), `placement` (the second channel),
  `chosen_settings`, `contributed_by`.

**The harness exists and runs on demand** (`cargo test`, not CI — there is none; see F-036)**:**
`ul-forge/crates/ul-core/tests/corpus_tests.rs` loads every entry, reconstructs the map through the
real implementation, and asserts the `expected` block — including that the genus formula *refuses*
to apply where it must not, and that planar assertions are only available to entries that carry
their nesting (extra structure, by design). **An entry whose ground truth does not machine-check
does not merge.** A field the code cannot check yet stays out of `expected`, and the entry's
description says which; checking it is the harness's next construction.

## Chosen settings for every entry

- **Dart numbering:** α(d) = d ^ 1, so darts `2i` and `2i+1` are the two halves of edge `i`; each
  component takes a contiguous block (`AUTHORING.md` §2).
- **Global orientation:** the ℤ/2 of `spec/grammar-core.md` §3. This repository and the
  interaction-net literature disagree on clockwise versus anticlockwise (note `061`);
  every entry keeps one sense throughout.
- **Outward side:** odd darts are the outward side of a ring built by `CombinatorialMap::cycle(n)`
  (`AUTHORING.md` §4).
- **Point at infinity:** carried by each entry's `nesting`.

## Grading

Entries are graded by the derivation ladder, matching curriculum modules: single closed curves (N)
→ multi-component configurations with nesting (F) → junction-bearing configurations and the
degree table (S) → exchange scenarios with the chosen settings each needs (P) → executable programs
(Q, on the M2 engine).

## The entries in the space

Each entry's key places its construction in the space, and keys that share leading blocks share a
category at that grain. The map is a grain of its own, beside the key's: a triangle and a circle
are one map, while the key parts them at the structure block; a loop with a run touching it once
(the generator's `concatenate(Enclosure, Line)`) or at both ends (`014`) shares one connectivity
block, `1.24-TXJJKP`, while the map parts them by degree. Read together, the two may show more
than either alone. Some of what the keys show:

- `001` (a triangle), `016` (a square) and the Enclosure share the connectivity block
  `1.24-CP9C7K`, one loop touching nothing, and part at the structure block.
- `005` and `006` share `1.24-DJ6XC9`, a loop and a run not in contact, and part at the structure
  block, where *inside* and *apart* are written: the same minimal pair the nesting carries.
- `007` and `014` share `1.24-TXJJKP`, a loop and a run in contact.

## Where it stands

**Live.** `entries/` holds the entries and `corpus_tests.rs` is the contract. Their number is read
from the directory, never written here: a written number went stale within a day, and a cold
reader could not tell which of the two places led (`060`). For how to author an entry, see
**`corpus/AUTHORING.md`**.

**Next construction:** Module P exchange scenarios, with the chosen settings each exchange needs.
The theta graph and its torus embedding, the drift cases the degree sequence cannot see, are in as
`014` and `015`.
