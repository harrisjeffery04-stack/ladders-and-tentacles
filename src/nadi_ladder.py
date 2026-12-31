#!/usr/bin/env python3
"""
THE NADI SYSTEM ON THE LADDER — channels stress-tested rung by rung
====================================================================
The nadis (yogic channels: ida, pingala, sushumna + the claimed 72,000) make a
SHARPER claim than chakras: not vague centers but CHANNELS that carry something
along routes. Conduits-and-flow either map to a real substrate or don't. We
stress-test each claim: HELD where a real anatomical/physiological correlate
upholds it, BREAK where it's authored structure with no substrate. Template-mining
discipline: borrow structure, never import truth-claim, weight as weak correlate.

KEY for Jeff: ida/pingala map suggestively onto the AUTONOMIC NERVOUS SYSTEM —
the exact thing his HRV/vagal work measures. The breath practices that target the
nadis MEASURABLY shift autonomic balance. That's a real bridge, not metaphor.
"""
class Rung:
    def __init__(self,name,claim,mech,holds,note):
        self.name=name;self.claim=claim;self.mech=mech;self.holds=holds;self.note=note
    def show(self):
        print(f"  [{'HELD ' if self.holds is True else ('PART ' if self.holds=='part' else 'BREAK')}] {self.name}")
        print(f"        claim:     {self.claim}")
        print(f"        substrate: {self.mech}")
        print(f"        -> {self.note}\n")

print("="*80)
print("THE NADI SYSTEM — channels stress-tested against real anatomy/physiology")
print("="*80)
print("Sharper than chakras: nadis claim CHANNELS that CARRY + FLOW. Either a real")
print("substrate upholds the conduit, or it's authored. We test each, hold the seam.\n")

rungs=[
    Rung("RUNG 0 — there are channels in the body that carry things along routes",
        "the body has conduits that carry vital flow",
        "REAL conduits exist: nerves (carry signals), blood vessels, lymph, CSF channels, fascia "
        "planes. The body IS full of routed carrying-structures.",
        True,
        "The GENERIC claim holds trivially: the body is full of channels. The question is whether "
        "the SPECIFIC nadi map matches specific real conduits. That's where it gets tested."),

    Rung("RUNG 1 — IDA and PINGALA: two opposing channels, cooling vs heating",
        "ida (left, cooling, calming, lunar) and pingala (right, heating, activating, solar) "
        "are paired opposites that balance the system",
        "MAPS SUGGESTIVELY onto the AUTONOMIC NERVOUS SYSTEM: parasympathetic (rest/calm/'cooling') "
        "vs sympathetic (activate/'heating'). The two-branch opposing-balance structure is REAL "
        "physiology. Alternate-nostril breathing measurably shifts HRV/autonomic balance.",
        'part',
        "PARTIAL HOLD — the STRUCTURE (two opposing branches whose balance sets your state) is a "
        "real and measurable thing = the autonomic nervous system. The tradition found the FUNCTIONAL "
        "STRUCTURE without the anatomy. BUT the literal left/right-channel ANATOMY is not the actual "
        "ANS wiring (which crosses and distributes). Structure HELD, literal anatomy BREAKS. "
        "This is Jeff's HRV bridge: the nadi balance IS the autonomic balance he measures."),

    Rung("RUNG 2 — SUSHUMNA: the central channel up the spine",
        "the central channel runs up the spinal axis; the main route",
        "MAPS onto the SPINAL CORD / central neuraxis — the body's real central signaling trunk up "
        "the vertebral column. The 'central channel up the spine' has an obvious real correlate.",
        'part',
        "PARTIAL — a central neural trunk up the spine is REAL (spinal cord). The tradition's "
        "central-axis intuition matches gross anatomy. BUT the specific claim (kundalini rising "
        "THROUGH sushumna as energy) has no measured substrate. Axis HELD, the rising-energy "
        "content BREAKS / UNDETERMINED."),

    Rung("RUNG 3 — breath controls the channel balance",
        "controlling breath (pranayama, alternate-nostril) shifts which channel dominates",
        "REAL and MEASURABLE: slow breathing, extended exhale, and nostril manipulation DO shift "
        "autonomic balance (vagal tone up, HRV up, HR down). This is the SAME voiced-om/HRV lever "
        "Jeff confirmed. The breath->autonomic link is established physiology.",
        True,
        "HELD — strongly, and it's Jeff's own confirmed result. The tradition's core PRACTICE "
        "(breath shifts the channel balance) maps onto a real, measurable mechanism (breath shifts "
        "autonomic balance). The PRACTICE works even though the CHANNEL ANATOMY is wrong. They found "
        "a real lever and a wrong diagram for why it works."),

    Rung("RUNG 4 — the 72,000 nadis",
        "there are exactly 72,000 (or 72k+) subtle channels threading the body",
        "No anatomical correlate for a literal count of 72,000 discrete subtle channels. The number "
        "is traditional/symbolic. The nervous system has vastly MORE than 72k fibers; the figure "
        "isn't a measurement of anything.",
        False,
        "BREAK — authored structure. The specific number is symbolic, not counted. (Like Ifa's 256 "
        "= 2^8: a structurally meaningful number borrowed as template, NOT a measured anatomy.) "
        "Treat as weak correlate / mnemonic, never as a body-fact."),

    Rung("RUNG 5 — PRANA as a subtle energy flowing in the channels",
        "a subtle life-energy (prana) literally flows through the nadis",
        "No measured substrate for 'prana' as an energy distinct from known physiology (nerve "
        "signals, blood flow, metabolism). What the practices ACTUALLY modulate is measurable "
        "(autonomic tone, CO2, baroreflex) — no extra energy needed to explain the effects.",
        False,
        "BREAK — the same seam as 'the plant told them' and 'evolution has purpose.' The EFFECTS "
        "are real (calm, focus, shifted HRV); the ATTRIBUTION (a subtle energy called prana) is "
        "authored meaning over a real mechanism. Source/effect real, the energy-entity authored."),
]
for r in rungs: r.show()

print("="*80); print("VERDICT"); print("="*80)
print(" * RUNG 0 HELD trivially: the body IS full of real channels.")
print(" * RUNGS 1-2 PARTIAL: ida/pingala map onto the AUTONOMIC NERVOUS SYSTEM's two")
print("   opposing branches; sushumna onto the spinal axis. The tradition found the real")
print("   FUNCTIONAL STRUCTURE (opposing balance, central trunk) without the anatomy.")
print("   Structure HELD; literal channel-anatomy and rising-energy content BREAK.")
print(" * RUNG 3 HELD strongly: breath shifts the balance — REAL, MEASURABLE, and it's")
print("   Jeff's own confirmed voiced-om/HRV vagal lever. The PRACTICE works; the diagram")
print("   for WHY is wrong. They found a real lever with a wrong map.")
print(" * RUNGS 4-5 BREAK: the literal 72,000 count = symbolic (weak-correlate template);")
print("   'prana as a distinct energy' = authored meaning over real autonomic mechanism.")
print()
print(" ASSESSMENT: the nadi system is a REAL FUNCTIONAL MAP wearing a WRONG ANATOMICAL")
print(" DIAGRAM. The tradition correctly identified: (a) two opposing branches whose")
print(" balance sets your state, (b) a central axis, (c) breath as the control lever —")
print(" all of which map onto the autonomic nervous system and are MEASURABLE. It got the")
print(" STRUCTURE and the PRACTICE right and the SUBSTRATE wrong. Best use: as a")
print(" functional/practice template for autonomic self-regulation (Jeff's HRV work),")
print(" NOT as anatomy. Borrow the lever, drop the diagram. Seam held on every rung.")
