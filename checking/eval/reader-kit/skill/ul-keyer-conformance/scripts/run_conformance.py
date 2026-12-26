#!/usr/bin/env python3
"""Run the Universal Language key conformance set against a keyer, in isolation, and write one row per case.

A keyer turns a construction into its canonical construction string and its
key, and a definition text into its concept key (KEYS.md, scheme 1). The
conformance set holds cases whose answers tools/ul_keys.py computed: every
fluency-bundle record's construction string, strings written another way,
parts in the reading form at four steppings, grain strings to be hashed
alone, definition texts, and inputs a keyer refuses. This program hands each
case to the keyer you hold and compares what comes back, block by block.

The keyer runs in a child process with an empty home and temporary folder,
nothing of your environment but PATH, and, on Linux where it is allowed, a
network namespace with no interface (unshare --user --net). A Python keyer
also runs under an audit hook that refuses and records every connection, name
lookup and process start. The set runs twice, the second time with another
hash seed, time zone and working folder, so a result that depends on any of
them shows as a row that moved.

    python3 run_conformance.py --module PATH/ul_keys_portable.py [--cases cases.jsonl] [--out rows.jsonl]
    python3 run_conformance.py --command 'node my-keyer.js' [--cases cases.jsonl] [--out rows.jsonl]

--module: a Python file with key_of_string(text), and any of key(features, n),
from_reading(parts), concept_key(text), key_from_grain_strings(dict, n) or
block(grain, text, length), and parse, rebuild and construction_string for
the rebuild round trip. What it does not offer is written as "not offered".

--command: any program, in any language. It reads one JSON object a line on
standard input, {"case", "kind", "input", "stepping"}, and writes one a line
on standard output: {"case", "construction", "key", "grain_strings"} for a
string, written or parts case, {"case", "key"} for grain_strings and concept
cases, {"case", "refused": true} for an input it cannot read, or
{"case", "not_offered": true}.

Uses the standard library alone, and writes nothing but the --out file.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import secrets
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True   # nothing is written beside the files this loads
import tempfile
import time
from pathlib import Path

FORMAT = "ul-keyer-conformance/1"
GRAINS = (("connectivity", 6), ("structure", 6), ("scale", 8), ("mirror", 4), ("turn", 4), ("exact", 6))
GRAIN_NAMES = tuple(g for g, _ in GRAINS)
HERE = Path(__file__).resolve()
RUNS = ({"PYTHONHASHSEED": "0", "TZ": "UTC"}, {"PYTHONHASHSEED": "2718281", "TZ": "Etc/GMT-14"})
CASE_SECONDS = 300


# ── the child: one keyer module, every case, under an audit hook ─────────────

def child(module: str, cases_path: str, case_seconds: int = CASE_SECONDS) -> int:
    attempts, other = [], []
    refuse = ("socket.connect", "socket.getaddrinfo", "socket.gethostbyname", "socket.gethostbyaddr",
              "socket.bind", "socket.sendto", "socket.sendmsg")
    starts = ("subprocess.Popen", "os.system", "os.exec", "os.posix_spawn", "os.spawn", "os.fork", "os.forkpty")

    def hook(event, args):
        if event in refuse:
            attempts.append({"event": event, "args": repr(args)[:200]})
            raise PermissionError(f"the conformance run refuses {event}")
        if event in starts:
            other.append({"event": event, "args": repr(args)[:200]})
            raise PermissionError(f"the conformance run refuses {event}")

    import importlib.util
    import signal
    sys.addaudithook(hook)
    out = sys.stdout
    info = {"row": "child", "python": platform.python_version(), "implementation": platform.python_implementation()}
    try:
        spec = importlib.util.spec_from_file_location("conformance_keyer", module)
        M = importlib.util.module_from_spec(spec)
        sys.modules["conformance_keyer"] = M
        spec.loader.exec_module(M)
    except Exception as e:
        info["load_error"] = f"{type(e).__name__}: {e}"
        out.write(json.dumps(info) + "\n")
        return 3
    info["numpy"] = getattr(sys.modules.get("numpy"), "__version__", None)
    info["offers"] = sorted(f for f in ("key_of_string", "key", "from_reading", "concept_key", "key_from_grain_strings",
                                        "block", "parse", "rebuild", "construction_string") if hasattr(M, f))
    out.write(json.dumps(info) + "\n")

    def alarm(*_):
        raise TimeoutError(f"no answer within {case_seconds} s")
    signal.signal(signal.SIGALRM, alarm)
    with open(cases_path, encoding="utf-8") as fh:
        cases = [json.loads(line) for line in fh if line.strip()]
    for c in cases:
        signal.alarm(case_seconds)
        t0 = time.perf_counter()
        try:
            got = compute(M, c)
        except TimeoutError as e:
            got = {"timeout": str(e)}
        except Exception as e:
            got = {"error": f"{type(e).__name__}: {e}"[:300]}
        finally:
            signal.alarm(0)
        got["case"] = c["case"]
        got["seconds"] = round(time.perf_counter() - t0, 4)
        out.write(json.dumps(got, ensure_ascii=False) + "\n")
    out.write(json.dumps({"row": "isolation", "network_attempts": attempts, "other_attempts": other}) + "\n")
    return 0


def compute(M, c: dict) -> dict:
    kind, inp = c["kind"], c["input"]
    if kind in ("string", "written", "refuse") and not hasattr(M, "key_of_string"):
        return {"not_offered": True}
    if kind in ("string", "written"):
        k = M.key_of_string(inp)
        got = {"construction": k["construction"], "key": k["key"]}
        if "grain_strings" in k:
            got["grain_strings"] = k["grain_strings"]
        k2 = M.key_of_string(k["construction"])
        rt = {"read_again": k2["key"] == k["key"] and k2["construction"] == k["construction"]}
        if all(hasattr(M, f) for f in ("parse", "rebuild", "construction_string")):
            # the features rebuilt at the string's own turn and size, and written out again
            p = M.parse(k["construction"])
            F = M.rebuild(p["desc"], p["n"], p["t"], p["z"])
            rt["rebuilt"] = M.construction_string(F, p["n"], unit_size=float(p["z"]) == 1.0) == k["construction"]
        got["round_trip"] = rt
        return got
    if kind == "parts":
        if not (hasattr(M, "key") and hasattr(M, "from_reading")):
            return {"not_offered": True}
        k = M.key(M.from_reading(inp), int(c["stepping"]))
        return {"construction": k["construction"], "key": k["key"]}
    if kind == "grain_strings":
        gs, n = inp["grain_strings"], int(inp["stepping"])
        if hasattr(M, "key_from_grain_strings"):
            return {"key": M.key_from_grain_strings(gs, n)}
        if hasattr(M, "block"):
            return {"key": "-".join([f"1.{n}"] + [M.block(g, gs[g], L) for g, L in GRAINS if g in gs])}
        return {"not_offered": True}
    if kind == "concept":
        if not hasattr(M, "concept_key"):
            return {"not_offered": True}
        return {"key": M.concept_key(inp)}
    if kind == "refuse":
        try:
            M.key_of_string(inp)
            return {"refused": False}
        except Exception as e:
            return {"refused": True, "why": f"{type(e).__name__}: {e}"[:200]}
    return {"not_offered": True}


# ── the parent: isolation, two runs, and the comparison ──────────────────────

def sha256_file(p) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def kernel_layer() -> list:
    """The command prefix that gives the child a network namespace with no interface, when this host
    allows it unprivileged, else []."""
    if not sys.platform.startswith("linux") or not shutil.which("unshare"):
        return []
    pre = ["unshare", "--user", "--net"]
    if shutil.which("setpriv"):
        pre = ["setpriv", "--no-new-privs"] + pre
    try:
        ok = subprocess.run(pre + ["true"], capture_output=True, timeout=20).returncode == 0
    except Exception:
        ok = False
    return pre if ok else []


def compare(c: dict, got: dict) -> dict:
    exp = c["expect"]
    row = {"row": "case", "case": c["case"], "kind": c["kind"]}
    if got is None:
        row.update(result="differs", why="the keyer gave no row for this case")
        return row
    row["got"] = {k: v for k, v in got.items() if k not in ("case", "seconds", "round_trip", "why")}
    row["seconds"] = got.get("seconds")
    if got.get("not_offered"):
        row["result"] = "not offered"
        return row
    if "timeout" in got:
        row.update(result="no answer in time", why=got["timeout"])
        return row
    if c["kind"] == "refuse":
        row["result"] = "same" if bool(got.get("refused")) == bool(exp["refused"]) else "differs"
        return row
    if "error" in got:
        row.update(result="differs", why=got["error"])
        return row
    want, have = exp.get("key"), got.get("key")
    row["blocks_differ"], row["same_through"] = blocks(want, have)
    same = want == have
    if "construction" in exp:
        row["construction_same"] = got.get("construction") == exp["construction"]
        same = same and row["construction_same"]
    if "grain_strings" in exp and "grain_strings" in got:
        row["grain_strings_differ"] = [g for g in GRAIN_NAMES if got["grain_strings"].get(g) != exp["grain_strings"].get(g)]
        same = same and not row["grain_strings_differ"]
    if "round_trip" in got:
        row["round_trip"] = all(got["round_trip"].values())
        row["round_trip_parts"] = got["round_trip"]
    row["result"] = "same" if same else "differs"
    return row


def blocks(want, have) -> tuple:
    """(grains whose blocks differ, the finest grain through which every block agrees)."""
    if not isinstance(want, str) or not isinstance(have, str):
        return list(GRAIN_NAMES), None
    hw, *bw = want.split("-")
    hh, *bh = have.split("-")
    if hw != hh:
        return list(GRAIN_NAMES[:max(len(bw), len(bh))]), None
    names = GRAIN_NAMES if not hw.startswith("1.0") else ("first eight", "second eight")
    differ = [names[i] for i in range(max(len(bw), len(bh))) if i >= len(bw) or i >= len(bh) or bw[i] != bh[i]]
    n = 0
    for x, y in zip(bw, bh):
        if x != y:
            break
        n += 1
    return differ, (names[n - 1] if n else None)


def run_once(argv_child: list, stdin_text, env_extra: dict, timeout: float) -> tuple:
    tmp = tempfile.mkdtemp(prefix="ul-conformance-")
    mark = secrets.token_hex(8)
    env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": tmp, "TMPDIR": tmp, "LANG": "C.UTF-8",
           "UL_CONFORMANCE_MARK": mark, **env_extra}
    out_p, err_p = Path(tmp) / "out.jsonl", Path(tmp) / "err.txt"
    t0 = time.time()
    try:
        with open(out_p, "w") as fo, open(err_p, "w") as fe:
            p = subprocess.Popen(argv_child, cwd=tmp, env=env, stdin=subprocess.PIPE if stdin_text else
                                 subprocess.DEVNULL, stdout=fo, stderr=fe, start_new_session=True)
            try:
                p.communicate(stdin_text.encode("utf-8") if stdin_text else None, timeout=timeout)
            except subprocess.TimeoutExpired:
                p.kill()
                p.wait()
        try:                                   # anything the keyer left running in its session is stopped
            os.killpg(p.pid, 9)
            left = True
        except (ProcessLookupError, PermissionError):
            left = False
        lines = out_p.read_text(encoding="utf-8", errors="replace").splitlines()
        err = err_p.read_text(encoding="utf-8", errors="replace")[-2000:]
        return lines, err, p.returncode, round(time.time() - t0, 2), left
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], epilog=__doc__.split("\n\n", 1)[1],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--module")
    ap.add_argument("--command")
    ap.add_argument("--cases", default=str(HERE.parents[3] / "conformance" / "cases.jsonl"))
    ap.add_argument("--out", default="conformance-rows.jsonl")
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--python", default=sys.executable, help="the Python that runs a --module keyer")
    ap.add_argument("--timeout", type=float, default=7200, help="seconds for the whole run")
    ap.add_argument("--case-seconds", type=int, default=CASE_SECONDS, help="seconds for one case (default 300)")
    ap.add_argument("--child", action="store_true", help=argparse.SUPPRESS)
    o = ap.parse_args(argv)
    if o.child:
        return child(o.module, o.cases, o.case_seconds)
    if bool(o.module) == bool(o.command):
        ap.error("give one of --module PATH or --command 'CMD'")
    cases_path = Path(o.cases).resolve()
    if not cases_path.is_file():
        ap.error(f"no conformance cases at {cases_path}; give --cases")
    cases = [json.loads(l) for l in cases_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    pre = kernel_layer()
    rows = [{"row": "run", "format": FORMAT, "runner_sha256": sha256_file(HERE),
             "keyer": str(Path(o.module).resolve()) if o.module else o.command,
             "keyer_sha256": sha256_file(o.module) if o.module else None,
             "cases_file": str(cases_path), "cases_sha256": sha256_file(cases_path), "cases": len(cases),
             "machine": platform.machine(), "platform": platform.platform(), "system": platform.system(),
             "isolation": {"kernel_network_namespace": bool(pre), "python_audit_hook": bool(o.module),
                           "empty_home_and_tmp": True, "environment": "PATH only, plus the run's settings",
                           "seconds_per_case": o.case_seconds,
                           "runs": [dict(r) for r in RUNS[:o.runs]]}}]
    for i in range(o.runs):
        env = dict(RUNS[i % len(RUNS)])
        if o.module:
            argv_child = pre + [o.python, "-I", str(HERE), "--child", "--module", str(Path(o.module).resolve()),
                                "--cases", str(cases_path), "--case-seconds", str(o.case_seconds)]
            stdin_text = None
        else:
            import shlex
            argv_child = pre + shlex.split(o.command)
            stdin_text = "".join(json.dumps({k: c.get(k) for k in ("case", "kind", "input", "stepping")},
                                            ensure_ascii=False) + "\n" for c in cases)
        lines, err, rc, secs, left = run_once(argv_child, stdin_text, env, o.timeout)
        got, iso, info = {}, {"network_attempts": [], "other_attempts": []}, {}
        for line in lines:
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            if d.get("row") == "child":
                info = d
            elif d.get("row") == "isolation":
                iso = d
            elif "case" in d:
                got.setdefault(d["case"], d)
        if i == 0:
            rows[0].update(python=info.get("python"), numpy=info.get("numpy"), offers=info.get("offers"),
                           load_error=info.get("load_error"))
        for c in cases:
            r = compare(c, got.get(c["case"]))
            r["run"] = i + 1
            rows.append(r)
        rows.append({"row": "isolation", "run": i + 1, "exit": rc, "seconds": secs,
                     "network_attempts": iso.get("network_attempts", []),
                     "other_attempts": iso.get("other_attempts", []), "left_running": left,
                     "stderr_tail": err[-600:] if rc else ""})
    with open(o.out, "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
    case_rows = [r for r in rows if r.get("row") == "case"]
    for i in range(o.runs):
        rr = [r for r in case_rows if r["run"] == i + 1]
        tally = {}
        for r in rr:
            tally[r["result"]] = tally.get(r["result"], 0) + 1
        print(f"run {i + 1}: " + ", ".join(f"{k} {v}" for k, v in sorted(tally.items())) + f" of {len(rr)} cases")
    if o.runs > 1:
        a = {r["case"]: r.get("got") for r in case_rows if r["run"] == 1}
        b = {r["case"]: r.get("got") for r in case_rows if r["run"] == 2}
        print(f"the same on both runs: {sum(a[k] == b.get(k) for k in a)} of {len(a)}")
    iso_rows = [r for r in rows if r.get("row") == "isolation"]
    print(f"network attempts refused: {sum(len(r['network_attempts']) for r in iso_rows)}; "
          f"kernel network namespace: {'yes' if pre else 'not allowed on this host'}; rows in {o.out}")
    return 0 if all(r["result"] in ("same", "not offered") for r in case_rows) else 1


if __name__ == "__main__":
    sys.exit(main())
