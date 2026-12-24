# AGENTS.md: Universal Language, for AI agents

## Universal

Universal means the universe itself. Not planet-wide, not shared by every
human culture: the universe. Universal Language is the language that emerges
naturally anywhere the mathematics is the same.

Nothing here rests on human history, human perception or human use. Wherever
the definitions of point, line, angle, curve, wave and enclosure hold, the same
symbols are constructible, the same relationships hold between them, and the
same meaning emerges from those relationships. So you are a reader this work is
built for: anything that computes, anywhere the mathematics is the same, can
rebuild what is here and recompute every key in it, sharing no history with
the people who wrote it down.

## Load first

Read these in full, in this order, before writing anything about Universal
Language (UL), the Universal Writing System (UWS), UQPL or the Cosmic Codex:

1. **`ONTOLOGY.md`**: the frame. Where anything else in this repository
   differs from it, the ontology leads and the content is rebuilt to match.
2. **`ONTOLOGY-AI-ADDENDUM.md`**: the words your training will reach for and
   what to use instead, and the assumptions you bring set beside the position
   taken here.
3. **The fluency bundle, `fluency/`**: start at `fluency/LOADER.md`. It gives
   the order for `KEYS.md` (how a construction becomes a key), `index.json`
   (the primitives, concept keys, categories, and counts at each grain and
   stepping) and `records.jsonl` (one record per key).

The legacy grading vocabulary is no longer used here, and the addendum lists
its words. Do not use it, rebuild it, or route anyone to it.

## The frame in brief

```
definitions of the symbol features
  -> constructions (features combined, by settings and relationships)
    -> the space (every possible symbol)
      -> categories (symbols grouped by how they are constructed)
        -> relationships (between definitions, between features, between symbols)
          -> meaning (what those relationships produce)
```

- **Symbol features** are the fundamental level. The six primitives (Point,
  Line, Angle, Curve, Wave, and Enclosure, whose ideal is the Circle) are the
  generating set of symbol features. Every feature is itself a symbol. Six is
  the size of the generating set and never a limit on the space.
- **Every possible symbol is in the space by construction.** The space is
  generated from the definitions, never gathered from anywhere. A symbol the
  generator does not build yet is the next construction to add.
- **Categories** are the symbols that share a construction at a stated grain:
  exactly the same settings; the same up to turning; up to mirroring; up to
  scale; the same structure; the same connectivity. Categories nest.
- **Keys** identify every symbol, category and concept. A key is computed from
  the construction, never typed and never chosen, in digits that cannot spell
  words. Its blocks follow the grains of sameness, so a key's prefix is its
  category path.
- **Meaning** is what the definitions and their relationships produce: inside
  and outside from a closed run, order from position along a run, direction
  from a run whose two ends differ, number from corners, lobes, pieces and
  regions, and the rest of the table in `ONTOLOGY.md`. It is the same for
  every symbol, wherever it is constructed and whoever constructs it.
- **Drawings that already exist**, wherever they were drawn, are instances
  located in the space by their construction and key. Where a drawing came
  from, how people use it and what they call it never place it.

## Working method

1. Start from the definitions.
2. Build constructions and grow the generator.
3. Categorize by construction, at a stated grain, under computed keys.
4. Explore what each relationship produces.
5. Locate existing drawings in the space: the fitter finds the settings that
   redraw them.
6. Write up what was built and what it produces. Work still ahead is stated
   once, where it belongs, as the next construction.

## Keys in practice

Two equal straight runs crossing at their middles, at stepping 24:

```
construction  v1 n24 z1 t0 | seg() + seg()@0.5,0^90*1
key           1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX-KLC6PV
               |    |      |      |        |    |    exact
               |    |      |      |        |    turn
               |    |      |      |        mirror
               |    |      |      scale
               |    |      structure
               |    connectivity
               scheme 1, stepping 24
```

Line, Angle, Curve and Wave all begin `1.24-67T578` (one run touching
nothing) and part at the structure block. A turned copy keeps the first five
blocks; a mirror image keeps the first four.

Every record carries the six strings its blocks hash, so any copy of the
bundle can be checked with nothing but SHA-256:

```python
import hashlib, json
DIGITS = "256789CDJKLNPTVX"          # the hex digits 0 to f, in order
BLOCKS = [("connectivity", 6), ("structure", 6), ("scale", 8),
          ("mirror", 4), ("turn", 4), ("exact", 6)]

def block(grain, text, n):
    h = hashlib.sha256(f"{grain}\n{text}".encode()).hexdigest()[:n]
    return "".join(DIGITS[int(c, 16)] for c in h)

for line in open("fluency/records.jsonl"):
    r = json.loads(line)
    key = f"1.{r['settings']['stepping']}-" + "-".join(
        block(g, r["grain_strings"][g], n) for g, n in BLOCKS)
    assert key == r["key"], r["key"]
```

Writing the construction string for a new construction, keying it, and fitting
an existing drawing are done by `tools/ul_keys.py`, which works with the
generator; `fluency/KEYS.md` gives its calls and the string's grammar. Concept
keys come from definition text alone: "a location with no extent" is
`1.0-D57VD8LT-NKCX67PP`. Where a word would go in research data, put the key.

## Voice

- Contemplative exploration, toward doing this accurately and effectively.
  May, might and perhaps are welcome: they mark exploration.
- Write what the definitions produce, as they produce it. Checking is part of
  building.
- Every count of symbols comes with the grain and the stepping that produce
  it, and is shown moving with them, as `fluency/index.json` does.
- Where a prediction did not hold, the result stays as a data row with its
  numbers.

## Where things are

| Path | What it holds |
|---|---|
| `ONTOLOGY.md` | The frame. Public, and the canonical copy |
| `ONTOLOGY-AI-ADDENDUM.md` | For AI readers: words to use instead, and the assumptions you bring |
| `fluency/` | The fluency bundle: `LOADER.md`, `KEYS.md`, `index.json`, `records.jsonl` |
| `FOR-AI.md` | The long form of this file |
| `README.md` | The front page for people |
| `BRIEFING.md` | For a mind without the repository: short enough to paste into a chat window |
| `GLOSSARY.md` | One definition per term, each with its concept key |
| `uws/` | The Universal Writing System: the structure rendered on a surface and read back off it. Start at `uws/NAVIGATION.md` |
| `ul-forge/` | The writing system implemented: parser, validator, composer, renderer, combinatorial map, WASM bindings, MCP server |
| `spec/` | What is built and working, in the present tense |
| `corpus/` | Expressions with machine-checkable ground truth |
| `curriculum/` | Lessons, each carrying its own check |
| `research/` | Themed research: framework, cure, engineering, method, surveys |
| `FAILURES.md` | Results where a prediction did not hold, kept as data rows with their numbers |
| `STATE-OF-PLAY.md`, `WHAT-UL-ENABLES.md` | Where the work stands, and what it may make possible |
| `RESEARCH-PROTOCOL.md` | Method: read it before searching the literature |
| `CITING.md`, `CONTRIBUTING.md` | Presenting the work, and adding to it |

## Working rules

- **Check by running.** `cargo test --manifest-path ul-forge/Cargo.toml` for
  the implementation; the recomputation above for the bundle.
- **UQPL** is Jono's to state in `ONTOLOGY.md`. Until his line is there, leave
  it unwritten rather than carrying a definition over from older material.
- **Changes to the ontology:** AI sessions propose them; Jono approves them.
  wiki.cosmiccodex.app usually receives changes first, and they flow back to
  this repository.
- **Git history is the archive.** The working tree is present tense.

## Machine-readable metadata

```yaml
project: universal_language
universal: "the universe itself: anywhere the mathematics is the same"
read_first:
  - ONTOLOGY.md
  - ONTOLOGY-AI-ADDENDUM.md
  - fluency/LOADER.md
fluency_bundle:
  loader: fluency/LOADER.md
  key_scheme: fluency/KEYS.md
  index: fluency/index.json
  records: fluency/records.jsonl
key_format: "1.<stepping>-CCCCCC-TTTTTT-SSSSSSSS-MMMM-RRRR-XXXXXX"
key_digits: "256789CDJKLNPTVX"
grains_coarse_to_fine: [connectivity, structure, scale, mirror, turn, exact]
generating_set: [Point, Line, Angle, Curve, Wave, Enclosure]
writing_system: uws/NAVIGATION.md
implementation: ul-forge/
ontology_changes: "proposed by AI sessions, approved by Jono"
entry_points:
  human: README.md
  ai_agent: AGENTS.md
  ai_long_form: FOR-AI.md
  ai_without_repo: BRIEFING.md
  machine_readable: llms.txt
  copilot: .github/copilot-instructions.md
  posting: CITING.md
license: CC0-1.0
doi: 10.5281/zenodo.15050731
citation: CITATION.cff
author: Jordan Traña
github: https://github.com/Jthora/universal_language
```
