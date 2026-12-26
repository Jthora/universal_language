# @ul-forge/core

**Parse, validate, render and compose the Universal Writing System.**

Universal means the universe itself: Universal Language is the language that emerges naturally
anywhere the mathematics is the same. The Universal Writing System is that structure rendered on a
surface and read back off it, and this package works with its UL-Script form. WASM-powered, zero
native dependencies. Works in Node.js 18+ and modern browsers.

## Read first

1. [ONTOLOGY.md](https://github.com/Jthora/universal_language/blob/main/ONTOLOGY.md): the frame.
2. [ONTOLOGY-AI-ADDENDUM.md](https://github.com/Jthora/universal_language/blob/main/ONTOLOGY-AI-ADDENDUM.md):
   for AI readers. The words your training will reach for and what to use instead, and the
   assumptions you bring set beside the position taken here.
3. [fluency/LOADER.md](https://github.com/Jthora/universal_language/blob/main/fluency/LOADER.md):
   the fluency bundle. How a construction becomes a computed key, and one record per key.

In that frame, six primitives (Point, Line, Angle, Curve, Wave, and Enclosure, whose ideal is the
Circle) are the generating set of symbol features; every possible symbol is in the space by
construction; symbols are grouped by how they are constructed and identified by computed keys;
and meaning is what the relationships between the definitions produce.

## Quick start

```typescript
import { initialize, parse, render, validate } from '@ul-forge/core';

// Initialize WASM (call once)
await initialize();

// Parse UL-Script to GIR (Graph Intermediate Representation)
// UL-Script spells constructions with geometric tokens: ● (point), → (line), ∠ (angle), ~ (curve), □ (enclosure)
const gir = parse('●');            // a point
const gir2 = parse('● → ●');       // two points joined by a line whose two ends differ
const gir3 = parse('□{ ● → ● }');  // the same, inside an enclosure with four corners

// Validate against the Σ_UL constraints
const result = validate(gir2);
console.log(result.valid); // true

// Render to SVG
const svg = render(gir2, 200, 200);
```

### UL-Script tokens

| Token | ASCII | Construction | Parser sort |
|--------|-------|---------|------|
| `●` | `*` | a point | Entity |
| `→` | `->` | a line whose two ends differ | Relation |
| `←` | `<-` | the same, the other way round | Relation |
| `↔` | `<->` | a line whose two ends do not differ | Relation |
| `∠60` | `@60` | an angle, opening 60 degrees | Modifier |
| `~` | `~` | a curve | Relation |
| `○` | `/0` | the Circle, the enclosure's ideal | Entity |
| `△` | `/3` | an enclosure with three corners | Entity |
| `□` | `/4` | an enclosure with four corners | Entity |
| `⬠` | `/5` | an enclosure with five corners | Entity |
| `⬡` | `/6` | an enclosure with six corners | Entity |

How two features stand: `{…}` inside, `|` touching, `&` crossing. The parser sort is the type tag
the implementation checks (`Sort` in `ul-core`); what a symbol means is what its definitions and
their relationships produce. The Wave, the sixth primitive, is carried as a mark in `ul-core`'s
placement module; a UL-Script token for it is the next construction to add.

## What this package contains

| Component | Description |
|-----------|-------------|
| **Typed functions** | The pipeline (parse → validate → render → deparse → compose), with layout, teaching and lexicon functions |
| **WASM binary** | Compiled from Rust (`ul-core` + `ul-game`), about 600 KB |
| **GIR JSON Schema** | Machine-readable schema at `@ul-forge/core/schemas/gir` |
| **Type definitions** | TypeScript types for the GIR, layout geometry, evaluation, teaching and lexicon |

## API overview

### Core pipeline
- `parse(script)`: UL-Script → GIR
- `validate(gir)`: check the Σ_UL constraints, in layers (schema, sort, invariant, geometry)
- `render(gir, w, h)`: GIR → SVG string
- `renderPreview(gir)`: GIR → 64×64 SVG preview
- `deparse(gir)`: GIR → canonical UL-Script
- `parseAndRender(script)`: UL-Script → SVG (shortcut)
- `parseValidateRender(script)`: the full pipeline, with validation

### Algebraic composer (Σ_UL operations)
- `applyOperation(op, operands)`: apply a Σ_UL operation (the operations are the constructors in `ul-core`'s `composer.rs`)
- `composeGir(a, b, op)`: binary-operation shortcut
- `detectOperations(gir)`: the operations a GIR expresses

### Analysis
- `analyzeStructure(gir)`: node and edge counts, symmetry group, part of speech, complexity
- `compareGir(a, b, level)`: a weighted similarity score at one level of the Erlangen hierarchy
  (Euclidean, Similarity, Affine, Projective, Topological). For exact sameness at a stated grain,
  compare computed keys: two symbols share a category at a grain exactly when their keys share
  that prefix ([KEYS.md](https://github.com/Jthora/universal_language/blob/main/fluency/KEYS.md))
- `layout(gir, w, h)`: raw positioned geometry (for game engines, not SVG)

### Teaching and game
- `createContext(config)`: create an evaluation context
- `evaluate(ctx, gir)`: score against composition rules
- `scoreComposition(ctx, gir, target)`: score against a puzzle target
- `getHints(attempt, target)`: contextual learning hints
- `getNextPuzzle(proficiency)`: adaptive difficulty

### Lexicon
- `queryLexicon(query)`: search the lexicon table compiled into `ul-core`
- `lookupLexiconEntry(name)`: exact lookup

The lexicon's words are labels. In research data a computed key stands where a word would go.

## For AI agents

This package is built for autonomous use by AI agents:

```yaml
# Machine-readable summary
package: "@ul-forge/core"
universal: "the universe itself: anywhere the mathematics is the same"
read_first:
  - https://github.com/Jthora/universal_language/blob/main/ONTOLOGY.md
  - https://github.com/Jthora/universal_language/blob/main/ONTOLOGY-AI-ADDENDUM.md
  - https://github.com/Jthora/universal_language/blob/main/fluency/LOADER.md
generating_set: [Point, Line, Angle, Curve, Wave, Enclosure]
ul_script_tokens: [point, line, angle, curve, enclosure]
next_construction: a UL-Script token for the Wave
parser_sorts: [Entity, Relation, Modifier, Assertion]   # type tags, ul-core src/types/sort.rs
operations: ul-core src/composer.rs
gir_schema: "@ul-forge/core/schemas/gir"
keys: https://github.com/Jthora/universal_language/blob/main/fluency/KEYS.md
```

See [AGENTS.md](https://github.com/Jthora/universal_language/blob/main/AGENTS.md) for the route
through the repository.

## License

CC0-1.0, public domain.
