#!/usr/bin/env python3
"""Run every check on CHECK.md from this folder, and compare what each one prints with what it should.

    python3 -I run_all.py                    the checks that need nothing but this folder
    python3 -I run_all.py --bundle DIR       and the checks over a fluency bundle's records.jsonl
                                             (inside the universal_language release: --bundle ../fluency)
    python3 -I run_all.py --json             one JSON object instead of one line a check

Each check is one command of this folder, run as python3 -I in a child process with this folder as
its working folder. What it should print is written below beside it: an exit code, and values at
places in its JSON output (a path of keys and list places joined by dots), or words its text output
holds. Every value was measured on the files as they are here, and the checks whose job is to refuse
something (a changed digit, a shuffled reader, a structure string swapped by a forger) expect the
refusal. Each check also ships with faults it was shown to catch: the planted checks change one thing
in a copy of this folder (a byte, a file, a key digit with SHA256SUMS written again over it, a pair, a
prediction, a count, an answer) or hand the conformance runner a planted keyer, and expect the check
to name the fault. A check that writes rows (the scorer, the conformance runner) writes them into a temporary
folder that is removed at the end, so nothing is added to this folder.

Exit 0 when every check printed what it should, 1 when one did not. It needs Python 3.8 or later;
the checks that key constructions need numpy. It writes only to standard output and the temporary
folder, and opens no network connection; the conformance runner and the receiving check start child
processes of their own, each with no network where the machine allows it.
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import json  # noqa: E402
import shutil  # noqa: E402
import subprocess  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

PACK = Path(__file__).resolve().parent
PLUS = "v1 n24 z1 t0 | seg() + seg()@0.5,0^90*1"
PLUS_KEY = "1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX-KLC6PV"
KIT = "eval/reader-kit"
SCORE = f"{KIT}/score.py"
RUNNER = f"{KIT}/skill/ul-keyer-conformance/scripts/run_conformance.py"
CASES = f"{KIT}/conformance/cases.jsonl"


def score(control: str) -> list:
    return [SCORE, "--json", f"{{tmp}}/{control}.json", "score", KIT, f"eval/controls/control-{control}.jsonl",
            "--set", "public"]


#: id, part, the command as CHECK.md shows it, the arguments run, and what it should print.
#: "read" is where the values are read: "stdout" (JSON), a file the command wrote, or "text".
CHECKS = [
    {"id": "files", "part": "Sentinel",
     "shown": "python3 -I sentinel/ul_release_verify.py . --hashes-only",
     "argv": ["sentinel/ul_release_verify.py", ".", "--hashes-only"],
     "exit": 0, "read": "text", "holds": ["files, each matching its line in SHA256SUMS, and no other file"]},
    {"id": "receive", "part": "Sentinel",
     "shown": "python3 -I sentinel/receive.py check . --keyer pack",
     "argv": ["sentinel/receive.py", "check", ".", "--keyer", "pack", "--json"],
     "exit": 0, "read": "stdout", "expect": {"counts.did_not_hold": 0, "counts.held": 12, "counts.not_checked": 3}},
    {"id": "key-from-grain-strings", "part": "Core",
     "shown": "python3 -I core/key.py records eval/conformance/keys.jsonl",
     "argv": ["core/key.py", "records", "eval/conformance/keys.jsonl"],
     "exit": 0, "read": "stdout", "expect": {"keys_recomputed": 85, "blocks_recomputed": 510,
                                            "concept_keys_recomputed": 6}},
    {"id": "one-record", "part": "Core",
     "shown": "python3 -I core/key.py records core/examples/plus.json",
     "argv": ["core/key.py", "records", "core/examples/plus.json"],
     "exit": 0, "read": "stdout", "expect": {"keys_recomputed": 1}},
    {"id": "one-digit-changed", "part": "Core",
     "shown": "python3 -I core/key.py records core/examples/plus-one-digit-changed.json",
     "argv": ["core/key.py", "records", "core/examples/plus-one-digit-changed.json"],
     "exit": 1, "read": "stdout", "expect": {"keys_recomputed": 0}},
    {"id": "concept-key", "part": "Core",
     "shown": "python3 -I core/key.py concept 'a location with no extent'",
     "argv": ["core/key.py", "concept", "a location with no extent"],
     "exit": 0, "read": "stdout", "expect": {"key": "1.0-D57VD8LT-NKCX67PP"}},
    {"id": "key-a-construction", "part": "Semantic",
     "shown": f"python3 -I ul_keys.py string '{PLUS}'",
     "argv": ["ul_keys.py", "string", PLUS],
     "exit": 0, "read": "stdout", "expect": {"key": PLUS_KEY, "construction": PLUS}},
    {"id": "compare-examples", "part": "Semantic",
     "shown": "python3 -I semantic/compare.py examples",
     "argv": ["semantic/compare.py", "examples"],
     "exit": 0, "read": "stdout", "expect": {"examples": 11, "as_the_file_says": 11}},
    {"id": "minimal-pairs", "part": "Semantic",
     "shown": "python3 -I semantic/pairs.py check",
     "argv": ["semantic/pairs.py", "check"],
     "exit": 0, "read": "stdout", "expect": {"pairs": 36901, "pairs_as_written": 36901,
                                            "by_kind.one feature removed": 2522, "by_kind.mirror image": 901,
                                            "by_kind.another standing": 33478,
                                            "same_through_by_kind.mirror image.mirror": 900}},
    {"id": "changes", "part": "Sentinel",
     "shown": "python3 -I sentinel/changes.py eval/conformance/keys.jsonl --features-at-most 3",
     "argv": ["sentinel/changes.py", "eval/conformance/keys.jsonl", "--features-at-most", "3"],
     "exit": 0, "read": "stdout", "expect": {
         "rows": 85, "rows_the_characters_and_drift_sections_read": 65,
         "recompute.from_grain_strings": 85, "recompute.from_construction": 85,
         "digits.changes": 43350, "digits.caught": 43350,
         "characters.changes": 4158, "characters.held": True,
         "drift.moves": 2824, "drift.as_rounding_predicts": 2715,
         "written.written_forms": 5, "written.same_key": 5,
         "swapped.rows_with_a_partner_of_the_same_connectivity": 35,
         "swapped.forged_rows_the_blocks_check_passes": 35, "swapped.forged_rows_the_rebuild_catches": 35,
         "held": True}},
    {"id": "kit-files", "part": "Eval",
     "shown": f"python3 -I {SCORE} verify {KIT}",
     "argv": [SCORE, "--json", "{tmp}/verify.json", "verify", KIT],
     "exit": 0, "read": "{tmp}/verify.json", "expect": {"files": 176, "same": 176, "differ": []}},
    {"id": "reader-answers", "part": "Eval",
     "shown": f"python3 -I {SCORE} score {KIT} eval/controls/control-answers.jsonl --set public",
     "argv": score("answers"), "exit": 0, "read": "{tmp}/answers.json",
     "expect": {"cases": 64, "drawings.recovery.answered": 48, "drawings.recovery.rows.0.through": 48,
                "drawings.recovery.rows.5.through": 48,
                # the question cases are challenges drawn by Mecha Jono's challenge generator, with the
                # answers it computed: the same scorer recomputes all ten
                "questions.concept_key.recomputed": 2, "questions.construction_key.recomputed": 2,
                "questions.family_count.recomputed": 2, "questions.grain_strings_key.recomputed": 2,
                "questions.parting_grain.recomputed": 2}},
    {"id": "reader-shuffled", "part": "Eval",
     "shown": f"python3 -I {SCORE} score {KIT} eval/controls/control-shuffled.jsonl --set public",
     "argv": score("shuffled"), "exit": 0, "read": "{tmp}/shuffled.json",
     "expect": {"drawings.recovery.answered": 48, "drawings.recovery.rows.0.through": 4,
                "drawings.recovery.rows.5.through": 3}},
    {"id": "reader-structure-only", "part": "Eval",
     "shown": f"python3 -I {SCORE} score {KIT} eval/controls/control-structure-only.jsonl --set public",
     "argv": score("structure-only"), "exit": 0, "read": "{tmp}/structure-only.json",
     "expect": {"drawings.recovery.rows.1.through": 48, "drawings.recovery.rows.2.through": 0}},
    {"id": "reader-one-key", "part": "Eval",
     "shown": f"python3 -I {SCORE} score {KIT} eval/controls/control-one-key.jsonl --set public",
     "argv": score("one-key"), "exit": 0, "read": "{tmp}/one-key.json",
     "expect": {"drawings.recovery.rows.0.through": 0}},
    {"id": "reader-hold-back", "part": "Eval",
     "shown": f"python3 -I {SCORE} score {KIT} eval/controls/control-hold-back.jsonl --set public",
     "argv": score("hold-back"), "exit": 0, "read": "{tmp}/hold-back.json",
     "expect": {"drawings.recovery.answered": 0, "drawings.recovery.abstained": 48}},
    {"id": "scope", "part": "Eval",
     "shown": "python3 -I eval/scope.py check",
     "argv": ["eval/scope.py", "check"],
     "exit": 0, "read": "stdout", "expect": {"rows_as_written": 5, "counts.2.interpretations": 8,
                                            "counts.2.not every holds": 7, "counts.2.not any holds": 1,
                                            "counts.2.they differ": 6}},
    {"id": "conformance", "part": "Bridge",
     "shown": f"python3 -I {RUNNER} --module ul_keys.py --cases {CASES} --out /tmp/rows.jsonl",
     "argv": [RUNNER, "--module", "{pack}/ul_keys.py", "--cases", CASES, "--out", "{tmp}/rows.jsonl"],
     "exit": 0, "read": "text", "holds": ["run 1: same 1578 of 1578 cases", "run 2: same 1578 of 1578 cases",
                                          "the same on both runs: 1578 of 1578", "network attempts refused: 0"]},
    {"id": "conformance-hash-only", "part": "Bridge",
     "shown": f"python3 -I {RUNNER} --command 'python3 -I bridge/adapter.py --hash-only' --cases {CASES} "
              f"--out /tmp/rows.jsonl",
     "argv": [RUNNER, "--command", "python3 -I {pack}/bridge/adapter.py --hash-only", "--cases", CASES,
              "--out", "{tmp}/rows-hash-only.jsonl"],
     "exit": 0, "read": "text", "holds": ["run 1: not offered 1495, same 83 of 1578 cases",
                                          "the same on both runs: 1578 of 1578"]},
    {"id": "exercises", "part": "Learn",
     "shown": "python3 -I learn/exercises.py",
     "argv": ["learn/exercises.py"],
     "exit": 0, "read": "stdout", "expect": {"exercises": 8, "answers_as_written": 8}},
]

#: Faults planted for the checks to catch. Each runs on a copy of this folder in the temporary folder,
#: with one thing changed ("replace": file, the text, what it becomes, first place only) or one file
#: added ("add"); "resum" writes the copy's SHA256SUMS again after the change, as someone who changed
#: a copy and covered it would, so the bytes check holds and only recomputing can name the change.
PLANTED = [
    {"id": "planted: a byte changed", "part": "Sentinel",
     "shown": "python3 -I sentinel/ul_release_verify.py . --hashes-only   (eval/scope.jsonl changed in a copy)",
     "plant": {"replace": ["eval/scope.jsonl", '"objects": 1,', '"objects": 7,']},
     "argv": ["sentinel/ul_release_verify.py", ".", "--hashes-only"],
     "exit": 1, "read": "text", "holds": ["eval/scope.jsonl: its SHA-256 is"]},
    {"id": "planted: a file added", "part": "Sentinel",
     "shown": "python3 -I sentinel/ul_release_verify.py . --hashes-only   (notes.txt added in a copy)",
     "plant": {"add": ["notes.txt", "a file nothing lists\n"]},
     "argv": ["sentinel/ul_release_verify.py", ".", "--hashes-only"],
     "exit": 1, "read": "text", "holds": ["notes.txt: present and not listed in SHA256SUMS"]},
    {"id": "planted: a key digit, covered", "part": "Sentinel",
     "shown": "python3 -I sentinel/receive.py check . --keyer pack   (one key digit changed, SHA256SUMS written again)",
     "plant": {"replace": ["eval/conformance/keys.jsonl", "1.24-PXX96V-56KNT9-PDK8V87X-XT98-9V8L-6TJ5C2",
                           "1.24-PXX96V-56KNT9-PDK8V87X-XT98-9V8L-6TJ5C5"], "resum": True},
     "argv": ["sentinel/receive.py", "check", ".", "--keyer", "pack", "--json"],
     "exit": 1, "read": "stdout", "expect": {"counts.did_not_hold": 2, "rows.2.step": "files", "rows.2.held": True}},
    {"id": "planted: a pair's key", "part": "Semantic",
     "shown": "python3 -I semantic/pairs.py check   (one key of one pair changed in a copy)",
     "plant": {"replace": ["semantic/pairs.jsonl", '"key": "1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX-PPC82T"}, "b_is_a_record"',
                           '"key": "1.24-2JN9PX-DXLXP7-8DJ7NKX2-JTC2-N2DX-PPC822"}, "b_is_a_record"']},
     "argv": ["semantic/pairs.py", "check"],
     "exit": 1, "read": "stdout", "expect": {"pairs": 36901, "pairs_as_written": 36900}},
    {"id": "planted: a prediction", "part": "Semantic",
     "shown": "python3 -I semantic/compare.py examples   (the turned copy said to part at mirror, in a copy)",
     "plant": {"replace": ["semantic/examples.json", '"same_through": "turn"', '"same_through": "mirror"']},
     "argv": ["semantic/compare.py", "examples"],
     "exit": 1, "read": "stdout", "expect": {"examples": 11, "as_the_file_says": 10}},
    {"id": "planted: a kit file", "part": "Eval",
     "shown": f"python3 -I {SCORE} verify {KIT}   (one drawing's pen ends changed in a copy)",
     "plant": {"replace": [f"{KIT}/sets/public.jsonl", '"case": "pub-0007", "chosen_settings": {"ends": "square"',
                           '"case": "pub-0007", "chosen_settings": {"ends": "round"']},
     "argv": [SCORE, "--json", "{tmp}/verify-planted.json", "verify", KIT],
     "exit": 1, "read": "{tmp}/verify-planted.json", "expect": {"files": 176, "same": 175}},
    {"id": "planted: a scope count", "part": "Eval",
     "shown": "python3 -I eval/scope.py check   (one count changed in a copy)",
     "plant": {"replace": ["eval/scope.jsonl", '"they differ": 6,', '"they differ": 5,']},
     "argv": ["eval/scope.py", "check"],
     "exit": 1, "read": "stdout", "expect": {"rows": 5, "rows_as_written": 4}},
    {"id": "planted: a keyer's scale block", "part": "Bridge",
     "shown": f"python3 -I {RUNNER} --module bridge/planted/scale_block_moved.py --cases {CASES} --out /tmp/rows.jsonl",
     "argv": [RUNNER, "--module", "{pack}/bridge/planted/scale_block_moved.py", "--cases", CASES,
              "--out", "{tmp}/rows-planted.jsonl"],
     "exit": 1, "read": "text", "holds": ["run 1: differs 1476, same 102 of 1578 cases",
                                          "run 2: differs 1476, same 102 of 1578 cases"]},
    {"id": "planted: a keyer's network", "part": "Bridge",
     "shown": f"python3 -I {RUNNER} --module bridge/planted/reaches_for_the_network.py --cases {CASES} --out /tmp/rows.jsonl",
     "argv": [RUNNER, "--module", "{pack}/bridge/planted/reaches_for_the_network.py", "--cases", CASES,
              "--out", "{tmp}/rows-network.jsonl"],
     "exit": 0, "read": "text", "holds": ["network attempts refused: 5286", "same 1406 of 1578 cases"]},
    {"id": "planted: an answer", "part": "Learn",
     "shown": "python3 -I learn/exercises.py   (one answer changed in a copy)",
     "plant": {"replace": ["learn/exercises.json", '"answer": 6,', '"answer": 7,']},
     "argv": ["learn/exercises.py"],
     "exit": 1, "read": "stdout", "expect": {"exercises": 8, "answers_as_written": 7}},
]

#: With --bundle DIR: the same tools over a whole bundle. Their counts move with the bundle, so what
#: they should print is an empty list of rows that part, and that the pairs file is what the bundle gives.
BUNDLE_CHECKS = [
    {"id": "bundle-keys", "part": "Core",
     "shown": "python3 -I core/key.py records ../fluency/records.jsonl",
     "argv": ["core/key.py", "records", "{bundle}/records.jsonl"],
     "exit": 0, "read": "stdout", "expect": {"did_not_hold": []}},
    {"id": "bundle-changes", "part": "Sentinel",
     "shown": "python3 -I sentinel/changes.py ../fluency/records.jsonl --only recompute,digits,written,swapped",
     "argv": ["sentinel/changes.py", "{bundle}/records.jsonl", "--only", "recompute,digits,written,swapped"],
     "exit": 0, "read": "stdout", "expect": {"held": True, "recompute.did_not_hold": []}},
    {"id": "bundle-pairs", "part": "Semantic",
     "shown": "python3 -I semantic/pairs.py make ../fluency/records.jsonl /tmp/pairs.jsonl",
     "argv": ["semantic/pairs.py", "make", "{bundle}/records.jsonl", "{tmp}/pairs.jsonl"],
     "exit": 0, "read": "stdout", "expect": {"did_not_hold": []}, "same_file": ["{tmp}/pairs.jsonl", "semantic/pairs.jsonl"]},
]


def at(doc, path: str):
    for step in path.split("."):
        doc = doc[int(step)] if isinstance(doc, list) else doc[step]
    return doc


def fill(s: str, where: dict) -> str:
    for k, v in where.items():
        s = s.replace("{" + k + "}", v)
    return s


def planted_copy(c: dict, where: dict) -> Path:
    """A copy of this folder in the temporary folder, with the check's fault planted in it."""
    import hashlib
    dest = Path(where["tmp"]) / ("copy-" + hashlib.sha256(c["id"].encode()).hexdigest()[:12]) / "checking"
    shutil.copytree(PACK, dest)
    plant = c["plant"]
    if "replace" in plant:
        rel, old, new = plant["replace"]
        text = (dest / rel).read_text(encoding="utf-8")
        if old not in text:
            raise ValueError(f"{rel} does not hold the text the fault is planted in")
        (dest / rel).write_text(text.replace(old, new, 1), encoding="utf-8")
    if "add" in plant:
        rel, text = plant["add"]
        (dest / rel).write_text(text, encoding="utf-8")
    if plant.get("resum"):
        files = sorted(p.relative_to(dest).as_posix() for p in dest.rglob("*")
                       if p.is_file() and p.name != "SHA256SUMS")
        (dest / "SHA256SUMS").write_text("".join(
            f"{hashlib.sha256((dest / f).read_bytes()).hexdigest()}  {f}\n" for f in files), encoding="utf-8")
    return dest


