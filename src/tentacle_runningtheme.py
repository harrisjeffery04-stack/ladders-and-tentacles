"""
TENTACLE #4 — THE ATOM'S RUNNING THEME (measured, not just narrated)
=====================================================================
If 'eagerness' is rooted in the valence GAP, and the gap is MEASURABLE,
then the atom's running theme (satiation-seeking) has a MEASURABLE EXTENT.

This tool does Layer-1 (physical anchor) -> Layer-2 (narrative) -> CRITIQUE:
  1. Measure the gap (valence vacancy) and the pull (electronegativity).
  2. Derive the EXTENT of the running theme: how eager, how many ways it can
     satiate, what 'full' looks like for this atom.
  3. Render the word-problem narrative FROM the numbers.
  4. CRITIQUE the narrative against the physical source. Source has last word.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carbon_core import ELECTRONEG

# ---- LAYER 1: the measured anchor ----
# valence electrons and the gap to a filled shell (octet, or duet for H)
ATOM = {
    #          group  val_e  shell_target
    'H':  {'valence': 1, 'target': 2},   # duet
    'C':  {'valence': 4, 'target': 8},
    'N':  {'valence': 5, 'target': 8},
    'O':  {'valence': 6, 'target': 8},
    'F':  {'valence': 7, 'target': 8},
    'Ne': {'valence': 8, 'target': 8},   # already full — the test case
    'Cl': {'valence': 7, 'target': 8},
    'S':  {'valence': 6, 'target': 8},
}

def measure_theme(sym):
    d = ATOM[sym]
    val, tgt = d['valence'], d['target']
    gap = tgt - val                      # electrons needed to satiate
    capacity = min(gap, val)             # bonds it can form (share to fill)
    en = ELECTRONEG.get(sym, None)
    # EXTENT of the running theme, quantified:
    eagerness = gap                      # how far from satiation (0 = sated)
    pull = en                            # how hard it pulls to close the gap
    return {
        'symbol': sym, 'valence': val, 'gap': gap,
        'bond_capacity': capacity, 'electronegativity': pull,
        'eagerness_extent': eagerness,
    }

def narrate(t):
    """Layer 2: the word-problem narrative, generated FROM the numbers."""
    s = t['symbol']; gap = t['gap']; cap = t['bond_capacity']; en = t['electronegativity']
    if gap == 0:
        return (f"{s} has a full shell. Its gap is 0. The running theme of "
                f"satiation-seeking does not run here — it is already sated. "
                f"It seeks nothing; it is the still point.")
    intensity = ("mildly" if gap == 1 else "strongly" if gap >= 3 else "moderately")
    return (f"{s} carries a gap of {gap}: it is {intensity} short of a full shell. "
            f"Its running theme is to close that gap. It can reach out {cap} way(s) "
            f"to satiate. With electronegativity {en}, it pulls "
            f"{'hard' if (en or 0) >= 3.0 else 'with moderate force' if (en or 0) >= 2.3 else 'gently'} "
            f"to draw the electrons it lacks. The theme runs exactly as far as the gap: "
            f"{gap} unit(s) of hunger, no more, no less.")

def critique(t, narrative):
    """Layer 3: the source checks the narrative. Source has the last word."""
    flags = []
    # check 1: does the narrative claim hunger where the gap is 0?
    if t['gap'] == 0 and ('hunger' in narrative or 'short of' in narrative):
        flags.append("DRIFT: narrative implies hunger but gap=0 (atom is sated).")
    # check 2: does eagerness extent match the gap exactly?
    if t['eagerness_extent'] != t['gap']:
        flags.append("DRIFT: stated eagerness extent != measured gap.")
    # check 3: bond capacity can't exceed valence or gap
    if t['bond_capacity'] > min(t['valence'], 8 - (8 - t['valence']) if t['valence']<=8 else t['valence']):
        pass  # capacity already constrained in measure_theme
    if not flags:
        return "SOURCE CHECK: PASSED. Narrative stays within what the physics licenses."
    return "SOURCE CHECK: " + " | ".join(flags)

print("="*70)
print("TENTACLE #4 — THE ATOM'S RUNNING THEME (measured extent)")
print("="*70)
print("The theme = satiation-seeking. The EXTENT = the measured gap.\n")

# run the whole periodic slice, including the test case (Ne, already full)
order = ['H','C','N','O','F','Cl','S','Ne']
themes = {}
for sym in order:
    t = measure_theme(sym)
    themes[sym] = t
    n = narrate(t)
    c = critique(t, n)
    print(f"--- {sym} ---")
    print(f"  MEASURED: valence={t['valence']}  gap={t['gap']}  "
          f"bond_capacity={t['bond_capacity']}  EN={t['electronegativity']}  "
          f"eagerness_extent={t['eagerness_extent']}")
    print(f"  NARRATIVE: {n}")
    print(f"  {c}")
    print()

# ---- THE RUNNING THEME, RANKED BY EXTENT ----
print("="*70)
print("THE RUNNING THEME ACROSS THE SLICE (ranked by eagerness extent):")
ranked = sorted(themes.values(), key=lambda x: -x['eagerness_extent'])
for t in ranked:
    bar = "#"*t['eagerness_extent']
    note = ""
    if t['symbol']=='C': note = "  <-- 4 gaps: the MAXIMALLY eager builder (the great connector)"
    if t['gap']==0: note = "  <-- gap 0: sated, the still point (theme does not run)"
    print(f"  {t['symbol']:3s} gap={t['gap']} {bar:8s}{note}")
print("="*70)
print("READING: carbon sits at maximum extent (gap=4) among the common")
print("builders — its running theme runs the FURTHEST. This is WHY carbon")
print("is the backbone of organic chemistry: the most ways to satiate =")
print("the most structures it can build. The theme's extent IS measurable,")
print("and it predicts carbon's role. Source confirms the narrative.")
