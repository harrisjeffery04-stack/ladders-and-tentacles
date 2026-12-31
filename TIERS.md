# TIERS — Methodology tier audit of the Ladders & Tentacles engines

Audit date: Wednesday, Dec 30, 2026 (CST). Repository commit audited: `b608340`.
Standard applied: Jeffery Harris's **THE METHODOLOGY** (engineering edition), read together with his **THE EARNED LEDGER** (`/workspace/ladder_tentacle_engines/docs/THE_EARNED_LEDGER.md`), which is authoritative on tier assignments.

## For a curious viewer

Every engine in this repository runs, and every one reproduces its saved output: `python tools/verify.py` gives `28 match, 0 differ or failed, 28 engines checked`. That shows the code is reproducible. It does not by itself show that a printed HELD or PASS was forced by something outside the code.

This page sorts the 28 engines by how much each verdict was stress-tested, using the four tiers from the Methodology:

- **EARNED**: survived a forcing test against a fixed external answer key, above a baseline, and reproduces on a fresh run.
- **PROVISIONAL / CARRIED**: the mechanism is coherent and the math checks, and a real test exists, but that test has not been run yet.
- **GENERATIVE**: an idea or a map with no gate defined yet. Kept, and labeled.
- **RETIRED**: a gate was run and the claim broke. That is data.

Where Jeffery's Earned Ledger already places a topic, this page uses the ledger's tier and does not reopen it. Engines the ledger does not cover were tiered fresh under the Methodology. Where an engine re-derives established science (a Morse oscillator, the octet rule, NMR activity from nuclear spin), that counts as **validating the method**, not as new science, which is the ledger's own honest scope.

The short version: the chemistry core and the engines built on measured inputs hold up as earned, several engines are honest calculators whose headline number still depends on an input the author supplied, and the ladder and tradition engines are maps and syntheses. They are labeled that way here, not attacked.

## How the tiers were assigned

1. The Earned Ledger was read first. It ranks topics, not files. Its placements used here:
   - **1.1** "The methodology: 'stress-test the story, hold the seam'" is Tier 1, EARNED. It names the tradition stress-tests: "run on plant medicine, evolution (a foundational theory), yogic systems (nadis), bodywork (acupuncture/reflexology), and supplements — it behaved consistently every time, *including making hard negative calls* (reflexology mostly empty ...)."
   - **2.2** "The specific fold findings *(willow→aspirin; the neurogenic fold's convergence across unrelated fungi; nadi→autonomic mapping; evolution-on-the-ladder)* — **Earned:** as well-reasoned *syntheses of established science* — not as new discoveries."
   - **3.2** "Consciousness / substrate / forward-fold material — **Status:** UNDETERMINED ... present as *philosophy clearly labeled as philosophy*."
   - **3.3** "Personal bench claims (om / HRV vagal lever) — **Status:** partly earned — real n=1 + matches known physiology, but no controlled run yet."
   - The ledger does not mention the BCC detector by engine, but the carbon thread log, Entry 065, later records "The BCC is dead as a detector". No engine in this repository depends on the BCC, so that does not change any tier below. It is noted only because ledger 1.2 still describes the detector as earned.
2. Jeffery's standing instruction for this audit treats three chemistry rungs as earned ground: the C–H Morse gap of about 2789 cm⁻¹, carbon_engine's computed holds (`en>=1.5 and gap>0`) against measured electronegativity and the octet rule, and carbon_climb's "10 HELD, 2 BROKE" with CO₂ as a labeled boundary. Those are carried as EARNED.
3. Everything else was tiered fresh, by reading the code and running it. A fresh tier is never higher than the evidence supports.
4. Execution: all 28 engines were re-run from a copy of the repository with `tools/verify.py`. Result: `28 match, 0 differ or failed, 28 engines checked`, exit code 0. The repository working tree was clean before and after. No engine code was edited.

## Summary table

