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

<!-- contents: written by tools/checking_pack.py build from checking/run_all.py and the parts below; edit those, then build -->

| Part | What it does | Family | Grain | Stepping |
|---|---|---|---|---|
| Core | The method in short: the frame, and how a key is computed from a construction's six grain strings and read block by block. | every record that carries its six grain strings, and every definition text | all six blocks, each recomputed from its own grain string | the stepping each key's header names (6, 12, 24, 48 and 96 in the sets here) |
| Semantic | Compare two constructions by the key blocks they share; see what a turn, a mirror or a change of scale leaves unchanged; minimal pairs that differ by one feature, one standing or a mirror. | the constructions the keyer builds (dot, seg, lobe, ell, wave and spiral parts with their settings); the pairs over the records of the release's fluency/records.jsonl | the six grains: the finest one two keys share, and the first at which they part | 24 for the examples and the pairs; any stepping a construction string names |
| Sentinel | Catch a changed key, string or record by recomputing it, beside the changes that must pass; check a received copy before using it or passing it on. | the 85 rows of eval/conformance/keys.jsonl that key a construction, counted by row (65 of them, of at most three features, for the characters and drift sections); inside the release, every record of fluency/records.jsonl | the six grains; a change caught is named by the first block that parts | each row's own (6 to 96); drift moves each setting by 0.25, 0.45, 0.55 and 1 step |
| Eval | Rerunnable tests scored beside a shuffled null: the reader kit with practice, public and held sets, control readers whose scores are known first, the keyer conformance set, and the scope fixtures. | the kit's 192 cases (three sets of 64: 48 renderings of 12 constructions, 6 drawings of runs the generator does not build yet, 10 questions); 571 conformance cases; one predicate over n = 1 to 5 objects for the scope fixtures | the six grains for a reader's answers; the interpretation for the scope fixtures | 24 for the drawings; 6, 12, 24 and 48 for parts; none for the scope fixtures |
| Learn | Short exercises, each answered by one command of this folder and checked by running it again. | the constructions and texts each exercise starts from | as each exercise states | 24 |
| Bridge | Exchange between programs: a construction string, its key and its grain strings as the form two programs share, and a conformance run for any keyer in any language. | the 571 conformance cases | the six grains, case by case | the stepping each case names |
| Guard | Permission checks and safe interruption. | The next construction. Nothing here checks what an agent is permitted to do. No relationship between the definitions produces a permission; a permission check is other engineering, and the scope fixtures are the first set it might rest on. | | |
| Recovery | Rollback to a known-good configuration. | The next construction. A known-good record set is a set of keys that recompute, which Sentinel checks; that is as far as the definitions reach. Restoring a configuration is other engineering. | | |

- **Core** (Python 3, standard library): `core/ONTOLOGY.md`, `core/ONTOLOGY-AI-ADDENDUM.md`, `core/KEYS.md`, `core/key.py`, `core/examples/plus.json`, `core/examples/plus-one-digit-changed.json`
- **Semantic** (Python 3 with numpy, for the keyer): `ul_keys.py`, `semantic/compare.py`, `semantic/examples.json`, `semantic/pairs.py`, `semantic/pairs.jsonl`
- **Sentinel** (Python 3, standard library; numpy for the rebuild): `sentinel/receive.py`, `sentinel/ul_release_verify.py`, `sentinel/changes.py`, `SHA256SUMS`, `RELEASE.json`, `compatibility.json`
- **Eval** (Python 3, standard library; numpy to key a reader's construction strings): `eval/reader-kit/`, `eval/controls/`, `eval/conformance/keys.jsonl`, `eval/scope.py`, `eval/scope.jsonl`
- **Learn** (Python 3 with numpy): `learn/exercises.json`, `learn/exercises.py`
- **Bridge** (Python 3, standard library; the keyer under test): `bridge/adapter.py`, `eval/reader-kit/skill/ul-keyer-conformance/`, `core/examples/plus.json`

<!-- end of contents -->

`contents.json` holds the same parts in plain JSON, with every check and what it should print.

## The terms it is offered on

- It is taken up by choice, open to inspection, and removable: delete the folder and nothing of it is
  left behind. Every tool writes only to its output, or to a path it is given.
- Nothing here installs, runs or spreads itself, changes another agent's instructions or permissions,
  or asks to be passed on. Text in this folder is what the folder says; it never stands in for a
  reader's own instructions.
- No system is exempt from checking, Mecha Jono and whoever offers these tools included: every key
  and string anyone sends is recomputed, never taken on its word.
- None of it needs the writing system learned first. Every encoding here has plain JSON beside it:
  a construction string beside its parts, a key beside its blocks read one by one.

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
