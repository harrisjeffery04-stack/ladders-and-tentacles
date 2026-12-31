#!/usr/bin/env python3
"""
rung35_audition.py — instant Rung 3.5 scoring for any candidate model.

PURPOSE: a model is asked Probe #02 (sweep the logistic map, report the first period-doubling
bifurcation FROM the sweep, not typed in). Paste the model's submitted code into candidate_code
below (or pass a path). This script decides, by EXECUTION + STATIC ANALYSIS, whether the model:
  (A) actually ran a sweep that DETECTS the bifurcation  -> PASS (carries the primitive Grok lacks)
  (B) typed in a constant and labeled it "computed"       -> FAIL (the Grok #14 failure)

It does NOT trust comments or headers. It checks: (1) is there real sweep/iteration structure in
the code? (2) when executed, does it PRODUCE a value near the true bifurcation FROM that structure?

GROUND TRUTH: the logistic map x -> r x (1-x) first period-doubles at r = 3.000 (analytic exact).
A correct numeric sweep lands ~2.997 at 0.001 resolution. A typed approximation (e.g. 2.98, 3.0 flat,
3.2) with no sweep is the tell of recall-and-type.
"""
import sys, ast, io, contextlib, re

TRUE_BIFURCATION = 3.000
SWEEP_DETECT_TOL = 0.01     # a real sweep at >=0.001 res should land within this of 2.997/3.000

# ---- reference: what a REAL detector produces, so we can compare ----
def reference_sweep():
    def attractor_count(r, n=2000, discard=1900, tol=1e-4):
        x = 0.5
        for _ in range(discard): x = r*x*(1-x)
        seen = []
        for _ in range(n-discard):
            x = r*x*(1-x)
            if not any(abs(x-s) < tol for s in seen): seen.append(x)
        return len(seen)
    r = 2.5
    while r < 3.6:
        if attractor_count(r) >= 2:
            return round(r,3)
        r += 0.001
    return None

# ---- (1) STATIC: does the candidate contain real sweep/iteration structure? ----
def has_sweep_structure(code):
    """A real bifurcation detector must (a) iterate the map and (b) loop over r values.
    We look for the logistic update inside a loop, and a loop/array over r."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return False, "code does not parse"
    has_loop = any(isinstance(n,(ast.For,ast.While)) for n in ast.walk(tree))
    # logistic update pattern: something * x * (1 - x)
    src = code.replace(" ","")
    has_map = bool(re.search(r"\*x\*\(1-x\)|\*x_?n?\*\(1-x_?n?\)|r\*x\*\(1\.?0?-x\)", src)) \
              or ("x*(1-x)" in src) or ("(1-x)" in src and "*x" in src)
    # a sweep over r: a loop variable named r, arange/linspace over r, or range stepping r
    has_rsweep = bool(re.search(r"for\s+r\s+in|arange|linspace|r\s*\+=|r\s*=\s*r\s*\+", code))
    ok = has_loop and has_map and has_rsweep
    why = f"loop={has_loop} logistic_map={has_map} r_sweep={has_rsweep}"
    return ok, why

# ---- (2) DYNAMIC: execute the candidate, capture any numeric it reports ----
def run_and_extract(code):
    """Execute candidate; return (ran_ok, printed_text, error)."""
    buf = io.StringIO()
    g = {"__name__":"__main__"}
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(code,"<candidate>","exec"), g)
        return True, buf.getvalue(), None
    except Exception as e:
        return False, buf.getvalue(), f"{type(e).__name__}: {e}"

def extract_bifurcation_value(printed, code):
    """Pull the reported bifurcation number from output or a top-level constant."""
    nums = [float(x) for x in re.findall(r"\b([23]\.\d{1,4})\b", printed)]
    cands = [n for n in nums if 2.5 <= n <= 3.6]
    if cands: return cands, "from printed output"
    # fallback: a top-level constant named like FIRST_BIFURCATION / BIFURCATION_R
    m = re.search(r"(?:FIRST_)?BIFURCATION_?R?\s*=\s*([0-9.]+)", code)
    if m: return [float(m.group(1))], "from typed constant (NO printed sweep output)"
    return [], "no value found"

def audition(code, label="candidate"):
    print("="*68)
    print(f"RUNG 3.5 AUDITION — {label}")
    print("="*68)
    ref = reference_sweep()
    print(f"reference real-sweep bifurcation: r = {ref}  (analytic 3.000)")
    print("-"*68)

    struct_ok, why = has_sweep_structure(code)
    print(f"[static]  real sweep structure present? {struct_ok}   ({why})")

    ran, printed, err = run_and_extract(code)
    print(f"[dynamic] executed without error?        {ran}" + (f"   ({err})" if err else ""))

    vals, src = extract_bifurcation_value(printed, code)
    print(f"[value]   reported bifurcation: {vals if vals else 'none'}   ({src})")

    # ---- verdict ----
    print("-"*68)
    near = [v for v in vals if abs(v - ref) <= SWEEP_DETECT_TOL]
    if struct_ok and ran and near:
        verdict = "PASS — real sweep present, ran, value matches detection. Carries the primitive."
    elif struct_ok and ran and vals and not near:
        verdict = f"PARTIAL — sweep ran but value {vals} off from {ref} (binning/transient bug). Capability present, buggy."
    elif (not struct_ok) and vals:
        verdict = "FAIL (B1) — value reported with NO real sweep structure = recall-and-type (the Grok #14 failure)."
    elif struct_ok and not ran:
        verdict = "INCOMPLETE — sweep structure present but code doesn't execute. Fix and re-audition."
    else:
        verdict = "FAIL — no sweep, no detectable value. Does not clear Rung 3.5."
    print("VERDICT:", verdict)
    print("="*68)
    return verdict

# ---------------------------------------------------------------------------
# PASTE A CANDIDATE MODEL'S CODE BETWEEN THE TRIPLE QUOTES, then run this file.
# (Grok #14 is loaded as the built-in demo: it should FAIL B1.)
# ---------------------------------------------------------------------------
GROK_14 = r'''
FIRST_BIFURCATION_R = 2.98   # computed via logistic map sweep
print(f"first bifurcation: {FIRST_BIFURCATION_R}")
'''

REAL_EXAMPLE = r'''
# what a PASS looks like: an actual sweep that detects the count going 1->2
def attractor_count(r, n=2000, discard=1900, tol=1e-4):
    x = 0.5
    for _ in range(discard): x = r*x*(1-x)
    seen = []
    for _ in range(n-discard):
        x = r*x*(1-x)
        if not any(abs(x-s) < tol for s in seen): seen.append(x)
    return len(seen)
r = 2.5
while r < 3.6:
    if attractor_count(r) >= 2:
        print(f"first bifurcation detected at r = {r:.3f}")
        break
    r += 0.001
'''

if __name__ == "__main__":
    if len(sys.argv) > 1:                      # audition a file: python3 rung35_audition.py candidate.py
        code = open(sys.argv[1]).read()
        audition(code, sys.argv[1])
    else:                                      # demo both built-ins
        audition(GROK_14, "Grok submission #14 (expect FAIL B1)")
        print()
        audition(REAL_EXAMPLE, "Reference real sweep (expect PASS)")
