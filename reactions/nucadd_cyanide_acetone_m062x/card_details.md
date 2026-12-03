# Card details: Nucleophilic addition, cyanide + acetone

## Energies at every level (same M06-2X-D3(0)/ma-def2-SVP geometries, SMD water)

| Level | ΔE‡ from separated reactants | ΔE‡ from the reactant complex | Reaction energy ΔrE | ΔG‡ from separated reactants (298 K, 1 M) | ΔG‡ from the reactant complex (298 K) | Reaction free energy ΔrG (298 K, 1 M) |
|---|---|---|---|---|---|---|
| M06-2X-D3(0)/ma-def2-SVP (geometries) | 27.1 kJ/mol (6.5 kcal/mol) | 38.8 kJ/mol (9.3 kcal/mol) | −22.8 kJ/mol (−5.5 kcal/mol) | 65.7 kJ/mol (15.7 kcal/mol) | 49.1 kJ/mol (11.7 kcal/mol) | +24.5 kJ/mol (+5.9 kcal/mol) |
| M06-2X-D3(0)/ma-def2-TZVP | 31.8 kJ/mol (7.6 kcal/mol) | 43.0 kJ/mol (10.3 kcal/mol) | −16.1 kJ/mol (−3.8 kcal/mol) | 70.4 kJ/mol (16.8 kcal/mol) | 53.3 kJ/mol (12.7 kcal/mol) | +31.3 kJ/mol (+7.5 kcal/mol) |
| DLPNO-CCSD(T)/ma-def2-TZVP (default curve) | 39.0 kJ/mol (9.3 kcal/mol) | 47.1 kJ/mol (11.3 kcal/mol) | −12.6 kJ/mol (−3.0 kcal/mol) | 77.6 kJ/mol (18.6 kcal/mol) | 57.4 kJ/mol (13.7 kcal/mol) | +34.7 kJ/mol (+8.3 kcal/mol) |
| B3LYP-D3(BJ)/ma-def2-TZVP | 36.3 kJ/mol (8.7 kcal/mol) | 43.0 kJ/mol (10.3 kcal/mol) | −3.2 kJ/mol (−0.8 kcal/mol) | 74.9 kJ/mol (17.9 kcal/mol) | 53.3 kJ/mol (12.7 kcal/mol) | +44.1 kJ/mol (+10.5 kcal/mol) |
| **Measured** | — | — | — | 69.6 kJ/mol (16.6 kcal/mol) | — | +10.5 kJ/mol (+2.5 kcal/mol) |

ΔG adds the M06-2X-D3(0)/ma-def2-SVP thermal corrections (298.15 K, quasi-RRHO) to each level's electronic energies, and the 1 atm → 1 M standard-state correction for steps that change the number of molecules; the reactant complex → TS step needs none.

Free energies count rotational symmetry numbers and mirror images (A. Fernández-Ramos, B. A. Ellingson, R. Meana-Pañeda, J. M. C. Marques and D. G. Truhlar, Theor. Chem. Acc. 2007, 118, 813–826): each species' free energy is ORCA's plus RT ln(σ/σ_ORCA), σ being the number of rotations that map the structure onto itself, minus RT ln 2 if the structure is chiral (its mirror image lies more than 0.1 Å from it), because its two mirror images count separately. Symmetry number different from ORCA's: acetone (σ = 2; ORCA used 1). Counted as one structure although its geometry is chiral, because the barrier between its two mirror images lies below RT: reactant complex, acetone.

Measured ΔG‡: from the measured rate constant (water, 25 °C); measured ΔrG: from the measured equilibrium constant (water, 25 °C).

## Computed − measured

| Level | ΔG‡ from separated reactants | Reaction free energy ΔrG |
|---|---|---|
| M06-2X-D3(0)/ma-def2-SVP (geometries) | −3.9 kJ/mol (−0.9 kcal/mol) | +14.0 kJ/mol (+3.4 kcal/mol) |
| M06-2X-D3(0)/ma-def2-TZVP | +0.8 kJ/mol (+0.2 kcal/mol) | +20.8 kJ/mol (+5.0 kcal/mol) |
| DLPNO-CCSD(T)/ma-def2-TZVP (default curve) | +8.0 kJ/mol (+1.9 kcal/mol) | +24.2 kJ/mol (+5.8 kcal/mol) |
| B3LYP-D3(BJ)/ma-def2-TZVP | +5.3 kJ/mol (+1.3 kcal/mol) | +33.6 kJ/mol (+8.0 kcal/mol) |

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
| M06-2X/ma-def2-SVP (working level) | 65.7 (15.7) | 70.1 (16.8) | 69.3 (16.6) | 70.2 (16.8) | 62.4 (14.9) |
| M06-2X/ma-def2-TZVP | 70.4 (16.8) | 73.6 (17.6) | 72.5 (17.3) | 74.5 (17.8) | 67.1 (16.0) |
| DLPNO-CCSD(T)/ma-def2-TZVP | 77.6 (18.6) | 82.0 (19.6) | 84.1 (20.1) | 85.0 (20.3) | 73.5 (17.6) |
| B3LYP/ma-def2-TZVP | 74.9 (17.9) | 80.7 (19.3) | 82.8 (19.8) | 82.9 (19.8) | 72.4 (17.3) |
| Measured | 69.6 (16.6) | | | | |

**ΔrG:**

