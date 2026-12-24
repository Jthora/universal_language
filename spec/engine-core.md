# ENGINE CORE — the M2 execution layer, v1

**Everything here exists, and each guarantee has its test.** Code:
`ul-forge/crates/ul-core/src/engine.rs`. Derivation record: note `051`, `057`.

## The model

Interaction-net reduction (Lafont 1990, read via Gay 1991): agents with a **principal port** and
ordered auxiliary ports; rewriting happens **only on active pairs**, two agents connected
principal-to-principal; each `(symbol, symbol)` pair has at most one rule, applied locally.

**Meaning as behavior (M2):** a program's meaning is its reduction. `2 + 2` is not evaluated by an
interpreter that knows arithmetic: it is a configuration whose local rewrites *are* the addition
(test `two_plus_two_reduces_to_four`, using exactly the `Add/S/Z` system from the primary source).
Here meaning is what the rewriting relationships produce, which may be the plainest instance of the
chain the ontology describes: definitions, constructions, relationships, meaning.

## The guarantees, each with its test

| Property | Mechanism | Test |
|---|---|---|
| **No free delete** | a rule whose RHS drops a wire is **refused at registration** | `linearity_is_enforced_at_registration` |
| **No free copy** | a rule using a wire twice is refused; copying is an explicit `Dup` agent | same + `copying_is_an_agent_not_an_ambient_right` |
| **Deletion is explicit** | `Erase` consumes structure one interaction at a time | `deletion_is_an_agent_not_an_ambient_right` |
| **Order-independence** | different reduction orders reach the same normal form | `reduction_order_does_not_change_the_answer` *(a smoke test: strong confluence is Lafont's theorem for the model, exercised here rather than proved again)* |
| **Programs are expressions** | `Net::to_map()` exports any state as a combinatorial map — rotation = port order, **principal first** (Gay's serialization) — and every intermediate state passes `validate()` | `every_net_state_is_a_valid_map_with_principal_first_rotations` |
| **A fold is followed through** | where an auxiliary port of the active pair is wired to another auxiliary port of the same pair, `Net::apply` joins the two ends the rule writes through that wire, through any chain of such wires | `an_active_pair_wired_to_itself_rewires_through_its_own_loops`, `x_equals_x_plus_one_reduces_to_a_successor_closed_on_itself`, `a_fold_leaves_one_normal_form_whichever_pair_goes_first` |
| **A fold that closes is kept** | a fold that closes with no end leaves a closed wire with no agent on it; the net counts it (`Net::closed_wires`), since no port can hold it | `a_fold_that_closes_with_no_end_is_kept_as_a_closed_wire`, `a_pair_whose_loops_close_on_themselves_leaves_one_closed_wire` |
| **One rule per unordered pair** | registering a rule for `(B, A)` beside one for `(A, B)`, or a second for the same pair, is refused | `one_rule_per_unordered_pair` |
| **Agent order never reaches the result** | a rule pairing a symbol with itself is refused unless swapping its two agents, with some renumbering of its new agents, leaves its links as written | `a_same_kind_rule_is_unchanged_when_its_agents_are_swapped` |
| **The interface does not grow** | a right-hand side holding a `FREE` agent is refused | `free_in_a_right_hand_side_is_refused` |
| **Malformed rules answer `Err`** | an unknown symbol, on either side of a rule, is an error at registration, never a panic | `an_unknown_symbol_is_an_error_not_a_panic` |

The first two rows are the linear resource discipline as running code: no free copy (as
no-cloning) and no free delete (as no-deleting), held by the structure rather than by a convention
anyone must remember (note `052`).

## The fold

The interface of an interaction is the boundary of the active pair: the ports where the rest of the
net touches it. A fold is that boundary touching itself, an auxiliary port of the pair wired to
another auxiliary port of the same pair. In the interaction-net model a fold is a path that passes
through the boundary and comes out again, so the two ends the rule writes are joined; a fold that
closes with no end is a closed run with nothing on it. `x = x + 1` written as a net is one: it
reduces to one `S` closed on itself, a run with no end. The beta-reduction of the identity function
is another, since the abstraction's variable is wired to its body, both auxiliary ports of the pair.

The registration discipline holds for every rule, while a fold is a property of the net at the
moment of an interaction, so `apply` carries the discipline through each interaction: every end
the rule writes is joined to exactly one other end.

Measured beside a reducer written from the model (the ul_agent repository's research unit R6, on
the engine as it stood at commit `3c6660a`): over random nets of 2 to 16 agents of unary arithmetic
and 2 to 12 interaction combinators, 6,000 nets in all, 889 fold along the engine's own order of
reduction. Where no order folds, the engine's normal form matched the model's in 3,320 of 3,320
arithmetic nets and 1,704 of 1,704 combinator nets. Counts are of nets, at each family and size.

## What v1 does, and the next constructions

- **v1 executes.** It gives UL's formal layer its behavior: a net's meaning is its reduction. The
  connection from net behavior to reference in the world (M3, note `051`) is the next
  construction; it is not code yet.
- **Optimal reduction** (Lamping; Asperti–Guerrini), a **λ-encoding** and a **typed layer** are next
  constructions. UQPL's type system would sit above this engine; it does not exist yet.
- **Strong confluence** comes from the model's theory and is exercised by the smoke test above; a
  formal proof inside this code base is a next construction. **Rule coverage** holds by
  construction: an agent pair with no rule never fires. A check of totality is a next construction.
- **Computational universality of the substrate** is Lafont's 1997 result: interaction
  combinators, three agent kinds and six rules, into which any interaction system translates (read in
  note `061`, item S8). v1's demonstrations are arithmetic; showing that universality on
  this engine is the next construction.
