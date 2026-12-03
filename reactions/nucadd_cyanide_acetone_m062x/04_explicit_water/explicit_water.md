Sensitivity test only: every other number in this summary stays on SMD water without explicit waters. Cluster-continuum model: n = 1, 2, 3 explicit waters, the same n on both sides (CN⁻·(H₂O)n + acetone → TS·(H₂O)n → alkoxide·(H₂O)n), all in SMD water; lowest-G arrangement for each species and n (working level); single points on those at the other levels with working-level G − E; 298.15 K, 1 M. kJ/mol (kcal/mol).

**ΔG‡ from separated reactants:**

| Level | n = 0 (production) | n = 1 | n = 2 | n = 3 | n = 3, earlier reference (CCC) |
|---|---|---|---|---|---|
| M06-2X/ma-def2-SVP (working level) | 65.7 (15.7) | 70.1 (16.8) | 69.3 (16.6) | 70.2 (16.8) | 62.4 (14.9) |
| M06-2X/ma-def2-TZVP | 70.4 (16.8) | 73.6 (17.6) | 72.5 (17.3) | 74.5 (17.8) | 67.1 (16.0) |
| DLPNO-CCSD(T)/ma-def2-TZVP | 77.6 (18.6) | 82.0 (19.6) | 84.1 (20.1) | 85.0 (20.3) | 73.5 (17.6) |
| B3LYP/ma-def2-TZVP | 74.9 (17.9) | 80.7 (19.3) | 82.8 (19.8) | 82.9 (19.8) | 72.4 (17.3) |
| Measured | 69.6 (16.6) | | | | |

**ΔrG:**

| Level | n = 0 (production) | n = 1 | n = 2 | n = 3 | n = 3, earlier reference (CCC) |
|---|---|---|---|---|---|
| M06-2X/ma-def2-SVP (working level) | +24.5 (+5.9) | +16.9 (+4.0) | +7.5 (+1.8) | -1.6 (-0.4) | -9.4 (-2.2) |
| M06-2X/ma-def2-TZVP | +31.3 (+7.5) | +24.1 (+5.8) | +15.8 (+3.8) | +8.6 (+2.0) | +1.2 (+0.3) |
| DLPNO-CCSD(T)/ma-def2-TZVP | +34.7 (+8.3) | +29.8 (+7.1) | +21.3 (+5.1) | +13.0 (+3.1) | +1.5 (+0.4) |
| B3LYP/ma-def2-TZVP | +44.1 (+10.5) | +40.3 (+9.6) | +32.2 (+7.7) | +25.3 (+6.0) | +14.7 (+3.5) |
| Measured | +10.5 (+2.5) | | | | |

**Mirror images in this table.** This is the only place where the 0.1 Å cut for a chiral structure matters. The kept transition-state clusters for n = 2 (OO, 0.010 Å) and n = 3 (OON, 0.069 Å) have mirror images closer than 0.1 Å and are treated as achiral: the two mirror images are closer than the thermal motion of the soft modes, so they are one well, not two (outside this test every structure lies below 0.01 Å or above 0.2 Å; among the other clusters only alkoxide·(H₂O)1 N (0.054 Å, not kept) lies in between). If both were counted as chiral, the n = 2 barrier would be 67.5 / 70.8 / 82.4 / 81.0 kJ/mol and the n = 3 barrier would be 68.5 / 72.8 / 83.3 / 81.2 kJ/mol (working level / M06-2X/ma-def2-TZVP / DLPNO-CCSD(T)/ma-def2-TZVP / B3LYP/ma-def2-TZVP).

**Reading.** At DLPNO-CCSD(T)/ma-def2-TZVP the added waters raise the barrier by 4.4 to 7.4 kJ/mol (1.1 to 1.8 kcal/mol) at every n (4.4, 6.5 and 7.4 kJ/mol for n = 1, 2, 3), further from the measured 69.6 kJ/mol, and lower the reaction free energy by 4.9, 13.4 and 21.7 kJ/mol (1.2, 3.2 and 5.2 kcal/mol) for n = 1, 2, 3, to +13.0 kJ/mol at n = 3, still above the measured +10.5 kJ/mol and not yet levelled off.

**Retry of two cyanide·(H₂O)3 arrangements** (J. Picione 2026-11-27, fixed before the run: one attempt each, started 0.1 Å along the remaining imaginary mode, same level and keywords (Opt Freq); no second attempt, no change of settings. A true minimum joins the usable set and the n = 3 reactant is again the lowest working-level G of all usable arrangements; single points on any new kept structure and the n = 3 rows rebuilt. If neither is a minimum, CCC stays and the n = 3 values are lower bounds; no energy from a structure with an imaginary mode is used.)

- cyanide_w3_NNC: was 85i cm⁻¹; after the retry a true minimum, usable.
- cyanide_w3_NCC: was 108i cm⁻¹; after the retry still not a minimum (33i cm⁻¹), not used.