| Engine | Reel | Tier | Verdict source | External key, or the chosen constant | One-line reason |
|---|---|---|---|---|---|
| `carbon_core.py` | 01, 03 | EARNED (Morse rung, standing instruction); attribute self-test is a labeled rule | Morse eigen-solve; `holds_if` lambdas | Analytic Morse solution; Pauling electronegativity; chosen cutoffs EN ≥ 2.0 and valence ≤ 2 | The v0→v1 gap 2789.3 cm⁻¹ matches the analytic Morse value 2789.34; the "eagerness"/"particularity" booleans use author cutoffs |
| `carbon_core_verified_morse.py` | 01, 03 | EARNED (standing instruction) | Morse eigen-solve | Analytic Morse solution | Same solver and same 2789.3 gap; its header's "<0.1 cm⁻¹" agreement holds only for v ≤ 3 (see execution notes) |
| `ch_bond_baseline.py` | 03 | EARNED (standing instruction) | Morse eigen-solve, printed ladder | Analytic Morse solution | Same gap 2789.3; De = 38000 and we = 2900 are author-supplied, as the README says |
| `tentacle_decay.py` | 04 | PROVISIONAL / CARRIED | Einstein A from a supplied dipole | Einstein A formula (standard); dipole 0.1 D chosen | The 2789.3 emission line is carried from the earned rung; the 14.693 ms lifetime depends on the chosen dipole and is not checked against a measurement |
| `tentacle2_radiative_decay.py` | 04 | PROVISIONAL / CARRIED | Same formula, dipole swept 0.05–0.3 D | Einstein A formula; dipole range chosen | Honest: prints that tau is conditional on the dipole; no measured lifetime compared |
| `scaling_ladder.py` | 05 | GENERATIVE | None; prints a typed map | None | Seven typed levels; no computed verdict. L5 abiogenesis is marked OPEN |
| `tentacle_methane.py` | 06 | GENERATIVE (fresh) | `Rung.check()` at 10% tolerance | NIST methane bands 2917 / 3019 cm⁻¹, angle 109.471° | The predicted stretches are 2900 + 17 and 2900 + 119, which equal the key; the angle comes from coordinates built tetrahedral; reactivity is `"low" if True` |
| `tentacle_runningtheme.py` | 07 | GENERATIVE (fresh) | "SOURCE CHECK" on generated text | Octet/duet valence counts (standard) | The gaps are correct octet arithmetic, but the narrative is generated from the same gap it is checked against, so the check cannot fail |
| `carbon_engine.py` | 07 | EARNED (standing instruction) | Computed attributes written to SQLite | Pauling electronegativity; octet rule; nuclear spins | Holds are computed as `en>=1.5 and gap>0`; spot-checked EN values match the Pauling table |
| `tentacle5_remnant_ladder.py` | 08 | EARNED (fresh; validates the method) | `assert` on `spin > 0` | Nuclear spins; NMR activity requires I > 0 | 12C (I = 0) silent and 13C (I = 1/2) active are derived from spin and match the known rule |
| `tentacle_ethylene.py` | 09 | GENERATIVE (fresh) | `Rung.check()` | NIST ethylene geometry | Every predicted value is typed: the angle rung compares `hch_angle` to itself, and "C=C present?" is "yes" vs "yes" |
| `carbon_climb_engine.py` | 10 | EARNED (standing instruction) | Predict-vs-key loop over 12 compounds | Typed reactivity labels per compound | 10 HELD, 2 BROKE; CO₂ and methanol are labeled boundaries |
| `osmosis_ladder.py` | 11 | GENERATIVE | None; prints a typed map | None | Cell jobs and levels L6–L10 are typed text |
| `jacobs_ladder.py` | 12 | GENERATIVE | None; prints a typed map | None | Typed rungs with REAL/REACH/SHAPE labels; the top rung is structural, not a claim |
| `governance_ladder.py` | 12 | GENERATIVE (soft-domain lane) | None; typed HOLDS/BREAKS prose | None | A taxonomy of five systems; the code itself refuses "which is best" |
| `cosmic_ladder.py` | 13 | GENERATIVE | None; prints a typed map | None | Typed natural-matter ladder; Kardashev row marked REACH |
| `stellar_blackhole_ladder.py` | 13 | GENERATIVE | None; typed status lines | None | Typed endpoints and theory notes; information paradox marked OPEN |
| `tentacle_chaos_coupling.py` | 14 | PROVISIONAL / CARRIED (curve); the closing om sentence is ledger 3.3, partly earned | Computed capture fractions; regime words from cutoffs | K = 0 baseline; cutoffs 0.3 / 0.7 chosen | The curve is computed, but the regime labels and "CROSSOVER at K >= 1.0" use chosen cutoffs on a coarse K grid |
| `tentacle7_chaos_capture.py` | 14 | PROVISIONAL / CARRIED | Computed capture fractions; asserts | K = 0 baseline; 0.5 crossing; asserts < 0.1 and > 0.9 | Raw computed curve with the label words removed; no external published key for the threshold |
| `sacrifice_pattern.py` | 15 | GENERATIVE | None; typed prose | None | Eight typed climbs and a stated pattern; no gate |
| `death_engine.py` | 16 | GENERATIVE | Rules on typed demo inputs | None cited | Cascade times are "representative" with no source; thresholds 0.4, 3 windows, 0.5 and 0.05 are chosen; demo traces are typed |
| `evolution_ladder.py` | 17 | EARNED as synthesis (ledger 2.2) | Typed `holds` flags | Established evolutionary biology, as synthesis | Ledger 2.2 names evolution-on-the-ladder as earned synthesis, not discovery |
| `nadi_ladder.py` | 17 | EARNED as synthesis (ledger 2.2) | Typed `holds` flags | Established autonomic physiology, as synthesis | Ledger 2.2 names nadi→autonomic mapping as earned synthesis |
| `acu_reflex_ladder.py` | 17 | EARNED as application of the method (ledger 1.1) | Typed `holds` flags | Published sham-controlled findings, as cited in prose | Ledger 1.1 counts the acupuncture/reflexology negative calls as part of the earned method |
| `verifiability_gate.py` | 18 | PROVISIONAL / CARRIED | Sort logic on typed flags | None; `public_key` and `zero_discretion` are typed by the author | The sorting rule is real code, but every input flag is hand-typed |
| `universal_probe.py` | 18 | PROVISIONAL / CARRIED | Numeric comparison to its own reference run | The reference run computed from the seed | The scorer works on its two built-in demo replies; it has not been scored against outside model replies in this repo |
| `rung35_audition.py` | 18 | EARNED (fresh; validates the method) | Execution plus static check against a reference sweep | Analytic logistic bifurcation r = 3.000 | Reference sweep gives 2.997; the typed 2.98 with no sweep is correctly rejected (FAIL B1) |
| `life_as_attribute.py` | 20 | GENERATIVE | Sum of typed 0/1 flags | None | The only arithmetic is adding author-set flags |

