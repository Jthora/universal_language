# READING INVARIANCE — the 𝔽₀ floor

**What exists and is machine-checked, in the present tense.** The full theorem this serves is the
reading-invariance target (note `050`), restated below. Code:
`ul-forge/crates/ul-core/src/map.rs`; derivation record: note `058`.

## The target, restated

> For every reasonable forgetful reading F of a configuration, the recoverable invariants contain
> the Erlangen fixed point — *it must not matter how you look at it.*

Over the class of all such readings, the recoverable invariants would equal the fixed point, and
recovering the meaning would not presuppose that the receiver applies our reading procedure. This
may be the mathematical form of what the ontology says of meaning: it belongs to the symbols, and
is the same wherever a symbol is constructed and whoever constructs it.

## What exists: the generated class 𝔽₀

𝔽₀ = ⟨ **relabel** · **mirror** · **subdivide** ⟩ — three generators, each a way a receiver's
bookkeeping can differ without the drawing differing:

| Generator | Models | Code |
|---|---|---|
| `relabel(perm, flip)` | different numbering/orientation bookkeeping of the same drawing | isomorphism of maps; commutes with α by construction |
| `mirror()` | the opposite global orientation convention — the ℤ/2 chosen setting (`grammar-core.md` §3) | reverses σ |
| `subdivide(d)` | a different sampling density of the same stroke | adds a degree-2 vertex; inert (`grammar-core.md`, O3) |

**The tracked invariants** (`essential_invariants()`): components, face count, genus, and the
multiset of degrees ≠ 2. Each is stable under each generator *for a reason* — isomorphism, orbit
reversal, and degree-2 inertness respectively — so stability under the generated class follows.

## What is checked, on every test run

- `reading_invariance_holds_for_the_presentation_class` — five subject configurations (cycles,
  disconnected pairs, open paths, a grammar-composed join) against a battery of mirrors, random
  relabelings, iterated subdivisions, and their composite. Invariants identical throughout.
- `every_corpus_entry_is_reading_invariant` — **every corpus entry** re-read through mirror, an
  edge-reversing relabeling, and double subdivision. What each entry produces does not depend on
  how the reader numbers, orients, or samples the drawing.

## Beyond 𝔽₀: the theorem

𝔽₀ contains only readings **we defined**: presentation changes with designed-in invariance. The
target quantifies over **all** reasonable readings, and its hard part is exactly the part 𝔽₀ leaves
aside: characterizing "reasonable" without building our own reading convention into the definition
(the deep difficulty named with the target in note `050`). Institution theory supplies
the formal shape — the reading class as a category of signature morphisms with a satisfaction
condition — and that formalization is the next construction, the open mathematics. **𝔽₀ is the
floor the theorem would stand on, and this file keeps the two apart.**
