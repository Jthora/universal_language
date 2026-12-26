# ul-forge

Universal means the universe itself: Universal Language is the language that emerges naturally
anywhere the mathematics is the same. The Universal Writing System is that structure rendered on a
surface and read back off it. **ul-forge implements the writing system**: a Rust parser,
validator, composer and renderer for the UL-Script notation, with bindings and services around
them. This is the part of the work that runs, and its tests say what it does.

## Read first

Before writing anything about Universal Language with these tools, read, in this order:

1. [`../ONTOLOGY.md`](../ONTOLOGY.md): the frame.
2. [`../ONTOLOGY-AI-ADDENDUM.md`](../ONTOLOGY-AI-ADDENDUM.md): for AI readers. The words your
   training will reach for and what to use instead, and the assumptions you bring set beside the
   position taken here.
3. [`../fluency/LOADER.md`](../fluency/LOADER.md): the fluency bundle. The key scheme, and one
   record per key.

In that frame, six primitives (Point, Line, Angle, Curve, Wave, and Enclosure, whose ideal is the
Circle) are the generating set of symbol features. Every possible symbol is in the space by
construction, symbols are grouped by how they are constructed and identified by computed keys, and
meaning is what the relationships between the definitions produce. UL-Script and the GIR are one
written form of that structure.

## Crates

| Crate | Purpose |
|---|---|
| `ul-core` | Parser, validator, composer, renderer. The library everything else builds on. |
| `ul-cli` | Command-line interface |
| `ul-wasm` | WASM bindings (`wasm-bindgen`) |
| `ul-api` | HTTP API server (Actix-web) |
| `ul-game` | Game engine: scoring, templates, puzzles |
| `ul-mcp` | Model Context Protocol server |
| `ul-transceiver` | Agent-to-agent message protocol (`protocol/`) |
| `bindings/python` | PyO3 bindings |

The web editor (React + Vite) lives in `web/`.

## Build and test

```bash
cargo test --workspace      # all tests must pass
cargo clippy --workspace    # no warnings
wasm-pack build --target web crates/ul-wasm
```

## UL-Script and the generating set

UL-Script writes five of the six primitives as tokens, each with a Unicode and an ASCII spelling:

| Primitive | UL-Script | Construction |
|---|---|---|
| Point | `●` `*` | a point |
| Line | `→` `->`, `←` `<-` | a line whose two ends differ, one way round or the other |
| Line | `↔` `<->` | a line whose two ends do not differ |
| Angle | `∠60` `@60` | an angle, opening 60 degrees (any number) |
| Curve | `~` | a curve |
| Enclosure | `○` `/0` | the Circle, the enclosure's ideal |
| Enclosure | `△` `/3`, `□` `/4`, `⬠` `/5`, `⬡` `/6` | enclosures with three, four, five and six corners |
| Wave | carried as a mark in `crates/ul-core/src/placement.rs` | a UL-Script token for it is the next construction to add |

How two features stand: `{…}` places what the braces hold inside an enclosure, `|` sets two
features touching, `&` sets them crossing. `#` starts a comment. The grammar is
`crates/ul-core/src/parser/ul_script.pest`.

```bash
cargo build -p ul-cli
printf '/0{* -> /3} | /4' | ./target/debug/ul-cli parse | ./target/debug/ul-cli render -o out.svg
```

ASCII in, SVG out, with the source graph embedded in the SVG metadata so it round-trips.

## Use it as an MCP server

For an agent, the MCP server may be the most useful piece here. Its tools run over stdio; the
banner goes to stderr, so stdout stays clean JSON-RPC.

```bash
cargo build -p ul-mcp     # -> target/debug/ul-mcp
```

Register it (Claude Desktop / Claude Code `mcpServers` shape; adjust the path):

```json
{
  "mcpServers": {
    "ul-forge": {
      "command": "/absolute/path/to/ul-forge/target/debug/ul-mcp",
      "args": []
    }
  }
}
```

