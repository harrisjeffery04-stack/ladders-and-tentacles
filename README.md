# Ladders & Tentacles — the code behind the reels

**You saw a reel. Here's the code behind it.**

The *Ladders & Tentacles* series (Part 1 of 20 through Part 20 of 20, on Geppetto Works) keeps saying "run it." This repository is where that leads. Every engine the reels run is here, unchanged, with the exact command and the output it printed when the reel was made. Run it yourself and compare.

## The ladder method, in short

Start with a fact you can measure. That is the root. Build the claim up from it one rung at a time, in steps small enough to check. At each rung, check the claim against a fixed answer key you don't control. Then say whether it held or broke. If it held, it's verified at that rung. If it broke, you've found where it stops holding, and that boundary is data, not failure.

The tentacles are the probes. Each one reaches out from the anchored core into one substance or one question and asks, at its rung: does it hold? And the rule over all of it: "You have earned the right to say a thing works to exactly the degree you stress-tested it — and you present it at that tier and not one inch higher."

The four moves, as the trailer states them: **ROOT** (reduce the claim to a measurable handle), **CLIMB** (build it in checkable increments), **CHECK** (compare every increment against a fixed external answer key), **HOLD / BREAK** (held = verified; broke = a located boundary, which is data).

## Install

Tested on Python 3.13.5 and a normal CPU. No GPU is needed.

