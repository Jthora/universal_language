#!/usr/bin/env python3
"""Check a Universal Language release before anything in it runs.

    python3 ul_release_verify.py RELEASE --key allowed_signers
    python3 ul_release_verify.py RELEASE --key allowed_signers --revoked revoked.json \
                                 --revoked-sig revoked.json.sig
    python3 ul_release_verify.py RELEASE --key allowed_signers --minisign-key minisign.pub
    python3 ul_release_verify.py RELEASE --hashes-only
    python3 ul_release_verify.py --fingerprint allowed_signers

RELEASE is a release folder, or its .tar.gz, .tgz, .tar or .zip. An archive is read in memory and
nothing in it is written to disk, so a member with a path that climbs out of its folder, a link or
a device is named and never created.

What is checked, in order:

  files       SHA256SUMS lists every file in the release except itself and its signature files
              (SHA256SUMS.sig), each file's SHA-256 matches its line, and nothing else is there:
              an unlisted file, a missing file, a link or a special file is named.
  signature   SHA256SUMS.sig is an OpenSSH signature (ssh-keygen -Y sign) in the release
              namespace, made by a key that the allowed_signers file you give lists for the
              release principal. The Ed25519 check is written here in Python (RFC 8032), so no
              other program is needed. ssh-keygen -Y verify checks the same signature.
  post-quantum  With --minisign-key, SHA256SUMS.minisig2 is a minisign 2 signature in
              SLH-DSA-SHA2-128s (FIPS 205), a signature whose security rests on SHA-256 alone,
              made by that key. It is checked here in Python too; minisign -V checks the same.
  revocation  With --revoked, the revocation file carries a valid signature (--revoked-sig) from a
              listed key,
              its serial is at least --seen-serial, and it lists neither this release's version
              nor the key that signed it.

The key file has to reach you by a route of its own. A copy inside a release was written by whoever
made that release, so it cannot show who that was. Compare the fingerprints this prints with the
ones published beside the release and in the universal_language repository.

Exit 0 when every check held, 1 when one did not, 2 when an argument or a file cannot be read.
It uses the Python standard library alone, reads the release and the files you name, writes only
to its output, opens no network connection and starts no process.
"""

from __future__ import annotations

import argparse
import base64
import fnmatch
import hashlib
import io
import json
import os
import re
import stat
import sys
import tarfile
import zipfile

#: The release principal and namespace the project signs under (ssh-keygen -Y sign -n NAMESPACE).
PRINCIPAL = "release@cosmiccodex.app"
NAMESPACE = "release@cosmiccodex.app"

SUMS = "SHA256SUMS"
#: Files beside SHA256SUMS that carry signatures over it, and so are not listed in it.
SIGNATURE_SUFFIXES = (".sig", ".minisig", ".minisig2")
MANIFEST = "RELEASE.json"

#: Archive limits: a member or a whole archive larger than these is named and not read further.
MAX_MEMBER_BYTES = 512 * 1024 * 1024
MAX_TOTAL_BYTES = 2 * 1024 * 1024 * 1024
#: Small files read whole (the sums, the signatures, the manifest).
META_BYTES = 4 * 1024 * 1024


# ── Ed25519 verification (RFC 8032, section 5.1.7; the reference code of its section 6) ─────────

