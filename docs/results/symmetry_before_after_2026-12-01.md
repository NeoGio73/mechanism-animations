# Symmetry numbers and mirror images: every changed free energy (2026-12-01)

Rule of J. Picione (SI entry 16): G = G(ORCA) + RT ln(σ/σ_ORCA) − RT ln 2 if chiral. kJ/mol unless stated; 298.15 K. Each cell: before → after. The change is the same at every level (last-but-one column). Computed − measured at DLPNO-CCSD(T)/ma-def2-TZVP (the card level); for the other levels add the same change.

## Main tables (results summaries, cards, 01_ts/diagnostics.json)

| Reaction | Quantity | M06-2X/ma-def2-SVP | M06-2X/ma-def2-TZVP | B3LYP/ma-def2-TZVP | DLPNO-CCSD(T)/ma-def2-TZVP | Change | Computed − measured (DLPNO-CCSD(T)) |
|---|---|---|---|---|---|---|---|
| SN2 | ΔG‡ from separated reactants (1 M) | 91.53 → 88.81 | 94.08 → 91.36 | 79.41 → 76.69 | 100.35 → 97.63 | -2.72 | +5.5 → +2.7 (measured 94.9) |
| SN2 | ΔrG (1 M) | -109.78 → -112.50 | -93.69 → -96.41 | -81.98 → -84.70 | -85.35 → -88.07 | -2.72 | +15.5 → +12.7 (measured -100.8) |
| SN2 | Reactant complex − separated reactants, ΔG (1 M) | 16.66 → 13.93 | 16.12 → 13.40 | 18.10 → 15.38 | 17.52 → 14.80 | -2.72 | no measured value |
| SN2 | Product complex − separated reactants, ΔG (1 M) | -98.35 → -101.07 | -82.46 → -85.18 | -68.33 → -71.06 | -71.92 → -74.64 | -2.72 | no measured value |
| SN2 | ΔS‡ from separated reactants (J mol⁻¹ K⁻¹) | -93.97 → -84.84 | -93.97 → -84.84 | -93.97 → -84.84 | -93.97 → -84.84 | +9.13 | no measured value |
| E2 | ΔG‡ from separated reactants (1 M) | 77.57 → 75.85 | 84.38 → 82.67 | 76.21 → 74.49 | 99.63 → 97.91 | -1.72 | -5.5 → -7.2 (measured 105.1) |
| E2 | ΔrG (1 M) | -119.31 → -121.03 | -115.08 → -116.80 | -115.11 → -116.83 | -108.25 → -109.97 | -1.72 | no measured value |
| E2 | Reactant complex − separated reactants, ΔG (1 M) | 29.17 → 27.45 | 29.28 → 27.56 | 33.22 → 31.51 | 31.94 → 30.22 | -1.72 | no measured value |
| E2 | Product complex − separated reactants, ΔG (1 M) | -79.44 → -81.16 | -73.94 → -75.65 | -72.72 → -74.44 | -64.38 → -66.09 | -1.72 | no measured value |
| E2 | ΔS‡ from separated reactants (J mol⁻¹ K⁻¹) | -126.34 → -120.57 | -126.34 → -120.57 | -126.34 → -120.57 | -126.34 → -120.57 | +5.76 | no measured value |
| Cyanide + acetone | ΔG‡ from the reactant complex | 49.11 → 50.83 | 53.26 → 54.97 | 53.27 → 54.99 | 57.42 → 59.14 | +1.72 | no measured value |
| Cyanide + acetone | Reactant complex − separated reactants, ΔG (1 M) | 18.29 → 16.57 | 18.89 → 17.17 | 23.36 → 21.64 | 21.92 → 20.20 | -1.72 | no measured value |
| Diels–Alder | ΔG‡ from the reactant complex | 96.16 → 97.87 | 100.54 → 102.26 | 93.04 → 94.76 | 110.69 → 112.41 | +1.72 | no measured value |
| Diels–Alder | Reactant complex − separated reactants, ΔG (1 M) | 29.88 → 28.16 | 31.35 → 29.63 | 34.39 → 32.67 | 33.67 → 31.95 | -1.72 | no measured value |

