# VERIFY — Ladders & Tentacles repository

Verified Wednesday, Dec 30, 2026 (CST), on CPU only.

## How it was verified

1. A fresh copy of this repository was made in a separate folder, and a new virtual environment was created there:
   ```bash
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   ```
   Installed: Python 3.13.5, numpy 2.6.0, scipy 1.18.1.
2. Every engine was run from the repository root with `.venv/bin/python src/<engine>.py`, in its own temporary working folder.
3. `.venv/bin/python tools/verify.py` was run in that fresh copy.

## Result

`tools/verify.py`: **28 match, 0 differ or failed, 28 engines checked** (exit code 0).

All 28 engines exited with code 0 and printed nothing to stderr.

Each engine's output was also compared directly with the output captured when its reel was produced (the reel folders' saved stdout, or the full stdout printed in the reel script), and with the saved `.out` files from the original tentacle runs where those exist.

| Reel | Command | Expected (reel record) | Got | Result |
|---|---|---|---|---|
| 01, 03 | `python src/carbon_core.py` | Reel 01 and 03 stdout: "CARBON ROOTING ENGINE — core online.", rooted attributes eagerness, particularity; H/C/O/N hold True | identical, 10 lines | MATCH |
| 01, 03 | `python src/carbon_core_verified_morse.py` | reduced_mass_amu 0.9299552961056917, well_depth_cm 38000.0, harmonic_we_cm 2900.0, n_bound 22, ladder and gaps as printed | identical, 7 lines | MATCH |
| 03 | `python src/ch_bond_baseline.py` | 0.9300 amu, 38000 cm⁻¹, 2900 cm⁻¹, 22 bound states; v=0 1436.2; gaps 2789.3 down to 1910.1 | identical, 24 lines | MATCH |
| 04 | `python src/tentacle_decay.py` | 2900 cm⁻¹ invariant; 2789.3 cm⁻¹ emission; A 6.806e+01; lifetime 14.693 ms | identical, 32 lines; also identical to `runs/tentacle_decay.out` | MATCH |
| 04 | `python src/tentacle2_radiative_decay.py` | gap 2789.3 cm-1, nu 8.3622e+13 Hz; dipole sweep table | identical; also identical to `runs/tentacle2_radiative_decay.out` | MATCH |
| 05 | `python src/scaling_ladder.py` | 7 levels L0–L6, transitions, reading | identical, 64 lines; `scaling_ladder.db` has 7 rows in `levels` | MATCH |
| 06 | `python src/tentacle_methane.py` | 2900 / 2789 cm⁻¹; 109.5 deg; 2917 / 3019 cm⁻¹; three HELD rows | identical, 33 lines; also identical to `runs/tentacle_methane.out` | MATCH |
| 07 | `python src/tentacle_runningtheme.py` | per-element gaps, SOURCE CHECK: PASSED, ranking with C at gap 4 | identical, 61 lines; also identical to `runs/tentacle_runningtheme.out` | MATCH |
| 07 | `python src/carbon_engine.py` | "wrote 49 elements to carbon_engine.db in 0.001s"; builder rank C(4), Si(4), Ge(4), Pb(4), B(3) | identical except the timing value, which varies (see below); 49 rows in `elements` | MATCH (timing only) |
| 08 | `python src/tentacle5_remnant_ladder.py` | 12C nmr_couples False, 13C True; PASS line | identical, 38 lines | MATCH |
| 09 | `python src/tentacle_ethylene.py` | 3 sigma, 1 pi; 117.0 / 121.0 deg; three HELD; "HELD both ways" | identical, 32 lines; also identical to `runs/tentacle_ethylene.out` | MATCH |
| 10 | `python src/carbon_climb_engine.py` | "[climb] ran 12 compounds in 0.000s: 10 HELD, 2 BROKE" | "[climb] ran 12 compounds in 0.001s: 10 HELD, 2 BROKE"; all other lines identical; 12 rows in `climbs` | MATCH except timing (see below) |
| 11 | `python src/osmosis_ladder.py` | full stdout in the reel script, 95 lines | identical; `osmosis_ladder.db`: citizens 9, levels_above 5 | MATCH |
| 12 | `python src/jacobs_ladder.py` | full stdout in the reel script | identical; `jacobs_ladder.db`: rungs 6 | MATCH |
| 12 | `python src/governance_ladder.py` | full stdout in the reel script | identical | MATCH |
| 13 | `python src/cosmic_ladder.py` | reel's saved stdout | identical; `cosmic_ladder.db`: cosmic 10 | MATCH |
| 13 | `python src/stellar_blackhole_ladder.py` | reel's saved stdout | identical; `stellar_bh.db`: endpoints 3, theories 3 | MATCH |
| 14 | `python src/tentacle_chaos_coupling.py` | K 0.0 → 0.00, 0.5 → 0.02, 1.0 → 0.98, ≥2.0 → 1.00; crossover K >= 1.0 | identical; also identical to `runs/tentacle_chaos_coupling.out` | MATCH |
| 14 | `python src/tentacle7_chaos_capture.py` | capture table, "COMPUTED, not chosen", PASS | identical; also identical to `runs/tentacle7_chaos_capture.out` | MATCH |
| 15 | `python src/sacrifice_pattern.py` | reel's saved stdout | identical | MATCH |
| 16 | `python src/death_engine.py` | full stdout in the reel script | identical | MATCH |
| 17 | `python src/evolution_ladder.py` | reel's saved stdout | identical | MATCH |
| 17 | `python src/nadi_ladder.py` | reel's saved stdout | identical | MATCH |
| 17 | `python src/acu_reflex_ladder.py` | reel's saved stdout | identical | MATCH |
| 18 | `python src/verifiability_gate.py` | reel's saved output | identical | MATCH |
| 18 | `python src/universal_probe.py` | reel's saved output: fake reply FAIL, real reply PASS | identical | MATCH |
| 18 | `python src/rung35_audition.py` | reel's saved output: Grok #14 FAIL (B1), reference sweep PASS | identical | MATCH |
| 20 | `python src/life_as_attribute.py` | full stdout in the reel script: Earth 5/5 ... Moon 1/5 | identical, 47 lines; `life_attribute.db`: bodies 8 | MATCH |
| 02 | none | Reel 02 shows Module 1 text, no engine | — | no code to run |
| 19 | none | Reel 19 shows Module 8 and Module 2 text, no engine | — | no code to run |

## The one difference found

`carbon_climb_engine.py` (Reel 10) and `carbon_engine.py` (Reel 07) print how long the run took. Reel 10's saved output says `in 0.000s`; this run printed `in 0.001s`. Repeated runs printed 0.000s, 0.001s and 0.002s. This is wall-clock timing, not a computed result: the counts (12 compounds, 10 HELD, 2 BROKE; 49 elements) and every other line matched exactly. `tools/verify.py` ignores only these two timing lines and compares everything else exactly. Nothing was tuned.

## Source integrity

Every script in `src/` is byte-identical (same SHA-256) to the original file it came from. Only file names were changed, to remove spaces and " 2" suffixes; the README has the name table. `src/core/carbon_core.py` is a second copy of `src/carbon_core.py`, needed because `tentacle2_radiative_decay.py` imports the core from `../core`.
