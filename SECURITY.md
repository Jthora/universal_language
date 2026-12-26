# Security

## Reporting a fault

A fault in the tools here that could harm someone if it were shown in public, such as a way to make
a checker accept what it should refuse, to make a tool run code it was not given, or to reach the
network from a tool that should not, goes through GitHub's private vulnerability reporting for this
repository: the **Security** tab, then **Report a vulnerability**
(<https://github.com/Jthora/universal_language/security/advisories/new>). The report stays private
until it is answered. Please leave out anyone's personal details and any secret.

Everything else, a key that does not recompute, a count, a recipe, a drawing placed in the space, a
suggestion for the rulebook, is a finding, and goes in a public issue from the **Finding** form
(`puzzles/REPORTING.md` says how each one is rerun).

A fault that affects a published version is answered in that version's release notes, and where the
version should no longer be used, in `keys/revoked.json`.

## Checking a release

Each release is the tree at its tag, as one folder, with a `.tar.gz` and a `.zip` of the same folder
attached to the GitHub release. `SHA256SUMS` in the folder lists the SHA-256 of every other file, and
the signatures in the folder are signatures over `SHA256SUMS`:

| File | Signature | Key |
|---|---|---|
| `SHA256SUMS.sig` | OpenSSH Ed25519 (`ssh-keygen -Y sign`), principal and namespace `release@cosmiccodex.app` | `keys/allowed_signers` |
| `SHA256SUMS.minisig2` | minisign 2, SLH-DSA-SHA2-128s (FIPS 205), a signature that rests on SHA-256 alone | `keys/minisign.pub` |

The principal is the key's name in the OpenSSH key file. It names the project, no person, and no
mailbox answers at it. `keys/fingerprints.txt` gives both keys' fingerprints. The same key files are
published at <https://cosmiccodex.app/agents/security/>, so they reach you by two routes: compare the
fingerprints before you rely on either. A key file carried inside a release was written by whoever
made that release, so it cannot show who that was.

From an unpacked release folder:

```bash
sha256sum -c SHA256SUMS
ssh-keygen -Y verify -f keys/allowed_signers -I release@cosmiccodex.app -n release@cosmiccodex.app \
    -s SHA256SUMS.sig < SHA256SUMS
minisign -V -p keys/minisign.pub -m SHA256SUMS -x SHA256SUMS.minisig2
```

Or with nothing but Python's standard library, both signatures included, on the folder or on its
archive read in memory with nothing unpacked:

```bash
python3 tools/ul_release_verify.py universal_language-2.0.0.tar.gz --key keys/allowed_signers \
    --minisign-key keys/minisign.pub --revoked keys/revoked.json --revoked-sig keys/revoked.json.sig
```

`tools/ul_release_verify.py` checks every file against `SHA256SUMS` and names any file the list
leaves out, any link, and any path that climbs out of the folder; it checks the Ed25519 signature
(RFC 8032) and the SLH-DSA signature (FIPS 205) in Python, and refuses a revocation file older than
one it has seen (`--seen-serial`). Its own SHA-256 for each version is in that version's
`SHA256SUMS`.

The tag is signed too, with the same Ed25519 key:

```bash
git -c gpg.ssh.allowedSignersFile=keys/allowed_signers tag -v 2.0.0
```

## Revoked versions and keys

`keys/revoked.json`, signed by `keys/revoked.json.sig`, lists every release version and signing key
that no longer counts, each with its date, a sentence saying why, and the version to use instead. Its
serial only grows, and this repository's history keeps every serial it has had.

## What the tools here ask of a machine

| File | Lines | What it loads | What it reads and writes |
|---|---:|---|---|
| `fluency/ul_keys.py` | 1,518 | the Python standard library and numpy | the construction it is given on the command line, or a records file it is given; it writes to standard output only |
| `verify/keys/check.py` | 104 | the standard library, and `fluency/ul_keys.py` | `fluency/records.jsonl`, or the records file it is given; standard output only |
| `verify/*/check.py` (four more) | 163 to 486 | the standard library; numpy and Pillow for `composite-rule` | `composite-rule` reads the three sheet images in its own folder, `generator-layers` reads `uws/register/derivation-register.json`, and the other two compute from nothing but their own code; each writes to standard output only |
| `tools/entry_points.py` | 198 | the standard library | the sources it names; `build` writes `FOR-AI.md` and `index.json` |
| `tools/check_tree.py` | 186 | the standard library, and `git ls-files` | the tracked files; it writes nothing |
| `tools/ul_release_verify.py` | 947 | the standard library | the release folder or archive, and the key files it is given; it writes nothing, and unpacks nothing |
| `checking/` (`run_all.py`, `core/key.py`, `semantic/`, `sentinel/`, `eval/scope.py`, `learn/`, `bridge/`) | | the standard library, and `checking/ul_keys.py` with numpy wherever a construction is keyed | the files of `checking/` and the files named on the command line; each writes to standard output, or to a path it is given (`run_all.py` to a temporary folder it removes). `sentinel/receive.py`, `learn/exercises.py`, `run_all.py` and the conformance runner start child processes of their own, each waited for |
| `tools/checking_pack.py` | | the standard library | `checking/` and the release files it copies there; `build` writes `checking/`'s generated files, `check` writes nothing, and `bare` writes only a temporary folder it removes |
| `ul-forge/` | | Rust crates; `ul-api`, `ul-mcp`, `ul-transceiver` and `ul-wasm` face the outside | see `ul-forge/README.md` |

None of the Python files opens a network connection, reads a key from the environment, or starts a
model client. `fluency/ul_keys.py` imports nothing outside the standard library but numpy, and builds
no code from its input.

## What an independent reviewer might read first

The review belongs to someone outside the project, and is invited through the private route above.
These are the questions worth an outside reader's time, with each finding given as file and line:

- Can any input a release or an agent supplies reach code loading, a child process, a write outside
  a given path, or the network, in the Python files above?
- `fluency/ul_keys.py` parses construction strings: how does its parser behave on deep nesting and on
  very large numbers?
- For the Rust crates that face the outside (`ul-api`, `ul-mcp`, `ul-transceiver`, `ul-wasm`), the same
  questions. Their line-by-line review here is the next construction, before any of them is offered
  as a server beyond this repository.
