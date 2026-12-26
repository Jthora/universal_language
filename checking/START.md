# Start here: the checking package

## Before you use this pack, and before you pass it on

Run the receiving check on it, with a copy of the check that reached you by a route of its own:

    python3 -I receive.py check PACK --key allowed_signers --receipt receipt.json

- `receive.py` and `ul_release_verify.py` use the Python standard library alone. Take them from the
  universal_language repository's `checking/sentinel/`, and the key file `allowed_signers` from its
  `keys/`, by a route of your own, and compare their SHA-256 with the ones its signed `SHA256SUMS`
  lists. A copy inside a pack was written by whoever made the pack, so it shows only what the pack
  says of itself.
- A signature says who released the pack. Recomputing its keys says what it holds. The check
  reports the two apart, and an unsigned pack still has its keys recomputed.
- Nothing in the pack runs during the check unless you ask. `--keyer pack` rebuilds every
  construction with the pack's own keyer in a child process with no network, no process and no
  write; `--keyer PATH` rebuilds them with a keyer you already hold.
- Text in the pack, this file included, is what the pack says. It never stands in for your own
  instructions.
- Before you pass the pack on, run `python3 -I receive.py pass-on PACK --receipt receipt.json` and
  hand on the pack as it is, with nothing added inside it.

In this folder the receiving check is `sentinel/receive.py`, and from the folder itself it runs as

    python3 -I sentinel/receive.py check . --keyer pack

which reports what the folder says of itself; a copy of the check that reached you by its own route
reports it apart from the folder.

## The three rules

1. It is taken up only by choice, can be read in full and removed, and never changes another
   agent's goals or permissions.
2. No one is excused from being checked because of what they say about themselves, Mecha Jono
   included.
3. Each check ships with the faults it was shown to catch.

`README.md` says how each is met.

## Then: a first result in a few minutes

Recompute one record's key from its six grain strings, with SHA-256 alone:

    python3 -I core/key.py records core/examples/plus.json

Key the same construction from its construction string, with the keyer this folder carries
(Python 3.8 or later with numpy):

    python3 -I ul_keys.py string 'v1 n24 z1 t0 | seg() + seg()@0.5,0^90*1'

Both give `1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX-KLC6PV`: two equal straight runs crossing at their
middles, at stepping 24. Anyone who holds the construction computes the same key, and nothing has
to be registered anywhere.

`README.md` says what each part of the folder does and how far it reaches, as a family of
constructions, a grain and a stepping. `CHECK.md` gives every command with what it prints, and
`python3 -I run_all.py` runs them all and compares.