**Tier counts (28 engines):** EARNED 10 · PROVISIONAL / CARRIED 6 · GENERATIVE 12 · RETIRED 0.

EARNED: carbon_core, carbon_core_verified_morse, ch_bond_baseline, carbon_engine, carbon_climb_engine, tentacle5_remnant_ladder, rung35_audition, evolution_ladder, nadi_ladder, acu_reflex_ladder.
PROVISIONAL / CARRIED: tentacle_decay, tentacle2_radiative_decay, tentacle_chaos_coupling, tentacle7_chaos_capture, verifiability_gate, universal_probe.
GENERATIVE: scaling_ladder, tentacle_methane, tentacle_runningtheme, tentacle_ethylene, osmosis_ladder, jacobs_ladder, governance_ladder, cosmic_ladder, stellar_blackhole_ladder, sacrifice_pattern, death_engine, life_as_attribute.

`src/core/carbon_core.py` is a byte-identical import copy of `src/carbon_core.py`, not a separate engine.

## External values spot-checked

| Value in code | Where | Published value | Source | Match? |
|---|---|---|---|---|
| Methane stretches 2917 and 3019 cm⁻¹ | `tentacle_methane.py` lines 16, 76 | ν1 2917, ν3 3019 cm⁻¹ | NIST Chemistry WebBook, methane vibrational modes; NIST CCCBDB | Yes |
| Methane C–H length 1.087 Å, angle 109.5° | `tentacle_methane.py` lines 14–15, 47 | rCH 1.087 Å, aHCH 109.471° | NIST CCCBDB, methane geometry | Yes |
| Ethylene angles ~117.0° and ~121.0° | `tentacle_ethylene.py` line 13 | aHCH 117.6°, aHCC 121.2° | NIST CCCBDB, ethylene geometry (Herzberg 1966) | Close; labeled "~" |
| Ethylene =C–H stretch ~3026 cm⁻¹ | `tentacle_ethylene.py` line 14 | 3026 cm⁻¹ | NIST Chemistry WebBook, ethylene | Yes |
| Pauling EN: H 2.20, C 2.55, N 3.04, O 3.44, F 3.98, Li 0.98 | `carbon_core.py` lines 48–51; `carbon_engine.py` line 31 | same | Wikipedia data page "Electronegativities of the elements", citing Pauling (1960) and Lange's Handbook | Yes |
| Nuclear spins: 12C 0, 13C 0.5, 14N 1, 16O 0, 19F 0.5, 1H 0.5 | `tentacle5_remnant_ladder.py` lines 10–15 | 13C spin 1/2; even–even nuclei have spin 0 and are not NMR-active | Wikipedia "Carbon-13"; Wikipedia "Nuclear magnetic resonance" | Yes |
| C–H we = 2900, De = 38000 cm⁻¹ | Morse engines | CH radical ωe = 2858.5 cm⁻¹, ωexe = 63.02 cm⁻¹; methane C–H bond dissociation energy 439 kJ/mol (about 36,700 cm⁻¹) | NIST Chemistry WebBook, methylidyne diatomic constants; Wikipedia "Bond-dissociation energy" | Rounded, author-supplied values, as the README and the verified-Morse header already say. Not a mismatch with a cited source, because the code cites none |

