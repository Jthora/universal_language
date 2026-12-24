# Copilot instructions: Universal Language

Universal means the universe itself. Not planet-wide, not shared by every
human culture: the universe. Universal Language is the language that emerges
naturally anywhere the mathematics is the same.

## Read first

Before writing or changing anything about Universal Language (UL), the
Universal Writing System (UWS), UQPL or the Cosmic Codex, read these in full
and work inside them:

1. `ONTOLOGY.md`: the frame. Where anything else in this repository differs
   from it, the ontology leads and the content is rebuilt to match.
2. `ONTOLOGY-AI-ADDENDUM.md`: the words your training will reach for and what
   to use instead, and the assumptions you bring set beside the position
   taken here.
3. `fluency/LOADER.md`: the fluency bundle (`KEYS.md`, `index.json`,
   `records.jsonl`): the key scheme, and one record per key.

`AGENTS.md` maps the repository.

## The frame

- The six primitives (Point, Line, Angle, Curve, Wave, and Enclosure, whose
  ideal is the Circle) are the generating set of symbol features. Every
  feature is itself a symbol. Six is the size of the generating set and never
  a limit on the space.
- Every possible symbol is in the space by construction. A symbol the
  generator does not build yet is the next construction to add.
- Symbols are grouped by how they are constructed, at a stated grain, and
  identified by computed keys. Where a drawing came from, how people use it
  and what they call it never place it. Where a word would go in research
  data, put the key.
- Meaning is what the relationships between the definitions produce.
- Every count of symbols comes with the grain and the stepping that produce
  it.

## Writing

- Voice: contemplative exploration toward doing this accurately and
  effectively. May, might and perhaps are welcome.
- Write what the definitions produce, as they produce it. Checking is part of
  building. Where a prediction did not hold, the result stays as a data row
  with its numbers.
- The legacy grading vocabulary is no longer used here, and the addendum lists
  its words. Do not use it, rebuild it, or route anyone to it.
- UQPL is the line in `ONTOLOGY.md`: the structure run as computation. Its
  finer points are worked out on wiki.cosmiccodex.app before they come back here.
- AI sessions propose changes to `ONTOLOGY.md`; Jono approves them.

## Code

- `ul-forge/` is the writing system implemented in Rust (parser, validator,
  composer, renderer, combinatorial map, WASM bindings, MCP server). Run
  `cargo test --manifest-path ul-forge/Cargo.toml` after changing it.
- A key is computed from a construction, never typed or chosen. Each block is
  the first hex digits of `SHA-256("<grain>\n<grain string>")`, written in the
  digits `256789CDJKLNPTVX`; `fluency/KEYS.md` has the scheme.
