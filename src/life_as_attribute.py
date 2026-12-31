#!/usr/bin/env python3
"""
LIFE AS AN ATTRIBUTE — life as a conditional property of planetary bodies
=========================================================================
Not 'aliens'. Not directed. Life treated EXACTLY like eagerness: an ATTRIBUTE
that matter expresses WHERE PHYSICAL CONDITIONS PERMIT. Just as eagerness is
rooted in valence-gap, 'life-bearing' is rooted in a set of measurable
planetary conditions. Panspermia = the real mechanism by which the SEEDS of
the attribute propagate between bodies.

SEAM (Jeff drew it himself): life-as-physical-attribute (matter organizes into
self-maintaining replicators where conditions allow) — YES. Life intending/
directing itself — NO. No agency smuggled in. Life as a FORCE/attribute only.

HONEST: panspermia is a real, seriously-studied hypothesis (extremophiles
survive space; organics on meteorites/comets; Mars<->Earth material transfer).
Mars past-habitability is a live scientific question. This tool scores the
ATTRIBUTE's conditions; it does not claim life is found anywhere it isn't.
"""
import json, sqlite3

# the measurable conditions that GATE the life-attribute (origin-of-life science)
# each body: scored on real, known conditions. score = how many conditions met.
CONDITIONS = ['liquid_solvent','energy_gradient','organic_chemistry','stable_time','protection']

BODIES = {
 'Earth':   dict(liquid_solvent=1,energy_gradient=1,organic_chemistry=1,stable_time=1,protection=1,
                 note='all conditions met -> life-attribute EXPRESSED (established)'),
 'Mars(past)':dict(liquid_solvent=1,energy_gradient=1,organic_chemistry=1,stable_time=1,protection=0,
                 note='past liquid water confirmed; organics found; lost magnetic shield. PARTIAL -> open question'),
 'Mars(now)':dict(liquid_solvent=0,energy_gradient=1,organic_chemistry=1,stable_time=1,protection=0,
                 note='briny traces only; harsh surface. LOW -> subsurface remains investigated'),
 'Europa':  dict(liquid_solvent=1,energy_gradient=1,organic_chemistry=1,stable_time=1,protection=1,
                 note='subsurface ocean under ice; tidal heating; shielded. HIGH conditions -> prime target'),
 'Enceladus':dict(liquid_solvent=1,energy_gradient=1,organic_chemistry=1,stable_time=1,protection=1,
                 note='plume of water+organics from subsurface ocean. HIGH conditions -> prime target'),
 'Titan':   dict(liquid_solvent=1,energy_gradient=1,organic_chemistry=1,stable_time=1,protection=1,
                 note='liquid methane seas + rich organics (non-water chemistry). HIGH but EXOTIC'),
 'Venus':   dict(liquid_solvent=0,energy_gradient=1,organic_chemistry=0,stable_time=1,protection=1,
                 note='surface hostile; cloud-layer speculation only. LOW'),
 'Moon':    dict(liquid_solvent=0,energy_gradient=0,organic_chemistry=0,stable_time=1,protection=0,
                 note='no solvent/gradient. attribute NOT expressed'),
}

# panspermia: the transfer mechanism (real precursor-level evidence)
PANSPERMIA = {
 'mechanism':'organics/precursors (and possibly hardy microbes) ride asteroids/comets between bodies',
 'evidence_real':['extremophiles survive space exposure','amino acids+organics on meteorites/comets',
                  'confirmed Mars->Earth meteorite transfer (material DOES move between worlds)'],
 'what_it_means':'the SEEDS of the life-attribute can propagate across the ladder. life need not '
                 'originate independently on each body — the attribute can SPREAD where it lands on '
                 'fertile conditions. NO intention; just transfer + conditional expression.',
}

def score(b):
    d=BODIES[b]; return sum(d[c] for c in CONDITIONS)

def run(path='life_attribute.db'):
    con=sqlite3.connect(path);cur=con.cursor()
    cur.execute("DROP TABLE IF EXISTS bodies")
    cur.execute("CREATE TABLE bodies(body TEXT PRIMARY KEY,score INT,conditions TEXT,note TEXT)")
    print("="*76)
    print("LIFE AS AN ATTRIBUTE — conditional expression on planetary bodies")
    print("="*76)
    print(f"Conditions gating the attribute: {', '.join(CONDITIONS)}\n")
    ranked=sorted(BODIES,key=lambda b:-score(b))
    for b in ranked:
        s=score(b); d=BODIES[b]
        met=[c for c in CONDITIONS if d[c]]
        bar='#'*s + '.'*(len(CONDITIONS)-s)
        cur.execute("INSERT INTO bodies VALUES(?,?,?,?)",(b,s,json.dumps(met),d['note']))
        print(f"  {b:12s} [{bar}] {s}/{len(CONDITIONS)}")
        print(f"               {d['note']}")
    con.commit()
    print("\n"+"="*76)
    print("PANSPERMIA — the transfer mechanism (real precursor evidence):")
    print(f"  mechanism: {PANSPERMIA['mechanism']}")
    print("  real evidence:")
    for e in PANSPERMIA['evidence_real']:
        print(f"    - {e}")
    print(f"  meaning: {PANSPERMIA['what_it_means']}")
    print("\n"+"="*76)
    print("READING:")
    print(" * Life is scored here as an ATTRIBUTE rooted in measurable conditions —")
    print("   exactly like eagerness rooted in valence-gap. Where conditions are met,")
    print("   the attribute can express; where not, it can't. No magic category.")
    print(" * Earth: all conditions met (expressed, established). Europa/Enceladus/")
    print("   Titan: high conditions -> prime targets (real NASA/ESA targets). Mars:")
    print("   partial/past -> the live open question. This MATCHES real astrobiology.")
    print(" * Panspermia = the attribute can PROPAGATE across the ladder (seeds ride")
    print("   between bodies). Real at the precursor level (organics DO travel; Mars")
    print("   material DOES reach Earth). Whether whole microbes seed worlds = open.")
    print(" * SEAM HELD (Jeff's own line): life as a FORCE/attribute that expresses")
    print("   where conditions permit — YES. Life intending/directing itself — NO.")
    print("   No aliens, no agency. Just life as something matter DOES under the right")
    print("   conditions, and can spread. The attribute treatment is consistent all")
    print("   the way from valence-eagerness to life-bearing.")
    con.close()

if __name__=='__main__': run()