## SN2 solvation check (results summary section 9)

| Quantity | M06-2X/ma-def2-SVP | M06-2X/ma-def2-TZVP | B3LYP/ma-def2-TZVP | DLPNO-CCSD(T)/ma-def2-TZVP | Measured |
|---|---|---|---|---|---|
| Bromomethane solvation free energy | -7.95 → -5.23 | -7.77 → -5.05 | -7.67 → -4.95 | -7.04 → -4.32 | -3.4 |
| ΔrG, solution | -109.78 → -112.50 | -93.69 → -96.41 | -81.98 → -84.70 | -85.35 → -88.07 | -100.8 |
| Error, total (computed − measured) | -8.98 → -11.70 | +7.11 → +4.39 | +18.82 → +16.10 | +15.45 → +12.73 |  |
| Error from bromomethane solvation | +4.52 → +1.79 | +4.34 → +1.62 | +4.24 → +1.52 | +3.61 → +0.89 |  |
| Total solvation error | +36.61 → +33.88 | +30.91 → +28.18 | +20.39 → +17.66 | +23.93 → +21.21 |  |

## SMD18 bromine radius (sensitivity check; results summary section 10 / E2 section)

| Reaction | Quantity | M06-2X/ma-def2-SVP | M06-2X/ma-def2-TZVP | B3LYP/ma-def2-TZVP | DLPNO-CCSD(T)/ma-def2-TZVP | Computed − measured, DLPNO-CCSD(T) |
|---|---|---|---|---|---|---|
| SN2 | ΔG‡ from separated reactants, standard SMD | 91.53 → 88.81 | 94.08 → 91.36 | 79.41 → 76.69 | 100.35 → 97.63 | +5.5 → +2.7 |
| SN2 | ΔrG, standard SMD | -109.78 → -112.50 | -93.69 → -96.41 | -81.98 → -84.70 | -85.35 → -88.07 | +15.5 → +12.7 |
| SN2 | ΔG‡ from separated reactants, SMD18 Br 2.60 Å | 83.63 → 80.91 | 86.51 → 83.79 | 71.93 → 69.21 | 93.09 → 90.37 | -1.8 → -4.5 |
| SN2 | ΔrG, SMD18 Br 2.60 Å | -140.25 → -142.97 | -123.35 → -126.08 | -110.57 → -113.29 | -115.22 → -117.94 | -14.4 → -17.1 |
| E2 | ΔG‡ from separated reactants, standard SMD | 77.57 → 75.85 | 84.38 → 82.67 | 76.21 → 74.49 | 99.63 → 97.91 | -5.5 → -7.2 |
| E2 | ΔrG, standard SMD | -119.31 → -121.03 | -115.08 → -116.80 | -115.11 → -116.83 | -108.25 → -109.97 | no measured value |
| E2 | ΔG‡ from separated reactants, SMD18 Br 2.60 Å | 70.95 → 69.24 | 78.13 → 76.41 | 70.13 → 68.41 | 93.79 → 92.07 | -11.3 → -13.0 |
| E2 | ΔrG, SMD18 Br 2.60 Å | -148.84 → -150.55 | -143.74 → -145.46 | -142.73 → -144.45 | -137.15 → -138.87 | no measured value |

## Cyanide explicit-water test (Table S4; kept arrangements unchanged for every species and n)

| Quantity | M06-2X/ma-def2-SVP | M06-2X/ma-def2-TZVP | B3LYP/ma-def2-TZVP | DLPNO-CCSD(T)/ma-def2-TZVP | Computed − measured, DLPNO-CCSD(T) |
|---|---|---|---|---|---|
| ΔG‡, n = 1 | 73.52 → 71.80 | 76.99 → 75.28 | 84.19 → 82.47 | 85.41 → 83.69 | +15.8 → +14.1 |
| ΔrG, n = 1 | +20.38 → +18.66 | +27.55 → +25.84 | +43.78 → +42.07 | +33.24 → +31.52 | +22.7 → +21.0 |
| ΔrG, n = 2 | +10.93 → +9.21 | +19.28 → +17.56 | +35.62 → +33.90 | +24.69 → +22.98 | +14.2 → +12.5 |
| ΔG‡, n = 3 | 70.25 → 71.97 | 74.48 → 76.20 | 82.89 → 84.61 | 85.05 → 86.77 | +15.4 → +17.2 |
| ΔG‡, n = 3, earlier reference CCC | 62.43 → 64.15 | 67.09 → 68.81 | 72.36 → 74.08 | 73.52 → 75.23 | +3.9 → +5.6 |

