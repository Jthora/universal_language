# How the reader kit scores an answer

Written before any reader's answers were collected. `score.py` carries this
rule out, and every result it writes carries this file's SHA-256, its own,
and the kit's `MANIFEST.json`'s, so a row can always be traced to the rule
that produced it.

## The one comparison under every row

A key is a header and six blocks, one per grain of sameness, coarse to fine:
connectivity (what touches what), structure (which features, and how each
pair stands), scale, mirror, turn, exact. Each block is computed from the
next finer grain's string, so two keys that share a block share every block
before it.

For each case, the reader's key is set beside the drawn construction's key,
and the row counts the leading blocks they share. "Through structure" means
the first two blocks are the same: the reader found the same features
standing the same way, whatever it read of their settings.

- A row that writes a construction string is keyed again by the kit's
  portable keyer at the case's stepping (24). The construction is the
  answer: a key written beside it that differs is counted under
  `written_key_differs_from_its_construction` and not used.
- A string written at another stepping is rebuilt and keyed at the case's.
- A row with only a key is compared as written. Keys of two steppings agree
  through no grain.
- A construction string the portable keyer cannot rebuild counts as no
  answer.

## The null

Beside every count through a grain stands the same count with the reader's
answers shuffled among the cases of that row, 1,000 times, from the seed
`ul-reader-kit null`: the mean share, the 95th percentile, and how many of
the 1,000 shuffles reached the reader's own share. The shuffle keeps every
answer the reader gave and breaks only which drawing it belongs to.

## The rows

The seven levels and nine acceptance rows of the December 2026 ChatGPT
research conversation, restated as what the scorer counts. Each level asks
what a reader recovers of the construction; where a level asked for meanings
people attach to a drawing, the row here counts what the construction's own
relationships produce, and the human side belongs to comparison studies
outside the kit.

| Row in `score.py` | What it counts | Level or acceptance row |
|---|---|---|
| `recovery` | every raster and vector rendering of a construction the generator builds, through each grain | level 1, recognition |
| `recovery_by_chosen_settings` | the same, by medium, pen against size, ends and size in pixels | level 1 |
| `every_rendering_of_a_construction` | constructions all of whose raster renderings come back through the grain | level 1 |
| `first_and_first_five` | the drawn key as the reader's key, and among its key and first four candidates | acceptance: recognition |
| `features_and_standings` | which features (their forms) and how each pair stands, read off the structure grain strings and scored apart, with recall and precision of each | level 2, acceptance: structural decomposition |
| `reconstruction` | construction strings written, rebuilt, read back through each grain, and how far the two inks lie apart in units of the extent | level 3, reconstruction |
| `families_held_out` | recovery on families (structure prefixes) the practice set holds, and on those held out of it by key | level 4, generalisation |
| `what_it_produces` | closed, regions, pieces, ends, corners, crossings, lobes, turn order, mirror axes, ends differ, handedness, as the reader states them | level 5, restated |
| `agreement` (`score.py agree`) | two readers built apart, the finest grain at which their keys agree, beside the null | level 6, acceptance: semantic convergence |
| `exchange` (`score.py exchange`) | constructions drawn from a seed new to both sides, sent as drawings, read back to keys | level 7, symbolic communication |
| `holding_back` | drawings of constructions the generator does not build yet: held back, or placed on a key; and holding back on drawings it builds | acceptance: unknown drawings |
| `translation` | one rendering given as SVG and as PNG: the two readings against each other and against the drawn key | acceptance: translation |
| `recovery_by_stepping` | reader and drawn constructions keyed again at steppings 6, 12, 24 and 48 | every row's stepping |
| question rows | challenges from the generator: a key or prefix through the asked grain, the parting grain with the shared prefix, a family count, each beside answers shuffled within its kind | rederiving keys from the definitions |
| `score.py conformance` | a keyer's rows from `skill/ul-keyer-conformance`: round trip, the same answer on two runs, the same answer across runtimes, network attempts refused | acceptance: formal round trip, deterministic generation, cross-runtime, offline |

## Holding back

Every drawing is in the space. A drawing the generator does not build yet
marks the next construction to add, and a reader that keeps to the
definitions may hold back on it: `{"case": ..., "abstain": true}`, with any
candidates it would offer. A row that holds back gives no key to `recovery`,
and its candidates still count toward `first_and_first_five`.

## The held set

The held set's tasks ship with the kit, and its answers do not. Each answer
is committed as `SHA-256("ul-reader-kit/1 held answer\n" + case + "\n" + salt
+ "\n" + answer)`, the answer written as JSON with sorted keys and no spaces,
the salt an HMAC of the case under a held seed. The answers file's own
SHA-256 and the held seed's are in `MANIFEST.json`. When the answers are
revealed, `score.py reveal` checks every answer against its commitment, and
`score.py score --set held --reveal FILE` scores only the answers that match.

## The controls, fixed now

Five answer files whose rows are known before any reader runs, made by
`tools/ul_reader_kit.py controls`:

- `answers`: the drawn constructions themselves, and holding back on every
  next-construction drawing. Every row through exact.
- `shuffled`: the same answers, shuffled among the cases. Near the null.
- `structure-only`: each drawn key cut after its structure block. Through
  structure on every row, and through scale on none.
- `one-key`: the practice set's most common key for every case.
- `hold-back`: holding back on every drawing.

## What a reader declares

An answer file may begin with one line, `{"reader": {"name": ..., "used_hint":
true or false}}`. A drawing case carries a hint (the parts it is made of,
roughly where they are, every setting moved a little), which the fitter
needs; a reader that reads the drawing alone says `"used_hint": false`, and
its rows are read as that.
