A sensitivity test only: every other number on this card is without added waters. One to three water molecules are placed around the ions, the same number on both sides (CN⁻·(H₂O)n + acetone → TS·(H₂O)n → alkoxide·(H₂O)n), all in SMD water. For each species and n, the true minimum (or, for the transition state, the structure with the reaction's imaginary mode) lowest in free energy at the working level is kept; the other levels are single points on it, with working-level thermal corrections. 298.15 K, 1 M; kJ/mol (kcal/mol).

**ΔG‡ from separated reactants:**

| Level | n = 0 (production) | n = 1 | n = 2 | n = 3 | n = 3, earlier reference (CCC) |
|---|---|---|---|---|---|
| M06-2X/ma-def2-SVP (working level) | 67.4 (16.1) | 71.8 (17.2) | 71.0 (17.0) | 72.0 (17.2) | 64.1 (15.3) |
| M06-2X/ma-def2-TZVP | 72.1 (17.2) | 75.3 (18.0) | 74.2 (17.7) | 76.2 (18.2) | 68.8 (16.4) |
| DLPNO-CCSD(T)/ma-def2-TZVP | 79.3 (19.0) | 83.7 (20.0) | 85.8 (20.5) | 86.8 (20.7) | 75.2 (18.0) |
| B3LYP/ma-def2-TZVP | 76.6 (18.3) | 82.5 (19.7) | 84.5 (20.2) | 84.6 (20.2) | 74.1 (17.7) |
| Measured | 69.6 (16.6) | | | | |

**ΔrG:**

| Level | n = 0 (production) | n = 1 | n = 2 | n = 3 | n = 3, earlier reference (CCC) |
|---|---|---|---|---|---|
| M06-2X/ma-def2-SVP (working level) | +26.3 (+6.3) | +18.7 (+4.5) | +9.2 (+2.2) | +0.2 (+0.0) | -7.7 (-1.8) |
| M06-2X/ma-def2-TZVP | +33.0 (+7.9) | +25.8 (+6.2) | +17.6 (+4.2) | +10.3 (+2.5) | +2.9 (+0.7) |
| DLPNO-CCSD(T)/ma-def2-TZVP | +36.4 (+8.7) | +31.5 (+7.5) | +23.0 (+5.5) | +14.7 (+3.5) | +3.2 (+0.8) |
| B3LYP/ma-def2-TZVP | +45.8 (+11.0) | +42.1 (+10.1) | +33.9 (+8.1) | +27.0 (+6.4) | +16.4 (+3.9) |
| Measured | +10.5 (+2.5) | | | | |

**Mirror images in this table.** This is the only place where the 0.1 Å cut for a chiral structure matters. The kept transition-state clusters for n = 2 (OO, 0.010 Å) and n = 3 (OON, 0.069 Å) have mirror images closer than 0.1 Å and are treated as achiral: the two mirror images are closer than the thermal motion of the soft modes, so they are one well, not two (outside this test every structure lies below 0.01 Å or above 0.2 Å; among the other clusters only alkoxide·(H₂O)1 N (0.054 Å, not kept) lies in between). If both were counted as chiral, the n = 2 barrier would be 69.3 / 72.5 / 84.1 / 82.8 kJ/mol and the n = 3 barrier would be 70.2 / 74.5 / 85.0 / 82.9 kJ/mol (working level / M06-2X/ma-def2-TZVP / DLPNO-CCSD(T)/ma-def2-TZVP / B3LYP/ma-def2-TZVP).

**Reading.** At DLPNO-CCSD(T)/ma-def2-TZVP the added waters raise the barrier by 4.4 to 7.5 kJ/mol (1.1 to 1.8 kcal/mol) at every n (4.4, 6.5 and 7.5 kJ/mol for n = 1, 2, 3), further from the measured 69.6 kJ/mol, and lower the reaction free energy by 4.9, 13.4 and 21.7 kJ/mol (1.2, 3.2 and 5.2 kcal/mol) for n = 1, 2, 3, to +14.7 kJ/mol at n = 3, still above the measured +10.5 kJ/mol and not yet levelled off.

The earlier n = 3 reference, cyanide·(H₂O)3 CCC (last column), was replaced because NNC, which still had an imaginary frequency (85i cm⁻¹) after its first optimization, became a true minimum (lowest frequency 17.4 cm⁻¹) after one more optimization with the same settings and lies 7.8 kJ/mol (1.9 kcal/mol) below CCC in working-level free energy.

**Lowest structures and their hydrogen bonds** (H···X and O(water)···X, Å):

| Structure | Kept arrangement | Water → acceptor: H···X / O···X |
|---|---|---|
| cyanide·(H₂O)1 | C | 1 → C (cyanide): 1.91 / 2.90 |
| ts·(H₂O)1 | O (308i cm⁻¹, overlap with the bare TS mode 0.99) | 1 → O (alkoxide/carbonyl): 1.75 / 2.73; 1 → N (nitrile): 2.48 / 3.34 |
| alkoxide·(H₂O)1 | O | 1 → O (alkoxide/carbonyl): 1.48 / 2.52 |
| cyanide·(H₂O)2 | NC | 1 → C (cyanide): 1.92 / 2.91; 2 → N (nitrile): 1.80 / 2.78 |
| ts·(H₂O)2 | OO (294i cm⁻¹, overlap with the bare TS mode 0.99) | 1 → O (alkoxide/carbonyl): 1.79 / 2.76; 1 → N (nitrile): 2.48 / 3.35; 2 → O (alkoxide/carbonyl): 1.80 / 2.76; 2 → N (nitrile): 2.47 / 3.34 |
| alkoxide·(H₂O)2 | OO | 1 → O (alkoxide/carbonyl): 1.56 / 2.58; 2 → O (alkoxide/carbonyl): 1.55 / 2.57 |
| cyanide·(H₂O)3 | NNC | 1 → C (cyanide): 1.94 / 2.92; 2 → N (nitrile): 1.93 / 2.91; 3 → N (nitrile): 1.91 / 2.89 |
| ts·(H₂O)3 | OON (315i cm⁻¹, overlap with the bare TS mode 0.99) | 1 → N (nitrile): 1.84 / 2.82; 2 → O (alkoxide/carbonyl): 1.79 / 2.75; 2 → N (nitrile): 2.51 / 3.37; 3 → O (alkoxide/carbonyl): 1.79 / 2.76; 3 → N (nitrile): 2.53 / 3.38 |
| alkoxide·(H₂O)3 | OOO | 1 → O (alkoxide/carbonyl): 1.61 / 2.61; 2 → O (alkoxide/carbonyl): 1.61 / 2.61; 3 → O (alkoxide/carbonyl): 1.61 / 2.61 |

**Arrangements not used** (25 tried, 22 usable):

- ts·(H₂O)1, water on N: not a transition state. It moved back to a loose complex of acetone and cyanide·water (C···C 3.30 Å) with a residual 14i cm⁻¹ mode, overlap 0.06 with the reaction mode.
- cyanide·(H₂O)2, both waters on C: one imaginary frequency left (82i cm⁻¹, the free O–H hydrogen of one water). It lies 4.2 kJ/mol (1.0 kcal/mol) above the kept arrangement in electronic energy and 3.0 kJ/mol (0.7 kcal/mol) above it in free energy, so it would not have been kept.
- cyanide·(H₂O)3, one water on N and two on C: an imaginary frequency left after two optimizations (33i cm⁻¹). Not used; it lies 0.1 kJ/mol (0.0 kcal/mol) below the kept arrangement in electronic energy but 2.4 kJ/mol (0.6 kcal/mol) above it in free energy, so it would not have been kept.

Files: `04_explicit_water/explicit_water.md` and `.json` (with the lowest frequency of every structure); jobs in `04_explicit_water/`.
