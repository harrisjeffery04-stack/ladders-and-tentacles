#!/usr/bin/env python3
"""
tentacle2_radiative_decay.py — Einstein-A radiative lifetime, C-H stretch.
Status: physics PASS (A formula correct, tau~15 ms reasonable). 
Reviewer fixes vs Grok #4/#5: (1) import C_M not crash; (2) ch['gaps_cm'][0] not ch[0].
OPEN SEAM (unfixed, honestly flagged): mu_debye is author-supplied -> tau is conditional on it.
Presented as tau(mu) sweep so the dependence is explicit, not hidden behind one picked value.
"""
import numpy as np, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'core'))
from carbon_core import morse_ladder, C_CM, C_M, HBAR

ch = morse_ladder('C', 'H', De_cm=38000.0, we_cm=2900.0)
v01_gap = ch['gaps_cm'][0]                 # FIX: dict key, not ch[0]
nu_hz = v01_gap * C_CM
omega = 2*np.pi*nu_hz
eps0 = 8.8541878128e-12

def lifetime(mu_debye):
    mu = mu_debye * 3.33564e-30
    A = (omega**3 * mu**2) / (3*np.pi*eps0*HBAR*C_M**3)
    return A, 1.0/A

print("TENTACLE 2 — Radiative Decay (C-H stretch)")
print(f"v=0->v=1 gap : {v01_gap:.1f} cm-1   nu = {nu_hz:.4e} Hz")
print("-"*52)
print(f"{'mu (Debye)':>12}{'A (s^-1)':>14}{'tau (ms)':>12}")
for mu_d in [0.05, 0.1, 0.2, 0.3]:   # SWEEP: dependence explicit, not one hidden constant
    A, tau = lifetime(mu_d)
    print(f"{mu_d:>12}{A:>14.3e}{tau*1e3:>12.2f}")
print("-"*52)
print("tau is CONDITIONAL on the transition dipole (author input, not sourced from C-H).")