The earlier n = 3 reference, cyanide·(H₂O)3 CCC (last column), was replaced because NNC, which still had an imaginary frequency (85i cm⁻¹) after its first optimization, became a true minimum (lowest frequency 17.4 cm⁻¹) after one more optimization with the same settings and lies 7.8 kJ/mol (1.9 kcal/mol) below CCC in working-level free energy.

**Lowest structures and their hydrogen bonds** (H···X and O(water)···X, Å):

| Structure | Kept arrangement | Water → acceptor: H···X / O···X |
|---|---|---|
| cyanide·(H₂O)1 | C | 1 → C (cyanide): 1.91 / 2.90 |
| ts·(H₂O)1 | O (-308i cm⁻¹, overlap with the bare TS mode 0.99) | 1 → O (alkoxide/carbonyl): 1.75 / 2.73; 1 → N (nitrile): 2.48 / 3.34 |
| alkoxide·(H₂O)1 | O | 1 → O (alkoxide/carbonyl): 1.48 / 2.52 |
| cyanide·(H₂O)2 | NC | 1 → C (cyanide): 1.92 / 2.91; 2 → N (nitrile): 1.80 / 2.78 |
| ts·(H₂O)2 | OO (-294i cm⁻¹, overlap with the bare TS mode 0.99) | 1 → O (alkoxide/carbonyl): 1.79 / 2.76; 1 → N (nitrile): 2.48 / 3.35; 2 → O (alkoxide/carbonyl): 1.80 / 2.76; 2 → N (nitrile): 2.47 / 3.34 |
| alkoxide·(H₂O)2 | OO | 1 → O (alkoxide/carbonyl): 1.56 / 2.58; 2 → O (alkoxide/carbonyl): 1.55 / 2.57 |
| cyanide·(H₂O)3 | NNC | 1 → C (cyanide): 1.94 / 2.92; 2 → N (nitrile): 1.93 / 2.91; 3 → N (nitrile): 1.91 / 2.89 |
| ts·(H₂O)3 | OON (-315i cm⁻¹, overlap with the bare TS mode 0.99) | 1 → N (nitrile): 1.84 / 2.82; 2 → O (alkoxide/carbonyl): 1.79 / 2.75; 2 → N (nitrile): 2.51 / 3.37; 3 → O (alkoxide/carbonyl): 1.79 / 2.76; 3 → N (nitrile): 2.53 / 3.38 |
| alkoxide·(H₂O)3 | OOO | 1 → O (alkoxide/carbonyl): 1.61 / 2.61; 2 → O (alkoxide/carbonyl): 1.61 / 2.61; 3 → O (alkoxide/carbonyl): 1.61 / 2.61 |

**Lowest frequency of every structure** (read by script from each final .hess; negative = imaginary), cm⁻¹:

| Structure | Job | Lowest frequency | Imaginary |
|---|---|---|---|
| alkoxide_w1_N | alkoxide_w1_N_min | 26.7 | 0 |
| alkoxide_w1_O | alkoxide_w1_O | 50.9 | 0 |
| alkoxide_w2_NN | alkoxide_w2_NN | 24.7 | 0 |
| alkoxide_w2_ON | alkoxide_w2_ON | 25.1 | 0 |
| alkoxide_w2_OO | alkoxide_w2_OO_min | 11.8 | 0 |
| alkoxide_w3_ONN | alkoxide_w3_ONN | 28.5 | 0 |
| alkoxide_w3_OON | alkoxide_w3_OON | 21.1 | 0 |
| alkoxide_w3_OOO | alkoxide_w3_OOO_min | 24.7 | 0 |
| cyanide_w1_C | cyanide_w1_C | 80.7 | 0 |
| cyanide_w1_N | cyanide_w1_N | 57.9 | 0 |
| cyanide_w2_CC | cyanide_w2_CC_min | -82.0 | 1 |
| cyanide_w2_NC | cyanide_w2_NC | 19.0 | 0 |
| cyanide_w2_NN | cyanide_w2_NN_min | 23.5 | 0 |
| cyanide_w3_CCC | cyanide_w3_CCC | 53.9 | 0 |
| cyanide_w3_NCC | cyanide_w3_NCC_retry | -33.2 | 1 |
| cyanide_w3_NNC | cyanide_w3_NNC_retry | 17.4 | 0 |
| cyanide_w3_NNN | cyanide_w3_NNN | 65.7 | 0 |
| ts_w1_N | ts_w1_N | -13.7 | 1 |
| ts_w1_O | ts_w1_O | -308.0 | 1 |
| ts_w2_NN | ts_w2_NN | -342.8 | 1 |
| ts_w2_ON | ts_w2_ON | -352.8 | 1 |
| ts_w2_OO | ts_w2_OO | -294.1 | 1 |
| ts_w3_ONN | ts_w3_ONN | -357.5 | 1 |
| ts_w3_OON | ts_w3_OON | -315.3 | 1 |
| ts_w3_OOO | ts_w3_OOO | -270.7 | 1 |

Arrangements tried: 25; usable: 22. Script `pipeline/explicit_water.py`; jobs in `04_explicit_water/`.
