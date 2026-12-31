"""
TENTACLE #2 — DECAY / REMNANT-PERSISTENCE
==========================================
Excite the bond. The energy does not stay. It decays.
The DECAY RATE is the literal physics of "what remains across the dimension" —
the remnant. This tentacle measures how the excited state persists or fades.

Two real decay channels modeled (both established physics):
  1. RADIATIVE — the excited bond emits a photon and drops a rung (spontaneous
     emission). Rate set by the transition dipole + frequency (Einstein A).
  2. The SURVIVAL of the remnant: N(t) = N0 * exp(-t/tau). tau = lifetime =
     the persistence. 1/tau = decay rate = how fast the dimension "forgets."

The remnant question: across the excitation->decay cycle, WHAT IS RETAINED?
Answer in the physics: the FREQUENCY is retained. The bond decays in amplitude
but emits AT ITS INVARIANT FREQUENCY. The remnant = the fingerprint. The
amount decays; the identity persists. That IS the attractor following the fold.
"""
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carbon_core import morse_ladder, H, C_CM, C_M, HBAR, EV

# rebuild the confirmed C-H rung (tentacle #1)
ch = morse_ladder('C', 'H', De_cm=38000.0, we_cm=2900.0, n_report=10)
fingerprint_cm = ch['fingerprint_cm']
v0_v1_gap = ch['gaps_cm'][0]   # the real emitted transition

print("="*64)
print("TENTACLE #2 — DECAY / REMNANT-PERSISTENCE")
print("="*64)
print(f"bond            : {ch['bond']}")
print(f"invariant freq  : {fingerprint_cm:.0f} cm^-1  (the remnant identity)")
print(f"v0->v1 emission : {v0_v1_gap:.1f} cm^-1  (what gets emitted on decay)")
print("-"*64)

# ---- RADIATIVE DECAY: Einstein A coefficient (spontaneous emission rate) ----
# A = (2 pi nu)^3 * |mu|^2 / (3 pi eps0 hbar c^3)   [SI]
# nu in Hz; mu = transition dipole moment.
eps0 = 8.8541878128e-12
nu_hz = v0_v1_gap * C_CM      # cm^-1 -> Hz (multiply by c in cm/s)
omega = 2*np.pi*nu_hz

# transition dipole for a C-H vibration: ~0.1 Debye is typical for IR-active
# vibrational transitions (real ballpark). 1 Debye = 3.33564e-30 C*m.
debye = 3.33564e-30
mu_tr = 0.1 * debye

A = (omega**3 * mu_tr**2) / (3*np.pi*eps0*HBAR*C_M**3)   # 1/s
tau_rad = 1.0/A if A > 0 else np.inf

print("RADIATIVE channel (spontaneous emission of an IR photon):")
print(f"  transition dipole : 0.1 Debye (typical IR-active C-H)")
print(f"  Einstein A (rate) : {A:.3e}  1/s")
print(f"  radiative lifetime: {tau_rad*1e3:.3f} ms" if tau_rad < 1
      else f"  radiative lifetime: {tau_rad:.3f} s")
print("-"*64)

# ---- SURVIVAL CURVE: the remnant persistence N(t) = exp(-t/tau) ----
# show how the EXCITED POPULATION (the 'amount') decays while the
# FREQUENCY (the 'identity') is retained in every emitted photon.
tau = tau_rad
t = np.linspace(0, 4*tau, 9)
print("REMNANT PERSISTENCE  N(t)=exp(-t/tau):")
print("  the AMOUNT fades; the IDENTITY (frequency) is retained in emission")
for ti in t:
    N = np.exp(-ti/tau)
    bar = "#"*int(N*30)
    print(f"  t={ti/tau:4.1f} tau   N={N:5.3f}  {bar}")
print("-"*64)

# ---- THE REMNANT, STATED ----
print("THE REMNANT (what survives the dimensional shift):")
print(f"  Excite the bond -> energy enters -> bond decays in AMPLITUDE")
print(f"  but every emitted photon carries {v0_v1_gap:.0f} cm^-1 — the INVARIANT.")
print(f"  The amount decays (tau persistence). The IDENTITY does not.")
print(f"  => remnant = the fingerprint frequency. The attractor the fold")
print(f"     returns to. 'One appearing across levels', made literal in decay.")

# save the curve for plotting later
np.save('decay_t.npy', np.linspace(0,4*tau,400))
np.save('decay_N.npy', np.exp(-np.linspace(0,4*tau,400)/tau))
results = {
    'fingerprint_cm': fingerprint_cm,
    'emission_cm': v0_v1_gap,
    'einstein_A_per_s': A,
    'radiative_lifetime_s': tau_rad,
}
print("-"*64)
print("RESULTS:", {k:(f"{v:.4e}" if isinstance(v,float) else v) for k,v in results.items()})
