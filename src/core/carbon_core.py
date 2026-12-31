"""
CARBON ROOTING ENGINE  —  core library  (carbon_core.py)
=========================================================
The coherent core. The tentacles (sims) reach from here.

PURPOSE
  Maintain coherence across many simulations without re-deriving context
  or tripping on syntax each turn. One core holds: the constants, the
  rooted attributes, the verification ladder, and the answer-key of
  confirmed typifications. Each sim is a tentacle reaching down into the
  substance to ask, at its rung:  DOES IT HOLD?

THE METHOD (four parts, the spine):
  1. ROOT   — anchor an attribute in a real physical mechanism (atomic level).
  2. CLIMB  — simulate atom -> bond -> compound, rung by rung.
  3. CHECK  — compare each rung to CONFIRMED typification (the answer key).
  4. HOLD/BREAK — held = verified rooting; broke = the contextual boundary
                  (which is data, not failure).

PRINCIPLE (held throughout):
  The source is real. The meaning is authored. The seam stays visible.
  Anthropomorphism here is DISCIPLINED ROOTING: an attribute is kept only
  if the physical mechanism upholds it AND it survives the climb against
  what we already know is true.
"""

import numpy as np
from scipy.linalg import eigh

# ============================================================
# REAL CONSTANTS  (physical anchors — not invented)
# ============================================================
HBAR = 1.054571817e-34      # J*s
H    = 6.62607015e-34       # J*s
C_M  = 2.99792458e8         # m/s
C_CM = 2.99792458e10        # cm/s
AMU  = 1.66053906660e-27    # kg
EV   = 1.602176634e-19      # J
KB   = 1.380649e-23         # J/K

# atomic masses (amu) — the answer key starts here
MASS = {
    'H': 1.008, 'C': 12.011, 'N': 14.007, 'O': 15.999,
    'F': 18.998, 'Cl': 35.45, 'S': 32.06, 'P': 30.974,
}

# Pauling electronegativity — physical anchor for "eagerness to pull electrons"
ELECTRONEG = {
    'H': 2.20, 'C': 2.55, 'N': 3.04, 'O': 3.44,
    'F': 3.98, 'Cl': 3.16, 'S': 2.58, 'P': 2.19,
}


# ============================================================
# ROOTED ATTRIBUTES  — disciplined anthropomorphism
# each attribute names: the quality, its physical anchor, and the
# mechanism-support test that earns it. NOTHING kept that fails the test.
# ============================================================
class RootedAttribute:
    """An abstract quality bound to a real physical mechanism."""
    def __init__(self, name, anchor_quantity, mechanism, holds_if):
        self.name = name                  # e.g. "eagerness"
        self.anchor = anchor_quantity     # e.g. "electronegativity / valence vacancy"
        self.mechanism = mechanism        # plain words: why the physics upholds it
        self.holds_if = holds_if          # a callable(element_data) -> bool/score

    def test(self, element, data):
        """Does the mechanism support the attribute for this element?"""
        try:
            return self.holds_if(data)
        except Exception:
            return None


def reduced_mass(a, b):
    """Reduced mass of a two-atom system, in kg. The mass that vibrates."""
    ma, mb = MASS[a]*AMU, MASS[b]*AMU
    return (ma*mb)/(ma+mb)


# ============================================================
# TENTACLE #1 — the bond vibration sim (Morse oscillator)
# the rung we already built and CONFIRMED against real spectroscopy.
# ============================================================
def morse_ladder(atom_a, atom_b, De_cm, we_cm, n_report=10, N=3000):
    """
    Solve a two-atom bond as a Morse oscillator from first principles.
    Returns the vibrational energy ladder (cm^-1) and the wavefunctions.
    De_cm : well depth (cm^-1)  — how much energy before the bond breaks
    we_cm : harmonic frequency (cm^-1) — the bond's INVARIANT fingerprint
    """
    mu = reduced_mass(atom_a, atom_b)
    De = De_cm * H * C_CM
    omega = 2*np.pi*C_CM*we_cm
    alpha = omega*np.sqrt(mu/(2*De))      # 1/m, Morse range parameter

    x = np.linspace(-0.4e-10, 2.0e-10, N)
    dx = x[1]-x[0]
    ax = np.clip(alpha*x, -30, 30)
    V = De*(1-np.exp(-ax))**2

    main = HBAR**2/(mu*dx**2) + V
    off  = -HBAR**2/(2*mu*dx**2)*np.ones(N-1)
    Ham = np.diag(main)+np.diag(off,1)+np.diag(off,-1)

    vals, vecs = eigh(Ham)
    E_cm = vals/(H*C_CM)
    bound = E_cm < De_cm
    n_bound = int(np.sum(bound))

    ladder = [float(E_cm[n]) for n in range(min(n_report, n_bound))]
    gaps = [ladder[i]-ladder[i-1] for i in range(1, len(ladder))]
    return {
        'bond': f"{atom_a}-{atom_b}",
        'reduced_mass_amu': mu/AMU,
        'well_depth_cm': De_cm,
        'fingerprint_cm': we_cm,      # the invariant
        'n_bound_states': n_bound,    # the bond's capacity (rungs before breaking)
        'ladder_cm': ladder,
        'gaps_cm': gaps,              # shrinking = anharmonic softening
        'x_m': x, 'V_J': V, 'wavefns': vecs[:, :n_report],
    }