## Solvation-scheme comparison (docs/results/smd_scheme_check.md; DLPNO-CCSD(T)/ma-def2-TZVP)

| Reaction | ΔG‡, scheme A | ΔG‡, scheme B | ΔrG, scheme A | ΔrG, scheme B | B − A |
|---|---|---|---|---|---|
| SN2, HO⁻ + CH₃Br (water) | 100.35 → 97.63 | 103.36 → 100.63 | -85.35 → -88.07 | -78.77 → -81.49 | unchanged (+3.01 / +6.58) |
| E2, EtO⁻ + 2-bromopropane (ethanol) | 99.63 → 97.91 | 102.78 → 101.06 | -108.25 → -109.97 | -104.27 → -105.99 | unchanged (+3.16 / +3.99) |

## Update 2026-12-02: acetone treated as C2v (J. Picione; SI entry 17)

Acetone: σ = 2 and no mirror-image factor (it had counted as chiral C2, net σ = 1): +1.72 kJ/mol (+0.41 kcal/mol) on its G. Each cell: value after 2026-12-01 → value now, kJ/mol (kcal/mol). Only cyanide + acetone changes.

| Quantity | M06-2X/ma-def2-SVP | M06-2X/ma-def2-TZVP | B3LYP/ma-def2-TZVP | DLPNO-CCSD(T)/ma-def2-TZVP | Computed − measured, DLPNO-CCSD(T) |
|---|---|---|---|---|---|
| ΔG‡ from separated reactants (1 M) | 67.4 (16.1) → 65.7 (15.7) | 72.1 (17.2) → 70.4 (16.8) | 76.6 (18.3) → 74.9 (17.9) | 79.3 (19.0) → 77.6 (18.6) | +9.7 → +8.0 (measured 69.6) |
| ΔrG (1 M) | +26.3 (+6.3) → +24.5 (+5.9) | +33.0 (+7.9) → +31.3 (+7.5) | +45.8 (+11.0) → +44.1 (+10.5) | +36.4 (+8.7) → +34.7 (+8.3) | +25.9 → +24.2 (measured +10.5) |
| Reactant complex − separated reactants, ΔG (1 M) | +16.6 (+4.0) → +14.9 (+3.5) | +17.2 (+4.1) → +15.5 (+3.7) | +21.6 (+5.2) → +19.9 (+4.8) | +20.2 (+4.8) → +18.5 (+4.4) | — |
| ΔG‡ from the reactant complex; reverse ΔG‡ from the product | unchanged | unchanged | unchanged | unchanged | — |

Table S4 (explicit water), DLPNO-CCSD(T)/ma-def2-TZVP; every level moves by the same −1.72 kJ/mol:

| n | ΔG‡ | ΔrG |
|---|---|---|
| 0 | 79.3 (19.0) → 77.6 (18.6) | +36.4 (+8.7) → +34.7 (+8.3) |
| 1 | 83.7 (20.0) → 82.0 (19.6) | +31.5 (+7.5) → +29.8 (+7.1) |
| 2 | 85.8 (20.5) → 84.1 (20.1) | +23.0 (+5.5) → +21.3 (+5.1) |
| 3 | 86.8 (20.7) → 85.0 (20.3) | +14.7 (+3.5) → +13.0 (+3.1) |
| 3, earlier reference CCC | 75.2 (18.0) → 73.5 (17.6) | +3.2 (+0.8) → +1.5 (+0.4) |
Kept arrangements unchanged: True

