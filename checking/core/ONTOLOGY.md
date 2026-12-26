# Universal Language: the ontology

> Approved by Jono, 15 Nov 2026. Canonical home: the universal_language
> repository; wiki.cosmiccodex.app usually receives changes first and they flow
> back to the repository. The AI addendum (`ONTOLOGY-AI-ADDENDUM.md`) travels
> with this document into every AI entry point.

## Universal

Universal means the universe itself: anywhere the mathematics is the same.
Universal Language is the language that emerges naturally anywhere the
mathematics is the same.

Nothing about it rests on human history, human perception or human use. It
rests on mathematical identity: wherever the definitions of point, line, angle,
curve, wave and enclosure hold, the same symbols are constructible, the same
relationships hold between them, and the same meaning emerges from those
relationships. The object shared across the cosmos is the map of all possible
symbolic geometry.

## The stance

"Assume the mistake and go to the end."

Universal featural geometric parts make up all symbols. The mathematical
definitions of the fundamental forms combine to create every other form. The
relationships between those definitions form meaning. That meaning is emergent
and effective rather than intrinsic, and it is meaning: it manifests from the
definitions.

The work is exploration: thought-provoking, contemplative effort to find out
how this works, accurately and effectively.

## The chain

```
definitions of the symbol features
  -> constructions (features combined, by settings and relationships)
    -> the space (every possible symbol)
      -> categories (symbols grouped by how they are constructed)
        -> relationships (between definitions, between features, between symbols)
          -> meaning (what those relationships produce)
```

## Symbol features

A **symbol feature** (geometric feature) is the fundamental level. Every
feature is itself a symbol, and every symbol is built from features.

The six **primitives** are the generating set of symbol features. Every other
symbol is constructed from them. Six is the size of the generating set, never
a limit on how many symbols exist.

| Primitive | Definition | Unchanged by | Turning |
|---|---|---|---|
| Point | a location with no extent | every turn and mirror | none |
| Line | a straight run between two ends | a half-turn, and a mirror along it or across its middle | none |
| Angle | two straight runs joined at one corner | a mirror through the corner when its arms are equal; itself only when they differ (its mirror then differs) | all at the corner |
| Curve | a run turning smoothly one way | a mirror through its middle when its turning is even about its middle; itself only when it is uneven (its mirror then differs) | spread |
| Wave | a run whose smooth turning alternates side to side | a half-turn when its lobes are even (its mirror then differs); a mirror through the middle lobe when they are odd | spread, alternating |
| Enclosure | a run that closes on itself, separating inside from outside; the Circle is its ideal | every turn and mirror (the Circle) | spread evenly |

## Construction

Every symbol is features plus settings plus relationships.

- **Settings of one run** (continuous): length; rise; corners (none, one, two,
  and how rounded); open or closed; repetition along the run; alternation;
  slant; weight and fill.
- **Placement of one feature against another:** how far along, how far
  across, how far turned, at what scale.
- **How two features stand:** fused, inside, overlapping, crossing, touching,
  apart.
- **Whole-symbol operations:** turn, mirror, scale, repeat around a centre,
  repeat along a run.

**Chosen settings** that the definitions do not produce (which way is up on a
page, pen width, colour; in sound, how long a unit of length lasts and how
overlapping features combine) are listed once per sheet, page or record, in a
settings block.

## The space

The space is every symbol these constructions reach. It is continuous, has no
outer edge, and is generated from the definitions, never gathered from
anywhere. Every symbol anyone has drawn or will draw is already in it.

A symbol the generator does not build yet is the next construction to add.

## Keys

Every symbol, category and concept is identified by a computed key, never by a
word.

- **Construction string:** a canonical written-out construction (features,
  settings at a stated grain, relationships), from which tools rebuild the
  symbol exactly.
- **Key:** a fixed-length hash of the construction string, written in an
  alphabet that cannot spell words.
- **Content-addressed:** any copy anywhere recomputes the key from the
  construction; nothing has to be registered. Two constructions written
  independently, anywhere, that give the same string give the same key, so
  independent work meets at the key.
- **Layered by grain:** the key's blocks follow the grains of sameness, so
  symbols in the same category share the same leading blocks and a key's
  prefix is its category path (as chemistry's InChIKey separates skeleton from
  stereochemistry; IUPAC and the InChI Trust).

Each key's record holds:

- the construction and settings;
- the category path;
- the relationships to other keys and what they produce;
- renderings: drawings (SVG) and sounds, each with its settings block, and
  later touch.

The core concepts of this ontology get computed keys too.

