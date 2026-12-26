# keys/

The public files of the release key: a project key, tied to no name, that signs each release's
`SHA256SUMS` and its tag. The private key never enters a repository.

| File | What it holds |
|---|---|
| `allowed_signers` | the key, for the principal `release@cosmiccodex.app` in the namespaces `release@cosmiccodex.app` (the release) and `git` (the tag), as `ssh-keygen -Y verify` and `tools/ul_release_verify.py --key` read it |
| `fingerprints.txt` | the key's fingerprint |
| `revoked.json`, `revoked.json.sig` | the release versions and keys that no longer count, and the signature over that list; its serial only grows |

`SECURITY.md` gives the commands that check a release with them. A key file carried inside a
release was written by whoever made that release, so compare the fingerprint with a copy that
reached you by another route before you rely on it.