# ============================================================
# THE VERIFICATION LADDER  — climb + check + hold/break
# ============================================================
class Rung:
    """One level of the climb: a substance with a confirmed typification."""
    def __init__(self, name, level, confirmed, predicted=None):
        self.name = name                # e.g. "C-H bond", "methane"
        self.level = level              # 'bond', 'molecule', 'compound'
        self.confirmed = confirmed      # the answer key (what we already know)
        self.predicted = predicted      # what our rooting predicts
        self.held = None                # set by check()

    def check(self, tolerance=0.10):
        """Does the prediction match the confirmed answer key, within tolerance?"""
        if self.predicted is None or self.confirmed is None:
            self.held = None
            return None
        # numeric comparison where possible
        try:
            c = float(self.confirmed); p = float(self.predicted)
            self.held = abs(c - p) / abs(c) <= tolerance
        except (TypeError, ValueError):
            self.held = (self.predicted == self.confirmed)
        return self.held


class Ladder:
    """The coherent climb. Holds rungs; each reports hold/break vs answer key."""
    def __init__(self, attribute_name):
        self.attribute = attribute_name
        self.rungs = []

    def add(self, rung):
        self.rungs.append(rung)
        return rung

    def climb_report(self):
        lines = [f"LADDER for attribute: '{self.attribute}'"]
        boundary = None
        for r in self.rungs:
            held = r.check()
            mark = "HELD " if held else ("BROKE" if held is False else " ?  ")
            lines.append(f"  [{mark}] {r.level:9s} {r.name:18s} "
                         f"predicted={r.predicted} confirmed={r.confirmed}")
            if held is False and boundary is None:
                boundary = r.name
        if boundary:
            lines.append(f"  --> CONTEXTUAL BOUNDARY at: {boundary} "
                         f"(attribute stops holding here — this is DATA)")
        else:
            lines.append("  --> attribute held across all checked rungs (verified rooting)")
        return "\n".join(lines)


# ============================================================
# THE ROOTED ATTRIBUTE LIBRARY  — earned, mechanism-checked
# ============================================================
def build_attribute_library():
    """Attributes kept only because a real mechanism upholds them."""
    lib = {}

    # EAGERNESS — anchored in valence vacancy + electronegativity.
    # Mechanism: an atom with an unfilled valence shell and high pull on
    # electrons readily forms bonds. That readiness IS 'eagerness', rooted.
    lib['eagerness'] = RootedAttribute(
        name='eagerness',
        anchor_quantity='electronegativity + valence vacancy',
        mechanism=("an unfilled shell + strong electron pull = high readiness "
                   "to bond. The readiness is the physical fact; 'eager' is its "
                   "honest compression."),
        holds_if=lambda d: d.get('electroneg', 0) >= 2.0 and d.get('valence_gap', 0) > 0,
    )

    # PARTICULARITY — anchored in the specificity of an element's bonding.
    # Mechanism: hydrogen's single electron makes its bonding behavior highly
    # specific/selective. 'Particular' = that selectivity, rooted.
    lib['particularity'] = RootedAttribute(
        name='particularity',
        anchor_quantity='valence structure specificity',
        mechanism=("few valence electrons -> highly specific bonding patterns. "
                   "The selectivity is real; 'particular' names it honestly."),
        holds_if=lambda d: d.get('valence_electrons', 99) <= 2,
    )

    return lib


# element data for the attribute tests
ELEMENT_DATA = {
    'H': {'electroneg': 2.20, 'valence_electrons': 1, 'valence_gap': 1},
    'C': {'electroneg': 2.55, 'valence_electrons': 4, 'valence_gap': 4},
    'O': {'electroneg': 3.44, 'valence_electrons': 6, 'valence_gap': 2},
    'N': {'electroneg': 3.04, 'valence_electrons': 5, 'valence_gap': 3},
}


if __name__ == '__main__':
    print("CARBON ROOTING ENGINE — core online.")
    print("Tentacles available: morse_ladder(); Ladder/Rung verification; "
          "attribute library.")
    lib = build_attribute_library()
    print(f"Rooted attributes: {list(lib.keys())}")
    # quick self-test: does 'eagerness' hold for H?
    eager = lib['eagerness']
    print(f"\n'eagerness' rooted in: {eager.anchor}")
    print(f"  mechanism: {eager.mechanism}")
    for el in ['H', 'C', 'O', 'N']:
        result = eager.test(el, ELEMENT_DATA[el])
        print(f"  {el}: eagerness holds? {result}")