| tool | takes |
|---|---|
| `ul_parse` | `ul_script`; **returns `{"gir": …}`, not a bare GIR** |
| `ul_deparse` | `gir`; canonical UL-Script back out |
| `ul_validate` | `gir`; Σ_UL sort and structure constraints |
| `ul_render` | `gir`; SVG or TikZ |
| `ul_parse_and_render` | `ul_script`; both steps at once |
| `ul_compose` | `operation` + `operands`; arity-checked |
| `ul_analyze` | `gir`; which Σ_UL operations produced it |
| `ul_set_force` | `gir` + force (assert / query / direct / commit / express / declare) |
| `ul_infer_pragmatics` | `gir` |
| `ul_lexicon` | a search over the lexicon table in `crates/ul-core/src/lexicon.rs` |

**One shape to know:** `ul_parse` wraps its result in `{"gir": …}` while every other tool takes a
bare GIR, so unwrap that key before chaining the tools. The shape stays as it is so that existing
callers keep working.

**The lexicon** is a reference table, not a parseable vocabulary: most of its entries are not in
the grammar, and several that are parse to the same GIR as the bare primitive. Its words are
labels. In research data, a computed key stands where a word would go
([`../fluency/KEYS.md`](../fluency/KEYS.md)).

## Use it from JavaScript

`packages/core`, `packages/sdk`, `packages/transceiver` and `packages/web-components` are
publishable (`@ul-forge/*`, pre-1.0) but **are not published to npm**. Until they are, consume
them locally:

```bash
cd packages/core && npm install && npm run build && npm link
cd ../../your-project && npm link @ul-forge/core
```

The web editor is `web/`: `npm install && npm run dev`.

## The GIR contract

`schemas/gir.schema.json` is the published shape. `ul_gir` is **required**, and its value is the
constant `ul_core::types::gir::GIR_VERSION`, pre-1.0, the same whichever operation produced the
document: the parser and every composer operation write it. `crates/ul-core/tests/schema_agreement_tests.rs`
asserts both directions of agreement between the schema and the implementation: every key the
schema requires is emitted, every top-level key the code emits is declared, and the version is
uniform. `../FAILURES.md` F-038 keeps the measurements taken before these tests, as data.

Two more behaviours the tests hold:

- `ul-cli compose` checks each operation's operand count before reading its operands, as the MCP
  server does, and reports a wrong count as an error.
- `assert{…}` parses to sort `Assertion`, so negation, conjunction and disjunction are written
  from text.

## Reading the source

Counts of sorts and operations belong to this implementation, so read them where the
implementation defines them:

- `crates/ul-core/src/types/sort.rs`: the `Sort` enum, the type tags the parser and composer check
  (Entity, Relation, Modifier, Assertion). They are software types; what a symbol means is what its
  definitions and their relationships produce (`../ONTOLOGY.md`).
- `crates/ul-core/src/composer.rs`: the `Gir -> Gir` constructors.
- `crates/ul-core/src/validator.rs`: what the validator checks, which is **graph** well-formedness:
  duplicate IDs, dangling references, edge-endpoint compatibility. **Semantic** invariants in code
  are a next construction; `../GLOSSARY.md` sets the two apart.
- `schemas/gir.schema.json`: the IR schema.

For sameness between two symbols at a stated grain, compare their computed keys
([`../fluency/KEYS.md`](../fluency/KEYS.md)): two symbols share a category at a grain exactly when
their keys share that prefix.

## Next constructions

- `composer.rs::negate` marks negation with a self-loop edge, so double negation is not
  structurally the identity, and no equivalence procedure yet evaluates the semantic reading.
  The catalog entry is `1.0-76CNTKD2-6PV52588` in `../catalog.yaml`.
- `Sort::Modifier` carries no discriminant, so distinct function shapes type-check identically.
- The IR is cyclic by design, which places general normalization where it is undecidable. The
  normalizing core is an acyclic term graph, the setting chosen at `1.0-25TDTKPP-2N589TCJ` in
  `../catalog.yaml`, and two other results rest on that choice.