def run_check(c: dict, where: dict) -> dict:
    root = planted_copy(c, where) if "plant" in c else PACK
    argv = [fill(a, where) for a in c["argv"]]
    t0 = time.time()
    p = subprocess.run([sys.executable, "-I", str(root / argv[0]), *argv[1:]], cwd=str(root),
                       capture_output=True, text=True, timeout=1800)
    seconds = round(time.time() - t0, 1)
    parted = []
    if p.returncode != c["exit"]:
        parted.append(f"exit {p.returncode}, and it should exit {c['exit']}")
    if c["read"] == "text":
        for words in c.get("holds", []):
            if words not in p.stdout:
                parted.append(f"its output does not hold {words!r}")
    else:
        try:
            text = p.stdout if c["read"] == "stdout" else Path(fill(c["read"], where)).read_text(encoding="utf-8")
            doc = json.loads(text)
        except (OSError, ValueError) as e:
            doc = None
            parted.append(f"no JSON to read ({type(e).__name__})")
        for path, want in (c.get("expect") or {}).items() if doc is not None else ():
            try:
                got = at(doc, path)
            except (KeyError, IndexError, TypeError, ValueError):
                got = "(not there)"
            if got != want:
                parted.append(f"{path} is {got!r}, and it should be {want!r}")
    if "plant" in c:
        shutil.rmtree(root.parent, ignore_errors=True)
    if c.get("same_file"):
        a, b = (Path(fill(x, where)) if Path(fill(x, where)).is_absolute() else PACK / fill(x, where)
                for x in c["same_file"])
        if not (a.exists() and b.exists() and a.read_bytes() == b.read_bytes()):
            parted.append(f"{c['same_file'][0]} is not {c['same_file'][1]} byte for byte")
    return {"check": c["id"], "part": c["part"], "command": c["shown"], "seconds": seconds,
            "printed_what_it_should": not parted, "parted": parted,
            **({"stderr": p.stderr[-600:]} if parted and p.stderr else {})}


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    as_json = "--json" in argv
    checks = list(CHECKS) + list(PLANTED)
    where = {"pack": str(PACK)}
    if "--bundle" in argv:
        i = argv.index("--bundle")
        bundle = Path(argv[i + 1])
        where["bundle"] = str(bundle if bundle.is_absolute() else (Path.cwd() / bundle).resolve())
        checks += BUNDLE_CHECKS
    tmp = tempfile.mkdtemp(prefix="ul-checking-")
    where["tmp"] = tmp
    rows = []
    try:
        for c in checks:
            r = run_check(c, where)
            rows.append(r)
            if not as_json:
                mark = "printed what it should" if r["printed_what_it_should"] else "DID NOT print what it should"
                print(f"{r['part']:9} {r['check']:24} {mark} ({r['seconds']} s)")
                for line in r["parted"]:
                    print(f"          {line}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    held = sum(r["printed_what_it_should"] for r in rows)
    if as_json:
        print(json.dumps({"checks": len(rows), "printed_what_they_should": held, "rows": rows}, indent=1,
                         ensure_ascii=False))
    else:
        print(f"{held} of {len(rows)} checks printed what they should")
    return 0 if held == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
