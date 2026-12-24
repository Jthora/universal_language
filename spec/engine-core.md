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

The first two rows are the linear resource discipline as running code: no free copy (as
no-cloning) and no free delete (as no-deleting), held by the structure rather than by a convention
anyone must remember (note `052`).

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
