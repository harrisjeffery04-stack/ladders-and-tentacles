#!/usr/bin/env python3
"""
CARBON ROOTING ENGINE — END-TO-END BATCH  (carbon_engine.py)
=============================================================
Runs the periodic table through the full pipeline, writes to SQLite.
Designed to run unattended on the droplet; pull results from Pythonista.

DATA LAYOUT (fixed, explicit): symbol -> dict(valence_e, isotope_A, nuclear_spin, [flag])
  valence_e = number of valence (outer s+p) electrons, main group.
  Transition metals flagged 'TM' (octet gap not the right model -> deferred).
"""
import sqlite3, json, sys, time

# symbol: (Z, valence_electrons, common_isotope_A, nuclear_spin_I, flag)
EL = {
 'H':(1,1,1,0.5),   'He':(2,2,4,0.0),  'Li':(3,1,7,1.5),  'Be':(4,2,9,1.5),
 'B':(5,3,11,1.5),  'C':(6,4,12,0.0),  'N':(7,5,14,1.0),  'O':(8,6,16,0.0),
 'F':(9,7,19,0.5),  'Ne':(10,8,20,0.0),'Na':(11,1,23,1.5),'Mg':(12,2,24,0.0),
 'Al':(13,3,27,2.5),'Si':(14,4,28,0.0),'P':(15,5,31,0.5), 'S':(16,6,32,0.0),
 'Cl':(17,7,35,1.5),'Ar':(18,8,40,0.0),'K':(19,1,39,1.5), 'Ca':(20,2,40,0.0),
 'Sc':(21,2,45,3.5,'TM'),'Ti':(22,2,48,0.0,'TM'),'V':(23,2,51,3.5,'TM'),
 'Cr':(24,1,52,0.0,'TM'),'Mn':(25,2,55,2.5,'TM'),'Fe':(26,2,56,0.0,'TM'),
 'Co':(27,2,59,3.5,'TM'),'Ni':(28,2,58,0.0,'TM'),'Cu':(29,1,63,1.5,'TM'),
 'Zn':(30,2,64,0.0,'TM'),'Ga':(31,3,69,1.5),'Ge':(32,4,74,0.0),'As':(33,5,75,1.5),
 'Se':(34,6,80,0.0),'Br':(35,7,79,1.5),'Kr':(36,8,84,0.0),'Rb':(37,1,85,2.5),
 'Sr':(38,2,88,0.0),'Ag':(47,1,107,0.5,'TM'),'Cd':(48,2,114,0.0,'TM'),
 'I':(53,7,127,2.5),'Xe':(54,8,132,0.0),'Cs':(55,1,133,3.5),'Ba':(56,2,138,0.0),
 'Pt':(78,2,195,0.5,'TM'),'Au':(79,1,197,1.5,'TM'),'Hg':(80,2,202,0.0,'TM'),
 'Pb':(82,4,208,0.0),'U':(92,6,238,0.0,'AC'),
}
EN = {'H':2.20,'Li':0.98,'Be':1.57,'B':2.04,'C':2.55,'N':3.04,'O':3.44,'F':3.98,
 'Na':0.93,'Mg':1.31,'Al':1.61,'Si':1.90,'P':2.19,'S':2.58,'Cl':3.16,'K':0.82,
 'Ca':1.00,'Fe':1.83,'Cu':1.90,'Zn':1.65,'Br':2.96,'Ag':1.93,'I':2.66,'Au':2.54,
 'Pt':2.28,'Pb':2.33,'U':1.38}