Solvation-scheme comparison, cyanide (DLPNO-CCSD(T)): ΔG‡ A 79.3 (19.0) → 77.6 (18.6), B 78.2 (18.7) → 76.5 (18.3); ΔrG A +36.4 (+8.7) → +34.7 (+8.3), B +36.3 (+8.7) → +34.6 (+8.3); B − A unchanged (-1.16 / -0.12)

## Update 2026-12-02: cyanide and Diels–Alder reactant complexes counted as one structure (J. Picione; SI entry 18)

Each complex: no mirror-image factor (it had counted as chiral): +1.72 kJ/mol (+0.41 kcal/mol) on its G. Each cell: value before this update → value now, kJ/mol (kcal/mol).

| Reaction | Quantity | M06-2X/ma-def2-SVP | M06-2X/ma-def2-TZVP | B3LYP/ma-def2-TZVP | DLPNO-CCSD(T)/ma-def2-TZVP |
|---|---|---|---|---|---|
| Cyanide + acetone | ΔG‡ from the reactant complex | 50.8 (12.1) → 49.1 (11.7) | 55.0 (13.1) → 53.3 (12.7) | 55.0 (13.1) → 53.3 (12.7) | 59.1 (14.1) → 57.4 (13.7) |
| Cyanide + acetone | Reactant complex − separated reactants, ΔG (1 M) | +14.9 (+3.5) → +16.6 (+4.0) | +15.5 (+3.7) → +17.2 (+4.1) | +19.9 (+4.8) → +21.6 (+5.2) | +18.5 (+4.4) → +20.2 (+4.8) |
| Diels–Alder | ΔG‡ from the reactant complex | 97.9 (23.4) → 96.2 (23.0) | 102.3 (24.4) → 100.5 (24.0) | 94.8 (22.6) → 93.0 (22.2) | 112.4 (26.9) → 110.7 (26.5) |
| Diels–Alder | Reactant complex − separated reactants, ΔG (1 M) | +28.2 (+6.7) → +29.9 (+7.1) | +29.6 (+7.1) → +31.4 (+7.5) | +32.7 (+7.8) → +34.4 (+8.2) | +31.9 (+7.6) → +33.7 (+8.0) |

## Update 2026-12-03: gauche butadiene counted as one structure (J. Picione; SI entry 20)

Gauche butadiene: no mirror-image factor (it had counted as chiral C2): +1.72 kJ/mol (+0.41 kcal/mol) on its G at 298.15 K. Each cell: value before this update → value now, kJ/mol (kcal/mol). No solution-phase barrier or reaction free energy changes.

| Quantity (working level, 298.15 K) | Before | After |
|---|---|---|
| Gauche − s-trans butadiene, ΔG, SMD toluene (`01_ts/fragments`) | 9.48 (2.27) | 11.20 (2.68) |
| Gauche − s-trans butadiene, ΔG, gas phase (`03_gas_phase/opt`) | 9.16 (2.19) | 10.88 (2.60) |

Gas-phase fit (conformer mixture):

| Level | Ea, fit 760–921 K | Ea − measured (115.1 ± 3.4) | A / measured A | k(840 K) / measured k | Gauche fraction, 840 K |
|---|---|---|---|---|---|
| M06-2X/ma-def2-SVP (working) | 96.5 (23.1) → 98.0 (23.4) | −18.6 (−4.4) → −17.1 (−4.1) | 0.16 → 0.24 | 2.34 → 2.80 | 32.6 % → 19.5 % |
| M06-2X/ma-def2-TZVP | 102.1 (24.4) → 103.6 (24.8) | −13.0 (−3.1) → −11.5 (−2.7) | 0.17 → 0.25 | 1.08 → 1.28 | 30.9 % → 18.2 % |
| B3LYP/ma-def2-TZVP | 98.1 (23.4) → 99.5 (23.8) | −17.0 (−4.1) → −15.6 (−3.7) | 0.19 → 0.27 | 2.16 → 2.47 | 24.9 % → 14.3 % |
| DLPNO-CCSD(T)/ma-def2-TZVP | 114.9 (27.5) → 116.4 (27.8) | −0.2 (−0.05) → +1.3 (+0.3) | 0.17 → 0.25 | 0.17 → 0.21 | 30.4 % → 17.9 % |