_P = 2 ** 255 - 19
_L = 2 ** 252 + 27742317777372353535851937790883648493
_D = -121665 * pow(121666, _P - 2, _P) % _P
_SQRT_M1 = pow(2, (_P - 1) // 4, _P)


def _recover_x(y: int, sign: int):
    if y >= _P:
        return None
    x2 = (y * y - 1) * pow(_D * y * y + 1, _P - 2, _P) % _P
    if x2 == 0:
        return None if sign else 0
    x = pow(x2, (_P + 3) // 8, _P)
    if (x * x - x2) % _P != 0:
        x = x * _SQRT_M1 % _P
    if (x * x - x2) % _P != 0:
        return None
    if (x & 1) != sign:
        x = _P - x
    return x


def _add(p, q):
    a = (p[1] - p[0]) * (q[1] - q[0]) % _P
    b = (p[1] + p[0]) * (q[1] + q[0]) % _P
    c = 2 * p[3] * q[3] * _D % _P
    d = 2 * p[2] * q[2] % _P
    e, f, g, h = b - a, d - c, d + c, b + a
    return (e * f % _P, g * h % _P, f * g % _P, e * h % _P)


def _mul(s: int, p):
    q = (0, 1, 1, 0)
    while s > 0:
        if s & 1:
            q = _add(q, p)
        p = _add(p, p)
        s >>= 1
    return q


def _same(p, q) -> bool:
    return (p[0] * q[2] - q[0] * p[2]) % _P == 0 and (p[1] * q[2] - q[1] * p[2]) % _P == 0


def _decompress(b: bytes):
    if len(b) != 32:
        return None
    y = int.from_bytes(b, "little")
    sign = y >> 255
    y &= (1 << 255) - 1
    x = _recover_x(y, sign)
    if x is None:
        return None
    return (x, y, 1, x * y % _P)


_GY = 4 * pow(5, _P - 2, _P) % _P
_G = (_recover_x(_GY, 0), _GY, 1, _recover_x(_GY, 0) * _GY % _P)


def ed25519_verify(public: bytes, message: bytes, signature: bytes) -> bool:
    """True when ``signature`` is a valid Ed25519 signature of ``message`` under ``public``."""
    if len(public) != 32 or len(signature) != 64:
        return False
    a = _decompress(public)
    r = _decompress(signature[:32])
    if a is None or r is None:
        return False
    s = int.from_bytes(signature[32:], "little")
    if s >= _L:
        return False
    h = int.from_bytes(hashlib.sha512(signature[:32] + public + message).digest(), "little") % _L
    return _same(_mul(s, _G), _add(r, _mul(h, a)))


# ── SLH-DSA-SHA2-128s verification (FIPS 205, algorithms 5, 8, 11, 13, 17, 20 and 24) ───────────
# A hash-based signature: its security rests on SHA-256 alone, so a large quantum computer leaves
# it standing. minisign 2.0 signs with it (the .minisig2 files, context "minisign").

_SN, _SH, _SD, _SHP, _SA, _SK, _SLGW = 16, 63, 7, 9, 12, 14, 4
_SW = 1 << _SLGW
_SLEN1, _SLEN2 = 32, 3
_SLEN = _SLEN1 + _SLEN2
SLH_SIG_BYTES = _SN * (1 + _SK * (1 + _SA) + _SH + _SD * _SLEN)  # 7856
_WOTS_HASH, _WOTS_PK, _TREE, _FORS_TREE, _FORS_ROOTS = 0, 1, 2, 3, 4


class _Adrs:
    """The 32-byte address, written in its 22-byte compressed form for the SHA2 hashes."""

    __slots__ = ("layer", "tree", "type", "w1", "w2", "w3")

    def __init__(self):
        self.layer = self.tree = self.type = self.w1 = self.w2 = self.w3 = 0

    def copy(self):
        a = _Adrs()
        a.layer, a.tree, a.type, a.w1, a.w2, a.w3 = self.layer, self.tree, self.type, self.w1, self.w2, self.w3
        return a

    def set_type(self, t):  # setTypeAndClear
        self.type, self.w1, self.w2, self.w3 = t, 0, 0, 0

    def compressed(self) -> bytes:
        return (bytes([self.layer & 0xFF]) + (self.tree & ((1 << 64) - 1)).to_bytes(8, "big")
                + bytes([self.type & 0xFF]) + self.w1.to_bytes(4, "big") + self.w2.to_bytes(4, "big")
                + self.w3.to_bytes(4, "big"))


def _base_2b(x: bytes, b: int, out_len: int) -> list:
    i, bits, total, out = 0, 0, 0, []
    for _ in range(out_len):
        while bits < b:
            total = (total << 8) | x[i]
            i += 1
            bits += 8
        bits -= b
        out.append((total >> bits) & ((1 << b) - 1))
    return out


def _mgf1_sha256(seed: bytes, length: int) -> bytes:
    out, c = b"", 0
    while len(out) < length:
        out += hashlib.sha256(seed + c.to_bytes(4, "big")).digest()
        c += 1
    return out[:length]


def slh_dsa_verify(public: bytes, message: bytes, signature: bytes, context: bytes = b"") -> bool:
    """True when ``signature`` is a valid SLH-DSA-SHA2-128s signature (pure, with ``context``)."""
    if len(public) != 2 * _SN or len(signature) != SLH_SIG_BYTES or len(context) > 255:
        return False
    seed, root = public[:_SN], public[_SN:]
    base = hashlib.sha256(seed + bytes(64 - _SN))

    def th(adrs, m):  # F, H and T_l: SHA-256 over PK.seed, the padding, ADRSc and the input
        h = base.copy()
        h.update(adrs.compressed() + m)
        return h.digest()[:_SN]

    def wots_pk_from_sig(sig, m, adrs):  # algorithm 8, with chain (algorithm 5)
        msg = _base_2b(m, _SLGW, _SLEN1)
        csum = sum(_SW - 1 - x for x in msg) << ((8 - ((_SLEN2 * _SLGW) % 8)) % 8)
        msg += _base_2b(csum.to_bytes((_SLEN2 * _SLGW + 7) // 8, "big"), _SLGW, _SLEN2)
        tmp = []
        for i in range(_SLEN):
            adrs.w2 = i
            x = sig[i * _SN:(i + 1) * _SN]
            for j in range(msg[i], _SW - 1):
                adrs.w3 = j
                x = th(adrs, x)
            tmp.append(x)
        pk_adrs = adrs.copy()
        pk_adrs.set_type(_WOTS_PK)
        pk_adrs.w1 = adrs.w1
        return th(pk_adrs, b"".join(tmp))

    def xmss_pk_from_sig(idx, sig_xmss, m, adrs):  # algorithm 11
        adrs.set_type(_WOTS_HASH)
        adrs.w1 = idx
        node = wots_pk_from_sig(sig_xmss[:_SLEN * _SN], m, adrs)
        auth = sig_xmss[_SLEN * _SN:]
        adrs.set_type(_TREE)
        adrs.w3 = idx
        for k in range(_SHP):
            adrs.w2 = k + 1
            a_k = auth[k * _SN:(k + 1) * _SN]
            if (idx >> k) & 1 == 0:
                adrs.w3 //= 2
                node = th(adrs, node + a_k)
            else:
                adrs.w3 = (adrs.w3 - 1) // 2
                node = th(adrs, a_k + node)
        return node

    def fors_pk_from_sig(sig_fors, md, adrs):  # algorithm 17
        idx = _base_2b(md, _SA, _SK)
        roots = []
        step = (1 + _SA) * _SN
        for i in range(_SK):
            part = sig_fors[i * step:(i + 1) * step]
            adrs.w2 = 0
            adrs.w3 = (i << _SA) + idx[i]
            node = th(adrs, part[:_SN])
            auth = part[_SN:]
            for j in range(_SA):
                adrs.w2 = j + 1
                a_j = auth[j * _SN:(j + 1) * _SN]
                if (idx[i] >> j) & 1 == 0:
                    adrs.w3 //= 2
                    node = th(adrs, node + a_j)
                else:
                    adrs.w3 = (adrs.w3 - 1) // 2
                    node = th(adrs, a_j + node)
            roots.append(node)
        pk_adrs = adrs.copy()
        pk_adrs.set_type(_FORS_ROOTS)
        pk_adrs.w1 = adrs.w1
        return th(pk_adrs, b"".join(roots))

    m = bytes([0, len(context)]) + context + message  # algorithm 24: pure signing with a context
    r = signature[:_SN]
    fors_len = _SK * (1 + _SA) * _SN
    sig_fors, sig_ht = signature[_SN:_SN + fors_len], signature[_SN + fors_len:]
    digest = _mgf1_sha256(r + seed + hashlib.sha256(r + seed + root + m).digest(), 30)  # H_msg
    md = digest[:21]
    idx_tree = int.from_bytes(digest[21:28], "big") & ((1 << (_SH - _SH // _SD)) - 1)
    idx_leaf = int.from_bytes(digest[28:30], "big") & ((1 << (_SH // _SD)) - 1)
    adrs = _Adrs()  # algorithm 20
    adrs.tree = idx_tree
    adrs.set_type(_FORS_TREE)
    adrs.w1 = idx_leaf
    node = fors_pk_from_sig(sig_fors, md, adrs)
    xmss_len = (_SLEN + _SHP) * _SN  # algorithm 13, the hypertree
    adrs = _Adrs()
    adrs.tree = idx_tree
    node = xmss_pk_from_sig(idx_leaf, sig_ht[:xmss_len], node, adrs)
    for j in range(1, _SD):
        idx_leaf = idx_tree & ((1 << _SHP) - 1)
        idx_tree >>= _SHP
        adrs = _Adrs()
        adrs.layer, adrs.tree = j, idx_tree
        node = xmss_pk_from_sig(idx_leaf, sig_ht[j * xmss_len:(j + 1) * xmss_len], node, adrs)
    return node == root


# ── minisign keys and signatures (minisign 2.0, by Frank Denis) ──────────────────────────────────

MINISIGN_CONTEXT = b"minisign"


def _minisign_lines(text: str) -> list:
    return [ln.rstrip("\r") for ln in text.splitlines() if ln.strip()]


def parse_minisign_key(text: str) -> dict:
    """{'alg', 'id', 'public'} from a minisign public key file (or its one base64 line)."""
    lines = [ln for ln in _minisign_lines(text) if not ln.startswith("untrusted comment:")]
    if not lines:
        raise Unreadable("it holds no key line")
    try:
        raw = base64.b64decode(lines[0].strip(), validate=True)
    except ValueError:
        raise Unreadable("its key line is not base64")
    alg = raw[:2]
    if alg == b"SL" and len(raw) == 2 + 8 + 2 * _SN:
        return {"alg": "SL", "id": raw[2:10], "public": raw[10:]}
    if alg == b"Ed" and len(raw) == 2 + 8 + 32:
        return {"alg": "Ed", "id": raw[2:10], "public": raw[10:]}
    raise Unreadable(f"its key is {alg!r} of {len(raw)} bytes; this reads SLH-DSA (SL) and Ed25519 (Ed) keys")


def check_minisign(message: bytes, sig_text: str, keys: list) -> tuple:
    """(held, words, key id as hex or None). Checks SLH-DSA (.minisig2) and Ed25519 (.minisig)."""
    lines = _minisign_lines(sig_text)
    body = [ln for ln in lines if not ln.startswith(("untrusted comment:", "trusted comment:"))]
    trusted = [ln for ln in lines if ln.startswith("trusted comment:")]
    if not body or not trusted:
        return False, "the minisign signature lacks its signature line or its trusted comment", None
    try:
        raw = base64.b64decode(body[0], validate=True)
    except ValueError:
        return False, "the minisign signature line is not base64", None
    comment = trusted[0][len("trusted comment:"):].lstrip(" ").encode("utf-8")
    alg, kid, sig = raw[:2], raw[2:10], raw[10:]
    key = next((k for k in keys if k["id"] == kid), None)
    if key is None:
        return False, f"it was made by minisign key {kid.hex().upper()}, which the key file does not hold", kid.hex()
    if alg == b"SL":
        if key["alg"] != "SL":
            return False, "an SLH-DSA signature checked against an Ed25519 key", kid.hex()
        ok = slh_dsa_verify(key["public"], hashlib.sha256(message).digest() + comment, sig, MINISIGN_CONTEXT)
        words = "SLH-DSA-SHA2-128s"
    elif alg in (b"ED", b"Ed"):
        if key["alg"] != "Ed" or len(body) < 2:
            return False, "an Ed25519 minisign signature without its key or its global signature", kid.hex()
        signed = hashlib.blake2b(message, digest_size=64).digest() if alg == b"ED" else message
        try:
            glob = base64.b64decode(body[1], validate=True)
        except ValueError:
            return False, "the global signature line is not base64", kid.hex()
        ok = ed25519_verify(key["public"], signed, sig) and ed25519_verify(key["public"], sig + comment, glob)
        words = "Ed25519"
    else:
        return False, f"its algorithm {alg!r} is not one this checks", kid.hex()
    if not ok:
        return False, f"the {words} signature by minisign key {kid.hex().upper()} does not match these bytes", kid.hex()
    return True, f"{words}, made by minisign key {kid.hex().upper()} (trusted comment: {comment.decode('utf-8', 'replace')})", kid.hex()


# ── OpenSSH signatures (PROTOCOL.sshsig) and allowed_signers (ssh-keygen(1)) ─────────────────────

class Unreadable(Exception):
    """A file or argument that cannot be read as what it is meant to be."""


def _take_string(buf: bytes, at: int):
    if at + 4 > len(buf):
        raise Unreadable("it ends inside a length field")
    n = int.from_bytes(buf[at:at + 4], "big")
    if at + 4 + n > len(buf):
        raise Unreadable("a field runs past its end")
    return buf[at + 4:at + 4 + n], at + 4 + n


def _string(b: bytes) -> bytes:
    return len(b).to_bytes(4, "big") + b


def key_blob(public: bytes) -> bytes:
    """The OpenSSH wire form of an Ed25519 public key."""
    return _string(b"ssh-ed25519") + _string(public)


def fingerprint(public: bytes) -> str:
    """The fingerprint ssh-keygen -l prints for an Ed25519 key: SHA256 and base64 without padding."""
    return "SHA256:" + base64.b64encode(hashlib.sha256(key_blob(public)).digest()).decode().rstrip("=")


def _ed25519_from_blob(blob: bytes) -> bytes:
    kind, at = _take_string(blob, 0)
    if kind != b"ssh-ed25519":
        raise Unreadable(f"its key is {kind.decode(errors='replace')}, and this checks ssh-ed25519 keys")
    pub, at = _take_string(blob, at)
    if at != len(blob) or len(pub) != 32:
        raise Unreadable("its Ed25519 key is not 32 bytes")
    return pub


def parse_sshsig(text: str) -> dict:
    """The fields of an armored OpenSSH signature."""
    m = re.search(r"-----BEGIN SSH SIGNATURE-----(.*?)-----END SSH SIGNATURE-----", text, re.S)
    if not m:
        raise Unreadable("it has no BEGIN SSH SIGNATURE ... END SSH SIGNATURE block")
    try:
        blob = base64.b64decode("".join(m.group(1).split()), validate=True)
    except ValueError:
        raise Unreadable("its body is not base64")
    if blob[:6] != b"SSHSIG":
        raise Unreadable("it does not start with the SSHSIG preamble")
    if int.from_bytes(blob[6:10], "big") != 1:
        raise Unreadable(f"it is signature version {int.from_bytes(blob[6:10], 'big')}, and this reads version 1")
    at = 10
    pk, at = _take_string(blob, at)
    namespace, at = _take_string(blob, at)
    reserved, at = _take_string(blob, at)
    hash_alg, at = _take_string(blob, at)
    sig, at = _take_string(blob, at)
    if at != len(blob):
        raise Unreadable("it has bytes after its signature")
    kind, sat = _take_string(sig, 0)
    if kind != b"ssh-ed25519":
        raise Unreadable(f"it is a {kind.decode(errors='replace')} signature, and this checks ssh-ed25519")
    raw, sat = _take_string(sig, sat)
    if sat != len(sig) or len(raw) != 64:
        raise Unreadable("its Ed25519 signature is not 64 bytes")
    return {"public": _ed25519_from_blob(pk), "namespace": namespace.decode("utf-8", "replace"),
            "reserved": reserved, "hash": hash_alg.decode("ascii", "replace"), "signature": raw}


def sshsig_signed_data(namespace: str, reserved: bytes, hash_alg: str, message: bytes) -> bytes:
    """What an OpenSSH file signature signs: the preamble, the namespace, and the message's hash."""
    h = {"sha256": hashlib.sha256, "sha512": hashlib.sha512}[hash_alg](message).digest()
    return (b"SSHSIG" + _string(namespace.encode()) + _string(reserved) + _string(hash_alg.encode())
            + _string(h))


def _split_fields(line: str) -> list:
    out, cur, quoted = [], "", False
    for ch in line:
        if ch == '"':
            quoted = not quoted
            cur += ch
        elif ch.isspace() and not quoted:
            if cur:
                out.append(cur)
                cur = ""
        else:
            cur += ch
    if cur:
        out.append(cur)
    return out


def _split_options(text: str) -> dict:
    opts, cur, quoted = [], "", False
    for ch in text:
        if ch == '"':
            quoted = not quoted
        if ch == "," and not quoted:
            opts.append(cur)
            cur = ""
        else:
            cur += ch
    if cur:
        opts.append(cur)
    out = {}
    for o in opts:
        k, _, v = o.partition("=")
        out[k.strip().lower()] = v.strip().strip('"') if _ else True
    return out


def parse_allowed_signers(text: str) -> tuple:
    """(entries, notes). Each entry holds its principal patterns, namespaces (or None for any) and
    its Ed25519 key. Lines this cannot use are skipped with a note."""
    entries, notes = [], []
    for n, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        f = _split_fields(line)
        if len(f) < 3:
            notes.append(f"line {n}: fewer than three fields, skipped")
            continue
        principals = f[0].strip('"')
        if f[1].startswith(("ssh-", "ecdsa-", "sk-")):
            opts, kind, b64 = {}, f[1], f[2]
        elif len(f) >= 4:
            opts, kind, b64 = _split_options(f[1]), f[2], f[3]
        else:
            notes.append(f"line {n}: no key after its options, skipped")
            continue
        if opts.get("cert-authority"):
            notes.append(f"line {n}: a certificate authority, which this does not check, skipped")
            continue
        if kind != "ssh-ed25519":
            notes.append(f"line {n}: a {kind} key, which this does not check, skipped")
            continue
        try:
            pub = _ed25519_from_blob(base64.b64decode(b64, validate=True))
        except (ValueError, Unreadable) as e:
            notes.append(f"line {n}: its key cannot be read ({e}), skipped")
            continue
        if "valid-after" in opts or "valid-before" in opts:
            notes.append(f"line {n}: valid-after and valid-before are not read here; the revocation "
                         f"file says which keys no longer count")
        ns = opts.get("namespaces")
        entries.append({"principals": [p for p in principals.split(",") if p],
                        "namespaces": [x for x in ns.split(",") if x] if isinstance(ns, str) else None,
                        "public": pub, "line": n})
    return entries, notes


def _matches(patterns: list, name: str) -> bool:
    hit = False
    for p in patterns:
        if p.startswith("!"):
            if fnmatch.fnmatchcase(name, p[1:]):
                return False
        elif fnmatch.fnmatchcase(name, p):
            hit = True
    return hit


def check_signature(message: bytes, sig_text: str, signers: list, principal: str, namespace: str) -> tuple:
    """(held, words, fingerprint of the signing key or None)."""
    try:
        s = parse_sshsig(sig_text)
    except Unreadable as e:
        return False, f"the signature cannot be read: {e}", None
    fp = fingerprint(s["public"])
    if s["namespace"] != namespace:
        return False, (f"it was made in namespace {s['namespace']!r}, not {namespace!r}, so it signs "
                       f"something other than a release"), fp
    if s["hash"] not in ("sha256", "sha512"):
        return False, f"it hashes with {s['hash']!r}; OpenSSH signatures use sha256 or sha512", fp
    listed = [e for e in signers if e["public"] == s["public"]]
    if not listed:
        return False, (f"it was made by key {fp}, which the key file does not list. Compare the "
                       f"fingerprints published beside the release"), fp
    usable = [e for e in listed if _matches(e["principals"], principal)
              and (e["namespaces"] is None or any(fnmatch.fnmatchcase(namespace, x) for x in e["namespaces"]))]
    if not usable:
        return False, (f"key {fp} is listed, but not for principal {principal!r} in namespace "
                       f"{namespace!r}"), fp
    data = sshsig_signed_data(s["namespace"], s["reserved"], s["hash"], message)
    if not ed25519_verify(s["public"], data, s["signature"]):
        return False, f"the signature by key {fp} does not match these bytes", fp
    return True, f"made by key {fp} for {principal}", fp


# ── reading a release: a folder, or an archive in memory ─────────────────────────────────────────

_SAFE_PART = re.compile(r"^[^\x00-\x1f\\/]+$")


def safe_relpath(name: str) -> str | None:
    """The path as given when it stays inside its folder, else None."""
    if not name or name.startswith("/") or "\\" in name:
        return None
    parts = name.split("/")
    if any(p in ("", ".", "..") or not _SAFE_PART.match(p) for p in parts):
        return None
    return name


class Tree:
    """A release's files: path -> (sha256, bytes), the small files' content, and what was found
    along the way that is not a regular file."""

    def __init__(self):
        self.files, self.content, self.problems = {}, {}, []

    def add(self, path: str, stream, size_hint: int | None = None):
        h, n, keep = hashlib.sha256(), 0, bytearray()
        while True:
            chunk = stream.read(1 << 20)
            if not chunk:
                break
            n += len(chunk)
            if n > MAX_MEMBER_BYTES:
                self.problems.append(f"{path}: larger than {MAX_MEMBER_BYTES} bytes, not read further")
                return
            h.update(chunk)
            if n <= META_BYTES:
                keep += chunk
        self.files[path] = (h.hexdigest(), n)
        if n <= META_BYTES and (path.rsplit("/", 1)[-1].startswith(SUMS) or path == MANIFEST):
            self.content[path] = bytes(keep)


def read_folder(root: str) -> Tree:
    t = Tree()
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        rel_dir = os.path.relpath(dirpath, root).replace(os.sep, "/")
        rel_dir = "" if rel_dir == "." else rel_dir + "/"
        for d in list(dirnames):
            if os.path.islink(os.path.join(dirpath, d)):
                t.problems.append(f"{rel_dir}{d}: a link to a folder; a release holds no links")
                dirnames.remove(d)
        dirnames.sort()
        for f in sorted(filenames):
            full = os.path.join(dirpath, f)
            st = os.lstat(full)
            rel = rel_dir + f
            if stat.S_ISLNK(st.st_mode):
                t.problems.append(f"{rel}: a link; a release holds no links")
            elif not stat.S_ISREG(st.st_mode):
                t.problems.append(f"{rel}: not a regular file")
            else:
                with open(full, "rb") as fh:
                    t.add(rel, fh)
    return t


def _strip_top(names: list) -> tuple:
    tops = {n.split("/", 1)[0] for n in names}
    if len(tops) != 1:
        return None, f"it holds {len(tops)} top-level entries; a release archive holds one folder"
    return tops.pop(), None


def read_archive(path: str) -> Tree:
    t = Tree()
    total = 0
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            infos = z.infolist()
            top, err = _strip_top([i.filename.rstrip("/") for i in infos])
            if err:
                t.problems.append(err)
                return t
            seen = set()
            for i in infos:
                name = i.filename
                kind = (i.external_attr >> 16) & 0o170000
                if name.endswith("/"):
                    continue
                if safe_relpath(name) is None:
                    t.problems.append(f"{name!r}: a member path that leaves its folder or is not plain")
                    continue
                if kind not in (0, stat.S_IFREG):
                    t.problems.append(f"{name}: not a regular file (a link or a device)")
                    continue
                if i.flag_bits & 0x1:
                    t.problems.append(f"{name}: encrypted")
                    continue
                if name in seen:
                    t.problems.append(f"{name}: in the archive twice")
                    continue
                seen.add(name)
                rel = name[len(top) + 1:]
                if not rel:
                    continue
                total += i.file_size
                if total > MAX_TOTAL_BYTES:
                    t.problems.append(f"larger than {MAX_TOTAL_BYTES} bytes unpacked, not read further")
                    return t
                with z.open(i) as fh:
                    t.add(rel, fh)
        return t
    try:
        tf = tarfile.open(path, mode="r:*")
    except tarfile.TarError as e:
        raise Unreadable(f"{path} is neither a zip nor a tar archive ({e})")
    with tf:
        members = tf.getmembers()
        top, err = _strip_top([m.name.rstrip("/") for m in members])
        if err:
            t.problems.append(err)
            return t
        seen = set()
        for m in members:
            name = m.name
            if m.isdir():
                if safe_relpath(name.rstrip("/")) is None:
                    t.problems.append(f"{name!r}: a member path that leaves its folder or is not plain")
                continue
            if safe_relpath(name) is None:
                t.problems.append(f"{name!r}: a member path that leaves its folder or is not plain")
                continue
            if not m.isreg():
                t.problems.append(f"{name}: not a regular file (a link or a device)")
                continue
            if name in seen:
                t.problems.append(f"{name}: in the archive twice")
                continue
            seen.add(name)
            total += m.size
            if total > MAX_TOTAL_BYTES:
                t.problems.append(f"larger than {MAX_TOTAL_BYTES} bytes unpacked, not read further")
                return t
            rel = name[len(top) + 1:]
            fh = tf.extractfile(m)
            t.add(rel, fh if fh is not None else io.BytesIO(b""))
    return t


def read_release(path: str) -> Tree:
    if os.path.isdir(path):
        return read_folder(path)
    if os.path.isfile(path):
        return read_archive(path)
    raise Unreadable(f"{path} is neither a folder nor a file")


# ── the checks ────────────────────────────────────────────────────────────────────────────────────

_SUM_LINE = re.compile(r"^([0-9a-f]{64}) [ *](.+)$")


def parse_sums(text: str) -> tuple:
    """(path -> sha256, problems)."""
    listed, problems = {}, []
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        m = _SUM_LINE.match(line)
        if not m:
            problems.append(f"{SUMS} line {n} is not '<64 hex digits>  <path>'")
            continue
        h, name = m.groups()
        if safe_relpath(name) is None:
            problems.append(f"{SUMS} line {n} names {name!r}, a path that leaves the release folder")
            continue
        if name in listed:
            problems.append(f"{SUMS} lists {name} twice")
            continue
        listed[name] = h
    return listed, problems


def _is_signature_file(path: str) -> bool:
    return any(path == SUMS + s for s in SIGNATURE_SUFFIXES)


def check_files(tree: Tree) -> tuple:
    """(held, lines)."""
    lines = list(tree.problems)
    if SUMS not in tree.files:
        return False, lines + [f"no {SUMS} at the top of the release, so nothing says what it holds"]
    listed, problems = parse_sums(tree.content.get(SUMS, b"").decode("utf-8", "replace"))
    lines += problems
    present = {p for p in tree.files if p != SUMS and not _is_signature_file(p)}
    for p in sorted(set(listed) - present):
        lines.append(f"{p}: listed in {SUMS} and missing")
    for p in sorted(present - set(listed)):
        lines.append(f"{p}: present and not listed in {SUMS}; nothing vouches for it")
    for p in sorted(set(listed) & present):
        if tree.files[p][0] != listed[p]:
            lines.append(f"{p}: its SHA-256 is {tree.files[p][0]}, and {SUMS} says {listed[p]}")
    held = not lines
    if held:
        lines.append(f"{len(listed)} files, each matching its line in {SUMS}, and no other file")
    return held, lines


def release_version(tree: Tree):
    raw = tree.content.get(MANIFEST)
    if raw is None:
        return None
    try:
        return json.loads(raw.decode("utf-8")).get("version")
    except (ValueError, AttributeError):
        return None


def _check_any(message: bytes, sig_text: str, signers: list, mkeys: list, principal: str, namespace: str):
    """An OpenSSH or a minisign signature, told apart by its first line: (held, words, signer id)."""
    if "BEGIN SSH SIGNATURE" in sig_text:
        return check_signature(message, sig_text, signers, principal, namespace)
    if sig_text.lstrip().startswith("untrusted comment:"):
        ok, words, kid = check_minisign(message, sig_text, mkeys)
        return ok, words, f"minisign:{kid.upper()}" if kid else None
    return False, "it is neither an OpenSSH nor a minisign signature", None


def load_revoked(path: str, sig_path: str, signers: list, principal: str, namespace: str,
                 seen_serial: int, mkeys: list | None = None) -> tuple:
    """(revoked dict or None, held, lines)."""
    try:
        raw = open(path, "rb").read()
    except OSError as e:
        raise Unreadable(f"the revocation file {path} cannot be read ({e.strerror})")
    try:
        sig = open(sig_path, encoding="utf-8").read()
    except OSError:
        return None, False, [f"the revocation file's signature {sig_path} cannot be read, so the file "
                             f"may not be the project's"]
    ok, words, _ = _check_any(raw, sig, signers, mkeys or [], principal, namespace)
    if not ok:
        return None, False, [f"the revocation file's signature does not hold: {words}"]
    try:
        doc = json.loads(raw.decode("utf-8"))
    except ValueError:
        return None, False, ["the revocation file is signed but is not JSON"]
    serial = doc.get("serial")
    if not isinstance(serial, int):
        return None, False, ["the revocation file has no whole-number serial"]
    if serial < seen_serial:
        return None, False, [f"the revocation file is serial {serial}, older than serial {seen_serial} "
                             f"you have already seen; an older copy can hide a newer revocation"]
    return doc, True, [f"the revocation file is serial {serial}, signed: {words}"]


def verify(path: str, key_file: str | None = None, revoked_file: str | None = None,
           principal: str = PRINCIPAL, namespace: str = NAMESPACE, hashes_only: bool = False,
           seen_serial: int = 0, revoked_sig: str | None = None, minisign_keys: list | None = None) -> tuple:
    """(exit code, lines). Every check that ran says what it found. Each key given must have its
    signature in the release, and each such signature must hold."""
    out = []
    tree = read_release(path)
    files_ok, lines = check_files(tree)
    out.append(("files", files_ok, lines))
    held = files_ok
    signers, mkeys, signed_by = [], [], []
    sums = tree.content.get(SUMS, b"")
    if hashes_only:
        out.append(("signature", None, ["not checked (--hashes-only): the files are intact as listed, "
                                        "and who made them is unchecked"]))
    if key_file and not hashes_only:
        signers, notes = parse_allowed_signers(open(key_file, encoding="utf-8").read())
        if not signers:
            raise Unreadable(f"the key file {key_file} lists no Ed25519 key this can use"
                             + (": " + "; ".join(notes) if notes else ""))
        raw_sig = tree.content.get(SUMS + ".sig")
        if raw_sig is None:
            out.append(("signature", False, [f"no {SUMS}.sig in the release, so nothing says who made it"]))
            held = False
        else:
            ok, words, fp = check_signature(sums, raw_sig.decode("utf-8", "replace"), signers, principal,
                                            namespace)
            out.append(("signature", ok, [words] + notes))
            held = held and ok
            if fp:
                signed_by.append(fp)
    for mk in ([] if hashes_only else minisign_keys or []):
        try:
            key = parse_minisign_key(open(mk, encoding="utf-8").read())
        except Unreadable as e:
            raise Unreadable(f"the minisign key file {mk} cannot be read: {e}")
        mkeys.append(key)
        name = SUMS + (".minisig2" if key["alg"] == "SL" else ".minisig")
        label = "post-quantum signature" if key["alg"] == "SL" else "minisign signature"
        raw_sig = tree.content.get(name)
        if raw_sig is None:
            out.append((label, False, [f"no {name} in the release for minisign key {key['id'].hex().upper()}"]))
            held = False
            continue
        ok, words, kid = check_minisign(sums, raw_sig.decode("utf-8", "replace"), [key])
        out.append((label, ok, [words]))
        held = held and ok
        if kid:
            signed_by.append(f"minisign:{kid.upper()}")
    if revoked_file:
        if hashes_only or not (signers or mkeys):
            raise Unreadable("--revoked needs --key or --minisign-key, since the revocation file is checked "
                             "by its signature")
        doc, ok, lines = load_revoked(revoked_file, revoked_sig or revoked_file + ".sig", signers,
                                      principal, namespace, seen_serial, mkeys)
        version = release_version(tree)
        if ok:
            for v in doc.get("versions", []):
                if version is not None and v.get("version") == version:
                    ok = False
                    lines.append(f"version {version} is revoked: {v.get('words', '')}"
                                 + (f" Use {v['use_instead']} instead." if v.get("use_instead") else ""))
            for k in doc.get("keys", []):
                if k.get("fingerprint") in signed_by:
                    ok = False
                    lines.append(f"the key that signed this release, {k['fingerprint']}, is revoked: "
                                 f"{k.get('words', '')}")
            if ok:
                lines.append(f"neither version {version} nor the key{'s' if len(signed_by) > 1 else ''} "
                             f"{', '.join(signed_by) or 'given'} is revoked")
        out.append(("revocation", ok, lines))
        held = held and ok
    return (0 if held else 1), out


def describe(path: str, results: list, code: int) -> str:
    rows = [f"release: {path}"]
    for name, ok, lines in results:
        mark = "held" if ok else ("not checked" if ok is None else "DID NOT HOLD")
        rows.append(f"  {name}: {mark}")
        rows += [f"    {x}" for x in lines]
    rows.append("every check held" if code == 0 else
                "a check did not hold: run nothing from this release until the lines above are explained")
    return "\n".join(rows)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("release", nargs="?", help="a release folder, or its .tar.gz, .tgz, .tar or .zip")
    ap.add_argument("--key", metavar="ALLOWED_SIGNERS", help="the project's allowed_signers file")
    ap.add_argument("--minisign-key", action="append", default=[], metavar="PUB",
                    help="a minisign public key; an SLH-DSA key checks SHA256SUMS.minisig2 (repeatable)")
    ap.add_argument("--revoked", metavar="REVOKED_JSON", help="the revocation file")
    ap.add_argument("--revoked-sig", metavar="SIG", help="the revocation file's signature (revoked.json.sig)")
    ap.add_argument("--seen-serial", type=int, default=0, metavar="N",
                    help="the highest revocation serial you have seen; an older file is refused")
    ap.add_argument("--hashes-only", action="store_true", help="check the files against SHA256SUMS only")
    ap.add_argument("--principal", default=PRINCIPAL, help=f"the signer's principal (default {PRINCIPAL})")
    ap.add_argument("--namespace", default=NAMESPACE, help=f"the signature namespace (default {NAMESPACE})")
    ap.add_argument("--fingerprint", metavar="ALLOWED_SIGNERS",
                    help="print the fingerprint of every key the file lists, and stop")
    a = ap.parse_args(argv)
    try:
        if a.fingerprint:
            text = open(a.fingerprint, encoding="utf-8").read()
            if text.lstrip().startswith("untrusted comment:") or text.strip()[:2] in ("U0", "RW"):
                k = parse_minisign_key(text)
                kind = "SLH-DSA-SHA2-128s" if k["alg"] == "SL" else "Ed25519"
                print(f"minisign:{k['id'].hex().upper()}  {kind}")
                return 0
            signers, notes = parse_allowed_signers(text)
            for s in signers:
                ns = ",".join(s["namespaces"]) if s["namespaces"] else "any namespace"
                print(f"{fingerprint(s['public'])}  {','.join(s['principals'])}  ({ns})")
            for n in notes:
                print(n, file=sys.stderr)
            return 0 if signers else 1
        if not a.release:
            ap.error("give a release folder or archive")
        if not a.key and not a.minisign_key and not a.hashes_only:
            ap.error("give --key ALLOWED_SIGNERS or --minisign-key PUB to check who made the release, "
                     "or --hashes-only to check the files alone")
        if bool(a.revoked) != bool(a.revoked_sig):
            ap.error("give --revoked and --revoked-sig together: the revocation file counts only with "
                     "its signature")
        code, results = verify(a.release, a.key, a.revoked, a.principal, a.namespace, a.hashes_only,
                               a.seen_serial, a.revoked_sig, a.minisign_key)
    except (Unreadable, OSError, UnicodeDecodeError) as e:
        print(f"ul_release_verify: {e}", file=sys.stderr)
        return 2
    print(describe(a.release, results, code))
    return code


if __name__ == "__main__":
    sys.exit(main())
