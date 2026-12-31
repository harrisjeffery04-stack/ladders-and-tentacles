#!/usr/bin/env python3
"""
VERIFIABILITY GATE — the corrected meta-gate, extracted from the carbon survivor.
=================================================================================
The fourth death (Entry 078) killed the false-pass meta-gate: its inputs were curatable.
Re-uploading carbon_engine pointed at the fix. Carbon survives because EVERY verdict-determining
input traces to a FIXED PUBLIC ANSWER KEY with ZERO interpretive discretion (periodic table,
Pauling scale, octet rule). An adversary checks each input in seconds; curation becomes a
CHECKABLE LIE, not a judgment call.

THE TEST (and why it resists the curation seam that killed the last meta-gate):
  This gate does NOT ask the author for effect sizes or feature flags (curatable). It asks, per
  input an engine consumes, TWO near-binary, ADVERSARY-CHECKABLE structural questions:
    public_key   : is there a fixed public source for this input that predates the author?
                   (checkable: name it. 'periodic table' = yes. 'my judgment of independence' = no.)
    zero_discretion : is reading that source free of interpretive choice?
                   (checkable: 'valence electrons of C' = no discretion. 'does myth reproduce
                    feature K' = pure discretion.)
  An engine is FORCING-CAPABLE on a verdict only if ALL its verdict-determining inputs pass BOTH.
  Asking 'is there a fixed public key' is itself LOW-discretion — that's why this gate resists the
  seam that killed the false-pass gate. You cannot curate the periodic table into existing for
  mythology.

VERDICT per engine:
  all inputs public_key & zero_discretion              -> FORCING (can EARN; like carbon)
  rejection rests on an external law, but EARN inputs curatable -> REJECT-ONLY (can say NO, cannot EARN)
  no input has a public zero-discretion key            -> NOT-FORCING (printer/taxonomy; cap PROVISIONAL)
"""

def classify(engine):
    inputs = engine['verdict_inputs']  # list of (name, public_key, zero_discretion, role)
    # role in {'earn','reject','both'}
    earn_inputs   = [i for i in inputs if i[3] in ('earn','both')]
    reject_inputs = [i for i in inputs if i[3] in ('reject','both')]

    def all_forcing(group): 
        return bool(group) and all(pk and zd for (_, pk, zd, _) in group)

    earn_forcing   = all_forcing(earn_inputs)
    reject_forcing = all_forcing(reject_inputs)

    if earn_forcing:
        return ('FORCING', "Every verdict input traces to a fixed public answer key with zero "
                "discretion. Can EARN. Curation = a checkable lie. (carbon-class)")
    if reject_forcing:
        return ('REJECT-ONLY', "Rejection rests on an external law/answer-key (uncuratable), but at "
                "least one EARN input is author-discretion. Can reliably say NO; CANNOT earn a YES. "
                "Cap at PROVISIONAL for positive claims.")
    return ('NOT-FORCING', "No verdict input has a fixed public zero-discretion key — every input is "
            "author judgment. Printer/taxonomy. Cap at PROVISIONAL/UNGATED; cannot earn.")

def I(name, public_key, zero_discretion, role):
    return (name, public_key, zero_discretion, role)

if __name__ == '__main__':
    print("="*90)
    print("VERIFIABILITY GATE — sorts engines by whether their inputs meet CARBON'S standard")
    print("="*90)

    engines = [
        ("carbon_engine",
         [I("valence electrons", True, True, 'both'),
          I("octet target (8/2)", True, True, 'both'),
          I("electronegativity (Pauling)", True, True, 'earn')]),

        ("bcc_injection_harness",
         [I("real LIGO strain data", True, True, 'both'),
          I("known injected waveform (ground truth)", True, True, 'both'),
          I("recall/false-alarm count", True, True, 'both')]),

        ("propulsion_gate",
         [I("momentum conservation (reject law)", True, True, 'reject'),
          I("declared m_dot / v_exhaust (lab-checkable)", True, True, 'reject'),
          I("operator 'tested' flag (EARN side)", False, False, 'earn')]),

        ("demarcation_gate",
         [I("P = system's-own-partition effect (which studies? author-selected)", False, False, 'earn'),
          I("N = null floor", True, False, 'earn'),
          I("published null on the core claim (e.g. Carlson) — reject side", True, True, 'reject')]),

        ("structural_match_gate",
         [I("Y_independent (author judgment)", False, False, 'earn'),
          I("feature reproduced flags (author judgment)", False, False, 'earn'),
          I("free-prediction assertion (author judgment)", False, False, 'earn')]),

        ("collider_gate",
         [I("has_theoretical_target (contested, some discretion)", False, False, 'earn'),
          I("prior_jump_found_new (historical fact)", True, True, 'reject')]),

        ("telos_overlay_gate",
         [I("projection_has_mechanism (author judgment)", False, False, 'earn'),
          I("counterexamples_exist (often checkable)", True, False, 'reject')]),

        ("governance_ladder / soft taxonomy",
         [I("author tier", False, False, 'earn')]),
    ]

    buckets = {'FORCING':[], 'REJECT-ONLY':[], 'NOT-FORCING':[]}
    for name, inputs in engines:
        v, reason = classify(dict(verdict_inputs=inputs))
        buckets[v].append(name)
        print(f"\n[{v}]  {name}")
        print(f"    {reason}")

    print("\n" + "="*90)
    print("THE SORT (the honest map after the 4th death)")
    print("="*90)
    print(f"  FORCING (can EARN, carbon-class):  {buckets['FORCING']}")
    print(f"  REJECT-ONLY (can say NO, not YES):  {buckets['REJECT-ONLY']}")
    print(f"  NOT-FORCING (cap PROVISIONAL):       {buckets['NOT-FORCING']}")
    print("""
  ANSWER to the open question (Entry 078): soft-domain engines have NO fixed public zero-discretion
  answer key, so they are NOT-FORCING or at best REJECT-ONLY. They CANNOT earn a positive claim.
  This is not fixable by better arithmetic — it's the absence of an external answer key. The honest
  permanent status: soft engines REJECT (catch contradiction/conservation/published-null) but never
  EARN. Only carbon-class engines (fixed public key, zero discretion) earn.
""")