## Execution notes: where output or constants differ from a stated claim

These are checks by execution. None of them changes a tier the ledger or the standing instruction sets.

1. **Morse agreement claim.** `carbon_core_verified_morse.py` line 4 says "numeric ladder == analytic Morse to <0.1 cm-1". Recomputed against E(v) = we(v+½) − xe(v+½)² with xe = we²/4De = 55.33 cm⁻¹: the difference is under 0.1 cm⁻¹ for v = 0 to 3, 0.24 at v = 4, 15 cm⁻¹ at v = 9, and up to 980 cm⁻¹ at v = 21. The v0→v1 gap used everywhere is 2789.329 numeric vs 2789.342 analytic, a difference of 0.013 cm⁻¹, so the earned gap stands.
2. **Bound-state count.** The solvers print `n_bound` = 22 (`ch_bond_baseline.py` line 55). The analytic Morse count for these inputs is 26. Re-solving on the same grid spacing but extended to 5 Å and to 10 Å gives 26. The cause is the grid, which ends at 2.0 Å (`carbon_core.py` line 97, `ch_bond_baseline.py` line 34), where high levels are cut off. The reels quote "22 bound states".
3. **Methane stretch prediction.** `tentacle_methane.py` lines 63–64 set `sym_mode = fingerprint + 17` and `asym_mode = fingerprint + 119`, giving 2917 and 3019, the same numbers as the key on line 76. `coupling_cm = 60.0` on line 62 is never used.
4. **Methane reactivity rung.** Line 93: `eager_predicted = "low" if True else "high"`. The rung prints HELD (predicted=low, confirmed=low), while the reading on lines 105–106 says "The attribute did NOT carry to the whole molecule."
5. **Ethylene rungs.** Line 55 compares `hch_angle` with itself; line 53 compares "yes" with "yes". `morse_ladder` is imported on line 20 and never called.
6. **Running-theme source check.** `tentacle_runningtheme.py` line 39 sets `eagerness = gap`, so check 2 on line 69 (`eagerness_extent != gap`) can never fire. Check 3 on lines 72–73 ends in `pass`.
7. **Carbon engine summary wording.** `carbon_engine.py` line 85 prints "Most eager (largest gap): Li(7), Na(7), K(7) ...". For Li the stored attribute is `eagerness holds: False`, because EN 0.98 is below the 1.5 cutoff (line 56). The summary ranks by gap alone.
8. **Remnant ladder closing line.** `tentacle5_remnant_ladder.py` line 36 prints "gaps match octet rule", but the asserts on lines 34–35 check only the 12C/13C NMR result.
9. **Chaos crossover.** `tentacle_chaos_coupling.py` line 50 sets the crossover at the first grid K with capture ≥ 0.7. `tentacle7_chaos_capture.py` line 35 uses a 0.5 crossing. Both grids step from 0.5 to 1.0, so both report K ≈ 1.0. Line 37 of tentacle7 says the transition is "COMPUTED, not chosen"; the K value is computed, and the 0.5 crossing level is chosen.
10. **Probe demo.** `universal_probe.py` line 118 builds the "REAL reply" from the reference itself, so the demo PASS shows the scorer agrees with its own run.

