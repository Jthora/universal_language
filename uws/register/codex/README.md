# uws/register/codex/ — the Cosmic Codex data layer, imported

Imported 2026-10-14 from `https://cosmiccodex.app`. **374 JSON files + `SKILL.md`, each one matching
its hash in the site's own `SHA256SUMS`** (375 OK, 0 mismatched). `SHA256SUMS.json.txt` here is a
local re-hash, so a bare clone can re-check the files without network access.

The i18n HTML (~1300 files, ~24 languages) and the rendered SVG were **not** imported: the HTML
translates content already present as data, and the SVG is generated from the same JSON. What is here
is the data layer, the part that can be re-read and re-checked.

---

## Why this is in the repo

Universal means the universe itself: anywhere the mathematics is the same (`ONTOLOGY.md`, and note
`064`). The shared object is *the map of all possible symbolic geometry*. Note `065` imported the
register, the **synthesis** (<!--s:register_entries--><!--/s--> entries), and read it. This folder is
the **detail** the synthesis summarises, and note `067` shows why it matters: the correction to
`065`'s headline sat in a `derivation` field the first reading had not opened. A summary alone cannot
be re-read down to its derivations.

**Wet clay, like the rest** (the owner's word): material still being shaped, rebuilt to match
`ONTOLOGY.md` wherever it differs.

## What is in it

| path | n | what it is |
|---|---|---|
| `find/` | 94 | **the construction catalog**: one file per construction the site's generator writes out (`close-angle`, `concatenate-angle-angle`, …). This is the atlas that D1 (note `066`) is measured against |
| `slices/` | 187 | the slice grids over 20 setting axes: pairs of axes with every other setting held fixed, plus their cell data |
| `charts/` | 44 | **the mathematics**: 22 topics × (chart + cells): `cayley`, `subgroup-lattice`, `fundamental-domain`, `orbit-distance`, `orbit-collapse`, `orbit-dendrogram`, `commutativity`, `chirality-source`, `enantiomorphs`, `fixed-points`, `capacity`, `incidence`, `depth-ladder`, `frame-table`, `insert`, `orbit-map`, `placement-dial`, `point-line-grid`, `schema-join`, `signs-as-waveforms`, `substitution-graph`, `wave-families` |
| `s/` | 19 | per-construction data (`mark-angle`, …) plus `index.json` |
| `primers/` | 10 | generated teaching sheets with JSON twins, among them `crt` (the ℤ/12 ≅ ℤ/3 × ℤ/4 derivation) |
| `cells/` | 4 | grids of constructions; each `<g class="cell">` states its own features in markup |
| `scripts/` | 2 | `writing-systems`: drawings from existing writing systems, one typeface each, measured by contours, holes, aspect and ink and set beside one another; here they are instances, located by their construction |
| root | 14 | `bundle.json` (the synthesis, also at `../derivation-register.json`), indexes |
| `SKILL.md` | 1 | **the method, not the content**: see below |

## Two items worth reading before the rest

**`SKILL.md`** is the corpus's own method file. It opens with the premise-propagation rule this
repository adopted in `065` (`tools/check-derivation-premises.rb`; see `../README.md`), and it
carries four working rules this repository did not have:

- **never trace a drawing**: compute it from its construction; a traced drawing can carry errors the
  construction would catch
- **a shipped artifact carries its own check**: which is why `SHA256SUMS` ships
- **detectors get seeded both ways before running at scale**: *"every detector in this repo
  over-fired the first time, one by 100×. A large flag count means suspect the checker first."*
- **if you publish a count, draw it**: the site's orbit count read 122, then 80, then 93; three
  defects, each hiding the next, *"all three invisible in the data and visible the moment the orbits
  were drawn side by side"*

**`charts/orbit-distance.json`** is a metric on the orbit space. An orbit here gathers the site's
depth-2 constructions that look identical at its calibrated tolerance. The count moves with the
grain: 93 when mirror images are taken as the same, 103 when they are kept apart
(`bundle.json#1.0-5VXXT96C-XJNCL58P`), and across the tolerance interval the calibration calls safe
the 93 runs from 89 to 94 (`bundle.json#1.0-LVKKDLNN-JD58XT6D`; note `065`). The chart holds a
93×93 distance matrix computed at 36 rotation steps, with a maximum distance of 1.4029, plus
`nearest_to_named`: for each of four reference orbits, the orbits that sit closest to it. It opens
two lines of work, and each is a next construction:

1. **It may carry the Fisher–Rao results over.** The capacity–radius trade-off and the
   discreteness that drift detection needs are derived in the Fisher–Rao model
   (`verify/fisher-rao-capacity/check.py`). This is a metric native to the space itself,
   with a finite diameter, so the bounded-separation half of that derivation might transfer
   directly. Working that through is the next construction here.
2. **It is a way into the orbits whose meaning has not been written out yet**: 89 of the 93 at the
   site's tolerance, everything outside the four references. The question is what the geometry
   produces for an orbit 0.0794 from a reference orbit, read from the relationships between the
   definitions (`ONTOLOGY.md`, Meaning).

## How to read it

Read each entry by its `derivation` and `given` fields: what an entry produces is written there.
`FAILURES.md` **F-037** records why. A reading of this register sorted the entries by their one-word
field and never opened the derivations, and its headline, published at the top of the program's
priorities, said the operators had no derivation recorded. The register's
`bundle.json#1.0-75JJVNDD-D28T28X6` holds one: every operator reads a quantity unchanged when the
whole canvas turns, measured at eight angles over four figure pairs, with drift at most 1.3e-15. The
derivation was one `grep` away, in a file already vendored.

Re-derivation belongs to the source tree, not this one: `SKILL.md` names
`python3 tools/ul_cli.py verify`, and those tools are not vendored here. These figures are
re-derivable **there** and arrive as imported data **here**.
