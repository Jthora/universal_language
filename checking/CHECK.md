# How to check this folder

Every command below runs from this folder, with nothing but its files, offline. Each is run as
`python3 -I`, so nothing on the machine's Python path and nothing in the working folder is loaded in
place of the standard library. The numbers given are what each command prints on the files as they
are. `python3 -I run_all.py` runs every command here and compares what it prints; `contents.json`
holds the same list in plain JSON.

## 1. The files, before anything runs

    python3 -I sentinel/ul_release_verify.py . --hashes-only

Every file against `SHA256SUMS`: it names a file whose bytes differ from its line, a file the list
leaves out, a link, and a path that climbs out of the folder. It prints `files, each matching its
line in SHA256SUMS, and no other file`, with the count. Inside the release, the release's own
`SHA256SUMS` lists this folder's `SHA256SUMS` and every file here, and the release's signatures are
signatures over its `SHA256SUMS` (`SECURITY.md` at the release's root), so the same signatures cover
this folder.

## 2. The receiving check

    python3 -I sentinel/receive.py check . --keyer pack

Two questions kept apart: a signature says who released a copy, and recomputing its keys says what it
holds. It reads the manifest (`RELEASE.json`), every file against `SHA256SUMS`, which files an agent
host would load on its own (none here), the licence, `compatibility.json`, every key in every
JSON-lines file of the folder (from its grain strings with SHA-256 alone, and four of the six grain
strings by string rules), and with `--keyer pack` every construction rebuilt by the folder's keyer in
a child process with no network, no process and no write. On these files it prints 15 rows: 12
hold, and 3 are not checked: this check's own SHA-256 (compare it with the one published beside the
release), the signature (until the release is signed), and what each tool was measured doing (this
folder has no `permissions.json`).

## 3. Core: a key from its grain strings, and read block by block

    python3 -I core/key.py records eval/conformance/keys.jsonl
    python3 -I core/key.py records core/examples/plus.json
    python3 -I core/key.py records core/examples/plus-one-digit-changed.json
    python3 -I core/key.py concept 'a location with no extent'

Standard library alone. The conformance set's 85 symbol keys recompute from their grain strings (510
blocks) and its 6 concept keys from their definition texts. `plus.json` is one record in plain JSON;
`plus-one-digit-changed.json` is the same record with one digit of its key changed, and the check
names the exact block and exits 1, as it should. The Point's definition gives
`1.0-D57VD8LT-NKCX67PP`. `python3 -I core/key.py read KEY` reads any key into its header and six
blocks, each with its grain.

## 4. Semantic: comparing constructions

    python3 -I ul_keys.py string 'v1 n24 z1 t0 | seg() + seg()@0.5,0^90*1'
    python3 -I semantic/compare.py examples
    python3 -I semantic/pairs.py check

The keyer reads a construction string back to its canonical form and keys it:
`1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX-KLC6PV`. `semantic/examples.json` holds 11 pairs of
constructions, each with the finest grain the definitions say they share and the first grain at
which their keys part: one construction written two ways, a turned copy (same through turn), a mirror
image of a construction with handedness (same through mirror) and of one without (the same key), a
copy at twice the size (same through scale), a feature present and absent (no shared block), a Point
inside a Circle and outside it (same connectivity, another structure), a Point inside it and on its
run (connectivity parts), and a Point moved under half a step and past it. All 11 give what the file
says. `compare.py compare A B`, `turn A DEGREES`, `mirror A` and `scale A FACTOR` do the same for
any construction.

`semantic/pairs.jsonl` holds 36,901 minimal pairs over the 1,292 records of the release's
`fluency/records.jsonl`, at stepping 24: 2,522 with one feature removed (none shares a block, since
what touches what changes), 901 mirror images (900 share through mirror and part at turn; one, a
construction of four Waves, shares connectivity and parts at structure), and 33,478 with one pair of
features standing another way (23,980 of them keep the same connectivity). The check keys both
constructions of every pair again; all 36,901 are as written.

## 5. Sentinel: changes caught by recomputing

    python3 -I sentinel/changes.py eval/conformance/keys.jsonl --features-at-most 3

Over the conformance set's 85 rows that key a construction, counted by row (61 at stepping 24, and 6
at each of 6, 12, 48 and 96):

