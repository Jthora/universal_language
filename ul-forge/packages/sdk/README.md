# @ul-forge/sdk

TypeScript type definitions and utilities for the Universal Writing System's WASM module.

Universal means the universe itself: Universal Language is the language that emerges naturally
anywhere the mathematics is the same, and the Universal Writing System is that structure rendered
on a surface and read back off it. Before writing about Universal Language with this package, read
[ONTOLOGY.md](https://github.com/Jthora/universal_language/blob/main/ONTOLOGY.md), then
[ONTOLOGY-AI-ADDENDUM.md](https://github.com/Jthora/universal_language/blob/main/ONTOLOGY-AI-ADDENDUM.md),
then the fluency bundle from
[fluency/LOADER.md](https://github.com/Jthora/universal_language/blob/main/fluency/LOADER.md).

## What's included

- **`types.ts`**: typed interfaces for the WASM module's functions (GIR, layout geometry, game
  evaluation, teaching system, lexicon)
- **`cache.ts`**: the `ResultCache` class and `girHash()`, for caching in a game loop

`girHash()` is a cache key for a GIR document, built from its root id and its node and edge
counts. A symbol's computed key, which places it in the space by its construction, is a different
thing: it is hashed from the construction string at each grain of sameness
([KEYS.md](https://github.com/Jthora/universal_language/blob/main/fluency/KEYS.md)).

## Usage

```typescript
import type { Gir, PositionedGlyph, EvaluationResult } from "@ul-forge/sdk";
import { ResultCache, girHash } from "@ul-forge/sdk/cache";
```

## For game engines (Phaser, PixiJS, etc.)

The `PositionedGlyph` type gives raw coordinates and shapes instead of SVG strings:

```typescript
import type { PositionedGlyph, PositionedElement } from "@ul-forge/sdk";

// layout() returns PositionedGlyph with elements[] and connections[]
// Each element has { node_id, x, y, shape } ready for game sprites
```

## Peer dependency

Requires `ul-wasm` (the compiled WASM package from `wasm-pack build crates/ul-game`).