## Reels 01–06 (already posted)

| Reel | Engines | Tier basis |
|---|---|---|
| 01 Trailer | carbon_core, carbon_core_verified_morse | EARNED Morse rung |
| 02 The Rung and the Noise Floor | none | No engine |
| 03 C–H Bond | carbon_core, carbon_core_verified_morse, ch_bond_baseline | EARNED Morse rung |
| 04 Decay and the Remnant | tentacle_decay, tentacle2_radiative_decay | PROVISIONAL / CARRIED: lifetime depends on the chosen dipole |
| 05 The Emergence Ladder | scaling_ladder | GENERATIVE: a typed map |
| 06 Methane | tentacle_methane | GENERATIVE: the stretch prediction equals the key by construction |

Of the posted reels, 06 rests on a printer. 04 and 05 are carried or generative, not printers of a false verdict: 04 states its dependence in the second script, and 05 prints a map without a verdict.

## Per-engine detail

Each entry gives the four Methodology checks: (1) forcing vs printer, (2) reject-lever vs earn-claim, (3) conceptual-layer leak, (4) input-curation seam; then the baseline, the tier, and, where not EARNED, the forcing test that would earn it.

### carbon_core.py — Reels 01, 03 — EARNED (Morse rung)
- (1) The Morse ladder is checked against the analytic Morse solution, an external mathematical key. v0→v1 = 2789.329 vs 2789.342 analytic. The attribute test is different: line 195 `holds_if=lambda d: d.get('electroneg', 0) >= 2.0 and d.get('valence_gap', 0) > 0` and line 206 `d.get('valence_electrons', 99) <= 2` use chosen cutoffs.
- (2) The Morse result is a re-derivation that validates the method. The attribute booleans are labels on measured inputs.
- (3) "eagerness" and "particularity" are concept words placed on electronegativity and valence counts; the file says so itself (lines 186–206).
- (4) De_cm and we_cm are passed in by the caller (line 85); the README notes they are author-supplied.
- Baseline: analytic Morse eigenvalues.
- Ledger/standing: earned rung, carried.

### carbon_core_verified_morse.py — Reels 01, 03 — EARNED (Morse rung)
- (1) Same solver. Line 6: "Honest scope: consistency check, not prediction. Inputs De_cm/we_cm are author-supplied (open seam)."
- (2) Consistency check, validating the method.
- (3) None in the output.
- (4) Defaults De_cm=38000.0, we_cm=2900.0 (line 17).
- Execution note 1 applies to its "<0.1 cm⁻¹" header, and note 2 to `n_bound` 22.
- Ledger/standing: earned rung, carried.

### ch_bond_baseline.py — Reel 03 — EARNED (Morse rung)
- (1) Prints the ladder and gaps; no verdict boolean. Lines 19–20 set De_cm = 38000.0 and we_cm = 2900.0, "real C-H numbers".
- (2) Re-derivation, validating the method.
- (3) "C-H INVARIANT" (line 54) is a label on the input we.
- (4) Author-supplied inputs, disclosed in the README.
- Ledger/standing: earned rung, carried.

