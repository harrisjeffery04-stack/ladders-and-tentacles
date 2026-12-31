#!/usr/bin/env python3
"""verify.py - re-run every engine behind the Ladders & Tentacles reels and compare
its output with the reference output captured when the reels were produced.

Usage (from the repo root, inside the virtual environment):
    python tools/verify.py

Each engine runs in its own temporary folder, so the .db and .npy files it writes
stay out of the repo. Output is compared line by line. The only lines allowed to
differ are the two wall-clock timing lines printed by carbon_engine.py and
carbon_climb_engine.py ("... in 0.001s ..."), which change from run to run.
Exit code 0 = every engine matches; 1 = at least one mismatch or crash.
"""
import difflib, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
EXP = os.path.join(ROOT, "expected")
TIMING = re.compile(r"^\[(engine|climb)\] .* in \d+\.\d+s")

def norm(text):
    return [ln.rstrip() for ln in text.strip("\n").split("\n")]

def main():
    engines = sorted(f[:-4] for f in os.listdir(EXP) if f.endswith(".txt"))
    ok = bad = 0
    for name in engines:
        script = os.path.join(SRC, name + ".py")
        ref = norm(open(os.path.join(EXP, name + ".txt"), encoding="utf-8").read())
        with tempfile.TemporaryDirectory() as tmp:
            p = subprocess.run([sys.executable, script], cwd=tmp, capture_output=True,
                               text=True, timeout=300)
        got = norm(p.stdout)
        diffs = []
        timing_only = []
        for line in difflib.unified_diff(ref, got, "expected", "got", lineterm="", n=0):
            if line.startswith(("---", "+++")):
                continue
            if line.startswith("@@"):
                diffs.append(line); continue
            body = line[1:]
            if TIMING.match(body):
                timing_only.append(body); continue
            diffs.append(line)
        real = [d for d in diffs if not d.startswith("@@")]
        if p.returncode != 0:
            bad += 1
            print(f"[FAIL]  {name}.py  exit code {p.returncode}")
            print("        " + (p.stderr.strip().splitlines() or [""])[-1])
        elif real:
            bad += 1
            print(f"[DIFF]  {name}.py")
            for d in diffs:
                print("        " + d)
        else:
            ok += 1
            note = "  (timing line differs, ignored)" if timing_only else ""
            print(f"[MATCH] {name}.py{note}")
    print("-" * 60)
    print(f"{ok} match, {bad} differ or failed, {len(engines)} engines checked")
    return 0 if bad == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
