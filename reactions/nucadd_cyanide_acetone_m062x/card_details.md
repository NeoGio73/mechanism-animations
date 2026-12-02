# Card details: Nucleophilic addition, cyanide + acetone

## Energies at every level (same M06-2X-D3(0)/ma-def2-SVP geometries, SMD water)

| Level | ΔE‡ from separated reactants | ΔE‡ from the reactant complex | Reaction energy ΔrE | ΔG‡ from separated reactants (298 K, 1 M) | ΔG‡ from the reactant complex (298 K) | Reaction free energy ΔrG (298 K, 1 M) |
|---|---|---|---|---|---|---|
| M06-2X-D3(0)/ma-def2-SVP (geometries) | 27.1 kJ/mol (6.5 kcal/mol) | 38.8 kJ/mol (9.3 kcal/mol) | −22.8 kJ/mol (−5.5 kcal/mol) | 67.4 kJ/mol (16.1 kcal/mol) | 50.8 kJ/mol (12.1 kcal/mol) | +26.3 kJ/mol (+6.3 kcal/mol) |
| M06-2X-D3(0)/ma-def2-TZVP | 31.8 kJ/mol (7.6 kcal/mol) | 43.0 kJ/mol (10.3 kcal/mol) | −16.1 kJ/mol (−3.8 kcal/mol) | 72.1 kJ/mol (17.2 kcal/mol) | 55.0 kJ/mol (13.1 kcal/mol) | +33.0 kJ/mol (+7.9 kcal/mol) |
| DLPNO-CCSD(T)/ma-def2-TZVP (default curve) | 39.0 kJ/mol (9.3 kcal/mol) | 47.1 kJ/mol (11.3 kcal/mol) | −12.6 kJ/mol (−3.0 kcal/mol) | 79.3 kJ/mol (19.0 kcal/mol) | 59.1 kJ/mol (14.1 kcal/mol) | +36.4 kJ/mol (+8.7 kcal/mol) |
| B3LYP-D3(BJ)/ma-def2-TZVP | 36.3 kJ/mol (8.7 kcal/mol) | 43.0 kJ/mol (10.3 kcal/mol) | −3.2 kJ/mol (−0.8 kcal/mol) | 76.6 kJ/mol (18.3 kcal/mol) | 55.0 kJ/mol (13.1 kcal/mol) | +45.8 kJ/mol (+11.0 kcal/mol) |
| **Measured** | — | — | — | 69.6 kJ/mol (16.6 kcal/mol) | — | +10.5 kJ/mol (+2.5 kcal/mol) |

ΔG adds the M06-2X-D3(0)/ma-def2-SVP thermal corrections (298.15 K, quasi-RRHO) to each level's electronic energies, and the 1 atm → 1 M standard-state correction for steps that change the number of molecules; the reactant complex → TS step needs none.

Free energies count rotational symmetry numbers and mirror images (A. Fernández-Ramos, B. A. Ellingson, R. Meana-Pañeda, J. M. C. Marques and D. G. Truhlar, Theor. Chem. Acc. 2007, 118, 813–826): each species' free energy is ORCA's plus RT ln(σ/σ_ORCA), σ being the number of rotations that map the structure onto itself, minus RT ln 2 if the structure is chiral (its mirror image lies more than 0.1 Å from it), because its two mirror images count separately. Chiral: reactant complex. Chiral with σ = 2, so unchanged: acetone.

Measured ΔG‡: from the measured rate constant (water, 25 °C); measured ΔrG: from the measured equilibrium constant (water, 25 °C).

## Computed − measured

| Level | ΔG‡ from separated reactants | Reaction free energy ΔrG |
|---|---|---|
| M06-2X-D3(0)/ma-def2-SVP (geometries) | −2.2 kJ/mol (−0.5 kcal/mol) | +15.8 kJ/mol (+3.8 kcal/mol) |
| M06-2X-D3(0)/ma-def2-TZVP | +2.5 kJ/mol (+0.6 kcal/mol) | +22.5 kJ/mol (+5.4 kcal/mol) |
| DLPNO-CCSD(T)/ma-def2-TZVP (default curve) | +9.7 kJ/mol (+2.3 kcal/mol) | +25.9 kJ/mol (+6.2 kcal/mol) |
| B3LYP-D3(BJ)/ma-def2-TZVP | +7.0 kJ/mol (+1.7 kcal/mol) | +35.3 kJ/mol (+8.4 kcal/mol) |

## Reverse barrier: product → TS (ΔG‡, 298 K)

