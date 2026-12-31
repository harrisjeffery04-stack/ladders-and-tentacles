#!/usr/bin/env python3
"""
OSMOSIS LADDER — above the wall: cell -> tissue -> organism-as-city
===================================================================
Climbs PAST the inanimate/animate wall into the levels where life is already
established and ORGANIZES ITSELF into a society of agents. The Osmosis Jones
register: every cell a citizen with a real JOB. Here disciplined
anthropomorphism is nearly LITERAL — cells genuinely have functions, signals,
defense, transport, waste removal. A real division of labor.

Same discipline: the JOB is the real biological function (the anchor). The
CITIZEN narrative is the authored layer. Seam stays visible: cells do not
'want' in the felt sense — they enact their function mechanically. The city
is the topological view of the organism (whole seen at once, not one-cell FPS).
"""
import json, sqlite3, time

# cell-type: (real_function[ANCHOR], city_role[NARRATIVE], signal_template[RBTT])
# the signal_template = what this agent must be able to 'say' to do its job.
CITIZENS = {
 'neuron':       ('transmit electrochemical signals',        'the messenger / phone line',
                  ['action potential','neurotransmitter release','synaptic address']),
 'white_blood_cell':('detect+destroy pathogens',             'the cop (Osmosis Jones himself)',
                  ['antigen recognition','chemotaxis','cytokine call-for-backup']),
 'red_blood_cell':('carry O2 / CO2',                          'the delivery truck',
                  ['hemoglobin bind/release','pressure-driven transport']),
 'muscle_cell': ('contract -> force/motion',                  'the laborer / engine',
                  ['calcium trigger','actin-myosin stroke']),
 'epithelial':  ('barrier + selective transport',             'the wall / customs gate',
                  ['tight-junction seal','selective channel permits']),
 'hepatocyte':  ('detoxify + metabolize (liver)',             'the waste-treatment plant',
                  ['enzyme conjugation','metabolic conversion']),
 'beta_cell':   ('sense glucose, secrete insulin',            'the dispatcher / thermostat',
                  ['glucose sensing','hormone broadcast']),
 'fibroblast':  ('build structural matrix (collagen)',        'the construction crew',
                  ['matrix secretion','wound-site migration']),
 'stem_cell':   ('differentiate into needed type',            'the apprentice / blank hire',
                  ['signal-reading','fate commitment']),
}

# the transitions ABOVE the wall
ABOVE_WALL = [
 dict(level=6,name='single cell',template=['genome','metabolism','membrane'],
      capacity='autonomous living unit',transition='(the wall, crossed)'),
 dict(level=7,name='specialized cell (citizen)',
      template=['differentiation','a JOB','signal I/O'],
      capacity='division of labor — each cell a role',
      transition='single-cell template insufficient: cells SPECIALIZE, take jobs'),
 dict(level=8,name='tissue (neighborhood)',
      template=['many same-type cells','shared function','local coordination'],
      capacity='organ-scale function from repeated agents',
      transition='single citizen insufficient: must COORDINATE many of a kind'),
 dict(level=9,name='organ (city district)',
      template=['multiple tissues','integrated sub-function','blood/nerve supply'],
      capacity='a complete bodily service (pump, filter, compute)',
      transition='one tissue insufficient: must INTEGRATE tissue types'),
 dict(level=10,name='organism (THE CITY)',
      template=['all organs','circulatory+nervous integration','homeostasis whole'],
      capacity='a unified living individual — the body-as-city (Osmosis Jones)',
      transition='one organ insufficient: must INTEGRATE all into one regulated whole'),
]

def run(path='osmosis_ladder.db'):
    con=sqlite3.connect(path);cur=con.cursor()
    cur.execute("DROP TABLE IF EXISTS citizens")
    cur.execute("DROP TABLE IF EXISTS levels_above")
    cur.execute("CREATE TABLE citizens(cell TEXT PRIMARY KEY,function TEXT,city_role TEXT,signal_template TEXT)")
    cur.execute("CREATE TABLE levels_above(level INT PRIMARY KEY,name TEXT,template TEXT,capacity TEXT,transition TEXT)")

    print("="*72)
    print("OSMOSIS LADDER — above the wall: the organism as a city of agents")
    print("="*72)
    print("\nTHE CITIZENS (each cell = real job [anchor] + city role [narrative]):")
    for cell,(fn,role,sig) in CITIZENS.items():
        cur.execute("INSERT INTO citizens VALUES(?,?,?,?)",(cell,fn,role,json.dumps(sig)))
        print(f"\n  {cell.upper()}")
        print(f"    JOB (anchor)     : {fn}")
        print(f"    CITY ROLE (story): {role}")
        print(f"    SIGNAL TEMPLATE  : must be able to -> {', '.join(sig)}")

    print("\n"+"="*72)
    print("THE CLIMB ABOVE THE WALL (cell -> THE CITY):")
    for L in ABOVE_WALL:
        cur.execute("INSERT INTO levels_above VALUES(?,?,?,?,?)",
            (L['level'],L['name'],json.dumps(L['template']),L['capacity'],L['transition']))
        print(f"\n  L{L['level']} — {L['name']}")
        print(f"     template: {', '.join(L['template'])}")
        print(f"     >>> {L['transition']}")
        print(f"     capacity: {L['capacity']}")
    con.commit()

    print("\n"+"="*72)
    print("READING:")
    print(" * Above the wall, the SAME transition-logic continues: each level's")
    print("   template becomes insufficient and must integrate the prior agents")
    print("   into a higher-order whole. cell->tissue->organ->ORGANISM(city).")
    print(" * Here anthropomorphism is nearly LITERAL: cells really do have jobs,")
    print("   signals, defense, transport. The Osmosis Jones city is barely a")
    print("   stretch — it maps real division-of-labor with little distortion.")
    print(" * SEAM still held: the JOB is the real function (anchor). The CITIZEN")
    print("   is the authored story. Cells enact their roles MECHANICALLY — they")
    print("   do not feel the job, they perform it. Signal-template = RBTT: what")
    print("   each agent must be able to 'say' to do its job. That's the city's")
    print("   language, grounded in real signaling.")
    print(" * THE CITY = the topological view of the organism: whole seen at once,")
    print("   every agent's role legible. Not one-cell FPS. Exactly the flip Jeff")
    print("   has been building toward — the whole in the dot, the body in the cell.")
    con.close()

if __name__=='__main__': run()
