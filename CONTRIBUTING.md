# Contributing — Universal Language

## Where the work is

**Read `ONTOLOGY.md` first.** It is the frame for everything here. Universal means the universe
itself: anywhere the mathematics is the same. Six primitives (Point, Line, Angle, Curve, Wave and
Enclosure, whose ideal is the Circle) are the generating set of symbol features; every possible
symbol is in the space by construction; symbols are grouped by how they are constructed and
identified by computed keys; meaning is what the relationships between the definitions produce.
Where existing content differs from the ontology, the content is rebuilt to match. Superseded
material is deleted rather than archived in-repo; git history is the archive.

**Before contributing research, read `RESEARCH-PROTOCOL.md`.** It is short, and it documents the
specific way research goes astray here: impossibility results carry scope conditions that get
dropped in transmission, and the check that catches this is mechanical rather than a matter of
judgment.

**A finding** (a key that does not recompute, a count at a stated grain and stepping, a recipe, a
drawing placed in the space, a suggestion for the rulebook) goes in a GitHub issue opened from the
**Finding** form, one finding to an issue. Each is rerun from its construction string, key or data
row before it is credited, as `puzzles/REPORTING.md` describes. A fault in the tools that should not
be shown in public goes through private vulnerability reporting, as `SECURITY.md` says.

**Before contributing anything, read `PRIMER.md` and `GLOSSARY.md`.** The register, `catalog.yaml`,
holds each substantive entry under its computed key, with how it was worked and where it holds.

### Highest-value contributions right now

| Kind | Why it is valuable |
|---|---|
| **Proofs** | Several open questions have mathematical objects and are provable rather than empirical. See `research/framework/provable-geometry.md` and `research/engineering/obstructions.md`. |
| **Obstruction theorems** | "What theorem says this is impossible?" is a required question here and has been under-asked. Scope conditions matter as much as the result. |
| **Implementation** | `ul-forge/` is a working Rust workspace. Code is checkable in a way prose is not. |
| **Results whichever way they come out** | A result where a prediction did not hold is a full contribution, reported with its numbers as it came out and left as it is rather than revised until it passes. |

### On experiments

The D2 experiment series and its infrastructure are no longer in the tree. Its score reached 100%
across nine rounds, each following a change to the theory and a re-score, so the score measured the
patching rather than the theory (`FAILURES.md`). A new evaluation preregisters its criteria and
analysis before it runs. `FAILURES.md` keeps every result as it came out for the same reason: a
recorded result is data, and a repaired one carries nothing.

---

## Two rules that are enforced, not requested

**Run the checkers before you commit.** There is no CI in this repository, by decision
(`FAILURES.md` F-036: four workflows existed and none ever executed, so they published a signal
that carried nothing). Enforcement is reader-run:

```bash
ruby tools/check.rb --strict                            # every checker
cargo test --manifest-path ul-forge/Cargo.toml          # the Rust suite
ln -sf ../../tools/pre-commit .git/hooks/pre-commit     # optional: run both automatically
```

**Every count comes from what produces it.** Entry totals, failure-log length, checker count,
corpus and register sizes, orbits derived: each one is in flux, so documents do not hand-type them
(`catalog.yaml#1.0-LX8C6X5C-5T897X98`, owner ruling 2026-10-28), and a count of symbols always carries
the grain and the stepping that produce it (`ONTOLOGY.md` § Categories):

- `ruby tools/stats.rb` prints every count, live. Point readers to it instead of quoting a figure.
- `ruby tools/check-counts.rb` stops on a count written into a live document, hand-typed or
  generated alike.
- The test count comes from `cargo test`; a static scan undercounts, because doc-tests and
  generated cases are invisible to it.

If you need a number the generator does not produce, add it to `tools/stats.rb` rather than typing
it into a document.

## Code of Conduct

