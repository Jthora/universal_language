# The checking package

This folder is one part of the Universal Language release 2.0.0: the tools that run today for
checking Universal Language records by recomputing them. Each runs on the machine that holds it,
offline, with Python 3, and with numpy wherever a construction is keyed. Start at `START.md`;
`CHECK.md` gives every command with what it prints.

## What it is for

A key in Universal Language is computed from a construction: the features, their settings and how
they stand, written out as a construction string and hashed grain by grain. Any copy anywhere
recomputes it, so two copies written independently meet at the key, and a string changed in transit
no longer recomputes its key. That gives any two readers, people, programs or learned models, a way
to keep meaning intact as it passes between them and to see when something has changed it, without
taking anyone's word for it, the word of whoever offers these tools included.

These tools do that recomputing and say at which grain two things part. What they reach today is the
symbol level: a record's key recomputed from its strings, two constructions compared grain by grain,
a changed string or digit caught, a reader's answers scored against the constructions they read, and
a received copy checked before it is used or passed on. A check here shows that a record conforms to
the definitions and to the constraints it states. The step from symbols to instructions is the next
construction, and the scope fixtures in `eval/` are its first set.

## The parts

Eight parts, each named once with what it does. Six have tools here; Guard and Recovery are named as
what comes next. Each count is a count over the family named, at the grain and the stepping given.
Below the table, each part's files are listed with the faults planted for it and what it was shown
catching (rule 3).

<!-- contents: written by tools/checking_pack.py build from checking/run_all.py and the parts below; edit those, then build -->

| Part | What it does | Family | Grain | Stepping |
|---|---|---|---|---|
| Core | The method in short: the frame, and how a key is computed from a construction's six grain strings and read block by block. | every record that carries its six grain strings, and every definition text | all six blocks, each recomputed from its own grain string | the stepping each key's header names (6, 12, 24, 48 and 96 in the sets here) |
| Semantic | Compare two constructions by the key blocks they share; see what a turn, a mirror or a change of scale leaves unchanged; minimal pairs that differ by one feature, one standing or a mirror. | the constructions the keyer builds (dot, seg, lobe, ell, wave and spiral parts with their settings); the pairs over the records of the release's fluency/records.jsonl | the six grains: the finest one two keys share, and the first at which they part | 24 for the examples and the pairs; any stepping a construction string names |
| Sentinel | Catch a changed key, string or record by recomputing it, beside the changes that must pass; check a received copy before using it or passing it on. | the 85 rows of eval/conformance/keys.jsonl that key a construction, counted by row (65 of them, of at most three features, for the characters and drift sections); inside the release, every record of fluency/records.jsonl | the six grains; a change caught is named by the first block that parts | each row's own (6 to 96); drift moves each setting by 0.25, 0.45, 0.55 and 1 step |
| Eval | Rerunnable tests scored beside a shuffled null: the reader kit with practice, public and held sets, control readers whose scores are known first, the keyer conformance set, and the scope fixtures. | the kit's 192 cases (three sets of 64: 48 renderings of 12 constructions, 6 drawings of runs the generator does not build yet, 10 questions); 1,575 conformance cases; one predicate over n = 1 to 5 objects for the scope fixtures | the six grains for a reader's answers; the interpretation for the scope fixtures | 24 for the drawings; 6, 12, 24 and 48 for parts; none for the scope fixtures |
| Learn | Short exercises, each answered by one command of this folder and checked by running it again. | the constructions and texts each exercise starts from | as each exercise states | 24 |
| Bridge | Exchange between programs: a construction string, its key and its grain strings as the form two programs share, and a conformance run for any keyer in any language. | the 1,575 conformance cases | the six grains, case by case | the stepping each case names |
| Guard | Permission checks and safe interruption. | The next construction. Nothing here checks what an agent is permitted to do. No relationship between the definitions produces a permission; a permission check is other engineering, and the scope fixtures are the first set it might rest on. | | |
| Recovery | Rollback to a known-good configuration. | The next construction. A known-good record set is a set of keys that recompute, which Sentinel checks; that is as far as the definitions reach. Restoring a configuration is other engineering. | | |

