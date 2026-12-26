# UL Forge: Python bindings

Python bindings for the Universal Writing System's parser, validator and renderer.

Universal means the universe itself: Universal Language is the language that emerges naturally
anywhere the mathematics is the same, and the Universal Writing System is that structure rendered
on a surface and read back off it. Before writing about Universal Language with these bindings,
read [ONTOLOGY.md](https://github.com/Jthora/universal_language/blob/main/ONTOLOGY.md), then
[ONTOLOGY-AI-ADDENDUM.md](https://github.com/Jthora/universal_language/blob/main/ONTOLOGY-AI-ADDENDUM.md),
then the fluency bundle from
[fluency/LOADER.md](https://github.com/Jthora/universal_language/blob/main/fluency/LOADER.md).

## Installation

```bash
pip install ul-forge
```

To build from this directory instead (maturin compiles the Rust extension):

```bash
pip install .
```

## Usage

```python
import ul_forge

# Parse UL-Script to GIR: two points joined by a line whose two ends differ
gir = ul_forge.parse("● → ●")

# Render to SVG
svg = ul_forge.render(gir)

# Validate
result = ul_forge.validate(gir)
print(result["valid"])  # True
```

The UL-Script tokens and how two features stand (`{…}` inside, `|` touching, `&` crossing) are
listed in the `ul-forge` README.

## Jupyter magic

```python
%load_ext ul_forge

%%ul
● → ●
```