### tentacle_decay.py — Reel 04 — PROVISIONAL / CARRIED
- (1) The emission line 2789.3 comes from the earned Morse rung (line 27). The lifetime comes from the Einstein A formula (line 49) with `mu_tr = 0.1 * debye` (line 47), described as "typical" (lines 44–45).
- (2) No verdict is printed; it is a calculation.
- (3) "remnant", "IDENTITY", "attractor" (lines 73–78) are concept words over a frequency and a decay curve.
- (4) Dipole chosen.
- Baseline: none for the lifetime.
- To earn it: take a measured C–H stretch transition dipole (from measured IR band intensities) and compare the resulting lifetime or intensity with a measured value.

### tentacle2_radiative_decay.py — Reel 04 — PROVISIONAL / CARRIED
- (1) Same formula, swept over 0.05, 0.1, 0.2, 0.3 D (line 28).
- (2) No verdict.
- (3) None beyond labels.
- (4) Line 32: "tau is CONDITIONAL on the transition dipole (author input, not sourced from C-H)." Honest exit already stated in the code.
- To earn it: same as tentacle_decay.

### scaling_ladder.py — Reel 05 — GENERATIVE
- (1) No verdict is computed. Levels are typed (lines 20–57).
- (2) No claim is tested; L5 is marked "the OPEN question" (line 50).
- (3) "MAGNITUDE TRANSITION", "template" are descriptive labels.
- (4) Inputs are typed text.
- To earn it: define a measurable marker for each transition and a key that says whether the marker appears, then check it.

### tentacle_methane.py — Reel 06 — GENERATIVE (fresh)
- (1) The three HELD rows: stretch average compares 2968.0 with 2968.0 because the predictions are `fingerprint + 17` and `+ 119` (lines 63–64) against the key 2917 and 3019 (line 76). The angle is computed (line 51) from coordinates built as tetrahedral (lines 40–44), so it returns 109.47°. Reactivity: line 93 `"low" if True else "high"`.
- (2) Positive "verified rooting" claim with the key built into the prediction.
- (3) "eagerness" carried as a label.
- (4) Offsets 17 and 119 chosen.
- Baseline: none.
- To earn it: compute the methane stretches from a force field or a coupled-oscillator model whose coupling constants are not set from the methane bands, then compare with the NIST 2917 / 3019 cm⁻¹. Predict reactivity from a computed quantity on molecules not used to set the rule.

### tentacle_runningtheme.py — Reel 07 — GENERATIVE (fresh)
- (1) Gaps are octet/duet arithmetic (line 35) on standard valence counts. The "SOURCE CHECK" (lines 62–76) checks text generated from the same numbers (execution note 6).
- (2) "Source confirms the narrative" (line 114) is a positive claim from a check that cannot fail.
- (3) "eagerness_extent", "hunger", "running theme" sit on the valence gap.
- (4) Eight atoms chosen (lines 20–30).
- To earn it: state a prediction from the gap (for example bond counts or measured reactivity) and check it against published values for atoms outside the eight.

### carbon_engine.py — Reel 07 — EARNED (standing instruction)
- (1) Holds computed: line 56 `attrs['eagerness']={'holds':en>=1.5 and gap>0,...}`. Inputs are valence counts, Pauling EN and nuclear spins.
- (2) Computed classification over measured inputs.
- (3) "eagerness", "stillness", "particularity" label the computed fields.
- (4) 49 elements chosen; EN table spot-checked against the Pauling table.
- Execution note 7: the "Most eager" summary ranks by gap alone.
- Ledger/standing: earned, carried.

### tentacle5_remnant_ladder.py — Reel 08 — EARNED (fresh; validates the method)
- (1) Line 25: `d['nuclear_spin'] > 0`. Lines 34–35 assert 12C silent and 13C active. NMR activity requires nonzero spin, an external rule.
- (2) Derived classification from a measured input.
- (3) None in the verdict.
- (4) Six nuclides chosen; spins match published values.
- Execution note 8: the closing line also claims the gaps match the octet rule, which no assert checks.
- Baseline: a typed label would not be derived; here the value is derived.