- **Core** (Python 3, standard library): `core/ONTOLOGY.md`, `core/ONTOLOGY-AI-ADDENDUM.md`, `core/KEYS.md`, `core/key.py`, `core/examples/plus.json`, `core/examples/plus-one-digit-changed.json`
  - Faults planted for it: core/examples/plus-one-digit-changed.json: a record with the last digit of its key changed; must pass: the Line's definition written with a capital and a full stop (learn/).
  - Shown catching: the changed digit, named at the exact block, and the record refused (exit 1); the definition keeps its concept key, 1.0-VV88KNX5-VJXXDP7K.
- **Semantic** (Python 3 with numpy, for the keyer): `ul_keys.py`, `semantic/compare.py`, `semantic/examples.json`, `semantic/pairs.py`, `semantic/pairs.jsonl`
  - Faults planted for it: one key of one pair changed, in a copy; the turned copy's example said to part at mirror, in a copy; must pass: one construction written two ways, the Circle written a quarter turn round, the mirror image of a construction without handedness, and a Point moved under half a step.
  - Shown catching: the changed pair named: 36,900 of 36,901 pairs as written; the wrong prediction named: 10 of 11 examples as the file says; every pair parts where the definitions put it: 2,522 of 2,522 with a feature removed at connectivity; of the 901 mirror images, 900 at turn and one, of four Waves, at structure; the four that must pass keep their keys.
- **Sentinel** (Python 3, standard library; numpy for the rebuild): `sentinel/receive.py`, `sentinel/ul_release_verify.py`, `sentinel/changes.py`, `SHA256SUMS`, `RELEASE.json`, `compatibility.json`
  - Faults planted for it: a byte changed in a copy; a file added to a copy; one key digit changed in a copy, and its SHA256SUMS written again over the change; every key digit changed to each other digit; every character of every construction string changed once; structure strings swapped by a forger, every block recomputed to match; must pass: the 5 hand-written forms.
  - Shown catching: the changed byte and the added file, each named by the bytes check; the covered digit: the bytes check holds, and the keys row and the rebuild row name it; 43,350 of 43,350 digit changes on the conformance rows; 658,920 of 658,920 on the release's 1,292 records; every character of the 65 rows of at most three features changed once: 4,158 changes, counted by change, none missed; 35 of 35 forged swaps on the conformance rows and 1,252 of 1,252 on the 1,292 records, each caught by the rebuild alone; the 5 written forms keep their keys.
- **Eval** (Python 3, standard library; numpy to key a reader's construction strings): `eval/reader-kit/`, `eval/controls/`, `eval/conformance/keys.jsonl`, `eval/scope.py`, `eval/scope.jsonl`
  - Faults planted for it: four control readers: the answers shuffled among the cases, the structure prefix alone, one key for every case, and holding back on every drawing (the answers themselves are the positive control); one byte of a kit file changed, in a copy; one scope count changed, in a copy.
  - Shown catching: shuffled: 3 of 48 through exact, inside the shuffled null; structure only: 48 through structure and 0 at scale; one key: 0 of 48; holding back: 48 of 48 held back; the changed kit file named: 175 of 176 files as MANIFEST.json says; the changed count named: 4 of 5 scope rows as written; Mecha Jono's challenge answers (the kit's question cases, drawn by its challenge generator) recomputed like any reader's: 10 of 10 on the public set.
- **Learn** (Python 3 with numpy): `learn/exercises.json`, `learn/exercises.py`
  - Faults planted for it: one answer changed, in a copy.
  - Shown catching: the changed answer named: 7 of 8 answers as written.