| Level | n = 0 (production) | n = 1 | n = 2 | n = 3 | n = 3, earlier reference (CCC) |
|---|---|---|---|---|---|
| M06-2X/ma-def2-SVP (working level) | +24.5 (+5.9) | +16.9 (+4.0) | +7.5 (+1.8) | −1.6 (−0.4) | −9.4 (−2.2) |
| M06-2X/ma-def2-TZVP | +31.3 (+7.5) | +24.1 (+5.8) | +15.8 (+3.8) | +8.6 (+2.0) | +1.2 (+0.3) |
| DLPNO-CCSD(T)/ma-def2-TZVP | +34.7 (+8.3) | +29.8 (+7.1) | +21.3 (+5.1) | +13.0 (+3.1) | +1.5 (+0.4) |
| B3LYP/ma-def2-TZVP | +44.1 (+10.5) | +40.3 (+9.6) | +32.2 (+7.7) | +25.3 (+6.0) | +14.7 (+3.5) |
| Measured | +10.5 (+2.5) | | | | |

**Mirror images in this table.** This is the only place where the 0.1 Å cut for a chiral structure matters. The kept transition-state clusters for n = 2 (OO, 0.010 Å) and n = 3 (OON, 0.069 Å) have mirror images closer than 0.1 Å and are treated as achiral: the two mirror images are closer than the thermal motion of the soft modes, so they are one well, not two (outside this test every structure lies below 0.01 Å or above 0.2 Å; among the other clusters only alkoxide·(H₂O)1 N (0.054 Å, not kept) lies in between). If both were counted as chiral, the n = 2 barrier would be 67.5 / 70.8 / 82.4 / 81.0 kJ/mol and the n = 3 barrier would be 68.5 / 72.8 / 83.3 / 81.2 kJ/mol (working level / M06-2X/ma-def2-TZVP / DLPNO-CCSD(T)/ma-def2-TZVP / B3LYP/ma-def2-TZVP).

**Reading.** At DLPNO-CCSD(T)/ma-def2-TZVP the added waters raise the barrier by 4.4 to 7.4 kJ/mol (1.1 to 1.8 kcal/mol) at every n (4.4, 6.5 and 7.4 kJ/mol for n = 1, 2, 3), further from the measured 69.6 kJ/mol, and lower the reaction free energy by 4.9, 13.4 and 21.7 kJ/mol (1.2, 3.2 and 5.2 kcal/mol) for n = 1, 2, 3, to +13.0 kJ/mol at n = 3, still above the measured +10.5 kJ/mol and not yet levelled off.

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

- M06-2X underestimates this barrier: ΔG‡ = 70.4 kJ/mol (16.8 kcal/mol) at M06-2X-D3(0)/ma-def2-TZVP versus 77.6 kJ/mol (18.6 kcal/mol) at DLPNO-CCSD(T)/ma-def2-TZVP (7 kJ/mol lower). The measured value is in the table above, with the differences below it.
- Ion–dipole wells: the reactant complex lies 11.8 kJ/mol (2.8 kcal/mol) below separated reactants on the working-level curve but only 11.2 kJ/mol (2.7 kcal/mol) below at ma-def2-TZVP, and 8.1 kJ/mol (1.9 kcal/mol) below at DLPNO-CCSD(T)/ma-def2-TZVP. In water the deep double well of gas-phase ion–molecule reactions is largely washed out; what remains here is a shallow, partly artificial well (a teaching point, not a failure).
- Implicit solvent only: no explicit water molecules, so no specific hydrogen bonds to the nucleophile or the product anion.
- The product end of the path was truncated where the energy had flattened: the IRC was stopped by the IRC stopping rule (docs/protocol.md) at s = 4.41 bohr·amu½ (IRC step 94), after the bonds had finished changing; the product-end minimum was optimized from that last point.
- The reactant end of the path was truncated where the energy had flattened: the IRC was stopped by the IRC stopping rule (docs/protocol.md) at s = −7.89 bohr·amu½ (IRC step 158), after the bonds had finished changing; beyond it only the separating fragments drift apart. The reactant complex was optimized from that last point.
- One conformer only: the path starts from a single hand-built TS guess; other rotamers of the reactants were not searched.
- The canonical HOMO changes character abruptly along the path (near frame 148); canonical orbitals are delocalized and re-ordered by energy, which is why the localized IBOs are the default view.
- The path ends at the alkoxide, (CH₃)₂C(CN)O⁻, which lies above separated cyanide + acetone in free energy (ΔG = +24.5 kJ/mol (+5.9 kcal/mol) at the working level and +34.7 kJ/mol (+8.3 kcal/mol) at DLPNO-CCSD(T)/ma-def2-TZVP, 298 K, 1 M; electronically it is 22.8 kJ/mol (5.5 kcal/mol) and 12.6 kJ/mol (3.0 kcal/mol) below): the addition step on its own is uphill. The neutral cyanohydrin forms only after a later proton transfer (from HCN or water) that this path does not model.
- Implicit solvent under-stabilizes the alkoxide: SMD has no explicit water molecules, so the hydrogen bonds that water donates to the alkoxide oxygen are missing. Against experiment, DLPNO-CCSD(T)/ma-def2-TZVP puts the barrier 8.0 kJ/mol (1.9 kcal/mol) too high (77.6 against 69.6 kJ/mol) and the reaction free energy 24.2 kJ/mol (5.8 kcal/mol) too high (+34.7 against +10.5 kJ/mol). The test with added water molecules (section above) supports the missing hydrogen bonds for the reaction free energy. It does not explain the error in the barrier: the added waters raise the barrier by 4 to 8 kJ/mol, away from the measured value. The barrier error is left unassigned.
- The working-level barrier, ΔG‡ = 65.7 kJ/mol (15.7 kcal/mol), is closer to experiment (69.6 kJ/mol) than coupled cluster only through cancellation of errors: with the same functional, the larger ma-def2-TZVP basis raises it to 70.4 kJ/mol (16.8 kcal/mol).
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
