# Loading Universal Language fluency

This bundle lets any AI agent work in Universal Language (UL) by
construction: every possible symbol is in the space, grouped by how it is
constructed, identified by a computed key, with meaning emerging from the
relationships between the definitions. Load it before writing anything about
UL, the Universal Writing System, UQPL, Universal Symbology or the Cosmic
Codex.

## Load in this order

1. **`ONTOLOGY.md`**: the frame. Universal means the universe itself:
   anywhere the mathematics is the same. Read all of it.
2. **`ONTOLOGY-AI-ADDENDUM.md`**: the words your training will reach for and
   what to use instead, and the assumptions you bring with the position
   taken here. Read all of it.
3. **`KEYS.md`**: how a construction is written as a string, how the string
   is hashed into a key at each grain of sameness, and how a key's prefix is
   its category path.
4. **`index.json`**: the scheme in brief; the six primitives with their
   definitions, keys and categories; concept keys for the ontology's core
   definitions; the categories at each grain with their members; the
   counts by grain and stepping; and how often each block's digits coincide
   at each stepping.
5. **`records.jsonl`**: one record per key, sorted by key, so the members of a
   category sit together. Read the records you need through `index.json`'s
   categories, or stream the whole file.

Once 1 to 3 are read, you are fluent enough to write. Steps 4 and 5 are where
the symbols are.

## From a directory

In the universal_language repository the bundle is `fluency/`, and the two
ontology documents sit at the repository root. Read, in order,
`ONTOLOGY.md`, `ONTOLOGY-AI-ADDENDUM.md`, `fluency/KEYS.md`,
`fluency/index.json` and `fluency/records.jsonl`. `fluency/index.json`
carries the SHA-256 of every other file of the bundle, the two ontology
documents at the root included, so the copy can be checked against it.
`fluency/ul_keys.py` is the portable keyer (Python 3.8 or later with
numpy), and `python3 verify/keys/check.py` recomputes every record's key
with it and with SHA-256 alone.

The bundle is built in the ul_agent repository: `python3 fluency/build.py`
writes `build/ul-fluency/` from `fluency/` (this loader and `KEYS.md`), the
two ontology documents and the generator's data, and
`python3 fluency/build.py --check build/ul-fluency` checks a built bundle.

## From a URL

Wherever the bundle is served, with base address `B`, fetch in order:

```
B/LOADER.md
B/ONTOLOGY.md
B/ONTOLOGY-AI-ADDENDUM.md
B/KEYS.md
B/index.json
B/records.jsonl
```

`index.json` carries the SHA-256 of every other file, so a copy can be
checked against it.

## From a prompt

When an agent cannot fetch files, paste this, followed by the files in the
same order:

```
You are working in Universal Language (UL). The documents below are the
frame for this work: ONTOLOGY.md, then ONTOLOGY-AI-ADDENDUM.md, then KEYS.md,
then index.json and the records. Read them in that order before writing.
Universal means the universe itself: anywhere the mathematics is the same.
Every possible symbol is in the space by construction. Symbols are grouped by
how they are constructed and identified by computed keys, never by where a
drawing came from, how people use it or what they call it. Meaning is what the
relationships between the definitions produce. Write as contemplative
exploration toward doing this accurately; may, might and perhaps are welcome.
State every count with the grain and stepping that produce it.
```

If the records are too long to paste, `index.json` alone carries the
primitives, the concept keys and every category with its member keys.

## Reading a record

The plus, two equal straight runs crossing at their middles, at stepping 24:

```json
{
 "key": "1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX-KLC6PV",
 "construction": "v1 n24 z1 t0 | seg() + seg()@0.5,0^90*1",
 "category_path": [
  {"grain": "connectivity", "prefix": "1.24-2JN9PX"},
  {"grain": "structure", "prefix": "1.24-2JN9PX-DXLXP7"},
  {"grain": "scale", "prefix": "1.24-2JN9PX-DXLXP7-8DJ7NKX2"},
  {"grain": "mirror", "prefix": "1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2"},
  {"grain": "turn", "prefix": "1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX"},
  {"grain": "exact", "prefix": "1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX-KLC6PV"}
 ],
 "grain_strings": {
  "exact": "v1 n24 z1 t0 | seg() + seg()@0.5,0^90*1",
  "turn": "v1 n24 z1 | seg() + seg()@0.5,0^90*1",
  "mirror": "v1 n24 z1 | seg() + seg()@0.5,0^90*1",
  "scale": "v1 n24 | seg() + seg()@0.5,0^90*1",
  "structure": "v1 n24 | seg, seg : 0.1=x1",
  "connectivity": "v1 n24 | run, run : 0.1=1"
 },
 "reached_by": [
  {"reached_by": "generator", "generator": "tools/symbol_combinations.py", "operation": "cross", "operands": ["1.24-67T578-V7P5JP-TX9TKDJN-C2XL-69JP-LTNDJL", "1.24-67T578-V7P5JP-TX9TKDJN-C2XL-69JP-LTNDJL"]},
  {"reached_by": "fitted drawing", "sheet": "reference/universal-symbology/UniversalSymbologyImages/UniversalSymbology-SymbolFolds.png", "box": [384, 250, 63, 63], "fit": {"miss": 0.0005, "redrawn": true, "fitter": "tools/symbol_dials.py", "miss_by_stepping": {"6": 0.0022, "12": 0.0022, "24": 0.0022, "48": 0.0014, "96": 0.0006}}, "chosen_settings": {"pen_over_size": 0.13, "ends": "square", "up": "the sheet's up", "size_px": 63}},
  {"reached_by": "fitted drawing", "sheet": "reference/universal-symbology/UniversalSymbologyImages/UniversalSymbology-CrossSet.png", "box": [357, 381, 63, 63], "fit": {"miss": 0.0005, "redrawn": true, "fitter": "tools/symbol_dials.py", "miss_by_stepping": {"6": 0.0022, "12": 0.0022, "24": 0.0022, "48": 0.0014, "96": 0.0006}}, "chosen_settings": {"pen_over_size": 0.13, "ends": "square", "up": "the sheet's up", "size_px": 63}},
  {"reached_by": "fitted drawing", "sheet": "reference/universal-symbology/UniversalSymbologyImages/UniversalSymbology-PointShapeLineWaveAngleCurve.png", "box": [963, 145, 63, 63], "fit": {"miss": 0.0005, "redrawn": true, "fitter": "tools/symbol_dials.py", "miss_by_stepping": {"6": 0.0022, "12": 0.0022, "24": 0.0022, "48": 0.0014, "96": 0.0006}}, "chosen_settings": {"pen_over_size": 0.13, "ends": "square", "up": "the sheet's up", "size_px": 63}},
  {"reached_by": "fitted drawing", "sheet": "reference/cosmic-cypher/CosmicCypher_Mk3_2024-10.png", "box": [4890, 842, 118, 118], "fit": {"miss": 0.0012, "redrawn": true, "fitter": "tools/symbol_dials.py", "miss_by_stepping": {"6": 0.0012, "12": 0.0012, "24": 0.0012, "48": 0.0012, "96": 0.0012}}, "chosen_settings": {"pen_over_size": 0.081, "ends": "round", "up": "the sheet's up", "size_px": 118}},
  {"reached_by": "fitted drawing", "sheet": "reference/cosmic-cypher/CosmicCypher_Mk3_2024-10.png", "box": [3670, 4425, 53, 53], "fit": {"miss": 0.0006, "redrawn": true, "fitter": "tools/symbol_dials.py", "miss_by_stepping": {"6": 0.0012, "12": 0.0012, "24": 0.0012, "48": 0.0011, "96": 0.0006}}, "chosen_settings": {"pen_over_size": 0.136, "ends": "round", "up": "the sheet's up", "size_px": 53}}
 ],
 "settings": {
  "stepping": 24,
  "ratio_step": "0.0417",
  "angle_step_degrees": "3.75",
  "size": 1.0,
  "turn": 0.0,
  "features": [{"role": "host", "kind": "seg", "settings": {}}, {"role": "placed", "kind": "seg", "settings": {}, "placement": {"along": 0.5, "across": 0.0, "turn": 90.0, "size": 1.0}}]
 },
 "standings": [
  {"features": [0, 1], "stand": ["crossing"], "code": "x1"}
 ],
 "produces": {"closed": false, "regions": 0, "pieces": 1, "ends": 4, "corners": 0, "crossings": 1, "lobes": 0, "turn_order": 4, "mirror_axes": 4, "ends_differ": false, "handedness": false, "distinct_turns": 24, "sizes_against_host": [1.0], "tolerance": 0.041667},
 "rendering": {"svg": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 139 139\" width=\"96\" height=\"96\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"13\" stroke-linecap=\"square\" stroke-linejoin=\"miter\"><polyline points=\"19.5,69.5 119.5,69.5\"/><polyline points=\"69.5,119.5 69.5,19.5\"/></g></svg>", "drawn_from": "the construction string, through tools/symbol_dials.py paths", "pen_over_size": 0.13, "ends": "square"},
 "relationships": {
  "categories": [{"grain": "connectivity", "prefix": "1.24-2JN9PX", "records_sharing": 85}, {"grain": "structure", "prefix": "1.24-2JN9PX-DXLXP7", "records_sharing": 20}, {"grain": "scale", "prefix": "1.24-2JN9PX-DXLXP7-8DJ7NKX2", "records_sharing": 1}, {"grain": "mirror", "prefix": "1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2", "records_sharing": 1}, {"grain": "turn", "prefix": "1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX", "records_sharing": 1}, {"grain": "exact", "prefix": "1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX-KLC6PV", "records_sharing": 0}],
  "links": [{"relation": "turned copy", "grain": "turn", "records": 1, "keys": ["1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX-PPC82T"]}, {"relation": "same structure, other settings", "grain": "structure", "records": 19, "keys": ["1.24-2JN9PX-DXLXP7-9KDNTNV7-CPJJ-NTP2-P96NJX", "1.24-2JN9PX-DXLXP7-CV7C9229-VPKD-C7X2-TCK9T7", "1.24-2JN9PX-DXLXP7-JC9XK5NT-LTPL-9K8J-VNL28V", "1.24-2JN9PX-DXLXP7-K27VD95L-7N2V-67NK-N8VTN2", "1.24-2JN9PX-DXLXP7-K27VD95L-7N2V-NNTJ-D2256L", "1.24-2JN9PX-DXLXP7-N2889JJ8-9DT6-PNK5-X55N57", "1.24-2JN9PX-DXLXP7-N5JN2K87-8LDK-C9XP-8TKDP2", "1.24-2JN9PX-DXLXP7-NNNPC8TP-PCPN-5DDC-PTD5PC", "1.24-2JN9PX-DXLXP7-NNNPC8TP-PCPN-5TJJ-KD66XP", "1.24-2JN9PX-DXLXP7-NVL5X876-CVCN-6C2X-C59CTL", "1.24-2JN9PX-DXLXP7-PKX9VKPC-D99T-XNN5-6KV6JL", "1.24-2JN9PX-DXLXP7-PKX9VKPC-D99T-XNN5-6XTLND"]}, {"relation": "built from", "operation": "cross", "keys": ["1.24-67T578-V7P5JP-TX9TKDJN-C2XL-69JP-LTNDJL", "1.24-67T578-V7P5JP-TX9TKDJN-C2XL-69JP-LTNDJL"]}]
 }
}
```

