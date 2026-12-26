# @ul-forge/components

**Web components that draw the Universal Writing System in any HTML page.**

Universal means the universe itself: Universal Language is the language that emerges naturally
anywhere the mathematics is the same, and the Universal Writing System is that structure rendered
on a surface and read back off it. Before writing about Universal Language with these components,
read [ONTOLOGY.md](https://github.com/Jthora/universal_language/blob/main/ONTOLOGY.md), then
[ONTOLOGY-AI-ADDENDUM.md](https://github.com/Jthora/universal_language/blob/main/ONTOLOGY-AI-ADDENDUM.md),
then the fluency bundle from
[fluency/LOADER.md](https://github.com/Jthora/universal_language/blob/main/fluency/LOADER.md).

No build system in your page, no React: just a `<script>` tag.

## Usage

```html
<script src="https://cdn.jsdelivr.net/npm/@ul-forge/components/dist/ul-components.iife.js"></script>

<!-- A symbol: two points joined by a line whose two ends differ -->
<ul-symbol script="● → ●" width="200" height="200"></ul-symbol>

<!-- Interactive editor -->
<ul-composer width="400" height="300"></ul-composer>

<!-- Searchable lexicon table -->
<ul-dictionary columns="3"></ul-dictionary>
```

The jsDelivr address serves the file once `@ul-forge/components` is on npm. Until then, build it
here (`npm install && npm run build`) and point the tag at `dist/ul-components.iife.js`.

### UL-Script tokens

UL-Script spells constructions with geometric tokens:

| Token | ASCII | Construction |
|--------|-------|---------|
| `●` | `*` | a point |
| `→` | `->` | a line whose two ends differ |
| `∠60` | `@60` | an angle, opening 60 degrees |
| `~` | `~` | a curve |
| `□` | `/4` | an enclosure with four corners |

`{…}` places what the braces hold inside an enclosure; `|` sets two features touching and `&`
sets them crossing. The full set of tokens is in the `ul-forge` README.

## Components

### `<ul-symbol>`

Draws a symbol from UL-Script text.

| Attribute | Default | Description |
|-----------|---------|-------------|
| `script` | `""` | UL-Script to parse and render |
| `width` | `200` | SVG width in pixels |
| `height` | `200` | SVG height in pixels |

### `<ul-composer>`

Interactive editor with a primitive palette, live preview, validation and SVG export.

| Attribute | Default | Description |
|-----------|---------|-------------|
| `width` | `400` | Preview width |
| `height` | `300` | Preview height |
| `value` | `""` | Initial UL-Script |

Fires a `ul-change` event on input: `{ detail: { script, gir, valid } }`

### `<ul-dictionary>`

A searchable browser over the lexicon table compiled into `ul-core`. Its words are labels; in
research data a computed key stands where a word would go.

| Attribute | Default | Description |
|-----------|---------|-------------|
| `columns` | `3` | Grid columns |
| `query` | `""` | Initial search query |

## License

CC0-1.0, public domain.
