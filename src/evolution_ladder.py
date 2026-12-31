#!/usr/bin/env python3
"""
EVOLUTION ON THE LADDER — assessing the theory through invariant-through-transient
===================================================================================
Evolution is not a separate topic from the ladder — it IS the ladder's engine, the
mechanism by which one rung climbs to the next above the inanimate/animate wall.
Stress-test it the plant-story way: rung by rung, HELD where mechanism upholds it,
BREAK where it reaches past what mechanism shows. The ladder's own principle
(invariant through transient) is exactly evolution's structure: the GENE is the
remnant (invariant, copied), the ORGANISM is the transient (born, dies), and
SELECTION is the attractor that shapes which invariants persist.
"""
class Rung:
    def __init__(self,name,claim,mech,holds,note):
        self.name=name;self.claim=claim;self.mech=mech;self.holds=holds;self.note=note
    def show(self):
        print(f"  [{'HELD ' if self.holds else 'OPEN '}] {self.name}")
        print(f"        claim:     {self.claim}")
        print(f"        mechanism: {self.mech}")
        print(f"        -> {self.note}\n")

print("="*78)
print("EVOLUTION ON THE LADDER — invariant (gene) through transient (organism),")
print("                          shaped by the attractor (selection)")
print("="*78)
print("Evolution IS the ladder's climbing-engine above the inanimate/animate wall.")
print("We stress-test it rung by rung, the same discipline as the plant stories.\n")

rungs=[
    Rung("RUNG 0 — variation exists",
        "individuals differ; the differences are heritable",
        "Mutation, recombination, gene flow produce real heritable variation. DNA copying "
        "errors, crossover, etc. Directly observed, sequenced, measured.",
        True,
        "The raw material is real and measured. Variation = the SPREAD the attractor acts on. "
        "(Echoes the radical's variance: a distribution of possible forms.)"),

    Rung("RUNG 1 — the invariant is the GENE, not the organism",
        "what persists across generations is the heritable information",
        "The organism is built, lives, dies (transient). The gene is COPIED forward (invariant-"
        "through-transient). Selection acts on bodies but what's CONSERVED is the gene frequency. "
        "This is literally the remnant principle: amplitude (the body) decays, identity (the gene) persists.",
        True,
        "DEEP MATCH to the ladder: the gene is the REMNANT, the organism the TRANSIENT. Evolution "
        "is the remnant principle running in biology. The body is the photon; the gene is the "
        "conserved frequency carried forward."),

    Rung("RUNG 2 — selection is the attractor (order from a spread)",
        "the environment 'chooses' which variants persist",
        "Differential reproduction: variants that survive+reproduce more leave more copies. No "
        "designer needed — the environment is a FILTER (an attractor) that collapses the variance "
        "into adapted forms. Same shape as: order is evidence of an attractor (the chaos-coupling test).",
        True,
        "Selection = the governing template/attractor that turns formless variation into adapted "
        "shape. Directly observed (antibiotic resistance, finch beaks, peppered moths, lab evolution). "
        "The fold (environment) shapes the variance (mutations) into a product (adaptation)."),

    Rung("RUNG 3 — speciation: the climb between rungs",
        "populations split into new species over time",
        "Reproductive isolation (geographic, temporal, behavioral) + accumulated divergence -> "
        "populations that can no longer interbreed. Observed in real time (ring species, cichlids, "
        "experimental Drosophila, Lenski's E. coli 75,000+ generations).",
        True,
        "The climb between rungs is real and HAS been observed. Speciation = a new emergent level "
        "where the prior template (one gene pool) splits into two. The ladder's magnitude-transition, "
        "in biology, watched live."),

    Rung("RUNG 4 — common descent: one tree, traced",
        "all life shares ancestry; the tree is real",
        "Independent lines converge: fossil sequence, comparative anatomy, and (decisive) molecular "
        "phylogenetics — DNA/protein similarity nests organisms into ONE consistent tree. The genetic "
        "code itself is near-universal (shared inheritance). Endogenous retroviruses at shared loci = "
        "a near-unfalsifiable common-descent signature.",
        True,
        "Common descent is as well-supported as anything in science — multiple independent methods "
        "converge on the same tree. The invariant (the genetic code) is shared from the root: the "
        "remnant traced all the way down, like consciousness tracing itself to carbon."),

    Rung("RUNG 5 — abiogenesis: the wall (located, not crossed)",
        "life arose from non-life by the same gradual process",
        "Evolution by natural selection REQUIRES a replicator to already exist — it explains the "
        "climb AFTER life, not the origin OF life. Origin-of-life chemistry (RNA world, etc.) is "
        "active research, NOT settled. This is the inanimate/animate WALL from the ladder.",
        False,
        "OPEN — and this is the HONEST boundary, not a weakness of evolution. Evolution's domain "
        "STARTS at the first replicator. Abiogenesis is a SEPARATE, unsolved problem (the wall the "
        "ladder located but did not cross). Conflating them is the common error — evolution doesn't "
        "claim to cross the wall; it describes everything ABOVE it."),

    Rung("RUNG 6 — direction/purpose: the reach to watch",
        "evolution is going SOMEWHERE; it improves toward a goal",
        "Mechanism shows NO foresight, no goal, no ladder-of-progress. Selection is LOCAL (fitness "
        "in THIS environment now) — not global improvement. 'Higher' organisms is a human overlay. "
        "Complexity sometimes increases, sometimes decreases (parasites simplify).",
        False,
        "BREAK — the teleological reading is AUTHORED meaning over a real signal. Evolution HAPPENS "
        "(real, mechanistic) but it AIMS at nothing (no purpose in the mechanism). 'Evolution is "
        "progress toward us' = the same seam as 'the plant told them.' Source real, direction authored. "
        "The mechanism is true; the story of purpose is laid on top by us."),
]
for r in rungs: r.show()

print("="*78); print("VERDICT"); print("="*78)
print(" * RUNGS 0-4 HELD: variation, gene-as-invariant, selection-as-attractor,")
print("   speciation, and common descent are mechanism — observed, measured, converged-on")
print("   by independent methods. Evolution is the LADDER'S OWN ENGINE in biology:")
print("   the gene is the remnant, the organism the transient, selection the attractor.")
print("   It is as well-supported as any theory in science.")
print(" * RUNG 5 OPEN: abiogenesis is the inanimate/animate WALL — evolution starts AT")
print("   the first replicator; the origin OF life is a separate, unsolved problem.")
print("   Evolution does not claim to cross the wall (a common misattribution).")
print(" * RUNG 6 BREAK: 'evolution has a direction/purpose' is AUTHORED meaning over a")
print("   real mechanism. Selection is local, blind, goalless. 'Progress toward us' is")
print("   the same seam as 'the plant told them' — the mechanism is real, the telos is laid on.")
print()
print(" ASSESSMENT: the THEORY (descent with modification via natural selection) is")
print(" mechanism, HELD on every rung in its actual domain. The two BREAKS are NOT")
print(" weaknesses of the theory — they're places people EXTEND it past its domain:")
print(" down into abiogenesis (a different problem) and up into purpose (an authored")
print(" overlay). Evolution assessed on the ladder: a remnant-through-transient engine,")
print(" true where it speaks, with its honest boundaries exactly where the ladder predicts.")