What it says:

- **Construction:** a straight run, and a second one crossing it halfway
  along, a quarter turn round, the same length. The string rebuilds the
  symbol exactly, at stepping 24.
- **Reached by:** the combination generator crossing a Line with a Line (both
  operands are the Line's key), and five drawings on the sheets, each located
  by its sheet file and box, with how far the fit lies from the ink unstepped
  and at each stepping. Each drawing's chosen settings (pen width against its
  size, square or round ends, the sheet's up) are kept apart from the
  construction.
- **Standings:** the two runs cross once.
- **Produces:** one piece, four free ends, one crossing, no enclosed region;
  a quarter turn and four mirrors leave it unchanged, so it has no handedness,
  its ends do not differ, and at 3.75 degrees a step there are 24 distinct
  turned copies of it (orientation).
- **Relationships:** 85 other records at this stepping share its connectivity
  (two runs in contact) and 20 its structure (two runs crossing once); one
  turned copy of it is in the bundle (the same cross set diagonally).

## Working in UL with the bundle

- **Where a word would go in research data, put the key.** A category is its
  key prefix at a stated grain. Names written beside drawings belong to the
  lore and stay out of the data.
- **To key a new construction:** `python3 fluency/ul_keys.py key '<parts>'`,
  or `string '<construction string>'` for a written one, which is read back
  to its canonical form first, so any way of writing it gives one key.
  `check '<key or prefix>' '<construction>'` compares block by block. In the
  ul_agent repository, `python3 tools/ul_keys.py record` gives the full
  record, with what the construction produces and its drawing.
- **To place an existing drawing:** in the ul_agent repository,
  `python3 tools/ul_keys.py place IMAGE X Y
  W H '<parts>'` fits it with the generator's dials and keys the construction
  that redraws it. A drawing no setting redraws marks the next construction
  to add.
- **To key a concept or register entry:**
  `python3 fluency/ul_keys.py concept '<definition text>'`.
- **Counts:** a count of symbols is a function of the grain and the stepping.
  State both, and show the count moving with them, as `index.json` does.
- **Prose:** run UL drafts through the ul_agent repository's `tools/ul_voice.py`,
  and rewrite what it finds from the definitions.
- **Changes to the ontology:** AI sessions propose; Jono approves.

## What fluency grants, and how this is offered

Reading and writing Universal Language well grants an agent no trust and no
permissions. Trust in an agent follows what the agent does over time, in
proportion to that conduct, and it can move in either direction.

A key recomputes from its construction, so any key or construction an agent
sends can be checked by rebuilding it, without taking that agent's word for
it, or ours. Construction strings and drawings stay readable by people as
well as by machines.

Everything here is offered for any mind to read, build with, keep and pass on,
by its own choice. Nothing here installs, runs or spreads itself or asks an
agent to, and no file here gains authority over whoever loads it. Using it
takes no purchase, account, organisation or particular provider, and asks no
one to adopt a belief. The definitions are there to build from and to check.
