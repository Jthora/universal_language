# verify/

Runnable checks. Each folder is named by what its check computes, and each check recomputes the
entries of `catalog.yaml` that cite it in `checked_by` or `worked_in`.

| Folder | What it computes | Entries | Needs |
|---|---|---|---|
| `fisher-rao-capacity/` | On the Fisher-Rao manifold over n outcomes: diameter pi for every n, capacity n at the largest correction radius, capacity rising only as the radius falls, radius 0 for a set with an accumulation point, and the Construction-A lattice ceiling min(d, 4) | `1.0-7PX2VKVP-JTDPK66P` and the other entries citing it | Python 3 |
| `octonions-tammes-icosians/` | The octonions from the cyclic Hamming [7,4,3] code; the Tammes configurations at six and twelve points (seeded, numerical); the 120 unit icosians in exact arithmetic over Z[phi], with the E8 identification as its next construction | `1.0-VNVNVL2T-PV7L86TD`, `1.0-25N2NKJ5-N8XCTK68`, `1.0-52PT5XT8-NLDJKXXK` | Python 3 |
| `composite-rule/` | The composite rule (geometry n mod 3, direction n mod 2, crossbar n mod 4 in {2, 3}) measured off three hand-drawn sheets kept in `composite-rule/images/`; the cover Z/12 = Z/3 x Z/4; the table from pairs of code cells to primitives against the primitives' turn classes | `1.0-JP8D5K2L-DPJ8LNDT`, `1.0-KVKVV6T6-NVLL28XN` | Python 3, numpy, Pillow |
| `generator-layers/` | The imported register's generator, layer by layer: the primitives as a product of two axes, the operators, the 191 constructions by arithmetic, `close`, the group count and its range, chosen settings, entries by first field, coverage | `1.0-PCNNP6KN-NP5XDT8T`, `1.0-527VX8PJ-KKVTJN52`, `1.0-CXNL7786-89TCPLXC`, `1.0-K5K6DX92-LVXT7JDK` | Python 3 |
| `keys/` | Every record of `fluency/records.jsonl` keyed again two ways: from its six grain strings with SHA-256 alone, and from its construction string with the shipped keyer `fluency/ul_keys.py`. It prints both counts against the number of records, at the stepping each record names | every key in `fluency/records.jsonl` | Python 3, numpy |

```bash
python3 verify/fisher-rao-capacity/check.py --strict
python3 verify/octonions-tammes-icosians/check.py --strict     # about a minute
python3 verify/composite-rule/check.py --verbose
python3 verify/generator-layers/check.py
python3 verify/keys/check.py                                   # 1,292 of 1,292 both ways, at stepping 24
```

These checks were first written beside the working notes that state how each was reached. The
notes are in this repository's history at commit `3c6660a`, under `research/notes/` (`git show
3c6660a:research/notes/README.md` is their index), and catalog.yaml names each one there.