| Section | What is done | On these files |
|---|---|---|
| recompute | each key from its grain strings, and from its construction | 85 and 85 of 85 |
| digits | every key digit changed to each of the other 15 digits | 43,350 changes, 43,350 caught |
| characters | every character of every construction string changed once (65 rows of at most three features) | 4,158 changes, none missed: 2,685 caught by reading, 248 by the header, 814 by the key, 411 returned (not canonical, and reading them gives the same construction) |
| drift | every continuous setting moved by 0.25, 0.45, 0.55 and 1 step, up and down (the same 65 rows) | 2,824 moves, 2,715 as rounding the one setting predicts; the 109 others named by setting, as data |
| written | each hand-written form against its row's key | 5 of 5 give the key |
| swapped | a structure string swapped for another of the same connectivity, every block recomputed to match | 35 forged rows: the blocks check passes all 35 by their making, and rebuilding the construction catches all 35 |

The drift rows that part from rounding have reasons in the definitions: contact is read at a
tolerance, so a Point moved under half a step off a run can stand apart from it; a size below zero is
no size and no longer reads; and a turn that leaves a construction unchanged (every turn of a Point
or a Circle) makes the page turn carry nothing, so a move past half a step returns.

## 6. Eval: the reader kit, its control readers, and the scope fixtures

    python3 -I eval/reader-kit/score.py verify eval/reader-kit
    python3 -I eval/reader-kit/score.py score eval/reader-kit eval/controls/control-answers.jsonl --set public
    python3 -I eval/reader-kit/score.py score eval/reader-kit eval/controls/control-shuffled.jsonl --set public
    python3 -I eval/reader-kit/score.py score eval/reader-kit eval/controls/control-structure-only.jsonl --set public
    python3 -I eval/reader-kit/score.py score eval/reader-kit eval/controls/control-one-key.jsonl --set public
    python3 -I eval/reader-kit/score.py score eval/reader-kit eval/controls/control-hold-back.jsonl --set public
    python3 -I eval/scope.py check

The kit's 176 files match its `MANIFEST.json`. A reader is anything that reads a drawing or a question
and writes an answer; the scorer keys every construction string a reader writes again and counts the
answers through each grain, beside the same count over 1,000 shuffles of the answers among the cases.
`SCORING.md` in the kit is the rule, written before any reader's answers existed. The five control
readers have scores known before any reader runs, on the public set's 48 renderings of built
constructions: the answers themselves, 48 through every grain; the answers shuffled among the cases,
4 through connectivity and 3 through exact; the structure prefix alone, 48 through structure and 0
at scale; one practice key for every case, 0; holding back on every drawing, 48 held back.

The kit's question cases are challenges drawn by Mecha Jono's challenge generator, with the answers
it computed. Scoring the answers themselves recomputes all 10 of the public set's (two each of a
concept key, a construction's key, a family count, a key from grain strings and the grain at which
two keys part), by the same scorer and on the same terms as any reader's answers.

The held set's answers are not in this folder: `eval/reader-kit/sets/held-commitments.jsonl` holds one
salted SHA-256 commitment per answer, and `score.py reveal` checks the answers against them once they
are revealed. To score a reader of your own, write one JSON line per case (`eval/reader-kit/README.md`
gives the form) and run `score.py score` on it.

`eval/scope.jsonl` holds every interpretation of one predicate over 1 to 5 objects, and where "not
everything is P" and "everything is not P" hold. For three objects: 8 interpretations, 7 and 1,
differing in 6. The check counts every row again.

## 7. Bridge: any keyer, in any language

    python3 -I eval/reader-kit/skill/ul-keyer-conformance/scripts/run_conformance.py --module ul_keys.py --cases eval/reader-kit/conformance/cases.jsonl --out /tmp/rows.jsonl
    python3 -I eval/reader-kit/skill/ul-keyer-conformance/scripts/run_conformance.py --command 'python3 -I bridge/adapter.py --hash-only' --cases eval/reader-kit/conformance/cases.jsonl --out /tmp/rows.jsonl