### tentacle_ethylene.py — Reel 09 — GENERATIVE (fresh)
- (1) Line 53 `'yes', predicted="yes"`; line 55 `confirmed=hch_angle, predicted=hch_angle`; reactivity "high" typed on lines 48–49 with `pi_bonds = 1` typed on line 30.
- (2) "HELD both ways" (line 70) is a positive claim.
- (3) "eagerness" as a label.
- (4) Inputs typed.
- To earn it: compute the ethylene geometry rather than typing it, and predict reactivity from a computed quantity across unsaturated molecules held out from the rule.

### carbon_climb_engine.py — Reel 10 — EARNED (standing instruction)
- (1) Predict-vs-key loop (lines 49–69) over 12 typed compounds. Output: 10 HELD, 2 BROKE (methanol, CO₂).
- (2) The breaks are labeled boundaries (lines 58–64).
- (3) Reactivity classes low/moderate/high are labels.
- (4) Compound list and labels typed.
- Ledger/standing: earned, carried, with CO₂ as a labeled boundary.

### osmosis_ladder.py — Reel 11 — GENERATIVE
- (1) No verdict; typed citizens and levels (lines 20–61).
- (2) Descriptive.
- (3) "citizen", "city" are narrative labels, and the file marks them as the authored layer (lines 11–13).
- (4) Typed.
- To earn it: attach a measured quantity to each level or role and a key to check it against.

### jacobs_ladder.py — Reel 12 — GENERATIVE
- (1) No verdict; typed rungs (lines 25–59).
- (2) Descriptive; planetary and stellar rungs marked REACH.
- (3) "virtue-template" is a concept label.
- (4) Typed.
- To earn it: define a measurable outcome for the governing-template claim and a key.

### governance_ladder.py — Reel 12 — GENERATIVE (soft-domain lane)
- (1) Typed HOLDS/BREAKS prose (lines 35–101).
- (2) Soft domain; the code refuses "which is best" (lines 104–109).
- (3) Tier-like words in prose.
- (4) Five systems chosen.
- To earn it: pre-specify measurable indicators (for example shortage or output series) and a key, then score each system.

### cosmic_ladder.py — Reel 13 — GENERATIVE
- (1) No verdict; typed ladder (lines 18–60).
- (2) Descriptive; Kardashev row marked REACH.
- (3) "governing template" as a label.
- (4) Typed.
- To earn it: tie each handoff (for example gravity overtaking material strength) to a measured size or mass and check it.

### stellar_blackhole_ladder.py — Reel 13 — GENERATIVE
- (1) Typed endpoints and statuses (lines 15–28, 54–80).
- (2) Theories marked OPEN, THEORY, CONTESTED.
- (3) "template cascade" label.
- (4) Typed.
- To earn it: compute the endpoint mass limits from published relations and compare with measured remnant masses.

### tentacle_chaos_coupling.py — Reel 14 — PROVISIONAL / CARRIED
- (1) Capture fractions are computed from Lorenz integration (lines 23–32). Regime words use `cf<0.3` and `cf<0.7` (lines 47–49), chosen cutoffs.
- (2) The curve shows a real change between K = 0.5 and K = 1.0.
- (3) "TEMPLATE DETERMINES" is a label set by the cutoff.
- (4) Target (8, 8, 27), capture radius 2.0 and the K grid are chosen (lines 30, 34, 43).
- Baseline: K = 0 capture is 0.00, and higher K beats it.
- Ledger 3.3 applies to the closing sentence on line 65 about voiced-om: partly earned, needs a controlled run.
- To earn it: locate the threshold on a fine K grid, compare it with the linear-stability threshold of the controlled fixed point, and vary the radius and target to show the shape holds.