| Level | ΔG‡(reverse) = ΔG‡ − ΔrG | Computed − measured |
|---|---|---|
| M06-2X-D3(0)/ma-def2-SVP (geometries) | 41.1 kJ/mol (9.8 kcal/mol) | −18.0 kJ/mol (−4.3 kcal/mol) |
| M06-2X-D3(0)/ma-def2-TZVP | 39.1 kJ/mol (9.4 kcal/mol) | −20.0 kJ/mol (−4.8 kcal/mol) |
| DLPNO-CCSD(T)/ma-def2-TZVP (default curve) | 42.9 kJ/mol (10.3 kcal/mol) | −16.2 kJ/mol (−3.9 kcal/mol) |
| B3LYP-D3(BJ)/ma-def2-TZVP | 30.8 kJ/mol (7.4 kcal/mol) | −28.3 kJ/mol (−6.8 kcal/mol) |
| **Measured** (from k₋₂ = k₂K₂, Schlesinger and Miller 1973) | 59.1 kJ/mol (14.1 kcal/mol) | — |

The reverse step is first order, so it needs no standard-state correction; its error equals the barrier error minus the reaction-free-energy error.

## The measured value: source and derivation

Experiment (water, 25 °C): cyanide addition to acetone, alkoxide formation. Equilibrium K = [R₂C(O⁻)CN]/([R₂C=O][CN⁻]), log K = −1.84, K = 0.0145 M⁻¹, ΔG° = +10.5 kJ/mol (+2.5 kcal/mol); rate = k[CN⁻][R₂C=O], log k = 0.60, k = 4.0 M⁻¹ s⁻¹, ΔG‡ = 69.6 kJ/mol (16.6 kcal/mol) (Eyring, 298.15 K, 1 M standard state, no transmission correction). All three measured values are in the tables above, next to the computed ones. Source: Schlesinger and Miller 1973 (G. Schlesinger and S. L. Miller, J. Am. Chem. Soc. 1973, 95, 3729–3735, doi:10.1021/ja00792a043), Table IV, acetone row: k₂ = 3.97 M⁻¹ s⁻¹ (CN⁻ + acetone → alkoxide), K₂ = 68.5 M (alkoxide → acetone + CN⁻; 1/K₂ = 0.0146 M⁻¹), k₋₂ = 272 s⁻¹ (alkoxide → acetone + CN⁻), giving ΔG‡ = 69.6 kJ/mol (16.6 kcal/mol), ΔG° = +10.5 kJ/mol (+2.5 kcal/mol) and ΔG‡(reverse) = 59.1 kJ/mol (14.1 kcal/mol). The same values, as log k = 0.60 and log K = −1.84, are compiled in Guthrie 1998 (J. P. Guthrie, J. Am. Chem. Soc. 1998, 120, 1688–1694, doi:10.1021/ja970506q, Table 1).

## Test with added water molecules (one to three)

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
| M06-2X/ma-def2-SVP (working level) | +26.3 (+6.3) | +18.7 (+4.5) | +9.2 (+2.2) | +0.2 (+0.0) | −7.7 (−1.8) |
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

## Path and orbitals

- IRC frames: 253; reaction coordinate s from −7.89 to 4.41 bohr·amu½ (TS at s = 0).
- Path quality: bond-changing region IRC frames 17–215, median step there 0.050 bohr·amu½; steps longer than 2 × that median: none.
- Orbitals: IBOs (IAO/IBO localization, occupied valence), isovalue ±0.08 e^1/2 bohr^−3/2 (orbital amplitude); tracked frame to frame by maximum overlap with fixed phase (lowest frame-to-frame overlap of each shown orbital: C lone pair (cyanide) → σ(C–C) 1.000 (IRC frames 179→180); π(C=O) → O lone pair 1.000 (IRC frames 179→180); for comparison, lowest overlap of the shown orbitals in Diels–Alder 0.714, E2 1.000, Tertiary hydride shift 1.000, Secondary hydride shift 1.000, SN2 1.000); canonical HOMO/LUMO optional in the viewer.

## Technical notes

