# INTEGRITY — verifying a copy of this artifact

**The threat model** (note `053`): in an adversarial network, copies of a load-bearing
artifact get tampered with. A reader must be able to tell the real artifact from a poisoned one
**without contacting the authors** (the Voyager constraint).

## What works today

- **Git is content-addressed.** Every commit hash covers the full tree; any two copies with equal
  head hashes have identical content. Cross-check a copy's history against independent mirrors of
  the repository (GitHub origin, archives) — divergent history is the tamper signal.
- **The DOI record** (Zenodo, on `README.md`) pins snapshots independently of any git host.
- **Symbol keys are content-addressed too.** Each key is recomputed from its construction string,
  so a copy's keys can be checked anywhere against nothing but the constructions, with nothing
  registered (`KEYS.md` in the UL fluency bundle).
- **Self-consistency is checkable offline:** `ruby tools/check.rb --strict` and the test suite
  check the artifact's internal integrity — a tampered record, broken cross-references, or an
  altered contract fail mechanically. This shows coherence; provenance comes from the hashes and
  mirrors above.

## Next constructions

- **Signed release tags**: each release tagged and cryptographically signed; the public key
  published in at least three independent locations (repo, DOI record, key server).
- **Hash manifest per release**: a `SHA256SUMS` over the tree, inside the signed tag.
- **Reproducible builds** for `ul-forge` artifacts (WASM, binaries), so a binary can be traced to
  the source it was built from.

`seed/INDEX.yaml` records all three as not started. Until they exist, the git hash and the mirror
cross-check above are the way to check a copy.
