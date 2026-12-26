# spec/ — What Exists

This directory describes what is built and working, in the present tense.

A construction that is intended but not built yet is the next construction, a `predicted`
entry in `catalog.yaml` (there is no such directory as `design/`), and an open question belongs in `research/`. Keeping these three apart lets
each document be read for what it is. `FAILURES.md` F-010 records where the rule came from: a
README that gave install steps for packages that were never published.

## What a document here carries

1. The definitions it uses, what is constructed from them, and what the relationships produce.
2. Anything describing code links to the code, and the code exists.
3. Examples are executable and have been executed.

## What is here

| Document | What it describes | Code |
|---|---|---|
| `engine-core.md` | the M2 execution layer, v1: interaction-net reduction with a linear resource discipline | `ul-forge/crates/ul-core/src/engine.rs` |
| `grammar-core.md` | the grammar of UWS forced by the combinatorial map: well-formedness, composition, the chosen settings, and what corpus entries `005`–`009` produce | `ul-forge/crates/ul-core/src/map.rs` |
| `reading-invariance-v1.md` | the 𝔽₀ floor: the readings under which the map's invariants are checked to stay the same | `ul-forge/crates/ul-core/src/map.rs` |
| `uqpl-moves.md` | UQPL's first instruction set: the 216 moves, run on the engine with every copy and erase an agent | `ul-forge/crates/ul-core/src/moves.rs` |

The notation itself lives in `uws/`, and the working implementation in `ul-forge/`.

## Next constructions to write up here

Writing each of these up, with its definitions, its construction and its evidence, is the next
build phase.

| Candidate | What it waits on |
|---|---|
| GIR schema + validator behavior | nothing; it could be written up now |
| Parser/deparser round-trip | nothing; existing tests cover it |
| Notation operation set | a write-up per operation: the definitions it uses, its construction, what it produces |
| Algebraic laws (involution, De Morgan) | semantic equality: a decision procedure for whether two GIR structures mean the same thing |
