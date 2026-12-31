#!/usr/bin/env python3
"""
SCALING LADDER — RBTT TEMPLATING ACROSS ORDERS OF ORGANIZATION
===============================================================
Climbs the organization ladder from quantum to (toward) living. At each level
defines the TEMPLATE (what must be present for that level to 'say what it can
say'). A MAGNITUDE TRANSITION is detected where the previous template becomes
INSUFFICIENT and a new template with new attributes is required. Those
discontinuities are the walls between orders — including inanimate->animate.

This is honest scaffolding: each level's template and the KNOWN transition
markers are real (established emergence science). The tool MAPS where templates
break; it does not claim to derive life. The inanimate->animate wall is marked
as the OPEN scientific question it actually is (abiogenesis), not 'solved'.
"""
import json, time

# Each level: name, scale, template (what must be present), the attributes that
# live here, and the TRANSITION MARKER that breaks the previous template.
LADDER = [
 dict(level=0, name='quantum field',        scale='<1e-15 m',
      template=['quantized excitations','conserved quantum numbers'],
      attrs=['spin','charge','mass'],
      breaks_prev=None,
      new_capacity='existence of stable particles'),
 dict(level=1, name='atom',                 scale='~1e-10 m',
      template=['nucleus (Z)','electron shells','valence gap'],
      attrs=['eagerness(gap)','identity(Z)','coupling(spin/dipole)'],
      breaks_prev='particles bind into stable identity-bearing units',
      new_capacity='chemical identity'),
 dict(level=2, name='molecule',             scale='~1e-9 m',
      template=['bonds','geometry','shared electrons'],
      attrs=['reactivity(pi/saturation)','polarity','stability'],
      breaks_prev='atomic valence-template insufficient: must add BONDS+GEOMETRY',
      new_capacity='structure, reactivity, information in arrangement'),
 dict(level=3, name='macromolecule/polymer',scale='~1e-8..1e-6 m',
      template=['repeating units','sequence','folding'],
      attrs=['sequence-information','conformation','catalytic-shape'],
      breaks_prev='molecular template insufficient: must add SEQUENCE (order matters)',
      new_capacity='stored information, specific catalysis (enzymes)'),
 dict(level=4, name='self-organizing system',scale='~1e-7..1e-5 m',
      template=['compartment(membrane)','energy gradient','cycles'],
      attrs=['boundary(self/not-self)','metabolism-protocycle','autocatalysis'],
      breaks_prev='polymer template insufficient: must add a BOUNDARY + ENERGY FLOW',
      new_capacity='maintained disequilibrium, self/environment distinction'),
 dict(level=5, name='**INANIMATE/ANIMATE WALL**', scale='~1e-6 m',
      template=['self-maintenance','self-replication','heredity+variation'],
      attrs=['homeostasis','reproduction','evolvability'],
      breaks_prev='self-organizing template insufficient: must add REPLICATION WITH '
                  'HEREDITY. This is the abiogenesis threshold — the OPEN question.',
      new_capacity='LIFE: a system that maintains, copies, and evolves itself'),
 dict(level=6, name='single cell (established life)', scale='~1e-6..1e-5 m',
      template=['genome','metabolism','membrane','replication machinery'],
      attrs=['autopoiesis','inheritance','adaptation'],
      breaks_prev='the wall is CROSSED: all life-template elements co-present+integrated',
      new_capacity='autonomous living organism'),
]

def run(path='scaling_ladder.db'):
    import sqlite3
    con=sqlite3.connect(path);cur=con.cursor()
    cur.execute("DROP TABLE IF EXISTS levels")
    cur.execute("""CREATE TABLE levels(level INT PRIMARY KEY,name TEXT,scale TEXT,
        template TEXT,attrs TEXT,breaks_prev TEXT,new_capacity TEXT,is_transition INT)""")
    print("="*72)
    print("SCALING LADDER — RBTT TEMPLATING ACROSS ORDERS OF ORGANIZATION")
    print("="*72)
    for L in LADDER:
        is_t = 1 if L['breaks_prev'] else 0
        cur.execute("INSERT INTO levels VALUES(?,?,?,?,?,?,?,?)",
            (L['level'],L['name'],L['scale'],json.dumps(L['template']),
             json.dumps(L['attrs']),L['breaks_prev'] or '',L['new_capacity'],is_t))
        print(f"\nLEVEL {L['level']} — {L['name']}   [{L['scale']}]")
        print(f"  template (what must be present): {', '.join(L['template'])}")
        print(f"  attributes that live here:       {', '.join(L['attrs'])}")
        if L['breaks_prev']:
            print(f"  >>> MAGNITUDE TRANSITION: {L['breaks_prev']}")
        print(f"  new capacity gained: {L['new_capacity']}")
    con.commit()
    print("\n"+"="*72)
    print("THE TRANSITIONS (where one template breaks into the next order):")
    cur.execute("SELECT level,name,breaks_prev FROM levels WHERE is_transition=1")
    for lvl,name,bp in cur.fetchall():
        print(f"  L{lvl} {name}: {bp}")
    print("="*72)
    print("READING:")
    print(" * Each transition = the prior template becoming INSUFFICIENT, forcing")
    print("   a new template with new attributes. THAT discontinuity is the wall.")
    print(" * The big wall (L5, inanimate->animate) is marked as the OPEN question")
    print("   it scientifically is (abiogenesis): the template requires REPLICATION")
    print("   WITH HEREDITY+VARIATION on top of self-organization. Science has the")
    print("   pieces (membranes, autocatalysis, RNA-world) but not the full crossing.")
    print(" * HONEST: this ladder MAPS the templates and marks the walls. It does")
    print("   NOT derive life. The value is the MAP: where attributes must")
    print("   reorganize = where a new order begins. That's the scaling instrument.")
    con.close()

if __name__=='__main__': run()