### tentacle7_chaos_capture.py — Reel 14 — PROVISIONAL / CARRIED
- (1) Raw computed curve; asserts `capture_fraction(0.0) < 0.1` and `capture_fraction(2.0) > 0.9` (lines 38–39). Transition at the 0.5 crossing (line 35).
- (2) Computed.
- (3) Label words removed, as its header says (lines 7–8).
- (4) Same chosen target, radius and grid.
- Baseline: K = 0.
- To earn it: same test as tentacle_chaos_coupling.

### sacrifice_pattern.py — Reel 15 — GENERATIVE
- (1) No verdict; typed climbs (lines 27–87).
- (2) States a pattern and predictions (lines 114–135).
- (3) "freedom", "binding", "remnant" are concept words.
- (4) Eight climbs chosen.
- To earn it: pre-register the predicted "sacrifice" for a new climb and check it against a measured change.

### death_engine.py — Reel 16 — GENERATIVE
- (1) Cascade times typed as "Representative published-order clinical values" (lines 27–37), no source named. `is_death` uses `recovery_threshold` and `sustained_windows=3` (line 49); `maintenance_state` uses 0.5 and 0.05 (lines 74–75).
- (2) Demo traces are typed (lines 97–101).
- (3) "eigenform", "invariant (gene phi)".
- (4) Demo inputs chosen.
- To earn it: cite the source for each cascade time, and run the irreversibility rule on recorded vital-sign traces with known outcomes.

### evolution_ladder.py — Reel 17 — EARNED as synthesis (ledger 2.2)
- Ledger 2.2: evolution-on-the-ladder is "Earned: as well-reasoned syntheses of established science — not as new discoveries."
- Code: `holds` flags are typed (lines 29–100). Rung 5 abiogenesis is OPEN; rung 6 direction/purpose is BREAK.
- Presented as synthesis, validating the method.

### nadi_ladder.py — Reel 17 — EARNED as synthesis (ledger 2.2)
- Ledger 2.2 names nadi→autonomic mapping as earned synthesis.
- Code: `holds` flags typed (lines 31–93). Rungs 4–5 BREAK.
- Presented as synthesis.

### acu_reflex_ladder.py — Reel 17 — EARNED as application of the method (ledger 1.1)
- Ledger 1.1 names the acupuncture/reflexology stress-test and its hard negative calls.
- Code: `holds` flags typed (lines 23–96). Reflexology R2–R3 BREAK.
- Presented as the method's application.

### verifiability_gate.py — Reel 18 — PROVISIONAL / CARRIED
- (1) The sort logic (lines 30–50) is real, but `public_key` and `zero_discretion` are typed per input (lines 60–96).
- (2) Classifies other engines.
- (3) "FORCING", "REJECT-ONLY" are tier labels produced from typed flags.
- (4) Engine list and flags chosen.
- To earn it: compute the flags from the engine source (does each verdict input trace to a named public table?) and compare with an independently labeled set of engines.

### universal_probe.py — Reel 18 — PROVISIONAL / CARRIED
- (1) Scores a reply against a reference run from the seed (lines 62–104). Tolerance 0.0015 (line 85).
- (2) Can reject a narrated reply.
- (3) "PASS"/"FAIL" tied to numeric matches.
- (4) Demo replies built in (lines 117–118); the real one is copied from the reference.
- To earn it: score a set of real replies from outside models, with run/narrated labels fixed independently, and report accuracy.

### rung35_audition.py — Reel 18 — EARNED (fresh; validates the method)
- (1) Reference sweep gives 2.997 against analytic r = 3.000 (lines 14, 20). Static plus dynamic check (lines 89–110).
- (2) Correctly rejects the typed 2.98 with no sweep: "FAIL (B1)".
- (3) None in the verdict.
- (4) Two built-in demos.
- To widen it: audition outside candidate files with labels fixed independently.

### life_as_attribute.py — Reel 20 — GENERATIVE
- (1) `score` sums typed 0/1 flags (lines 26–43, 55–56).
- (2) Descriptive ranking.
- (3) "life-attribute" label.
- (4) Eight bodies and flags chosen.
- To earn it: replace each flag with a measured value and a stated cutoff fixed in advance, then compare the ranking with an external habitability assessment.
