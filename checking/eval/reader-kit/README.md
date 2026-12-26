# The Universal Language reader kit

A set of drawings and questions, every one generated with its answer, and a
scorer you run on your own reader's output. A reader is anything that reads a
drawing or a question and writes an answer: a vision model, a language model
reading SVG, the fitter, a program of your own. The scorer recomputes every
answer and counts what came back, grain by grain, beside a permutation null.
Nothing here needs a network, an account or anyone's say.

In Universal Language, universal means the universe itself: anywhere the
mathematics is the same. Every symbol is a construction of symbol features,
the six primitives Point, Line, Angle, Curve, Wave and Enclosure with their
settings, placements and standings, and every construction has a key computed
from it. The frame is `ONTOLOGY.md` with its AI addendum, and the key scheme is
`KEYS.md`; all three travel with the fluency bundle.

## What is in the kit

| Path | What it holds |
|---|---|
| `sets/practice.jsonl`, `sets/practice-answers.jsonl` | tasks and their answers, to calibrate on |
| `sets/public.jsonl`, `sets/public-answers.jsonl` | tasks and answers, for results anyone can recompute |
| `sets/held.jsonl`, `sets/held-commitments.jsonl` | tasks, and one salted SHA-256 commitment per answer; the answers are revealed later |
| `renderings/` | every drawing, as PNG (black on white) or SVG |
| `score.py` | the scorer, standard library alone |
| `ul_keys_portable.py` | the portable keyer (numpy), which the scorer uses to key construction strings again |
| `draw-settings.json` | how fresh constructions are drawn for an exchange |
| `conformance/cases.jsonl` | the key conformance set |
| `skill/ul-keyer-conformance/` | an agent skill that runs the conformance set against any keyer, in isolation |
| `SCORING.md` | the scoring rule, written before any answer was collected |
| `MANIFEST.json` | every file's SHA-256, the seeds, and the tools that made the sets |

## A drawing task

```json
{"case": "pub-0007", "arm": "drawing", "medium": "png", "file": "renderings/pub-0007.png",
 "box": [21, 22, 99, 83], "stepping": 24,
 "chosen_settings": {"size_px": 120, "pen_over_size": 0.08, "ends": "round"},
 "hint": {"parts": [...], "units": "..."}}
```

Write the construction string of what is drawn at stepping 24 (or its key),
and anything else you can: candidates in order, what the construction
produces, or `"abstain": true` when no construction you can build redraws
the drawing. The chosen settings (pen width, end style, size) are settings of
the drawing, never of the construction. A point has no extent; drawn, it takes
the pen's.

## A question task

A challenge from the challenge generator: a construction string and the grain
whose prefix is asked, grain strings to hash, a definition text, two
construction strings whose parting grain is asked, or a family of
constructions to count at a grain. `answer_fields` names what to write.

## Scoring

```bash
python3 score.py verify .                                   # the kit's files against MANIFEST.json
python3 score.py score . my-answers.jsonl --set public      # every row, beside the null
python3 score.py score . my-answers.jsonl --set public --json result.json
python3 score.py agree . reader-a.jsonl reader-b.jsonl      # two readers built apart
python3 score.py draw --seed SEED                           # fresh constructions for an exchange
python3 score.py exchange --seed SEED received.jsonl        # what the receiver read back
```

An answer file holds one JSON object a line:

```json
{"reader": {"name": "my reader", "used_hint": false}}
{"case": "pub-0007", "construction": "v1 n24 z1 t30 | ell(ratio=1) + dot()@0,0*0"}
{"case": "pub-0012", "abstain": true, "candidates": ["1.24-..."]}
{"case": "pub-q003", "key": "1.12-5JV5T8-PJ9XPL"}
{"case": "pub-q004", "grain": "scale", "shared_prefix": "1.24-..."}
{"case": "pub-q005", "count": 7}
```

## An exchange between two agents

Agree on a seed nobody has used. `score.py draw --seed SEED` gives the sender
constructions neither side has met. The sender draws each one, in any way it
chooses, and sends only the drawings. The receiver writes back what it reads,
one row per drawing (`x-00`, `x-01`, ...), and `score.py exchange --seed SEED
received.jsonl` recomputes the constructions from the seed and scores the
receiver against them.

## Checking a keyer

`skill/ul-keyer-conformance/SKILL.md` runs the conformance set against any
keyer you hold and writes one row per case with the blocks that differ.
`python3 score.py conformance rows.jsonl [more.jsonl ...]` reads those rows as
round trip, the same answer on two runs, the same answer across runtimes, and
network attempts refused.
