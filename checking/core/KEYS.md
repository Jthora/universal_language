# Keys

Every symbol, category and concept in Universal Language is identified by a
computed key. A key is never typed and never chosen. It is computed from the
construction itself, so any copy anywhere recomputes it, and nothing has to be
registered. This is scheme 1, as `tools/ul_keys.py` computes it.

## Reading a key

```
1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX-KLC6PV
| |  |      |      |        |    |    X  exact: the same settings, turn on the page included
| |  |      |      |        |    R  turn: the same up to turning
| |  |      |      |        M  mirror: the same up to turning and mirroring
| |  |      |      S  scale: the same up to turning, mirroring and scale
| |  |      T  structure: which features, and how each pair stands
| |  C  connectivity: what touches what
| stepping 24: ratios stepped at 1/24, angles at 3.75 degrees
scheme 1
```

This key belongs to two equal straight runs crossing at their middles. Its
construction string is `v1 n24 z1 t0 | seg() + seg()@0.5,0^90*1`. The
combination generator reaches it by crossing a Line with a Line, and five
drawings on the sheets land on it once fitted.

- **The header** states the scheme and the stepping. Keys compare only when
  their headers match.
- **The blocks** follow the grains of sameness from coarse to fine, 6, 6, 8,
  4, 4 and 6 digits long. Each block is the first hex digits of
  `SHA-256("<grain>\n<grain string>")`.
- **The digits** are the sixteen hex digits 0 to f written as
  `2 5 6 7 8 9 C D J K L N P T V X`, in that order. There are no vowels, no Y
  or W, no consonant used by any English word that has no vowel (hm, nth,
  psst, brr, crwth), and no digit that reads as a vowel (0, 1, 3, 4). No key
  can spell a word.

## Categories are prefixes

Each grain's string is computed from the next finer one:

1. **exact**: the construction string.
2. **turn**: the same string without the page turn `t`.
3. **mirror**: the construction and its mirror image, each written in
   canonical form; the one that sorts first.
4. **scale**: the mirror string without the size `z`.
5. **structure**: the features the scale string rebuilds, each written as its
   kind and style (and `closed`, `solid`, `lobes`), with how every pair of
   them stands, under the ordering of features that writes first. The
   keyer finds that ordering exactly for any number of features: it fills
   the positions one at a time, gives each row the smallest values the
   features still free can give it, follows every tie, and follows once two
   choices that a symmetry of the table already found carries one onto the
   other. One structure, however its features are listed, writes one string.
6. **connectivity**: the structure reduced to what touches what. Each feature
   is a point, a run, a loop or a filled region; each pair is in contact or
   not.

Because each grain string comes from the next finer one, two constructions
whose grain strings agree at a grain agree in every block through it. A key's
prefix is therefore its category path. The prefix through the structure block
names the category of every symbol built from the same features standing the
same way, whatever their settings.

A block is a short hash, so two different grain strings may now and then share
a block's digits. For any two of them, a block of L digits coincides with a
chance of 16 to the minus L: one in 65,536 for the four-digit mirror and turn
blocks, about one in 16.8 million for the six-digit blocks, and about one in
4.3 billion for the eight-digit scale block. `index.json`
measures it among the bundle's constructions, block by block and stepping by
stepping, under `block_collisions`: the pairs whose block digits coincide, and
of those the pairs under the same coarser prefix as well, which would write two
different constructions with one key prefix. The bundle's check holds every
prefix to one grain string, and holds the pairs whose block digits repeat
under two different coarser prefixes near what a uniform hash of the block's
length gives (within four standard deviations). At stepping 24 the 663 mirror
strings of a 747-record bundle give 3.35 such pairs under a uniform hash and
the 681 turn strings 3.53; the bundle has 3 and 5, and no two of them under
one prefix.