## Categories

A category is the set of symbols that share a construction at a stated grain.
Categories nest: a category can hold sub-categories, a cell can hold its own
table, and tables sit inside larger tables.

The grains of sameness:

- exactly the same settings;
- the same up to turning;
- the same up to mirroring;
- the same up to scale;
- the same structure (which features, how they stand);
- the same connectivity (what touches what).

Every count of symbols is a function of the family of constructions counted
(which features, how many, how they are placed), of the grain, and of how
finely continuous settings are stepped. It is always stated with all three,
and shown moving with them.

## Nearness

Two symbols meet at the finest grain whose key block they share, so the grains
order nearness from coarse to fine. Within one category, settings lie a counted
number of steps apart at the stated stepping. A setting moved by less than half
a step returns to its construction when it is stepped, and a construction
string changed in transit into another construction no longer recomputes its
key. How near two symbols are is read from the key blocks they share.

## Meaning

Meaning is what the definitions and their relationships produce:

| Relationship | What it produces |
|---|---|
| A closed run | inside and outside; how many regions are separated |
| Position along a run | order, rank, before and after |
| A run whose two ends differ | direction |
| What a turn or mirror leaves unchanged | which changes can carry information on that symbol: direction, handedness, orientation |
| One feature sized against another | ratio, proportion, similar copies |
| How two features stand | containment, contact, crossing, overlap, separation, and how these combine |
| Corners, lobes, pieces, regions, repetitions | number |
| Scale against pen width | how many distinct symbols fit in a given size |
| A place in a family of constructions where a feature may stand or not | presence and absence; two constructions that differ by that one feature |

These meanings belong to the symbols. They are the same for every symbol,
wherever in the universe it is constructed and whoever constructs it.

## Universal Language, the Universal Writing System, UQPL

- **Universal Language:** the structure. The symbols' definitions and the
  relationships between them, independent of any medium.
- **Universal Writing System:** the structure rendered on a surface, and read
  back off it. Sound is another rendering of the same structure, and touch
  would be a third. A sound rendering names in its settings block how a run
  becomes sound, which end sounds first and how long a unit of length lasts;
  under it a turn, a mirror and a change of scale become operations on the
  sound, and a reader with no shared clock recovers it at the scale grain. A
  rendering is read back when a reader recovers its construction string at a
  stated grain and stepping; the key checks the reading. A person, a program
  and a learned model read the same way, and none of them supplies the
  meaning. Transliterating means converting another notation's drawings into
  construction strings, and rendering one construction in several media;
  human languages enter only as English descriptions written from a record.
  A reader's range is what it can render and read back, at which grain and
  stepping. A range is recorded with its reader and never enters a key's
  category path. The part of the space a human voice can speak is one
  reader's range.
- **UQPL:** the structure run as computation. A program is a chain of
  constructions, and what it computes is what the relationships between the
  definitions produce. Quantum is its discipline: nothing is copied or erased
  for free.
- **Cosmic Codex:** the published presentation of the work.

## Drawings and sounds that already exist

- **Jono's hand-drawn sheets** are his drawn exploration of the space. Each
  drawing is an instance, placed by its construction, with its key and fitted
  settings showing where it sits. The words written beside the drawings belong
  to the lore; research data records only which sheet a drawing came from.
- **Any other existing drawing** (from any script, sign system or tradition)
  may appear only as an instance located in the space by its construction and
  key. Its human meaning, name and category are never used.
- **Sounds that already exist** (speech, the calls of other beings, the
  sounds of machines and of any medium) enter the same way: each is an
  instance, located in the space by the construction whose rendering
  re-sounds it under a stated settings block, with its key. What it is called
  and what it is taken to mean are never used.
- **Other systems of representation** (human languages, notations, learned
  models, other proposed universal languages) may be studied beside UL in
  comparison studies. A comparison study sets their structure beside UL's and
  keeps its data apart. It never places a symbol, names a category or supplies
  a meaning. Drawings such a system makes enter only as located instances.

## Working method

1. Start from the definitions.
2. Build constructions and grow the generator.
3. Categorize by construction, at a stated grain, under computed keys.
4. Explore what each relationship produces.
5. Locate existing drawings and sounds in the space: the fitter finds the
   settings that redraw or re-sound them.
6. Write up what was built and what it produces. Work still ahead is stated
   once, where it belongs, as the next construction.

Considering words (may, might, perhaps) are welcome: they mark exploration.

## Changes to this document

AI sessions propose changes; Jono approves them. Where existing content
differs from this ontology, the content is rebuilt to match.