- M06-2X underestimates this barrier: ΔG‡ = 72.1 kJ/mol (17.2 kcal/mol) at M06-2X-D3(0)/ma-def2-TZVP versus 79.3 kJ/mol (19.0 kcal/mol) at DLPNO-CCSD(T)/ma-def2-TZVP (7 kJ/mol lower). The measured value is in the table above, with the differences below it.
- Ion–dipole wells: the reactant complex lies 11.8 kJ/mol (2.8 kcal/mol) below separated reactants on the working-level curve but only 11.2 kJ/mol (2.7 kcal/mol) below at ma-def2-TZVP, and 8.1 kJ/mol (1.9 kcal/mol) below at DLPNO-CCSD(T)/ma-def2-TZVP. In water the deep double well of gas-phase ion–molecule reactions is largely washed out; what remains here is a shallow, partly artificial well (a teaching point, not a failure).
- Implicit solvent only: no explicit water molecules, so no specific hydrogen bonds to the nucleophile or the product anion.
- The product end of the path was truncated where the energy had flattened: the IRC was stopped by the IRC stopping rule (docs/protocol.md) at s = 4.41 bohr·amu½ (IRC step 94), after the bonds had finished changing; the product-end minimum was optimized from that last point.
- The reactant end of the path was truncated where the energy had flattened: the IRC was stopped by the IRC stopping rule (docs/protocol.md) at s = −7.89 bohr·amu½ (IRC step 158), after the bonds had finished changing; beyond it only the separating fragments drift apart. The reactant complex was optimized from that last point.
- One conformer only: the path starts from a single hand-built TS guess; other rotamers of the reactants were not searched.
- The canonical HOMO changes character abruptly along the path (near frame 148); canonical orbitals are delocalized and re-ordered by energy, which is why the localized IBOs are the default view.
- The path ends at the alkoxide, (CH₃)₂C(CN)O⁻, which lies above separated cyanide + acetone in free energy (ΔG = +26.3 kJ/mol (+6.3 kcal/mol) at the working level and +36.4 kJ/mol (+8.7 kcal/mol) at DLPNO-CCSD(T)/ma-def2-TZVP, 298 K, 1 M; electronically it is 22.8 kJ/mol (5.5 kcal/mol) and 12.6 kJ/mol (3.0 kcal/mol) below): the addition step on its own is uphill. The neutral cyanohydrin forms only after a later proton transfer (from HCN or water) that this path does not model.
- Implicit solvent under-stabilizes the alkoxide: SMD has no explicit water molecules, so the hydrogen bonds that water donates to the alkoxide oxygen are missing. Against experiment, DLPNO-CCSD(T)/ma-def2-TZVP puts the barrier 9.7 kJ/mol (2.3 kcal/mol) too high (79.3 against 69.6 kJ/mol) and the reaction free energy 25.9 kJ/mol (6.2 kcal/mol) too high (+36.4 against +10.5 kJ/mol). The test with added water molecules (section above) supports the missing hydrogen bonds for the reaction free energy. It does not explain the error in the barrier: the added waters raise the barrier by 4 to 8 kJ/mol, away from the measured value. The barrier error is left unassigned.
- The working-level barrier, ΔG‡ = 67.4 kJ/mol (16.1 kcal/mol), is closer to experiment (69.6 kJ/mol) than coupled cluster only through cancellation of errors: with the same functional, the larger ma-def2-TZVP basis raises it to 72.1 kJ/mol (17.2 kcal/mol).
- The measured equilibrium constant rests on an estimated acidity of the cyanohydrin O–H (K₃ = 6.3 × 10⁻¹³, pKa 12.2, from a substituent-constant correlation, Ballinger and Long 1960, not a direct measurement), so ΔG° = +10.5 kJ/mol carries an uncertainty of a few kJ/mol. The forward rate constant does not depend on it. The reverse rate constant does: Schlesinger and Miller derive it rather than measure it, k₋₂ = k₂K₂ = k₂K′K_HCN/K₃ (their equation 24, p. 3734; 3.97 × 68.5 = 272 s⁻¹), so the reverse barrier from it (59.1 kJ/mol) carries the same uncertainty.
- Table IV of Schlesinger and Miller does not state where the acetone rate constant comes from. They cite Svirbely and Roth 1953 as the earlier kinetic study of acetone, so that is its probable origin; this is not confirmed.
- The measured rate constant refers to free cyanide (rate = k[CN⁻][R₂C=O]); observed rates depend on pH, because only CN⁻, not HCN, adds to the carbonyl.
- Reactant end of the path: the stopping rule ended the reactant side 0.94 kJ/mol (0.22 kcal/mol) above the optimized reactant complex, at an RMSD of 0.245 Å, while the energy was still falling slowly in this loosely bound complex. An optimization from that last frame reaches the same complex: −0.07 kJ/mol (−0.02 kcal/mol) from it, no imaginary frequency, all-atom RMSD 0.393 Å (heavy atoms 0.110 Å), the C(N)···C distance within 0.007 Å; it differs only in the rotation of the methyl groups.

## Files

- `02_irc/energies.csv`: frame, s (bohr·amu½), E (Eh, kJ/mol, kcal/mol), key distances (Å)
- `02_irc/irc_full_trj.xyz`: IRC frames, reactant → product
- `02_irc/energy_profile.png`: energy profile
- `03_orbitals/tracking_log.md`: orbital matching along the path
- `05_render/nucadd_cyanide_acetone.mp4`: rendered video, energy inset at DLPNO-CCSD(T)/ma-def2-TZVP (`nucadd_cyanide_acetone_<level>.mp4`: the same video with the other energy curves)
- `web/viewer/index.html?r=nucadd_cyanide_acetone_m062x`: interactive viewer (this folder's data)
- `run_log.md`: every ORCA job and rerun

Content CC-BY 4.0; code MIT. Computed with ORCA 6.1.1.
