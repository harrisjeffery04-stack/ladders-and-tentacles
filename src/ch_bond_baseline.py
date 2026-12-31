"""
C-H BOND BASELINE  -- Morse oscillator, real parameters, units done carefully.
"""
import numpy as np
from scipy.linalg import eigh

# constants (SI)
hbar = 1.054571817e-34
h    = 6.62607015e-34
c    = 2.99792458e8          # m/s
c_cm = 2.99792458e10         # cm/s
amu  = 1.66053906660e-27

# C-H reduced mass
m_C = 12.011*amu; m_H = 1.008*amu
mu  = (m_C*m_H)/(m_C+m_H)

# real C-H numbers
De_cm = 38000.0              # cm^-1 well depth
we_cm = 2900.0               # cm^-1 harmonic freq (the invariant)

# energies in Joules
De = De_cm * h * c_cm        # E = h c nu_tilde, nu_tilde in cm^-1, c in cm/s
we = we_cm * h * c_cm

# Morse alpha (1/m):  we = (alpha/2pi) sqrt(2 De/mu)  [angular];
# using omega = 2 pi c we_cm :  omega = alpha sqrt(2 De/mu)
omega = 2*np.pi*c_cm*we_cm   # rad/s
alpha = omega*np.sqrt(mu/(2*De))   # 1/m
print(f"alpha = {alpha:.3e} 1/m  (expect ~2e10)")

# spatial grid in meters
N = 3000
x = np.linspace(-0.4e-10, 2.0e-10, N)
dx = x[1]-x[0]
ax = np.clip(alpha*x, -30, 30)        # guard the exponential
V = De*(1-np.exp(-ax))**2

# Hamiltonian (finite difference)
main = hbar**2/(mu*dx**2) + V
off  = -hbar**2/(2*mu*dx**2)*np.ones(N-1)
H = np.diag(main)+np.diag(off,1)+np.diag(off,-1)

vals,vecs = eigh(H)
E_cm = vals/(h*c_cm)
bound = E_cm < De_cm
n_bound = int(np.sum(bound))

print("="*60)
print("C-H BOND BASELINE (Morse oscillator)")
print("="*60)
print(f"reduced mass : {mu/amu:.4f} amu")
print(f"well depth   : {De_cm:.0f} cm^-1")
print(f"harmonic we  : {we_cm:.0f} cm^-1   <-- C-H INVARIANT")
print(f"bound states : {n_bound}")
print("-"*60)
print("vibrational ladder, cm^-1 above well bottom:")
prev=None
for n in range(10):
    if prev is None:
        print(f"  v={n}: {E_cm[n]:9.1f}")
    else:
        print(f"  v={n}: {E_cm[n]:9.1f}   gap {E_cm[n]-prev:7.1f}")
    prev=E_cm[n]
print("-"*60)
print("Gaps shrink as it climbs = anharmonicity = bond softening")
print("toward dissociation. v0->v1 gap = the C-H IR peak.")

np.save('ch_x.npy', x); np.save('ch_V.npy', V); np.save('ch_vecs.npy', vecs[:,:10]); np.save('ch_Ecm.npy', E_cm[:10])
print("saved grid, potential, first 10 wavefunctions for next step")