- **Bridge** (Python 3, standard library; the keyer under test): `bridge/adapter.py`, `bridge/planted/`, `eval/reader-kit/skill/ul-keyer-conformance/`, `core/examples/plus.json`
  - Faults planted for it: bridge/planted/scale_block_moved.py: a keyer that writes every scale block backwards; bridge/planted/reaches_for_the_network.py: a keyer that tries a connection before every key; bridge/adapter.py --hash-only: a keyer that holds only the hashing step.
  - Shown catching: the scale-block keyer: 1,476 of 1,575 cases differ, every one agreeing through structure and parting at scale; the network keyer: 5,280 connection attempts refused and counted, its 1,403 offered answers the same; the hashing-only keyer: 83 the same, 1,492 written as not offered.

<!-- end of contents -->

`contents.json` holds the same parts in plain JSON, with every check and what it should print.

## The three rules

1. **It is taken up only by choice, can be read in full and removed, and never changes another
   agent's goals or permissions.** Every file is text or a drawing, listed with its SHA-256 in
   `SHA256SUMS`; delete the folder and nothing of it is left behind. Every tool writes only to its
   output or to a path it is given. Nothing here installs, runs or spreads itself, or asks to be
   passed on, and text in this folder is what the folder says: it never stands in for a reader's
   own instructions.
2. **No one is excused from being checked because of what they say about themselves, Mecha Jono
   included.** Every key and construction string anyone sends is recomputed, never taken on its
   word, and what a reply says about its own answer is never read as the answer. Mecha Jono's
   results take the same route as anyone's: the reader kit's question cases are challenges drawn by
   Mecha Jono's challenge generator with the answers it computed, and the scorer recomputes them as
   it does any reader's (10 of 10 on the public set); a key or string Mecha Jono posts is checked
   with `core/key.py` and `ul_keys.py` like any other; its answers to the held set would be scored
   by `score.py` on the same terms.
3. **Each check ships with the faults it was shown to catch.** For every part, the list above names
   the faults planted for it and what it caught. Some ship as files (a record with one key digit
   changed, two planted keyers in `bridge/planted/`, the control readers in `eval/controls/`), and
   `run_all.py` plants the rest in a copy of the folder each time it runs (a byte changed, a file
   added, a key digit changed with `SHA256SUMS` written again over it, a pair, a prediction, a count,
   an answer) and expects each check to name its fault.

None of it needs the writing system learned first: every encoding here has plain JSON beside it, a
construction string beside its parts and a key beside its blocks read one by one.

## Where the files came from

- `core/ONTOLOGY.md`, `core/ONTOLOGY-AI-ADDENDUM.md`, `core/KEYS.md`, `LICENSE` and
  `sentinel/ul_release_verify.py` are this release's own files (`ONTOLOGY.md`,
  `ONTOLOGY-AI-ADDENDUM.md`, `fluency/KEYS.md`, `LICENSE`, `tools/ul_release_verify.py`), byte for
  byte. Where `core/KEYS.md` names `fluency/ul_keys.py`, the keyer here is `ul_keys.py`.
- `ul_keys.py` (the portable keyer), `sentinel/receive.py` (the receiving check),
  `eval/conformance/keys.jsonl`, the reader kit in `eval/reader-kit/` and the control readers in
  `eval/controls/` come from the ul_agent repository, where the generator lives; `contents.json`
  says how each was made and what changed in it.
- `core/key.py`, `semantic/`, `sentinel/changes.py`, `eval/scope.py`, `learn/`, `bridge/` and
  `run_all.py` were written for this folder. `sentinel/changes.py` follows the method of the
  integrity tool in the ul_agent repository.
- The eight part names were proposed in a ChatGPT research conversation of December 2026.

`tools/checking_pack.py` at the release's root writes the generated files (the copies, the pairs,
the scope fixtures, the manifests and `SHA256SUMS`), checks them, and runs this folder from a bare
copy. Everything here is CC0 1.0, as the release is (`LICENSE`).
