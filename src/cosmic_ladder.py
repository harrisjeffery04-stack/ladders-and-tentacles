#!/usr/bin/env python3
"""
COSMIC LADDER — the NATURAL organization of matter, atom -> cosmic web
=====================================================================
Correction to prior marking: planets, stars, galaxies are ESTABLISHED, data-rich
rungs of the NATURAL matter-organization ladder — NOT aspirational. Only a
CIVILIZATION harnessing them (Kardashev) is the reach. The bodies themselves are
as real as atoms.

Same engine: each level integrates the prior agents under a GOVERNING TEMPLATE.
At small scales the template is valence/bonding (electromagnetic). At large
scales the integrating template is GRAVITY + NUCLEAR PHYSICS. Same structural
role: the template that determines whether matter coheres into the next order.
"""
import json, sqlite3

# established natural rungs with the governing physics + real composition/data
LADDER = [
 dict(level=2,name='molecule',scale='1e-9 m',status='ESTABLISHED',
      governing_template='covalent bonding (EM)',
      composition='atoms sharing electrons',
      data='spectroscopy, bond energies'),
 dict(level=6,name='condensed matter / mineral grain',scale='1e-6..1e-3 m',status='ESTABLISHED',
      governing_template='lattice bonding, crystallization (EM)',
      composition='ordered atomic lattices',
      data='crystallography, phase diagrams'),
 dict(level=7,name='planetesimal / asteroid',scale='1e3..1e6 m',status='ESTABLISHED',
      governing_template='GRAVITY begins to dominate over material strength',
      composition='rock/metal/ice aggregates',
      data='meteorite composition, density, spectra'),
 dict(level=8,name='planet',scale='1e6..1e8 m',status='ESTABLISHED',
      governing_template='GRAVITY -> hydrostatic equilibrium (rounds the body)',
      composition='differentiated: core / mantle / crust / atmosphere',
      data='mass, radius, density, atmospheric+surface spectra, seismology'),
 dict(level=9,name='star',scale='1e8..1e12 m',status='ESTABLISHED',
      governing_template='GRAVITY vs NUCLEAR FUSION pressure (hydrostatic balance)',
      composition='H/He plasma, fusion core -> radiative -> convective -> photosphere',
      data='HR diagram, spectral class OBAFGKM, luminosity, mass-luminosity relation'),
 dict(level=10,name='stellar system',scale='1e12..1e16 m',status='ESTABLISHED',
      governing_template='GRAVITY: orbital mechanics (Kepler/Newton)',
      composition='star(s) + planets + belts + Oort-type cloud',
      data='orbital elements, exoplanet catalogs, resonances'),
 dict(level=11,name='galaxy',scale='1e18..1e21 m',status='ESTABLISHED',
      governing_template='GRAVITY at scale + dark matter halo',
      composition='1e8..1e12 stars + gas + dust + central black hole + DM halo',
      data='rotation curves, morphology (Hubble sequence), stellar populations'),
 dict(level=12,name='galaxy cluster',scale='1e22..1e23 m',status='ESTABLISHED',
      governing_template='GRAVITY: bound clusters, intracluster medium',
      composition='100s-1000s of galaxies + hot intracluster gas + DM',
      data='X-ray gas, gravitational lensing, velocity dispersion'),
 dict(level=13,name='cosmic web',scale='>1e24 m',status='ESTABLISHED',
      governing_template='GRAVITY vs cosmic expansion (filaments + voids)',
      composition='clusters strung on filaments around vast voids',
      data='galaxy redshift surveys, the large-scale structure / CMB seeds'),
 # the ONE reach, clearly separated:
 dict(level='K',name='[Kardashev: civilization harnessing these]',scale='varies',status='REACH',
      governing_template='VALUES/coordination (the civilization, not the body)',
      composition='a civilization controlling planetary/stellar energy',
      data='ASPIRATIONAL — the bodies are real; a civilization harnessing them is unproven'),
]

def run(path='cosmic_ladder.db'):
    con=sqlite3.connect(path);cur=con.cursor()
    cur.execute("DROP TABLE IF EXISTS cosmic")
    cur.execute("""CREATE TABLE cosmic(level TEXT PRIMARY KEY,name TEXT,scale TEXT,status TEXT,
        governing_template TEXT,composition TEXT,data TEXT)""")
    print("="*76)
    print("COSMIC LADDER — natural organization of matter (atom -> cosmic web)")
    print("="*76)
    for L in LADDER:
        cur.execute("INSERT INTO cosmic VALUES(?,?,?,?,?,?,?)",
            (str(L['level']),L['name'],L['scale'],L['status'],
             L['governing_template'],L['composition'],L['data']))
        tag = '[REAL ]' if L['status']=='ESTABLISHED' else '[REACH]'
        print(f"\n {tag} L{L['level']} — {L['name']}   [{L['scale']}]")
        print(f"        governing template: {L['governing_template']}")
        print(f"        composition       : {L['composition']}")
        print(f"        data we have      : {L['data']}")
    con.commit()
    print("\n"+"="*76)
    print("THE GOVERNING-TEMPLATE HANDOFF (the real structural finding):")
    print(" * SMALL scales: the integrating template is ELECTROMAGNETIC")
    print("   (valence, bonding, lattices). Charge-based.")
    print(" * A TRANSITION REGION (planetesimal): GRAVITY overtakes material")
    print("   strength as the dominant integrating force. The template HANDS OFF.")
    print(" * LARGE scales: the integrating template is GRAVITY (+ nuclear fusion")
    print("   providing the counter-pressure in stars). Mass-based.")
    print(" * SAME STRUCTURAL ROLE throughout: a governing template decides whether")
    print("   matter coheres into the next order. Only the FORCE changes hands")
    print("   (EM -> gravity) at the scale where mass outweighs charge effects.")
    print("   Eagerness(valence) and gravity are the SAME ROLE at different scales.")
    print("\n * HONEST: every rung here EXCEPT Kardashev is ESTABLISHED, data-rich")
    print("   science. Jeff was right — these scale cleanly with real data. The")
    print("   ONLY reach is a CIVILIZATION harnessing them, not the bodies themselves.")
    print("   Prior marking corrected: the star is real; the Dyson sphere is the reach.")
    con.close()

if __name__=='__main__': run()