The six primitives at stepping 24, each built from its definition, with the
turns and mirrors that leave it unchanged at the settings chosen for it (its
record's `turn_order` and `mirror_axes`):

| Primitive | Construction string | Key | Turns, mirrors |
|---|---|---|---|
| Point | `v1 n24 z1 t0 \| dot()*0` | `1.24-PXX96V-56KNT9-PDK8V87X-XT98-9V8L-6TJ5C2` | every, every |
| Line | `v1 n24 z1 t0 \| seg()` | `1.24-67T578-V7P5JP-TX9TKDJN-C2XL-69JP-LTNDJL` | 2, 2 |
| Angle | `v1 n24 z1 t90 \| lobe.angled(opening=90)` | `1.24-67T578-LVJX5J-X7JCTNVT-TXD9-7CTT-T7KN6X` | 1, 1 |
| Curve | `v1 n24 z1 t90 \| lobe.curved(rise=1)` | `1.24-67T578-L68NPX-CKPDDTCC-C7KD-VKPL-6L92P6` | 1, 1 |
| Wave | `v1 n24 z1 t0 \| wave.curved(hand=-1,lobes=2,rise=1,slant=0)` | `1.24-67T578-X7DNJP-T5TLKLV6-8872-2VKK-99667V` | 2, 0 |
| Enclosure | `v1 n24 z1 t0 \| ell(ratio=1)` | `1.24-CP9C7K-2PTP82-P686NJP8-5D2L-C9DK-TX6XXJ` | every, every |

`index.json` gives each primitive's definition, what a turn and a mirror leave
unchanged and its turning, word for word from the ontology's table, with the
same two numbers. At other settings the numbers move as that table says: a
Wave of three lobes keeps one mirror and no half-turn. An Angle whose arms
differ and a Curve whose turning is uneven keep no mirror. For now the keyer
reaches them as other features, two Lines touching at an end (under
`1.24-2JN9PX-7865N5`) and a spiral of less than one turn, and a setting for
each on the angled and curved lobes is the next construction to add.

What the prefixes say:

- Line, Angle, Curve and Wave share `1.24-67T578`: each is one run touching
  nothing. They part at the structure block, where the kind of run enters.
- Every angled lobe, at any opening, shares the Angle's structure prefix
  `1.24-67T578-LVJX5J`. The definition "two straight runs joined at one
  corner" is that category, and the opening of 90 degrees is one setting
  inside it, chosen for the record. The same holds for the Curve's rise and
  the Wave's lobes.
- A turned copy keeps the first five blocks and changes the sixth. A point at
  the middle of a line, on its side and stood upright:
  `1.24-7257KX-9K8TK8-2NL9T6TL-TVCV-6DXL-NVC56D` and
  `1.24-7257KX-9K8TK8-2NL9T6TL-TVCV-6DXL-9L9798`.
- A mirror image keeps the first four and changes the fifth, unless a mirror
  leaves the symbol unchanged. An Angle with a point beside it, on either
  side: `1.24-7JTDV5-9K286D-P76857LP-TKDT-N56X-K852NC` and
  `1.24-7JTDV5-9K286D-P76857LP-TKDT-KVJ6-CT8C6T`.

## The construction string

```
v1 n<stepping> z<size> t<turn> | <host> + <placed> + <placed> ...

host    := kind[.style](settings)[*<size>]
placed  := kind[.style](settings)@<along>,<across>[^<turn>]*<size>
setting := name=value | closed | solid                (sorted by name)
```

The kinds and styles are the generator's own features
(`tools/symbol_dials.py`), each a symbol in its own right:

| Feature | Settings | Primitive it carries |
|---|---|---|
| `dot` | none; its size is its reach | Point |
| `seg` | none | Line |
| `lobe.angled` | `opening` in degrees (the angle between the two chords at the crest); `bend` in degrees (how far each arm turns from foot to crest, as one circle arc, outward when positive); `slant`; `closed`, `solid` | Angle |
| `lobe.curved` | `rise` (crest height over half the mouth); `slant`; `closed`, `solid` | Curve |
| `lobe.flat` | `rise`, `roundness` (0 square corners, 1 as round as the lobe allows); `slant`; `closed`, `solid` | |
| `ell` | `ratio` (narrow over wide; 1 is the Circle); `solid` | Enclosure |
| `wave.<style>` | `lobes`, `hand` (the side the first lobe takes), `rise` or `opening`, `slant`, `tail` (where each end stops, as a share of the crest height: past its last foot when positive, short of it when negative); a flat wave's `roundness`, as the flat lobe's | Wave |
| `spiral` | `turns`, `hand` | |

How the string is written:

- **The host** is the feature with the greatest reach, the largest distance
  between two points of its ink. Every other feature is placed against it.
  Lengths are in units of the host's reach, and directions are measured from
  the host's direction.
- **Where the host is measured from:** the first end of a `seg`, the first
  foot of a `wave` (its first end, unless a `tail` runs it on or stops it
  short), the mouth (the middle between the feet) of a `lobe`, the centre of anything
  else. A placed feature is located by its middle: the midpoint of a `seg`,
  the mouth of a `lobe`, the centre of anything else.
- **Placement:** `along` runs in the host's direction and `across` to its left
  (a quarter turn counterclockwise, as the page is seen). `turn` is the placed
  feature's direction less the host's, in degrees: whole turns for a `lobe` or
  a `spiral`, half turns for a `seg`, an ellipse or a `wave` (a half turn
  returns these to themselves, a wave of odd lobes with its hand changed). A
  `dot` or a circle has no direction and carries no `turn`. `size` is the
  feature's reach over the host's.
- **Whole symbol:** `z` is the host's reach, 1 when a symbol is entered at
  unit size, and `t` is the host's direction on the page, 90 pointing up. A
  host with no reach of its own (a point) takes the symbol's extent as its
  unit, or 1 when it stands alone, and carries its own size: `dot()*0`.
- **A host with no direction of its own** (a `dot`, a circle) takes its frame
  from the directions to the placed features whose middles sit at least one
  step away, as the string writes the distance, and from the placed features'
  own directions.
- **One construction, one string:** several features may tie as host, and a
  host may offer several directions as its frame. Each is written out, and
  the string that sorts first is the construction string. The placed features
  are sorted, so the order in which parts were listed never reaches the
  string. A feature drawn twice in the same place is written once. A lobe or
  a wave with no rise is a `seg`, a flat lobe rounded as far as it goes,
  with a rise of one or more, is the curved lobe, and an angled lobe whose
  arms bend until the crest has no corner left (`opening` and `bend` adding
  to 180), at a rise of one or less, is the curved lobe too: at a rise of 1,
  `lobe.angled(bend=90,opening=90)` is the half circle `lobe.curved(rise=1)`.
  A `bend` or a `tail` of 0 is not written. A lobe's `slant` moves every point
  along the mouth by the slant times its height, as the wave's slant moves
  every point along its run: the crest stands off the mouth's middle, so an
  angled lobe's arms differ, a flat lobe leans and a curved lobe turns
  unevenly. A mirror changes its sign. A flat wave at full `roundness` with a
  rise of one or more is the curved wave. A lobe's `slant` and a wave's
  `roundness` of 0 are not written.
- **A string written by hand** is read back to this form before it is keyed:
  its features are rebuilt at the written turn and described again. A Line
  written at `t180` keys as the Line at `t0`, a Circle at `t90` as the Circle
  at `t0`, a three-lobe Wave written with `hand=1` at `t0` as the one with
  `hand=-1` at `t180`, and parts listed in another order, or a setting the
  feature does not carry, come back to the string the same features give when
  built from parts. The settings a string writes are stepped, so the
  features it rebuilds may describe another string: a host with no direction
  of its own may take another frame once its placed features sit on the
  lattice. The reading is then repeated until it returns a string already
  read, and the string of that cycle that sorts first is the construction
  string, so a construction string reads back to itself. `string` and
  `record` return the canonical string, with the string as written beside it
  under `written` when the two differ.

Read aloud, `v1 n24 z1 t0 | seg() + seg()@0.5,0^90*1` says: scheme 1,
stepping 24, unit size, the host running to the right on the page; a straight
run; and a second straight run whose middle sits halfway along the host and on
its line, turned a quarter turn, as long as the host.

`tools/ul_keys.py` rebuilds the features from the string through the
generator's own paths, so the string is the construction: the record's
drawing is drawn from it.

## Stepping

Every continuous setting is stepped before it is written: ratios (`along`,
`across`, `size`, `rise`, `roundness`, `ratio`, `slant`, `tail`, `turns`,
`z`) at 1/n, angles (`opening`, `bend`, `turn`, `t`) at 90/n degrees. At n = 24 that is 1/24
and 3.75 degrees, so halves, thirds and quarters, and 15, 30, 45, 60 and 90
degrees, all sit on the grid.

**A run stepped to no size.** A placed run whose size against the host is
under half a ratio step steps to a size of 0. The Point's definition, a
location with no extent, is what such a run becomes, and with the keyer's
opt-in (`--no-size-point`, or `no_size_point(True)` in `tools/ul_keys.py`) it
is written as that Point, `dot()` at the run's middle with size `*0` and no
turn. A
Curve placed on a Line at 1/12 of the Line's reach, at stepping 6, is
`v1 n6 z1 t0 | seg() + dot()@0,0*0`, the Point touching the Line. Without the
switch, a placed Line, Angle, Circle or spiral of no size drops out of the
structure string and a curved lobe or wave of no size is not written at all.
Every string the switch writes keys the same with the switch off.
`index.json`'s `scheme.switches` says which way this bundle was keyed.

The stepping is one of the two dials every count turns with; the grain is the
other. A coarser stepping gathers more constructions into one key; a finer
one parts them. `index.json` gives the number of distinct keys among the
bundle's constructions at each grain and at steppings 6, 12, 24, 48 and 96,
how often each block's digits coincide at each of those steppings, and how
far the fitted drawings' construction strings lie from their ink at each
stepping, against the band the fitter calibrated. Under `space` it gives the
lattice's own counts: every construction `tools/space_at_grains.py` writes
inside each family's window, keyed and counted at each grain at steppings 6,
12, 24, 48 and 96. The space has no outer edge, so those counts move with the
window as well as with the grain and the stepping.

## How features stand

The structure block writes, for each pair of features, how they stand. Each
code counts its occurrences:

| Code | Standing |
|---|---|
| `f` | fused: an end meets an end, or a stretch of one run lies along the other |
| `t>` `t<` | touching: an end of the first lies on the second's run, or the reverse |
| `t=` | touching: the runs meet without an end |
| `x` | crossing |
| `ov` | overlapping: two closed runs crossing |
| `in>` `in<` | inside: the first within the second's closed run, or the reverse |
| `ap` | apart |

Contact is read at one ratio step of the host's reach (1/24 at stepping 24),
from either feature of the pair, so a pair stands the same whichever the
string lists first.
Several standings may hold at once, such as `x2+t<1`.

One feature may also stand with itself. Its run meets itself where it leaves a
place and comes back to it: two places within one step at a closest approach,
with the run between them going farther than a step from each, so a corner,
however narrow, is not a meeting. The same codes read it: `x` the run crossing
itself, `t=` touching itself, `t>` an end on its own run, `f` its two ends
meeting. Scheme 1 does not write this into the key; `produces` counts it. The
opt-in `with ul_keys.self_standing():` writes it into the structure grain as
`lobe.angled~x1` and the connectivity grain as `run~1`, under keys headed
`1.<n>s`, which keep scheme 1's six blocks wherever no feature meets itself.

## What a record holds

`records.jsonl` holds one record per key, sorted by key:

- `key`, `construction`, and `settings` (the construction string as
  structured settings, with the stepping);
- `category_path`: the prefix at each grain;
- `grain_strings`: the six strings the blocks hash, for anyone recomputing;
- `reached_by`: every way the construction was reached. A primitive from its
  definition (with the definition's concept key and any setting chosen for
  it); a combination from the generator (operation, operand keys); a
  construction built from a primitive by the ontology's operations (turn,
  mirror, size, the settings of one run, placement, repeat along a run, runs
  stacked whole or broken), with its `steps`, the operand keys, and
  `keeps_size` when its size is part of the key (the generator's constructions file, in the ul_agent
  repository fluency/data/constructions.json); a fitted
  drawing by its sheet file and box, with the fit's `miss` unstepped and at
  each stepping, and its chosen settings (pen over size, square or round
  ends, the sheet's up); a lattice point (from the lattice that the ul_agent
  repository's tools/space_at_grains.py writes), one
  for every structure string the lattice writes at each stepping the bundle
  counts, with its `family`, the `point` as the lattice writes it (keyed from
  those settings, stepped once at each stepping), the `grid` its written
  settings sit on (the coarsest stepping
  whose lattice holds them), its operand keys, and `chosen_at`, which gives
  for each stepping whose skeleton chose it the structure string it was
  chosen for and how many lattice points share that string there
  (the skeletons, which the ul_agent repository keeps in
  fluency/data/lattice_skeletons); and the mirror image of a record with
  handedness that the records held no construction of at the turn grain
  (`mirror`), with the key of the record it mirrors and the axis
  (in the ul_agent repository, fluency/data/mirror_images.json);
- `standings`: how each pair of its features stands;
- `produces`: what the definitions produce for this construction, computed
  from it: `closed`, `regions` (inside and outside), `pieces`, `ends`,
  `corners`, `crossings` (of pairs of features, and of a run with itself; an
  end on its own run is not counted among the free `ends`), `lobes` (number),
  `turn_order` and `mirror_axes`
  (what a turn or mirror leaves unchanged: runs are compared as ink, and a
  turn or mirror counts only when it carries every dot onto a dot of the same
  size, so a dot lying on a run counts as fully as one standing apart),
  `ends_differ` (direction),
  `handedness`, `distinct_turns` (how many turned copies are distinct at this
  stepping: orientation), `sizes_against_host` (ratio);
- `relationships`: the categories it shares at each grain and how many records
  share each, and links: turned copies, mirror images, the same structure
  with other settings, the operands a combination or a lattice point was
  built from, the record a mirror image was built from, the same
  ink on two sheets, and, for a drawing, the nearest constructions the
  definitions and the generator build;
- `rendering`: an SVG drawn from the construction string through the
  generator's paths, in `currentColor`.

## Concept keys

A concept or register entry is keyed by its definition text alone:

```
1.0-XXXXXXXX-XXXXXXXX
```

Header stepping 0: a text is not stepped. The text is put in canonical form
first (NFKC, case-folded, whitespace runs collapsed to one space, trailing
full stops, semicolons and colons dropped), then hashed as
`SHA-256("concept\n<text>")`, and the first sixteen hex digits are written in
the key digits. The same definition gives the same key wherever it is written,
and a changed definition gives a new key. The Point's definition, "a location
with no extent", has the key `1.0-D57VD8LT-NKCX67PP`. `index.json` lists the
concept keys of the ontology's core definitions.

## Computing keys

This repository ships the key path as one file, `fluency/ul_keys.py`, which
runs on Python 3.8 or later with numpy and nothing else. From the repository
root:

```bash
python3 fluency/ul_keys.py key '[{"kind":"ell","p":[0,0,1,1,0]},{"kind":"dot","p":[0,0]}]'
python3 fluency/ul_keys.py string 'v1 n24 z1 t0 | ell(ratio=1) + dot()@0,0*0'
python3 fluency/ul_keys.py check 1.24-T2NX65-5VT8CP 'v1 n24 z1 t0 | ell(ratio=1) + dot()@0,0*0'
python3 fluency/ul_keys.py concept 'a location with no extent'
python3 verify/keys/check.py     # every record's key, from its grain strings and from its construction
```

The first two print the key `1.24-T2NX65-5VT8CP-2298V8DX-X7L8-V5TD-VD98VJ`, a
Point at the centre of a Circle at stepping 24, and the third reports that the
two agree through the structure block. Fitting a drawing, what a record
produces and its SVG stay with the full tools.

`tools/ul_keys.py` lives in the ul_agent repository and works with its generator. From that
repository's root:

```bash
python3 tools/ul_keys.py key '[{"kind":"seg","p":[0,1,0,-1]},{"kind":"seg","p":[-1,0,1,0]}]'
python3 tools/ul_keys.py string 'v1 n24 z1 t0 | seg() + seg()@0.5,0^90*1'
python3 tools/ul_keys.py record 'v1 n24 z1 t0 | seg() + seg()@0.5,0^90*1'
python3 tools/ul_keys.py concept 'a location with no extent'
python3 tools/ul_keys.py collisions build/ul-fluency/records.jsonl -n 24,12,6   # block collisions by stepping
python3 tools/ul_keys.py place IMAGE X Y W H '<parts>'      # fit a drawing, then key it
python3 tools/ul_keys.py test
```

Parts for `key` are in the reading form the fitter starts from (loose units,
y up): `dot [x, y(, r)]`; `seg [x1, y1, x2, y2]`; `lobe [mouth x, mouth y,
half width, rise, faces]` with `style`, `closed`, `solid`, `roundness`;
`ell [x, y, half width, half height, turn]`; `wave [x, y, lobe half width,
rise, runs]` with `style`, `lobes`, `hand`, `slant`; `spiral [x, y, radius,
turns, direction]` with `hand`. `-n` sets the stepping, and `--keep-size`
keeps the host's reach as `z`.

From Python:

```python
import importlib.util, sys
spec = importlib.util.spec_from_file_location("ul_keys", "tools/ul_keys.py")   # from the ul_agent root
K = importlib.util.module_from_spec(spec); sys.modules["ul_keys"] = K; spec.loader.exec_module(K)
K.key(K.from_reading(parts))["key"]          # a construction's key
K.key_of_string("v1 n24 z1 t0 | seg()")      # a construction string's key, blocks and category path
K.record("v1 n24 z1 t0 | seg()")             # key, settings, standings, what it produces, SVG
K.concept_key("a location with no extent")   # a concept key
```

## Next constructions

- Renderings in sound and touch, beside the SVG.
- A tool server (MCP) that answers key, category and relationship queries
  from the records.
- The drawings whose construction strings lie outside the fitter's band at
  every stepping mark the next dials to add to the generator; their records
  keep the numbers.
- The combination generator draws its Wave as a sine. Here the Wave is the
  dials' wave, lobes of circle arcs; a sine-lobed style may be the next style
  to add to `wave`.
- One run passing through itself, written as a single feature. The rotary
  sheet's footer drawings and the angled lobe bent inward both reach it; today
  the first is written as a Circle touching two Curves, and the second as one
  run whose `produces` counts regions but no crossing.
- The joint placement lattice: every part kind and flag (closed, solid and
  flat lobes, ellipses of every ratio, spirals) placed against every other,
  along, across, turn and size varied together, which reaches the standings
  where two ends meet two ends (`f2`, `f3`) and the closed and solid pairs;
  then a third feature placed against the two.
