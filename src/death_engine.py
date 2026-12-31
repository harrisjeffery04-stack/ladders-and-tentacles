#!/usr/bin/env python3
"""
DEATH ENGINE — hard-data, theory-stripped
=========================================
"Death" is not one event. Broken down (the word -> the measurable handles):

  1. CESSATION of entropy-maintenance: the living system stops spending energy
     to hold its low-entropy form; it begins relaxing toward equilibrium.
     (thermodynamic, measurable: metabolic stop)
  2. CASCADE of eigenform-collapses DOWN the rungs at DIFFERENT times:
     organism-death -> organ-death -> cellular-death happen hours apart.
     Death propagates down the ladder. (measurable timing)
  3. IRREVERSIBILITY is the defining line: drift that recovers (sleep, anesthesia,
     hibernation, resuscitated clinical death) is NOT death; drift past the point
     of no return IS. (the fidelity-gate tolerance band, made one-way)
  4. REMNANT: the transient (organism) dies; the invariant (gene phi) may persist
     (DNA in a corpse briefly; copied into offspring indefinitely).
     Death of the carrier != death of the form.

NOT in scope (the labeled hole): what happens to the SUBJECT/experiencer.
Subjecthood was never earned; its cessation cannot be measured. Death inherits
that hole from consciousness — it does not create a new one.
"""
import numpy as np

# ---------- (2) the cascade: measured collapse times down the rungs ----------
# Representative published-order clinical values (minutes after cardiac arrest,
# order of magnitude; exact numbers vary by tissue/temperature).
RUNG_COLLAPSE = [
    ("circulation stops (clinical death)",        0),
    ("cortical activity ceases (isoelectric EEG)", 0.5),   # ~20-40s to minutes
    ("neurons begin irreversible injury",          4),     # ~4-6 min window
    ("whole-brain death",                          10),    # tens of minutes
    ("most organ tissue non-viable (warm)",        60),    # ~1 hr warm ischemia
    ("cellular death widespread",                  240),   # hours
    ("DNA still recoverable (remnant)",            10080),  # days-weeks
]

def cascade_report():
    print("CASCADE — death propagates DOWN the rungs at different times:")
    for name, t in RUNG_COLLAPSE:
        when = (f"{t:.0f} min" if t < 120 else
                f"{t/60:.0f} hr"  if t < 1440 else
                f"{t/1440:.0f} day")
        print(f"   t+{when:>7}  {name}")
    print("   -> 'death' blurs a CASCADE into one word. Each rung is its own collapse.")

# ---------- (3) irreversibility: recoverable drift vs point-of-no-return ----------
def is_death(drift_trajectory, recovery_threshold, sustained_windows=3):
    """
    drift_trajectory: successive fidelity/vitality readings (1.0=full form, 0=equilibrium)
    Death = drift below the recovery threshold that does NOT recover, sustained.
    Distinguishes death from RECOVERABLE collapse (sleep/anesthesia/hibernation).
    """
    x = np.asarray(drift_trajectory, float)
    below = x < recovery_threshold
    # find the longest run below threshold at the END (irreversible = never comes back)
    tail_below = 0
    for v in below[::-1]:
        if v: tail_below += 1
        else: break
    if tail_below >= sustained_windows and x[-1] < recovery_threshold:
        return "DEATH (drift past recovery threshold, sustained, no return)"
    if below.any():
        return "RECOVERABLE COLLAPSE (dropped below threshold but recovered) — NOT death"
    return "ALIVE (form maintained above threshold)"

# ---------- (1) entropy-maintenance: is the system still pumping? ----------
def maintenance_state(entropy_production_rate, baseline_rate):
    """Living = actively producing entropy to hold internal order (pumping against gradient).
    Death = maintenance ceases; system relaxes toward equilibrium.
    Returns fraction of baseline maintenance still running."""
    frac = entropy_production_rate / baseline_rate if baseline_rate else 0.0
    if frac > 0.5:  return f"MAINTAINING ({frac*100:.0f}% of baseline) — holding the form"
    if frac > 0.05: return f"FAILING ({frac*100:.0f}%) — maintenance collapsing"
    return f"CEASED ({frac*100:.0f}%) — relaxing to equilibrium"

# ---------- (4) remnant: does the invariant persist past the transient? ----------
def remnant_check(organism_alive, gene_copies_forward, dna_intact):
    """Death of carrier != death of form. Track the invariant (phi) past the transient."""
    persist = []
    if gene_copies_forward: persist.append("gene copied into offspring (phi persists indefinitely)")
    if dna_intact:          persist.append("DNA still recoverable in remains (phi persists briefly)")
    if not organism_alive and persist:
        return "TRANSIENT DEAD, INVARIANT PERSISTS: " + "; ".join(persist)
    if not organism_alive:
        return "TRANSIENT DEAD, no persisting invariant located"
    return "ALIVE"

if __name__ == "__main__":
    print("="*66); print("DEATH ENGINE — broken down, forced, tiered"); print("="*66)
    print()
    cascade_report()

    print("\nIRREVERSIBILITY test (death vs recoverable collapse):")
    # a: anesthesia-like dip that recovers
    print("  anesthesia dip:", is_death([1.0,0.9,0.3,0.2,0.6,0.95,1.0], recovery_threshold=0.4))
    # b: sustained collapse, no return
    print("  terminal:      ", is_death([1.0,0.8,0.5,0.3,0.15,0.08,0.05], recovery_threshold=0.4))
    # c: hibernation-like deep but held/recovered
    print("  hibernation:   ", is_death([1.0,0.35,0.30,0.32,0.30,0.7,1.0], recovery_threshold=0.4))

    print("\nENTROPY-MAINTENANCE state:")
    print("  living:", maintenance_state(1.0, 1.0))
    print("  dying: ", maintenance_state(0.2, 1.0))
    print("  dead:  ", maintenance_state(0.01, 1.0))

    print("\nREMNANT (invariant past the transient):")
    print("  ", remnant_check(organism_alive=False, gene_copies_forward=True, dna_intact=True))

    print("\n" + "="*66)
    print("BANKED (forceable): death = cessation of entropy-maintenance + a CASCADE")
    print("of eigenform-collapses down the rungs at different measured times, defined")
    print("by IRREVERSIBILITY (vs recoverable collapse: sleep/anesthesia/hibernation),")
    print("with the INVARIANT (gene) often persisting past the dead transient.")
    print("THE HOLE (not claimed): what happens to the SUBJECT/experiencer. Inherited")
    print("from consciousness — subjecthood was never earned, so its end can't be measured.")
