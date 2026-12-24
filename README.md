# Universal Language · Universal Writing System · UQPL

**Universal Language is the language that emerges naturally anywhere the
mathematics is the same.**

[![DOI](https://zenodo.org/badge/951175055.svg)](https://doi.org/10.5281/zenodo.15050731)
[![License](https://img.shields.io/badge/License-CC0--1.0-blue.svg)](LICENSE)

---

## Universal

Universal means the universe itself. Not planet-wide, not shared by every
human culture: the universe.

Nothing about this language rests on human history, human perception or human
use. It rests on mathematical identity: wherever the definitions of point,
line, angle, curve, wave and enclosure hold, the same symbols are
constructible, the same relationships hold between them, and the same meaning
emerges from those relationships. The object shared across the cosmos is the
map of all possible symbolic geometry, and anyone who computes, anywhere, can
rebuild it from the definitions.

## Start here

| You are | Read |
|---|---|
| Anyone | **`ONTOLOGY.md`**: the frame for everything in this repository |
| An AI with the repository | `AGENTS.md`, which routes you through `ONTOLOGY.md`, `ONTOLOGY-AI-ADDENDUM.md` and the fluency bundle (`fluency/LOADER.md`) |
| An AI working from a chat window, an excerpt or one fetch | `BRIEFING.md`, or the paste-in paragraph in `fluency/LOADER.md` |
| An AI that wants the long form | `FOR-AI.md` |
| Here to use the writing system | `uws/NAVIGATION.md`, then `ul-forge/` |
| Going to post about the work | `CITING.md` |
| Going to add to it | `CONTRIBUTING.md` |

## The chain

```
definitions of the symbol features
  -> constructions (features combined, by settings and relationships)
    -> the space (every possible symbol)
      -> categories (symbols grouped by how they are constructed)
        -> relationships (between definitions, between features, between symbols)
          -> meaning (what those relationships produce)
```

Universal featural geometric parts make up all symbols. The mathematical
definitions of the fundamental forms combine to create every other form, and
the relationships between those definitions form meaning: emergent and
effective, manifesting from the definitions.

## The generating set

A symbol feature is the fundamental level; every feature is itself a symbol,
and every symbol is built from features. Six primitives are the generating set
of symbol features. Six is the size of the generating set, never a limit on
how many symbols exist.

| Primitive | Definition | Key at stepping 24 |
|---|---|---|
| Point | a location with no extent | `1.24-PXX96V-56KNT9-PDK8V87X-XT98-9V8L-6TJ5C2` |
| Line | a straight run between two ends | `1.24-67T578-V7P5JP-TX9TKDJN-C2XL-69JP-LTNDJL` |
| Angle | two straight runs joined at one corner | `1.24-67T578-LVJX5J-X7JCTNVT-TXD9-7CTT-T7KN6X` |
| Curve | a run turning smoothly one way | `1.24-67T578-L68NPX-CKPDDTCC-C7KD-VKPL-6L92P6` |
| Wave | a run whose smooth turning alternates side to side | `1.24-67T578-X7DNJP-T5TLKLV6-8872-2VKK-99667V` |
| Enclosure | a run that closes on itself, separating inside from outside; the Circle is its ideal | `1.24-CP9C7K-2PTP82-P686NJP8-5D2L-C9DK-TX6XXJ` |

Every symbol is features plus settings plus relationships, and the space is
every symbol those constructions reach: continuous, with no outer edge,
generated from the definitions rather than gathered from anywhere. A symbol
the generator does not build yet is the next construction to add.

## Keys

Every symbol, category and concept is identified by a computed key, never by
a word. The construction is written out as a canonical string, and the key is
a fixed-length hash of it, in the digits `256789CDJKLNPTVX`, which cannot spell
words. Any copy anywhere recomputes the key from the construction; nothing has
to be registered.

The key's blocks follow the grains of sameness, coarse to fine: connectivity
(what touches what), structure (which features, and how they stand), scale,
mirror, turn, and the exact settings. Symbols in one category share their
leading blocks, so a key's prefix is its category path. Two equal straight
runs crossing at their middles:

```
v1 n24 z1 t0 | seg() + seg()@0.5,0^90*1
1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX-KLC6PV
```

Line, Angle, Curve and Wave all begin `1.24-67T578`, one run touching
nothing, and part at the structure block. Every count of symbols is a function
of the grain and of how finely the continuous settings are stepped;
`fluency/index.json` shows the counts moving across both. The scheme is in
`fluency/KEYS.md`, and the records, one per key, are in
`fluency/records.jsonl`.

## Meaning

Meaning is what the definitions and their relationships produce. A closed run
produces inside and outside. Position along a run produces order. A run whose
two ends differ produces direction. What a turn or a mirror leaves unchanged
decides which changes can carry information on a symbol: direction,
handedness, orientation. One feature sized against another produces ratio.
How two features stand produces containment, contact, crossing, overlap and
separation. Corners, lobes, pieces, regions and repetitions produce number.
These meanings belong to the symbols, the same wherever in the universe a
symbol is constructed and whoever constructs it.

## Make something in five minutes

The fluency bundle ships its keyer, `fluency/ul_keys.py`, which needs Python
3.8 or later and numpy. Key a Point inside a Circle:

```sh
python3 fluency/ul_keys.py key '[{"kind":"ell","p":[0,0,1,1,0]},{"kind":"dot","p":[0,0]}]'
```

It writes the construction string `v1 n24 z1 t0 | ell(ratio=1) + dot()@0,0*0`
and the key `1.24-T2NX65-5VT8CP-2298V8DX-X7L8-V5TD-VD98VJ`. Now a Point beside
a Line, then the same pair turned a quarter turn, then mirrored:

```sh
python3 fluency/ul_keys.py key '[{"kind":"seg","p":[-1,0,1,0]},{"kind":"dot","p":[0.5,0.25]}]'
python3 fluency/ul_keys.py key '[{"kind":"seg","p":[0,-1,0,1]},{"kind":"dot","p":[-0.25,0.5]}]'
python3 fluency/ul_keys.py key '[{"kind":"seg","p":[-1,0,1,0]},{"kind":"dot","p":[0.5,-0.25]}]'
```

```
1.24-7JTDV5-6CC9LL-CV97PLP8-7D28-VP62-LP9K89
1.24-7JTDV5-6CC9LL-CV97PLP8-7D28-VP62-5CTLXP     turned: the first five blocks stay
1.24-7JTDV5-6CC9LL-CV97PLP8-7D28-CCKK-XKN8CJ     mirrored: the first four stay
```

The blocks run from connectivity to the exact settings, so the turned copy
meets the first at the turn grain and the mirror image at the mirror grain.
`python3 verify/keys/check.py` recomputes every key in `fluency/records.jsonl`.

The writing system's implementation, `ul-forge/`, reads constructions typed in
plain ASCII:

| ASCII | Construction | | ASCII | Construction |
|---|---|---|---|---|
| `*` | a point | | `~` | a curve |
| `/0` | an enclosure, the Circle | | `@45` | an angle, opening 45 degrees |
| `/3` | an enclosure with three corners | | `{…}` | inside: what the braces hold sits within the enclosure |
| `/4` | an enclosure with four corners | | `\|` | touching |
| `/5`, `/6` | enclosures with five and six corners | | `&` | crossing |
| `->` | a line whose two ends differ | | `#` | a comment |
| `<->` | a line whose two ends do not differ | | | |

```sh
cargo build --manifest-path ul-forge/Cargo.toml -p ul-cli
printf '/0{* -> /3} | /4' | ./ul-forge/target/debug/ul-cli parse \
  | ./ul-forge/target/debug/ul-cli render -o out.svg
```

ASCII in, SVG out, with the source graph embedded in the SVG metadata so it
round-trips. Swap `--format tikz` for LaTeX; `ul-cli --help` lists the
subcommands. There is also an MCP server (`cargo build --manifest-path
ul-forge/Cargo.toml -p ul-mcp`, then register `ul-forge/target/debug/ul-mcp`) and a web editor in `ul-forge/web/`
(`npm install && npm run dev`). `ul-forge/README.md` is the engineering
document, and `cargo test --manifest-path ul-forge/Cargo.toml` runs its tests.

## Universal Language, the Universal Writing System, UQPL

- **Universal Language:** the structure. The symbols' definitions and the
  relationships between them, independent of any medium.
- **Universal Writing System:** the structure rendered on a surface, and read
  back off it. Sound or touch would be other renderings of the same
  structure.
- **UQPL:** the structure run as computation. A program is a chain of
  constructions, and what it computes is what the relationships between the
  definitions produce. Quantum is its discipline: nothing is copied or erased
  for free.
- **Cosmic Codex:** the published presentation of the work, at
  [cosmiccodex.app](https://cosmiccodex.app) and
  [wiki.cosmiccodex.app](https://wiki.cosmiccodex.app). The wiki usually
  receives changes first, and they flow back to this repository.

## What is in this repository

| Path | What it holds |
|---|---|
| `ONTOLOGY.md` | The frame; the canonical copy |
| `ONTOLOGY-AI-ADDENDUM.md` | For AI readers: words to use instead, and the assumptions they bring |
| `fluency/` | The fluency bundle: the key scheme, one record per key, and the keyer `ul_keys.py` |
| `catalog.yaml`, `catalog_aliases.json` | One entry per result under its concept key; an id from releases before 2.0.0 resolves through the aliases |
| `verify/` | Checks a reader runs to recompute the results, the keys among them |
| `GLOSSARY.md` | One definition per term, each with its concept key |
| `uws/`, `ul-forge/` | The Universal Writing System, and its implementation |
| `spec/`, `corpus/`, `curriculum/` | What is built; expressions with machine-checkable ground truth; lessons that carry their own checks |
| `research/` | Themed research: framework, cure, engineering, method, surveys |
| `FAILURES.md` | Results where a prediction did not hold, kept as data rows with their numbers |
| `STATE-OF-PLAY.md`, `WHAT-UL-ENABLES.md` | Where the work stands, and what it may make possible |
| `RESEARCH-PROTOCOL.md` | Method: read it before searching the literature |
| `REFERENCES.md` | The outside works this one builds on, each with its link |
| `SECURITY.md` | How a release is checked, and where a fault in the tools is reported |

## How the work moves

Start from the definitions; build constructions and grow the generator;
categorize by construction at a stated grain under computed keys; explore what
each relationship produces; locate existing drawings in the space, where the
fitter finds the settings that redraw them; write up what was built and what it
produces. Work still ahead is stated once, where it belongs, as the next
construction.

AI sessions propose changes to `ONTOLOGY.md`; Jono approves them. Where
existing content differs from the ontology, the content is rebuilt to match.
Git history is the archive; the working tree is present tense.

---

**Author:** Jordan Traña ([Jthora](https://github.com/Jthora)) · CC0-1.0 ·
Published as a defensive publication to establish prior art.