```bash
git clone https://github.com/harrisjeffery04-stack/ladders-and-tentacles.git
cd ladders-and-tentacles
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

`requirements.txt` pins the versions used for verification: `numpy==2.6.0`, `scipy==1.18.1`. Only the Morse-solver engines (the core, the C–H baseline, and the tentacles that import the core) use numpy and scipy. The other engines use only the Python standard library.

## Run everything at once

```bash
python tools/verify.py
```

This runs all 28 engines, each in a temporary folder, and compares the output line by line with the reference output in `expected/`. It ends with `28 match, 0 differ or failed, 28 engines checked` when everything reproduces. See [VERIFY.md](VERIFY.md) for the full record.

## Reel by reel

Reels 01–06 are posted. Reels 07–20 are marked *coming* until they are released. Run each command from the repository root.

| Reel | Title | Status | Script | Command | Tier | What you should see |
|---|---|---|---|---|---|---|
| 01 | Series Trailer: The Engine That Refuses to Lie About Atoms | posted | `src/carbon_core.py`, `src/carbon_core_verified_morse.py` | `python src/carbon_core.py`<br>`python src/carbon_core_verified_morse.py` | `carbon_core.py`: **EARNED** (Morse rung; the eagerness and particularity tests use chosen cutoffs)<br>`carbon_core_verified_morse.py`: **EARNED** (Morse rung) | "CARBON ROOTING ENGINE — core online."; rooted attributes `['eagerness', 'particularity']`; H, C, O, N "eagerness holds? True". Morse solver: reduced mass 0.9299552961056917 amu, well depth 38000.0 cm⁻¹, harmonic 2900.0 cm⁻¹, 22 bound states |
| 02 | The Rung and the Noise Floor | posted | none (Module 1 text) | — | — (no engine) | No engine runs in this reel. It shows the Module 1 text and the four tiers: Earned, Provisional, Generative, Retired |
| 03 | The Core & Tentacle #1: The C–H Bond | posted | `src/carbon_core.py`, `src/carbon_core_verified_morse.py`, `src/ch_bond_baseline.py` | `python src/carbon_core.py`<br>`python src/carbon_core_verified_morse.py`<br>`python src/ch_bond_baseline.py` | `carbon_core.py`: **EARNED** (Morse rung; the eagerness and particularity tests use chosen cutoffs)<br>`carbon_core_verified_morse.py`: **EARNED** (Morse rung)<br>`ch_bond_baseline.py`: **EARNED** (Morse rung) | reduced mass 0.9300 amu, well depth 38000 cm⁻¹, harmonic we 2900 cm⁻¹, 22 bound states; v=0 at 1436.2, first gap 2789.3, gap at v=9 is 1910.1 ("Gaps shrink as it climbs = anharmonicity") |
| 04 | Tentacle #2: Decay and the Remnant | posted | `src/tentacle_decay.py`, `src/tentacle2_radiative_decay.py` | `python src/tentacle_decay.py`<br>`python src/tentacle2_radiative_decay.py` | `tentacle_decay.py`: **PROVISIONAL/CARRIED** (lifetime depends on a chosen transition dipole)<br>`tentacle2_radiative_decay.py`: **PROVISIONAL/CARRIED** (lifetime depends on a chosen transition dipole) | invariant freq 2900 cm⁻¹; v0→v1 emission 2789.3 cm⁻¹; Einstein A 6.806e+01 1/s; radiative lifetime 14.693 ms; N(t) from 1.000 down to 0.018 at 4.0 tau. The second script sweeps the dipole 0.05–0.3 Debye and flags that tau depends on it |
| 05 | The Emergence Ladder | posted | `src/scaling_ladder.py` | `python src/scaling_ladder.py` | **GENERATIVE** (a written map of levels) | 7 levels, L0 quantum field to L6 single cell; L5 is the "INANIMATE/ANIMATE WALL" (abiogenesis, the open question); writes `scaling_ladder.db` (7 rows) |
| 06 | Tentacle #3: Methane | posted | `src/tentacle_methane.py` | `python src/tentacle_methane.py` | **GENERATIVE**: its predicted stretches equal the NIST check values, because they were set to those values in the code | fingerprint 2900 cm⁻¹; H-C-H angle 109.5 deg; sym stretch ~2917, asym ~3019 cm⁻¹; three [HELD] rows (stretch avg 2968.0, angle 109.5, reactivity low) |
| 07 | Tentacle #4: The Running Theme | coming | `src/tentacle_runningtheme.py`, `src/carbon_engine.py` | `python src/tentacle_runningtheme.py`<br>`python src/carbon_engine.py` | `tentacle_runningtheme.py`: **GENERATIVE** (the source check rechecks text built from the same inputs)<br>`carbon_engine.py`: **EARNED** | gaps: H 1, C 4, N 3, O 2, F 1, Cl 1, S 2, Ne 0; "SOURCE CHECK: PASSED" for each; carbon at maximum extent. Carbon engine: 49 elements; builder rank C(4), Si(4), Ge(4), Pb(4), B(3) |
| 08 | Tentacle #5: Nested Remnant | coming | `src/tentacle5_remnant_ladder.py` | `python src/tentacle5_remnant_ladder.py` | **EARNED** | 12C spin 0.0, nmr_couples False; 13C spin 0.5, nmr_couples True; "PASS — 12C NMR-silent, 13C NMR-active" |
| 09 | Tentacle #6: Ethylene | coming | `src/tentacle_ethylene.py` | `python src/tentacle_ethylene.py` | **GENERATIVE** (two of its checks compare a value with itself) | 3 sigma bonds per C, 1 shared pi bond; H-C-H ~117.0 deg, H-C=C ~121.0 deg; three [HELD] rows; "HELD both ways" |
| 10 | Finding the Boundary | coming | `src/carbon_climb_engine.py` | `python src/carbon_climb_engine.py` | **EARNED** | "ran 12 compounds ...: 10 HELD, 2 BROKE"; the breaks are methanol (predicted low, confirmed moderate) and CO2 (predicted high, confirmed low) |
| 11 | The Body as a City | coming | `src/osmosis_ladder.py` | `python src/osmosis_ladder.py` | **GENERATIVE** | 9 citizens (neuron ... stem cell); levels L6 single cell to L10 organism (THE CITY); writes `osmosis_ladder.db` |
| 12 | The Governing Template | coming | `src/jacobs_ladder.py`, `src/governance_ladder.py` | `python src/jacobs_ladder.py`<br>`python src/governance_ladder.py` | `jacobs_ladder.py`: **GENERATIVE**<br>`governance_ladder.py`: **GENERATIVE** (soft-domain lane) | Jacob's Ladder climbs from L10 organism toward the stars; governance ladder prints its rungs and where it breaks on the value problem |
| 13 | Marking the Reach | coming | `src/cosmic_ladder.py`, `src/stellar_blackhole_ladder.py` | `python src/cosmic_ladder.py`<br>`python src/stellar_blackhole_ladder.py` | `cosmic_ladder.py`: **GENERATIVE**<br>`stellar_blackhole_ladder.py`: **GENERATIVE** | cosmic ladder from molecule to cosmic web, with the Kardashev rung marked [REACH]; stellar endpoints white dwarf, neutron star, black hole; "STATUS: OPEN" on the information paradox |
| 14 | Tentacle #7: Chaos & Coupling | coming | `src/tentacle_chaos_coupling.py`, `src/tentacle7_chaos_capture.py` | `python src/tentacle_chaos_coupling.py`<br>`python src/tentacle7_chaos_capture.py` | `tentacle_chaos_coupling.py`: **PROVISIONAL/CARRIED** (computed curve; regime cutoffs chosen)<br>`tentacle7_chaos_capture.py`: **PROVISIONAL/CARRIED** | capture of 60 random starts: K=0.0 → 0.00, K=0.5 → 0.02, K=1.0 → 0.98, K≥2.0 → 1.00; "CROSSOVER at K >= 1.0"; the second script: "COMPUTED, not chosen" and "PASS" |
| 15 | The Sacrifice Pattern | coming | `src/sacrifice_pattern.py` | `python src/sacrifice_pattern.py` | **GENERATIVE** | eight climbs, each naming what it gave up; one breaks (market prices to central plan) |
| 16 | Death on the Ladder | coming | `src/death_engine.py` | `python src/death_engine.py` | **GENERATIVE** (demo inputs and chosen thresholds) | "DEATH ENGINE — broken down, forced, tiered"; the cascade of death down the rungs, tiered |
| 17 | Stress-Testing Traditions | coming | `src/evolution_ladder.py`, `src/nadi_ladder.py`, `src/acu_reflex_ladder.py` | `python src/evolution_ladder.py`<br>`python src/nadi_ladder.py`<br>`python src/acu_reflex_ladder.py` | `evolution_ladder.py`: **EARNED** (as synthesis of established science)<br>`nadi_ladder.py`: **EARNED** (as synthesis of established science)<br>`acu_reflex_ladder.py`: **EARNED** (as an application of the method) | evolution: rungs 0–4 HELD, rung 5 OPEN (abiogenesis), rung 6 direction/purpose; nadis and acupuncture: "real lever, wrong map"; reflexology "breaks HARDER" |
| 18 | Forcing Gate vs. Printer | coming | `src/verifiability_gate.py`, `src/universal_probe.py`, `src/rung35_audition.py` | `python src/verifiability_gate.py`<br>`python src/universal_probe.py`<br>`python src/rung35_audition.py` | `verifiability_gate.py`: **PROVISIONAL/CARRIED** (its input flags are entered by hand)<br>`universal_probe.py`: **PROVISIONAL/CARRIED** (shown only on its two built-in demo replies)<br>`rung35_audition.py`: **EARNED** | gate: carbon_engine [FORCING], propulsion_gate [REJECT-ONLY], structural_match_gate [NOT-FORCING]; probe (seed 47): fake reply FAIL, real reply PASS; audition: Grok submission #14 FAIL (B1), reference real sweep PASS |
| 19 | One Method, Three Faces | coming | none (Modules 8 & 2 text) | — | — (no engine) | No engine runs in this reel. It shows the Module 8 and Module 2 text |
| 20 | The Attribute, Not the Agent | coming | `src/life_as_attribute.py` | `python src/life_as_attribute.py` | **GENERATIVE** | Earth 5/5 expressed; Europa, Enceladus, Titan 5/5 prime targets; Mars (past) 4/5 open question; Mars (now) 3/5; Venus 3/5; Moon 1/5; writes `life_attribute.db` (8 bodies) |

**Tiers:** **EARNED** = passed a test against a fixed external answer key; **PROVISIONAL/CARRIED** = the calculation holds together, but the deciding test hasn't been run; **GENERATIVE** = an idea or a map without a gate yet; **RETIRED** = tested and broke (none here). These tiers follow THE_EARNED_LEDGER; engines it doesn't cover were tiered under the Methodology. See [TIERS.md](TIERS.md) for the evidence behind each one.

The full reference output for every command is in [`expected/`](expected/), one file per script.

## File names

The reels show the original file names, some with spaces or a " 2" suffix. They were renamed here only to drop spaces and suffixes. The contents are byte-identical (same SHA-256).

| Name shown in the reels | Name in this repo |
|---|---|
| `carbon_core 2.py`, `carbon_core.py` | `src/carbon_core.py` (also copied to `src/core/carbon_core.py`, because `tentacle2_radiative_decay.py` imports it from `../core`) |
| `carbon_core 3.py` (verified Morse solver) | `src/carbon_core_verified_morse.py` |
| `ch_bond_baseline 2.py` | `src/ch_bond_baseline.py` |
| `tentacle_decay 2.py` | `src/tentacle_decay.py` |
| `tentacle_methane 2.py` | `src/tentacle_methane.py` |
| `tentacle_ethylene 2.py` | `src/tentacle_ethylene.py` |
| `tentacle_runningtheme 2.py` | `src/tentacle_runningtheme.py` |
| `tentacle_chaos_coupling 2.py` | `src/tentacle_chaos_coupling.py` |
| `carbon_engine 2.py` | `src/carbon_engine.py` |
| `carbon_climb_engine 2.py` | `src/carbon_climb_engine.py` |
| `scaling_ladder 2.py` | `src/scaling_ladder.py` |
| `osmosis_ladder 2.py` | `src/osmosis_ladder.py` |
| `cosmic_ladder 2.py` | `src/cosmic_ladder.py` |
| `stellar_blackhole_ladder 2.py` | `src/stellar_blackhole_ladder.py` |
| `life as attribute.py` | `src/life_as_attribute.py` |

## Honest notes from the engines themselves

- The C–H well depth (38000 cm⁻¹) and harmonic frequency (2900 cm⁻¹) are author-supplied inputs. The Morse solver is a consistency check, not a prediction.
- The radiative lifetime in Tentacle #2 depends on the transition dipole, which is an author input. The sweep in `tentacle2_radiative_decay.py` shows that dependence.
- `carbon_engine.py` and `carbon_climb_engine.py` print a wall-clock time ("in 0.001s") that changes from run to run. Every other line is deterministic.
- `run_all.py` from the original collection is not included. It looks for `core/` and `tentacles/` folders and checks 0 files in this layout. Use `python tools/verify.py` instead.

## Layout

```
src/         the engines (28 scripts) + src/core/carbon_core.py (import copy)
expected/    reference output of each engine, as captured for the reels
tools/       verify.py — runs every engine and compares with expected/
requirements.txt, LICENSE (Apache-2.0), CITATION.cff, CONTRIBUTING.md, SHA256SUMS
```

## License

Apache License 2.0. See [LICENSE](LICENSE).

## Cite

See [CITATION.cff](CITATION.cff). Author: Jeffery Harris / Geppetto Works.