def analyze(sym):
    Z,val,A,spin = EL[sym][:4]
    flag = EL[sym][4] if len(EL[sym])>4 else None
    target = 2 if Z<=2 else 8
    # gap = electrons needed to reach full shell (main group only)
    gap = None if flag in ('TM','AC') else max(0, target-val)
    en = EN.get(sym)
    cap = None if gap is None else min(gap, val)   # bonds it can form to satiate

    if gap is None:    theme="d/f-shell element: octet gap N/A (deferred)"; eager=None
    elif gap==0:       theme="sated — still point; theme does not run"; eager=0
    else:              theme=f"seeks to close gap {gap}; can satiate {cap} way(s)"; eager=gap

    spin_couples = spin>0
    coupling={'nuclear_spin_I':spin,'spin_couples':spin_couples,
              'dipole_light':True,'angular_momentum_spin_OAM':True,
              'note':('spin-active isotope: nuclear spin addressable' if spin_couples
                      else 'spin-SILENT isotope: use spin-active isotope OR electron-spin OR OAM')}
    attrs={}
    if en is not None and gap not in (0,None):
        attrs['eagerness']={'holds':en>=1.5 and gap>0,'anchor':'electroneg+gap','extent':gap}
    if val<=2 and gap not in (None,0):
        attrs['particularity']={'holds':True,'anchor':'few valence e- -> specific bonding'}
    if gap==0:
        attrs['stillness']={'holds':True,'anchor':'full shell -> inert'}
    return dict(Z=Z,symbol=sym,valence=val,target=target,gap=gap,electronegativity=en,
                nuclear_spin=spin,flag=flag,running_theme=theme,eagerness_extent=eager,
                bond_capacity=cap,coupling=coupling,attributes=attrs)

def build_db(path='carbon_engine.db'):
    con=sqlite3.connect(path);cur=con.cursor()
    cur.execute("DROP TABLE IF EXISTS elements")
    cur.execute("""CREATE TABLE elements(Z INT PRIMARY KEY,symbol TEXT,valence INT,gap INT,
        electronegativity REAL,nuclear_spin REAL,spin_couples INT,eagerness_extent INT,
        bond_capacity INT,running_theme TEXT,coupling_json TEXT,attributes_json TEXT,flag TEXT)""")
    t0=time.time();n=0
    for sym in EL:
        r=analyze(sym)
        cur.execute("INSERT INTO elements VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (r['Z'],r['symbol'],r['valence'],r['gap'],r['electronegativity'],r['nuclear_spin'],
             1 if r['coupling']['spin_couples'] else 0,r['eagerness_extent'],r['bond_capacity'],
             r['running_theme'],json.dumps(r['coupling']),json.dumps(r['attributes']),r['flag']))
        n+=1
    con.commit();print(f"[engine] wrote {n} elements to {path} in {time.time()-t0:.3f}s");con.close()

def summary(path='carbon_engine.db'):
    con=sqlite3.connect(path);cur=con.cursor()
    print("="*70);print("CARBON ENGINE — SUMMARY");print("="*70)
    cur.execute("SELECT symbol,gap FROM elements WHERE gap IS NOT NULL AND gap>0 ORDER BY gap DESC,Z LIMIT 8")
    print("Most eager (largest gap):",", ".join(f"{s}({g})" for s,g in cur.fetchall()))
    cur.execute("SELECT symbol FROM elements WHERE gap=0")
    print("Still points (gap 0, inert/noble):",", ".join(s for (s,) in cur.fetchall()))
    cur.execute("SELECT symbol FROM elements WHERE spin_couples=1")
    sc=[s for (s,) in cur.fetchall()]
    print(f"\nSpin-couplable (NMR-active isotope): {len(sc)}:",", ".join(sc))
    cur.execute("SELECT symbol FROM elements WHERE spin_couples=0 AND flag IS NULL")
    print("Spin-SILENT main-group (need isotope/electron-spin/OAM):",", ".join(s for (s,) in cur.fetchall()))
    cur.execute("SELECT symbol,bond_capacity FROM elements WHERE bond_capacity IS NOT NULL ORDER BY bond_capacity DESC,Z LIMIT 5")
    print("\nMost bonding capacity (builder rank):",", ".join(f"{s}({c})" for s,c in cur.fetchall()))
    con.close()

if __name__=='__main__':
    if '--summary' in sys.argv: summary()
    else: build_db(); summary()
