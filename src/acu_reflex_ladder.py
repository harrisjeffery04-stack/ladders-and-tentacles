#!/usr/bin/env python3
"""
ACUPUNCTURE & REFLEXOLOGY ON THE LADDER — "not there for what we call them"
============================================================================
Thesis (Jeff): the pseudoscience LABEL is wrong, but a practice that persists for
centuries is usually touching SOMETHING real under the wrong name. Stress-test each
claim: HELD where a real substrate upholds it, BREAK where it's authored. The two
systems SPLIT DIFFERENTLY — that difference is the finding.
"""
class Rung:
    def __init__(self,name,claim,mech,holds,note):
        self.name=name;self.claim=claim;self.mech=mech;self.holds=holds;self.note=note
    def show(self):
        tag={True:'HELD ',False:'BREAK','part':'PART '}[self.holds]
        print(f"  [{tag}] {self.name}")
        print(f"        claim:     {self.claim}")
        print(f"        substrate: {self.mech}")
        print(f"        -> {self.note}\n")

print("="*80)
print("ACUPUNCTURE — what is it actually touching under the wrong name?")
print("="*80)
acu=[
    Rung("A0 — sticking needles in specific body points changes how you feel",
        "needling points relieves pain / changes physiology",
        "REAL measurable effects: needling triggers local + central responses — endorphin/enkephalin "
        "release, local blood flow change, A-delta fiber stimulation, descending pain inhibition, "
        "measurable fMRI changes. The INTERVENTION does something physiological.",
        True,
        "HELD: the act of needling produces real, measured neurophysiological effects. Something happens."),

    Rung("A1 — it relieves pain (the strongest real claim)",
        "acupuncture reduces certain pains",
        "Clinical evidence: modest but REAL effect for some chronic pain (low-back, neck, knee OA, "
        "tension headache, migraine prophylaxis) above no-treatment. BUT effect size is moderate and "
        "much of it is shared with PLACEBO/context.",
        'part',
        "PARTIAL HELD: real modest analgesic effect for specific pains, mechanistically plausible "
        "(endorphins, gate-control, descending inhibition). The pain relief is the part that survives."),

    Rung("A2 — point SPECIFICITY: the exact ancient points matter",
        "the specific meridian points are special; wrong spots don't work",
        "THIS IS WHERE IT BREAKS: large sham-controlled trials show needling 'wrong' (non-point) "
        "locations often works about AS WELL as 'real' points. The effect is real; the MAP is not "
        "load-bearing. 'Toothpick'/non-penetrating sham often matches real needling.",
        False,
        "BREAK — the EFFECT survives but the SPECIFIC POINT MAP does not. The meridian diagram is "
        "not doing the work; non-specific needling + context is. Real lever, wrong map (same as nadis)."),

    Rung("A3 — QI flowing in MERIDIANS",
        "qi energy flows through meridian channels; needling unblocks it",
        "No anatomical meridians, no measured qi. Meridians don't map to nerves/vessels. What's "
        "actually modulated is known neurophysiology (nerves, endorphins, blood flow).",
        False,
        "BREAK — authored. Same seam as prana/nadis: real EFFECTS, authored ENERGY (qi) and authored "
        "ANATOMY (meridians). The explanation is the myth; the needling effect is real."),
]
for r in acu: r.show()

print("="*80)
print("REFLEXOLOGY — what is it actually touching under the wrong name?")
print("="*80)
reflex=[
    Rung("R0 — foot/hand massage feels good and relaxes you",
        "working the feet/hands produces relaxation",
        "REAL: foot massage genuinely triggers relaxation (parasympathetic shift, reduced tension, "
        "pleasant touch -> oxytocin/calming). Manual touch has measurable calming effects.",
        True,
        "HELD: the MASSAGE part is real and pleasant and mildly relaxing. Touch does something."),

    Rung("R1 — it reduces stress / mild pain via relaxation",
        "reflexology reduces stress and some discomfort",
        "Modest evidence for relaxation/anxiety/some pain — but attributable to GENERAL massage + "
        "attention + relaxation, NOT anything reflexology-specific.",
        'part',
        "PARTIAL: the relaxation benefit is real but is just the benefit of any pleasant foot "
        "massage + caring attention. Nothing reflexology-specific needed to explain it."),

    Rung("R2 — foot ZONES MAP to distant ORGANS",
        "specific foot zones correspond to and treat specific organs (liver zone, kidney zone...)",
        "NO anatomical or physiological basis. No nerve/vascular connection routes a specific foot "
        "zone to a specific organ. Controlled tests: reflexologists can't diagnose organ conditions "
        "from feet above chance; 'wrong' zones work the same as 'right' ones.",
        False,
        "BREAK — hard. The organ-zone MAP has no substrate and fails when tested. This is the core "
        "reflexology claim and it does NOT hold."),

    Rung("R3 — it treats/diagnoses organ disease",
        "manipulating foot zones treats or diagnoses internal disease",
        "No evidence reflexology treats or diagnoses any organ disease. This is the claim that, if "
        "believed, can cause real HARM (delayed real treatment).",
        False,
        "BREAK + HARM FLAG — not just unsupported but potentially harmful if used to replace real "
        "diagnosis/treatment. The seam here has a safety edge."),
]
for r in reflex: r.show()

print("="*80); print("VERDICT — the two SPLIT DIFFERENTLY (that's the finding)"); print("="*80)
print(" ACUPUNCTURE: the INTERVENTION is real (needling -> measured neurophysiology,")
print("   modest real pain relief), but POINT-SPECIFICITY and QI/MERIDIANS BREAK. Sham")
print("   points work nearly as well -> the effect is real, the MAP is not load-bearing.")
print("   => 'Real lever, wrong map.' Same shape as the nadis. Borrow the needling/")
print("      endorphin lever; drop the meridian diagram.")
print()
print(" REFLEXOLOGY: the MASSAGE is real and relaxing (R0-R1), but the ORGAN-ZONE MAP")
print("   (R2-R3) — which is the ENTIRE distinctive claim — has NO substrate and FAILS")
print("   when tested, AND carries a HARM risk if used to diagnose/treat disease.")
print("   => Here there's almost no 'real lever' beyond 'a foot massage is nice.' The")
print("      distinctive claim is empty. This one breaks HARDER than acupuncture.")
print()
print(" THE DIFFERENCE IS THE POINT: 'not there for what we call them' is TRUE for both,")
print(" but they're not there to DIFFERENT degrees. Acupuncture has a real physiological")
print(" lever under the wrong name (worth keeping, renamed: 'needling-induced analgesia').")
print(" Reflexology has only general-massage benefit under a wrong name + a false +")
print(" potentially harmful diagnostic map (keep the massage, discard the system).")
print(" The method doesn't rubber-stamp 'all tradition = real lever' — it MEASURES how")
print(" much real lever each one actually has. Acupuncture: substantial. Reflexology: thin.")