Rigour here means exact definitions (`ONTOLOGY.md`), applied in both directions. Stating more than
the construction produces and closing a line of work early are both motivated reasoning, and this
repository records instances of each.

Write what the definitions produce, and name the file that produces it: a substantive result goes
into `catalog.yaml` with how it was worked and where it holds. Contemplative exploration is the voice; *may*,
*might* and *perhaps* are welcome where the work is still exploring.

---

## Contributing to UL Forge (Rust)

The Forge is an 8-crate Rust workspace in `ul-forge/`.

### Prerequisites

- Rust 1.70+ (`rustup update stable`)
- `wasm-pack` for WASM builds (`cargo install wasm-pack`)

### Structure

| Crate | Purpose |
|-------|---------|
| `ul-core` | Parser, validator, renderer, composer constructors + modal/performative/pragmatic |
| `ul-cli` | Command-line interface (8 subcommands) |
| `ul-wasm` | WASM bindings (wasm-bindgen exports) |
| `ul-api` | HTTP API server (Actix-web, 9 routes + websocket) |
| `ul-game` | Game engine: scoring, templates, puzzles |
| `ul-mcp` | Model Context Protocol server (10 tools) |
| `ul-transceiver` | Agent-to-agent message protocol |
| `bindings/python` | PyO3 bindings (8 functions) |

### Running Tests

```bash
cd ul-forge
cargo test --workspace        # all must pass
cargo clippy --workspace      # No warnings allowed
```

### Code Style

- Follow standard `rustfmt` formatting
- Prefer `Result<T, UlError>` over panics
- Public API functions need doc comments
- Match arms for `Operation`/`Sort` enums must be exhaustive

---

## Contributing to Web Editor (TypeScript)

The web editor is in `ul-forge/web/`: a React + Vite + Zustand app.

### Prerequisites

- Node.js 18+
- WASM module built (`cd ul-forge && wasm-pack build --target web crates/ul-wasm`)

### Development

```bash
cd ul-forge/web
npm install
npm run dev         # Starts dev server at localhost:5173
npm test            # Run test suite
```

### Components

| Component | Purpose |
|-----------|---------|
| `App.tsx` | Three-pane layout (palette + editor/canvas + preview) |
| `ScriptEditor.tsx` | UL-Script text editor |
| `VisualCanvas.tsx` | Visual symbol-composition canvas |
| `SvgPreview.tsx` | Live SVG preview panel |
| `TemplatePalette.tsx` | 42 canonical templates + modal/force/pragmatic extensions |
| `StatusBar.tsx` | Parse state, force picker (φ), pragmatic inference |
| `ExportButtons.tsx` | SVG/TikZ/GIR export |

---

## Contributing to Python Bindings

The Python bindings are in `ul-forge/bindings/python/` using PyO3 + maturin.

### Prerequisites

- Python 3.10+
- `maturin` (`pip install maturin`)

### Building

```bash
cd ul-forge/bindings/python
maturin develop    # Build + install in current venv
```

### Available Functions

`parse`, `validate`, `render`, `deparse`, `compose_bind`, `set_force`, `infer_pragmatics`, `analyze_structure`

---

## Contributing to UL Core (Documentation)

UL Core documentation is in `uws/`: the 5 siblings + writing system.

### Style Guide

- Cross-references use relative paths: `see [Symbology](uws/symbology/symbol-map.md)`
- Composition expressions use backtick code: `` `predicate(e₁, r, e₂) → a` ``
- ASCII art diagrams for visual representations
- **Point at the source for counts.** Counts of sorts and operations are facts about the code:
  point at `ul-forge/crates/ul-core/src/` rather than restating a number. A count of symbols carries
  its grain and its stepping.

### Documents to Know

- `ONTOLOGY.md`: the frame (repository root)
- `formal-foundations.md`: source of truth for all algebraic definitions
- `NAVIGATION.md`: cross-document navigation guide
- `SYNTHESIS.md`: system overview and expansion paths
