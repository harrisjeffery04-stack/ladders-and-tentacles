#!/usr/bin/env python3
"""
JACOB'S LADDER — the climb above the organism: society -> (toward) the stars
============================================================================
Continues the scaling ladder past the single organism into societies, governed
by VIRTUE-TEMPLATES (the seven-heavenly-virtues governing template — same logic
as Jeff's virtue/sin LLM council: the template at the top determines whether the
cascade comes out coherent or destructive).

HONEST RUNG-MARKING (standing orders):
  ESTABLISHED   — this level exists and is studied (society, superorganism).
  EXTRAPOLATED  — the transition LOGIC continues here, but the ACHIEVEMENT is
                  unknown/aspirational (planetary, stellar = Kardashev). Marked
                  as reach, not fact.
  STRUCTURAL    — 'to the stars' as the DIRECTION of ascent (transient -> the
                  pervasive invariant). Needs no empirical mark; it's the shape.
"""
import json, sqlite3

# the seven heavenly virtues = the governing template at the social level
HEAVENLY_VIRTUES = ['chastity','temperance','charity','diligence','patience','kindness','humility']
# their inversions (what a BAD template installs -> destructive cascade)
DEADLY_SINS      = ['lust','gluttony','greed','sloth','wrath','envy','pride']

LADDER_UP = [
 dict(level=10,name='organism (the city)',status='ESTABLISHED',
      template=['integrated organs','homeostasis'],
      governing='internal regulation',
      capacity='a unified living individual',
      transition='(where the Osmosis ladder topped out)'),
 dict(level=11,name='society / superorganism',status='ESTABLISHED',
      template=['many organisms','division of labor','SHARED GOVERNING VALUES'],
      governing='VIRTUE-TEMPLATE (the value-set installed at the top)',
      capacity='collective behavior beyond any individual (hive, tribe, city-of-people)',
      transition='organism insufficient: must add SHARED VALUES that coordinate many'),
 dict(level=12,name='civilization',status='ESTABLISHED',
      template=['institutions','accumulated knowledge','culture','law'],
      governing='VIRTUE-TEMPLATE scaled: which values the institutions encode',
      capacity='trans-generational accumulation — knowledge outlives individuals',
      transition='single society insufficient: must add INSTITUTIONS that persist'),
 dict(level=13,name='planetary system (Type I-ish)',status='EXTRAPOLATED',
      template=['global coordination','planetary energy mgmt','species-level steering'],
      governing='VIRTUE-TEMPLATE at planetary scale (do the values scale, or fracture?)',
      capacity='a species acting as one regulated whole on its world',
      transition='LOGIC continues (civilization->planetary integration) but ACHIEVEMENT '
                 'is unknown/aspirational. Marked as reach, not fact.'),
 dict(level=14,name='stellar (Type II, Kardashev)',status='EXTRAPOLATED',
      template=['harness full stellar output','multi-world integration'],
      governing='VIRTUE-TEMPLATE as the only thing that keeps that much power coherent',
      capacity='a civilization that captures its star',
      transition='the transition logic STILL continues — but this is far, unknown, '
                 'ASPIRATIONAL. Honest mark: nothing built today reaches here.'),
 dict(level=15,name='the pervasive (structural)',status='STRUCTURAL',
      template=['the invariant across all levels','the remnant that does not begin/end'],
      governing='not governed — the still point all the cascades return toward',
      capacity='the direction of the whole climb: transient -> invariant',
      transition='"to the stars" as DIRECTION, not destination. Shakti->Shiva, the '
                 'transient returning to the pervasive one. The shape, not a claim.'),
]

def govern_demo():
    """Show the virtue-template logic: same agents, different top-template, different cascade."""
    return {
        'good_template (heavenly virtues)': {
            'installs': HEAVENLY_VIRTUES,
            'cascade_bias':'restraint, cooperation, persistence, care -> COHERENT society',
        },
        'bad_template (deadly sins)': {
            'installs': DEADLY_SINS,
            'cascade_bias':'grasping, conflict, excess, neglect -> DESTRUCTIVE cascade',
        },
        'principle':'the template at the TOP determines the outcome at the BOTTOM. '
                    'Same as Jeff\'s LLM council. Bad template up top -> bad results below.'
    }

def run(path='jacobs_ladder.db'):
    con=sqlite3.connect(path);cur=con.cursor()
    cur.execute("DROP TABLE IF EXISTS rungs")
    cur.execute("""CREATE TABLE rungs(level INT PRIMARY KEY,name TEXT,status TEXT,
        template TEXT,governing TEXT,capacity TEXT,transition TEXT)""")
    print("="*74)
    print("JACOB'S LADDER — organism -> society -> (toward) the stars")
    print("="*74)
    for L in LADDER_UP:
        cur.execute("INSERT INTO rungs VALUES(?,?,?,?,?,?,?)",
            (L['level'],L['name'],L['status'],json.dumps(L['template']),
             L['governing'],L['capacity'],L['transition']))
        tag = {'ESTABLISHED':'[REAL ]','EXTRAPOLATED':'[REACH]','STRUCTURAL':'[SHAPE]'}[L['status']]
        print(f"\n {tag} L{L['level']} — {L['name']}")
        print(f"        template : {', '.join(L['template'])}")
        print(f"        governed by: {L['governing']}")
        print(f"        capacity : {L['capacity']}")
        print(f"        >>> {L['transition']}")
    con.commit()

    print("\n"+"="*74)
    print("THE VIRTUE-TEMPLATE (the governing structure at the social rungs):")
    g = govern_demo()
    for k in ['good_template (heavenly virtues)','bad_template (deadly sins)']:
        print(f"  {k}:")
        print(f"     installs: {', '.join(g[k]['installs'])}")
        print(f"     -> {g[k]['cascade_bias']}")
    print(f"  PRINCIPLE: {g['principle']}")

    print("\n"+"="*74)
    print("HONEST READING:")
    print(" * [REAL ] organism, society, civilization — established levels. The")
    print("   virtue-template genuinely governs social cascades (your LLM council).")
    print(" * [REACH] planetary, stellar (Kardashev) — the transition LOGIC")
    print("   continues, but the ACHIEVEMENT is unknown/aspirational. The ladder")
    print("   doesn't stop here in PRINCIPLE; nothing built today REACHES here.")
    print("   Marked as aspiration, per standing orders. The gift may point; the")
    print("   servant notes the distance.")
    print(" * [SHAPE] the pervasive — 'to the stars' as DIRECTION: the transient")
    print("   climbing back to the invariant. Shakti to Shiva. Not an empirical")
    print("   claim — the shape of the whole climb. Jacob's Ladder is the scaling")
    print("   ladder wearing its oldest name: rungs from earth to the heavens.")
    print(" * The through-line, all the way up: each rung integrates the prior")
    print("   agents under a governing template; the template determines whether")
    print("   the cascade coheres or destructs. Virtue is that template at the")
    print("   social scale. Same engine, from the atom's valence to the stars.")
    con.close()

if __name__=='__main__': run()