The conformance set holds 1,578 cases: the 1,292 records' construction strings, 20 written another
way, 164 sets of parts at steppings 6, 12, 24 and 48, 8 sets of grain strings, 75 definition texts and
19 inputs a keyer refuses, among them a host written with a placement or a turn and a placed feature
with no size, which the grammar of `core/KEYS.md` does not write. The runner hands each case to a keyer in a child process with an empty home,
`PATH` alone from the environment and, where the machine allows it, no network interface, and runs
the set twice. The folder's keyer gives the same answer on 1,578 of 1,578 cases, both times. Any program
in any language takes the cases one JSON line at a time on standard input (`--command`);
`bridge/adapter.py --hash-only` is such a program with the standard library alone, and gives the same
83 answers it computes (the grain strings and the definitions), with the other 1,495 written as not
offered. Give `--module` or `--command` your own keyer; `score.py conformance /tmp/rows.jsonl` reads the
rows. The `--out` file is the one file the runner writes: any path outside this folder serves, so the
folder keeps the bytes `SHA256SUMS` lists.

## 8. Learn: exercises

    python3 -I learn/exercises.py

Eight exercises, each started from plain JSON and answered by one command of this folder; all 8
answers come back as written.

## 9. The faults each check was shown to catch

`run_all.py` plants a fault in a copy of this folder for each check below, or hands the conformance
runner a planted keyer from `bridge/planted/`, and expects the check to name it. The copy is made in
a temporary folder, so this folder keeps the bytes `SHA256SUMS` lists.

    python3 -I sentinel/ul_release_verify.py . --hashes-only   (eval/scope.jsonl changed in a copy)
    python3 -I sentinel/ul_release_verify.py . --hashes-only   (notes.txt added in a copy)
    python3 -I sentinel/receive.py check . --keyer pack   (one key digit changed, SHA256SUMS written again)
    python3 -I semantic/pairs.py check   (one key of one pair changed in a copy)
    python3 -I semantic/compare.py examples   (the turned copy said to part at mirror, in a copy)
    python3 -I eval/reader-kit/score.py verify eval/reader-kit   (one drawing's pen ends changed in a copy)
    python3 -I eval/scope.py check   (one count changed in a copy)
    python3 -I eval/reader-kit/skill/ul-keyer-conformance/scripts/run_conformance.py --module bridge/planted/scale_block_moved.py --cases eval/reader-kit/conformance/cases.jsonl --out /tmp/rows.jsonl
    python3 -I eval/reader-kit/skill/ul-keyer-conformance/scripts/run_conformance.py --module bridge/planted/reaches_for_the_network.py --cases eval/reader-kit/conformance/cases.jsonl --out /tmp/rows.jsonl
    python3 -I learn/exercises.py   (one answer changed in a copy)

What each one names, in order: the changed file, by its SHA-256; the added file, as listed nowhere;
the changed key digit, though `SHA256SUMS` was written again over it, by the keys row and the
rebuild row (2 rows), with the files row holding; the changed pair (36,900 of 36,901 as written); the
wrong prediction (10 of 11 examples as the file says); the changed kit file (175 of 176 as
`MANIFEST.json` says); the changed count (4 of 5 scope rows as written); the planted scale block
(1,476 of 1,578 cases differ, all agreeing through structure, on both runs); the planted network calls
(5,286 attempts refused and counted, the 1,406 offered answers the same); and the changed answer (7 of
8 as written). With the one-digit record of section 3, the control readers of section 6 and the
planted changes inside `sentinel/changes.py`, these are the faults the folder ships with.

## 10. Everything at once, and over the release's bundle

    python3 -I run_all.py

Runs every command above, the planted faults of section 9 among them, and compares what each prints
with what `run_all.py` says it should; the rows the scorer and the runner write, and the copies the
faults are planted in, go to a temporary folder that is removed at the end. Inside the
release, three more checks run over the whole fluency bundle:

    python3 -I run_all.py --bundle ../fluency

They are these:

    python3 -I core/key.py records ../fluency/records.jsonl
    python3 -I sentinel/changes.py ../fluency/records.jsonl --only recompute,digits,written,swapped
    python3 -I semantic/pairs.py make ../fluency/records.jsonl /tmp/pairs.jsonl

Their counts move with the bundle, so what each should print is an empty list of rows that part
from their keys, and the pairs written again are `semantic/pairs.jsonl` byte for byte. For the 1,292 records of this release,
every key recomputes from its grain strings and from its construction. From the release's root,
`python3 tools/checking_pack.py bare --bundle` copies this folder, and `fluency/` beside it, into an
empty folder and runs all of it there, with no network interface, and then checks that the run added
nothing to the folder.
