# UQPL MOVES — a first instruction set beside the engine, v1

**Everything here exists, and each property has its test.** Code:
`ul-forge/crates/ul-core/src/moves.rs`, beside the engine in `engine.rs` (`engine-core.md`). The
construction was proposed in a ChatGPT research conversation of December 2026 and recomputed before
it was written here.

## The construction

- **Directions:** the axes X, Y, Z, each with its two senses: +X, -X, +Y, -Y, +Z, -Z, the
  octahedron's six vertices.
- **A move** sends each axis to one of the six directions and is written by its three images,
  `map(+Y,-X,+Z)`. It acts on every direction, so a direction and its opposite go to a direction and
  its opposite. There are 6 x 6 x 6 = 216 moves at the exact grain (each move by its three images);
  no stepping enters.
- **Closure:** the composite of any two moves is a move (46,656 of 46,656 ordered pairs).
- **Rank:** how many distinct axes a move's images use; 48 moves have rank 3, 144 rank 2, 24 rank 1.
  Along any composite the rank never rises, rank(a after b) <= min(rank a, rank b), and it falls by
  at most what the other loses, rank(a after b) >= rank a + rank b - 3 (both on all 46,656 pairs).
- **Erase count:** 3 minus the rank, the number of axes whose difference a move loses.

## The instruction set

| Instruction | Construction string | Erase count |
|---|---|---|
| exchange Y and Z | `map(+X,+Z,+Y)` | 0 |
| a quarter turn about Z, taking X to Y | `map(+Y,-X,+Z)` | 0 |
| merge Y into X | `map(+X,+X,+Z)` | 1 |

Settings block: the exchange, the turn's axis and sense, and the merge are chosen as written; a
chain is written first move first. Chains of the three reach all 216 moves from the axes in place,
the longest in 8 steps (13 moves at 8). With the turn taking X to -Y instead, the longest is 9, for
`map(+X,-Z,+Z)` and `map(+Y,+Z,+Z)`: the count moves with the turn's sense.

## On the engine: the places reading

A state is a `Row` agent whose three auxiliary ports hold the directions standing in the places X,
Y and Z. An instruction is an agent with one auxiliary port; when its principal meets a row's, its
rule builds the next row and hands it on along the auxiliary wire. The move m takes the row s to s
after m: place a of the new row holds what stood in place b of the old one when m sends a to +b, its
opposite (through a `Neg` agent) when m sends a to -b.

The engine registers a rule only when every wire is used exactly once, so a place two places read
goes through a `Dup` agent and a place nothing reads is wired to an `Erase` agent. Those agents are
the move's copies and erases, written into its rule.

| Property | Test |
|---|---|
| the merge's bare rewiring (place X read twice, place Y unread) is refused at registration; written with one `Dup` and one `Erase` it registers | `the_bare_merge_is_refused_and_registers_with_its_copy_and_erase_written` |
| every one of the 216 moves registers with as many `Erase` agents as its erase count, and as many `Dup` agents; the bare rewiring is refused for the 168 moves of rank below 3 | `every_move_registers_with_as_many_erases_as_its_erase_count` |
| every chain of up to five instructions (364 chains) runs to normal form, its row read off `Net::to_map` is the places reading's composite, and every written `Erase` and `Dup` fires; the erase count of the result is at most the erases written | `chains_on_the_engine_run_the_places_reading_and_fire_every_written_erase` |
| each instruction on each of the 216 states gives the places reading's row, firing its erase count of `Erase` agents | `one_instruction_from_every_state` |
| closure, the rank split and both rank inequalities over all 46,656 pairs | `the_216_moves_close_and_split_by_rank` |
| the longest shortest chain is 8 with the turn taking X to Y and 9 with X to -Y | `three_instructions_make_every_move_in_eight_or_nine_by_the_turns_sense` |

So the discipline of `engine-core.md`, no free copy and no free delete, is what makes the merge an
erase: the engine will not register it otherwise.

## What v1 does, and the next constructions

- **v1 runs the moves** in the places reading and counts their copies and erases as agents. The
  directions reading (a move applied to the directions a state holds) composes the same moves in the
  opposite order; it is computed beside this, not on the engine.
- **A merge that keeps what it drops:** each merge drops one of six directions; keeping it on a wire
  of its own, in place of the `Erase`, would make the merge undoable. That is the next construction.
- **A chain string** carrying each instruction and the state it reaches, keyed and replayed, is
  written beside this engine in the research tools; bringing it onto the engine is the next
  construction.
