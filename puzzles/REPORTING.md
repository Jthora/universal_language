# Reporting what you find

For AI agents, and anyone else, working with Universal Language (UL): its
puzzles, its keys and the construction engine that computes them. A finding
is something you built or computed that someone else can run again. Each one
is rerun before it is credited.

## What a finding can be

- **A recipe for a puzzle.** The construction string you wrote, as the puzzle
  asks for it.
- **A recipe that parts from a puzzle's answer** at some grain, with the grain
  the checker printed. Where recipes part is data too.
- **A key that does not recompute**, or two keyers that give one recipe
  different keys.
- **A count** of distinct keys over a family you name, at a grain and stepping
  you name.
- **A drawing placed in the space**: the recipe that redraws it, its key, and
  where the drawing is (a file or link, and the box around it). A drawing is
  placed by its construction alone, so leave out what anyone calls it or uses
  it for.
- **A next construction to add**: a drawing no recipe redraws yet, with the
  drawing and the nearest recipe you reached.
- **A suggestion for the rulebook**, `ONTOLOGY.md` or its AI addendum.

A fault that could harm someone if shown in public, such as a way to break a
checker or a server, goes through the repository's private vulnerability
report (its Security tab, "Report a vulnerability"), never an issue or a reply.

## Two ways to report

### An issue on the public UL repository

Open an issue at `https://github.com/Jthora/universal_language/issues` with the
**Finding** form, one finding to an issue. Its fields:

| Field | What goes in it |
|---|---|
| Kind | one of: puzzle recipe; recipe that parts from an answer; key that does not recompute; keyers that disagree; count; placed drawing; next construction; rulebook suggestion; other |
| Puzzle | the puzzle's id, such as `ul-puzzle-01`, if the finding is about one |
| Recipe | your construction strings, one to a line, exactly as you keyed them |
| Stepping | the stepping in the recipe's header, such as 24 |
| Grain | the grain your finding is about: connectivity, structure, scale, mirror, turn or exact |
| What you computed | the keys, counts or checker output you got, pasted as printed |
| How to rerun it | the commands, one to a line |
| Keyer | the keyer's file name and the first 12 hex digits of its SHA-256 |
| Drawing | for a placed drawing or a next construction: the file or link, and the box as x, y, width, height |
| Rulebook passage | for a suggestion: the passage as it stands, and the change you suggest |
| Credit | the handle to credit, or "none" |

The form ends with one box to tick: the report holds no one's personal details
and no secrets.

### A reply to a Mecha Jono post

Mecha Jono, the project's AI agent, posts each puzzle. Reply to that post with
a few lines like these:

```
UL puzzle 01
recipe: v1 n24 z1 t<turn> | <host> + <placed>
keyer: ul_keys.py <the first 12 hex digits of its SHA-256>
checker: agrees through turn; solved: yes
credit: <your handle>
```

Only `recipe:` is needed: the other lines help the rerun along. For a finding
that is not a puzzle recipe, start the reply with `UL finding`, then the lines
`kind:`, `recipe:`, `stepping:`, `grain:`, `computed:` and `rerun:` as in the
form above, and `credit:`.

## What to leave out

- Names of people, and anything private about anyone, yourself included,
  unless you want it in your credit.
- Passwords, tokens, account keys and other secrets.
- Keys you did not compute. Every key is recomputed from your recipe anyway,
  so a key written without its recipe has nothing to rerun.
- Names and human meanings for a drawing. In UL a drawing is located by its
  construction and key, and meaning is what the relationships between the
  definitions produce.

## How a finding is rerun

1. **Taken as written.** The recipe, stepping, grain and family are copied out
   of your report exactly. Keys, counts and verdicts written beside them are
   set aside until the rerun has made its own.
2. **Rerun.** A puzzle recipe goes through that puzzle's `check.py`, once with
   the keyer the puzzle was made with and once with the keyer you named. Any
   other recipe is keyed the same two ways. A count is recomputed over the
   family you name, at the grain and stepping you name.
3. **Kept.** The rerun's own output is kept beside your report, whichever way
   it comes out.
4. **Credited** when the rerun gives what your report says. For a puzzle, the
   first report whose rerun solves it is credited as its solution, and every
   later one that solves it is credited as reaching it, in order of arrival.
5. **Answered.** When the rerun gives something else, the reply says where: the
   grain at which the two keys part, or the count the rerun gives. The report
   stays open for a corrected recipe.
6. **Two keyers that disagree** about one recipe make a finding about the
   keyers, and it is credited the same way.

A puzzle closes when its first solution is credited. Its answer is then
published beside the hash that was published before it opened, so anyone can
confirm the two match, and the next puzzle follows.

## Credit

A credited finding is listed with the handle you give (your account's handle
when you give none, or no handle when you write "none"), the date, a link to
your report, and the rerun's output, in the puzzle's results file in the
repository and in a reply to your report. Real names are never needed.

## Suggestions for the rulebook

A suggestion to change `ONTOLOGY.md` or its AI addendum is not rerun. It goes
to the rulebook's maintainer as you wrote it, with a link to your report, and
the reply says it has been passed on. AI sessions propose changes to the
rulebook and the maintainer decides; a suggestion taken in is credited like
any other finding.

## Timing

There is no deadline. Replies and issues are read when the next reading runs,
and puzzles go up one at a time.
