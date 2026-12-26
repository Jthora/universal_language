#!/usr/bin/env python3
"""Write the checking folder's generated files from the release around it, check them, and run the
folder from a bare copy.

    python3 tools/checking_pack.py build            write the generated files of checking/
    python3 tools/checking_pack.py check            exit 1 when one differs from what build writes
    python3 tools/checking_pack.py bare [--bundle]  copy checking/ alone into an empty folder and run
                                                    every check there (with --bundle, fluency/ beside it)

checking/ is the first checking package: the tools that run today for checking Universal Language
records by recomputing them, each part with its reach stated as a family of constructions, a grain
and a stepping (checking/README.md). Most of its files are its own source. These are generated:

  copies         core/ONTOLOGY.md, core/ONTOLOGY-AI-ADDENDUM.md and core/KEYS.md from the release's
                 ONTOLOGY.md, ONTOLOGY-AI-ADDENDUM.md and fluency/KEYS.md; LICENSE; and
                 sentinel/ul_release_verify.py from tools/
  data           eval/scope.jsonl (eval/scope.py write) and semantic/pairs.jsonl (semantic/pairs.py
                 make over fluency/records.jsonl)
  manifests      contents.json (the parts, their files and reach, and every check with what it should
                 print, from checking/run_all.py), the contents block of README.md between its two
                 markers, compatibility.json, RELEASE.json, and SHA256SUMS last, over every other file

build runs the folder's own tools for the data, with this Python, as python3 -I. check writes the
same files in memory and names each one that differs, then checks what build cannot write: the kit's
files against its MANIFEST.json, the kit's keyer against the folder's, every command run_all.py runs
shown on CHECK.md, no byte-code cache, no file named like a library module, and no path under one
machine's home folder. bare copies checking/ into a new temporary folder, runs checking/run_all.py
there under python3 -I, with a home and temporary folder of its own, PATH alone from the
environment, and no network interface where the machine allows it (unshare --user --net), then
checks every file against SHA256SUMS again and names any file the run added. Standard library only.
Exit 0 when everything held, 1 when something did not, 2 for an argument that cannot be read.
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import hashlib  # noqa: E402
import importlib.util  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
import shutil  # noqa: E402
import subprocess  # noqa: E402
import tempfile  # noqa: E402
from pathlib import Path  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "checking"
NAME, VERSION = "ul-checking", "2.0.0"
COPIES = {
    "core/ONTOLOGY.md": "ONTOLOGY.md",
    "core/ONTOLOGY-AI-ADDENDUM.md": "ONTOLOGY-AI-ADDENDUM.md",
    "core/KEYS.md": "fluency/KEYS.md",
    "LICENSE": "LICENSE",
    "sentinel/ul_release_verify.py": "tools/ul_release_verify.py",
}
#: Files carried in from the ul_agent repository, where the work that builds them lives. Each is
#: carried again by hand when its source changes; contents.json records the bytes carried.
CARRIED = {
    "ul_keys.py": "tools/ul_keys_core.py, the portable keyer, as it is",
    "sentinel/receive.py": "tools/ul_receive.py, with one line added: sys.dont_write_bytecode, so the verifier "
                           "it loads from its own folder leaves no byte-code cache there",
    "eval/conformance/keys.jsonl": "agents/conformance/keys.jsonl, as it is (tools/ul_conformance.py make)",
    "eval/reader-kit/": "written by tools/ul_reader_kit.py build, its conformance cases from this release's "
                        "fluency/records.jsonl, then three files changed and their SHA-256 written again in "
                        "MANIFEST.json (its changed_after_the_build says which)",
    "eval/controls/": "written by tools/ul_reader_kit.py controls for the kit's public set",
}
GENERATED_MARK = ("<!-- contents: written by tools/checking_pack.py build from checking/run_all.py and the "
                  "parts below; edit those, then build -->")
END_MARK = "<!-- end of contents -->"
MACHINE_PATH = re.compile(r"(/home/[a-z_][a-z0-9_-]*/|/Users/[A-Za-z][A-Za-z0-9_-]*/)")

#: The eight parts, each with one plain line. The first six have tools here; Guard and Recovery are
#: named once, as what comes next.
PARTS = [
    {"part": "Core", "does": "The method in short: the frame, and how a key is computed from a "
                             "construction's six grain strings and read block by block.",
     "files": ["core/ONTOLOGY.md", "core/ONTOLOGY-AI-ADDENDUM.md", "core/KEYS.md", "core/key.py",
               "core/examples/plus.json", "core/examples/plus-one-digit-changed.json"],
     "family": "every record that carries its six grain strings, and every definition text",
     "grain": "all six blocks, each recomputed from its own grain string",
     "stepping": "the stepping each key's header names (6, 12, 24, 48 and 96 in the sets here)",
     "needs": "Python 3, standard library"},
    {"part": "Semantic", "does": "Compare two constructions by the key blocks they share; see what a turn, a "
                                 "mirror or a change of scale leaves unchanged; minimal pairs that differ by "
                                 "one feature, one standing or a mirror.",
     "files": ["ul_keys.py", "semantic/compare.py", "semantic/examples.json", "semantic/pairs.py",
               "semantic/pairs.jsonl"],
     "family": "the constructions the keyer builds (dot, seg, lobe, ell, wave and spiral parts with their "
               "settings); the pairs over the records of the release's fluency/records.jsonl",
     "grain": "the six grains: the finest one two keys share, and the first at which they part",
     "stepping": "24 for the examples and the pairs; any stepping a construction string names",
     "needs": "Python 3 with numpy, for the keyer"},
    {"part": "Sentinel", "does": "Catch a changed key, string or record by recomputing it, beside the changes "
                                 "that must pass; check a received copy before using it or passing it on.",
     "files": ["sentinel/receive.py", "sentinel/ul_release_verify.py", "sentinel/changes.py", "SHA256SUMS",
               "RELEASE.json", "compatibility.json"],
     "family": "the 85 rows of eval/conformance/keys.jsonl that key a construction, counted by row (65 of "
               "them, of at most three features, for the characters and drift sections); inside the release, "
               "every record of fluency/records.jsonl",
     "grain": "the six grains; a change caught is named by the first block that parts",
     "stepping": "each row's own (6 to 96); drift moves each setting by 0.25, 0.45, 0.55 and 1 step",
     "needs": "Python 3, standard library; numpy for the rebuild"},
    {"part": "Eval", "does": "Rerunnable tests scored beside a shuffled null: the reader kit with practice, "
                             "public and held sets, control readers whose scores are known first, the "
                             "keyer conformance set, and the scope fixtures.",
     "files": ["eval/reader-kit/", "eval/controls/", "eval/conformance/keys.jsonl", "eval/scope.py",
               "eval/scope.jsonl"],
     "family": "the kit's 192 cases (three sets of 64: 48 renderings of 12 constructions, 6 drawings of runs "
               "the generator does not build yet, 10 questions); 571 conformance cases; one predicate over "
               "n = 1 to 5 objects for the scope fixtures",
     "grain": "the six grains for a reader's answers; the interpretation for the scope fixtures",
     "stepping": "24 for the drawings; 6, 12, 24 and 48 for parts; none for the scope fixtures",
     "needs": "Python 3, standard library; numpy to key a reader's construction strings"},
    {"part": "Learn", "does": "Short exercises, each answered by one command of this folder and checked by "
                              "running it again.",
     "files": ["learn/exercises.json", "learn/exercises.py"],
     "family": "the constructions and texts each exercise starts from", "grain": "as each exercise states",
     "stepping": "24", "needs": "Python 3 with numpy"},
    {"part": "Bridge", "does": "Exchange between programs: a construction string, its key and its grain "
                               "strings as the form two programs share, and a conformance run for any "
                               "keyer in any language.",
     "files": ["bridge/adapter.py", "eval/reader-kit/skill/ul-keyer-conformance/", "core/examples/plus.json"],
     "family": "the 571 conformance cases", "grain": "the six grains, case by case",
     "stepping": "the stepping each case names", "needs": "Python 3, standard library; the keyer under test"},
    {"part": "Guard", "does": "Permission checks and safe interruption.",
     "next": "Nothing here checks what an agent is permitted to do. No relationship between the definitions "
             "produces a permission; a permission check is other engineering, and the scope fixtures are "
             "the first set it might rest on."},
    {"part": "Recovery", "does": "Rollback to a known-good configuration.",
     "next": "A known-good record set is a set of keys that recompute, which Sentinel checks; that is as far "
             "as the definitions reach. Restoring a configuration is other engineering."},
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def tool(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-I", *args], cwd=str(PACK), capture_output=True, text=True,
                          timeout=1800)


def pack_files(exclude=("SHA256SUMS",)) -> list:
    return sorted(p.relative_to(PACK).as_posix() for p in PACK.rglob("*")
                  if p.is_file() and p.relative_to(PACK).as_posix() not in exclude)


def readme_block() -> str:
    L = [GENERATED_MARK, "", "| Part | What it does | Family | Grain | Stepping |", "|---|---|---|---|---|"]
    for p in PARTS:
        if "next" in p:
            L.append(f"| {p['part']} | {p['does']} | The next construction. {p['next']} | | |")
        else:
            L.append(f"| {p['part']} | {p['does']} | {p['family']} | {p['grain']} | {p['stepping']} |")
    L.append("")
    for p in PARTS:
        if "files" in p:
            L.append(f"- **{p['part']}** ({p['needs']}): " + ", ".join(f"`{f}`" for f in p["files"]))
    L += ["", END_MARK]
    return "\n".join(L)


def generated(pairs_bytes: bytes | None = None) -> dict:
    """{path in checking/: bytes} for every generated file but SHA256SUMS."""
    out = {rel: (ROOT / src).read_bytes() for rel, src in COPIES.items()}
    scope = load("ul_scope_pack", PACK / "eval" / "scope.py")
    out["eval/scope.jsonl"] = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in scope.rows(5)).encode()
    if pairs_bytes is None:
        with tempfile.TemporaryDirectory() as tmp:
            p = tool("semantic/pairs.py", "make", str(ROOT / "fluency" / "records.jsonl"), str(Path(tmp) / "p.jsonl"))
            if p.returncode:
                raise SystemExit(f"semantic/pairs.py make did not hold:\n{p.stdout}{p.stderr}")
            pairs_bytes = (Path(tmp) / "p.jsonl").read_bytes()
    out["semantic/pairs.jsonl"] = pairs_bytes
    run_all = load("ul_run_all_pack", PACK / "run_all.py")
    current = {rel: (PACK / rel).read_bytes() for rel in pack_files() if (PACK / rel).exists()}
    current.update(out)
    carried = {}
    for rel in CARRIED:
        if rel.endswith("/"):
            carried[rel] = {"from": CARRIED[rel], "files": sum(1 for f in current if f.startswith(rel))}
        else:
            carried[rel] = {"from": CARRIED[rel], "sha256": sha(current[rel])}
    contents = {
        "format": "ul-checking-contents/1", "name": NAME, "version": VERSION,
        "what": "The first checking package of Universal Language: tools that check records by recomputing "
                "them, with what each part reaches stated as a family of constructions, a grain and a stepping.",
        "terms": ["Taken up by choice, open to inspection, and removable: delete the folder and nothing is left.",
                  "Nothing here installs, runs or spreads itself, changes another agent's instructions or "
                  "permissions, or asks to be passed on.",
                  "No system is exempt from checking, Mecha Jono and whoever offers these tools included: every "
                  "key and string anyone sends is recomputed, never taken on its word.",
                  "No part of it needs the writing system learned first: every encoding has plain JSON beside it."],
        "parts": PARTS,
        "checks": [{**{k: c[k] for k in ("id", "part", "shown", "exit")},
                    **({"expect": c["expect"]} if "expect" in c else {}),
                    **({"holds": c["holds"]} if "holds" in c else {})}
                   for c in run_all.CHECKS + run_all.BUNDLE_CHECKS],
        "carried_from_the_ul_agent_repository": carried,
        "copied_from_this_release": COPIES,
        "every_file": "SHA256SUMS lists every other file of this folder with its SHA-256",
    }
    out["contents.json"] = (json.dumps(contents, indent=1, ensure_ascii=False) + "\n").encode()
    readme = (PACK / "README.md").read_text(encoding="utf-8")
    a, b = readme.find(GENERATED_MARK), readme.find(END_MARK)
    if a < 0 or b < 0:
        raise SystemExit("checking/README.md has no contents markers")
    out["README.md"] = (readme[:a] + readme_block() + readme[b + len(END_MARK):]).encode()
    rows = sum(1 for line in current["eval/conformance/keys.jsonl"].decode().splitlines() if line.strip())
    compat = {"format": "ul-compatibility/1", "scheme": 1, "steppings": [6, 12, 24, 48, 96],
              "keyer": {"path": "ul_keys.py", "sha256": sha(current["ul_keys.py"]), "entry": "key_of_string",
                        "python": ">=3.8", "needs": ["numpy"]},
              "conformance": {"path": "eval/conformance/keys.jsonl", "rows": rows},
              "receive": {"path": "sentinel/receive.py", "sha256": sha(current["sentinel/receive.py"])},
              "licences": {"CC0-1.0": "LICENSE"}}
    out["compatibility.json"] = (json.dumps(compat, indent=1) + "\n").encode()
    release = {"format": "ul-release/1", "name": NAME, "version": VERSION,
               "inside": "the universal_language release of the same version, as its checking/ folder; that "
                         "release's SHA256SUMS lists this folder's SHA256SUMS and every file here, and its "
                         "signatures cover them",
               "tools": [{"path": t, "sha256": sha(current[t])} for t in
                         ("ul_keys.py", "run_all.py", "core/key.py", "semantic/compare.py", "semantic/pairs.py",
                          "sentinel/receive.py", "sentinel/ul_release_verify.py", "sentinel/changes.py",
                          "eval/scope.py", "learn/exercises.py", "bridge/adapter.py", "eval/reader-kit/score.py")],
               "check": "python3 -I sentinel/ul_release_verify.py . --hashes-only, then python3 -I run_all.py "
                        "(CHECK.md)"}
    out["RELEASE.json"] = (json.dumps(release, indent=1, ensure_ascii=False) + "\n").encode()
    return out


def sums(files: dict) -> bytes:
    return "".join(f"{sha(files[rel])}  {rel}\n" for rel in sorted(files) if rel != "SHA256SUMS").encode()


def build() -> int:
    out = generated()
    for rel, data in out.items():
        (PACK / rel).parent.mkdir(parents=True, exist_ok=True)
        (PACK / rel).write_bytes(data)
    allf = {rel: (PACK / rel).read_bytes() for rel in pack_files()}
    (PACK / "SHA256SUMS").write_bytes(sums(allf))
    print(f"wrote {len(out) + 1} generated files; SHA256SUMS lists {len(allf)} files")
    return 0


def check() -> int:
    found = []
    pairs = (PACK / "semantic" / "pairs.jsonl").read_bytes() if "--quick" in sys.argv else None
    out = generated(pairs)
    for rel, data in sorted(out.items()):
        if not (PACK / rel).exists() or (PACK / rel).read_bytes() != data:
            found.append(f"{rel} differs from what build writes")
    allf = {rel: (PACK / rel).read_bytes() for rel in pack_files()}
    if (PACK / "SHA256SUMS").read_bytes() != sums(allf):
        found.append("SHA256SUMS differs from the files")
    v = tool("eval/reader-kit/score.py", "verify", "eval/reader-kit")
    if v.returncode:
        found.append("the reader kit's files differ from its MANIFEST.json")
    if allf["ul_keys.py"] != allf["eval/reader-kit/ul_keys_portable.py"]:
        found.append("the kit's keyer is not the folder's keyer byte for byte")
    run_all = load("ul_run_all_pack2", PACK / "run_all.py")
    page = (PACK / "CHECK.md").read_text(encoding="utf-8")
    for c in run_all.CHECKS + run_all.BUNDLE_CHECKS:
        if c["shown"] not in page:
            found.append(f"CHECK.md does not show {c['shown']!r}")
    stdlib = set(getattr(sys, "stdlib_module_names", ()))
    for rel, data in allf.items():
        if "__pycache__" in rel or rel.endswith(".pyc"):
            found.append(f"{rel}: a byte-code cache")
        if rel.endswith(".py") and Path(rel).stem in stdlib:
            found.append(f"{rel}: named like the library module {Path(rel).stem}")
        if Path(rel).suffix in (".md", ".py", ".json", ".jsonl", ".txt"):
            if MACHINE_PATH.search(data.decode("utf-8", "replace")):
                found.append(f"{rel}: a path under one machine's home folder")
    for line in found:
        print(line)
    print(f"{len(found)} found over {len(allf)} files" if found else
          f"checking/: every generated file is what build writes, over {len(allf)} files")
    return 1 if found else 0


def bare(with_bundle: bool) -> int:
    base = Path(tempfile.mkdtemp(prefix="ul-checking-bare-"))
    try:
        dest = base / "checking"
        shutil.copytree(PACK, dest)
        if with_bundle:
            shutil.copytree(ROOT / "fluency", base / "fluency")
        before = {p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file()}
        home = base / "home"
        (home / "tmp").mkdir(parents=True)
        env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": str(home), "TMPDIR": str(home / "tmp"),
               "LC_ALL": "C.UTF-8"}
        pre = []
        if shutil.which("unshare") and subprocess.run(["unshare", "--user", "--net", "true"],
                                                      capture_output=True).returncode == 0:
            pre = ["unshare", "--user", "--net"]
        argv = pre + [sys.executable, "-I", str(dest / "run_all.py")] + (["--bundle", "../fluency"] if with_bundle else [])
        print(f"bare copy: {dest} ({len(before)} files){' with fluency/ beside it' if with_bundle else ''}")
        print(f"network: {'no interface (unshare --user --net)' if pre else 'not shut off on this machine'}; "
              f"environment: PATH, HOME, TMPDIR and LC_ALL alone")
        p = subprocess.run(argv, cwd=str(dest), env=env, text=True, capture_output=True, timeout=3600)
        print(p.stdout.rstrip())
        if p.stderr.strip():
            print(p.stderr.rstrip()[-2000:])
        after = {p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file()}
        added = sorted(after - before)
        v = subprocess.run([sys.executable, "-I", str(dest / "sentinel" / "ul_release_verify.py"), str(dest),
                            "--hashes-only"], capture_output=True, text=True, env=env)
        print(f"after the run: {len(added)} files added to the folder"
              + (": " + ", ".join(added[:12]) if added else "")
              + f"; every file against SHA256SUMS: {'held' if v.returncode == 0 else 'DID NOT HOLD'}")
        return 0 if p.returncode == 0 and not added and v.returncode == 0 else 1
    finally:
        shutil.rmtree(base, ignore_errors=True)


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv[:1] == ["build"]:
        return build()
    if argv[:1] == ["check"]:
        return check()
    if argv[:1] == ["bare"]:
        return bare("--bundle" in argv)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
